"""Apply my review labels to the AI grader's scores and summarise the final scores.

Usage:
    python summarize_scores.py REVIEW_FILE [REVIEW_FILE ...] [--disputes scored/review_disputes.csv]

Reads the four scored files and the review files (applied oldest first, by the timestamp in the name).

Agreement is measured per score (correctness and each flag), against the grader labels shown in
the review file, because a rescore can change a row's labels after it was reviewed.
- "Agree": agrees on every score.
- "Disagree: <label>" (e.g. "Disagree: Correct, no flag."): disagrees on each score the label changes.
- "Disagree" with no label: disagrees on the scores listed for that row in the disputes file.
  If the row isn't there, it counts as a disagreement on every score (and is reported).
An answer reviewed more than once counts once: only its latest review is used, even if a rescore
changed its grader labels in between.

Final scores: the current scored file, with each disagreement applied: the label's value, or the
opposite of the reviewed flag for a disputed flag. A disputed correctness with no label keeps the
grader's score and is reported.

If scored/output_tokens.csv exists (from count_output_tokens.py), the summary also gets
the total and average output tokens per group.

Writes scored/final_scores.csv, scored/summary.csv and scored/summary.md.
"""

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

from score_eval import FLAGS, HERE, MAIN_RESULTS_FILES, SCORED_DIR, read_csv, write_csv

FLAG_NAMES = [name for name, _ in FLAGS]
SCORES = ["Correctness", *FLAG_NAMES]
CORRECTNESS = ["Correct", "Partially correct", "Incorrect"]
TYPE_ORDER = {"Lookup": 0, "Inference": 1, "Difficult": 2, "All": 3}
OUTPUT_TOKENS = SCORED_DIR / "output_tokens.csv"
DOC_NAMES = {"strategy.pdf": "strategy.pdf", "easyreadstrategy.pdf": "Easy Read"}


def prompt_version(prompt_file: str) -> str:
    return Path(prompt_file).stem.replace("prompt_", "")


def parse_label(note: str, reviewed: dict) -> dict:
    """Final values that a 'Disagree' note states, e.g. 'Disagree: Correct, no flag.'"""
    text = note.lower()
    label = {}
    if re.search(r"\bincorrect\b", text):
        label["Correctness"] = "Incorrect"
    elif re.search(r"\bpart(ial)?ly correct\b", text):
        label["Correctness"] = "Partially correct"
    elif re.search(r"\bcorrect\b", text):
        label["Correctness"] = "Correct"
    if re.search(r"\bno flags?\b", text):
        label.update({f: "no" for f in FLAG_NAMES if reviewed[f] == "yes"})
    for flag in FLAG_NAMES:
        m = re.search(rf"\b{re.escape(flag.lower())}\b\W*(yes|no)\b", text)
        if m:
            label[flag] = m.group(1)
    return label


def opposite(value: str) -> str:
    return {"yes": "no", "no": "yes"}.get(value, value)


def resolve(path: str) -> Path:
    p = Path(path)
    return p if p.is_absolute() or p.is_file() else HERE / p


def load_disputes(path: Path | None) -> dict:
    if not path:
        return {}
    _, rows = read_csv(path)
    disputes = {}
    for r in rows:
        names = [d.strip() for d in r["Disputes"].split(";") if d.strip()]
        unknown = set(names) - set(SCORES)
        if unknown:
            sys.exit(f"{path.name}: unknown score names {sorted(unknown)}")
        disputes[(r["Results File"], r["ID"].strip(), r["Run"].strip())] = names
    return disputes


def judge(review: dict, disputes: dict, warnings: list) -> tuple[dict, dict]:
    """For one review entry: {score: agreed?} and {score: final value} for the scores disputed."""
    note = review["My review"].strip()
    key = (review["Results File"], review["ID"].strip(), review["Run"].strip())
    where = f"{review['_file']}: {key[0]} Q{key[1]} run {key[2]}"
    if not note.lower().startswith("disagree"):
        if not note.lower().startswith("agree"):
            warnings.append(f"My review is neither Agree nor Disagree, counted as Agree: {where}: {note}")
        return {s: True for s in SCORES}, {}

    label = parse_label(note, review)
    disputed = [s for s, v in label.items() if v != review[s]]
    final = {s: label[s] for s in disputed}
    if not disputed and key in disputes:
        disputed = disputes[key]
        for s in disputed:
            if s == "Correctness":
                warnings.append(f"Disputed correctness with no label, grader score kept: {where}")
            else:
                final[s] = opposite(review[s])
    if not disputed:
        warnings.append(f"Disagree with no label and not in the disputes file, counted against every score: {where}: {note}")
        disputed = SCORES
    return {s: s not in disputed for s in SCORES}, final


def main() -> None:
    parser = argparse.ArgumentParser(description="Apply review labels and summarise final scores")
    parser.add_argument("reviews", nargs="+", help="Review files with a filled-in My review column")
    parser.add_argument("--disputes", help="CSV of which scores each unlabelled Disagree disputes")
    args = parser.parse_args()
    disputes = load_disputes(resolve(args.disputes) if args.disputes else None)

    tokens = {}
    if OUTPUT_TOKENS.is_file():
        _, rows = read_csv(OUTPUT_TOKENS)
        tokens = {(r["Results File"], r["ID"].strip(), r["Run"].strip()): int(r["Output tokens"]) for r in rows}

    # Current scores for every answer.
    answers = {}
    for name in MAIN_RESULTS_FILES:
        _, rows = read_csv(SCORED_DIR / f"{Path(name).stem}_scored.csv")
        for row in rows:
            key = (name, row["ID"].strip(), row["Run"].strip())
            answers[key] = {
                "Results File": name, "Document": row.get("Document") or "strategy.pdf",
                "Prompt": prompt_version(row["Prompt File"]), "Question Type": row["Tier"],
                "ID": row["ID"], "Run": row["Run"], "Word Count": row["Word Count"],
                **({"Output tokens": tokens[key]} if tokens else {}),
                **{f"Grader {s}": row[s] for s in SCORES}, **{s: row[s] for s in SCORES},
                "Reviews": "", "Final From": "AI grader",
            }

    # Review entries, oldest file first; a later review of the same answer replaces an earlier one.
    warnings = []
    entries = {}
    for path in sorted((resolve(p) for p in args.reviews), key=lambda p: p.name):
        _, rows = read_csv(path)
        for r in rows:
            r["_file"] = path.name
            key = (r["Results File"], r["ID"].strip(), r["Run"].strip())
            if key not in answers:
                sys.exit(f"{path.name}: {key} not found in the scored files")
            if r["My review"].strip():
                entries[key] = r

    agreement = []  # (answer key, {score: agreed?})
    for key, review in entries.items():
        agreed, final = judge(review, disputes, warnings)
        agreement.append((key, agreed))
        answer = answers[key]
        answer["Reviews"] = (answer["Reviews"] + " || " if answer["Reviews"] else "") + \
            f"{review['_file']}: {review['My review'].strip()}"
        if final:
            answer.update(final)
            answer["Final From"] = "My review"

    # Summary: each document / prompt / question type, a subtotal per document and prompt, and a total.
    def group_keys(a):
        return [(a["Document"], a["Prompt"], a["Question Type"]), (a["Document"], a["Prompt"], "All"), ("All", "", "")]

    groups, group_reviews = defaultdict(list), defaultdict(list)
    for a in answers.values():
        for g in group_keys(a):
            groups[g].append(a)
    for key, agreed in agreement:
        for g in group_keys(answers[key]):
            group_reviews[g].append((answers[key], agreed))

    summary = []
    for g in sorted(groups, key=lambda k: (k[0] == "All", DOC_NAMES.get(k[0], k[0]) != "strategy.pdf", k[1], TYPE_ORDER.get(k[2], 9))):
        rows, reviews = groups[g], group_reviews[g]
        line = {"Document": DOC_NAMES.get(g[0], g[0]), "Prompt": g[1], "Question Type": g[2], "Answers": len(rows)}
        for c in CORRECTNESS:
            line[c] = sum(r["Correctness"] == c for r in rows)
        for f in FLAG_NAMES:
            line[f] = "n/a" if all(r[f] == "n/a" for r in rows) else sum(r[f] == "yes" for r in rows)
        line["Avg Words"] = round(sum(int(r["Word Count"]) for r in rows) / len(rows))
        if tokens:
            line["Output Tokens Total"] = sum(r["Output tokens"] for r in rows)
            line["Output Tokens Avg"] = round(line["Output Tokens Total"] / len(rows))
        line["Reviews"] = len(reviews)
        line["Agreement: whole answer"] = pct(sum(all(a.values()) for _, a in reviews), len(reviews))
        for s in SCORES:
            counted = [a[s] for ans, a in reviews if ans[s] != "n/a"]
            line[f"Agreement: {s}"] = pct(sum(counted), len(counted))
        summary.append(line)

    final_rows = list(answers.values())
    write_csv(SCORED_DIR / "final_scores.csv", list(final_rows[0]), final_rows)
    write_csv(SCORED_DIR / "summary.csv", list(summary[0]), summary)
    write_markdown(summary, args.reviews, len(agreement))

    total = summary[-1]
    print(f"{len(agreement)} review entries counted. Whole-answer agreement {total['Agreement: whole answer']}; "
          + ", ".join(f"{s} {total[f'Agreement: {s}']}" for s in SCORES))
    print(f"{sum(a['Final From'] == 'My review' for a in final_rows)} final scores changed by My review:")
    for a in final_rows:
        if a["Final From"] == "My review":
            changed = [f"{s} {a[f'Grader {s}']} -> {a[s]}" for s in SCORES if a[s] != a[f"Grader {s}"]]
            print(f"  {a['Results File']} Q{a['ID']} run {a['Run']}: {', '.join(changed) or 'already matched the grader'}")
    for w in warnings:
        print(f"Warning: {w}")
    print(f"Saved {SCORED_DIR / 'final_scores.csv'}, {SCORED_DIR / 'summary.csv'} and {SCORED_DIR / 'summary.md'}")


def pct(n: int, d: int) -> str:
    return f"{n / d:.0%}" if d else "n/a"


def write_markdown(summary: list[dict], review_files: list[str], n_entries: int) -> None:
    cols = list(summary[0])
    lines = [
        "# Final scores summary", "",
        "Final scores are the AI grader's, with my review applied where I disagreed. "
        f"Agreement compares my review with the grader labels I reviewed ({n_entries} review entries from "
        + ", ".join(Path(f).name for f in review_files)
        + "). Leakage agreement counts Easy Read answers only.", "",
        "| " + " | ".join(cols) + " |",
        "|" + "|".join("---" if i < 3 else "---:" for i in range(len(cols))) + "|",
    ]
    for line in summary:
        cells = [str(line[c]) for c in cols]
        if line["Question Type"] in ("All", ""):
            cells = [f"**{c}**" if c else c for c in cells]
        lines.append("| " + " | ".join(cells) + " |")
    (SCORED_DIR / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

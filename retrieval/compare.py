"""Comparison table: accuracy by question type, tokens, cost and latency per condition.

Arms:
    a0  existing prompt_v2 results (full PDF, cached), grader labels from scored/ (accuracy only)
    a   full PDF, no cache             (results/*_nocache_*: cost and latency only, not graded)
    b   full PDF, cached               (Condition = cached; standard grader, retrieval/scored/)
    c   top-3 BM25 pages as a PDF      (Condition = retrieval; frozen pages-given grading, scored_pages_given/)
    d   top-3 described-index pages    (Condition = described; frozen pages-given grading, scored_pages_given/)

The retrieval arms are read from the frozen pages-given files (grader + flag check + overrides + cap +
judgement calls, see NEXT_STEPS.md). The full-PDF arms keep the standard grader: they were sent every page,
so the pages-given rules don't apply. Labels from the two graders are not strictly comparable.

a0 is restricted to the (document, question) pairs present in the new results, so a test run on
5 questions compares against the same 5 questions.

Usage (from the repo root):
    ./.venv/bin/python retrieval/compare.py                     # default files (see default_files())
    ./.venv/bin/python retrieval/compare.py --files A_scored.csv B_scored.csv --out comparison_test

Writes retrieval/<out>.csv and retrieval/<out>.md (default out: comparison).
"""

import argparse
import statistics
from collections import defaultdict
from pathlib import Path

from common import DOC_LABELS, RESULTS_DIR, RETRIEVAL_DIR, ROOT, SCORED_DIR, load_subtypes
from score_eval import read_csv, write_csv

A0_FILES = [
    ROOT / "scored" / "results_20261204-123958_prompt_v2_strategy_scored.csv",
    ROOT / "scored" / "results_20261204-124717_prompt_v2_easyreadstrategy_scored.csv",
]
FINAL_SCORES = ROOT / "scored" / "final_scores.csv"
PAGES_GIVEN_DIR = RETRIEVAL_DIR / "scored_pages_given"
ARM_FOR_CONDITION = {"nocache": "a", "cached": "b", "retrieval": "c", "described": "d"}
ARM_NAMES = {
    "a0": "a0 existing v2 (PDF, cached)",
    "a": "a full PDF, no cache (sample, not graded)",
    "b": "b full PDF, cached",
    "c": "c top-3 BM25 pages",
    "d": "d top-3 described pages",
}
RETRIEVAL_ARMS = ["c", "d"]
GRADER = {"a0": "standard", "a": "-", "b": "standard", "c": "pages-given, frozen", "d": "pages-given, frozen"}

# Claude Opus 5.5, $ per million tokens (claude-api skill pricing table, cached 2026-11-03).
# Check against the current pricing page before quoting costs.
PRICE = {"input": 4.00, "cache_write": 5.00, "cache_read": 0.20, "output": 20.00}

TIERS = ["Lookup", "Inference", "Difficult"]
ANSWER_TYPES = ["Answerable", "Absent", "Near-miss", "False premise"]


def cost(row: dict) -> float:
    return (int(row["Input Tokens"]) * PRICE["input"] + int(row["Cache Write Tokens"]) * PRICE["cache_write"]
            + int(row["Cache Read Tokens"]) * PRICE["cache_read"] + int(row["Output Tokens"]) * PRICE["output"]) / 1e6


def default_files() -> list[Path]:
    """Cached arm from retrieval/scored; retrieval arms from the frozen pages-given files (top level only:
    the before_flag_check_* and round1_38 subfolders are superseded, local only and gitignored)."""
    return (sorted(SCORED_DIR.glob("results_*_cached_*_scored.csv"))
            + sorted(PAGES_GIVEN_DIR.glob("results_*_retrieval_*_scored.csv"))
            + sorted(PAGES_GIVEN_DIR.glob("results_*_described_*_scored.csv")))


def cache_break_even(rows: list[dict], doc: str) -> list[dict]:
    """Per retrieval arm: how often the full-PDF cache may go cold before retrieval is cheaper per answer.

    Full PDF, warm: arm b's mean per-answer cost with its cache writes priced as cache reads (the cache was
    warm for all but the first call). A cold call adds PDF tokens x (cache write - cache read) price.
    Break-even share of cold calls f: warm + f x cold_extra = retrieval arm's mean cost per answer."""
    b = [r for r in rows if r["Arm"] == "b" and r["Document"] == doc and r.get("Input Tokens", "") != ""]
    if not b:
        return []
    pdf_tokens = max(int(r["Cache Read Tokens"]) + int(r["Cache Write Tokens"]) for r in b)
    warm = statistics.mean(
        (int(r["Input Tokens"]) * PRICE["input"]
         + (int(r["Cache Read Tokens"]) + int(r["Cache Write Tokens"])) * PRICE["cache_read"]
         + int(r["Output Tokens"]) * PRICE["output"]) / 1e6 for r in b)
    cold_extra = pdf_tokens * (PRICE["cache_write"] - PRICE["cache_read"]) / 1e6
    out = []
    for arm in RETRIEVAL_ARMS:
        group = [r for r in rows if r["Arm"] == arm and r["Document"] == doc and r.get("Input Tokens", "") != ""]
        if not group:
            continue
        per_answer = statistics.mean(cost(r) for r in group)
        f = (per_answer - warm) / cold_extra
        out.append({
            "Document": DOC_LABELS[doc], "Retrieval arm": ARM_NAMES[arm],
            "Retrieval $/answer": f"{per_answer:.4f}", "Full PDF warm $/answer": f"{warm:.4f}",
            "Cold-call extra ($)": f"{cold_extra:.3f}",
            "Break-even": ("retrieval always cheaper" if f <= 0 else
                           f"1 cold call in {1 / f:.0f} ({100 * f:.1f}%)"),
        })
    return out


def pct(rows: list[dict]) -> str:
    if not rows:
        return "-"
    correct = sum(r["Correctness"] == "Correct" for r in rows)
    return f"{100 * correct / len(rows):.0f}% ({correct}/{len(rows)})"


def mean(values: list[float]) -> str:
    return f"{statistics.mean(values):,.0f}" if values else "-"


def p90(values: list[float]) -> float:
    return statistics.quantiles(values, n=10)[-1] if len(values) >= 2 else values[0]


def load_new(paths: list[Path]) -> list[dict]:
    rows = []
    for path in paths:
        _, file_rows = read_csv(path)
        for r in file_rows:
            r["Arm"] = ARM_FOR_CONDITION[r["Condition"]]
            r["Results File"] = path.name
        rows += file_rows
    return rows


def load_a0(keys: set[tuple[str, str]]) -> list[dict]:
    rows = []
    for path in A0_FILES:
        _, file_rows = read_csv(path)
        for r in file_rows:
            if (r["Document"], r["ID"].strip()) in keys:
                r["Arm"] = "a0"
                r["Results File"] = path.name.replace("_scored", "")
                rows.append(r)
    return rows


def final_reviewed(keys: set[tuple[str, str]]) -> dict[str, list[dict]]:
    """Human-reviewed final labels for a0, by document (reference only)."""
    if not FINAL_SCORES.exists():
        return {}
    _, rows = read_csv(FINAL_SCORES)
    a0_names = {p.name.replace("_scored", "") for p in A0_FILES}
    out = defaultdict(list)
    for r in rows:
        if r["Results File"] in a0_names:
            doc = "easyreadstrategy.pdf" if "easyread" in r["Results File"] else "strategy.pdf"
            if (doc, r["ID"].strip()) in keys:
                out[doc].append(r)
    return out


def summarise(rows: list[dict], doc_label: str, arm: str, reviewed: list[dict] | None) -> dict:
    graded = [r for r in rows if r.get("Correctness") in ("Correct", "Partially correct", "Incorrect")]
    ungraded = arm == "a"
    out = {
        "Document": doc_label, "Arm": ARM_NAMES[arm], "Grader": GRADER[arm], "Answers": len(rows),
        "Grader errors": "" if ungraded else len(rows) - len(graded),
        "Correct": pct(graded),
        "Partially correct": sum(r["Correctness"] == "Partially correct" for r in graded),
        "Incorrect": sum(r["Correctness"] == "Incorrect" for r in graded),
    }
    for tier in TIERS:
        out[tier] = pct([r for r in graded if r["Tier"] == tier])
    for answer_type in ANSWER_TYPES:
        out[answer_type] = pct([r for r in graded if r["Answer Type"] == answer_type])
    out["Correct (human-reviewed, ref)"] = pct(reviewed) if reviewed else ""
    if ungraded:
        for key in ["Correct", "Partially correct", "Incorrect", *TIERS, *ANSWER_TYPES]:
            out[key] = "not graded"

    measured = [r for r in rows if r.get("Input Tokens", "") != ""]
    if measured:
        latencies = [float(r["Latency (s)"]) for r in measured]
        costs = [cost(r) for r in measured]
        out.update({
            "Avg input": mean([int(r["Input Tokens"]) for r in measured]),
            "Avg cache write": mean([int(r["Cache Write Tokens"]) for r in measured]),
            "Avg cache read": mean([int(r["Cache Read Tokens"]) for r in measured]),
            "Avg output": mean([int(r["Output Tokens"]) for r in measured]),
            "Cost/answer ($)": f"{statistics.mean(costs):.4f}",
            "Total cost ($)": f"{sum(costs):.2f}",
            "Median latency (s)": f"{statistics.median(latencies):.1f}",
            "p90 latency (s)": f"{p90(latencies):.1f}",
        })
    return out


def markdown_table(rows: list[dict], columns: list[str]) -> list[str]:
    lines = ["| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)]
    for r in rows:
        cells = (" ".join(str(r.get(c, "")).split()).replace("|", "\\|") for c in columns)
        lines.append("| " + " | ".join(cells) + " |")
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare conditions")
    parser.add_argument("--files", nargs="*", help="Scored files (default: cached arm from retrieval/scored, "
                                                       "retrieval arms from scored_pages_given/)")
    parser.add_argument("--cost-only", nargs="*",
                        help="Ungraded results files, for tokens/cost/latency only "
                             "(default: retrieval/results/*_nocache_*.csv)")
    parser.add_argument("--out", default="comparison", help="Output name, without extension")
    args = parser.parse_args()

    paths = [Path(p).resolve() for p in args.files] if args.files else default_files()
    cost_paths = ([Path(p).resolve() for p in args.cost_only] if args.cost_only is not None
                  else sorted(RESULTS_DIR.glob("results_*_nocache_*.csv")))
    new = load_new(paths)
    keys = {(r["Document"], r["ID"].strip()) for r in new}  # graded questions; a0 is matched to these
    rows = load_a0(keys) + new + load_new(cost_paths)
    paths = paths + cost_paths
    subtypes = load_subtypes()
    for r in rows:
        r["Answer Type"] = subtypes[(r["Document"], r["ID"].strip())]["Answer Type"]
    reviewed = final_reviewed(keys)

    docs = [d for d in DOC_LABELS if any(r["Document"] == d for r in rows)]
    arms = [a for a in ARM_NAMES if any(r["Arm"] == a for r in rows)]
    table = []
    for doc in docs + ["All"]:
        for arm in arms:
            group = [r for r in rows if r["Arm"] == arm and (doc == "All" or r["Document"] == doc)]
            # An "All" row only for arms run on every document (d ran on Easy Read only).
            if not group or (doc == "All" and {r["Document"] for r in group} != set(docs)):
                continue
            ref = None
            if arm == "a0":
                ref = [x for d in (docs if doc == "All" else [doc]) for x in reviewed.get(d, [])]
            table.append(summarise(group, DOC_LABELS.get(doc, "All"), arm, ref))

    columns = list(dict.fromkeys(c for r in table for c in r))
    write_csv(RETRIEVAL_DIR / f"{args.out}.csv", columns, table)

    md = ["# Retrieval comparison", "",
          f"Source files: {', '.join(p.name for p in paths)}", "",
          "Accuracy uses the AI grader's final labels for every arm. Retrieval arms (c, d) use the frozen "
          "pages-given grading (grader, flag check, overrides, scoring.md cap and Q8 rule; see NEXT_STEPS.md); "
          "full-PDF arms (a0, b) use the standard grader, so labels across the two groups are not strictly "
          "comparable. The human-reviewed column applies to a0 only. "
          "Output tokens are billed tokens and include thinking; a0 has no usage or latency logs.", "",
          f"Prices ($/MTok, Opus 5.5): input {PRICE['input']}, cache write {PRICE['cache_write']}, "
          f"cache read {PRICE['cache_read']}, output {PRICE['output']}.", ""]
    acc_cols = ["Document", "Arm", "Grader", "Answers", "Grader errors", "Correct", "Partially correct", "Incorrect",
                "Correct (human-reviewed, ref)"]
    md += ["## Accuracy", ""] + markdown_table(table, acc_cols) + [""]
    md += ["## Correct by tier and answer type", ""] + markdown_table(
        table, ["Document", "Arm", *TIERS, *ANSWER_TYPES]) + [""]
    md += ["## Tokens, cost and latency (per call)", ""] + markdown_table(
        [r for r in table if "Avg input" in r],
        ["Document", "Arm", "Avg input", "Avg cache write", "Avg cache read", "Avg output",
         "Cost/answer ($)", "Total cost ($)", "Median latency (s)", "p90 latency (s)"]) + [""]

    breaks = [x for doc in docs for x in cache_break_even(rows, doc)]
    if breaks:
        md += ["## Cache break-even: when does retrieval cost less than the cached full PDF?", "",
               "Arm b's cache was warm for every call but the first, so its measured cost is close to the warm "
               "cost. The cache expires after 5 minutes without use; each cold call writes the whole PDF again. "
               "*Break-even* is the share of cold full-PDF calls above which the retrieval arm is cheaper per "
               "answer. Retrieval arms are not cached (each question sends different pages).", ""]
        md += markdown_table(breaks, list(breaks[0])) + [""]

    # Arm a ran on a sample of questions: compare all measured arms on that same sample.
    sample = {(r["Document"], r["ID"].strip()) for r in rows if r["Arm"] == "a"}
    if sample:
        same = []
        for doc in docs + ["All"]:
            for arm in ["a", "b", *RETRIEVAL_ARMS]:
                group = [r for r in rows if r["Arm"] == arm and (r["Document"], r["ID"].strip()) in sample
                         and (doc == "All" or r["Document"] == doc)]
                if group and not (doc == "All" and {r["Document"] for r in group} != set(docs)):
                    same.append(summarise(group, DOC_LABELS.get(doc, "All"), arm, None))
        md += ["## Tokens, cost and latency on arm a's sample questions only", "",
               "Arm a was run once on a sample of questions per document; the other rows here use the same "
               "questions (all their runs), so the comparison is like for like.", ""]
        md += markdown_table(same, ["Document", "Arm", "Answers", "Avg input", "Avg cache write", "Avg cache read",
                                    "Avg output", "Cost/answer ($)", "Median latency (s)",
                                    "p90 latency (s)"]) + [""]

    # Retrieval diagnosis: was a wrong answer a retrieval miss or a reasoning error?
    misses = [r for r in rows if r["Arm"] in RETRIEVAL_ARMS and r["Correctness"] != "Correct"]
    md += ["## Retrieval arms: answers not scored Correct", "",
           "Gold Hit = no means none of the answer's pages were retrieved (retrieval miss). "
           "yes means at least one was (reasoning error, or the answer needed more pages than were sent: "
           "see Coverage). n/a means the question has no gold page (absent or false premise).", ""]
    if misses:
        md += markdown_table(
            [{**r, "Document": DOC_LABELS[r["Document"]], "Arm": r["Arm"],
              "Grader Reason": " ".join(r.get("Grader Reason", "").split())} for r in misses],
            ["Document", "Arm", "ID", "Run", "Answer Type", "Correctness", "Adjustment", "Retrieved Pages", "Gold Pages",
             "Gold Hit", "Gold Coverage", "Grader Reason"])
    else:
        md.append("None.")
    md.append("")
    c_rows = [r for r in rows if r["Arm"] in RETRIEVAL_ARMS]
    if c_rows:
        md += ["### Retrieval per question", ""]
        seen = {}
        for r in c_rows:
            key = (r["Document"], r["Arm"], r["ID"])
            seen.setdefault(key, {"Document": DOC_LABELS[r["Document"]], "Arm": r["Arm"], "ID": r["ID"],
                                  "Answer Type": r["Answer Type"],
                                  "Retrieved Pages": r["Retrieved Pages"], "BM25 Scores": r["BM25 Scores"],
                                  "Gold Pages": r["Gold Pages"], "Gold Hit": r["Gold Hit"],
                                  "Gold Coverage": r["Gold Coverage"], "Labels": []})
            seen[key]["Labels"].append(r["Correctness"])
        for v in seen.values():
            v["Labels"] = ", ".join(v["Labels"])
        md += markdown_table(list(seen.values()), ["Document", "Arm", "ID", "Answer Type", "Retrieved Pages", "BM25 Scores",
                                                   "Gold Pages", "Gold Hit", "Gold Coverage", "Labels"]) + [""]

    # Run-to-run variance: cached rerun (b, same setup as the original) against the original v2 results (a0).
    if "b" in arms and "a0" in arms:
        labels = defaultdict(lambda: defaultdict(list))
        for r in rows:
            if r["Arm"] in ("b", "a0"):
                labels[(r["Document"], r["ID"].strip())][r["Arm"]].append(r["Correctness"])
        var_rows, same = [], 0
        for (doc, qid), arm_labels in sorted(labels.items(), key=lambda kv: (kv[0][0], int(kv[0][1]))):
            # Same distinct labels (runs can differ in number, e.g. a test run with --runs 1).
            match = set(arm_labels["b"]) == set(arm_labels["a0"])
            same += match
            var_rows.append({"Document": DOC_LABELS[doc], "ID": qid, "a0": ", ".join(arm_labels["a0"]),
                             "b": ", ".join(arm_labels["b"]), "Same labels": "yes" if match else "**no**"})
        md += ["## Run-to-run variance: b (new, cached) vs a0 (original v2, same setup)", "",
               f"Questions where b and a0 have the same distinct correctness labels: {same}/{len(var_rows)}", ""]
        md += markdown_table(var_rows, ["Document", "ID", "a0", "b", "Same labels"]) + [""]

    out_md = RETRIEVAL_DIR / f"{args.out}.md"
    out_md.write_text("\n".join(md), encoding="utf-8")
    print(f"Saved {RETRIEVAL_DIR / (args.out + '.csv')} and {out_md}")


if __name__ == "__main__":
    main()

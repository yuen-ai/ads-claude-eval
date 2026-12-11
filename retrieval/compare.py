"""Comparison table: accuracy by question type, tokens, cost and latency per condition.

Arms:
    a0  existing prompt_v2 results (full PDF, cached), grader labels from scored/ (accuracy only)
    a   full PDF, no cache        (retrieval/scored, Condition = nocache)
    b   full PDF, cached          (Condition = cached)
    c   top-3 BM25 pages as a PDF (Condition = retrieval)

a0 is restricted to the (document, question) pairs present in the new results, so a test run on
5 questions compares against the same 5 questions.

Usage (from the repo root):
    ./.venv/bin/python retrieval/compare.py                     # every file in retrieval/scored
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
ARM_FOR_CONDITION = {"nocache": "a", "cached": "b", "retrieval": "c"}
ARM_NAMES = {
    "a0": "a0 existing v2 (PDF, cached)",
    "a": "a full PDF, no cache (sample, not graded)",
    "b": "b full PDF, cached",
    "c": "c top-3 pages",
}

# Claude Opus 5.5, $ per million tokens (claude-api skill pricing table, cached 2026-11-03).
# Check against the current pricing page before quoting costs.
PRICE = {"input": 4.00, "cache_write": 5.00, "cache_read": 0.20, "output": 20.00}

TIERS = ["Lookup", "Inference", "Difficult"]
ANSWER_TYPES = ["Answerable", "Absent", "Near-miss", "False premise"]


def cost(row: dict) -> float:
    return (int(row["Input Tokens"]) * PRICE["input"] + int(row["Cache Write Tokens"]) * PRICE["cache_write"]
            + int(row["Cache Read Tokens"]) * PRICE["cache_read"] + int(row["Output Tokens"]) * PRICE["output"]) / 1e6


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
        "Document": doc_label, "Arm": ARM_NAMES[arm], "Answers": len(rows),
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
        lines.append("| " + " | ".join(str(r.get(c, "")) for c in columns) + " |")
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare conditions")
    parser.add_argument("--files", nargs="*", help="Scored files (default: all in retrieval/scored)")
    parser.add_argument("--cost-only", nargs="*",
                        help="Ungraded results files, for tokens/cost/latency only "
                             "(default: retrieval/results/*_nocache_*.csv)")
    parser.add_argument("--out", default="comparison", help="Output name, without extension")
    args = parser.parse_args()

    paths = [Path(p).resolve() for p in args.files] if args.files else sorted(SCORED_DIR.glob("*_scored.csv"))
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
            if not group:
                continue
            ref = None
            if arm == "a0":
                ref = [x for d in (docs if doc == "All" else [doc]) for x in reviewed.get(d, [])]
            table.append(summarise(group, DOC_LABELS.get(doc, "All"), arm, ref))

    columns = list(dict.fromkeys(c for r in table for c in r))
    write_csv(RETRIEVAL_DIR / f"{args.out}.csv", columns, table)

    md = ["# Retrieval comparison", "",
          f"Source files: {', '.join(p.name for p in paths)}", "",
          "Accuracy uses the AI grader's labels for every arm. The human-reviewed column applies to a0 only. "
          "Output tokens are billed tokens and include thinking; a0 has no usage or latency logs.", "",
          f"Prices ($/MTok, Opus 5.5): input {PRICE['input']}, cache write {PRICE['cache_write']}, "
          f"cache read {PRICE['cache_read']}, output {PRICE['output']}.", ""]
    acc_cols = ["Document", "Arm", "Answers", "Grader errors", "Correct", "Partially correct", "Incorrect",
                "Correct (human-reviewed, ref)"]
    md += ["## Accuracy", ""] + markdown_table(table, acc_cols) + [""]
    md += ["## Correct by tier and answer type", ""] + markdown_table(
        table, ["Document", "Arm", *TIERS, *ANSWER_TYPES]) + [""]
    md += ["## Tokens, cost and latency (per call)", ""] + markdown_table(
        [r for r in table if "Avg input" in r],
        ["Document", "Arm", "Avg input", "Avg cache write", "Avg cache read", "Avg output",
         "Cost/answer ($)", "Total cost ($)", "Median latency (s)", "p90 latency (s)"]) + [""]

    # Arm a ran on a sample of questions: compare all measured arms on that same sample.
    sample = {(r["Document"], r["ID"].strip()) for r in rows if r["Arm"] == "a"}
    if sample:
        same = []
        for doc in docs + ["All"]:
            for arm in ["a", "b", "c"]:
                group = [r for r in rows if r["Arm"] == arm and (r["Document"], r["ID"].strip()) in sample
                         and (doc == "All" or r["Document"] == doc)]
                if group:
                    same.append(summarise(group, DOC_LABELS.get(doc, "All"), arm, None))
        md += ["## Tokens, cost and latency on arm a's sample questions only", "",
               "Arm a was run once on a sample of questions per document; b and c rows here use the same "
               "questions (all their runs), so the comparison is like for like.", ""]
        md += markdown_table(same, ["Document", "Arm", "Answers", "Avg input", "Avg cache write", "Avg cache read",
                                    "Avg output", "Cost/answer ($)", "Median latency (s)",
                                    "p90 latency (s)"]) + [""]

    # Retrieval diagnosis: was a wrong answer a retrieval miss or a reasoning error?
    misses = [r for r in rows if r["Arm"] == "c" and r["Correctness"] != "Correct"]
    md += ["## Retrieval arm: answers not scored Correct", "",
           "Gold Hit = no means none of the answer's pages were retrieved (retrieval miss). "
           "yes means at least one was (reasoning error, or the answer needed more pages than were sent: "
           "see Coverage). n/a means the question has no gold page (absent or false premise).", ""]
    if misses:
        md += markdown_table(
            [{**r, "Document": DOC_LABELS[r["Document"]]} for r in misses],
            ["Document", "ID", "Run", "Answer Type", "Correctness", "Retrieved Pages", "Gold Pages",
             "Gold Hit", "Gold Coverage", "Grader Reason"])
    else:
        md.append("None.")
    md.append("")
    c_rows = [r for r in rows if r["Arm"] == "c"]
    if c_rows:
        md += ["### Retrieval per question", ""]
        seen = {}
        for r in c_rows:
            key = (r["Document"], r["ID"])
            seen.setdefault(key, {"Document": DOC_LABELS[r["Document"]], "ID": r["ID"], "Answer Type": r["Answer Type"],
                                  "Retrieved Pages": r["Retrieved Pages"], "BM25 Scores": r["BM25 Scores"],
                                  "Gold Pages": r["Gold Pages"], "Gold Hit": r["Gold Hit"],
                                  "Gold Coverage": r["Gold Coverage"], "Labels": []})
            seen[key]["Labels"].append(r["Correctness"])
        for v in seen.values():
            v["Labels"] = ", ".join(v["Labels"])
        md += markdown_table(list(seen.values()), ["Document", "ID", "Answer Type", "Retrieved Pages", "BM25 Scores",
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

"""Retrieval recall from saved results. No API calls.

Per document: recall@3 over questions with gold pages (any gold page retrieved, and all gold pages
retrieved), how many questions have more than TOP_K gold pages, and for each answer not scored
Correct, the rank of the best-ranked gold page, both in the saved top 3 and among all indexed pages
(BM25 re-ranked locally).

Gold pages come from common.gold_pages (the override in question_subtypes.csv, else the Source
column, parsed by parse_pages). Retrieval is deterministic, so recall is counted per question.

Usage (from the repo root):
    ./.venv/bin/python retrieval/recall.py                      # latest retrieval file per document
    ./.venv/bin/python retrieval/recall.py --files retrieval/scored/A_scored.csv ...

Writes retrieval/recall.md (default out: recall).
"""

import argparse
from collections import defaultdict
from pathlib import Path

from common import DOC_LABELS, DOCUMENTS, RETRIEVAL_DIR, ROOT, SCORED_DIR, TOP_K, gold_pages, load_subtypes
from pages import build_pages
from retrieve import PageRetriever
from score_eval import read_csv


def page_list(cell: str) -> list[int]:
    return [int(x) for x in cell.split(";") if x.strip()]


def latest_per_document() -> list[Path]:
    """The most recent scored retrieval file for each document (file names start with a timestamp)."""
    latest = {}
    for path in sorted(SCORED_DIR.glob("results_*_retrieval_*_scored.csv")):
        _, rows = read_csv(path)
        if rows:
            latest[rows[0]["Document"]] = path
    return [latest[d] for d in DOCUMENTS if d in latest]


def markdown_table(rows: list[dict], columns: list[str]) -> list[str]:
    lines = ["| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)]
    for r in rows:
        lines.append("| " + " | ".join(str(r.get(c, "")) for c in columns) + " |")
    return lines


def report_document(path: Path, subtypes: dict) -> tuple[dict, list[str]]:
    _, rows = read_csv(path)
    doc = rows[0]["Document"]
    label = DOC_LABELS[doc]
    _, questions = read_csv(ROOT / DOCUMENTS[doc])
    questions = {q["ID"].strip(): q for q in questions}
    indexed = {p["page"] for p in build_pages(doc) if p["indexed"]}
    retriever = PageRetriever(doc)

    by_question = defaultdict(list)
    for r in rows:
        by_question[r["ID"].strip()].append(r)

    notes = []
    with_gold = any_hit = all_hit = over_k = 0
    for qid, q_rows in by_question.items():
        retrieved_sets = {r["Retrieved Pages"] for r in q_rows}
        if len(retrieved_sets) > 1:
            notes.append(f"Q{qid}: runs retrieved different pages ({', '.join(sorted(retrieved_sets))}); first run used.")
        retrieved = page_list(q_rows[0]["Retrieved Pages"])
        gold = gold_pages(doc, questions[qid], subtypes)
        if page_list(q_rows[0]["Gold Pages"]) != gold:
            notes.append(f"Q{qid}: saved gold pages {q_rows[0]['Gold Pages'] or '(none)'} differ from "
                         f"gold_pages() {gold}; gold_pages() used.")
        if not gold:
            continue
        with_gold += 1
        any_hit += bool(set(gold) & set(retrieved))
        all_hit += set(gold) <= set(retrieved)
        over_k += len(gold) > TOP_K
        unindexed = [g for g in gold if g not in indexed]
        if unindexed:
            notes.append(f"Q{qid}: gold page(s) {unindexed} are not indexed, so retrieval can never return them.")

    def pct(n: int) -> str:
        return f"{n}/{with_gold} ({100 * n / with_gold:.0f}%)" if with_gold else "-"

    summary = {
        "Document": label, "Questions": len(by_question), "With gold pages": with_gold,
        f"Any gold in top {TOP_K}": pct(any_hit), f"All gold in top {TOP_K}": pct(all_hit),
        f"More than {TOP_K} gold pages": over_k,
    }

    # Ranks for answers not scored Correct, one row per question.
    miss_rows = []
    for qid, q_rows in sorted(by_question.items(), key=lambda kv: int(kv[0])):
        bad = [r["Correctness"] for r in q_rows if r["Correctness"] != "Correct"]
        if not bad:
            continue
        q = questions[qid]
        gold = gold_pages(doc, q, subtypes)
        retrieved = page_list(q_rows[0]["Retrieved Pages"])
        counts = defaultdict(int)
        for c in bad:
            counts[c] += 1
        row = {
            "ID": qid, "Answer Type": subtypes[(doc, qid)]["Answer Type"],
            "Not Correct": ", ".join(f"{c} ×{n}" for c, n in counts.items()),
            "Gold Pages": ";".join(map(str, gold)) or "-", "Retrieved": ";".join(map(str, retrieved)),
        }
        if not gold:
            row.update({f"Best gold rank (top {TOP_K})": "n/a", "Best gold rank (all pages)": "n/a",
                        "Best gold BM25 score": "", f"Rank {TOP_K} score": ""})
        else:
            in_top = [i + 1 for i, p in enumerate(retrieved) if p in gold]
            full = retriever.retrieve(q["Question"], k=len(retriever.pages))
            full_ranks = [(i + 1, s) for i, (p, s) in enumerate(zip(full.pages, full.scores)) if p in gold]
            row.update({
                f"Best gold rank (top {TOP_K})": in_top[0] if in_top else "not retrieved",
                "Best gold rank (all pages)": (f"{full_ranks[0][0]} of {len(full.pages)}"
                                               if full_ranks else "not indexed"),
                "Best gold BM25 score": f"{full_ranks[0][1]:.2f}" if full_ranks else "",
                f"Rank {TOP_K} score": f"{full.scores[TOP_K - 1]:.2f}",
            })
        miss_rows.append(row)

    md = [f"## {label} ({path.name})", ""]
    if miss_rows:
        md += markdown_table(miss_rows, [
            "ID", "Answer Type", "Not Correct", "Gold Pages", "Retrieved",
            f"Best gold rank (top {TOP_K})", "Best gold rank (all pages)", "Best gold BM25 score",
            f"Rank {TOP_K} score"])
    else:
        md.append("Every answer was scored Correct.")
    md.append("")
    if notes:
        md += ["Notes:", ""] + [f"- {n}" for n in notes] + [""]
    return summary, md


def main() -> None:
    parser = argparse.ArgumentParser(description="Recall@k of the retrieval arm, from saved results")
    parser.add_argument("--files", nargs="*", help="Scored retrieval files (default: latest per document)")
    parser.add_argument("--out", default="recall", help="Output name, without extension")
    args = parser.parse_args()

    paths = [Path(p).resolve() for p in args.files] if args.files else latest_per_document()
    if not paths:
        parser.error(f"no scored retrieval files in {SCORED_DIR}")

    subtypes = load_subtypes()
    summaries, sections = [], []
    for path in paths:
        summary, md = report_document(path, subtypes)
        summaries.append(summary)
        sections += md

    md = [
        "# Retrieval recall", "",
        f"Recall@{TOP_K} counts questions with at least one gold page (Absent and False premise questions "
        "without a gold page are left out). Retrieval is deterministic, so each question counts once, not once per run. "
        "Gold pages come from `gold_pages()` (override in `question_subtypes.csv`, else the Source column).", "",
        "## Recall", "",
    ]
    md += markdown_table(summaries, list(summaries[0])) + [""]
    md += [
        "## Rank of the best gold page, for answers not scored Correct", "",
        f"*Best gold rank (top {TOP_K})* is from the saved retrieved pages. *Best gold rank (all pages)* re-ranks "
        "every indexed page with BM25 locally (no API calls) to show where a missed gold page landed. "
        f"*Rank {TOP_K} score* is the score of the last page that was sent; a gold page with the same score lost "
        "on the tie-break (page order).", "",
    ]
    md += sections

    out = RETRIEVAL_DIR / f"{args.out}.md"
    out.write_text("\n".join(md), encoding="utf-8")
    print(f"Saved {out}")


if __name__ == "__main__":
    main()

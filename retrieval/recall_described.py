"""Recall of the described-pages index next to the existing BM25 index. No API calls.

Four page rankings per question:
    bm25                  existing index (retrieve.PageRetriever): section titles + page text
    bm25 same pages       the same text, over the described index's page set (control: shows how much
                          comes from indexing more pages rather than from the descriptions)
    described             description (with its Pictures line) + section titles + page text
    described, no pics    the same without the description's Pictures line

Reports, per document: recall@3 over questions with gold pages (any gold page in the top 3, all gold
pages in the top 3), questions with more than 3 gold pages, and per question the top 3 and the rank of
the best-ranked gold page among all indexed pages. Run describe.py first.

Usage (from the repo root):
    ./.venv/bin/python retrieval/recall_described.py

Writes retrieval/recall_described.md.
"""

import argparse

from common import DOC_LABELS, DOCUMENTS, RETRIEVAL_DIR, ROOT, TOP_K, gold_pages, load_subtypes
from describe import DescribedPageRetriever
from pages import CONTENTS, build_pages
from rank_bm25 import BM25Okapi
from retrieve import Retrieved, tokenize
from recall import latest_per_document, markdown_table
from retrieve import PageRetriever
from score_eval import read_csv

class SamePagesRetriever:
    """Existing index text over every page except the contents page: the described index's page set."""

    def __init__(self, doc: str):
        self.pages = [p for p in build_pages(doc) if p["page"] != CONTENTS[doc]["page"]]
        self.bm25 = BM25Okapi([tokenize(p["index_text"]) for p in self.pages])

    def retrieve(self, question: str, k: int = TOP_K) -> Retrieved:
        scores = self.bm25.get_scores(tokenize(question))
        ranked = sorted(range(len(self.pages)), key=lambda i: (-scores[i], self.pages[i]["page"]))[:k]
        return Retrieved([self.pages[i]["page"] for i in ranked], [float(scores[i]) for i in ranked])


ARMS = {
    "bm25": ("BM25 (existing)", lambda doc: PageRetriever(doc)),
    "same": ("BM25, same pages as described (control)", SamePagesRetriever),
    "desc": ("Described + Pictures line", lambda doc: DescribedPageRetriever(doc, pictures=True)),
    "nopics": ("Described, no Pictures line", lambda doc: DescribedPageRetriever(doc, pictures=False)),
}


def best_rank(retriever, question: str, gold: list[int]) -> tuple[list[int], str]:
    """Top TOP_K pages, and the best gold page's rank among all indexed pages."""
    full = retriever.retrieve(question, k=len(retriever.pages))
    ranks = [i + 1 for i, p in enumerate(full.pages) if p in gold]
    return full.pages[:TOP_K], (str(ranks[0]) if ranks else "not indexed")


def main() -> None:
    parser = argparse.ArgumentParser(description="Recall of the described-pages index vs the existing BM25 index")
    parser.add_argument("--out", default="recall_described", help="Output name, without extension")
    args = parser.parse_args()

    subtypes = load_subtypes()
    # Labels from the existing retrieval arm, for reference: which questions it got wrong.
    labels = {}
    for path in latest_per_document():
        _, rows = read_csv(path)
        for r in rows:
            labels.setdefault((r["Document"], r["ID"].strip()), []).append(r["Correctness"])

    summary, sections = [], []
    for doc in DOCUMENTS:
        _, questions = read_csv(ROOT / DOCUMENTS[doc])
        retrievers = {key: make(doc) for key, (_, make) in ARMS.items()}
        counts = {key: {"any": 0, "all": 0} for key in ARMS}
        with_gold = over_k = 0
        rows = []
        for q in questions:
            qid = q["ID"].strip()
            gold = gold_pages(doc, q, subtypes)
            if not gold:
                continue
            with_gold += 1
            over_k += len(gold) > TOP_K
            row = {"ID": qid, "Answer Type": subtypes[(doc, qid)]["Answer Type"],
                   "Gold Pages": ";".join(map(str, gold)),
                   "Existing arm labels": ", ".join(
                       "C" if x == "Correct" else "P" if x == "Partially correct" else "I"
                       for x in labels.get((doc, qid), []))}
            for key, r in retrievers.items():
                top, rank = best_rank(r, q["Question"], gold)
                counts[key]["any"] += bool(set(gold) & set(top))
                counts[key]["all"] += set(gold) <= set(top)
                row[f"{key} top {TOP_K}"] = ";".join(map(str, top))
                row[f"{key} rank"] = rank
            rows.append(row)

        def pct(n: int) -> str:
            return f"{n}/{with_gold} ({100 * n / with_gold:.0f}%)" if with_gold else "-"

        for key, (name, _) in ARMS.items():
            summary.append({
                "Document": DOC_LABELS[doc], "Index": name,
                "Pages indexed": len(retrievers[key].pages),
                f"Any gold in top {TOP_K}": pct(counts[key]["any"]),
                f"All gold in top {TOP_K}": pct(counts[key]["all"]),
                f"Questions with more than {TOP_K} gold pages": over_k,
            })

        columns = ["ID", "Answer Type", "Gold Pages", "Existing arm labels"]
        for key in ARMS:
            columns += [f"{key} top {TOP_K}", f"{key} rank"]
        sections += [f"## {DOC_LABELS[doc]}: per question", ""] + markdown_table(rows, columns) + [""]

    md = [
        "# Retrieval recall: described pages vs existing BM25", "",
        f"Recall@{TOP_K} counts questions with at least one gold page; Absent and False premise questions "
        "without one are left out. Gold pages come from `gold_pages()`. Retrieval is deterministic, so each "
        "question counts once. No answering calls were made.", "",
        "- **BM25 (existing)**: section titles + page text; pages under 10 words and the contents page are not indexed.",
        "- **BM25, same pages as described (control)**: the existing index text over the described index's "
        "page set, so the difference between this row and the described rows is the descriptions' own effect.",
        "- **Described + Pictures line**: Claude's page description + section titles + page text; every page "
        "except the contents page.",
        "- **Described, no Pictures line**: the same, with the description's Pictures line removed.", "",
        "## Recall", "",
    ]
    md += markdown_table(summary, list(summary[0])) + [""]
    md += [
        "Per-question columns: *top 3* in rank order; *rank* is the best gold page's rank among all indexed pages. "
        "Existing arm labels: C = Correct, P = Partially correct, I = Incorrect, one per run of the existing "
        "BM25 retrieval arm (answers were not rerun for the described index).", "",
        "Column keys: `bm25` = BM25 (existing), `same` = BM25 same pages (control), `desc` = Described + Pictures line, "
        "`nopics` = Described, no Pictures line.", "",
    ]
    md += sections

    out = RETRIEVAL_DIR / f"{args.out}.md"
    out.write_text("\n".join(md), encoding="utf-8")
    print(f"Saved {out}")


if __name__ == "__main__":
    main()

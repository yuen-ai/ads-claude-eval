"""Shared paths and helpers for the retrieval comparison."""

import csv
import sys
from pathlib import Path

RETRIEVAL_DIR = Path(__file__).resolve().parent
ROOT = RETRIEVAL_DIR.parent
# The parent folder holds run_eval.py and score_eval.py, which these scripts reuse.
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

INDEX_DIR = RETRIEVAL_DIR / "index"
RESULTS_DIR = RETRIEVAL_DIR / "results"
SCORED_DIR = RETRIEVAL_DIR / "scored"
SUBTYPES_FILE = RETRIEVAL_DIR / "question_subtypes.csv"

DOCUMENTS = {
    "strategy.pdf": "questions.csv",
    "easyreadstrategy.pdf": "easyreadquestions.csv",
}
DOC_LABELS = {"strategy.pdf": "Standard", "easyreadstrategy.pdf": "Easy Read"}

TOP_K = 3


def load_subtypes() -> dict[tuple[str, str], dict]:
    """Rows of question_subtypes.csv keyed by (document, question ID)."""
    with open(SUBTYPES_FILE, encoding="utf-8-sig", newline="") as f:
        return {(r["Document"], r["ID"].strip()): r for r in csv.DictReader(f)}


def gold_pages(doc: str, q: dict, subtypes: dict) -> list[int]:
    """Pages holding the answer: the override in question_subtypes.csv if set, else the Source column."""
    row = subtypes.get((doc, q["ID"].strip()), {})
    return parse_pages(row.get("Gold Pages Override") or q["Source"])


def parse_pages(source: str) -> list[int]:
    """Gold pages from a Source cell, e.g. '9-13', '13, 36', '18-20, 40'. Empty -> []."""
    pages: list[int] = []
    for part in source.replace(";", ",").split(","):
        part = part.strip().replace("–", "-")
        if not part:
            continue
        if "-" in part:
            lo, hi = part.split("-", 1)
            pages.extend(range(int(lo), int(hi) + 1))
        else:
            pages.append(int(part))
    return pages

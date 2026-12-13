"""Build the page index used for retrieval, and a report to check it. No API calls.

Each PDF page is one retrieval unit. Its extracted text is used only to rank pages with BM25;
Claude is sent the pages themselves (text and pictures), see retrieve.py.

Usage:
    ./.venv/bin/python retrieval/pages.py

Writes retrieval/index/<doc>_pages.jsonl and retrieval/index/extraction_report.md.
"""

import csv
import json
import re
from functools import lru_cache

from pypdf import PdfReader

from common import DOC_LABELS, DOCUMENTS, INDEX_DIR, ROOT, TOP_K, gold_pages, load_subtypes

# Per document: the contents page (PDF page number) and the offset from printed page to PDF page.
CONTENTS = {
    "strategy.pdf": {"page": 5, "offset": 6},
    "easyreadstrategy.pdf": {"page": 4, "offset": 0},
}
# Pages with fewer words than this (titles, image-only pages, doc codes) are not indexed.
MIN_WORDS = 10

HEADER_PATTERNS = [
    re.compile(r"^\s*Summary of Australia.s Disability Strategy\s+\d+\s*$"),  # Std, odd pages
    re.compile(r"^\s*\d{1,2}\s{2,}\S.*$"),                                    # Std, even pages: "4  Outcome Areas"
    re.compile(r"^\s*Page \d+\s*$"),                                          # Easy Read
]
DOT_LEADER = re.compile(r"(\s?\.){4,}")
CONTENTS_LINE = re.compile(r"^(?P<title>.*?\S)\s*(?:(?:\s?\.){4,}\s*|\s+)(?P<page>\d{1,2})\s*$")


def clean(text: str) -> str:
    lines = text.splitlines()
    first = next((i for i, line in enumerate(lines) if line.strip()), None)
    out = []
    for i, line in enumerate(lines):
        # Running headers: Std headers are on the first line; Easy Read "Page N" can be anywhere.
        if any(p.match(line) for p in HEADER_PATTERNS[2:]):
            continue
        if i == first and any(p.match(line) for p in HEADER_PATTERNS[:2]):
            continue
        line = DOT_LEADER.sub(" ", line).strip()
        if line:
            out.append(line)
    return "\n".join(out)


def contents_entries(reader: PdfReader, doc: str) -> list[tuple[int, str]]:
    """(PDF start page, section title) for each line of the contents page, in order."""
    cfg = CONTENTS[doc]
    entries = []
    for line in (reader.pages[cfg["page"] - 1].extract_text() or "").splitlines():
        line = line.strip()
        m = CONTENTS_LINE.match(line)
        if not m or line.lower().startswith(("page ", "what’s in this guide", "contents")):
            continue
        title = DOT_LEADER.sub(" ", m["title"]).strip()
        entries.append((int(m["page"]) + cfg["offset"], title))
    return entries


def sections_for(page: int, entries: list[tuple[int, str]]) -> list[str]:
    """Sections that start on this page, or else the section continuing from an earlier page."""
    starting = [t for p, t in entries if p == page]
    if starting:
        # Also keep the section the page continues, if the page starts mid-section.
        before = [t for p, t in entries if p < page]
        return ([before[-1]] if before else []) + starting
    before = [t for p, t in entries if p < page]
    return before[-1:] if before else []


@lru_cache(maxsize=None)
def build_pages(doc: str) -> tuple[dict, ...]:
    """One record per PDF page: page, section, indexed, why not indexed, words, images, text."""
    reader = PdfReader(ROOT / doc)
    entries = contents_entries(reader, doc)
    records = []
    for number, page in enumerate(reader.pages, 1):
        raw = page.extract_text() or ""
        text = clean(raw)
        words = len(text.split())
        try:
            images = len(page.images)
        except Exception:  # pypdf can fail on unusual image encodings; the count is only for the report
            images = -1
        if number == CONTENTS[doc]["page"]:
            excluded = "contents page"
        elif words < MIN_WORDS:
            excluded = "no text (image-only)" if words == 0 else f"under {MIN_WORDS} words"
        else:
            excluded = ""
        sections = sections_for(number, entries)
        records.append({
            "page": number,
            "sections": sections,
            "indexed": not excluded,
            "excluded": excluded,
            "words": words,
            "images": images,
            "text": text,
            # BM25 sees the section titles too, so a page continuing a section is found by its heading.
            "index_text": " ".join(sections) + "\n" + text,
        })
    return tuple(records)


def load_questions(doc: str) -> list[dict]:
    with open(ROOT / DOCUMENTS[doc], encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_report() -> None:
    from retrieve import PageRetriever  # imported here: retrieve.py imports this module

    INDEX_DIR.mkdir(exist_ok=True)
    subtypes = load_subtypes()
    lines = ["# Page index: extraction report", "",
             "Each PDF page is one retrieval unit. Text is used only for BM25 ranking; Claude receives the "
             "pages themselves. Flags: pages not indexed, and pages whose text is known to be lossy.", ""]
    for doc in DOCUMENTS:
        pages = build_pages(doc)
        with open(INDEX_DIR / f"{doc.removesuffix('.pdf')}_pages.jsonl", "w", encoding="utf-8") as f:
            for r in pages:
                f.write(json.dumps({k: v for k, v in r.items() if k != "index_text"}, ensure_ascii=False) + "\n")

        indexed = sum(r["indexed"] for r in pages)
        lines += [f"## {DOC_LABELS[doc]} ({doc}): {len(pages)} pages, {indexed} indexed", "",
                  "| Page | Words | Images | Indexed | Section(s) | First words |",
                  "|---:|---:|---:|:--|:--|:--|"]
        for r in pages:
            first = " ".join(r["text"].split()[:10]).replace("|", "/")
            idx = "yes" if r["indexed"] else f"**no**: {r['excluded']}"
            lines.append(f"| {r['page']} | {r['words']} | {r['images']} | {idx} | "
                         f"{' > '.join(r['sections'])} | {first} |")
        lines.append("")

        retriever = PageRetriever(doc)
        lines += [f"### BM25 top {TOP_K} per question ({DOC_LABELS[doc]})", "",
                  "| ID | Tier | Question | Gold pages | Retrieved (rank order) | Scores | Gold hit |",
                  "|---:|:--|:--|:--|:--|:--|:--|"]
        for q in load_questions(doc):
            hit = retriever.retrieve(q["Question"])
            gold = gold_pages(doc, q, subtypes)
            gold_hit = ("n/a" if not gold else "yes" if set(gold) & set(hit.pages) else "**no**")
            lines.append(f"| {q['ID']} | {q['Tier']} | {q['Question'][:70]} | "
                         f"{', '.join(map(str, gold)) or '-'} | "
                         f"{', '.join(map(str, hit.pages))} | {', '.join(f'{s:.1f}' for s in hit.scores)} | "
                         f"{gold_hit} |")
        lines.append("")

    path = INDEX_DIR / "extraction_report.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Saved {path}")


if __name__ == "__main__":
    write_report()

"""BM25 page retrieval and building a PDF from the retrieved pages.

The extracted page text is used only to rank pages. Claude gets the retrieved pages as a PDF
(a document block built from just those pages), so it sees their pictures as in the full document.
"""

import base64
import io
import re
from dataclasses import dataclass

from pypdf import PdfReader, PdfWriter
from rank_bm25 import BM25Okapi

from common import ROOT, TOP_K
from pages import build_pages

# Small English stopword list; no stemming, so no extra dependency.
STOPWORDS = set("""
a an and are as at be been but by can do does for from had has have how i if in into is it its
of on or that the their them there these this those to was were what when where which who whom
why will with would you your our we us they he she his her not no yes than then so such any all
""".split())
WORD = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> list[str]:
    text = text.lower().replace("’", "'")
    return [w for w in WORD.findall(text) if w not in STOPWORDS]


@dataclass
class Retrieved:
    pages: list[int]      # PDF page numbers, best first
    scores: list[float]


class PageRetriever:
    def __init__(self, doc: str):
        self.doc = doc
        self.pages = [p for p in build_pages(doc) if p["indexed"]]
        self.bm25 = BM25Okapi([tokenize(p["index_text"]) for p in self.pages])

    def retrieve(self, question: str, k: int = TOP_K) -> Retrieved:
        scores = self.bm25.get_scores(tokenize(question))
        # Ties broken by page order, so results are deterministic.
        ranked = sorted(range(len(self.pages)), key=lambda i: (-scores[i], self.pages[i]["page"]))[:k]
        return Retrieved([self.pages[i]["page"] for i in ranked], [float(scores[i]) for i in ranked])


def subset_pdf(doc: str, pages: list[int]) -> bytes:
    """A PDF of just these pages (1-based), in document order."""
    reader = PdfReader(ROOT / doc)
    writer = PdfWriter()
    for number in sorted(pages):
        writer.add_page(reader.pages[number - 1])
    buffer = io.BytesIO()
    writer.write(buffer)
    return buffer.getvalue()


def subset_pdf_b64(doc: str, pages: list[int]) -> str:
    return base64.standard_b64encode(subset_pdf(doc, pages)).decode("ascii")

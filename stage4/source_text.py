"""The source document as text, for the Easy Read assistant (decided 19 Dec 2026: the demo page can send only text).

Each page's text comes from the Stage 2 extraction (retrieval/pages.py: pypdf, running headers removed, so no
printed page numbers are left). Each page starts with a "[Page N]" marker, where N is the page's position in the
PDF with the cover as page 1, the same numbering as the approved key points. Pages with no text (2 and 6, images
only) keep their marker, so the numbering stays continuous.

One documented change: plain extraction reads the roles table on page 15 row by row and mixes up its four
columns. The table is written out as four lists, in the document's own words, column heading first. The
replacement checks the extracted lines first, so a change in the extraction stops the run instead of sending a
scrambled table. No other text is changed.

Usage (from the repo root; no API calls):
    ./.venv/bin/python stage4/source_text.py      # writes stage4/source_document_text.txt (attribution, then the text), for the demo
"""

import functools
import sys
from pathlib import Path

STAGE4 = Path(__file__).resolve().parent
ROOT = STAGE4.parent
sys.path.insert(0, str(ROOT / "retrieval"))
import pages  # noqa: E402  Stage 2 extraction

DOCUMENT = "strategy.pdf"
OUTPUT = STAGE4 / "source_document_text.txt"

TABLE_PAGE = 15
TABLE_EXTRACTED = """table below gives some examples:
Australian
Government
State and territory
governments Local governments Responsibility is shared
NDIS* (administration) Public hospitals Accessible buildings NDIS* (funding and
shared governance)
Mental health supports
Income support
payments
Public, social and
community housing
Municipal services Disability advocacy
services
Employment services Public primary and
secondary schools
Local parks and
recreational facilities
Community
infrastructure"""
# Columns checked against the layout of PDF page 15 (pypdf layout mode), 19 Dec 2026.
TABLE_WRITTEN_OUT = """table below gives some examples:
Australian Government: NDIS* (administration); Income support payments; Employment services
State and territory governments: Public hospitals; Public, social and community housing; Public primary and secondary schools
Local governments: Accessible buildings; Municipal services; Local parks and recreational facilities
Responsibility is shared: NDIS* (funding and shared governance); Mental health supports; Disability advocacy services; Community infrastructure"""


@functools.cache
def source_document_text() -> str:
    parts = []
    for r in pages.build_pages(DOCUMENT):
        text = r["text"]
        if r["page"] == TABLE_PAGE:
            if text.count(TABLE_EXTRACTED) != 1:
                sys.exit(f"source_text.py: page {TABLE_PAGE}'s extracted table has changed. Check it against the "
                         f"PDF and update TABLE_EXTRACTED and TABLE_WRITTEN_OUT before running.")
            text = text.replace(TABLE_EXTRACTED, TABLE_WRITTEN_OUT)
        parts.append(f"[Page {r['page']}]\n{text}".rstrip())
    return "\n\n".join(parts)


ATTRIBUTION = """Source: Summary of Australia's Disability Strategy 2021-2031 (DSS2672_Dec2021).
© Commonwealth of Australia (Department of Social Services) 2021.
Licensed under the Creative Commons Attribution 4.0 International licence: https://creativecommons.org/licenses/by/4.0/
The Strategy's logo, branding and images are not covered by that licence and are not reproduced here.

Changes from the original: this is the document's text only, extracted page by page with pypdf. Each page starts
with a [Page N] marker, where N is the page's position in the PDF file, with the cover as page 1. Running headers
and printed page numbers are removed. The roles table on page 15 is written out as four lists, in the document's
own words. Pictures are not included.

The Easy Read assistant is sent the text from the [Page 1] marker onwards, inside <source_document> tags.
Built by stage4/source_text.py.

========================================================================================================"""


if __name__ == "__main__":
    OUTPUT.write_text(ATTRIBUTION + "\n\n" + source_document_text() + "\n", encoding="utf-8")
    text = source_document_text()
    print(f"Wrote {OUTPUT.relative_to(ROOT)}: {text.count('[Page ')} pages, {len(text.split()):,} words, "
          f"{len(text):,} characters")

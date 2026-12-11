"""Write a search-index description of every PDF page with Claude, for the "described pages" variant.

Each request sends the whole PDF (cached, so it is billed in full once per document) and asks
for a 60-100 word description of one page: what it is about, its section or outcome area, what
the pictures show, and other words a reader might use. Descriptions are saved to
retrieval/index/<doc>_descriptions.jsonl; pages already saved with the current prompt are skipped,
so a rerun only fills gaps.

The existing BM25 arm (retrieve.PageRetriever) is unchanged. DescribedPageRetriever below indexes
description + section titles + page text.

Usage (from the repo root):
    ./.venv/bin/python retrieval/describe.py --estimate                      # cost estimate, no API calls
    ./.venv/bin/python retrieval/describe.py --document easyreadstrategy.pdf --pages 5,17
    ./.venv/bin/python retrieval/describe.py                                 # every page of both PDFs
"""

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone

import anthropic
from dotenv import load_dotenv
from rank_bm25 import BM25Okapi

from common import DOC_LABELS, DOCUMENTS, INDEX_DIR, RESULTS_DIR, ROOT, TOP_K
from pages import CONTENTS, build_pages
from retrieve import Retrieved, tokenize
from run_eval import EFFORT, MAX_TOKENS, MODEL, b64

SYSTEM_PROMPT = """You write descriptions of single pages of a PDF document, for a keyword search index. \
The whole document is attached so you can place each page in context; describe only the page you are asked about.

Start with this line, exactly in this format:
Section: <section or outcome area name> (pages X-Y). This page <opens / continues / ends> the section.
Use the section or outcome area name as the document writes it. X-Y are the first and last pages of that section, \
counted as PDF pages (the first page of the file is page 1), not the printed page numbers. Choose "opens" for the \
section's first page (and for a section that is only one page), "ends" for its last page, and "continues" for any \
page in between. For a page outside any section, such as the cover or the contents page, name it as the document \
does (for example "Cover" or "Contents").
When the page is inside a larger section that is divided into named parts, such as outcome areas inside an \
"Outcome Areas" section, name the larger section, then " > ", then the part or parts on this page, separated by \
"; " if there are several. For example: "Section: Outcome Areas > Safety, Rights and Justice (pages 9-13). This \
page continues the section." The page range and opens / continues / ends then refer to the larger section.

Then, on a new line, write one paragraph in plain text, with no heading, list or preamble. Cover:
- what the page is about;
- which section or outcome area of the document it belongs to, by the name the document uses;
- other words a reader might use for the same topics (everyday words and synonyms, such as "housing" for homes or "jobs" for employment).
Do not describe the pictures in this paragraph.

Then, on a new line, write one line that starts "Pictures:" and says what the pictures on the page show. \
If the page has no pictures, write "Pictures: none."

The paragraph and the Pictures line together should be 60 to 100 words. Describe what is on the page. \
Do not add facts that are not in the document, and do not summarise other pages."""

SECTION_LINE = re.compile(r"^Section: .+ \(pages? \d+(?:[-–]\d+)?\)\. This page (?:opens|continues|ends) the section\.$")

# Added to the per-page request (not the system prompt, so PROMPT_ID and the saved Easy Read descriptions
# are unchanged) after Standard's cover came back without a page range. Easy Read was described without it.
SECTION_RULE = ("Always give the page range and opens / continues / ends in the Section line, even for a page "
                "outside any section, such as the cover or contents (for example \"Section: Cover (pages 1-1). "
                "This page opens the section.\").")

PROMPT_ID = hashlib.sha256(SYSTEM_PROMPT.encode()).hexdigest()[:12]
PRICE = {"input": 4.00, "cache_write": 5.00, "cache_read": 0.20, "output": 20.00}  # Opus 5.5, $/MTok, 5-minute cache


def descriptions_path(doc: str):
    return INDEX_DIR / f"{doc.removesuffix('.pdf')}_descriptions.jsonl"


def load_descriptions(doc: str) -> dict[int, dict]:
    """Saved descriptions written with the current prompt, by PDF page number (latest wins)."""
    path = descriptions_path(doc)
    if not path.exists():
        return {}
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        if r["prompt_id"] == PROMPT_ID and r["description"] and r.get("format_ok"):
            out[r["page"]] = r
    return out


def check_format(text: str) -> str:
    """'' if the description has the Section line first and exactly one Pictures line, else the problem."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines or not SECTION_LINE.match(lines[0]):
        return "first line is not in the Section format"
    pictures = [line for line in lines if line.startswith("Pictures:")]
    if len(pictures) != 1:
        return f"{len(pictures)} Pictures lines, expected 1"
    if len(lines) < 3:
        return "no description paragraph"
    return ""


def index_description(text: str, pictures: bool) -> str:
    """The description as indexed: with or without its Pictures line."""
    if pictures:
        return text
    return "\n".join(line for line in text.splitlines() if not line.strip().startswith("Pictures:"))


def page_request(page: dict, section_rule: bool = True) -> str:
    snippet = " ".join(page["text"].split()[:40])
    where = (f"Its extracted text begins: \"{snippet}\"" if snippet
             else "It has little or no extractable text (it may be mostly pictures).")
    return (f"Describe page {page['page']} of the attached PDF (counting the first page of the file as page 1). "
            f"{where}" + (f" {SECTION_RULE}" if section_rule else ""))


def describe_page(client, pdf_data: str, page: dict) -> dict:
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=SYSTEM_PROMPT,
        output_config={"effort": EFFORT},
        # A refused request is re-run on a fallback model in the same call; the served model is saved.
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        messages=[{"role": "user", "content": [
            {"type": "document", "source": {"type": "base64", "media_type": "application/pdf", "data": pdf_data},
             "cache_control": {"type": "ephemeral"}},
            {"type": "text", "text": page_request(page)},
        ]}],
    )
    u = response.usage
    text = "\n".join(b.text for b in response.content if b.type == "text").strip()
    problem = check_format(text) if response.stop_reason == "end_turn" else f"stop reason {response.stop_reason}"
    return {
        "page": page["page"],
        "description": text if response.stop_reason == "end_turn" else "",
        "format_ok": not problem,
        "section_rule": True,
        "format_problem": problem,
        "stop_reason": response.stop_reason,
        "words": len(text.split()),
        "model": response.model,
        "effort": EFFORT,
        "prompt_id": PROMPT_ID,
        "input_tokens": u.input_tokens or 0,
        "cache_write_tokens": u.cache_creation_input_tokens or 0,
        "cache_read_tokens": u.cache_read_input_tokens or 0,
        "output_tokens": u.output_tokens or 0,
        "request_id": response._request_id,
        "created": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


def cost(r: dict) -> float:
    return (r["input_tokens"] * PRICE["input"] + r["cache_write_tokens"] * PRICE["cache_write"]
            + r["cache_read_tokens"] * PRICE["cache_read"] + r["output_tokens"] * PRICE["output"]) / 1e6


def estimate(docs: list[str]) -> None:
    """Cost estimate from the cached arm's logged usage (PDF tokens) and the descriptions saved so far."""
    import csv
    print(f"Prices ($/MTok): {PRICE}. Assumes one cache write per document, then cache reads.\n")
    total_lo = total_hi = 0.0
    for doc in docs:
        cached = sorted(RESULTS_DIR.glob(f"results_*_cached_{doc.removesuffix('.pdf')}.csv"))
        with open(cached[-1], encoding="utf-8-sig", newline="") as f:
            rows = [r for r in csv.DictReader(f) if r.get("Cache Read Tokens")]
        pdf_tokens = max(int(r["Cache Read Tokens"]) + int(r["Cache Write Tokens"]) for r in rows)
        n = len(build_pages(doc)) - len(load_descriptions(doc))
        if n == 0:
            print(f"{DOC_LABELS[doc]}: every page already described.")
            continue
        fixed = pdf_tokens * PRICE["cache_write"] / 1e6 + (n - 1) * pdf_tokens * PRICE["cache_read"] / 1e6
        per_page_in = 120 * PRICE["input"] / 1e6  # page request text
        lo = fixed + n * (per_page_in + 400 * PRICE["output"] / 1e6)
        hi = fixed + n * (per_page_in + 1000 * PRICE["output"] / 1e6)
        total_lo, total_hi = total_lo + lo, total_hi + hi
        print(f"{DOC_LABELS[doc]}: {n} pages to describe, PDF ~{pdf_tokens:,} tokens -> "
              f"${lo:.2f}-${hi:.2f} (400-1,000 output tokens per page, thinking included)")
    print(f"\nTotal: ${total_lo:.2f}-${total_hi:.2f}")


class DescribedPageRetriever:
    """BM25 over description + section titles + page text. Every page except the contents page is
    indexed, including pages too short for the plain BM25 arm, since the description gives them text.
    pictures=False drops the description's Pictures line from the index."""

    def __init__(self, doc: str, pictures: bool = True):
        descriptions = load_descriptions(doc)
        self.pages = [p for p in build_pages(doc) if p["page"] != CONTENTS[doc]["page"]]
        missing = [p["page"] for p in self.pages if p["page"] not in descriptions]
        if missing:
            raise RuntimeError(f"{doc}: no description for pages {missing}; run describe.py first")
        self.texts = [index_description(descriptions[p["page"]]["description"], pictures) + "\n" + p["index_text"]
                      for p in self.pages]
        self.bm25 = BM25Okapi([tokenize(t) for t in self.texts])

    def retrieve(self, question: str, k: int = TOP_K) -> Retrieved:
        scores = self.bm25.get_scores(tokenize(question))
        ranked = sorted(range(len(self.pages)), key=lambda i: (-scores[i], self.pages[i]["page"]))[:k]
        return Retrieved([self.pages[i]["page"] for i in ranked], [float(scores[i]) for i in ranked])


def main() -> None:
    parser = argparse.ArgumentParser(description="Describe PDF pages for the described-pages index")
    parser.add_argument("--document", choices=list(DOCUMENTS), help="Default: both")
    parser.add_argument("--pages", help="Comma-separated PDF page numbers (default: all)")
    parser.add_argument("--estimate", action="store_true", help="Print a cost estimate and exit (no API calls)")
    args = parser.parse_args()

    docs = [args.document] if args.document else list(DOCUMENTS)
    if args.estimate:
        estimate(docs)
        return

    load_dotenv(ROOT / ".env")
    client = anthropic.Anthropic()
    INDEX_DIR.mkdir(exist_ok=True)
    spent = 0.0
    for doc in docs:
        pages = build_pages(doc)
        if args.pages:
            wanted = {int(x) for x in args.pages.split(",")}
            pages = [p for p in pages if p["page"] in wanted]
        done = load_descriptions(doc)
        todo = [p for p in pages if p["page"] not in done]
        print(f"{DOC_LABELS[doc]}: {len(todo)} pages to describe ({len(pages) - len(todo)} already saved)")
        if not todo:
            continue
        pdf_data = b64(ROOT / doc)
        with open(descriptions_path(doc), "a", encoding="utf-8") as f:
            for page in todo:
                print(f"  page {page['page']} ... ", end="", flush=True)
                try:
                    r = describe_page(client, pdf_data, page)
                except (anthropic.APIError, OSError) as e:
                    # The SDK already retried rate limits and server errors; a rerun fills the gap.
                    print(f"failed: {e}")
                    continue
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
                f.flush()
                spent += cost(r)
                print(f"{r['stop_reason']} | {r['words']} words | in {r['input_tokens']} cw {r['cache_write_tokens']} "
                      f"cr {r['cache_read_tokens']} out {r['output_tokens']} | ${cost(r):.4f}")
                if not r["format_ok"]:
                    # Saved for inspection but not used; stop so a prompt problem doesn't repeat on every page.
                    print(f"  format problem: {r['format_problem']}. Stopping; fix the prompt or rerun to retry.")
                    break
    print(f"Cost this run: ${spent:.2f}")


if __name__ == "__main__":
    main()

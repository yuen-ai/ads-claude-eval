"""Answer the questions under one condition, logging usage and latency for every call.

Conditions (prompt, model, effort and max_tokens come from run_eval.py, so they can't drift):
    nocache    full PDF, no cache_control
    cached     full PDF with cache_control on the document block (exactly as run_eval.py)
    retrieval  a PDF of the top 3 BM25-ranked pages, in document order (no caching: the pages differ per question)
    described  the same, ranked by the described-pages index (describe.DescribedPageRetriever, Pictures line kept)
    section    the described index's top 3 pages, each expanded to its section or part, up to --cap pages
               (section_retrieval.SectionRetriever; --unit section|part). --cache-subset caches the subset PDF,
               so a question's later runs read it from the cache

Usage (from the repo root):
    ./.venv/bin/python retrieval/run_conditions.py --condition retrieval
    ./.venv/bin/python retrieval/run_conditions.py --condition cached --document easyreadstrategy.pdf
    ./.venv/bin/python retrieval/run_conditions.py --condition nocache --ids 1,4,2,8,9 --runs 1
    ./.venv/bin/python retrieval/run_conditions.py --condition section --unit part --cap 9 --document easyreadstrategy.pdf

Writes retrieval/results/results_<timestamp>_<condition>_<document>.csv.
"""

import argparse
import csv
import time
from datetime import datetime

import anthropic
from dotenv import load_dotenv

from common import DOCUMENTS, RESULTS_DIR, ROOT, TOP_K, gold_pages, load_subtypes
from describe import PRICE, DescribedPageRetriever
from section_retrieval import UNITS, SectionRetriever
from retrieve import PageRetriever, subset_pdf_b64
from run_eval import EFFORT, MAX_TOKENS, MODEL, OUTPUT_COLUMNS, b64, image_block, load_questions, resolve_file

CONDITIONS = ["nocache", "cached", "retrieval", "described", "section"]
EXTRA_COLUMNS = [
    "Condition", "Input Tokens", "Cache Write Tokens", "Cache Read Tokens", "Output Tokens",
    "Latency (s)", "Cost ($)", "Request ID", "Pages Sent", "Retrieved Pages", "BM25 Scores",
    "Gold Pages", "Gold Hit", "Gold Coverage", "Retrieval Settings",
]


def call_cost(u) -> float:
    return ((u.input_tokens or 0) * PRICE["input"] + (u.cache_creation_input_tokens or 0) * PRICE["cache_write"]
            + (u.cache_read_input_tokens or 0) * PRICE["cache_read"] + (u.output_tokens or 0) * PRICE["output"]) / 1e6


def ask(client, system_prompt: str, pdf_data: str, cache: bool, question: str, image: str):
    document = {"type": "document", "source": {"type": "base64", "media_type": "application/pdf", "data": pdf_data}}
    if cache:
        document["cache_control"] = {"type": "ephemeral"}
    content = [document]
    if image:
        content.append(image_block(image))
    content.append({"type": "text", "text": question})

    start = time.perf_counter()
    response = client.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=system_prompt,
        output_config={"effort": EFFORT},
        messages=[{"role": "user", "content": content}],
    )
    latency = time.perf_counter() - start
    return response, latency


def gold_columns(gold: list[int], retrieved: list[int] | None) -> dict:
    if retrieved is None:  # full document: every page was sent
        return {"Gold Pages": ";".join(map(str, gold)), "Gold Hit": "all pages", "Gold Coverage": ""}
    if not gold:
        return {"Gold Pages": "", "Gold Hit": "n/a", "Gold Coverage": ""}
    found = set(gold) & set(retrieved)
    return {
        "Gold Pages": ";".join(map(str, gold)),
        "Gold Hit": "yes" if found else "no",
        "Gold Coverage": f"{len(found)}/{len(gold)}",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run one condition of the retrieval comparison")
    parser.add_argument("--condition", required=True, choices=CONDITIONS)
    parser.add_argument("--document", default="strategy.pdf", choices=list(DOCUMENTS))
    parser.add_argument("--prompt", default="prompt_v2.txt")
    parser.add_argument("--ids", help="Comma-separated question IDs (default: all)")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--unit", choices=UNITS, default="part", help="section condition: expansion unit")
    parser.add_argument("--cap", type=int, default=9, help="section condition: most pages sent")
    parser.add_argument("--cache-subset", action="store_true",
                        help="Cache the subset PDF (retrieval arms), so runs 2+ of a question read it from the cache")
    args = parser.parse_args()

    load_dotenv(ROOT / ".env")
    prompt_path = resolve_file(args.prompt, "Prompt file")
    questions_path = resolve_file(DOCUMENTS[args.document], "Questions file")
    pdf_path = resolve_file(args.document, "Document")
    system_prompt = prompt_path.read_text(encoding="utf-8").strip()

    questions = load_questions(questions_path, None)
    if args.ids:
        wanted = [i.strip() for i in args.ids.split(",")]
        by_id = {q["ID"].strip(): q for q in questions}
        missing = [i for i in wanted if i not in by_id]
        if missing:
            parser.error(f"question IDs not in {questions_path.name}: {missing}")
        questions = [by_id[i] for i in wanted]

    subtypes = load_subtypes()
    full_pdf = b64(pdf_path) if args.condition in ("nocache", "cached") else None
    retriever = (PageRetriever(args.document) if args.condition == "retrieval"
                 else DescribedPageRetriever(args.document, pictures=True) if args.condition == "described"
                 else SectionRetriever(args.document, args.unit, args.cap) if args.condition == "section" else None)
    settings = retriever.settings if args.condition == "section" else ""
    if args.cache_subset and retriever:
        settings = ";".join(filter(None, [settings, "cache_subset"]))

    RESULTS_DIR.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_path = RESULTS_DIR / f"results_{timestamp}_{args.condition}_{pdf_path.stem}.csv"

    client = anthropic.Anthropic()
    total = len(questions) * args.runs
    print(f"Condition: {args.condition} | Model: {MODEL} | Prompt: {prompt_path.name} | "
          f"PDF: {pdf_path.name} | {total} requests")

    with open(out_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS + EXTRA_COLUMNS)
        writer.writeheader()
        done = 0
        for q in questions:
            gold = gold_pages(args.document, q, subtypes)
            if args.condition == "section":
                hit, sent, _ = retriever.retrieve(q["Question"])
                pdf_data, retrieved = subset_pdf_b64(args.document, sent), sent
                pages_sent = ";".join(map(str, sent))
                scores = ";".join(f"{p}:{s:.2f}" for p, s in zip(hit.pages, hit.scores))  # the top-K hits
            elif retriever:
                hit = retriever.retrieve(q["Question"], TOP_K)
                pdf_data, retrieved = subset_pdf_b64(args.document, hit.pages), hit.pages
                pages_sent = ";".join(map(str, sorted(hit.pages)))
                scores = ";".join(f"{s:.2f}" for s in hit.scores)
            else:
                pdf_data, retrieved, pages_sent, scores = full_pdf, None, "all", ""
            for run in range(1, args.runs + 1):
                done += 1
                print(f"[{done}/{total}] Q{q['ID']} run {run} ... ", end="", flush=True)
                row = {
                    "ID": q["ID"], "Tier": q["Tier"], "Run": run, "Question": q["Question"],
                    "Expected Answer": q["Expected Answer"], "Model": MODEL,
                    "Prompt File": prompt_path.name, "Document": pdf_path.name, "Score": "",
                    "Condition": args.condition, "Pages Sent": pages_sent,
                    "Retrieved Pages": ";".join(map(str, retrieved)) if retrieved else "",
                    "BM25 Scores": scores, **gold_columns(gold, retrieved), "Retrieval Settings": settings,
                }
                try:
                    response, latency = ask(client, system_prompt, pdf_data,
                                            args.condition == "cached" or (args.cache_subset and retriever is not None),
                                            q["Question"], q["Image"].strip())
                    u = response.usage
                    row.update({
                        "Claude Answer": "\n".join(b.text for b in response.content if b.type == "text").strip(),
                        "Stop Reason": response.stop_reason,
                        "Input Tokens": u.input_tokens or 0,
                        "Cache Write Tokens": u.cache_creation_input_tokens or 0,
                        "Cache Read Tokens": u.cache_read_input_tokens or 0,
                        "Output Tokens": u.output_tokens or 0,
                        "Latency (s)": f"{latency:.2f}",
                        "Cost ($)": f"{call_cost(u):.5f}",
                        "Request ID": response._request_id,
                    })
                    print(f"{response.stop_reason} | in {u.input_tokens} cw {u.cache_creation_input_tokens} "
                          f"cr {u.cache_read_input_tokens} out {u.output_tokens} | ${call_cost(u):.4f} | {latency:.1f}s")
                except (anthropic.APIError, OSError, ValueError) as e:
                    # The SDK already retries rate limits and server errors; record and move on.
                    row.update({"Claude Answer": f"ERROR: {e}", "Stop Reason": "error"})
                    print(f"failed: {e}")
                writer.writerow(row)
                f.flush()  # keep partial results if the run is interrupted

    print(f"Saved {out_path}")


if __name__ == "__main__":
    main()

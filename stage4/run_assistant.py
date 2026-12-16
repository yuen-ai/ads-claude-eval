"""Run the Easy Read assistant on a question set, parse its JSON replies and run the automatic checks.

Each call sends, in this order (stable content first, so the cache covers everything up to the PDF):
  system:   the prompt (code block in checks.PROMPT_FILE, now Easy_Read_Assistant_Prompt_v0.3.md),
            <approved_key_points>, <glossary>
  user:     the source PDF (cached), the question's image if it has one, the question.

Usage (from the repo root):
    ./.venv/bin/python stage4/run_assistant.py --dry-run          # build every request, no API calls
    ./.venv/bin/python stage4/run_assistant.py                    # Standard set, 1 run each
    ./.venv/bin/python stage4/run_assistant.py --limit 2          # first 2 questions only

Writes stage4/results/assistant_<time>.csv. Grade it with grade_assistant.py.
"""

import argparse
import csv
import sys
import time
from datetime import datetime
from pathlib import Path

import anthropic
from dotenv import load_dotenv

STAGE4 = Path(__file__).resolve().parent
ROOT = STAGE4.parent
sys.path.insert(0, str(ROOT))
import run_eval  # noqa: E402  Stage 1: same model, effort, image handling
import checks  # noqa: E402

MODEL = run_eval.MODEL          # claude-opus-5-5, as Stage 1
EFFORT = run_eval.EFFORT        # medium, as Stage 1
MAX_TOKENS = run_eval.MAX_TOKENS
RUNS = 1
DOCUMENT = ROOT / "strategy.pdf"
QUESTIONS = ROOT / "questions.csv"
RESULTS_DIR = STAGE4 / "results"

# Claude Opus 5.5, $/MTok: input 4, cache write (5-minute) 5, cache read 0.20, output 20.
PRICES = {"input": 4.0, "cache_write": 5.0, "cache_read": 0.2, "output": 20.0}

COLUMNS = [
    "ID", "Tier", "Run", "Question", "Expected Answer", "Raw Reply", "JSON Valid", "JSON Note",
    "Answer", "Answer Basis", "Key Points Used", "Pages", "Referral", *checks.AUTO_COLUMNS,
    "Model Requested", "Model Answered", "Prompt File", "Document", "Stop Reason",
    "Input Tokens", "Cache Write Tokens", "Cache Read Tokens", "Output Tokens", "Cost ($)", "Latency (s)",
]


def build_system() -> list[dict]:
    key_points = checks.KEY_POINTS_FILE.read_text(encoding="utf-8").strip()
    glossary = checks.GLOSSARY_FILE.read_text(encoding="utf-8").strip()
    return [
        {"type": "text", "text": checks.system_prompt()},
        {"type": "text", "text": f"<approved_key_points>\n{key_points}\n</approved_key_points>"},
        {"type": "text", "text": f"<glossary>\n{glossary}\n</glossary>"},
    ]


def build_content(pdf_data: str, q: dict) -> list[dict]:
    content = [{
        "type": "document",
        "source": {"type": "base64", "media_type": "application/pdf", "data": pdf_data},
        # Breakpoint on the PDF: caches the system prompt, key points, glossary and PDF together.
        "cache_control": {"type": "ephemeral"},
    }]
    if q["Image"].strip():
        content.append(run_eval.image_block(q["Image"].strip()))
    content.append({"type": "text", "text": q["Question"]})
    return content


def ask(client, system: list, content: list) -> tuple[str, dict]:
    start = time.monotonic()
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=system,
        output_config={"effort": EFFORT},
        # If a safety classifier declines, the API retries on a fallback model; "Model Answered" records it.
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        messages=[{"role": "user", "content": content}],
    )
    latency = time.monotonic() - start
    u = response.usage
    usage = {
        "input": u.input_tokens or 0, "cache_write": u.cache_creation_input_tokens or 0,
        "cache_read": u.cache_read_input_tokens or 0, "output": u.output_tokens or 0,
    }
    raw = "\n".join(b.text for b in response.content if b.type == "text").strip()
    meta = {
        "Model Answered": response.model, "Stop Reason": response.stop_reason,
        "Input Tokens": usage["input"], "Cache Write Tokens": usage["cache_write"],
        "Cache Read Tokens": usage["cache_read"], "Output Tokens": usage["output"],
        "Cost ($)": round(sum(usage[k] * PRICES[k] for k in usage) / 1e6, 4),
        "Latency (s)": round(latency, 1),
    }
    return raw, meta


def reply_columns(raw: str, allowed_caps: set[str]) -> dict:
    parsed = checks.parse_reply(raw)
    d = parsed["data"] or {}
    # If the reply can't be parsed at all, the checks and graders see the raw reply as the answer.
    answer = d.get("answer") if isinstance(d.get("answer"), str) else raw
    out = {
        "Raw Reply": raw, "JSON Valid": "yes" if parsed["json_valid"] else "no", "JSON Note": parsed["json_note"],
        "Answer": answer, "Answer Basis": d.get("answer_basis", ""),
        "Key Points Used": ", ".join(map(str, d.get("key_points_used") or [])),
        "Pages": ", ".join(map(str, d.get("pages") or [])), "Referral": d.get("referral", ""),
    }
    out.update(checks.run_checks(answer, allowed_caps))
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the Easy Read assistant on the Standard question set")
    parser.add_argument("--limit", type=int, help="Only the first N questions")
    parser.add_argument("--runs", type=int, default=RUNS, help=f"Runs per question (default {RUNS})")
    parser.add_argument("--dry-run", action="store_true", help="Build every request and stop: no API calls")
    args = parser.parse_args()

    questions = run_eval.load_questions(QUESTIONS, args.limit)
    system = build_system()
    pdf_data = run_eval.b64(DOCUMENT)
    allowed_caps = checks.approved_acronyms()
    requests = [(q, build_content(pdf_data, q)) for q in questions]  # also checks every image exists

    print(f"Model: {MODEL} (effort {EFFORT}) | Prompt: {checks.PROMPT_FILE.name} | PDF: {DOCUMENT.name} | "
          f"Questions: {QUESTIONS.name} ({len(questions)}) x {args.runs} runs = {len(questions) * args.runs} requests")
    print("System blocks: " + ", ".join(f"{len(b['text']):,} chars" for b in system)
          + f" | PDF {DOCUMENT.stat().st_size:,} bytes | allowed capitals {sorted(allowed_caps)}")
    if args.dry_run:
        print("Dry run: requests built, nothing sent.")
        return

    load_dotenv(ROOT / ".env")
    client = anthropic.Anthropic()
    RESULTS_DIR.mkdir(exist_ok=True)
    out_path = RESULTS_DIR / f"assistant_{datetime.now().strftime('%Y%m%d-%H%M%S')}.csv"
    total_cost, done, total = 0.0, 0, len(requests) * args.runs
    with open(out_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        for q, content in requests:
            for run in range(1, args.runs + 1):
                done += 1
                print(f"[{done}/{total}] Q{q['ID']} run {run} ... ", end="", flush=True)
                row = {
                    "ID": q["ID"], "Tier": q["Tier"], "Run": run, "Question": q["Question"],
                    "Expected Answer": q["Expected Answer"], "Model Requested": MODEL,
                    "Prompt File": checks.PROMPT_FILE.name, "Document": DOCUMENT.name,
                }
                try:
                    raw, meta = ask(client, system, content)
                    row.update(meta)
                    row.update(reply_columns(raw, allowed_caps))
                    total_cost += meta["Cost ($)"]
                    print(f"{meta['Stop Reason']}, JSON {row['JSON Valid']}, ${meta['Cost ($)']:.4f}")
                except anthropic.APIError as e:
                    # The SDK already retries rate limits and server errors; record and move on.
                    row.update({"Raw Reply": f"ERROR: {e}", "Stop Reason": "error", "JSON Valid": "no"})
                    print(f"failed: {e}")
                writer.writerow(row)
                f.flush()  # keep partial results if the run is interrupted
    print(f"Saved {out_path}\nAssistant cost: ${total_cost:.2f}")


if __name__ == "__main__":
    main()

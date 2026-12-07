"""Run the questions in a questions CSV against Claude with a PDF attached.

Usage:
    python run_eval.py                      # questions.csv + strategy.pdf, prompt_v1.txt
    python run_eval.py --limit 3            # first 3 questions only
    python run_eval.py --prompt prompt_v2.txt
    python run_eval.py --questions easyreadquestions.csv --document easyreadstrategy.pdf
"""

import argparse
import base64
import csv
import mimetypes
import sys
from datetime import datetime
from pathlib import Path

import anthropic
from dotenv import load_dotenv

# One fixed model for every request, so runs are comparable.
MODEL = "claude-opus-5-5"
# Set explicitly: this model's default effort could change, which would skew comparisons.
EFFORT = "medium"
MAX_TOKENS = 16000
RUNS_PER_QUESTION = 3

HERE = Path(__file__).resolve().parent
IMAGES_DIR = HERE / "images"
RESULTS_DIR = HERE / "results"

OUTPUT_COLUMNS = [
    "ID", "Tier", "Run", "Question", "Expected Answer", "Claude Answer",
    "Model", "Prompt File", "Document", "Stop Reason", "Score",
]


def resolve_file(name: str, label: str) -> Path:
    """Resolve a path relative to this script's folder and check it exists."""
    path = Path(name)
    if not path.is_absolute():
        path = HERE / path
    if not path.is_file():
        sys.exit(f"{label} not found: {path}")
    return path


def b64(path: Path) -> str:
    return base64.standard_b64encode(path.read_bytes()).decode("ascii")


def load_questions(questions_path: Path, limit: int | None) -> list[dict]:
    # utf-8-sig also handles a byte-order mark if Excel saved the file.
    with open(questions_path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    return rows[:limit] if limit else rows


def image_block(filename: str) -> dict:
    path = IMAGES_DIR / filename
    if not path.is_file():
        raise FileNotFoundError(f"Image not found: {path}")
    media_type = mimetypes.guess_type(path.name)[0]
    if media_type not in {"image/png", "image/jpeg", "image/gif", "image/webp"}:
        raise ValueError(f"Unsupported image type for {path.name}: {media_type}")
    return {"type": "image", "source": {"type": "base64", "media_type": media_type, "data": b64(path)}}


def ask(client: anthropic.Anthropic, system_prompt: str, pdf_data: str, question: str, image: str) -> tuple[str, str]:
    content = [
        {
            "type": "document",
            "source": {"type": "base64", "media_type": "application/pdf", "data": pdf_data},
            # The PDF is identical in every request, so cache it: cheaper and faster
            # after the first call. Each request is still independent (no shared history).
            "cache_control": {"type": "ephemeral"},
        }
    ]
    if image:
        content.append(image_block(image))
    content.append({"type": "text", "text": question})

    response = client.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=system_prompt,
        output_config={"effort": EFFORT},
        messages=[{"role": "user", "content": content}],
    )
    answer = "\n".join(block.text for block in response.content if block.type == "text").strip()
    return answer, response.stop_reason


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate Claude on a questions CSV against a PDF")
    parser.add_argument("--prompt", default="prompt_v1.txt", help="System prompt file (default: prompt_v1.txt)")
    parser.add_argument("--questions", default="questions.csv", help="Questions CSV file (default: questions.csv)")
    parser.add_argument("--document", default="strategy.pdf", help="PDF document to attach (default: strategy.pdf)")
    parser.add_argument("--limit", type=int, help="Only run the first N questions")
    parser.add_argument("--runs", type=int, default=RUNS_PER_QUESTION, help="Runs per question (default: 3)")
    args = parser.parse_args()

    load_dotenv(HERE / ".env")

    prompt_path = resolve_file(args.prompt, "Prompt file")
    questions_path = resolve_file(args.questions, "Questions file")
    pdf_path = resolve_file(args.document, "Document")
    system_prompt = prompt_path.read_text(encoding="utf-8").strip()

    pdf_data = b64(pdf_path)
    questions = load_questions(questions_path, args.limit)

    RESULTS_DIR.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_path = RESULTS_DIR / f"results_{timestamp}_{prompt_path.stem}_{pdf_path.stem}.csv"

    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY loaded from .env
    total = len(questions) * args.runs
    print(f"Model: {MODEL} | Prompt: {prompt_path.name} | Questions: {questions_path.name} | PDF: {pdf_path.name} | {total} requests")

    # utf-8-sig so Excel opens the accented/curly characters correctly.
    with open(out_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        done = 0
        for q in questions:
            for run in range(1, args.runs + 1):
                done += 1
                print(f"[{done}/{total}] Q{q['ID']} run {run} ... ", end="", flush=True)
                try:
                    answer, stop_reason = ask(client, system_prompt, pdf_data, q["Question"], q["Image"].strip())
                    print(stop_reason)
                except (anthropic.APIError, OSError, ValueError) as e:
                    # The SDK already retries rate limits and server errors; record and move on.
                    answer, stop_reason = f"ERROR: {e}", "error"
                    print(f"failed: {e}")
                writer.writerow({
                    "ID": q["ID"],
                    "Tier": q["Tier"],
                    "Run": run,
                    "Question": q["Question"],
                    "Expected Answer": q["Expected Answer"],
                    "Claude Answer": answer,
                    "Model": MODEL,
                    "Prompt File": prompt_path.name,
                    "Document": pdf_path.name,
                    "Stop Reason": stop_reason,
                    "Score": "",
                })
                f.flush()  # keep partial results if the run is interrupted

    print(f"Saved {out_path}")


if __name__ == "__main__":
    main()

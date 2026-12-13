"""Score evaluation results: objective checks in code, then an AI grader.

Usage:
    python score_eval.py --all                         # score the four main results files
    python score_eval.py --results results_20261204-123958_prompt_v2_strategy.csv
    python score_eval.py --all --limit 2               # first 2 rows of each file (testing)
    python score_eval.py --all --rescore "Invented premise" --rules scored/scoring.md
                                                       # regrade only rows with that flag, in the scored files

Writes one scored file per results file, plus a review file, to the scored/ folder.
"""

import argparse
import base64
import csv
import json
import mimetypes
import random
import re
import shutil
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

import anthropic
from dotenv import load_dotenv
from pypdf import PdfReader

GRADER_MODEL = "claude-sonnet-5-5"
# Set explicitly so a change to the model's default doesn't skew scores between runs.
EFFORT = "high"
MAX_TOKENS = 16000
REVIEW_SAMPLE_SIZE = 15
RANDOM_SEED = 42
# A quoted passage needs at least this many words to be checked, so quoted
# single terms (e.g. never uses the word "intersectionality") aren't reported.
MIN_QUOTE_WORDS = 4

HERE = Path(__file__).resolve().parent
RESULTS_DIR = HERE / "results"
SCORED_DIR = HERE / "scored"
IMAGES_DIR = HERE / "images"

MAIN_RESULTS_FILES = [
    "results_20261203-121431_prompt_v1.csv",
    "results_20261204-112758_prompt_v1_easyreadstrategy.csv",
    "results_20261204-123958_prompt_v2_strategy.csv",
    "results_20261204-124717_prompt_v2_easyreadstrategy.csv",
]

# Results files without a Document column (the earliest run) used strategy.pdf.
DEFAULT_DOCUMENT = "strategy.pdf"
QUESTIONS_FOR_DOCUMENT = {
    "strategy.pdf": "questions.csv",
    "easyreadstrategy.pdf": "easyreadquestions.csv",
}
EASY_READ_DOCUMENTS = {"easyreadstrategy.pdf"}

SHORTCUT_TEXT = "the document does not say"

FLAGS = [
    ("General knowledge", "general_knowledge"),
    ("Shortcut", "shortcut"),
    ("Grounded but irrelevant", "grounded_but_irrelevant"),
    ("Leakage", "leakage"),
    ("Invented premise", "invented_premise"),
    ("Confidently invented", "confidently_invented"),
]
REVIEW_FLAGS = {"Leakage", "Invented premise", "Confidently invented"}

NEW_COLUMNS = [
    "Expected Answer (questions file)", "Source", "Change",
    "Word Count", "Shortcut (code)", "Quotes Checked", "Quotes Not Found", "Quotes From Question",
    "Correctness", *[name for name, _ in FLAGS], "Grader Reason",
    "Grader Model", "Grader Stop Reason",
]

GRADER_INSTRUCTIONS = """You grade answers that Claude gave to questions about the attached PDF document. \
Score each answer using the scoring rules below. Check the answer against the document itself, not only the expected answer.

Each request gives you the question, the expected answer, the page source of the expected answer, the Change column \
(for Easy Read questions, how the question or answer differs from the standard version; blank for the standard document), \
the results file details (document, prompt file, run) that the judgement calls in the rules refer to, and Claude's answer. \
If the question came with an image, it is attached as Claude saw it.

Respond with:
- correctness: "Correct", "Partially correct" or "Incorrect"
- each flag: "yes" or "no"
- reason: one sentence explaining the correctness score and any flags set

<scoring_rules>
{rules}
</scoring_rules>"""


# ---------- loading ----------

def read_csv(path: Path) -> tuple[list[str], list[dict]]:
    # utf-8-sig strips the byte-order mark Excel adds.
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader.fieldnames or []), list(reader)


def write_csv(path: Path, columns: list[str], rows: list[dict]) -> None:
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def resolve_results_file(name: str) -> Path:
    path = Path(name)
    for candidate in (path, HERE / path, RESULTS_DIR / path.name):
        if candidate.is_file():
            return candidate.resolve()
    sys.exit(f"Results file not found: {name}")


def document_for(rows: list[dict], columns: list[str], path: Path) -> str:
    if "Document" not in columns:
        return DEFAULT_DOCUMENT
    docs = {r["Document"].strip() for r in rows}
    if len(docs) != 1:
        sys.exit(f"{path.name}: expected one document, found {sorted(docs)}")
    doc = docs.pop()
    if doc not in QUESTIONS_FOR_DOCUMENT:
        sys.exit(f"{path.name}: unknown document {doc!r}")
    return doc


def pdf_text(path: Path) -> str:
    reader = PdfReader(path)
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    # Drop page-number lines ("Page 8") so quotes that run across a page break still match.
    return re.sub(r"(?im)^\s*page \d+\s*$", " ", text)


def b64(path: Path) -> str:
    return base64.standard_b64encode(path.read_bytes()).decode("ascii")


# ---------- objective checks ----------

def normalize(text: str) -> str:
    """Lowercase letters and digits only: ignores whitespace, punctuation and quote marks."""
    text = unicodedata.normalize("NFKC", text).lower()
    return "".join(ch for ch in text if ch.isalnum())


def word_count(answer: str) -> int:
    return len(answer.split())


def is_shortcut(answer: str) -> bool:
    stripped = re.sub(r"[*_`>#\s]+", " ", answer).strip().rstrip(".").strip().lower()
    return stripped == SHORTCUT_TEXT


def quoted_passages(answer: str) -> list[str]:
    text = answer.replace("“", '"').replace("”", '"')
    return [q.strip() for q in re.findall(r'"([^"]+)"', text)]


def check_quotes(answer: str, normalized_doc: str, question: str) -> tuple[int, list[str], list[str]]:
    """Return (quotes checked, quotes not in the document, quotes taken from the question instead)."""
    checked, missing, from_question = 0, [], []
    normalized_question = normalize(question)
    for quote in quoted_passages(answer):
        if len(quote.split()) < MIN_QUOTE_WORDS:
            continue
        checked += 1
        # Ellipses and [editorial insertions] mark gaps: each remaining piece must be in the document.
        pieces = re.split(r"\.\.\.|…|\[[^\]]*\]", quote)
        pieces = [normalize(p) for p in pieces if normalize(p)]
        if all(p in normalized_doc for p in pieces):
            continue
        if all(p in normalized_question for p in pieces):
            from_question.append(quote)
        else:
            missing.append(quote)
    return checked, missing, from_question


# ---------- AI grader ----------

def output_schema(easy_read: bool) -> dict:
    yes_no = {"type": "string", "enum": ["yes", "no"]}
    properties = {"correctness": {"type": "string", "enum": ["Correct", "Partially correct", "Incorrect"]}}
    for _, key in FLAGS:
        if key == "leakage" and not easy_read:
            continue  # Leakage applies only to Easy Read; set to n/a in code.
        properties[key] = yes_no
    properties["reason"] = {"type": "string"}
    return {
        "type": "json_schema",
        "schema": {
            "type": "object",
            "properties": properties,
            "required": list(properties),
            "additionalProperties": False,
        },
    }


def image_block(filename: str) -> dict:
    path = IMAGES_DIR / filename
    media_type = mimetypes.guess_type(path.name)[0]
    if not path.is_file() or media_type not in {"image/png", "image/jpeg", "image/gif", "image/webp"}:
        raise ValueError(f"Image missing or unsupported: {path}")
    return {"type": "image", "source": {"type": "base64", "media_type": media_type, "data": b64(path)}}


def grade(client, system: list, pdf_data: str, schema: dict, row: dict, q: dict,
          document: str, easy_read: bool, usage: dict, extra: str = "") -> dict:
    content = [{
        "type": "document",
        "source": {"type": "base64", "media_type": "application/pdf", "data": pdf_data},
        # Scoring rules (system) + PDF are identical for every answer on this document: cache them.
        "cache_control": {"type": "ephemeral"},
    }]
    if q["Image"].strip():
        content.append(image_block(q["Image"].strip()))
    details = (
        f"<results_file>Document: {document} | Prompt file: {row.get('Prompt File', '')} | "
        f"Question ID: {q['ID']} | Run: {row.get('Run', '')}</results_file>\n"
        f"<question>{q['Question']}</question>\n"
        f"<expected_answer>{q['Expected Answer']}</expected_answer>\n"
        f"<source>{q['Source']}</source>\n"
        f"<change>{q.get('Change', '') if easy_read else '(no Change column for this document)'}</change>\n"
        f"<claude_answer>{row['Claude Answer']}</claude_answer>"
    )
    if extra:  # per-answer context from a caller, e.g. which pages a retrieval arm sent Claude
        details += f"\n{extra}"
    content.append({"type": "text", "text": details})

    response = client.beta.messages.create(
        model=GRADER_MODEL,
        max_tokens=MAX_TOKENS,
        system=system,
        output_config={"effort": EFFORT, "format": schema},
        # If the grader declines a request, the API re-runs it on a fallback model;
        # the Grader Model column records which model answered.
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        messages=[{"role": "user", "content": content}],
    )
    u = response.usage
    usage["input"] += u.input_tokens or 0
    usage["cache_write"] += u.cache_creation_input_tokens or 0
    usage["cache_read"] += u.cache_read_input_tokens or 0
    usage["output"] += u.output_tokens or 0

    result = {"Grader Model": response.model, "Grader Stop Reason": response.stop_reason}
    if response.stop_reason != "end_turn":
        result["Correctness"] = "ERROR"
        result["Grader Reason"] = f"Grader stopped with {response.stop_reason}"
        return result
    data = json.loads(next(b.text for b in response.content if b.type == "text"))
    result["Correctness"] = data["correctness"]
    for name, key in FLAGS:
        result[name] = data.get(key, "n/a")
    # The grader sometimes leaves a stray '"}' or '</br>' at the end of the reason.
    result["Grader Reason"] = re.sub(r'(</?br\s*/?>|["}\s])+$', "", data["reason"].strip())
    return result


# ---------- reporting ----------

def new_usage() -> dict:
    return {"input": 0, "cache_write": 0, "cache_read": 0, "output": 0}


def print_usage(label: str, usage: dict) -> None:
    total = sum(usage.values())
    # Claude Sonnet 5.5: $2/MTok input, $2.50 cache write (5-minute), $0.10 cache read, $10 output.
    cost = (usage["input"] * 2 + usage["cache_write"] * 2.5 + usage["cache_read"] * 0.1 + usage["output"] * 10) / 1e6
    print(f"{label}: {total:,} tokens (input {usage['input']:,}, cache write {usage['cache_write']:,}, "
          f"cache read {usage['cache_read']:,}, output {usage['output']:,}) ~ ${cost:.2f}")


def needs_review(row: dict) -> bool:
    return row["Correctness"] != "Correct" or any(row.get(f) == "yes" for f in REVIEW_FLAGS)


def is_clean_correct(row: dict) -> bool:
    return row["Correctness"] == "Correct" and not any(row.get(name) == "yes" for name, _ in FLAGS)


# ---------- main ----------

def load_questions(document: str) -> dict:
    _, questions = read_csv(HERE / QUESTIONS_FOR_DOCUMENT[document])
    return {q["ID"].strip(): q for q in questions}


def grader_setup(document: str, rules_path: Path, system_suffix: str = "") -> tuple[str, list, dict]:
    """PDF data, system prompt and output schema for grading answers about one document."""
    rules = rules_path.read_text(encoding="utf-8").strip()
    system = [{"type": "text", "text": GRADER_INSTRUCTIONS.format(rules=rules) + system_suffix}]
    return b64(HERE / document), system, output_schema(document in EASY_READ_DOCUMENTS)


def grade_into(out: dict, client, setup: tuple, row: dict, q: dict, document: str, usage: dict,
               extra: str = "") -> None:
    pdf_data, system, schema = setup
    easy_read = document in EASY_READ_DOCUMENTS
    try:
        out.update(grade(client, system, pdf_data, schema, row, q, document, easy_read, usage, extra))
    except (anthropic.APIError, OSError, ValueError, KeyError, StopIteration) as e:
        # The SDK already retries rate limits and server errors; record and move on.
        out.update({"Correctness": "ERROR", "Grader Reason": f"{type(e).__name__}: {e}"})
    if not easy_read:
        out["Leakage"] = "n/a"


def score_file(client, results_path: Path, limit: int | None, usage: dict, rules_path: Path,
               system_suffix: str = "", extra_for=None) -> list[dict]:
    """system_suffix is appended to the grader's system prompt; extra_for(row) returns extra text for one
    answer's request. Both default to nothing, which grades exactly as before."""
    columns, rows = read_csv(results_path)
    document = document_for(rows, columns, results_path)
    by_id = load_questions(document)
    if limit:
        rows = rows[:limit]

    normalized_doc = normalize(pdf_text(HERE / document))
    setup = grader_setup(document, rules_path, system_suffix)

    print(f"\n{results_path.name}: {document} + {QUESTIONS_FOR_DOCUMENT[document]}, {len(rows)} answers")
    file_usage = new_usage()
    scored = []
    for i, row in enumerate(rows, 1):
        q = by_id.get(row["ID"].strip())
        if q is None:
            sys.exit(f"{results_path.name}: question ID {row['ID']} not in {QUESTIONS_FOR_DOCUMENT[document]}")
        answer = row["Claude Answer"]
        checked, missing, from_question = check_quotes(answer, normalized_doc, q["Question"])
        out = dict(row)
        out.update({
            "Expected Answer (questions file)": q["Expected Answer"],
            "Source": q["Source"],
            "Change": q.get("Change", ""),
            "Word Count": word_count(answer),
            "Shortcut (code)": "yes" if is_shortcut(answer) else "no",
            "Quotes Checked": checked,
            "Quotes Not Found": " | ".join(missing),
            "Quotes From Question": " | ".join(from_question),
        })
        print(f"[{i}/{len(rows)}] Q{row['ID']} run {row.get('Run', '')} ... ", end="", flush=True)
        grade_into(out, client, setup, row, q, document, file_usage, extra_for(row) if extra_for else "")
        print(out["Correctness"])
        scored.append(out)

    SCORED_DIR.mkdir(exist_ok=True)
    out_path = SCORED_DIR / f"{results_path.stem}_scored.csv"
    out_columns = [c.lstrip("﻿") for c in columns] + [c for c in NEW_COLUMNS if c not in columns]
    write_csv(out_path, out_columns, scored)
    print(f"Saved {out_path}")
    print_usage(f"Tokens for {results_path.name}", file_usage)
    for k in usage:
        usage[k] += file_usage[k]
    return tag_rows(scored, results_path, document)


def scored_path(results_path: Path) -> Path:
    return SCORED_DIR / f"{results_path.stem}_scored.csv"


def read_scored(results_path: Path) -> tuple[list[str], list[dict], str]:
    path = scored_path(results_path)
    if not path.is_file():
        sys.exit(f"No scored file for {results_path.name}: run without --rescore first")
    columns, rows = read_csv(path)
    original_columns, original_rows = read_csv(results_path)
    return columns, rows, document_for(original_rows, original_columns, results_path)


def tag_rows(rows: list[dict], results_path: Path, document: str) -> list[dict]:
    for row in rows:
        row["Results File"] = results_path.name
        row["Document"] = document
    return rows


def rescore_file(client, results_path: Path, flag: str, usage: dict, rules_path: Path, backup_dir: Path) -> int:
    """Regrade the rows of a scored file that have flag == yes, and save the file in place."""
    columns, rows, document = read_scored(results_path)
    targets = [r for r in rows if r.get(flag) == "yes"]
    print(f"\n{results_path.name}: {len(targets)} rows flagged {flag}")
    if not targets:
        return 0
    by_id = load_questions(document)
    setup = grader_setup(document, rules_path)
    file_usage = new_usage()
    for i, row in enumerate(targets, 1):
        before = f"{row['Correctness']}, {flag} yes"
        print(f"[{i}/{len(targets)}] Q{row['ID']} run {row.get('Run', '')} ({before}) -> ", end="", flush=True)
        grade_into(row, client, setup, row, by_id[row["ID"].strip()], document, file_usage)
        print(f"{row['Correctness']}, {flag} {row.get(flag, '')}")
    backup_dir.mkdir(parents=True, exist_ok=True)
    path = scored_path(results_path)
    shutil.copy2(path, backup_dir / path.name)
    write_csv(path, columns, rows)
    print(f"Saved {path} (previous version in {backup_dir.name}/)")
    print_usage(f"Tokens for {results_path.name}", file_usage)
    for k in usage:
        usage[k] += file_usage[k]
    return len(targets)


def write_review(all_rows: list[dict]) -> None:
    flagged = [r for r in all_rows if needs_review(r)]
    for r in flagged:
        r["Selected For"] = "Not Correct or flagged"
    clean = [r for r in all_rows if is_clean_correct(r)]
    sample = random.Random(RANDOM_SEED).sample(clean, min(REVIEW_SAMPLE_SIZE, len(clean)))
    for r in sample:
        r["Selected For"] = "Random sample of Correct, no flags"
    columns = [
        "Results File", "Document", "Prompt File", "ID", "Run", "Question",
        "Expected Answer (questions file)", "Source", "Change", "Claude Answer",
        "Word Count", "Shortcut (code)", "Quotes Checked", "Quotes Not Found", "Quotes From Question",
        "Correctness", *[name for name, _ in FLAGS], "Grader Reason", "Selected For", "My review",
    ]
    path = SCORED_DIR / f"review_{datetime.now().strftime('%Y%m%d-%H%M%S')}.csv"
    write_csv(path, columns, [{**r, "My review": ""} for r in flagged + sample])
    print(f"\nSaved {path} ({len(flagged)} not Correct or flagged, {len(sample)} sampled Correct)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Score evaluation results files")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--results", help="One results file (name in results/ or a path)")
    group.add_argument("--all", action="store_true", help="Score the four main results files")
    parser.add_argument("--limit", type=int, help="Only score the first N answers of each file")
    parser.add_argument("--rules", default="scoring.md", help="Scoring rules file (default: scoring.md)")
    parser.add_argument("--rescore", metavar="FLAG", choices=[name for name, _ in FLAGS],
                        help="Regrade only rows of the existing scored files that have this flag, "
                             "then rebuild the review file from all four scored files")
    args = parser.parse_args()
    if args.rescore and args.limit:
        parser.error("--limit can't be used with --rescore")

    rules_path = Path(args.rules)
    rules_path = rules_path if rules_path.is_absolute() else HERE / rules_path
    if not rules_path.is_file():
        sys.exit(f"Scoring rules not found: {rules_path}")
    print(f"Scoring rules: {rules_path}")

    load_dotenv(HERE / ".env")
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY loaded from .env

    names = MAIN_RESULTS_FILES if args.all else [args.results]
    usage = new_usage()
    if args.rescore:
        backup_dir = SCORED_DIR / f"before_rescore_{datetime.now().strftime('%Y%m%d-%H%M%S')}"
        for name in names:
            rescore_file(client, resolve_results_file(name), args.rescore, usage, rules_path, backup_dir)
        # The review covers every scored file, rescored or not.
        all_rows = []
        for name in MAIN_RESULTS_FILES:
            path = resolve_results_file(name)
            _, rows, document = read_scored(path)
            all_rows += tag_rows(rows, path, document)
    else:
        all_rows = []
        for name in names:
            all_rows += score_file(client, resolve_results_file(name), args.limit, usage, rules_path)
    write_review(all_rows)
    print_usage("\nTotal tokens this run", usage)


if __name__ == "__main__":
    main()

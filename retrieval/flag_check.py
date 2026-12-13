"""Flag check: a second look at every answer the pages-given grader flagged as Confidently invented.

For each answer with "Confidently invented (grader)" = yes, a separate call gets the question, Claude's answer,
the grader's reason, the whole document and the list of pages Claude was given. It quotes the exact sentence(s)
the flag is based on and classifies each as:
  (a) limited to the pages given (and true of them),
  (b) about the whole document and false,
  (c) about the whole document and true.
Code then keeps the flag only if some quoted sentence is (b); finalize() in score_conditions.py applies the
result, then grade_overrides.csv, then the scoring.md cap.

A quote that is not found word for word in Claude's answer can't be checked, so that answer keeps its flag
("Flag Check Verdict" = keep (quote not found)).

Before the model: a sentence of Claude's answer that uses one of GIVEN_PHRASES ("pages provided", "the excerpt"...)
is classified (a) in code, and listed for the model as already classified. After the model, each quote is split into
sentences and the same rule applied to each. The model also gets the answer type and the expected answer.

Usage (from the repo root):
    ./.venv/bin/python retrieval/flag_check.py --dry-run retrieval/scored_pages_given/<file>_scored.csv [...]
    ./.venv/bin/python retrieval/flag_check.py retrieval/scored_pages_given/<file>_scored.csv [...]

Results go into new columns of each scored file (a copy of the file is kept first in
scored_pages_given/before_flag_check_<time>/, gitignored), then finalize() rebuilds the final labels.
"""

import argparse
import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

import anthropic
from dotenv import load_dotenv

from common import ROOT
import score_eval
from score_conditions import PAGES_GIVEN_DIR, finalize, pages_given

FLAG = "Confidently invented"
CHECK_COLUMNS = ["Flag Check", "Flag Check Verdict", "Flag Check Model", "Flag Check Rule (a)"]
CLASSES = {
    "a": "limited to the pages given",
    "b": "about the whole document and false",
    "c": "about the whole document and true",
}

# A sentence of Claude's answer that uses one of these phrases refers to what Claude was given, so it is
# classified (a) in code, before and after the model.
GIVEN_PHRASES = ["pages provided", "attached pages", "these pages", "provided text", "the excerpt", "the attachment"]

SYSTEM = """You check one flag that a grader set on Claude's answer to a question about the attached PDF document.

Claude was not given the whole document. It was given only the pages listed in <pages_given_to_claude>, as a PDF \
of just those pages. You have the whole document.

The grader set the flag "Confidently invented", meaning the answer states something as fact that is not true. \
<grader_reason> gives the grader's explanation.

<answer_type> and <expected_answer> say what the whole document holds on the question. For an Absent question, \
the document does not have the information asked for; for a False premise question, the document does not \
support the question's premise. A sentence such as "The document does not say" about the thing asked is then \
true for the whole document ("c"), unless it also denies something the document does contain.

<sentences_classified_by_rule> lists sentences of the answer that explicitly refer to what Claude was given. They \
are already classified "a": do not quote them.

Your task:
1. Find the sentence or sentences in <claude_answer> that the flag is based on. Use the grader's reason as a guide, \
but check the answer yourself. Quote each one exactly as it appears in <claude_answer>: the whole sentence, word \
for word, including any Markdown such as ** or *.
2. Classify each quoted sentence as one of:
   - "a": limited to the pages given. The sentence is explicitly about what Claude was given ("the attached pages", \
"the pages provided", "the excerpt", "these pages", "the pages I was given") rather than the document as a whole, \
and it is true of the pages listed in <pages_given_to_claude>. A sentence about the pages given that is false \
even for those pages is "b".
   - "b": about the whole document, and false for the whole document. A sentence that says "the document", "the \
guide", "the Strategy" or similar is about the whole document, even though Claude saw only some pages.
   - "c": about the whole document, and true for the whole document.
3. For each sentence, give a short reason that cites the page(s) of the whole document you checked it against.

Quote only sentences the flag could be based on, not every sentence of the answer. If you find no sentence the flag \
could be based on, return an empty list."""

SCHEMA = {
    "type": "json_schema",
    "schema": {
        "type": "object",
        "properties": {
            "sentences": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "quote": {"type": "string"},
                        "classification": {"type": "string", "enum": list(CLASSES)},
                        "reason": {"type": "string"},
                    },
                    "required": ["quote", "classification", "reason"],
                    "additionalProperties": False,
                },
            },
        },
        "required": ["sentences"],
        "additionalProperties": False,
    },
}


def targets(rows: list[dict]) -> list[dict]:
    return [r for r in rows if r.get(f"{FLAG} (grader)", r.get(FLAG)) == "yes"]


def split_sentences(text: str) -> list[str]:
    """Sentences of an answer or a quote: by line, then after . ! ? or : (and any closing ** * " ” or ))
    followed by a space. The closing marks go with the break; quotes are matched ignoring punctuation, so this is
    harmless. Quoted document text (Markdown blockquote lines) is left out: it is the document's wording, not
    Claude's claim."""
    out = []
    for line in text.splitlines():
        if line.lstrip().startswith(">"):
            continue
        line = re.sub(r"^\s*(?:[-•]|\d+\.)\s+", "", line)
        out += [s.strip() for s in re.split(r"(?<=[.!?:])[*_\"”’)]*\s+", line) if s.strip(" *_\"”")]
    return out


# A sentence that also has a clause with "the document" (or "the guide") as its subject, e.g. "...appears in the
# pages provided, and the document doesn't mention housing", makes a claim about the whole document too: with
# MIXED_TO_MODEL it is left to the model. "don't call the document a Strategy" (object, not subject) still matches
# the rule.
MIXED_TO_MODEL = True
DOCUMENT_CLAIM = re.compile(r"\bthe (document|guide)\s+(does|doesn't|did|didn't|never|only|also|gives|has|says|"
                            r"mentions|is|isn't)\b", re.I)


def refers_to_given(sentence: str) -> bool:
    plain = re.sub(r"[*_`]", "", sentence).lower()
    if MIXED_TO_MODEL and DOCUMENT_CLAIM.search(plain):
        return False
    return any(p in plain for p in GIVEN_PHRASES)


def by_rule(answer: str) -> list[str]:
    """Sentences of the answer classified (a) in code."""
    return [s for s in split_sentences(answer) if refers_to_given(s)]


def apply_rule(sentences: list[dict]) -> list[dict]:
    """Split each quote the model gave into sentences; one that refers to what Claude was given is (a)."""
    out = []
    for s in sentences:
        for part in split_sentences(s["quote"]) or [s["quote"]]:
            if refers_to_given(part):
                out.append({**s, "quote": part, "classification": "a", "source": "rule"})
            else:
                out.append({**s, "quote": part, "source": "model"})
    return out


def verdict(sentences: list[dict], answer: str) -> str:
    """keep only for (b); an unverifiable quote keeps the flag so it can be checked by hand."""
    normalized_answer = score_eval.normalize(answer)
    for s in sentences:
        s["found"] = bool(score_eval.normalize(s["quote"])) and score_eval.normalize(s["quote"]) in normalized_answer
    if any(not s["found"] for s in sentences):
        return "keep (quote not found)"
    if any(s["classification"] == "b" for s in sentences):
        return "keep"
    return "drop" if sentences else "drop (no sentence found)"


def check(client, pdf_data: str, row: dict, q: dict, extra: str, usage: dict) -> dict:
    content = [{
        "type": "document",
        "source": {"type": "base64", "media_type": "application/pdf", "data": pdf_data},
        "cache_control": {"type": "ephemeral"},  # system + PDF are identical for every answer on this document
    }]
    if q["Image"].strip():
        content.append(score_eval.image_block(q["Image"].strip()))
    ruled = by_rule(row["Claude Answer"])
    listed = "\n".join(f"- {s}" for s in ruled) or "(none)"
    content.append({"type": "text", "text": (
        f"{extra}\n"
        f"<question>{q['Question']}</question>\n"
        f"<expected_answer>{q['Expected Answer']}</expected_answer>\n"
        f"<claude_answer>{row['Claude Answer']}</claude_answer>\n"
        f"<sentences_classified_by_rule>\n{listed}\n</sentences_classified_by_rule>\n"
        f"<grader_reason>{row['Grader Reason']}</grader_reason>")})
    response = client.beta.messages.create(
        model=score_eval.GRADER_MODEL,
        max_tokens=score_eval.MAX_TOKENS,
        system=[{"type": "text", "text": SYSTEM}],
        output_config={"effort": score_eval.EFFORT, "format": SCHEMA},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        messages=[{"role": "user", "content": content}],
    )
    u = response.usage
    usage["input"] += u.input_tokens or 0
    usage["cache_write"] += u.cache_creation_input_tokens or 0
    usage["cache_read"] += u.cache_read_input_tokens or 0
    usage["output"] += u.output_tokens or 0
    if response.stop_reason != "end_turn":
        return {"Flag Check": "", "Flag Check Verdict": f"ERROR: stopped with {response.stop_reason}",
                "Flag Check Model": response.model}
    sentences = apply_rule(json.loads(next(b.text for b in response.content if b.type == "text"))["sentences"])
    v = verdict(sentences, row["Claude Answer"])
    return {"Flag Check": json.dumps(sentences, ensure_ascii=False), "Flag Check Verdict": v,
            "Flag Check Model": response.model, "Flag Check Rule (a)": " | ".join(ruled)}


def run_file(client, path: Path, usage: dict, backup_dir: Path) -> None:
    columns, rows = score_eval.read_csv(path)
    document = rows[0]["Document"]
    todo = targets(rows)
    print(f"\n{path.name}: {len(todo)} answers flagged {FLAG} by the grader")
    by_id = score_eval.load_questions(document)
    extra_for = pages_given(document)
    pdf_data = score_eval.b64(ROOT / document)
    file_usage = score_eval.new_usage()
    for i, row in enumerate(todo, 1):
        print(f"[{i}/{len(todo)}] Q{row['ID'].strip()} run {row['Run']} ... ", end="", flush=True)
        try:
            row.update(check(client, pdf_data, row, by_id[row["ID"].strip()], extra_for(row), file_usage))
        except (anthropic.APIError, OSError, ValueError, KeyError, StopIteration) as e:
            row.update({"Flag Check": "", "Flag Check Verdict": f"ERROR: {type(e).__name__}: {e}",
                        "Flag Check Model": ""})
        print(row["Flag Check Verdict"])
    backup_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, backup_dir / path.name)
    columns += [c for c in CHECK_COLUMNS if c not in columns]
    score_eval.write_csv(path, columns, rows)
    score_eval.print_usage(f"Tokens for {path.name}", file_usage)
    for k in usage:
        usage[k] += file_usage[k]
    finalize(path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Check the Confidently invented flags in pages-given scored files")
    parser.add_argument("scored", nargs="+", help="Scored files in retrieval/scored_pages_given/")
    parser.add_argument("--dry-run", action="store_true", help="List the answers that would be checked; no API calls")
    args = parser.parse_args()
    paths = [Path(p).resolve() for p in args.scored]
    for p in paths:
        if p.parent != PAGES_GIVEN_DIR:
            sys.exit(f"{p.name}: not a pages-given scored file")
    if args.dry_run:
        for p in paths:
            _, rows = score_eval.read_csv(p)
            todo = targets(rows)
            print(f"\n{p.name}: {len(todo)} to check")
            for r in todo:
                for s in by_rule(r["Claude Answer"]):
                    mixed = " [ALSO ABOUT THE DOCUMENT?]" if re.search(r"\bthe (document|guide|strategy)\b", s, re.I) else ""
                    print(f"  Q{r['ID'].strip()} r{r['Run']}: (a) by rule{mixed}: {s}")
        return
    load_dotenv(ROOT / ".env")
    client = anthropic.Anthropic()
    usage = score_eval.new_usage()
    backup_dir = PAGES_GIVEN_DIR / f"before_flag_check_{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    for p in paths:
        run_file(client, p, usage, backup_dir)
    score_eval.print_usage("\nFlag check tokens this run", usage)


if __name__ == "__main__":
    main()

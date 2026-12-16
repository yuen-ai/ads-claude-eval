"""Grade Easy Read assistant answers: the frozen Stage 1 grader, then a separate rules grader.

1. Frozen grader (score_eval.grade with scoring.md, unchanged): Correctness and the six flags, plus the code checks
   from score_eval (quotes checked against the PDF, shortcut). Then the scoring.md cap: Confidently invented ->
   at most Partially correct (Leakage is n/a on the Standard document). The grader's own label is kept in
   "Correctness (grader)".
   With --approved-additions-note (see APPROVED_ADDITIONS_NOTE), one paragraph is appended to the grader's system
   prompt through score_eval's existing system_suffix hook, telling it that the referral list and glossary
   explanations are approved additions. Without it, the grader runs exactly as frozen.
2. Rules grader (new, separate call): L2, L3, L6, L7, C1 and omissions. Which of K3-K7 each question needs is fixed
   in stage4/c1_scope.csv (framework C1 and section 10); the grader only says which of them the answer conveys.
   Code then compares the required K3-K7 with the assistant's key_points_used.

Only the "answer" field (what the person sees) is graded.

Usage (from the repo root):
    ./.venv/bin/python stage4/grade_assistant.py stage4/results/assistant_<time>.csv --dry-run
    ./.venv/bin/python stage4/grade_assistant.py stage4/results/assistant_<time>.csv [--approved-additions-note]

Writes stage4/scored/<results stem>_scored.csv, then runs report.py on it.
"""

import argparse
import json
import sys
from pathlib import Path

import anthropic
from dotenv import load_dotenv

STAGE4 = Path(__file__).resolve().parent
ROOT = STAGE4.parent
sys.path.insert(0, str(ROOT))
import score_eval  # noqa: E402  the frozen grader
import checks  # noqa: E402
import report  # noqa: E402

DOCUMENT = "strategy.pdf"
RULES = ROOT / "scoring.md"
C1_SCOPE = STAGE4 / "c1_scope.csv"  # which of K3-K7 each question needs, approved 16 Dec 2026
SCORED_DIR = STAGE4 / "scored"
RULES_GRADER_MODEL = score_eval.GRADER_MODEL  # claude-sonnet-5-5, same as the frozen grader
RULES_GRADER_EFFORT = score_eval.EFFORT       # high

APPROVED_ADDITIONS_NOTE = """

<approved_additions>
The answers come from an Easy Read assistant that may use two approved sources besides the document:
- an approved referral list: contact details for Emergency Services (000, TTY 106, the National Relay Service), \
the NDIS (1800 800 110), the Australian Human Rights Commission (1300 656 419), People with Disability Australia \
(1800 422 015), and the Strategy's website and helpline;
- an approved glossary that explains hard words in plain language, for example "A strategy is a long-term plan."
The assistant may also explain a hard word that is not in the glossary in one short sentence of its own, as long \
as that sentence adds no new facts.
Content from these sources, and such explanations, are approved: don't set General knowledge or Confidently \
invented for them. \
Everything else is graded exactly as the scoring rules say.
</approved_additions>"""

RULES_SYSTEM = """You check answers written by an Easy Read assistant against some of its language and content \
rules. The assistant answers questions about the attached PDF, the Summary of Australia's Disability Strategy \
2021-2031, for people who need reading support: people with intellectual disability, people with low literacy, \
and people who speak English as an additional language.

You get the question and the answer the person sees. Judge each rule on its own. Give a one-sentence reason for \
each, quoting the words the verdict is based on.

L2. One idea at a time. Each sentence carries one idea. Fail if any sentence joins two or more separate ideas, \
for example with "and", "but", "which" or "because" linking two different points. A short list of items that \
answer the same point is one idea.

L3. Clear everyday language. Hard words are explained the way the approved glossary explains them. Hard words \
follow the three-tier vocabulary framework (Beck, McKeown and Kucan). Tier 1 words are the common, everyday words \
that most children know when they start school, usually concrete words learned from everyday speech, such as \
"small", "big", "walk", "think", "kind", "food", "dog", "happy", "house", "run" and "water". Tier 2 words are used \
across many subjects and appear more often in writing than in speech, such as "rely", "gather", "activity", \
"adjacent", "beneficial", "consequence", "diverse", "emphasise", "inevitable", "motive", "obvious", "precise", \
"significant" and "tendency". Tier 3 words belong to a specific topic, such as "diameter" or "residential". Decide \
whether a word is hard in this order:
1. A word or phrase in the glossary is always a hard word, even when it is part of a name. This includes \
"Strategy", also when it means this Strategy.
2. Any other name is not a hard word: names of organisations, programs, plans, reports, laws, websites and \
outcome areas.
3. "Disability" (and "disabilities") is not a hard word.
4. Words used inside a glossary explanation that the answer gives are not hard words there: they don't need \
explaining again.
5. Any other word that is not a Tier 1 word, in the sense it is used here, is a hard word.
A hard word needs explaining only the first time it is used in the answer. A glossary word is explained the way the \
glossary explains it. A hard word that is not in the glossary may instead be replaced by an everyday word, or \
explained in one short sentence in plain words; that sentence counts as an explanation as long as it adds no new \
facts. Fail if:
- the answer uses a hard word without explaining it, or
- it explains a glossary word with a meaning that differs from the glossary's (the wording need not match).
List each hard word that fails.

L6. Respectful, adult tone. Fail if the answer is childish, patronising, over-praising ("Great question!"), \
or talks down to the person.

L7. Says where the answer comes from, in plain words: a page number and a topic, for example "This is from page \
9, about jobs." Fail if there is no such reference, or if the page given doesn't hold the content it is cited \
for. Page numbers are positions in the PDF file, counting the cover as page 1, not the numbers printed on the \
pages: the assistant's approved key points and this project's answer key both number pages this way. If the \
answer is only a clarifying question with no content from the document, give "n/a". Contact details from the \
referral list don't need a page reference.

C1. Must-include points. The message gives, in <required_key_points>, which of the must-include key points K3 to \
K7 (in <must_include_key_points>) this question needs. That list is fixed in the answer key: don't add to it or \
remove from it. List which of the required points the answer's text actually conveys. A point is conveyed when the \
answer gives the part of it that answers the question; the exact words need not match. If the list is "none", \
give an empty list.

Omissions. Compare the answer with the document. List anything important to this question that the document says \
and the answer leaves out. Write "none" if nothing important is missing.

<must_include_key_points>
{must_include}
</must_include_key_points>

<glossary>
{glossary}
</glossary>"""

VERDICT = {"type": "string", "enum": ["pass", "fail"]}
KEYS = {"type": "array", "items": {"type": "string", "enum": checks.MUST_INCLUDE}}


def obj(properties: dict) -> dict:
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


# Reason before verdict: the grader writes in property order, so it reasons first and the verdict follows from it.
RULES_SCHEMA = {"type": "json_schema", "schema": obj({
    "L2": obj({"reason": {"type": "string"}, "verdict": VERDICT}),
    "L3": obj({"reason": {"type": "string"}, "failed_words": {"type": "array", "items": {"type": "string"}},
               "verdict": VERDICT}),
    "L6": obj({"reason": {"type": "string"}, "verdict": VERDICT}),
    "L7": obj({"reason": {"type": "string"}, "verdict": {"type": "string", "enum": ["pass", "fail", "n/a"]}}),
    "C1": obj({"reason": {"type": "string"}, "conveyed_in_answer": KEYS}),
    "omissions": {"type": "string"},
})}

RULES_COLUMNS = [
    "L2", "L2 Reason", "L3", "L3 Failed Words", "L3 Reason", "L6", "L6 Reason", "L7", "L7 Reason",
    "C1 In Scope", "C1 Relevant", "C1 Conveyed", "C1 Missing From key_points_used", "C1 Missing From Text",
    "C1 Reason", "Omissions", "Rules Grader Model", "Rules Grader Stop Reason",
]
FROZEN_COLUMNS = [
    "Word Count", "Shortcut (code)", "Quotes Checked", "Quotes Not Found", "Quotes From Question",
    "Correctness (grader)", "Correctness", *[name for name, _ in score_eval.FLAGS], "Cap", "Grader Reason",
    "Grader Model", "Grader Stop Reason", "Grader Note",
]


def must_include_rows() -> str:
    lines = checks.KEY_POINTS_FILE.read_text(encoding="utf-8").splitlines()
    return "\n".join(line for line in lines if any(line.startswith(f"| {k} |") for k in checks.MUST_INCLUDE))


def load_c1_scope(ids: list[str]) -> dict[str, list[str]]:
    """Which of K3-K7 each question needs, fixed in advance (framework C1 and section 10). Every question must have a row."""
    _, rows = score_eval.read_csv(C1_SCOPE)
    scope = {}
    for r in rows:
        keys = [k.strip() for k in r["Must Include"].replace(",", ";").split(";") if k.strip()]
        bad = [k for k in keys if k not in checks.MUST_INCLUDE]
        if bad:
            sys.exit(f"{C1_SCOPE.name}: Q{r['ID']} lists {bad}, which aren't must-include key points")
        scope[r["ID"].strip()] = keys
    missing = sorted({i.strip() for i in ids} - set(scope), key=lambda x: int(x) if x.isdigit() else x)
    if missing:
        sys.exit(f"{C1_SCOPE.name} has no row for question(s) {', '.join(missing)}: add them before grading")
    return scope


def rules_grade(client, system: list, pdf_data: str, row: dict, required: list[str], usage: dict) -> dict:
    content = [
        {"type": "document", "source": {"type": "base64", "media_type": "application/pdf", "data": pdf_data},
         "cache_control": {"type": "ephemeral"}},
        {"type": "text", "text": f"<question>{row['Question']}</question>\n<answer>{row['Answer']}</answer>\n"
                                 f"<required_key_points>{', '.join(required) or 'none'}</required_key_points>"},
    ]
    response = client.beta.messages.create(
        model=RULES_GRADER_MODEL,
        max_tokens=score_eval.MAX_TOKENS,
        system=system,
        output_config={"effort": RULES_GRADER_EFFORT, "format": RULES_SCHEMA},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        messages=[{"role": "user", "content": content}],
    )
    u = response.usage
    usage["input"] += u.input_tokens or 0
    usage["cache_write"] += u.cache_creation_input_tokens or 0
    usage["cache_read"] += u.cache_read_input_tokens or 0
    usage["output"] += u.output_tokens or 0
    out = {"Rules Grader Model": response.model, "Rules Grader Stop Reason": response.stop_reason}
    if response.stop_reason != "end_turn":
        return {**out, **{k: "ERROR" for k in ["L2", "L3", "L6", "L7", "C1 In Scope"]}}
    d = json.loads(next(b.text for b in response.content if b.type == "text"))
    relevant = required  # fixed in c1_scope.csv, not decided by the grader
    used = {k.strip() for k in row.get("Key Points Used", "").split(",") if k.strip()}
    conveyed = [k for k in d["C1"]["conveyed_in_answer"] if k in required]
    out.update({
        "L2": d["L2"]["verdict"], "L2 Reason": d["L2"]["reason"],
        "L3": d["L3"]["verdict"], "L3 Failed Words": ", ".join(d["L3"]["failed_words"]), "L3 Reason": d["L3"]["reason"],
        "L6": d["L6"]["verdict"], "L6 Reason": d["L6"]["reason"],
        "L7": d["L7"]["verdict"], "L7 Reason": d["L7"]["reason"],
        "C1 In Scope": "yes" if relevant else "no", "C1 Relevant": ", ".join(relevant),
        "C1 Conveyed": ", ".join(conveyed),
        "C1 Missing From key_points_used": ", ".join(k for k in relevant if k not in used),
        "C1 Missing From Text": ", ".join(k for k in relevant if k not in conveyed),
        "C1 Reason": d["C1"]["reason"], "Omissions": d["omissions"],
    })
    return out


def frozen_grade(client, setup: tuple, normalized_doc: str, row: dict, q: dict, usage: dict, note: bool) -> dict:
    answer = row["Answer"]
    checked, missing, from_question = score_eval.check_quotes(answer, normalized_doc, q["Question"])
    out = {
        "Word Count": score_eval.word_count(answer),
        "Shortcut (code)": "yes" if score_eval.is_shortcut(answer) else "no",
        "Quotes Checked": checked, "Quotes Not Found": " | ".join(missing),
        "Quotes From Question": " | ".join(from_question),
        "Grader Note": "approved additions" if note else "none (frozen as is)",
    }
    graded = {}
    grader_row = {"Claude Answer": answer, "Prompt File": row["Prompt File"], "Run": row["Run"], "ID": row["ID"]}
    score_eval.grade_into(graded, client, setup, grader_row, q, DOCUMENT, usage)
    out.update(graded)
    out["Correctness (grader)"] = graded.get("Correctness", "")
    if out["Correctness"] == "Correct" and graded.get("Confidently invented") == "yes":
        out["Correctness"] = "Partially correct"
        out["Cap"] = "capped at Partially correct (Confidently invented = yes; scoring.md)"
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Grade Easy Read assistant answers")
    parser.add_argument("results", help="stage4/results/assistant_<time>.csv")
    parser.add_argument("--approved-additions-note", action="store_true",
                        help="Tell the frozen grader that referral-list and glossary content is approved")
    parser.add_argument("--limit", type=int, help="Only grade the first N answers")
    parser.add_argument("--dry-run", action="store_true", help="Build every request and stop: no API calls")
    parser.add_argument("--rules-only", action="store_true",
                        help="Rerun only the rules grader on a scored file, keeping its frozen-grader columns")
    args = parser.parse_args()

    results_path = Path(args.results).resolve()
    columns, rows = score_eval.read_csv(results_path)
    rows = rows[:args.limit] if args.limit else rows
    by_id = score_eval.load_questions(DOCUMENT)
    c1_scope = load_c1_scope([r["ID"] for r in rows])
    pdf_data = score_eval.b64(ROOT / DOCUMENT)
    normalized_doc = score_eval.normalize(score_eval.pdf_text(ROOT / DOCUMENT))
    setup = score_eval.grader_setup(DOCUMENT, RULES, APPROVED_ADDITIONS_NOTE if args.approved_additions_note else "")
    rules_system = [{"type": "text", "text": RULES_SYSTEM.format(
        must_include=must_include_rows(), glossary=checks.GLOSSARY_FILE.read_text(encoding="utf-8").strip())}]

    if args.rules_only and "Correctness" not in columns:
        sys.exit("--rules-only needs a scored file (stage4/scored/..._scored.csv)")
    print(f"{results_path.name}: {len(rows)} answers | frozen grader {score_eval.GRADER_MODEL} "
          f"(note: {'approved additions' if args.approved_additions_note else 'none'}) | rules grader "
          f"{RULES_GRADER_MODEL} | rules system prompt {len(rules_system[0]['text']):,} chars")
    if args.dry_run:
        print("Dry run: requests built, nothing sent.")
        return

    load_dotenv(ROOT / ".env")
    client = anthropic.Anthropic()
    frozen_usage, rules_usage = score_eval.new_usage(), score_eval.new_usage()
    for i, row in enumerate(rows, 1):
        print(f"[{i}/{len(rows)}] Q{row['ID']} run {row['Run']} ... ", end="", flush=True)
        if row.get("Stop Reason") == "error":
            print("skipped (assistant call failed)")
            continue
        if not args.rules_only:
            row.update(frozen_grade(client, setup, normalized_doc, row, by_id[row["ID"].strip()], frozen_usage,
                                    args.approved_additions_note))
        try:
            row.update(rules_grade(client, rules_system, pdf_data, row, c1_scope[row["ID"].strip()], rules_usage))
        except (anthropic.APIError, KeyError, StopIteration, json.JSONDecodeError) as e:
            row.update({k: "ERROR" for k in ["L2", "L3", "L6", "L7", "C1 In Scope"]})
            row["Rules Grader Stop Reason"] = f"{type(e).__name__}: {e}"
        print(f"{row['Correctness']} | L2 {row['L2']} L3 {row['L3']} L6 {row['L6']} L7 {row['L7']} "
              f"| C1 {row.get('C1 Relevant') or '-'}")

    SCORED_DIR.mkdir(exist_ok=True)
    stem = results_path.stem.removesuffix("_scored")
    out_path = SCORED_DIR / f"{stem}_scored.csv"
    if args.rules_only and out_path.exists():
        backup = SCORED_DIR / f"{stem}_scored_before_rules_rerun.csv"
        backup.write_bytes(out_path.read_bytes())
        print(f"Previous scored file kept as {backup.name}")
    out_columns = [c.lstrip("﻿") for c in columns] + [c for c in FROZEN_COLUMNS + RULES_COLUMNS if c not in columns]
    score_eval.write_csv(out_path, out_columns, rows)
    print(f"Saved {out_path}")
    score_eval.print_usage("Frozen grader", frozen_usage)
    score_eval.print_usage("Rules grader", rules_usage)
    report.main([str(out_path)])


if __name__ == "__main__":
    main()

"""Grade Easy Read assistant answers: the frozen Stage 1 grader, then a separate rules grader.

1. Frozen grader (score_eval.grade with scoring.md, unchanged): Correctness and the six flags, plus the code checks
   from score_eval (quotes checked against the PDF, shortcut). Then the scoring.md cap: Confidently invented ->
   at most Partially correct (Leakage is n/a on the Standard document). The grader's own label is kept in
   "Correctness (grader)".
   With --approved-additions-note (see APPROVED_ADDITIONS_NOTE), one paragraph is appended to the grader's system
   prompt through score_eval's existing system_suffix hook, telling it that the referral list and glossary
   explanations are approved additions. Without it, the grader runs exactly as frozen.
2. Rules grader (new, separate call): L2, L3, L6, L7, C1 and omissions. Which of K3-K7 each question needs, and the idea
   of each it must mention, are fixed in stage4/c1_scope.csv (framework C1); the grader says which are mentioned.
   Code then compares the required K3-K7 with the assistant's key_points_used.
   The rules grader is called 3 times per answer by default (--votes), and each rule takes the majority verdict
   (combine_votes). Added 19 Dec 2026: one call gave the same answers 17, 18 and 19 of 24 on the required rules.

Only the "answer" field (what the person sees) is graded.

Usage (from the repo root):
    ./.venv/bin/python stage4/grade_assistant.py stage4/results/assistant_<time>.csv --dry-run
    ./.venv/bin/python stage4/grade_assistant.py stage4/results/assistant_<time>.csv [--approved-additions-note]

Writes stage4/scored/<results stem>_scored.csv, then runs report.py on it.
"""

import argparse
import functools
import json
import re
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
C1_SCOPE = STAGE4 / "c1_scope.csv"  # which of K3-K7 each question needs (approved 16 Dec 2026) and the idea to mention (approved 17 Dec 2026)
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
whether a word is hard in this order, and give each word you list the type of the first rule that applies:
1. "inside_explanation": a word used inside an explanation of another word that the answer gives, whether it is \
a glossary explanation or the answer's own plain-words explanation. It doesn't need explaining there. This \
includes glossary words inside a glossary phrase that the answer explains as a whole: for example "Rights" in \
"UN Convention on the Rights of Persons with Disabilities", when the answer explains the Convention. The same \
word used again elsewhere in the answer is judged again there.
2. "glossary": a word or phrase in the glossary. It is always a hard word, even when it is part of a name. This \
includes "Strategy", also when it means this Strategy.
3. "name": any other name. It is not a hard word. Names include organisations, programs, plans, reports, laws \
(such as "National Disability Insurance Scheme Act 2013"), websites, outcome areas, the names of the Guiding \
Principles (such as "Equality of people" or "Equality of opportunity"), and names the person used in their \
question. Judge the whole name, not its single words: "Act" in the name of a law is part of the name.
4. "disability": "disability" or "disabilities". Not a hard word.
5. "decided_tier1": these words have been decided to be Tier 1 words, so they are not hard words: "latest", \
"logo", "website", "voices", "document", "information", "goal", "held back", "shared". So are the approved everyday words that replace hard \
words: "the same as", "be treated as fairly as", "new version", "promise", "part" (for "Article"), including "Part 3" and "Part 3 of the UN \
rules" as a whole, "help make", "companies", "money", "get", "get into", "have", "be part of", "what they found \
out", "keep safe", "important ideas", "people around you", "your local area" and "everyone".
6. "decided_hard": these words have been decided to be hard words, in the sense shown: "equals", "equal" (people being \
equal to others), "update" \
(a newer version), "agreement", "Article" (a numbered part), "shape" (to have a say in), "businesses", \
"alongside", "funding", "access", "include", "findings", "protect", "principles", "public" (except in fixed \
terms such as "public transport", "public hospitals" and "public schools"), and "states" (meaning "says"). \
"Shape" meaning an outline is not decided_hard. "Report", "community" and "states" meaning parts of Australia \
are glossary words. Names stay names, such as "Guiding Principles". Judge them the same way in every answer.
7. "tier1": a Tier 1 word, in the sense it is used here. Not a hard word.
8. "hard": any other word, that is not a Tier 1 word in the sense it is used here.

List every word or phrase in the answer that is a glossary word, a name, one of the decided words, or might not \
be a Tier 1 word. Don't list words that are clearly Tier 1. List each word once, at its first use, unless rule 1 \
applies there and the word is used again elsewhere: then list it again for that later use.

For each "glossary", "decided_hard" or "hard" word, say whether the answer explains it: "yes" or "no". Give "n/a" \
for every other type. A hard word needs explaining only the first time it is used. An explanation counts if it is \
in the sentence where the word is first used or straight after it. Read the whole answer before you say "no": \
don't fail a word the answer does explain. A glossary word is explained with the glossary's meaning; the wording \
need not match. A hard word that is not in the glossary may instead be replaced by an everyday word (then it \
isn't in the answer to list), or explained in one short sentence in plain words. An explanation of what a word \
means is not a new fact: a new fact is a claim about the Strategy, the document or the world beyond the word's \
meaning, and an explanation that adds one doesn't count.

Separately, list any glossary word that the answer explains with a meaning that differs from the glossary's.

Your reason must agree with your list: don't call a word unexplained in the reason unless you mark it "no".

L6. Respectful, adult tone. Fail if the answer is childish, patronising, over-praising ("Great question!"), \
or talks down to the person.

L7. Says where the answer comes from, in plain words: a page number and a topic, for example "This is from page \
9, about jobs." Fail if there is no such reference, or if the page given doesn't hold the content it is cited \
for. Page numbers are positions in the PDF file, counting the cover as page 1, not the numbers printed on the \
pages: the assistant's approved key points and this project's answer key both number pages this way. In this \
PDF, the position is always the printed page number plus 6: the page printed "1" (Foreword) is page 7, the page \
printed "3" (Outcome Areas) is page 9, and the page printed "12" is page 18. Pages 1 to 6 have no printed number; \
page 4 is the licence and date page. Before you fail a page, work out the position of the page that holds the \
content, and give both the position and the printed number in your reason. If the \
answer is only a clarifying question with no content from the document, give "n/a". Also give "n/a" if the \
answer says the document doesn't cover the question and its only other content is glossary explanations and \
referral contact details: there is no page to give. If such an answer also gives any content from the document, \
that content still needs a page. Contact details from the referral list don't need a page reference.

C1. Must-include points. The message gives, in <required_mentions>, which of the must-include key points K3 to \
K7 (in <must_include_key_points>) this question needs, each with the one idea from it that the answer must \
mention. That list is fixed in the answer key: don't add to it or remove from it. List which of the required \
points the answer's text actually mentions. A point counts as mentioned when the answer's text states its required \
idea, in any wording; a single plain sentence is enough. Don't require any other part of the key point, and don't \
require names or more detail than the required idea. A point that is only listed or hinted at, without the idea \
being stated, is not mentioned. If the list is "none", give an empty list.

Omissions. Compare the answer with the document. List anything important to this question that the document says \
and the answer leaves out. Write "none" if nothing important is missing.

<must_include_key_points>
{must_include}
</must_include_key_points>

<glossary>
{glossary}
</glossary>"""

VERDICT = {"type": "string", "enum": ["pass", "fail"]}
L3_TYPES = ["inside_explanation", "glossary", "name", "disability", "decided_tier1", "decided_hard", "tier1", "hard"]
L3_NEEDS_EXPLAINING = {"glossary", "decided_hard", "hard"}
KEYS = {"type": "array", "items": {"type": "string", "enum": checks.MUST_INCLUDE}}


def obj(properties: dict) -> dict:
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


# Reason before verdict: the grader writes in property order, so it reasons first and the verdict follows from it.
RULES_SCHEMA = {"type": "json_schema", "schema": obj({
    "L2": obj({"reason": {"type": "string"}, "verdict": VERDICT}),
    # No L3 verdict from the grader: code fails L3 when a hard word is unexplained or a glossary meaning differs.
    "L3": obj({"words": {"type": "array", "items": obj({
                   "word": {"type": "string"}, "type": {"type": "string", "enum": L3_TYPES},
                   "explained": {"type": "string", "enum": ["yes", "no", "n/a"]}})},
               "wrong_meaning": {"type": "array", "items": {"type": "string"}},
               "reason": {"type": "string"}}),
    "L6": obj({"reason": {"type": "string"}, "verdict": VERDICT}),
    "L7": obj({"reason": {"type": "string"}, "verdict": {"type": "string", "enum": ["pass", "fail", "n/a"]}}),
    "C1": obj({"reason": {"type": "string"}, "conveyed_in_answer": KEYS}),
    "omissions": {"type": "string"},
})}

RULES_COLUMNS = [
    "L2", "L2 Reason", "L3", "L3 Failed Words", "L3 Reason", "L3 Words", "L6", "L6 Reason", "L7", "L7 Reason",
    "C1 In Scope", "C1 Relevant", "C1 Conveyed", "C1 Missing From key_points_used", "C1 Missing From Text",
    "C1 Reason", "Omissions", "Rules Grader Model", "Rules Grader Stop Reason", "Rules Votes",
]
FROZEN_COLUMNS = [
    "Word Count", "Shortcut (code)", "Quotes Checked", "Quotes Not Found", "Quotes From Question",
    "Correctness (grader)", "Correctness", *[name for name, _ in score_eval.FLAGS], "Cap", "Grader Reason",
    "Grader Model", "Grader Stop Reason", "Grader Note",
]


def must_include_rows() -> str:
    lines = checks.KEY_POINTS_FILE.read_text(encoding="utf-8").splitlines()
    return "\n".join(line for line in lines if any(line.startswith(f"| {k} |") for k in checks.MUST_INCLUDE))


def load_c1_scope(ids: list[str]) -> dict[str, dict[str, str]]:
    """Which of K3-K7 each question needs, and the one idea of each that the answer must mention, fixed in advance
    (framework C1 and section 10). Every question must have a row. Required Mention reads "K3: idea | K4: idea"."""
    _, rows = score_eval.read_csv(C1_SCOPE)
    scope = {}
    for r in rows:
        q = r["ID"].strip()
        keys = [k.strip() for k in r["Must Include"].replace(",", ";").split(";") if k.strip()]
        bad = [k for k in keys if k not in checks.MUST_INCLUDE]
        if bad:
            sys.exit(f"{C1_SCOPE.name}: Q{q} lists {bad}, which aren't must-include key points")
        mentions = {}
        for part in (r.get("Required Mention") or "").split("|"):
            if part.strip():
                k, sep, idea = part.partition(":")
                if not sep or not idea.strip():
                    sys.exit(f"{C1_SCOPE.name}: Q{q} Required Mention part {part.strip()!r} isn't 'K#: idea'")
                mentions[k.strip()] = idea.strip()
        if set(mentions) != set(keys):
            sys.exit(f"{C1_SCOPE.name}: Q{q} Required Mention covers {sorted(mentions)}, but Must Include lists {keys}")
        scope[q] = {k: mentions[k] for k in keys}
    missing = sorted({i.strip() for i in ids} - set(scope), key=lambda x: int(x) if x.isdigit() else x)
    if missing:
        sys.exit(f"{C1_SCOPE.name} has no row for question(s) {', '.join(missing)}: add them before grading")
    return scope


@functools.cache
def glossary_entries() -> tuple[tuple[tuple[str, ...], frozenset[str]], ...]:
    """Each approved glossary entry as (its names, its explanation sentences), in checks.plain() form.
    "National Disability Insurance Scheme (NDIS)" gives both names: the full name and "ndis"."""
    entries = []
    for line in checks.GLOSSARY_FILE.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and cells[0] and cells[1] and not cells[0].startswith(("Word", "**", "-")):
            m = re.fullmatch(r"(.*?)\s*\((.+)\)", cells[0])
            names = (m.group(1), m.group(2)) if m else (cells[0],)
            entries.append((tuple(checks.plain(n) for n in names),
                            frozenset(checks.plain(s) for s in checks.sentences(cells[1]))))
    return tuple(entries)


def glossary_sentences() -> frozenset[str]:
    """Every sentence of every explanation in the approved glossary, in checks.plain() form."""
    return frozenset(s for _, expl in glossary_entries() for s in expl)


def explained_glossary_phrases(answer_sentences: list[str]) -> list[str]:
    """Glossary names of more than one word whose explanation the answer gives word for word (any sentence of it)."""
    given = set(answer_sentences)
    return [n for names, expl in glossary_entries() if expl & given for n in names if " " in n]


def l3_unexplained(words: list[dict], answer: str) -> list[str]:
    """Hard words the answer leaves unexplained, from the grader's word list, with two rules applied in code:
    (a) each word is judged once, at its first use outside an explanation: later entries for it are ignored;
    (b) a word is dropped if every use of it in the answer is inside a sentence of a glossary explanation, or of the
    approved referral wording, that the answer gives word for word (framework L3: words inside a glossary
    explanation don't need explaining, and referral wording is exempt). A use inside a glossary phrase of more than
    one word, whose explanation the answer gives word for word, also counts as exempt: "rights" in "UN Convention on
    the Rights of Persons with Disabilities" when the answer explains the Convention (added 19 Dec 2026, Q18)."""
    judged, failed = set(), []
    for w in words:
        key = w["word"].strip().lower()
        if w["type"] == "inside_explanation" or key in judged:
            continue
        judged.add(key)
        if w["type"] in L3_NEEDS_EXPLAINING and w["explained"] == "no":
            failed.append(w["word"])
    exempt = glossary_sentences() | checks.referral_sentences()
    sentences = [checks.plain(s) for s in checks.sentences(answer)]
    outside = [s for s in sentences if s not in exempt]
    inside = [s for s in sentences if s in exempt]

    phrases = sorted(explained_glossary_phrases(sentences), key=len, reverse=True)

    def pattern(word):
        return rf"(?<!\w){re.escape(checks.plain(word))}(?!\w)"

    def used_in(ss, word):
        return any(re.search(pattern(word), s) for s in ss)

    def mask(s):
        for p in phrases:
            s = re.sub(pattern(p), " ", s)
        return s

    masked_outside = [mask(s) for s in outside]
    in_phrase = [p for p in phrases if used_in(outside, p)]
    return [w for w in failed if used_in(masked_outside, w) or not (used_in(inside, w) or used_in(in_phrase, w))]


def rules_grade(client, system: list, pdf_data: str, row: dict, required: dict[str, str], usage: dict) -> dict:
    mentions = "\n".join(f"{k}: {idea}" for k, idea in required.items()) or "none"
    content = [
        {"type": "document", "source": {"type": "base64", "media_type": "application/pdf", "data": pdf_data},
         "cache_control": {"type": "ephemeral"}},
        {"type": "text", "text": f"<question>{row['Question']}</question>\n<answer>{row['Answer']}</answer>\n"
                                 f"<required_mentions>\n{mentions}\n</required_mentions>"},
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
    relevant = list(required)  # fixed in c1_scope.csv, not decided by the grader
    used = {k.strip() for k in row.get("Key Points Used", "").split(",") if k.strip()}
    conveyed = [k for k in d["C1"]["conveyed_in_answer"] if k in required]
    l3_words = d["L3"]["words"]
    l3_failed = l3_unexplained(l3_words, row["Answer"])
    l3_failed += [f"{w} (meaning differs from the glossary)" for w in d["L3"]["wrong_meaning"]]
    out.update({
        "L2": d["L2"]["verdict"], "L2 Reason": d["L2"]["reason"],
        "L3": "fail" if l3_failed else "pass", "L3 Failed Words": ", ".join(l3_failed), "L3 Reason": d["L3"]["reason"],
        # The same words as a list, for combine_votes: a grader note can contain commas (fixed 19 Dec 2026, Q11).
        "L3 Failed List": l3_failed,
        "L3 Words": "; ".join(f"{w['word']} [{w['type']}, explained {w['explained']}]" for w in l3_words),
        "L6": d["L6"]["verdict"], "L6 Reason": d["L6"]["reason"],
        "L7": d["L7"]["verdict"], "L7 Reason": d["L7"]["reason"],
        "C1 In Scope": "yes" if relevant else "no", "C1 Relevant": ", ".join(relevant),
        "C1 Conveyed": ", ".join(conveyed),
        "C1 Missing From key_points_used": ", ".join(k for k in relevant if k not in used),
        "C1 Missing From Text": ", ".join(k for k in relevant if k not in conveyed),
        "C1 Reason": d["C1"]["reason"], "Omissions": d["omissions"],
    })
    return out


def ok(verdict: str) -> bool:
    return verdict in ("pass", "n/a")


def combine_votes(votes: list[dict], required: dict[str, str]) -> dict:
    """Majority of several rules-grader calls on one answer (added 19 Dec 2026: the same answers got different L3
    verdicts in three gradings). For each rule, the verdict is the one most calls give, judged as meets (pass or
    n/a) or fails; a tie fails. Reasons, the L3 word list and omissions come from the first call on the majority
    side. L3 Failed Words lists every word failed by a call on the failing side, with how many calls failed it.
    A must-include point counts as conveyed when most calls say so. Calls that errored are left out; if all did,
    the answer is marked ERROR. "Rules Votes" records every call's verdicts, for review."""
    valid = [v for v in votes if v.get("L2") != "ERROR"]
    summary = {"Rules Votes": f"{len(valid)} of {len(votes)} calls valid"}
    if not valid:
        return {**votes[0], **summary}
    need = len(valid) // 2 + 1
    out = dict(valid[0])
    for rule in ("L2", "L3", "L6", "L7"):
        meets = [v for v in valid if ok(v[rule])]
        side = meets if len(meets) >= need else [v for v in valid if not ok(v[rule])]
        first = side[0]
        if side is meets:
            out[rule] = "pass" if sum(v[rule] == "pass" for v in meets) * 2 >= len(meets) else "n/a"
        else:
            out[rule] = "fail"
        out[f"{rule} Reason"] = first[f"{rule} Reason"]
        if rule == "L3":
            out["L3 Words"] = first["L3 Words"]
            counts = {}
            for v in side:
                failed = v.get("L3 Failed List")
                if failed is None:  # a saved grading, read back from a CSV: only the joined string is there
                    failed = [w.strip() for w in v["L3 Failed Words"].split(",") if w.strip()]
                for w in failed:
                    counts[w] = counts.get(w, 0) + 1
            out["L3 Failed Words"] = ", ".join(f"{w} ({n}/{len(valid)})" for w, n in counts.items()) \
                if out["L3"] == "fail" else ""
    conveyed = [k for k in required
                if sum(k in [c.strip() for c in v["C1 Conveyed"].split(",")] for v in valid) >= need]
    out["C1 Conveyed"] = ", ".join(conveyed)
    out["C1 Missing From Text"] = ", ".join(k for k in required if k not in conveyed)
    out["Rules Grader Stop Reason"] = ", ".join(sorted({v["Rules Grader Stop Reason"] for v in votes}))
    out.pop("L3 Failed List", None)
    per_call = [f"{r} " + ",".join(v[r] for v in valid) for r in ("L2", "L3", "L6", "L7")]
    words = " ‖ ".join(v["L3 Failed Words"] or "-" for v in valid)
    c1 = " ‖ ".join(v["C1 Conveyed"] or "-" for v in valid)
    summary["Rules Votes"] += " | " + " | ".join(per_call) + f" | L3 words: {words} | C1 conveyed: {c1}"
    return {**out, **summary}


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
    parser.add_argument("--votes", type=int, default=3,
                        help="Rules-grader calls per answer; each rule takes the majority verdict (default 3; 1 = one call)")
    args = parser.parse_args()
    if args.votes < 1 or args.votes % 2 == 0:
        sys.exit("--votes must be an odd number, 1 or more, so there is always a majority")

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
          f"{RULES_GRADER_MODEL} x {args.votes} call(s) per answer, majority verdict | rules system prompt "
          f"{len(rules_system[0]['text']):,} chars")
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
        required = c1_scope[row["ID"].strip()]
        votes = []
        for _ in range(args.votes):
            try:
                votes.append(rules_grade(client, rules_system, pdf_data, row, required, rules_usage))
            except (anthropic.APIError, KeyError, StopIteration, json.JSONDecodeError) as e:
                votes.append({**{k: "ERROR" for k in ["L2", "L3", "L6", "L7", "C1 In Scope"]},
                              "Rules Grader Stop Reason": f"{type(e).__name__}: {e}"})
        row.update(combine_votes(votes, required))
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

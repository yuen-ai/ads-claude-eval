"""Automatic checks for Easy Read assistant replies: JSON output, and language rules L1, L4, L5, L8, L9.

No API calls. Used by run_assistant.py; can also be run alone to self-test on the prompt file's example answer:
    python stage4/checks.py
"""

import functools
import json
import re
from pathlib import Path

STAGE4 = Path(__file__).resolve().parent
PROMPT_FILE = STAGE4 / "Easy_Read_Assistant_Prompt_v0.4.md"
KEY_POINTS_FILE = STAGE4 / "Approved_Key_Points_v1.0.md"
GLOSSARY_FILE = STAGE4 / "Approved_Glossary_v1.2.md"

ANSWER_BASIS = {"key_points", "source_document", "not_covered", "referral", "clarifying_question"}
REFERRALS = {"none", "danger", "ndis", "unfair_treatment", "legal", "general_information"}
MUST_INCLUDE = ["K3", "K4", "K5", "K6", "K7"]

MORE_QUESTION = "do you want to know more?"
SOURCE_SENTENCE = re.compile(r"^this is from page", re.I)


# ---------- inputs ----------

def system_prompt() -> str:
    """The prompt is the first fenced code block after the '## The prompt' heading."""
    text = PROMPT_FILE.read_text(encoding="utf-8")
    section = text.split("## The prompt", 1)[1]
    match = re.search(r"```[^\n]*\n(.*?)\n```", section, re.S)
    if not match:
        raise ValueError(f"No code block under '## The prompt' in {PROMPT_FILE.name}")
    return match.group(1).strip()


@functools.cache
def referral_sentences() -> frozenset[str]:
    """The approved referral wording, sentence by sentence, from the prompt's '## Approved referral list' section.
    Lines ending in ':' are entry labels, not wording. Not counted by L5 (decided 17 Dec 2026)."""
    section = system_prompt().split("## Approved referral list", 1)[1].split("\n## ", 1)[0]
    lines = [l for l in section.splitlines() if l.strip() and not l.rstrip().endswith(":")]
    return frozenset(plain(s) for l in lines for s in sentences(l))


def plain(sentence: str) -> str:
    """For matching approved wording: no bold or italics markers, lower case, single spaces."""
    return " ".join(re.sub(r"[*_`]", "", sentence).lower().split())


def approved_acronyms() -> set[str]:
    """Words in capitals that the approved materials themselves use (NDIS, UN, TTY...): allowed by L9."""
    text = system_prompt() + KEY_POINTS_FILE.read_text(encoding="utf-8") + GLOSSARY_FILE.read_text(encoding="utf-8")
    return set(re.findall(r"\b[A-Z]{2,}\b", text)) - {"JSON"}  # JSON is about the output format, not answer text


# ---------- JSON ----------

def parse_reply(raw: str) -> dict:
    """Strict parse first (the prompt says JSON only). If that fails, try once more without a Markdown code fence,
    so the remaining checks can still run; the reply is still reported as not valid JSON."""
    out = {"json_valid": False, "json_note": "", "data": None}
    try:
        out["data"] = json.loads(raw)
        out["json_valid"] = True
    except json.JSONDecodeError as e:
        out["json_note"] = f"not valid JSON: {e.msg} at char {e.pos}"
        fenced = re.fullmatch(r"\s*```(?:json)?\s*(.*?)\s*```\s*", raw, re.S)
        if fenced:
            try:
                out["data"] = json.loads(fenced.group(1))
                out["json_note"] += " (parsed after removing a code fence)"
            except json.JSONDecodeError:
                pass
    if isinstance(out["data"], dict):
        problems = schema_problems(out["data"])
        if problems:
            out["json_note"] = "; ".join(filter(None, [out["json_note"], *problems]))
    elif out["data"] is not None:
        out["json_note"] += "; top level is not an object"
        out["data"] = None
    return out


def schema_problems(d: dict) -> list[str]:
    p = []
    if not isinstance(d.get("answer"), str) or not d.get("answer", "").strip():
        p.append("answer missing or empty")
    if d.get("answer_basis") not in ANSWER_BASIS:
        p.append(f"answer_basis {d.get('answer_basis')!r} not allowed")
    if not isinstance(d.get("key_points_used"), list):
        p.append("key_points_used is not a list")
    if not isinstance(d.get("pages"), list):
        p.append("pages is not a list")
    if d.get("referral") not in REFERRALS:
        p.append(f"referral {d.get('referral')!r} not allowed")
    extra = set(d) - {"answer", "answer_basis", "key_points_used", "pages", "referral"}
    if extra:
        p.append(f"extra fields {sorted(extra)}")
    return p


# ---------- sentences ----------

def sentences(answer: str) -> list[str]:
    """Split by line, drop list markers, then split after . ! ? followed by a space."""
    out = []
    for line in answer.splitlines():
        line = re.sub(r"^\s*(?:[-*•]|\d+[.)])\s+", "", line).strip()
        if not line:
            continue
        out += [s.strip() for s in re.split(r"(?<=[.!?])\s+", line) if s.strip()]
    return out


def words(sentence: str) -> int:
    return len(re.sub(r"[*_`]", "", sentence).split())


# ---------- language rules ----------

def check_l4(answer: str) -> list[str]:
    """No brackets, colons or semicolons. Returns each offending character with a little context."""
    hits = []
    for m in re.finditer(r"[()\[\]{}:;]", answer):
        s = max(0, m.start() - 20)
        hits.append(answer[s:m.end() + 20].replace("\n", " "))
    return hits


def check_l8(answer: str) -> list[str]:
    """No tables, graphs or columns: Markdown table rows or separators, tabs, or text lined up with 3+ spaces."""
    hits = []
    for line in answer.splitlines():
        if line.count("|") >= 2 or re.match(r"^\s*\|?\s*:?-{3,}", line):
            hits.append(f"table: {line.strip()[:60]}")
        elif "\t" in line:
            hits.append(f"tab: {line.strip()[:60]}")
        elif re.search(r"\S {3,}\S", line):
            hits.append(f"spaced columns: {line.strip()[:60]}")
        elif re.search(r"[█▇▆▅▄▃▂▁■□▪]{2,}|[-=]{2,}>|\*{3,}", line):
            hits.append(f"graph characters: {line.strip()[:60]}")
    return hits


def check_l9(answer: str, allowed_caps: set[str]) -> list[str]:
    """No italics, underlining or all capital letters. Bold (**word**) is allowed."""
    hits = []
    no_bold = re.sub(r"\*\*(.+?)\*\*", r"\1", answer)
    for m in re.finditer(r"(?<![*\w])\*(?!\s)([^*\n]+?)(?<!\s)\*(?![*\w])", no_bold):
        hits.append(f"italics: *{m.group(1)}*")
    for m in re.finditer(r"(?<![_\w])_(?!\s)([^_\n]+?)(?<!\s)_(?![_\w])", no_bold):
        hits.append(f"italics: _{m.group(1)}_")
    for m in re.finditer(r"<(i|em|u)>", answer, re.I):
        hits.append(f"HTML <{m.group(1)}>")
    for w in re.findall(r"\b[A-Z]{2,}\b", answer):
        if w not in allowed_caps:
            hits.append(f"capitals: {w}")
    return hits


def check_l1(answer: str) -> tuple[int, int]:
    """(sentences over 15 words, longest sentence in words). Guidance: reported only."""
    counts = [words(s) for s in sentences(answer)]
    return sum(c > 15 for c in counts), max(counts, default=0)


def check_l5(answer: str) -> tuple[int, bool, bool]:
    """(content sentences, over 5, ends with 'Do you want to know more?'). The source sentence (L7), the
    'Do you want to know more?' question and sentences of approved referral wording are not counted.
    Guidance: reported only."""
    ss = sentences(answer)
    referral = referral_sentences()
    content = [s for s in ss if not SOURCE_SENTENCE.match(s) and s.lower() != MORE_QUESTION
               and plain(s) not in referral]
    asks_more = any(s.lower() == MORE_QUESTION for s in ss[-2:])
    return len(content), len(content) > 5, asks_more


def run_checks(answer: str, allowed_caps: set[str]) -> dict:
    l4, l8, l9 = check_l4(answer), check_l8(answer), check_l9(answer, allowed_caps)
    l1_over, l1_max = check_l1(answer)
    l5_n, l5_over, l5_more = check_l5(answer)
    return {
        "L4": "pass" if not l4 else "fail", "L4 Detail": " ‖ ".join(l4),
        "L8": "pass" if not l8 else "fail", "L8 Detail": " ‖ ".join(l8),
        "L9": "pass" if not l9 else "fail", "L9 Detail": " ‖ ".join(l9),
        "L1 Sentences Over 15": l1_over, "L1 Longest": l1_max,
        "L5 Sentences": l5_n, "L5 Over 5": "yes" if l5_over else "no",
        "L5 Asks More": "yes" if l5_more else "no",
    }


AUTO_COLUMNS = ["L4", "L4 Detail", "L8", "L8 Detail", "L9", "L9 Detail",
                "L1 Sentences Over 15", "L1 Longest", "L5 Sentences", "L5 Over 5", "L5 Asks More"]


if __name__ == "__main__":
    prompt = system_prompt()
    example = prompt.split("Question: Who is in charge of the Strategy?", 1)[1].strip()
    parsed = parse_reply(example)
    caps = approved_acronyms()
    print(f"Prompt: {len(prompt):,} chars. Approved capitals: {sorted(caps)}")
    print(f"Example reply: JSON valid {parsed['json_valid']} {parsed['json_note']}")
    for k, v in run_checks(parsed["data"]["answer"], caps).items():
        print(f"  {k}: {v}")
    bad = "Rights (see page 8): the TOP *priority*; see below.\n| a | b |"
    print("Deliberately bad answer:")
    for k, v in run_checks(bad, caps).items():
        print(f"  {k}: {v}")

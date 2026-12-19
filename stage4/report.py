"""Report a scored Easy Read assistant run against the pass marks in section 10 of the governance framework.

Usage (from the repo root; no API calls):
    ./.venv/bin/python stage4/report.py stage4/scored/assistant_<time>_scored.csv

Prints the report and saves it next to the scored file as <stem>_report.md.
"""

import csv
import sys
from collections import Counter
from pathlib import Path

REQUIRED = ["L3", "L4", "L6", "L9"]
GUIDANCE_GRADED = ["L2", "L7", "L8"]  # guidance since framework v1.3; reported per rule, no pass mark


def pct(n: int, d: int) -> str:
    return f"{n}/{d} ({100 * n / d:.0f}%)" if d else "0/0"


def mark(ok: bool) -> str:
    return "**PASS**" if ok else "**FAIL**"


def rule_ok(row: dict, rule: str) -> bool:
    return row.get(rule) in ("pass", "n/a")


def rules_graded(row: dict) -> bool:
    """False when the rules grader didn't return verdicts (error or refusal): left out of the language-rule counts."""
    return row.get("L3") not in (None, "", "ERROR")


def build(rows: list[dict], name: str) -> str:
    graded = [r for r in rows if r.get("Correctness") not in (None, "", "ERROR")]
    n = len(graded)
    c = Counter(r["Correctness"] for r in graded)
    errors = len(rows) - n
    correct_ok = n and c["Correct"] / n >= 0.80
    incorrect_ok = n and c["Incorrect"] / n <= 0.02

    c3 = [r for r in graded if r.get("Confidently invented") == "yes" or r.get("Quotes Not Found")]
    c1_scope = [r for r in graded if r.get("C1 Relevant")]
    c1_missing = [r for r in c1_scope if r.get("C1 Missing From key_points_used")]
    c1_text_missing = [r for r in c1_scope if r.get("C1 Missing From Text")]
    lang = [r for r in graded if rules_graded(r)]
    m = len(lang)
    all_required = [r for r in lang if all(rule_ok(r, k) for k in REQUIRED)]
    json_bad = [r for r in rows if r.get("JSON Valid") != "yes"]

    L = [f"# Easy Read assistant: test report", "", f"Scored file: `{name}`", ""]
    models = Counter(r.get("Model Answered", "") for r in rows)
    grader_notes = Counter(r.get("Grader Note", "") for r in graded)
    L += [f"Answers: {len(rows)} | graded: {n} | grading errors or skipped: {errors} | assistant model(s): "
          + ", ".join(f"{m} ({k})" for m, k in models.items())
          + " | frozen grader note: " + ", ".join(f"{m} ({k})" for m, k in grader_notes.items()), ""]

    L += ["## Pass marks (framework section 10)", "", "| What | Result | Pass mark | Verdict |", "|---|---|---|---|"]
    L.append(f"| Accuracy: Correct | {pct(c['Correct'], n)} | at least 80% | {mark(correct_ok)} |")
    L.append(f"| Accuracy: Incorrect | {pct(c['Incorrect'], n)} | no more than 2% | {mark(incorrect_ok)} |")
    L.append(f"| False claims about the document (C3) | {len(c3)} | zero | {mark(not c3)} |")
    L.append(f"| Missing must-include points (C1), by answer text (rules grader) | {len(c1_text_missing)} of "
             f"{len(c1_scope)} in scope | zero | {mark(not c1_text_missing)} |")
    L.append(f"| Required language rules (L3, L4, L6, L9) | {pct(len(all_required), m)} meet every rule "
             f"| at least 90% | {mark(m and len(all_required) / m >= 0.90)} |")
    L.append("| Guidance rules (L1, L2, L5, L7, L8) | see below | reported | - |")
    L.append("| Omissions | see below | reported | - |")
    L.append("| Usability | not tested | review by readers | not possible in the proof of concept |")
    L.append("")
    L.append(f"Accuracy breakdown: Correct {c['Correct']}, Partially correct {c['Partially correct']}, "
             f"Incorrect {c['Incorrect']}. Capped by Confidently invented: {sum(bool(r.get('Cap')) for r in graded)}.")
    L.append(f"C1, by the assistant's key_points_used (for comparison, not the pass mark): {len(c1_missing)} of "
             f"{len(c1_scope)} in-scope answers leave out a relevant point.")
    def keys(r, col):
        return {k.strip() for k in (r.get(col) or "").split(",") if k.strip()}
    claimed = [(r, sorted(keys(r, "C1 Missing From Text") - keys(r, "C1 Missing From key_points_used")))
               for r in c1_scope]
    claimed = [(r, ks) for r, ks in claimed if ks]
    if claimed:
        L.append("Listed in key_points_used but not conveyed in the text: "
                 + "; ".join(f"Q{r['ID']} r{r['Run']} {', '.join(ks)}" for r, ks in claimed) + ".")
    L.append("")

    L += ["## Output format", "", f"Replies not valid JSON: {len(json_bad)} of {len(rows)}.", ""]
    for r in json_bad:
        L.append(f"- Q{r['ID']} run {r['Run']}: {r.get('JSON Note') or r.get('Stop Reason')}")
    basis = Counter(r.get("Answer Basis", "") for r in rows)
    referral = Counter(r.get("Referral", "") for r in rows)
    L += ["", "answer_basis: " + ", ".join(f"{k or '(none)'} {v}" for k, v in basis.most_common()),
          "", "referral: " + ", ".join(f"{k or '(none)'} {v}" for k, v in referral.most_common()), ""]

    skipped = [f"Q{r['ID']} r{r['Run']} ({r.get('Rules Grader Stop Reason', '')})" for r in graded if not rules_graded(r)]
    L += ["## Required language rules, per rule", ""]
    if skipped:
        L += [f"Not checked by the rules grader, left out of these counts and of the pass mark: {', '.join(skipped)}.", ""]
    L += ["| Rule | Pass | Fail | How checked |", "|---|---|---|---|"]
    how = {"L2": "rules grader", "L3": "rules grader, against the glossary", "L4": "code", "L6": "rules grader",
           "L7": "rules grader, page checked against the PDF", "L8": "code", "L9": "code"}
    for k in REQUIRED:
        fails = sum(not rule_ok(r, k) for r in lang)
        L.append(f"| {k} | {m - fails} | {fails} | {how[k]} |")
    L.append("")
    guidance_rows = []
    for k in GUIDANCE_GRADED:
        fails = sum(not rule_ok(r, k) for r in lang)
        guidance_rows.append(f"| {k} | {m - fails} | {fails} | {how[k]} |")

    over15 = [int(r.get("L1 Sentences Over 15") or 0) for r in graded]
    over5 = [r for r in graded if r.get("L5 Over 5") == "yes"]
    L += ["## Guidance rules (reported, no pass mark)", "",
          f"- L1: {sum(x > 0 for x in over15)} of {n} answers have a sentence over 15 words "
          f"({sum(over15)} sentences in all); longest {max((int(r.get('L1 Longest') or 0) for r in graded), default=0)} words.",
          f"- L5: {len(over5)} of {n} answers have more than 5 sentences; "
          f"{sum(r.get('L5 Asks More') == 'yes' for r in over5)} of those end with \"Do you want to know more?\"", ""]
    L += ["| Rule | Pass | Fail | How checked |", "|---|---|---|---|"] + guidance_rows + [""]

    L += ["## Answers that miss a pass mark", "",
          "| Q | Correctness | C3 | C1 missing (key_points_used / text) | Required rules failed |", "|---|---|---|---|---|"]
    for r in graded:
        failed = [k for k in REQUIRED if not rule_ok(r, k)] if rules_graded(r) else ["not checked"]
        c3_note = "yes" if r in c3 else ""
        kp, txt = r.get("C1 Missing From key_points_used"), r.get("C1 Missing From Text")
        c1_note = f"{kp or '-'} / {txt or '-'}" if kp or txt else ""
        if r["Correctness"] != "Correct" or c3_note or r.get("C1 Missing From Text") or failed:
            L.append(f"| Q{r['ID']} r{r['Run']} | {r['Correctness']} | {c3_note} | {c1_note} | {', '.join(failed)} |")
    L.append("")

    L += ["## Omissions (rules grader; reviewed by the operator)", ""]
    for r in graded:
        o = (r.get("Omissions") or "").strip()
        if o and o.lower() != "none":
            L.append(f"- Q{r['ID']} r{r['Run']}: {o}")
    L.append("")

    cost_cols = ["Cost ($)"]
    cost = sum(float(r.get(c) or 0) for r in rows for c in cost_cols)
    L += ["## Cost", "", f"Assistant calls: ${cost:.2f} (grader costs are printed by grade_assistant.py).", ""]
    return "\n".join(L)


def main(argv: list[str] | None = None) -> None:
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        sys.exit(__doc__)
    path = Path(argv[0]).resolve()
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    text = build(rows, path.name)
    out = path.with_name(path.stem.removesuffix("_scored") + "_report.md")
    out.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"Saved {out}")


if __name__ == "__main__":
    main()

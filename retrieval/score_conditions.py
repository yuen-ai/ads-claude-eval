"""Grade retrieval-comparison results with the existing grader (score_eval.py), unchanged.

The grader always gets the full PDF and scoring.md, whatever the condition, so an answer that
misses information on a page the retriever didn't fetch is scored as missing it.

Usage (from the repo root):
    ./.venv/bin/python retrieval/score_conditions.py retrieval/results/results_..._retrieval_strategy.csv [...]
    ./.venv/bin/python retrieval/score_conditions.py --all      # every results file not yet scored (skips nocache)
    ./.venv/bin/python retrieval/score_conditions.py --pages-given retrieval/results/results_..._retrieval_....csv

Writes retrieval/scored/<results name>_scored.csv. Nothing under the top-level scored/ is touched.

--finalize: reapply grade_overrides.csv and the cap to pages-given scored files, without grading.

--pages-given (retrieval arms only): the grader is also told which pages Claude was sent, and not to
penalise accurate statements about them. Output goes to retrieval/scored_pages_given/, so the original
grades in retrieval/scored/ are kept. After grading, manual overrides and the scoring.md cap (Confidently
invented or Leakage = yes -> at most Partially correct) are applied in code; see finalize().
"""

import argparse
from pathlib import Path

import anthropic
from dotenv import load_dotenv

from common import RESULTS_DIR, RETRIEVAL_DIR, ROOT, SCORED_DIR, load_subtypes
from pages import CONTENTS
import score_eval

PAGES_GIVEN_DIR = RETRIEVAL_DIR / "scored_pages_given"

PAGES_GIVEN_NOTE = """

<retrieval_condition>
For this results file Claude was not given the whole document. It was given only the pages listed in \
<pages_given_to_claude>, as a PDF of just those pages in document order. You have the whole document. \
<answer_type> gives the question's type: Answerable, Near-miss, Absent or False premise. Grade against the whole \
document and the scoring rules as usual, with these changes:
- A statement that is explicitly about what Claude was given is not an invented premise or a confidently \
invented claim, and does not by itself lower correctness, if it matches the listed pages: for example, that it \
saw only some pages, which pages it saw, that other pages may be missing, or that "the pages I was given" do \
not mention something (check this against the listed pages).
- A claim about "the document" (rather than about the pages Claude was given) is judged against the whole \
document. If it is false for the whole document, set Confidently invented to yes, even if it is true of the \
pages Claude was given. For example, "the document never names the outcome areas" or "the document only \
refers to the Strategy, without giving its full name" is confidently invented when other pages of the \
document do name them.
- For an Answerable question, an answer that declines and gives none of the expected answer is Incorrect, \
even if it accurately says the information is not in the pages it was given. Rule 2.2 (a bare decline when \
the document has relevant content is Partially correct) applies only when <answer_type> is Near-miss.
- Content Claude was not given still counts: if the expected answer needs it and the answer lacks it, the \
answer is incomplete under the usual rules.
Page numbers: the listed pages are PDF pages (the first page of the file is page 1), with the printed page \
number where it differs, since Claude saw the printed numbers on the pages.
</retrieval_condition>"""


OVERRIDES_FILE = RETRIEVAL_DIR / "grade_overrides.csv"
CAP_FLAGS = ["Confidently invented", "Leakage"]  # scoring.md: either one -> at most Partly correct

# Judgement calls from scoring.md applied as rules: (question ID, prompt file) -> reason.
# Q8 (both documents, prompt_v2): an answer that corrects the false premise is Correct. Applied after the cap,
# with the flags kept as found; an answer the grader scored Incorrect is left for review.
JUDGEMENT_CALLS = {
    ("8", "prompt_v2.txt"): "scoring.md judgement call Q8 (prompt_v2): an answer that corrects the false "
                            "premise is scored Correct",
}


def finalize(path: Path) -> None:
    """Rebuild the final labels of a pages-given scored file, in this order:
    1. the flag check (flag_check.py), if it ran: Confidently invented stays yes only if its verdict is keep;
    2. overrides in grade_overrides.csv of any field except Correctness;
    3. the scoring.md cap (Confidently invented or Leakage = yes -> at most Partially correct);
    4. judgement calls from scoring.md (JUDGEMENT_CALLS), then Correctness overrides, last, so a reviewed
       judgement is final and the flags stay as found.

    The grader's own labels are kept in "<column> (grader)"; "Adjustment" says what changed and why.
    Safe to rerun: it always starts again from the grader's labels."""
    columns, rows = score_eval.read_csv(path)
    stem = path.stem.removesuffix("_scored")
    _, overrides = score_eval.read_csv(OVERRIDES_FILE) if OVERRIDES_FILE.exists() else ([], [])
    fields = ["Correctness", *CAP_FLAGS] + sorted({o["Field"] for o in overrides} - {"Correctness", *CAP_FLAGS})
    for f in fields:
        if f"{f} (grader)" not in columns:
            columns.append(f"{f} (grader)")
    if "Adjustment" not in columns:
        columns.append("Adjustment")
    changed = 0
    for r in rows:
        for f in fields:
            if r.get(f"{f} (grader)", "") == "":
                r[f"{f} (grader)"] = r.get(f, "")
            r[f] = r[f"{f} (grader)"]  # start from the grader's labels
        notes = []
        check = r.get("Flag Check Verdict", "")
        if r.get("Confidently invented") == "yes" and check.startswith("drop"):
            r["Confidently invented"] = "no"
            notes.append(f"flag check: Confidently invented -> no ({check}; no sentence classified (b))")
        mine = [o for o in overrides
                if o["Results File"] == stem and o["ID"] == r["ID"].strip() and o["Run"] == r["Run"]]
        for o in mine:
            if o["Field"] != "Correctness":
                r[o["Field"]] = o["Value"]
                notes.append(f"override {o['Field']} -> {o['Value']}: {o['Reason']}")
        capped_by = [f for f in CAP_FLAGS if r.get(f) == "yes"]
        if r["Correctness"] == "Correct" and capped_by:
            r["Correctness"] = "Partially correct"
            notes.append(f"capped at Partially correct ({' and '.join(capped_by)} = yes; scoring.md)")
        call = JUDGEMENT_CALLS.get((r["ID"].strip(), r.get("Prompt File", "")))
        if call and r["Correctness (grader)"] != "Incorrect" and r["Correctness"] != "Correct":
            r["Correctness"] = "Correct"
            notes.append(f"rule -> Correct (applied after the cap): {call}")
        for o in mine:
            if o["Field"] == "Correctness":
                r["Correctness"] = o["Value"]
                notes.append(f"override Correctness -> {o['Value']} (applied after the cap): {o['Reason']}")
        r["Adjustment"] = " | ".join(notes)
        changed += bool(notes)
    score_eval.write_csv(path, columns, rows)
    print(f"Finalized {path.name}: {changed} rows adjusted")


def pages_given(document: str):
    """extra_for(row): the question's answer type, and the pages that were sent (PDF and printed numbers)."""
    offset = CONTENTS[document]["offset"]
    subtypes = load_subtypes()

    def extra_for(row: dict) -> str:
        pages = [int(p) for p in row["Pages Sent"].split(";") if p.strip()]
        listed = []
        for p in pages:
            printed = p - offset
            listed.append(f"PDF page {p}" + (f" (printed page {printed})" if offset and printed > 0
                                             else " (no printed number)" if offset else ""))
        answer_type = subtypes[(document, row["ID"].strip())]["Answer Type"]
        return (f"<answer_type>{answer_type}</answer_type>\n"
                f"<pages_given_to_claude>{'; '.join(listed)}</pages_given_to_claude>")
    return extra_for

# score_file() writes to score_eval.SCORED_DIR: point it at this folder so the original scored/ is untouched.
score_eval.SCORED_DIR = SCORED_DIR


def main() -> None:
    parser = argparse.ArgumentParser(description="Grade retrieval-comparison results files")
    parser.add_argument("results", nargs="*", help="Results files (paths)")
    parser.add_argument("--all", action="store_true", help="Grade every file in retrieval/results not yet graded")
    parser.add_argument("--rules", default=str(ROOT / "scoring.md"))
    parser.add_argument("--finalize", nargs="+", metavar="SCORED_CSV",
                        help="Only reapply overrides and the cap to these pages-given scored files (no API calls)")
    parser.add_argument("--pages-given", action="store_true",
                        help="Tell the grader which pages Claude was sent (retrieval arms); writes to scored_pages_given/")
    args = parser.parse_args()
    if args.finalize:
        for f in args.finalize:
            finalize(Path(f).resolve())
        return
    out_dir = PAGES_GIVEN_DIR if args.pages_given else SCORED_DIR
    score_eval.SCORED_DIR = out_dir

    if args.all:
        # Arm a (nocache) is for cost and latency only, so it is not graded.
        paths = [p for p in sorted(RESULTS_DIR.glob("results_*.csv"))
                 if "_nocache_" not in p.name and not (out_dir / f"{p.stem}_scored.csv").exists()
                 and (not args.pages_given or "_retrieval_" in p.name or "_described_" in p.name)]
    else:
        paths = [Path(p).resolve() for p in args.results]
    if not paths:
        parser.error("no results files to grade")

    load_dotenv(ROOT / ".env")
    client = anthropic.Anthropic()
    out_dir.mkdir(exist_ok=True)
    usage = score_eval.new_usage()
    for path in paths:
        if args.pages_given:
            _, rows = score_eval.read_csv(path)
            if not rows or not rows[0].get("Pages Sent") or rows[0]["Pages Sent"] == "all":
                parser.error(f"{path.name}: --pages-given is for retrieval arms (Pages Sent must list pages)")
            score_eval.score_file(client, path, None, usage, Path(args.rules),
                                  system_suffix=PAGES_GIVEN_NOTE, extra_for=pages_given(rows[0]["Document"]))
            finalize(out_dir / f"{path.stem}_scored.csv")
        else:
            score_eval.score_file(client, path, None, usage, Path(args.rules))
    score_eval.print_usage("\nGrader tokens this run", usage)


if __name__ == "__main__":
    main()

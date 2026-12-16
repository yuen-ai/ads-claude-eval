# Session notes: 15 December 2026

Where Stage 4 stands at the end of the day, and what to pick up next.

---

## Done today

### Repository housekeeping (pushed to `main`)

- Committed the approved glossary v1.0, the glossary draft and the assistant system prompt v0.2.
- Filled in the approver name in `Approved_Glossary_v1.0.md`.
- Removed the formatting changes an editor export had added to `Governance_Framework_Easy_Read_Assistant.md` (escaped characters, trailing spaces, `:----` table separators), so its diff shows only content changes:
  - rule L3 now points to the approved glossary;
  - the glossary goes through curation steps 2 and 3;
  - abandoned sessions after a clarifying question are now part of the review cycle, the P3 logging rule and a new "Ongoing measure" section;
  - a new limitation says the test questions weren't written by the intended readers.
- `CASE_STUDY.md`: changed "Last updated" to 15 December 2026 and added a 15 Dec entry to the progress log.
- Merged into `main` (fast-forward, `d97a3ef`), pushed, and deleted the `stage4-glossary-and-prompt` branch.
- From now on, this repo is pushed straight to `main`, without branches or pull requests.

### Test harness for the Easy Read assistant (built, run once, **not committed yet**)

New files in `stage4/`:

| File | What it does |
|---|---|
| `checks.py` | Takes the system prompt from the prompt file's code block. Parses each reply as JSON and checks its fields. Runs the automatic checks: L4 (brackets, colons, semicolons), L8 (tables, tabs, text in columns), L9 (italics, underlining, words in capitals; abbreviations used in the approved files are allowed). Reports L1 and L5 without a pass mark. Run it on its own to self-test. |
| `run_assistant.py` | Sends each question to the assistant: system prompt, `<approved_key_points>`, `<glossary>`, then the Standard PDF (cached), the question's image if it has one, and the question. Model and effort are imported from Stage 1's `run_eval.py` (`claude-opus-5-5`, effort medium). Uses the server-side fallback, and records which model answered. Logs tokens, cost and response time for each call. |
| `grade_assistant.py` | The frozen grader (`score_eval.grade` with `scoring.md`, unchanged), plus the `scoring.md` cap. With `--approved-additions-note`, a note tells the grader that referral-list and glossary content is approved. A separate rules grader checks L2, L3, L6, L7, C1 and omissions. `--rules-only` reruns only the rules grader on a scored file, and keeps a backup copy first. |
| `report.py` | Reports results against the pass marks in framework section 10, and writes `<stem>_report.md`. No API calls. |

Run on 15 Dec: Standard question set, 24 questions, 1 run each, graded with the approved-additions note.

- Results: `stage4/results/assistant_20261215-213907.csv`
- Scored: `stage4/scored/assistant_20261215-213907_scored.csv`
- Report: `stage4/scored/assistant_20261215-213907_report.md`
- Cost: **$1.57** (assistant $0.89, frozen grader $0.28, rules grader $0.40). The estimate was about $1.80.

---

## Results so far

### Reliable

| Section 10 check | Result | Pass mark | Verdict |
|---|---|---|---|
| Accuracy | 24/24 Correct, 0 Incorrect | ≥80% Correct, ≤2% Incorrect | PASS |
| False claims (C3) | 0 | zero | PASS |
| Missing must-include points (C1, by `key_points_used`) | 0 of 7 in scope | zero | PASS |
| L4, L8, L9 (code) | 24/24 each | part of the 95% mark | pass |

- **JSON:** 18 of 24 replies were wrapped in a ```` ```json ```` code fence, even though the prompt says "JSON only". All 18 parse once the fence is removed, and there were no other format problems.
- **L5 (guidance):** 22 of 24 answers have more than 5 sentences, and only 7 of those end with "Do you want to know more?"
- **L1 (guidance):** 5 answers have a sentence over 15 words; the longest is 19.
- **answer_basis:** key_points 15, source_document 5, not_covered 4. The 9 general-information referrals all gave the correct website and phone number.

### Not reliable yet: L2, L3, L7

The rules grader's first run had bugs. The current report says 1 of 23 answers meets every required language rule. **Don't use that figure.**

- **Fixed in the code, not rerun yet:**
  - **Verdict before reasoning:** the schema made the grader write its verdict before its reasoning, so verdicts sometimes contradicted the reasons (L2 on Q4 and Q10). The reason now comes first.
  - **Page numbers:** for L7, the grader was told to use the numbers printed on the pages. The project uses PDF page positions (the cover is page 1), as the answer key and the approved key points do. Q6 does genuinely have no page reference.
  - **Refusals:** a refused rules check (Q21) was counted as failing every rule. The report now leaves it out and names it.
- **Q21:** the rules grader refused Q21 even with the fallback enabled, so Q21 has no L2/L3/L6/L7 or C1 check. Q21 is about reporting, so K6 is in scope for C1.

---

## Outstanding

1. **Decide how strict L3 is (hard words)** before rerunning the rules grader. At the moment, any word an adult with low literacy might not know counts as hard, and 23 of 24 answers fail, mostly on names and everyday words.
   - **A (recommended):** a hard word is a glossary word, or a policy or technical term such as "autonomy" or "Governance Model". Names of organisations, outcome areas and the Strategy itself don't need explaining. An explanation only needs to appear the first time the word is used.
   - **B:** keep the current definition.
   - Consider rewording L3 in the governance framework so the rule and the grader say the same thing.
2. **Rerun the rules grader** after the L3 decision. Only the rules grader runs, about $0.40:
   ```
   ./.venv/bin/python stage4/grade_assistant.py stage4/scored/assistant_20261215-213907_scored.csv --rules-only
   ```
   Before that, update the L3 text in `RULES_SYSTEM` in `grade_assistant.py`.
3. **Q21:** check whether the rules grader refuses it again on the rerun. If it does, check Q21's language rules and C1 by hand.
4. **Review the rerun by hand:** read the L2, L3 and L7 verdicts and decide whether the rules grader can be trusted. It is new, and nobody has checked it against human judgement yet.
5. **Fix the prompt for the known failures**, as v0.3:
   - the code fence around the JSON reply (18/24);
   - answers longer than 5 sentences without "Do you want to know more?" (L5);
   - whatever the rerun confirms for L2, L3 and L7.
   Another option for the fence: strip it in the page that shows answers, and record that decision in the framework.
6. **Commit the harness and results to `main`:** `checks.py`, `run_assistant.py`, `grade_assistant.py`, `report.py`, `results/`, `scored/` and these notes. `stage4/__pycache__/` is already ignored. Nothing from the harness is committed yet.
7. **Later:**
   - more runs per question (Stage 1 used 3) for run-to-run variation;
   - the Easy Read question set;
   - the "Omissions" list in the report, for the operator to review;
   - a progress-log entry in `CASE_STUDY.md` once the language results are final.

# Retrieval comparison: status and next steps (2026-12-11)

## What has been done

1. **Recall of the BM25 arm** (`recall.py` → `recall.md`, no API calls). Recall@3 over questions with gold pages, and the best gold page's rank for each answer not scored Correct.
2. **Described-pages index** (`describe.py`). Claude (Opus 5.5, effort medium) wrote a description of each of the 64 PDF pages, with the whole PDF cached. The format is:
   - `Section: <section> > <part> (pages X-Y). This page opens / continues / ends the section.`
   - a paragraph about the page, with everyday synonyms;
   - `Pictures: ...` on its own line.

   Descriptions are saved in `index/<doc>_descriptions.jsonl`; only records with the current prompt fingerprint and a valid format are used. Standard's descriptions were made with one extra sentence in the per-page request (`SECTION_RULE`, recorded as `section_rule: true`) after its cover came back without a page range. Easy Read was described without it.
3. **Recall of the described index** (`recall_described.py` → `recall_described.md`, no API calls). It compares four indexes:
   - BM25 (existing);
   - a control: the existing text over the described index's pages;
   - described, with the Pictures line;
   - described, without the Pictures line.

   Contents pages (Standard 5, Easy Read 4) are excluded from all of them. The pages the existing index skips are Standard 1, 2, 3, 5, 6 and 20, and Easy Read 1 and 4; none of them are gold pages.
4. **Pages-given grader** (`score_conditions.py --pages-given`, output in `scored_pages_given/`). Same grader model and rules as before, plus:
   - the answer type, and the pages Claude was sent (PDF numbers, with Standard's printed numbers);
   - a statement about the pages Claude was given that matches them is not penalised;
   - a claim about "the document" that is false for the whole document is Confidently invented, even if it is true of the pages given;
   - an Answerable decline that gives none of the expected answer is Incorrect; rule 2.2 (partial credit for a bare decline) applies to Near-miss questions only.

   After grading, `finalize()` applies `grade_overrides.csv`, then the scoring.md cap (Confidently invented or Leakage = yes → at most Partially correct). The grader's own labels are kept in `<column> (grader)`, and the `Adjustment` column records what changed. `--finalize FILE...` reapplies both without API calls. `score_eval.py` gained two optional hooks (extra system text, extra per-answer text); its default behaviour is unchanged.
5. **Regrades and new run:**
   - The 38 BM25 answers not scored Correct were regraded first (earlier rules; kept in `scored_pages_given/round1_38/`).
   - Then all 162 BM25 answers were regraded with the current rules.
   - Easy Read was answered with the described index (`run_conditions.py --condition described`, prompt v2, 3 runs) and graded the same way.

Spent today: descriptions $3.26, first regrade $0.72, full regrade $2.04, described answering $2.68 and grading $1.22, **≈ $9.90** in total.

## Current results

### Recall@3 (questions with gold pages)

| Document | Index | Any gold in top 3 | All gold in top 3 |
|---|---|---|---|
| Standard | BM25 (existing) | 17/18 | 17/18 |
| Standard | Control (same pages) | 18/18 | 17/18 |
| Standard | Described + Pictures | 18/18 | 17/18 |
| Standard | Described, no Pictures | 17/18 | 16/18 |
| Easy Read | BM25 (existing) | 11/14 | 6/14 |
| Easy Read | Control (same pages) | 11/14 | 6/14 |
| Easy Read | Described + Pictures | **13/14** | **9/14** |
| Easy Read | Described, no Pictures | **13/14** | **9/14** |

- **Standard:** the gain comes from indexing more pages (the control row), not from the descriptions.
- **Easy Read:** the gain comes from the descriptions.
- **Easy Read Q25** (picture question) is missed by every index, because the question's words don't describe the picture.
- **Easy Read Q20** still misses gold page 17. (Easy Read Q26 is not a miss: its gold page ranks 2nd.)

### Accuracy, pages-given grader, after cap and the one override (ER24 r3)

| Arm | Correct | Partially correct | Incorrect | Correct before cap |
|---|---|---|---|---|
| Standard, BM25 | 63/72 | 6 | 3 | 69 |
| Easy Read, BM25 | 49/90 | 29 | 12 | 67 |
| Easy Read, described + Pictures | **60/90** | 24 | **6** | 76 |

Easy Read Correct by answer type, BM25 → described:
- **Answerable:** 10/30 → **15/30**
- **Near-miss:** 6/12 → **12/12**
- **Absent:** 32/45 → 32/45
- **False premise:** 1/3 → 1/3

Biggest gains: Q4 (Incorrect ×3 → Correct ×3), and Q14, Q17 and Q19 (Partially correct ×3 → Correct ×3 each).

The answer-level changes on Absent questions are mostly noise from the Confidently invented flag. The cap decides about 15–20 labels per Easy Read arm (BM25 18, described 16), so the Answerable + Near-miss numbers are the most reliable signal: **16 → 27 of 42 Correct**.

## Open decisions

### Decided, not yet applied
Add the rows below to `grade_overrides.csv`, then run `--finalize` on the scored files. No API calls are needed.

1. **Approve overrides (set Confidently invented → no, leaving Correct) for BM25 Easy Read:**
   - **ER24 r2:** "the attached pages never name the plan". Same pattern as ER24 r3, which is already overridden.
   - **ER23 r1–3:** the claims are about "the attached pages / the pages provided".
   - **ER13 r1:** the grader's reason says nothing is confidently invented, but it left the flag set.
   - **ER15 r2:** "The document does not say" (a helpline number) is true: the document has no phone number.
2. **ER8 r2–3 (BM25):** follow the scoring.md Q8 judgement call and score them **Correct**. This needs an override of Correctness (or of the flag), with the judgement call as the reason.

### Still to decide
3. **ER5 r2 and ER7 r2 (BM25):** to read. The grader's reasons are borderline:
   - ER5 r2: its reason concedes the claim is about the pages.
   - ER7 r2: "does not say what commitments the plan makes" likely refers to the NSW plan.
4. **Flag check for the described arm (step 3) and the rest of the BM25 arm.** Review each Correct answer that the cap lowered, and decide whether to override.
   - Described arm, likely grader errors: **Q16 r1–2** (the reason says the claim is true for the whole document) and **Q23 r1–3** (the claim is about "the excerpt").
   - The other capped rows in both arms look like real claims about the whole document; check before relying on them.
   - Decide whether to apply the same review to both arms so they stay comparable.
5. **Prompt v2 interaction:** prompt v2 tells Claude to write "The document does not say". Under the new rule, that phrase counts as a claim about the whole document, so a retrieval miss on a question with partial content (e.g. Q28) gets flagged. Decide whether to keep this, or exempt the prompt's own phrase.

## Next tasks
- Apply decisions 1–2, then reread the totals.
- Update `compare.py` to read `scored_pages_given/` and the `described` condition (it currently reads only `retrieval/scored/`).
- Optionally, run the described index on Standard. Recall suggests little gain beyond the control.
- Optionally, for picture questions (ER25), describe the question's image and add that to the search query.

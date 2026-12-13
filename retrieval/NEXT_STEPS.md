# Retrieval comparison: status and next steps (2026-12-13)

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
   - The 38 BM25 answers not scored Correct were regraded first (earlier rules; kept locally in `scored_pages_given/round1_38/`, which is gitignored and not in the repo).
   - Then all 162 BM25 answers were regraded with the current rules.
   - Easy Read was answered with the described index (`run_conditions.py --condition described`, prompt v2, 3 runs) and graded the same way.

6. **Flag check** (`flag_check.py`, 2026-12-13). Every answer the pages-given grader flagged Confidently invented (79: Standard BM25 9, Easy Read BM25 40, Easy Read described 30) gets a separate call (same model and settings as the grader) with the whole document, the pages Claude was given, the answer type, the expected answer, Claude's answer and the grader's reason. It quotes the sentence(s) the flag is based on and classifies each: (a) limited to the pages given, (b) about the whole document and false, (c) about the whole document and true. Code keeps the flag only if some sentence is (b).
   - **Rule in code, before and after the model:** a sentence using "pages provided", "attached pages", "these pages", "provided text", "the excerpt" or "the attachment" is (a), unless it also has a clause with "the document" or "the guide" as subject (`MIXED_TO_MODEL`), which goes to the model.
   - A quote not found word for word in the answer keeps the flag (none in the final run).
   - Results are in the scored files' `Flag Check`, `Flag Check Verdict` and `Flag Check Rule (a)` columns; the log is `flag_check_log.txt`; the scored files before each run are kept locally in `scored_pages_given/before_flag_check_*/` (gitignored, not in the repo).
7. **Q8 judgement call as a rule** (`JUDGEMENT_CALLS` in `score_conditions.py`): in every arm, a prompt_v2 answer to Q8 is Correct unless the grader scored it Incorrect. It is applied after the cap; the flags are kept. The ER8 row overrides were removed; `grade_overrides.csv` has only ER24 r3.

   `finalize()` order: flag check → field overrides → cap → judgement calls → Correctness overrides.

8. **Section retrieval for Easy Read: recall checked, decided not to run** (`section_retrieval.py` → `section_recall.md`, no API calls). The described index's top 3 pages are always sent; then, hit by hit in rank order, the rest of each one's unit, nearest pages first, up to a cap. There are two units:
   - **section:** the range on the Section line;
   - **part:** neighbouring pages inside that range that share an outcome area name. This was added because "Outcome areas" covers pages 14–34.

   `run_conditions.py --condition section --unit section|part --cap N [--cache-subset]` is implemented but has not been run. Every call now also logs `Cost ($)` and `Retrieval Settings`.

   Recall (14 Easy Read questions with gold pages; described top 3 = 13/14 any, 9/14 all):

   | Unit | Cap | Any gold | All gold | Mean pages sent | Questions cut by cap |
   |---|---|---|---|---|---|
   | section | 6 | 13/14 | 9/14 | 5.6 | 23/30 |
   | section | 9 | 13/14 | 10/14 | 7.8 | 19/30 |
   | section | 12 | 13/14 | 10/14 | 9.7 | 18/30 |
   | section | 15 | 13/14 | 10/14 | 11.5 | 18/30 |
   | section | 21 | 13/14 | 11/14 | 15.1 | 15/30 |
   | part | 6 | 13/14 | 9/14 | 5.6 | 21/30 |
   | part | 9 | 13/14 | 10/14 | 7.4 | 9/30 |
   | part | 12 | 13/14 | 10/14 | 8.1 | 3/30 |
   | part | 15 | 13/14 | 10/14 | 8.3 | 1/30 |

   - The only gain at a realistic cap is Q28 (2/4 → all 4).
   - Q1 and Q20 need the whole 14–34 range: at cap 21, Q20 is covered and Q1 gets 20 of its 21 pages.
   - Q14 and Q25 are not helped at any cap.

   Per-answer cost, Easy Read. The estimates use about 1,680 input tokens per page, fitted from the logged no-cache and described runs:

   | Arm | $/answer | Break-even vs cached full PDF |
   |---|---|---|
   | Full PDF, cached (measured; warm) | 0.030 (0.026) | - |
   | d top-3 described (measured) | 0.030 | 1 cold call in 92 |
   | part, cap 9 (est.) | ~0.060 | **~1 cold call in 10** |
   | part, cap 12 (est.) | ~0.064 | ~1 in 9 |
   | section, cap 12 (est.) | ~0.075 | ~1 in 7 |
   | section, cap 22 (est.) | ~0.114 | ~1 in 4 |
   | part, cap 9, `--cache-subset` (est.) | ~0.032 | - (helps only because the eval repeats each question 3 times) |

   A cold full-PDF call adds about $0.36 on Easy Read: 73k tokens written to the cache instead of read from it.

   **Decision (2026-12-13):** not run. It would double the per-answer cost against the cached full PDF, which pays off only if more than about 1 call in 10 is cold, and it adds 1 question's worth of recall at a realistic cap.

Spent 2026-12-11: descriptions $3.26, first regrade $0.72, full regrade $2.04, described answering $2.68 and grading $1.22, **≈ $9.90**. Spent 2026-12-13: flag check run 1 $1.20 (superseded), final run $1.19, **≈ $2.39**.

## Grading is frozen (2026-12-13)

No more changes to the grader, the flag check or the rules (`scoring.md`, `PAGES_GIVEN_NOTE`, `flag_check.py`, `JUDGEMENT_CALLS`, `grade_overrides.csv`). The numbers below are final for this comparison. Known checker errors are listed under Limitations and are not corrected.

Test cases (all passed in the final run). Earlier open decisions are settled by them: ER24 r2, ER23 r1–3, ER13 r1, ER15 r2 dropped; ER7 r2 kept (b) ("The document does not say what commitments the plan makes": pages 36–38 list commitments); ER8 r2 Correct by the Q8 rule; described Q23 r1–3 dropped. ER5 r2 (previously open) is dropped by the check.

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

### Accuracy, final (pages-given grader + flag check + Q8 rule + cap + override)

| Arm | Correct | Partially correct | Incorrect | Confidently invented flags (grader → kept) | Capped |
|---|---|---|---|---|---|
| Standard, BM25 | 64/72 | 5 | 3 | 9 → 8 | 5 |
| Easy Read, BM25 | 59/90 | 19 | 12 | 40 → 30 | 10 |
| Easy Read, described + Pictures | **70/90** | 14 | **6** | 30 → 22 | 8 |

Correct by answer type:

| Answer type | Standard BM25 | Easy Read BM25 | Easy Read described |
|---|---|---|---|
| Answerable | 36/42 | 10/30 | **16/30** |
| Near-miss | 9/9 | 6/12 | **12/12** |
| Absent | 13/15 | 40/45 | 39/45 |
| False premise | 6/6 | 3/3 | 3/3 |
| **Answerable + Near-miss** | 45/51 | **16/42** | **28/42** |

On Easy Read, the descriptions raise Answerable + Near-miss from 16 to 28 of 42 Correct, the most reliable signal: those questions need the right page. Absent and False premise barely change (the answer is a decline either way).

### Limitations (known checker errors, not corrected)

- **"The document" used for the attachment.** When Claude writes "the document" but means the pages it was sent, the checker treats it as a claim about the whole document (b): ER BM25 Q21 r2 ("The document covers only pages 2, 3 and 5 of the guide") and described Q24 r2 ("The document only includes the cover, page 2, and the start of the word list on page 39"). Q21 r2 keeps its flag for a real (b) anyway ("It doesn't mention … any evaluation": pages 37–38 describe yearly checks). Described Q24 r2 is capped at Partially correct only for this reason and for a hedged sentence ("the logo may be explained in pages that weren't provided") that the checker also called (b).
- **Run-to-run instability.** Between the two flag-check runs, two verdicts flipped with near-identical inputs: Standard Q11 r1 ("The document does not say whether any of them also cover equality before the law": (c) → (b), now consistent with Q11 r2–3) and described Q10 r1 ("It doesn't mention state, territory or local governments", where "It" is ambiguous between the quoted passage and the document: (a) → (b)). Both are now Partially correct.
- **Inconsistency across arms on "doesn't directly say".** For Q11, "The document doesn't directly say which outcome area covers equal treatment before the law" is (b) in ER BM25 r3 (the checker argues page 24's place in the section makes it clear), while the similar "The document does not say this directly" is (c) in described Q11 r2.
- **Pages-given phrases are a fixed list.** Variants not in the list ("provided pages", "this excerpt", "these excerpts", "the pages I was given") go to the model, which usually but not always classifies them (a).
- The cap still decides 5–10 labels per arm; differences of 1–3 answers between arms are within this noise.

## Open decisions

- **Prompt v2 interaction:** prompt v2 tells Claude to write "The document does not say". Under the current rule that phrase is a claim about the whole document, so a retrieval miss on a question with partial content (e.g. Q28) is flagged and capped. Grading is frozen with this behaviour; report it as a caveat rather than change the rule.

## Next tasks
- ~~Update `compare.py` to read `scored_pages_given/` and the `described` condition.~~ Done 2026-12-13:
  - the cached arm is read from `scored/` and the retrieval arms (c BM25, d described) from the frozen `scored_pages_given/`;
  - a Grader column and a cache break-even table were added;
  - "All" rows are written only for arms run on both documents.
- ~~Write up the comparison from the frozen numbers above, with the limitations.~~ Done: `WRITEUP.md`.
- Optionally, run the described index on Standard. Recall suggests little gain beyond the control. (Any new arm is graded with the frozen grader, flag check and rules.)
- Optionally, for picture questions (ER25), describe the question's image and add that to the search query.

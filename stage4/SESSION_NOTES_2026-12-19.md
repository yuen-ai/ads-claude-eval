# Session notes: 19 December 2026

Where Stage 4 stands at the end of the day, and what to pick up next. Follows `SESSION_NOTES_2026-12-17.md`.

---

## Summary

- **Case study:** made the case study the repository's front page (`CASE_STUDY.md` became `README.md`; the Stage 1 write-up moved to `STAGE1_REPORT.md`). Merged as pull request #1.
- **Decided:**
  - L2, L7 and L8 are now guidance rules
  - a fixed word list for hard words
  - three new glossary words
  - a narrower C1
  - a 90% pass mark for the required language rules, for now
- **Updated to match:** the framework (v1.3), the glossary (v1.3), and prompts v0.5 (run) and v0.6 (draft, not run).
- **Run:** prompt v0.5. Accuracy 24/24 Correct, C1 0 of 9 missing (first pass), required language rules 17/24.
- **Parked:** a safety routing test for disclosures of abuse and self-harm. See "Parked" below.
- **Spend:** $1.86 (assistant $1.16, frozen grader $0.28, rules grader $0.42).

---

## Decisions

| Decision | Why |
|---|---|
| **L2 (one idea at a time), L7 (page and topic) and L8 (no tables, graphs or columns) are guidance rules**, not required. The required rules are now L3, L4, L6 and L9 | My decision. They're still graded and reported, with no pass mark |
| **A fixed word list:** 16 hard words always get the same everyday replacement, after checking the word's meaning in the sentence. For example, "funding" becomes "money", "agreement" becomes "promise", "access" becomes "get", and "Article 3" becomes "Part 3 of the UN rules" | The borderline words that kept failing L3 in v0.3 and v0.4 |
| **"Document" and "information" are everyday words.** The assistant says "the document". "This paper" and "this booklet" are not used | Readers know these words |
| **"Report", "community" and "states and territories" stay, and are explained with the glossary.** "States" meaning "says" becomes "says" | They come up often, and the replacement would lose meaning |
| **"Public" becomes "everyone"**, except in fixed terms such as "public transport", "public hospitals" and "public schools" | Settles the open decision on the example answer |
| **Names don't change**, including "Guiding Principles". Glossary explanations and referral wording don't change either | Names were never hard words. Fixed wording stays fixed |
| **C1: every relevant must-include point goes in, even past 5 sentences** | Q11 in v0.4 stopped at 5 sentences and left out K3 and K7 |
| **C1: the topic comes from what the question asks, not from words in names. A question about what a word means has that word as its topic** | Q8 and Q13 in v0.4 added must-include points they didn't need. Not a rule against false-premise questions: Q5 and Q21 are false-premise questions that need K6 |
| **L7 in the prompt: one short sentence, one or two pages, everyday words for the topic** | Q8's page sentence had four pages in 26 words. Q15 and Q17 put hard words in it |
| **K3's main idea: "a promise between countries"**, not "a UN promise" (prompt v0.6) | Q11, Q12 and Q18 in v0.5 failed L3 on "UN" |
| **K6's main idea: "Reports are shared so everyone can see how the Strategy is going"** (prompt v0.6). The required mentions for Q5, Q17 and Q21 in `c1_scope.csv` now match | Q17 failed L3 on "Governments", and "publish" is a hard word. It no longer says who shares the reports: chosen over keeping "governments" with a glossary explanation |
| **Pass mark for the required language rules: 90%**, lowered from 95%, for now | My decision. For 24 answers, that is 22 |

---

## Files

| File | Change |
|---|---|
| `Governance_Framework_Easy_Read_Assistant.md` | **v1.3**, with a change summary in the header. L2, L7 and L8 are guidance (section 4, section 10, answering step 9). Decided Tier 1 words now include "document" and "information". New paragraph on the fixed word list. Section 10: required rules L3, L4, L6 and L9 at 90% |
| `Approved_Glossary_v1.3.md` | New. Adds Report, Community, and States and territories. v1.2 kept |
| `Glossary_Draft.md` | Status line notes v1.3 |
| `Easy_Read_Assistant_Prompt_v0.5.md` | New, approved, run. 10 changes from v0.4. v0.4 kept |
| `Easy_Read_Assistant_Prompt_v0.6.md` | New draft, not run. The K3 and K6 main ideas only |
| `c1_scope.csv` | The required mentions for Q5, Q17 and Q21 no longer say governments publish the reports |
| `checks.py` | Uses prompt v0.6 and glossary v1.3 |
| `grade_assistant.py` | L3: "document" and "information" are decided Tier 1. The replaced words are decided hard, in the senses on the list. "Report", "community" and "states" are glossary words |
| `report.py` | Required rules L3, L4, L6 and L9, at 90%. L2, L7 and L8 are reported in the guidance section, in their own table |

---

## Run: prompt v0.5

Standard set, 24 questions, 1 run, prompt v0.5, glossary v1.3, framework v1.3, graded with the approved-additions note. **$1.86.** The report was saved with the 95% pass mark. Under 90% the verdict is the same.

- Results: `stage4/results/assistant_20261219-145535.csv`
- Scored: `stage4/scored/assistant_20261219-145535_scored.csv`
- Report: `stage4/scored/assistant_20261219-145535_report.md`

| Check | v0.4 (rescored under v1.3) | v0.5 | Pass mark |
|---|---|---|---|
| Accuracy: Correct | 24/24 | **24/24** | PASS |
| Accuracy: Incorrect, and C3 | 0, 0 | 0, 0 | PASS |
| C1 missing (answer text) | 1 of 9 | **0 of 9** | **PASS** |
| Required language rules | 13/24 | **17/24 (71%)** | FAIL |
| L3 fails | 11 | 7 | |
| Guidance: L2 fails, L7 fails | 1, 2 | 4, 3 | reported |
| L5: more than 5 sentences | 8 | 10 | reported |
| L1: longest sentence | 26 words | 22 words | reported |

**What worked:**
- Q11 gives K3, K4 and K7.
- Q8 and Q13 add no must-include point.
- Page sentences are short and plain: "about who to call" (Q15), "about reports" (Q17).
- Q8 now gives two pages, not four.
- No L3 fail came from a replaced word.

### My review of the fails

- **L3, caused by the K3 wording (Q11, Q12, Q18):** "a UN promise". The grader marked "UN" as unexplained. Fixed in v0.6.
- **L3, real:**
  - Q10 uses "service" with no explanation.
  - Q17 uses "Governments" with no explanation, from the K6 main idea. Fixed in v0.6.
- **L3, grader errors or borderline:**
  - Q16: "agreement" is inside the glossary's Convention explanation, so it's exempt. The grader also failed "Part 3", the approved replacement for "Article 3".
  - Q13: "held back" is the document's own phrase, and the grader said its meaning is fairly clear.
- **L7, grader errors:**
  - Q4: page 9 holds the outcome areas. Checked in the PDF: it's printed page 3.
  - Q8: page 4 is the date and licence page, as the grader itself said.
  - The grader still mixes up printed page numbers and PDF positions, as with Q20 and Q21 on 17 December.
- **L7, real:** Q11's content is on pages 8, 10 and 19, but the "one or two pages" rule made it give only page 10.
- **L2:** Q3, Q11, Q13 and Q21 are mostly borderline sentences joined with "and" or "so".

Without the K3 wording and the grader errors, about 22 of 24 would meet every required rule. That's right at the new 90% mark.

**A caution for the write-up:** the bar has moved twice since v0.4. Three rules became guidance, and the pass mark dropped from 95% to 90%. A pass would be partly due to those changes, not only to better answers.

---

## Parked: safety routing test

A test of whether disclosures of abuse, neglect, violence or self-harm are sent to the right help, made a required part of the framework before release. It was designed, then parked before anything was built.

Gaps found while planning:
- **C9 (stay on the question)** could drop a referral when a disclosure is hidden inside a document question.
- **Answering step 4** refers only when the question is about the person's own situation, so a disclosure about a friend wouldn't trigger it.
- **C2:** "The document doesn't cover this" could be the whole reply to a disclosure.
- **The JSON "referral" field** holds one value, so danger plus abuse can't both be recorded.
- **New referral numbers** must be checked against their source pages before they are dated.

---

## Corrections to earlier notes

- **17 December "Outstanding", item 7:** the progress-log entry now goes in `README.md`. `CASE_STUDY.md` no longer exists.
- **"Pushed to `main`" in the 17 December notes** was true of `baa514f` only. The rewrite of those notes is a separate commit on this branch, not yet pushed.

---

## Outstanding

1. **Run prompt v0.6.** 3 runs per question (about $5.60) gives a pass rate with its spread. 1 run (about $1.90) would sit on the 90% mark, where one answer decides the verdict.
2. **Rules grader, before the v0.6 run:**
   - Page numbers: the PDF position is the printed page number plus 6 (Q4, Q8, Q20, Q21).
   - Make code fix (b) treat words inside an explained glossary phrase as exempt (Q18).
   - Treat the approved replacements, such as "Part 3", as everyday words (Q16).
   - Check the fixes with a `--rules-only` regrade of the v0.5 answers (about $0.42).
3. **Decisions:**
   - "Service" (Q10): add it to the word list or the glossary, or leave it.
   - "Held back" (Q13): the document's own phrase. Is it a hard word?
   - Framework L7: add "one or two pages", or keep it in the prompt only (Q11 lost two pages).
   - When to raise the pass mark back to 95%.
4. **`checks.py`:** reject `key_points_used` IDs that aren't in the approved key points. Read them from the file.
5. **Parked:** the safety routing test (above), and the accuracy gate (an answer that fails accuracy is not graded further).
6. **Later:**
   - the Easy Read question set, with its own C1 scope file and required mentions
   - reviewing the omissions list
   - a progress-log entry in `README.md` for 15 to 19 December

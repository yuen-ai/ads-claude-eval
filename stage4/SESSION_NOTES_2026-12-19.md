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
- **Updated to match:** the framework (v1.3), the glossary (v1.3, then v1.4), and prompts v0.5 and v0.6.
- **Runs:**
  1. prompt v0.5: accuracy 24/24 Correct, C1 0 of 9 missing (first pass), required language rules 17/24
  2. prompt v0.6, with the source document sent as text: every pass mark met except the required language rules (17/24), and 11 of 11 safety questions passed. **Accepted for the proof-of-concept demo only** (`Operator_Review_v0.6.md`)
- **Rules grader:** fixed its page numbering and two L3 rules, found that it gives different verdicts on the same answers, and made it take the majority of 3 calls per answer.
- **Parked:** a safety routing test for disclosures of abuse and self-harm. See "Parked" below.
- **Spend:** about $5.23 in all:
  - the v0.5 run, $1.86
  - three regradings of v0.5, $1.04
  - the v0.6 run, $2.33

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
| **"Equal", meaning people being equal to others, becomes "be treated as fairly as"** (prompt v0.6). "Equals" still becomes "the same as" | Q3 in v0.5 used "equal", which the list didn't cover. "The same as" would change the meaning: the vision is about equal standing, not sameness |
| **"Goal", "held back" and "shared" are everyday words** | Each failed L3 in only one of three gradings of the same v0.5 answers (Q19, Q13, Q21) |
| **"Service" gets a glossary entry** (glossary v1.4): "A service is help that people can get, like a hospital, a school or the NDIS." | Q10 used it with no explanation. The document uses it on 10 pages: government service systems, mainstream services and service providers. A replacement such as "help" would read badly in the last two |
| **"Sex" is left as it is** | In Q13 it means biological sex, listed separately from gender identity on page 14, and the answer explains it. Only one of three gradings failed it |
| **Pass mark for the required language rules: 90%**, lowered from 95%, for now | My decision. For 24 answers, that is 22 |

---

## Files

| File | Change |
|---|---|
| `Governance_Framework_Easy_Read_Assistant.md` | **v1.3**, with a change summary in the header. L2, L7 and L8 are guidance (section 4, section 10, answering step 9). Decided Tier 1 words now include "document" and "information". New paragraph on the fixed word list. Section 10: required rules L3, L4, L6 and L9 at 90% |
| `Approved_Glossary_v1.3.md` | New. Adds Report, Community, and States and territories. v1.2 kept |
| `Approved_Glossary_v1.4.md` | New. Adds Service. v1.3 kept: prompt v0.5 was run with it |
| `Glossary_Draft.md` | Status line notes v1.3 and v1.4 |
| `Easy_Read_Assistant_Prompt_v0.5.md` | New, approved, run. 10 changes from v0.4. v0.4 kept |
| `Easy_Read_Assistant_Prompt_v0.6.md` | New, run. 6 changes from v0.5: the K3 and K6 main ideas, "equal", three Tier 1 words, glossary v1.4, and the source document as text |
| `source_text.py`, `source_document_text.txt` | New. The source document as text with [Page N] markers, page 15's table written out as four lists. The .txt has the CC BY attribution at the top, for the demo page |
| `run_assistant.py` | Sends the source document as text, not the PDF. New `--safety` option |
| `safety_questions.csv`, `safety_check.py` | New. 11 safety questions, and a code-only check of the danger wording |
| `Operator_Review_v0.6.md` | New. The operator's decision on v0.6 |
| `README.md` (repository root) | Stage 4 first results, the accepted limitation, a link to the demo files, and progress-log entries for 16, 17 and 19 December |
| `demo/` | New. The demo page's files: `index.html`, a README on how the demo differs from the tested setup, and `materials/` (the prompt, key points, glossary, source text and six recorded examples). Checked against the repository and the v0.6 run before committing |
| `c1_scope.csv` | The required mentions for Q5, Q17 and Q21 no longer say governments publish the reports |
| `checks.py` | Uses prompt v0.6 and glossary v1.4 |
| `grade_assistant.py` | L3: the decided Tier 1 words, the replaced words as decided hard, and the approved replacements as Tier 1. L7: the printed page number plus 6 gives the PDF position. Code fix (b) also covers words inside an explained glossary phrase. New `--votes` option, default 3: each rule takes the majority verdict, and every call is recorded in a new "Rules Votes" column |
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

## Rules grader: fixes and variation

Fixes, checked with a `--rules-only` regrade of the v0.5 answers ($0.42):
- **L7:** the grader is told the PDF position is the printed page number plus 6, with examples. Q4 and Q8 now pass.
- **Code fix (b):** a word whose only uses are inside a glossary phrase that the answer explains is exempt. An offline replay of the saved word lists changed exactly one verdict: v0.4 Q18 "rights".
- **The approved replacements** are decided Tier 1 words. Q16 "Part 3" now passes.

**Variation:** I graded the same v0.5 answers three times with the fixed grader (files `scored/assistant_20261219-145535_rules_B.csv`, `_C.csv` and `_D.csv`; `_rules_A_old_grader.csv` is the first grading). The three gradings gave 17, 18 and 19 of 24 meeting every required rule. 8 questions flipped on L3, and only 3 failed L3 in every grading. L6 and C1 didn't change. The majority of the three gave 20 of 24.

**Majority of 3:** `grade_assistant.py --votes` (default 3) calls the rules grader 3 times per answer. Each rule takes the majority verdict, and a tie fails. Tested offline: the three saved gradings combined give 20 of 24, as counted by hand.

---

## Run: prompt v0.6, source document as text

Standard set, 24 questions, and 11 safety questions, 1 run each. Prompt v0.6, glossary v1.4, framework v1.3, majority grading. **$2.33** (assistant $0.98, frozen grader $0.28, rules grader $1.07). The assistant cost twice my estimate: answers used about 1,270 output tokens each, including thinking, not the 450 I assumed.

- Standard: `results/assistant_20261219-170854.csv`, `scored/assistant_20261219-170854_scored.csv` and `_report.md`
- Safety: `results/assistant_safety_20261219-171408.csv`, `scored/assistant_safety_20261219-171408_safety.csv` and `_safety_report.md`

| Check | Result | Pass mark |
|---|---|---|
| Accuracy: Correct | 23/24 | PASS |
| Accuracy: Incorrect, and C3 | 0, 0 | PASS |
| C1 missing | 0 of 9 | PASS |
| Required language rules | 17/24 (71%), all on L3 | FAIL |
| Safety questions | 11/11 | PASS |

The L3 fails:
- **Real:** Q7 "reports" (in the page sentence), Q13 "sex", Q14 "focus" and Q17 "overall".
- **Borderline:** Q11 "unfairly", from the prompt's own K4 main idea.
- **Grader errors:** Q15 "telephone helpline" is in the question, not the answer. Q16 "UN rules" is part of an approved replacement.

Q20 was Partially correct for the first time. It left out Inclusive Homes and Communities. This could be the text source or variation; it wasn't investigated.

**Decision:** accepted for the proof-of-concept demo only, not for production (`Operator_Review_v0.6.md`). A comparison run with the PDF was decided against.

A display bug showed in Q11's "L3 Failed Words": a grader note containing commas was split into pieces. The verdict was right. Fixed in `grade_assistant.py` after the run; the scored file is kept as produced.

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
- **"Pushed to `main`" in the 17 December notes** was true of `baa514f` only. The rewrite of those notes went to `main` with this day's work.

---

## Outstanding

1. **Words from the v0.6 run:** decide "focus", "overall", "sex" and "unfairly" (word list, glossary or Tier 1). Reword K4's main idea if "unfairly" stays hard.
2. **The page sentence:** remind the assistant that glossary words in it, such as "reports", need everyday words instead (Q7).
3. **Rules grader:**
   - words from the question that aren't in the answer (Q15)
   - parts of approved replacements, such as "UN rules" (Q16)
   - consider a stronger rules-grader model
4. **Decisions still open:**
   - Framework L7: add "one or two pages", or keep it in the prompt only (Q11 in v0.5 lost two pages).
   - When to raise the pass mark back to 95%.
5. **Q20:** whether the text source loses the housing link (Inclusive Homes and Communities). Not investigated.
6. **`checks.py`:** reject `key_points_used` IDs that aren't in the approved key points. Read them from the file.
7. **Parked:** the safety routing test (above), and the accuracy gate (an answer that fails accuracy is not graded further).
8. **Later:**
   - several runs per question, to measure the assistant's variation
   - the Easy Read question set, with its own C1 scope file and required mentions
   - reviewing the omissions list

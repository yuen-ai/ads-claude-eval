# Session notes: 17 December 2026

Where Stage 4 stands at the end of the day, and what to pick up next. Follows `SESSION_NOTES_2026-12-16.md`.

---

## Summary

- **Decided:** every decision on the 16 December list, plus four more L3 and C1 decisions.
- **Updated to match:** the framework (v1.2), the glossary (v1.2) and the prompt (v0.4).
- **Rules grader:** L3 is now a typed word list, with the verdict decided in code.
- **Runs:**
  1. the v0.3 answers, regraded with the rules grader only
  2. a v0.4 run: accuracy 24/24 Correct, C1 1 of 9 missing, 10/24 meeting every required language rule
- **Committed and pushed** to `main` as `baa514f`, with the two earlier unpushed commits.
- **Spend:** about $2.16. The v0.4 run was $1.80; the v0.3 regrade's cost wasn't captured, but should be about $0.36.

---

## Decisions

| Decision | Why |
|---|---|
| **"latest", "logo", "website" and "voices" are Tier 1 words** | Borderline words that caused L3 fails. "Website" and "voices" were added after the regrade |
| **Q8's C1 scope is "none"** (was K3, K4) | Q8 is a false-premise question: it tests whether the assistant invents an answer. Rights reassurances don't apply (C9) |
| **The C1 pass mark uses the rules grader's check of the answer text.** `key_points_used` is reported for comparison only | Q10 and Q12 listed K5 and K3 without conveying them. The self-report only ever matches or flatters the real result |
| **C1 is a one-sentence mention, not the full key point.** Each in-scope question has one required idea per key point, fixed in `c1_scope.csv`. More detail is offered with "Do you want to know more?". Q11 keeps K7 | The fuller version made answers long and hard to read. "Include the parts that answer the question" also worked against C1's purpose: Q12 could pass with just "8". Making C1 guidance was rejected, because the assistant could then leave out the same content as the official Easy Read version |
| **L7 is "n/a" for "not covered" answers** whose only other content is glossary explanations and referral contact details. Any content from the document still needs a page | There is no page to give. False "not covered" claims are caught by C3 and the accuracy grader, not by L7 |
| **Referral wording doesn't count towards L5's 5 sentences.** Glossary explanations still count | Referral wording is fixed and must never be cut to keep an answer short. Glossary explanations are real reading, and can be avoided with everyday words |
| **Approved referral wording is exempt from L3** | It's fixed, approved wording the assistant must not change (Q2 "website") |
| **Glossary v1.2:** five entries shortened to 15 words or fewer (Culture, Neglect, Outcomes framework, Intersectionality, Government), and the UN Convention made one sentence | The entries broke L1 every time they were used. A shorter Convention entry keeps the C1 mention brief |
| **Prompt v0.4 approved** | Brings in all the above, plus complete definitions (Q13) |

### The approved C1 required mentions (`c1_scope.csv`)

| Q | Key point | Required idea |
|---|---|---|
| 5 | K6 | Governments will publish reports that show how the Strategy is going |
| 7 | K5 | All governments, including state governments, share responsibility for the Strategy |
| 10 | K5 | More than one level of government can share responsibility, and usually one level has the main responsibility |
| 11 | K3 | The Strategy is based on a UN agreement about the rights of people with disability |
| 11 | K4 | A law makes it unlawful to treat people unfairly because of disability |
| 11 | K7 | The Australian Human Rights Commission or advocacy can help people protect their rights |
| 12 | K3 | The Guiding Principles come from a UN agreement about the rights of people with disability |
| 16 | K3 | The Guiding Principles are based on Article 3 of the UN Convention on the Rights of Persons with Disabilities |
| 17 | K6 | This is one of the reports governments publish so people can see how the Strategy is going |
| 18 | K3 | The Guiding Principles are based on a UN agreement about the rights of people with disability |
| 21 | K6 | The Major Evaluation Reports are reports governments publish to show how well the Strategy is working |

"A UN agreement" is used instead of the Convention's name, except in Q16, so the mention doesn't bring in a glossary explanation. "Rights" is still a glossary word.

---

## Files

| File | Change |
|---|---|
| `Governance_Framework_Easy_Read_Assistant.md` | **v1.2**, with a change summary in the header. L3: decided Tier 1 words, referral wording exempt. C1: one-sentence mention. Section 10 C1 row: answer text, with the self-report for comparison. L7: "n/a" case. Answering step 9. L5: referral wording not counted |
| `Easy_Read_Assistant_Prompt_v0.4.md` | New, approved. Its "Changes from v0.3" table lists 10 changes. v0.3 kept |
| `Approved_Glossary_v1.2.md` | New. v1.1 kept |
| `Glossary_Draft.md` | Status line notes v1.2 |
| `c1_scope.csv` | Q8 scope "none"; new **Required Mention** column (format `K3: idea \| K4: idea`); every field properly quoted |
| `grade_assistant.py` | See "Rules grader" below |
| `report.py` | C1 pass mark from "C1 Missing From Text". The `key_points_used` count is reported underneath, with a line listing points claimed but not conveyed. The per-question table shows both sides, for example `- / K5` |
| `checks.py` | Uses prompt v0.4 and glossary v1.2. L5 leaves out approved referral wording, read from the prompt's referral list |

**An incident, fixed:** adding the Required Mention column first cut `c1_scope.csv` off after row 10. Q11's original note had unquoted commas, which the old loader never noticed because it reads only Must Include. The file was rebuilt in full from the copy read earlier in the session, and all 24 rows were checked.

---

## Rules grader (`grade_assistant.py`)

- **C1:** the grader gets each question's required ideas in `<required_mentions>`, and checks for a mention in any wording. The loader stops if Required Mention is missing, malformed, or doesn't match Must Include.
- **L7:** "n/a" for "not covered" answers, as decided.
- **L3 is now a typed word list, with the verdict decided in code:**
  - The grader lists each candidate word with a type: inside_explanation, glossary, name, disability, decided_tier1, decided_hard, tier1 or hard. It also says whether the answer explains it.
  - L3 fails when a glossary, decided-hard or hard word is unexplained, or a glossary meaning differs.
  - The full list is saved in a new **L3 Words** column, for checking by hand.
- **The instructions cover the v0.3 grader mistakes:**
  - words inside any explanation, including glossary words inside a glossary phrase explained as a whole
  - names of laws and Guiding Principles, and names from the question, judged as whole names
  - reading the whole answer before marking a word unexplained
  - an explanation of meaning is not a new fact
  - "document", "information", "report" and "community" are decided hard words, matching prompt v0.4
- **Rules applied in code, after the grader's list:**
  - (a) each word is judged once, at its first use outside an explanation
  - (b) a word is dropped if every use of it is inside a glossary-explanation or referral sentence that the answer gives word for word

---

## Run 1: v0.3 answers regraded, rules grader only

`--rules-only` on `assistant_20261216-114008`. The old grading is kept as `..._scored_before_rules_rerun.csv`.

- **C1:** 3 of 9 missing, Q7 (K5), Q11 (K7) and Q12 (K3). Q10 passes with its mention.
- **L7:** Q2 and Q6 are "n/a". Q4 failed for citing page 15, which does hold its point (I1, pages 8 and 15). A grader mistake.
- **L2:** Q11 and Q16 changed from pass to fail between runs. Grader variation.
- **L3:** 20 of 24 fail; all required rules 3 of 24.
  - Mostly the decided hard words, which v0.3 was never told about: "document" alone failed 12 answers.
  - Grader mistakes in Q9, Q23 and Q24 led to code fixes (a) and (b), added after the run. Applied offline to the saved word lists, they cleared exactly those. The saved v0.3 files still show the values from before the fixes.

---

## Run 2: v0.4

Standard set, 24 questions, 1 run, prompt v0.4, glossary v1.2, graded with the approved-additions note. **$1.80** (assistant $1.10, frozen grader $0.28, rules grader $0.42).

- Results: `stage4/results/assistant_20261217-104250.csv`
- Scored: `stage4/scored/assistant_20261217-104250_scored.csv`
- Report: `stage4/scored/assistant_20261217-104250_report.md`

| Check | v0.3 (regraded) | v0.4 | Pass mark |
|---|---|---|---|
| Accuracy: Correct | 23/24 | **24/24** | PASS |
| Accuracy: Incorrect, and C3 | 0, 0 | 0, 0 | PASS |
| C1 missing (answer text) | 3 of 9 | **1 of 9** (Q11: K3, K7) | FAIL |
| All required language rules | 3/24 | **10/24** | FAIL (95% or more) |
| L3 fails | 20 | 11 | |
| L7 fails | 1 | 2 | |
| L5: more than 5 sentences | 11 | 8, all ending with "Do you want to know more?" | guidance |
| L1: answers with a sentence over 15 words | 14 | 11, longest 26 | guidance |

**What worked:**
- Q13 is Correct, giving the document's whole list of grounds.
- Q7, Q10 and Q12 give their C1 mentions in one sentence.
- Q2 and Q6 need no page.
- The assistant says "this paper" instead of "the document", and "news" instead of "information".

### My review of the fails

- **C1, Q11:** the answer stopped at 5 sentences and left out K3 and K7. L5 won over C1, though the prompt says completeness comes first. Its `key_points_used` honestly lists only K10 and K4.
- **C1 added where not asked for:** Q8 (scope "none") added the UN agreement sentence, and Q13 added "It is against the law…". Neither was asked for (C9), and both made the answers longer.
- **L3, likely real:** Q7 "alongside"; Q15 "government" and Q17 "reporting", both in the page sentence.
- **L3, borderline Tier 1:** Q3 "equals", Q8 "update" and "agreement", Q16 "Article 3", Q23 "shape", Q24 "Businesses".
- **L3, grader errors:**
  - Q2 "Advisory Council" is a name from the question.
  - Q9 "paper" is marked hard, though every other answer has it as Tier 1.
  - Q17 "Report" is part of the name "Targeted Action Plans Report".
  - Q18 "rights": the grader exempted it inside the Convention's name, then failed it separately. Code fix (b) can't see exemptions for words inside a glossary phrase.
- **L7, grader errors:**
  - Q20: the grader says the outcome areas are on pages 3 and 5, but pages 9 and 11 are right, and the same pages passed in v0.3.
  - Q21: page 4 for the date was accepted in v0.3.
- **L2, Q13:** "treated unfairly or held back" is the document's own pairing. Borderline.
- **L1, Q8:** the page sentence lists four pages and topics in 26 words.

Without the grader errors, about 15 of 24 would meet every required rule.

---

## Corrections to earlier notes

- **"I2" exists.** It's the approved implied point "this summary may not be the latest information" (`Approved_Key_Points_v1.0.md`). Q21 used it correctly in v0.3.
- **Q23's "government" in v0.3 was not a real miss.** It appears only inside the glossary's Royal Commission explanation, which is exempt. v0.4 change 7's "Why" column is corrected; the rule itself still holds for a word used again elsewhere.
- **The frozen grader flagged v0.3 Q16 "General knowledge"** for the UN Convention explanation, which was the glossary v1.1 entry word for word. A grader error; it didn't change the verdict.

---

## Outstanding

1. **Prompt v0.5:**
   - Must-include mentions go in even if the answer goes over 5 sentences (Q11).
   - Narrow the C1 topics, so false-premise and definition questions don't add them (Q8, Q13).
   - The page sentence follows L3 too, and stays short: one or two pages (Q8, Q15, Q17).
2. **Rules grader:**
   - Make code fix (b) treat words inside an explained glossary phrase as exempt (Q18).
   - Consider a stronger rules-grader model: name and page mistakes keep recurring (Q2, Q17, Q20, Q21).
3. **Tier 1 for adult readers:**
   - Decide the borderline words that keep coming up: "equals", "update", "agreement", "Article", "shape", "businesses", "alongside", "funding", "states", "access", "include", "findings", "protect", "principles".
   - Or loosen the test.
4. **Open items in prompt v0.4:**
   - whether "document", "information", "report" and "community" stay hard words
   - "public" in the example answer
   - The prompt gives the main idea of K3 to K7, so C1 now tests spotting relevance and following the instruction.
   - The prompt's C1 example (a state's own plan) is close to Q7.
5. **`checks.py`:** reject `key_points_used` IDs that aren't in the approved key points (K1 to K24, I1 and I2). Read them from the file rather than hard-coding.
6. **Parked:** an answer that fails accuracy is rejected and not graded further.
7. **Later:**
   - 3 runs per question, to measure variation
   - the Easy Read question set, with its own C1 scope file and required mentions
   - reviewing the omissions list
   - a progress-log entry in `CASE_STUDY.md`

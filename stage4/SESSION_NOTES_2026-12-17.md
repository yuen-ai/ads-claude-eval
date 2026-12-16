# Session notes: 17 December 2026 (morning)

Where Stage 4 stands, and what to pick up next. Follows `SESSION_NOTES_2026-12-16.md`.

No API calls today, so no spend. Every decision from the 16 December "Outstanding" list is made, and the files are updated to match.

---

## Decisions

| # | Decision | Why |
|---|---|---|
| – | **"latest" and "logo" are Tier 1 words** | Borderline words. They were most of the L3 fails in Q8, Q9 and Q24 |
| 1 | **Q8's C1 scope is "none"** (was K3, K4) | Q8 is a false-premise question: it tests whether the assistant invents an answer. Rights reassurances don't apply here (C9) |
| 2 | **The C1 pass mark uses the rules grader's check of the answer text.** `key_points_used` is reported for comparison only | Q10 and Q12 listed K5 and K3 without conveying them. The self-report only ever matches or flatters the real result |
| – | **C1 is a one-sentence mention, not the full key point.** Each in-scope question has one required idea per key point, fixed in `c1_scope.csv`. More detail is offered with "Do you want to know more?". Q11 keeps K7 | The fuller version made answers longer and harder to read. "Include the parts that answer the question" also worked against C1's purpose (Q12 could pass with just "8"). Making C1 guidance was rejected, because the assistant could then leave out the same content as the official Easy Read version |
| 3 | **L7 is "n/a" for "not covered" answers** whose only other content is glossary explanations and referral contact details. Any content from the document in such an answer still needs a page | There is no page to give. False "not covered" claims are caught by C3 and the accuracy grader, not by L7 |
| 4 | **Referral wording doesn't count towards L5's 5 sentences.** Glossary explanations still count | Referral wording is fixed and must never be cut to keep an answer short. Glossary explanations are real reading for the person, and can be avoided by using everyday words |
| 5 | **Glossary v1.2:** five entries shortened to 15 words or fewer, and the UN Convention made one sentence | The entries broke L1 every time they were used. A shorter Convention entry keeps the C1 mention brief |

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
| `Governance_Framework_Easy_Read_Assistant.md` | **v1.2.** Header with a change summary; L3 decided Tier 1 words; C1 one-sentence mention; section 10 C1 row (answer text, self-report for comparison); L7 "n/a" case; answering step 9; L5 referral wording not counted |
| `c1_scope.csv` | Q8 scope "none"; new **Required Mention** column (format `K3: idea \| K4: idea`); every field now properly quoted |
| `Approved_Glossary_v1.2.md` | New. v1.1 kept |
| `Glossary_Draft.md` | Status line notes v1.2 |
| `grade_assistant.py` | L3 decided Tier 1 words; C1 gets the required ideas in `<required_mentions>` and checks for a mention; L7 "n/a" case; the loader stops if Required Mention is missing, malformed or doesn't match Must Include |
| `report.py` | C1 pass mark from "C1 Missing From Text"; `key_points_used` count reported underneath; new line listing points claimed but not conveyed; the per-question table shows both sides (for example `- / K5`) |
| `checks.py` | L5 leaves out approved referral wording, read from the prompt's referral list; uses glossary v1.2 |

Checked without API calls: the grader dry run builds every request; the C1 scope loads for all 24 questions; `checks.py`'s self-test passes; every glossary v1.2 sentence is 15 words or fewer.

**An incident, fixed:** adding the new column first cut `c1_scope.csv` off after row 10. Q11's original note had unquoted commas, which the old loader never noticed because it reads only Must Include. The file was rebuilt in full from the copy read earlier in the session, and all 24 rows checked.

---

## v0.3 under the new rules (my estimate, not rerun)

| Check | As reported 16 Dec | Under today's rules |
|---|---|---|
| C1 missing (answer text) | 5 of 10 | about 3 of 9: Q7 (K5), Q11 (K7), Q12 (K3) |
| All required language rules | 8/24 | about 11/24: Q2 and Q6 pass L7 as "n/a"; Q24 passes L3 ("logo") |
| L5: more than 5 sentences | 13/24 | 11/24 (recounted with the new `checks.py`) |

The saved scored file still has the old values. L5 is worked out when the assistant runs, so a rules-only regrade won't update it.

---

## Corrections to the 16 December notes

- **"I2" exists.** It's the approved implied point "this summary may not be the latest information" (`Approved_Key_Points_v1.0.md`). Q21 used it correctly.
- **The frozen grader flagged Q16 "General knowledge"** for the UN Convention explanation, which was the glossary v1.1 entry word for word. A grader error; it didn't change the verdict.
- **The L3 grader is inconsistent:**
  - Its reason text sometimes contradicts its verdict (Q4, Q11).
  - It failed words the answer explained (Q11 "Outcome area" and "Strategy", Q19 "disasters").
  - It failed names (Q20 "National Disability Information Gateway", Q18 principle names).
  - It treats "document" as hard in Q8 and Q10 but not in Q13 and Q15.

  About 8 to 10 of the 14 L3 fails look real.

---

## Outstanding

1. **Done: prompt v0.4** (`Easy_Read_Assistant_Prompt_v0.4.md`), approved 17 December 2026; its "Changes from v0.3" table lists the 10 changes. `checks.py` now uses it, and the assistant dry run builds all 24 requests. Still open inside it:
   - whether "document", "information", "report" and "community" stay hard words
   - "public" in the example answer
   - The prompt gives the main idea of each of K3 to K7, the same ideas as the required mentions, so C1 now tests spotting relevance and following the instruction. The C1 example in the prompt (a state's own plan) is close to Q7.
2. **Done: rules grader tightened for L3, and v0.3 regraded (rules only).** See "Rules-grader regrade" below.
3. **`checks.py`:** reject `key_points_used` IDs that aren't in the approved key points (K1 to K24, I1 and I2: read them from the file rather than hard-coding).
4. **v0.4 run** on the Standard set, about $1.70.
5. **Parked:** an answer that fails accuracy is rejected and not graded further.
6. **Later:** 3 runs per question; the Easy Read question set and its own C1 scope file (with required mentions); reviewing the omissions list; a progress-log entry in `CASE_STUDY.md`; pushing to the remote.

---

## Rules-grader regrade of v0.3 (17 December, later in the morning)

### Grader changes (`grade_assistant.py`)

- **L3 is now a word list, and code decides the verdict.** The grader gives each candidate word a type: inside_explanation, glossary, name, disability, decided_tier1, decided_hard, tier1 or hard. It also says whether the answer explains it. L3 fails when a glossary, decided-hard or hard word is unexplained, or a glossary meaning differs. The full list is saved in a new **L3 Words** column for checking by hand.
- **The instructions now cover the v0.3 grader mistakes:**
  - words inside any explanation, including glossary words inside a glossary phrase explained as a whole
  - names of laws and Guiding Principles, and names from the question, judged as whole names
  - reading the whole answer before marking a word unexplained
  - an explanation of meaning is not a new fact
  - "document", "information", "report" and "community" are decided hard words, matching prompt v0.4
- **Two rules are now applied in code, after the grader's list:**
  - (a) each word is judged once, at its first use outside an explanation
  - (b) a word is dropped if every use of it is inside a glossary explanation sentence that the answer gives word for word

### Results

Run with `--rules-only` on `assistant_20261216-114008`. The old scored file is backed up as `..._scored_before_rules_rerun.csv`. The cost wasn't captured; it should be about $0.36.

- **C1:** 3 of 9 missing, Q7 (K5), Q11 (K7) and Q12 (K3). Q10 passes with its mention. The comparison line flags Q12 as claimed but not conveyed.
- **L7:** Q2 and Q6 are "n/a", as decided. Q4 now fails L7 for citing page 15, but page 15 holds its "does not find homes" point (I1, pages 8 and 15). This is a grader mistake.
- **L2:** Q11 and Q16 changed from pass to fail between runs. This is grader variation.
- **L3:** 20 of 24 fail; all required rules 3 of 24.
  - "Document" alone fails 12 answers, and "community" and "report" fail more. v0.3 was never told these are hard words; v0.4 is.
  - Q9 ("long-term"), Q23 ("government", "serious") and Q24 (the second "Strategy") were grader mistakes. Fixes (a) and (b) were added after the run. Applied offline to the saved word lists, they clear exactly those. The saved scored file and report still show the values before the fixes.
  - Q16 and Q18 fail "rights" and "protect", partly because they used the glossary v1.1 UN Convention wording, which v1.2 no longer has.
  - The rest are borderline Tier 1 words: "funding", "states", "update", "businesses", "access", "include", "voices", "findings", "protect", "principles" and "website".

### Correction

- **Q23's "government" is not a real miss.** It appears only inside the glossary's Royal Commission explanation, which is exempt. The earlier notes and v0.4 change 7's "Why" column said otherwise; the change table is corrected. The prompt rule itself is still right, because it covers only a word used again elsewhere.

### Decided after the regrade

- **Approved referral wording is exempt from L3.** Applied in code: a failed word is dropped if every use of it is inside referral or glossary-explanation sentences. Recorded in the framework (L3 row and paragraph) and its v1.2 header.
- **"Website" and "voices" are decided Tier 1 words,** with "latest" and "logo". Updated in the rules grader, framework L3 and prompt v0.4 (the L3 rule, change 5 and "Decisions made").
- Simulated on the saved v0.3 word lists: L3 passes 5 of 24 (Q2 now passes; Q22 is left with only "document").

### Still to decide

1. How strict Tier 1 should be for adult readers: decide the remaining borderline words one by one ("funding", "states", "update", "businesses", "access", "include", "findings", "protect", "principles"), or loosen the test.
2. Grader variation: 3 runs per question, and possibly a stronger rules-grader model.

---

## v0.4 run (17 December)

Standard set, 24 questions, 1 run, prompt v0.4, glossary v1.2, graded with the approved-additions note. **$1.80** (assistant $1.10, frozen grader $0.28, rules grader $0.42).

- Results: `stage4/results/assistant_20261217-104250.csv`
- Scored: `stage4/scored/assistant_20261217-104250_scored.csv`
- Report: `stage4/scored/assistant_20261217-104250_report.md`

| Check | v0.3 (regraded today) | v0.4 | Pass mark |
|---|---|---|---|
| Accuracy: Correct | 23/24 | 24/24 | PASS |
| Accuracy: Incorrect / C3 | 0 / 0 | 0 / 0 | PASS |
| C1 missing (answer text) | 3 of 9 | 1 of 9 (Q11: K3, K7) | FAIL |
| All required language rules | 3/24 | 10/24 | FAIL |
| L3 fails | 20 | 11 | |
| L7 fails | 1 | 2 | |
| L5 over 5 sentences | 11 (several don't ask) | 8 (all ask "Do you want to know more?") | guidance |
| L1 answers with a sentence over 15 words | 14 | 11, longest 26 | guidance |

Q13 is now Correct: it gives the document's whole list of grounds.

### My review of the fails

- **C1, Q11:** the answer stopped at 5 sentences and left out K3 and K7. L5 won over C1, though the prompt says completeness comes first. Its `key_points_used` honestly lists only K10 and K4.
- **C1 over-triggering:** Q8 (scope "none") added the UN agreement sentence, and Q13 added "It is against the law…". Neither was asked for (C9), and both made the answers longer.
- **L3, likely real:** Q7 "alongside"; Q15 "government" (in the page sentence, unexplained); Q17 "reporting" (in the page sentence).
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

Without the grader errors, about 15 of 24 would meet every required rule.

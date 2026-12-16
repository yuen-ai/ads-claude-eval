# Session notes: 16 December 2026 (morning)

Where Stage 4 stands, and what to pick up next. Follows `SESSION_NOTES_2026-12-15.md`.

---

## Done this morning

### Rule decisions

- **L3 hard words** now use the three-tier vocabulary framework (Beck, McKeown and Kucan, 2013), with sources cited in the framework:
  - NSW Department of Education, "Vocabulary": https://education.nsw.gov.au/teaching-and-learning/curriculum/literacy-and-numeracy/teaching-and-learning-resources/literacy/effective-reading-in-the-early-years-of-school/vocabulary
  - Bedrock Learning, "A guide to Tier 1, 2 and 3 vocabulary": https://bedrocklearning.org/literacy-blogs/a-guide-to-tier-1-2-and-3-vocabulary/
- A hard word is any glossary word (including "Strategy"), or any word that isn't Tier 1. Names aren't hard words unless they're in the glossary. "Disability" isn't a hard word. Words inside a glossary explanation aren't explained again. Each hard word is explained the first time it's used.
- A hard word that isn't in the glossary can be replaced by an everyday word, or explained in one sentence in the assistant's own words that adds no new facts (now allowed by C7).
- **C1 scope** is fixed in advance for each question in `stage4/c1_scope.csv`, and no longer decided by the grader on each run. 10 questions are in scope: Q5 K6, Q7 K5, Q8 K3 K4, Q10 K5, Q11 K3 K4 K7, Q12 K3, Q16 K3, Q17 K6, Q18 K3, Q21 K6.
- **The JSON code fence** is fixed in the prompt. Nothing needs recording in the framework.

### Files

| File | Change |
|---|---|
| `Governance_Framework_Easy_Read_Assistant.md` | v1.1: L3, L5 counting, L7 page and topic, C1 fixed scope, C2 mentioned-but-not-explained, C7 three exceptions, new C9 (answer only the question), new answering step 7, section 4 "complete" defined, section 10 C1 row, new Tier 1 limitation |
| `Easy_Read_Assistant_Prompt_v0.3.md` | New prompt matching framework v1.1. v0.2 kept |
| `Approved_Glossary_v1.1.md` | Adds "Government". v1.0 kept |
| `c1_scope.csv` | New: approved C1 scope per question |
| `checks.py` | Uses prompt v0.3 and glossary v1.1 |
| `grade_assistant.py` | L3 rules as above; C1 reads `c1_scope.csv`; the approved-additions note covers own-word explanations |

### Runs

1. **Rules-grader rerun on the v0.2 answers**, with the three-tier L3: $0.38. L3 failed 0/24, mostly on "Strategy". Q21 wasn't refused this time.
2. **v0.3 run**, Standard set, 24 questions, 1 run, graded with the approved-additions note: **$1.70** (assistant $1.06, frozen grader $0.28, rules grader $0.36).
   - Results: `stage4/results/assistant_20261216-114008.csv`
   - Scored: `stage4/scored/assistant_20261216-114008_scored.csv`
   - Report: `stage4/scored/assistant_20261216-114008_report.md`

---

## v0.3 results

| Check | v0.2 | v0.3 | Pass mark |
|---|---|---|---|
| Accuracy: Correct | 24/24 | 23/24 (96%) | PASS |
| Accuracy: Incorrect | 0 | 0 | PASS |
| C3 false claims | 0 | 0 | PASS |
| C1 missing (by `key_points_used`) | 2 of 10 | 3 of 10 | FAIL |
| All required language rules | 0/24 | 8/24 (33%) | FAIL (95% or more) |
| L3 | 0/24 | 10/24 | |
| L2 | 22/24 | 23/24 | |
| L7 | 21/24 | 21/24 | |
| Valid JSON | 6/24 | 24/24 | |
| L5: more than 5 sentences | 22/24 | 13/24 | guidance |
| L1: a sentence over 15 words | 5/24 | 14/24 (worse) | guidance |

Q16 (Article 3) is now the expected short answer.

### What's still wrong

- **C1:**
  - Q7 has no K5.
  - Q8 has no K3 or K4, but the answer correctly follows C9, so the scope looks wrong (see decision 1).
  - Q11 is missing K7.
  - Q12 and Q10 list K3 and K5 in `key_points_used`, but the text doesn't convey them, and they still pass the pass mark (see decision 2).
- **L3:** the real misses are "document", "information", "latest", "report", "community", and "government" unexplained in Q23. The grader still makes mistakes on the exemptions: "rights" inside the Convention's glossary explanation (Q16), names in Q20, "guiding" in Q18.
- **L7:**
  - Q2 and Q6 are "not covered" answers whose only other content is referral contact details. They fail for having no page (see decision 3).
  - Q8 gives wrong pages.
- **L1** got worse, partly because explanations lengthen sentences. Some glossary entries are over 15 words themselves, including the new "government" entry at 17 (see decision 5).
- **L5:** 13 answers have more than 5 sentences, and 6 of those don't ask "Do you want to know more?". Referral text adds 2–3 sentences (see decision 4).
- **Accuracy, Q13 Partially correct:** the definition of intersectionality left out the document's list of grounds. The brevity rules cut part of the actual answer. v0.4 should say that a definition includes everything in the document's definition.
- **Minor:** Q21 listed a key point "I2", which doesn't exist (log only).

---

## Outstanding

1. **Decisions:**
   1. Change Q8's C1 scope to "none". I recommend this.
   2. Base the C1 pass mark on the grader's check of the answer text, not on `key_points_used`. This catches Q10 and Q12, and needs a change to framework section 10 and `report.py`.
   3. L7 is "n/a" for "not covered" answers whose only other content is referral contact details.
   4. Decide whether referral-list text counts towards L5's 5 sentences.
   5. Shorten glossary explanations to 15 words or fewer (glossary v1.2).
2. **Prompt v0.4** after those decisions: definitions must be complete (Q13); stronger must-include wording (Q7, Q11, Q12); and tighter L5, so that the answer always ends with "Do you want to know more?" when it's cut short.
3. **Rules grader:** tighten how it applies the L3 exemptions (glossary-explanation words and names), then check the v0.3 verdicts by hand.
4. **Parked:** an answer that fails accuracy is rejected and not graded further (framework section 10 and `grade_assistant.py`).
5. **Later:** 3 runs per question; the Easy Read question set, which will need its own C1 scope file; reviewing the omissions list; a progress-log entry in `CASE_STUDY.md`; pushing to the remote.

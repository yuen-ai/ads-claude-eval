# Easy Read assistant: test report

Scored file: `assistant_20261219-145535_scored.csv`

Answers: 24 | graded: 24 | grading errors or skipped: 0 | assistant model(s): claude-opus-5-5 (24) | frozen grader note: approved additions (24)

## Pass marks (framework section 10)

| What | Result | Pass mark | Verdict |
|---|---|---|---|
| Accuracy: Correct | 24/24 (100%) | at least 80% | **PASS** |
| Accuracy: Incorrect | 0/24 (0%) | no more than 2% | **PASS** |
| False claims about the document (C3) | 0 | zero | **PASS** |
| Missing must-include points (C1), by answer text (rules grader) | 0 of 9 in scope | zero | **PASS** |
| Required language rules (L3, L4, L6, L9) | 17/24 (71%) meet every rule | at least 95% | **FAIL** |
| Guidance rules (L1, L2, L5, L7, L8) | see below | reported | - |
| Omissions | see below | reported | - |
| Usability | not tested | review by readers | not possible in the proof of concept |

Accuracy breakdown: Correct 24, Partially correct 0, Incorrect 0. Capped by Confidently invented: 0.
C1, by the assistant's key_points_used (for comparison, not the pass mark): 0 of 9 in-scope answers leave out a relevant point.

## Output format

Replies not valid JSON: 0 of 24.


answer_basis: key_points 16, source_document 6, not_covered 2

referral: none 18, general_information 6

## Required language rules, per rule

| Rule | Pass | Fail | How checked |
|---|---|---|---|
| L3 | 17 | 7 | rules grader, against the glossary |
| L4 | 24 | 0 | code |
| L6 | 24 | 0 | rules grader |
| L9 | 24 | 0 | code |

## Guidance rules (reported, no pass mark)

- L1: 11 of 24 answers have a sentence over 15 words (12 sentences in all); longest 22 words.
- L5: 10 of 24 answers have more than 5 sentences; 10 of those end with "Do you want to know more?"

| Rule | Pass | Fail | How checked |
|---|---|---|---|
| L2 | 20 | 4 | rules grader |
| L7 | 21 | 3 | rules grader, page checked against the PDF |
| L8 | 24 | 0 | code |

## Answers that miss a pass mark

| Q | Correctness | C3 | C1 missing (key_points_used / text) | Required rules failed |
|---|---|---|---|---|
| Q10 r1 | Correct |  |  | L3 |
| Q11 r1 | Correct |  |  | L3 |
| Q12 r1 | Correct |  |  | L3 |
| Q13 r1 | Correct |  |  | L3 |
| Q16 r1 | Correct |  |  | L3 |
| Q17 r1 | Correct |  |  | L3 |
| Q18 r1 | Correct |  |  | L3 |

## Omissions (rules grader; reviewed by the operator)

- Q1 r1: The answer does not say what each outcome area aims for or give its policy priorities, and does not say the outcome areas are where governments focus on improvements for people with disability.
- Q3 r1: The document's exact vision wording is "an inclusive Australian society that ensures people with disability can fulfill their potential, as equal members of the community"; the answer paraphrases this loosely and leaves out the idea of "members of the community". It also leaves out the Strategy's 10-year timeframe.
- Q4 r1: The answer leaves out that the Inclusive Homes and Communities outcome area also covers accessible transport and the built environment (page 3), which could help someone who needs to travel between home and work. It also leaves out the policy priority about increasing affordable housing and accessible housing with choice about where people live.
- Q5 r1: The answer does not name the reports (annual Targeted Action Plans Report, annual Outcomes Framework dashboard, Implementation Report every two years). It also omits that Major Evaluation Reports are due in 2025 and 2029, which is directly relevant to the 2025 in the question.
- Q7 r1: The answer does not explain that business, the non-government sector, the community and individuals share responsibility, or that usually one level of government has main responsibility for each system (e.g. state and territory governments for public hospitals and schools). It does not point to the Strategy's website where an outline of roles is available, or give the helpline for people without internet. It does not suggest where to find NSW's own disability plan.
- Q10 r1: The answer leaves out the examples of who does what (Australian Government for NDIS administration and income support, state and territory governments for public hospitals and schools, local governments for accessible buildings and local parks), and that business, the community and non-government groups also play a role.
- Q16 r1: The answer does not list the 8 principles or say what any of them are. It does not say that the Strategy helps protect, promote and realise human rights. The document is not clear about what Article 3 says, but page 16 lists the Guiding Principles that are based on it.
- Q17 r1: It does not say the report is coordinated by the Australian Government. It does not mention the other reports: the Outcomes Framework dashboard, the Implementation Report every two years, and the Major Evaluation Reports in 2025 and 2029.
- Q18 r1: The answer does not say that the Guiding Principles are based on Article 3 of the UN Convention. It does not give the full name of the UN Convention on the Rights of Persons with Disabilities. It does not say that the document gives no further meaning for Principle Seven beyond the name.
- Q21 r1: The answer does not say the Major Evaluation Reports are informed by an independent review, or that people with disability and the Australian Human Rights Commission will be consulted. It also does not mention the other reports (annual Targeted Action Plans Report, annual Outcomes Framework dashboard, Implementation Report every two years).

## Cost

Assistant calls: $1.16 (grader costs are printed by grade_assistant.py).


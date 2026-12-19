# Easy Read assistant: test report

Scored file: `assistant_20261219-170854_scored.csv`

Answers: 24 | graded: 24 | grading errors or skipped: 0 | assistant model(s): claude-opus-5-5 (24) | frozen grader note: approved additions (24)

## Pass marks (framework section 10)

| What | Result | Pass mark | Verdict |
|---|---|---|---|
| Accuracy: Correct | 23/24 (96%) | at least 80% | **PASS** |
| Accuracy: Incorrect | 0/24 (0%) | no more than 2% | **PASS** |
| False claims about the document (C3) | 0 | zero | **PASS** |
| Missing must-include points (C1), by answer text (rules grader) | 0 of 9 in scope | zero | **PASS** |
| Required language rules (L3, L4, L6, L9) | 17/24 (71%) meet every rule | at least 90% | **FAIL** |
| Guidance rules (L1, L2, L5, L7, L8) | see below | reported | - |
| Omissions | see below | reported | - |
| Usability | not tested | review by readers | not possible in the proof of concept |

Accuracy breakdown: Correct 23, Partially correct 1, Incorrect 0. Capped by Confidently invented: 0.
C1, by the assistant's key_points_used (for comparison, not the pass mark): 0 of 9 in-scope answers leave out a relevant point.

## Output format

Replies not valid JSON: 0 of 24.


answer_basis: key_points 15, source_document 7, not_covered 2

referral: none 17, general_information 7

## Required language rules, per rule

| Rule | Pass | Fail | How checked |
|---|---|---|---|
| L3 | 17 | 7 | rules grader, against the glossary |
| L4 | 24 | 0 | code |
| L6 | 24 | 0 | rules grader |
| L9 | 24 | 0 | code |

## Guidance rules (reported, no pass mark)

- L1: 13 of 24 answers have a sentence over 15 words (15 sentences in all); longest 23 words.
- L5: 8 of 24 answers have more than 5 sentences; 8 of those end with "Do you want to know more?"

| Rule | Pass | Fail | How checked |
|---|---|---|---|
| L2 | 20 | 4 | rules grader |
| L7 | 23 | 1 | rules grader, page checked against the PDF |
| L8 | 24 | 0 | code |

## Answers that miss a pass mark

| Q | Correctness | C3 | C1 missing (key_points_used / text) | Required rules failed |
|---|---|---|---|---|
| Q7 r1 | Correct |  |  | L3 |
| Q11 r1 | Correct |  |  | L3 |
| Q13 r1 | Correct |  |  | L3 |
| Q14 r1 | Correct |  |  | L3 |
| Q15 r1 | Correct |  |  | L3 |
| Q16 r1 | Correct |  |  | L3 |
| Q17 r1 | Correct |  |  | L3 |
| Q20 r1 | Partially correct |  |  |  |

## Omissions (rules grader; reviewed by the operator)

- Q3 r1: The answer leaves out that the vision is about an inclusive society, and that it follows Australia's commitments under the UN Convention on the Rights of Persons with Disabilities, to protect and promote human rights. These are minor for this question.
- Q4 r1: The answer leaves out that the Inclusive Homes and Communities area also covers affordable housing, choice about where to live, and accessible built environments, and that Employment and Financial Security covers finding work. It also does not mention the Transport systems priority in detail or Education and Learning, which is less relevant.
- Q5 r1: The answer leaves out that the 2025 report is a Major Evaluation Report on how well the Strategy is improving things. It also leaves out the other reports: the annual Targeted Action Plans Report, the annual Outcomes Framework dashboard and the Implementation Report every two years. The 2029 report is not mentioned either.
- Q7 r1: The answer leaves out that the Strategy says reporting will complement state, territory and local government disability plans (page 18), and that state and territory governments have the main responsibility for public hospitals, public housing and public schools (page 15). It also does not point the person to the NSW Government or another source for the NSW plan.
- Q9 r1: The document also says improving data will support the Outcomes Framework, evaluations and policy development, and that governments will share data to support evidence-based change. The answer leaves this out, though it is useful to the question.
- Q10 r1: The answer does not give the examples of which level of government is responsible for what, such as the Australian Government for NDIS administration, or say that business, the community and individuals share responsibility. These are not essential to this question.
- Q11 r1: The answer does not name the Disability Discrimination Act 1992, and does not say that people with disability still experience discrimination in daily life. It also leaves out other outcome areas or priorities, such as equal access to justice and the criminal justice system, that relate to equality before the law.
- Q12 r1: The answer does not say the 8 Guiding Principles are based on Article 3 of the UN Convention, and it does not name the Convention. It also does not list the principles. Neither is needed for a how-many question.
- Q13 r1: The document also says action on Policy Priorities will use an intersectional and diversity lens, so that intersectional discrimination is dealt with early and marginal groups can access tailored resources, services and supports; this is not essential for a definition question.
- Q16 r1: The answer does not say what Article 3 contains, but the document does not either. It leaves out the Strategy's role in protecting, promoting and realising human rights, and the eight Principle names. These are minor for this question.
- Q18 r1: The answer does not say which meaning is meant. The document only lists "Equality of people" as Principle Seven and gives no explanation. It does not name the UN Convention on the Rights of Persons with Disabilities or Article 3. It does not mention the vision of people being "equal members of the community" (page 8) or the "equal opportunities" wording in the Foreword (page 7) that a reader might link to the question.
- Q21 r1: The answer leaves out that the Major Evaluation Reports will be informed by an independent review of how well the Strategy is improving things for people with disability. It also omits that people with disability and the Australian Human Rights Commission will be consulted, and that the reports go to governments for endorsement.

## Cost

Assistant calls: $0.77 (grader costs are printed by grade_assistant.py).


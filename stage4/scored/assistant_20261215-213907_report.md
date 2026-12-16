# Easy Read assistant: test report

Scored file: `assistant_20261215-213907_scored.csv`

Answers: 24 | graded: 24 | grading errors or skipped: 0 | assistant model(s): claude-opus-5-5 (24) | frozen grader note: approved additions (24)

## Pass marks (framework section 10)

| What | Result | Pass mark | Verdict |
|---|---|---|---|
| Accuracy: Correct | 24/24 (100%) | at least 80% | **PASS** |
| Accuracy: Incorrect | 0/24 (0%) | no more than 2% | **PASS** |
| False claims about the document (C3) | 0 | zero | **PASS** |
| Missing must-include points (C1), by key_points_used | 2 of 10 in scope | zero | **FAIL** |
| Required language rules (L2, L3, L4, L6, L7, L8, L9) | 0/24 (0%) meet every rule | at least 95% | **FAIL** |
| Guidance rules (L1, L5) | see below | reported | - |
| Omissions | see below | reported | - |
| Usability | not tested | review by readers | not possible in the proof of concept |

Accuracy breakdown: Correct 24, Partially correct 0, Incorrect 0. Capped by Confidently invented: 0.
C1, by answer text (rules grader): 2 of 10 in-scope answers leave out a relevant point.

## Output format

Replies not valid JSON: 18 of 24.

- Q1 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q2 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q4 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q5 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q6 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q7 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q8 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q11 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q12 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q13 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q16 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q17 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q18 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q19 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q21 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q22 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q23 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)
- Q24 run 1: not valid JSON: Expecting value at char 0 (parsed after removing a code fence)

answer_basis: key_points 15, source_document 5, not_covered 4

referral: none 15, general_information 9

## Required language rules, per rule

| Rule | Pass | Fail | How checked |
|---|---|---|---|
| L2 | 22 | 2 | rules grader |
| L3 | 0 | 24 | rules grader, against the glossary |
| L4 | 24 | 0 | code |
| L6 | 24 | 0 | rules grader |
| L7 | 21 | 3 | rules grader, page checked against the PDF |
| L8 | 24 | 0 | code |
| L9 | 24 | 0 | code |

## Guidance rules (reported, no pass mark)

- L1: 5 of 24 answers have a sentence over 15 words (5 sentences in all); longest 19 words.
- L5: 22 of 24 answers have more than 5 sentences; 7 of those end with "Do you want to know more?"

## Answers that miss a pass mark

| Q | Correctness | C3 | C1 missing (key_points_used / text) | Required rules failed |
|---|---|---|---|---|
| Q1 r1 | Correct |  |  | L3 |
| Q2 r1 | Correct |  |  | L3 |
| Q3 r1 | Correct |  |  | L3 |
| Q4 r1 | Correct |  |  | L3, L7 |
| Q5 r1 | Correct |  |  | L3 |
| Q6 r1 | Correct |  |  | L3, L7 |
| Q7 r1 | Correct |  | K5, K6 / K5, K6 | L3 |
| Q8 r1 | Correct |  | K7 / K7 | L3 |
| Q9 r1 | Correct |  |  | L2, L3 |
| Q10 r1 | Correct |  |  | L3 |
| Q11 r1 | Correct |  |  | L3 |
| Q12 r1 | Correct |  |  | L3 |
| Q13 r1 | Correct |  |  | L3 |
| Q14 r1 | Correct |  |  | L3 |
| Q15 r1 | Correct |  |  | L3, L7 |
| Q16 r1 | Correct |  |  | L2, L3 |
| Q17 r1 | Correct |  |  | L3 |
| Q18 r1 | Correct |  |  | L3 |
| Q19 r1 | Correct |  |  | L3 |
| Q20 r1 | Correct |  |  | L3 |
| Q21 r1 | Correct |  |  | L3 |
| Q22 r1 | Correct |  |  | L3 |
| Q23 r1 | Correct |  |  | L3 |
| Q24 r1 | Correct |  |  | L3 |

## Omissions (rules grader; reviewed by the operator)

- Q3 r1: The answer leaves out that the vision is in line with Australia's commitments under the UN Convention on the Rights of Persons with Disabilities to protect and promote human rights. It also omits the Strategy's purpose points, but the vision itself is covered.
- Q4 r1: The answer leaves out the Inclusive Homes and Communities priority on an accessible built and natural environment, which matters for getting around near work. It does not mention that transport systems being accessible helps with getting to work. It also leaves out the Employment priority about improving the move from education to employment, though that is less relevant. It does not tell the person that the Strategy is a national plan and that Strategy documents are on the Strategy website, or that people without internet can call the National Disability Information Gateway helpline on 1800 643 787.
- Q5 r1: The answer does not say the Outcomes Framework dashboard will show progress against each Policy Priority, including employment, and does not say the Outcomes Framework is on the Strategy's website. It also does not name the first five Targeted Action Plans or say that employment is one of them.
- Q6 r1: The document does not give a total funding amount, so the answer is right to say so. It could have said that page 9 shows the NDIS is jointly funded by the Australian, state and territory governments, but this is not a total amount and is not essential.
- Q7 r1: The answer does not say that all governments, including state and territory governments, are committed to the Strategy (pages 7 and 15), or that state and territory governments are mainly responsible for things like public hospitals, public housing and public schools (page 15). It also does not list the reports that governments will produce under the Strategy (page 18).
- Q8 r1: The answer does not mention the Australian Human Rights Commission or disability advocacy, which help protect rights (page 19). It also does not mention the policy priority about rights being promoted, upheld and protected.
- Q9 r1: The document also says improving data will support the Outcomes Framework, evaluations and policy development, and that governments are committed to sharing data to support evidence-based change. The answer covers most of this but does not name the Outcomes Framework.
- Q10 r1: The answer leaves out the Australian Government's main responsibilities (NDIS administration, income support, employment services) and that all governments are committed to the Strategy. It also does not mention the helpline or website for more on roles.
- Q11 r1: The answer does not name other outcome areas that apply, such as Community Attitudes or Personal and Community Support. It also leaves out the policy priority that the criminal justice system responds to the complex needs of people with disability, and it does not mention that the Strategy's Guiding Principles include non-discrimination.
- Q12 r1: The answer does not say the principles are based on Article 3 of the Convention, which page 16 states. It does not list the 8 principles, though it offers to. It does not say governments have agreed to use the principles, or that business and the community should apply them too.
- Q13 r1: The answer leaves out that intersectionality is about multiple forms of discrimination and disadvantage, and it omits the other identity markers such as gender identity, sexual orientation, class and social origin. It adds "disability" to the list although the page lists "impairment". The Disability Discrimination Act content is extra and not needed for this question.
- Q16 r1: The answer does not say the Strategy will also promote and realise human rights, and does not say business, the non-government sector and the community should also consider applying the principles.
- Q18 r1: The document gives Principle Seven as just "Equality of people" and Principle Five as "Equality of opportunity", so the answer is right that no explanation is given. It could have noted that page 4 says people with disability have the same rights as people without disability, which hints at equal standing. It also does not note that Principle Two is non-discrimination, or that the eight principles are meant to reflect human rights.
- Q21 r1: The answer does not say the reports are produced to improve accountability, nor that the reports go to governments for endorsement after consultation. It does not explain that the Outcomes Framework dashboard is prepared by a third party data specialist or that the Targeted Action Plans Report is coordinated by the Australian Government.
- Q22 r1: The answer leaves out that the consultations were designed and delivered with people with disability, were offered in different ways, and focused on reaching people who do not usually take part in public consultation. It also does not mention the Engagement Plan describing how people with disability will keep being involved.
- Q23 r1: The Foreword says the findings will further advance the on-going development of the Strategy as a blueprint for a more inclusive and just society; the answer conveys the main point but not the "more inclusive and just society" aim. Otherwise nothing important is missing.

## Cost

Assistant calls: $0.89 (grader costs are printed by grade_assistant.py).


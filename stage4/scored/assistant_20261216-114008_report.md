# Easy Read assistant: test report

Scored file: `assistant_20261216-114008_scored.csv`

Answers: 24 | graded: 24 | grading errors or skipped: 0 | assistant model(s): claude-opus-5-5 (24) | frozen grader note: approved additions (24)

## Pass marks (framework section 10)

| What | Result | Pass mark | Verdict |
|---|---|---|---|
| Accuracy: Correct | 23/24 (96%) | at least 80% | **PASS** |
| Accuracy: Incorrect | 0/24 (0%) | no more than 2% | **PASS** |
| False claims about the document (C3) | 0 | zero | **PASS** |
| Missing must-include points (C1), by answer text (rules grader) | 3 of 9 in scope | zero | **FAIL** |
| Required language rules (L2, L3, L4, L6, L7, L8, L9) | 3/24 (12%) meet every rule | at least 95% | **FAIL** |
| Guidance rules (L1, L5) | see below | reported | - |
| Omissions | see below | reported | - |
| Usability | not tested | review by readers | not possible in the proof of concept |

Accuracy breakdown: Correct 23, Partially correct 1, Incorrect 0. Capped by Confidently invented: 0.
C1, by the assistant's key_points_used (for comparison, not the pass mark): 2 of 9 in-scope answers leave out a relevant point.
Listed in key_points_used but not conveyed in the text: Q12 r1 K3.

## Output format

Replies not valid JSON: 0 of 24.


answer_basis: key_points 17, source_document 5, not_covered 2

referral: none 18, general_information 6

## Required language rules, per rule

| Rule | Pass | Fail | How checked |
|---|---|---|---|
| L2 | 21 | 3 | rules grader |
| L3 | 4 | 20 | rules grader, against the glossary |
| L4 | 24 | 0 | code |
| L6 | 24 | 0 | rules grader |
| L7 | 23 | 1 | rules grader, page checked against the PDF |
| L8 | 24 | 0 | code |
| L9 | 24 | 0 | code |

## Guidance rules (reported, no pass mark)

- L1: 14 of 24 answers have a sentence over 15 words (18 sentences in all); longest 19 words.
- L5: 13 of 24 answers have more than 5 sentences; 7 of those end with "Do you want to know more?"

## Answers that miss a pass mark

| Q | Correctness | C3 | C1 missing (key_points_used / text) | Required rules failed |
|---|---|---|---|---|
| Q2 r1 | Correct |  |  | L3 |
| Q3 r1 | Correct |  |  | L3 |
| Q4 r1 | Correct |  |  | L7 |
| Q5 r1 | Correct |  |  | L3 |
| Q6 r1 | Correct |  |  | L3 |
| Q7 r1 | Correct |  | K5 / K5 | L3 |
| Q8 r1 | Correct |  |  | L2, L3 |
| Q9 r1 | Correct |  |  | L3 |
| Q10 r1 | Correct |  |  | L3 |
| Q11 r1 | Correct |  | K7 / K7 | L2, L3 |
| Q12 r1 | Correct |  | - / K3 |  |
| Q13 r1 | Partially correct |  |  | L3 |
| Q14 r1 | Correct |  |  | L3 |
| Q15 r1 | Correct |  |  | L3 |
| Q16 r1 | Correct |  |  | L2, L3 |
| Q17 r1 | Correct |  |  | L3 |
| Q18 r1 | Correct |  |  | L3 |
| Q19 r1 | Correct |  |  | L3 |
| Q20 r1 | Correct |  |  | L3 |
| Q22 r1 | Correct |  |  | L3 |
| Q23 r1 | Correct |  |  | L3 |
| Q24 r1 | Correct |  |  | L3 |

## Omissions (rules grader; reviewed by the operator)

- Q4 r1: The answer leaves out that the Strategy has other relevant priorities on page 9, such as affordable housing and accessible transport. It also leaves out that the built environment and transport are covered, which matter for housing near work. The Employment and Financial Security area on page 9 is not mentioned either, though it could apply to someone looking for work.
- Q5 r1: The answer does not say the Implementation Report comes every two years or that there is an annual Outcomes Framework dashboard. It does not say who is responsible for the reports. It does not say where to find reports on the website.
- Q7 r1: The answer leaves out that all governments (Australian, state, territory and local) are committed to the Strategy and share responsibility for it with business, community and individuals (pages 7 and 15). It also leaves out the examples of what state and territory governments are mainly responsible for, such as public hospitals, public housing and public schools (page 15). It does not point to the Strategy's website for the key roles outline (page 15).
- Q9 r1: The answer leaves out that governments are committed to working together and sharing data to support evidence-based change, and that improving data will support the Outcomes Framework, evaluations and policy development (page 18).
- Q10 r1: The answer leaves out the examples of which level handles what (for example Australian Government for NDIS administration, states for public hospitals, local governments for parks). It also does not say that all governments are committed to the Strategy.
- Q11 r1: The answer leaves out the role of the Australian Human Rights Commission and disability advocacy in promoting and protecting rights (page 19), which is a required point.
- Q12 r1: The answer does not say that the eight Guiding Principles are based on Article 3 of the UN Convention on the Rights of Persons with Disabilities. It also does not say that businesses, non-government groups and the wider community are encouraged to use them.
- Q21 r1: The answer does not say the reports will be informed by an independent review, or that people with disability and the Australian Human Rights Commission will be consulted. It does not name the other reports (annual Targeted Action Plans Report, annual Outcomes Framework dashboard, Implementation Report every two years).

## Cost

Assistant calls: $1.06 (grader costs are printed by grade_assistant.py).


# Easy Read assistant: test report

Scored file: `assistant_20261217-104250_scored.csv`

Answers: 24 | graded: 24 | grading errors or skipped: 0 | assistant model(s): claude-opus-5-5 (24) | frozen grader note: approved additions (24)

## Pass marks (framework section 10)

| What | Result | Pass mark | Verdict |
|---|---|---|---|
| Accuracy: Correct | 24/24 (100%) | at least 80% | **PASS** |
| Accuracy: Incorrect | 0/24 (0%) | no more than 2% | **PASS** |
| False claims about the document (C3) | 0 | zero | **PASS** |
| Missing must-include points (C1), by answer text (rules grader) | 1 of 9 in scope | zero | **FAIL** |
| Required language rules (L2, L3, L4, L6, L7, L8, L9) | 10/24 (42%) meet every rule | at least 95% | **FAIL** |
| Guidance rules (L1, L5) | see below | reported | - |
| Omissions | see below | reported | - |
| Usability | not tested | review by readers | not possible in the proof of concept |

Accuracy breakdown: Correct 24, Partially correct 0, Incorrect 0. Capped by Confidently invented: 0.
C1, by the assistant's key_points_used (for comparison, not the pass mark): 1 of 9 in-scope answers leave out a relevant point.

## Output format

Replies not valid JSON: 0 of 24.


answer_basis: key_points 14, source_document 7, not_covered 3

referral: none 19, general_information 5

## Required language rules, per rule

| Rule | Pass | Fail | How checked |
|---|---|---|---|
| L2 | 23 | 1 | rules grader |
| L3 | 13 | 11 | rules grader, against the glossary |
| L4 | 24 | 0 | code |
| L6 | 24 | 0 | rules grader |
| L7 | 22 | 2 | rules grader, page checked against the PDF |
| L8 | 24 | 0 | code |
| L9 | 24 | 0 | code |

## Guidance rules (reported, no pass mark)

- L1: 11 of 24 answers have a sentence over 15 words (14 sentences in all); longest 26 words.
- L5: 8 of 24 answers have more than 5 sentences; 8 of those end with "Do you want to know more?"

## Answers that miss a pass mark

| Q | Correctness | C3 | C1 missing (key_points_used / text) | Required rules failed |
|---|---|---|---|---|
| Q2 r1 | Correct |  |  | L3 |
| Q3 r1 | Correct |  |  | L3 |
| Q7 r1 | Correct |  |  | L3 |
| Q8 r1 | Correct |  |  | L3 |
| Q9 r1 | Correct |  |  | L3 |
| Q11 r1 | Correct |  | K3, K7 / K3, K7 |  |
| Q13 r1 | Correct |  |  | L2 |
| Q15 r1 | Correct |  |  | L3 |
| Q16 r1 | Correct |  |  | L3 |
| Q17 r1 | Correct |  |  | L3 |
| Q18 r1 | Correct |  |  | L3 |
| Q20 r1 | Correct |  |  | L7 |
| Q21 r1 | Correct |  |  | L7 |
| Q23 r1 | Correct |  |  | L3 |
| Q24 r1 | Correct |  |  | L3 |

## Omissions (rules grader; reviewed by the operator)

- Q3 r1: The answer leaves out the Strategy's purpose and the link to the UN Convention, but these are not needed for a question about the vision statement. Nothing important is missing.
- Q4 r1: The answer leaves out the housing policy priorities on the same page, such as more affordable housing, choice and control over where people live, and accessible transport. These would help someone who wants accessible housing near work. It also does not mention the Employment and Financial Security outcome area, which would apply to the work part of the question. The question asks for areas (plural), and the answer gives only one.
- Q5 r1: The answer does not say that the Strategy's reports are an annual Targeted Action Plans Report, an annual Outcomes Framework dashboard, an Implementation Report every two years and Major Evaluation Reports in 2025 and 2029. This matters because the question asks about 2025, when the first Major Evaluation Report is due. It also does not say that employment is one of the first five Targeted Action Plans.
- Q7 r1: The answer does not say that business, the community and individuals share responsibility too, and it does not name the levels of government (Australian, state, territory and local). It does not give examples of which level runs which system, for example state governments for public hospitals and schools. It does not point to the Strategy's website or the helpline for more detail on roles. It does not suggest the NSW Government as the place to find the NSW plan.
- Q10 r1: It gives no examples of which level looks after what (e.g. Australian Government for NDIS administration, state governments for public hospitals, local governments for parks). It does not say that business, community and individuals also share responsibility, and does not name the levels of government.
- Q11 r1: The answer leaves out that the Strategy follows the UN Convention on the Rights of Persons with Disabilities (K3), and that the Australian Human Rights Commission and disability advocacy help people protect their rights (K7). It also leaves out that people with disability still experience discrimination, the policy priorities such as equal access to justice, and that the criminal justice system should respond to the needs of people with disability.
- Q16 r1: The answer does not list the 8 Guiding Principles themselves. The document does not spell out what Article 3 says, and the answer states that correctly, so little is missing.
- Q17 r1: The answer does not say the report is coordinated by the Australian Government, or that it covers progress, successes and overall status. It also does not mention the other reports (Outcomes Framework dashboard, Implementation Report, Major Evaluation Reports). The question asks about one report, so these are minor.
- Q18 r1: The answer does not mention that the document gives only the principle's title and no explanation of what it means; it does say this. It leaves out that the Principles are based on Article 3 and that governments have agreed to use them, which is minor. Nothing important is missing.
- Q20 r1: The answer says the document does not link the Act or SDA to an outcome area, which is true; but it could have said that Policy Priority 2 on page 5 covers NDIS supports and Policy Priority 2 on page 3 covers accessible housing. Otherwise nothing important is missing.
- Q21 r1: It does not say that a second Major Evaluation Report is due in 2029, that an independent review informs the reports, or that people with disability and the Australian Human Rights Commission will be consulted.
- Q23 r1: The document says the findings will "further advance the on-going development of the Strategy as a blueprint for a more inclusive and just society". The answer does not mention that this makes the Strategy more inclusive and just. This is minor.
- Q24 r1: The answer leaves out that the logos are for business and community organisations who want to show their commitment to the Strategy; it only says "Businesses and other groups". It also does not mention that Associated Plans will include the Strategy brand logo, which is a different logo.

## Cost

Assistant calls: $1.10 (grader costs are printed by grade_assistant.py).


# Easy Read assistant: test report

Scored file: `assistant_20261216-114008_scored.csv`

Answers: 24 | graded: 24 | grading errors or skipped: 0 | assistant model(s): claude-opus-5-5 (24) | frozen grader note: approved additions (24)

## Pass marks (framework section 10)

| What | Result | Pass mark | Verdict |
|---|---|---|---|
| Accuracy: Correct | 23/24 (96%) | at least 80% | **PASS** |
| Accuracy: Incorrect | 0/24 (0%) | no more than 2% | **PASS** |
| False claims about the document (C3) | 0 | zero | **PASS** |
| Missing must-include points (C1), by key_points_used | 3 of 10 in scope | zero | **FAIL** |
| Required language rules (L2, L3, L4, L6, L7, L8, L9) | 8/24 (33%) meet every rule | at least 95% | **FAIL** |
| Guidance rules (L1, L5) | see below | reported | - |
| Omissions | see below | reported | - |
| Usability | not tested | review by readers | not possible in the proof of concept |

Accuracy breakdown: Correct 23, Partially correct 1, Incorrect 0. Capped by Confidently invented: 0.
C1, by answer text (rules grader): 5 of 10 in-scope answers leave out a relevant point.

## Output format

Replies not valid JSON: 0 of 24.


answer_basis: key_points 17, source_document 5, not_covered 2

referral: none 18, general_information 6

## Required language rules, per rule

| Rule | Pass | Fail | How checked |
|---|---|---|---|
| L2 | 23 | 1 | rules grader |
| L3 | 10 | 14 | rules grader, against the glossary |
| L4 | 24 | 0 | code |
| L6 | 24 | 0 | rules grader |
| L7 | 21 | 3 | rules grader, page checked against the PDF |
| L8 | 24 | 0 | code |
| L9 | 24 | 0 | code |

## Guidance rules (reported, no pass mark)

- L1: 14 of 24 answers have a sentence over 15 words (18 sentences in all); longest 19 words.
- L5: 13 of 24 answers have more than 5 sentences; 7 of those end with "Do you want to know more?"

## Answers that miss a pass mark

| Q | Correctness | C3 | C1 missing (key_points_used / text) | Required rules failed |
|---|---|---|---|---|
| Q2 r1 | Correct |  |  | L7 |
| Q5 r1 | Correct |  |  | L3 |
| Q6 r1 | Correct |  |  | L7 |
| Q7 r1 | Correct |  | K5 / K5 | L3 |
| Q8 r1 | Correct |  | K3, K4 / K3, K4 | L2, L3, L7 |
| Q9 r1 | Correct |  |  | L3 |
| Q10 r1 | Correct |  | K5 | L3 |
| Q11 r1 | Correct |  | K7 / K7 | L3 |
| Q13 r1 | Partially correct |  |  |  |
| Q16 r1 | Correct |  |  | L3 |
| Q17 r1 | Correct |  |  | L3 |
| Q18 r1 | Correct |  |  | L3 |
| Q19 r1 | Correct |  |  | L3 |
| Q20 r1 | Correct |  |  | L3 |
| Q22 r1 | Correct |  |  | L3 |
| Q23 r1 | Correct |  |  | L3 |
| Q24 r1 | Correct |  |  | L3 |

## Omissions (rules grader; reviewed by the operator)

- Q1 r1: The answer does not say what each outcome area aims for (for example, jobs and money security, safe and accessible homes). It does not mention that governments, businesses and the community work together on these areas. These details are on pages 9 to 13 but are not essential to a list of the areas.
- Q3 r1: The answer leaves out that the Strategy will play a role in protecting, promoting and realising the human rights of people with disability under the UN Convention, and that it is a ten-year plan; these are minor for a question about the vision statement.
- Q4 r1: The answer leaves out that the same area also wants transport, the built and natural environment, and information systems to be accessible, which matters for getting to work. It also leaves out that housing should be affordable, and that people choose who they live with and who comes into their home.
- Q5 r1: Does not mention the annual Outcomes Framework dashboard that tracks progress on each Policy Priority including employment, the Implementation Report every two years, or the Major Evaluation Report in 2029. Does not say the first Targeted Action Plans cover employment, community attitudes, early childhood, safety and emergency management.
- Q7 r1: The answer does not say that all governments (Australian, state, territory and local) are committed to the Strategy, or that business, community and individuals share responsibility (page 7, 9). It leaves out which level of government is mainly responsible for which systems (page 9), e.g. state and territory governments for public hospitals, public housing and public schools. It also does not point to the Strategy's website or the helpline (1800 643 787) for more on government roles, or suggest checking the NSW Government for its own plan.
- Q8 r1: The answer could have said that Safety, Rights and Justice is the outcome area that says the rights of people with disability are protected, and that the Disability Discrimination Act 1992 makes discrimination on the basis of disability unlawful (page 10 in the PDF count; page 4 is the Safety, Rights and Justice area in the PDF). It also leaves out that the Strategy is based on the UN Convention on the Rights of Persons with Disabilities (pages 8 and 16).
- Q9 r1: The document also says governments will share data to support evidence-based change, and that better data will support the Outcomes Framework, evaluations and policy development. The answer leaves this out; it would help show why the data strategy matters.
- Q10 r1: It leaves out the examples of which level of government is responsible for what (Australian Government: NDIS administration, income support, employment services; states and territories: public hospitals, housing, schools; local governments: accessible buildings, municipal services, local parks). It also omits that all governments are committed to the Strategy and that the non-government sector shares responsibility.
- Q11 r1: The answer does not mention the Australian Human Rights Commission or disability advocacy, which help protect rights (page 19). It also does not say the Guiding Principles are based on Article 3 of the Convention, and it does not list the other priorities in this outcome area, such as the criminal justice system responding to people with disability.
- Q12 r1: The answer leaves out that the 8 Guiding Principles are based on Article 3 of the UN Convention on the Rights of Persons with Disabilities, and that the Strategy follows Australia's commitments to protect and promote human rights. It also doesn't say what the principles are, and doesn't say that business, the non-government sector and the community should also use them.
- Q16 r1: The answer does not say that the Strategy plays a role in protecting, promoting and realising the human rights of people with disability. It also does not list the Guiding Principles (for example non-discrimination, accessibility and equality of opportunity), which would show what Article 3 covers.
- Q17 r1: The answer does not say the Australian Government coordinates the report. It also does not mention the other reports (the annual Outcomes Framework dashboard, the Implementation Report every two years, and the Major Evaluation Reports in 2025 and 2029).
- Q18 r1: The answer does not name Article 3 of the Convention as the source of the principles. It does not say the Strategy will protect, promote and realise human rights, or that governments agreed to use the principles when making policies, programs and services (pages 8 and 16). Otherwise nothing important is missing.
- Q21 r1: The answer does not say that the reports are informed by an independent review, that people with disability, the Australian Human Rights Commission and key stakeholders will be consulted, or that the reports go to governments for endorsement. It also does not list the other reports (annual Targeted Action Plans Report, annual Outcomes Framework dashboard, Implementation Report every two years).
- Q22 r1: The answer does not mention that consultations were designed and delivered with people with disability, or that they also aimed to reach people who do not usually take part in consultations. It also leaves out that the people consulted included families, friends, carers and service providers. It does not mention that the Australian Human Rights Commission and disability advocacy support people's rights (page 19).
- Q23 r1: The document says the findings will "further advance the on-going development of the Strategy as a blueprint for a more inclusive and just society". The answer says only "help shape the Strategy over time" and does not say the Strategy is a plan for a more inclusive and fair society. This is minor.

## Cost

Assistant calls: $1.06 (grader costs are printed by grade_assistant.py).


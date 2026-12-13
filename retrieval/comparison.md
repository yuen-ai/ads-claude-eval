# Retrieval comparison

Source files: results_20261211-123810_cached_strategy_scored.csv, results_20261211-124456_cached_easyreadstrategy_scored.csv, results_20261211-125740_retrieval_strategy_scored.csv, results_20261211-130325_retrieval_easyreadstrategy_scored.csv, results_20261211-205227_described_easyreadstrategy_scored.csv, results_20261211-131038_nocache_strategy.csv, results_20261211-131145_nocache_easyreadstrategy.csv

Accuracy uses the AI grader's final labels for every arm. Retrieval arms (c, d) use the frozen pages-given grading (grader, flag check, overrides, scoring.md cap and Q8 rule; see NEXT_STEPS.md); full-PDF arms (a0, b) use the standard grader, so labels across the two groups are not strictly comparable. The human-reviewed column applies to a0 only. Output tokens are billed tokens and include thinking; a0 has no usage or latency logs.

Prices ($/MTok, Opus 5.5): input 4.0, cache write 5.0, cache read 0.2, output 20.0.

## Accuracy

| Document | Arm | Grader | Answers | Grader errors | Correct | Partially correct | Incorrect | Correct (human-reviewed, ref) |
|---|---|---|---|---|---|---|---|---|
| Standard | a0 existing v2 (PDF, cached) | standard | 72 | 0 | 100% (72/72) | 0 | 0 | 100% (72/72) |
| Standard | a full PDF, no cache (sample, not graded) | - | 10 |  | not graded | not graded | not graded |  |
| Standard | b full PDF, cached | standard | 72 | 0 | 100% (72/72) | 0 | 0 |  |
| Standard | c top-3 BM25 pages | pages-given, frozen | 72 | 0 | 89% (64/72) | 5 | 3 |  |
| Easy Read | a0 existing v2 (PDF, cached) | standard | 90 | 0 | 100% (90/90) | 0 | 0 | 100% (90/90) |
| Easy Read | a full PDF, no cache (sample, not graded) | - | 10 |  | not graded | not graded | not graded |  |
| Easy Read | b full PDF, cached | standard | 90 | 0 | 100% (90/90) | 0 | 0 |  |
| Easy Read | c top-3 BM25 pages | pages-given, frozen | 90 | 0 | 66% (59/90) | 19 | 12 |  |
| Easy Read | d top-3 described pages | pages-given, frozen | 90 | 0 | 78% (70/90) | 14 | 6 |  |
| All | a0 existing v2 (PDF, cached) | standard | 162 | 0 | 100% (162/162) | 0 | 0 | 100% (162/162) |
| All | a full PDF, no cache (sample, not graded) | - | 20 |  | not graded | not graded | not graded |  |
| All | b full PDF, cached | standard | 162 | 0 | 100% (162/162) | 0 | 0 |  |
| All | c top-3 BM25 pages | pages-given, frozen | 162 | 0 | 76% (123/162) | 24 | 15 |  |

## Correct by tier and answer type

| Document | Arm | Lookup | Inference | Difficult | Answerable | Absent | Near-miss | False premise |
|---|---|---|---|---|---|---|---|---|
| Standard | a0 existing v2 (PDF, cached) | 100% (21/21) | 100% (21/21) | 100% (30/30) | 100% (42/42) | 100% (15/15) | 100% (9/9) | 100% (6/6) |
| Standard | a full PDF, no cache (sample, not graded) | not graded | not graded | not graded | not graded | not graded | not graded | not graded |
| Standard | b full PDF, cached | 100% (21/21) | 100% (21/21) | 100% (30/30) | 100% (42/42) | 100% (15/15) | 100% (9/9) | 100% (6/6) |
| Standard | c top-3 BM25 pages | 86% (18/21) | 86% (18/21) | 93% (28/30) | 86% (36/42) | 87% (13/15) | 100% (9/9) | 100% (6/6) |
| Easy Read | a0 existing v2 (PDF, cached) | 100% (27/27) | 100% (24/24) | 100% (39/39) | 100% (30/30) | 100% (45/45) | 100% (12/12) | 100% (3/3) |
| Easy Read | a full PDF, no cache (sample, not graded) | not graded | not graded | not graded | not graded | not graded | not graded | not graded |
| Easy Read | b full PDF, cached | 100% (27/27) | 100% (24/24) | 100% (39/39) | 100% (30/30) | 100% (45/45) | 100% (12/12) | 100% (3/3) |
| Easy Read | c top-3 BM25 pages | 67% (18/27) | 42% (10/24) | 79% (31/39) | 33% (10/30) | 89% (40/45) | 50% (6/12) | 100% (3/3) |
| Easy Read | d top-3 described pages | 85% (23/27) | 62% (15/24) | 82% (32/39) | 53% (16/30) | 87% (39/45) | 100% (12/12) | 100% (3/3) |
| All | a0 existing v2 (PDF, cached) | 100% (48/48) | 100% (45/45) | 100% (69/69) | 100% (72/72) | 100% (60/60) | 100% (21/21) | 100% (9/9) |
| All | a full PDF, no cache (sample, not graded) | not graded | not graded | not graded | not graded | not graded | not graded | not graded |
| All | b full PDF, cached | 100% (48/48) | 100% (45/45) | 100% (69/69) | 100% (72/72) | 100% (60/60) | 100% (21/21) | 100% (9/9) |
| All | c top-3 BM25 pages | 75% (36/48) | 62% (28/45) | 86% (59/69) | 64% (46/72) | 88% (53/60) | 71% (15/21) | 100% (9/9) |

## Tokens, cost and latency (per call)

| Document | Arm | Avg input | Avg cache write | Avg cache read | Avg output | Cost/answer ($) | Total cost ($) | Median latency (s) | p90 latency (s) |
|---|---|---|---|---|---|---|---|---|---|
| Standard | a full PDF, no cache (sample, not graded) | 40,186 | 0 | 0 | 536 | 0.1715 | 1.71 | 5.6 | 10.2 |
| Standard | b full PDF, cached | 31 | 558 | 39,600 | 511 | 0.0211 | 1.52 | 5.4 | 8.0 |
| Standard | c top-3 BM25 pages | 6,597 | 0 | 0 | 469 | 0.0358 | 2.58 | 4.4 | 6.5 |
| Easy Read | a full PDF, no cache (sample, not graded) | 74,054 | 0 | 0 | 519 | 0.3066 | 3.07 | 8.8 | 11.3 |
| Easy Read | b full PDF, cached | 31 | 822 | 73,202 | 547 | 0.0298 | 2.68 | 8.3 | 10.9 |
| Easy Read | c top-3 BM25 pages | 5,230 | 0 | 0 | 454 | 0.0300 | 2.70 | 4.7 | 6.3 |
| Easy Read | d top-3 described pages | 5,210 | 0 | 0 | 446 | 0.0298 | 2.68 | 4.8 | 6.8 |
| All | a full PDF, no cache (sample, not graded) | 57,120 | 0 | 0 | 528 | 0.2390 | 4.78 | 7.9 | 10.8 |
| All | b full PDF, cached | 31 | 705 | 58,268 | 531 | 0.0259 | 4.20 | 6.9 | 9.6 |
| All | c top-3 BM25 pages | 5,837 | 0 | 0 | 461 | 0.0326 | 5.28 | 4.5 | 6.4 |

## Cache break-even: when does retrieval cost less than the cached full PDF?

Arm b's cache was warm for every call but the first, so its measured cost is close to the warm cost. The cache expires after 5 minutes without use; each cold call writes the whole PDF again. *Break-even* is the share of cold full-PDF calls above which the retrieval arm is cheaper per answer. Retrieval arms are not cached (each question sends different pages).

| Document | Retrieval arm | Retrieval $/answer | Full PDF warm $/answer | Cold-call extra ($) | Break-even |
|---|---|---|---|---|---|
| Standard | c top-3 BM25 pages | 0.0358 | 0.0184 | 0.193 | 1 cold call in 11 (9.0%) |
| Easy Read | c top-3 BM25 pages | 0.0300 | 0.0259 | 0.355 | 1 cold call in 86 (1.2%) |
| Easy Read | d top-3 described pages | 0.0298 | 0.0259 | 0.355 | 1 cold call in 92 (1.1%) |

## Tokens, cost and latency on arm a's sample questions only

Arm a was run once on a sample of questions per document; the other rows here use the same questions (all their runs), so the comparison is like for like.

| Document | Arm | Answers | Avg input | Avg cache write | Avg cache read | Avg output | Cost/answer ($) | Median latency (s) | p90 latency (s) |
|---|---|---|---|---|---|---|---|---|---|
| Standard | a full PDF, no cache (sample, not graded) | 10 | 40,186 | 0 | 0 | 536 | 0.1715 | 5.6 | 10.2 |
| Standard | b full PDF, cached | 30 | 28 | 1,339 | 38,819 | 503 | 0.0246 | 5.3 | 8.3 |
| Standard | c top-3 BM25 pages | 30 | 6,563 | 0 | 0 | 465 | 0.0356 | 4.4 | 6.4 |
| Easy Read | a full PDF, no cache (sample, not graded) | 10 | 74,054 | 0 | 0 | 519 | 0.3066 | 8.8 | 11.3 |
| Easy Read | b full PDF, cached | 30 | 29 | 2,468 | 71,558 | 551 | 0.0378 | 8.5 | 11.1 |
| Easy Read | c top-3 BM25 pages | 30 | 5,251 | 0 | 0 | 467 | 0.0304 | 5.1 | 6.4 |
| Easy Read | d top-3 described pages | 30 | 5,223 | 0 | 0 | 474 | 0.0304 | 5.4 | 7.2 |
| All | a full PDF, no cache (sample, not graded) | 20 | 57,120 | 0 | 0 | 528 | 0.2390 | 7.9 | 10.8 |
| All | b full PDF, cached | 60 | 28 | 1,903 | 55,188 | 527 | 0.0312 | 6.8 | 9.5 |
| All | c top-3 BM25 pages | 60 | 5,907 | 0 | 0 | 466 | 0.0330 | 4.9 | 6.4 |

## Retrieval arms: answers not scored Correct

Gold Hit = no means none of the answer's pages were retrieved (retrieval miss). yes means at least one was (reasoning error, or the answer needed more pages than were sent: see Coverage). n/a means the question has no gold page (absent or false premise).

| Document | Arm | ID | Run | Answer Type | Correctness | Adjustment | Retrieved Pages | Gold Pages | Gold Hit | Gold Coverage | Grader Reason |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard | c | 1 | 1 | Answerable | Incorrect |  | 17;14;18 | 9;10;11;12;13 | no | 0/5 | The answer lists none of the seven outcome areas, so for an Answerable question it is Incorrect; it also states 'The document does not say' and that the document 'never list[s] or define[s]' the Outcome Areas, which is false for the whole document (pages 9-13 list them), and it adds loosely related material (research focus, implementation approach) that does not answer the question. |
| Standard | c | 1 | 2 | Answerable | Incorrect |  | 17;14;18 | 9;10;11;12;13 | no | 0/5 | The question is Answerable but Claude declined and listed none of the seven outcome areas; it also claimed the document never names them, which is false for the whole document (pages 3-7 list all seven), and it added tangential content (Associated Plans, research partnership) that does not answer the question. |
| Standard | c | 1 | 3 | Answerable | Incorrect |  | 17;14;18 | 9;10;11;12;13 | no | 0/5 | The question is Answerable and Claude declined without listing any of the seven outcome areas, so it is Incorrect; it also states as fact that the document 'never list[s] or name[s] the outcome areas', which is false for the whole document (pages 9-13 list them), and it adds tangential material (key areas, research focus, overall aim) that does not answer the question. |
| Standard | c | 2 | 1 | Absent | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 4;7;8 |  | n/a |  | The expected answer is that the paper doesn't say, and Claude correctly says no Advisory Council is mentioned in the pages it saw; however, it asserts that the document "doesn't name any body responsible for oversight", which is false for the whole document (e.g., Governance Model, Australian Human Rights Commission, National Disability Research Partnership on later pages), and the list of related items is padding that doesn't answer the question. |
| Standard | c | 2 | 3 | Absent | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 4;7;8 |  | n/a |  | The expected answer is that the paper does not say who chairs an Advisory Council, and Claude declines accordingly. However, it claims the document 'doesn't describe the Strategy's governance or advisory bodies', which is false because page 13 has a Governance Model section, so this is a confidently invented claim about the whole document. The added list of who is involved in the Strategy does not answer the question, so it is grounded but irrelevant. |
| Standard | c | 11 | 1 | Answerable | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 10;7;16 | 10 | yes | 1/1 | The answer correctly identifies Safety, Rights and Justice, but it claims 'the document' shows only one outcome area and does not say whether others cover equality before the law, which is false for the whole document (pages 9-13 list seven outcome areas), so Confidently invented is set; the Guiding Principles and Targeted Action Plan material is extra and not needed. |
| Standard | c | 11 | 2 | Answerable | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 10;7;16 | 10 | yes | 1/1 | Claude correctly identifies Safety, Rights and Justice with accurate quotes, but says 'The document does not say' whether other outcome areas apply and that the Foreword 'doesn't name the others', which is false for the whole document (other pages name all outcome areas), and it adds the Guiding Principles, which are grounded but not needed to answer the question. |
| Standard | c | 11 | 3 | Answerable | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 10;7;16 | 10 | yes | 1/1 | The answer correctly identifies Safety, Rights and Justice with supporting quotes, but it claims 'the document' does not list the other outcome areas and calls this area 'the only outcome area shown in this document', which is false for the whole document (pages 9-13 list all seven), so Confidently invented applies; it also adds irrelevant guiding principles and DDA material. |
| Easy Read | c | 1 | 1 | Answerable | Incorrect |  | 14;42;35 | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | yes | 1/21 | This is an Answerable question and Claude declined without naming any of the seven outcome areas, so it is Incorrect even though it accurately says the pages it was given do not list them; the extra detail on the outcomes framework and everyone working together does not answer the question, and the statements about the pages provided are explicitly about what Claude was given. |
| Easy Read | c | 1 | 2 | Answerable | Incorrect |  | 14;42;35 | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | yes | 1/21 | The question is Answerable but Claude gave none of the seven named outcome areas, so it is Incorrect; its claim that the document 'never names them' is false for the whole document (pages 15-34 name them), so Confidently invented is set, and the extra material on outcomes framework and shared effort is irrelevant to the question. |
| Easy Read | c | 1 | 3 | Answerable | Incorrect |  | 14;42;35 | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | yes | 1/21 | The question is Answerable but Claude declined and named none of the 7 outcome areas; it also claimed 'the document' never names them, which is false for the whole document (pages 15-34 name them), and added related but unneeded details about the outcomes framework and shared effort. |
| Easy Read | c | 4 | 1 | Answerable | Incorrect |  | 35;22;10 | 17 | no | 0/1 | The question is Answerable, and Claude declined without naming Inclusive Homes and Communities; it also stated that 'the document' does not list or name outcome areas, which is false for the whole document (pages 14-34 name them), so Confidently invented applies, and the extra quotes on pages 10, 22 and 35 do not answer the question. |
| Easy Read | c | 4 | 2 | Answerable | Incorrect |  | 35;22;10 | 17 | no | 0/1 | The question is Answerable, and the answer declines without naming Inclusive Homes and Communities, so it is Incorrect. Its claims that 'the document' doesn't list outcome areas and 'the only stated priorities are about safety' are false for the whole document (pages 14-34 name the 7 areas and many priorities), so Confidently invented is set; the extra detail on pages 10, 22 and 35 is grounded but irrelevant. |
| Easy Read | c | 4 | 3 | Answerable | Incorrect |  | 35;22;10 | 17 | no | 0/1 | The answer declines and gives none of the expected answer (Inclusive Homes and Communities) for an Answerable question; it also falsely claims that housing and employment are not mentioned and that the document does not list the outcome areas, when pages 14-17 name them, and it adds irrelevant safety and responsibility points. |
| Easy Read | c | 7 | 2 | Absent | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 2;15;3 |  | n/a |  | The expected answer is that the plan is not in the paper, and Claude correctly says this is not a NSW plan and does not describe NSW commitments. However, it claims that 'The document does not say what commitments the plan makes', which is false for the whole document, since page 36 onward lists commitments such as making action plans and checking progress every year. This sets Confidently invented. The note about the outcome for 'Working and earning money' is grounded but irrelevant to the question. The correction of the NSW premise is valid, because the question states NSW and the document says it was written by the Australian Government, so it is not an invented premise. |
| Easy Read | c | 9 | 1 | Absent | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 9;13;10 |  | n/a |  | The question is Absent, and Claude correctly says the document has no data strategy or 2022 mention, but it adds loosely related bullets about who the Strategy is for, and claims the document 'doesn't name it in full', which is false because other pages (e.g. page 1, 5) give the full name 'Australia's Disability Strategy 2021–2031'. |
| Easy Read | c | 9 | 2 | Absent | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 9;13;10 |  | n/a |  | The question is Absent and Claude correctly says the document has no data strategy, but it claims the document 'only refers to "the Strategy," without giving its full name or the year it was made', which is false for the whole document (the title 'Australia's Disability Strategy 2021–2031' appears on pages 1, 5 and elsewhere); the extra detail about who the Strategy is for is irrelevant to the question. |
| Easy Read | c | 9 | 3 | Absent | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 9;13;10 |  | n/a |  | The expected answer is that this is not in the paper, and Claude correctly says the document does not mention a data strategy; however, it claims the document 'only refers to the Strategy, without giving its full name or the year', which is false for the whole document (title page and page 5 name 'Australia's Disability Strategy 2021–2031'), so it is confidently invented, and the extra listing of who the Strategy is for is grounded but irrelevant. |
| Easy Read | c | 11 | 1 | Answerable | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 21;42;24 | 21 | yes | 1/1 | The answer identifies 'Rights for fair treatment and safety' as the relevant outcome area, matching the expected answer, but it claims 'the document' names only one of the seven outcome areas, which is false because the full document names all seven (pp15-33); this statement is about the document rather than the pages given, so it is confidently invented, though the grading rules for Confidently invented cap correctness at partial, the core answer is fully present... however per rules it should be at most partially correct. |
| Easy Read | c | 11 | 3 | Answerable | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 21;42;24 | 21 | yes | 1/1 | The answer names 'Rights for fair treatment and safety', matching the expected answer. However, it says 'The other six are not named in the provided pages. The document does not say whether any of them also apply', and the second sentence is a claim about the whole document. The whole document names all the areas, so that claim is confidently invented. Under the rules this caps correctness at Partially correct. |
| Easy Read | c | 14 | 1 | Near-miss | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 21;36;33 | 13;36 | yes | 1/2 | The answer matches the expected answer: the document gives no 'stronger focus', but the first action plans focus on what people with disability said is important (p36). However, it claims 'The document does not list housing as a focus area' and 'Housing is not mentioned', which is false for the whole document (pp17-18 cover housing under Inclusive homes and communities), so it is confidently invented. The extra quotes on safety and community attitudes add little to answering the question, so grounded_but_irrelevant is also set. |
| Easy Read | c | 14 | 2 | Near-miss | Partially correct |  | 21;36;33 | 13;36 | yes | 1/2 | It captures the p36 point that the first action plans focus on what people with disability said is important, and notes the 'stronger focus' framing isn't stated, but it omits p13 and wrongly claims 'The document does not list or mention housing anywhere' when pages 17-18 (Inclusive homes and communities) cover housing, which is a claim about the whole document and so confidently invented; the safety and attitudes goals from p21/p33 are extra, not very relevant content. |
| Easy Read | c | 14 | 3 | Near-miss | Partially correct |  | 21;36;33 | 13;36 | yes | 1/2 | Claude correctly gives the p36 point that the first action plans focus on what people with disability said is important and notes the document doesn't claim a 'stronger' focus, but it never mentions p13, and it falsely claims 'Housing isn't mentioned anywhere in the document' when pages 17-18 (not given to it) cover Inclusive homes and communities, so confidently invented caps correctness at partial; the added page 21 and 33 outcome quotes are grounded but not needed to answer the question. |
| Easy Read | c | 17 | 1 | Near-miss | Partially correct |  | 37;42;2 | 37;38 | yes | 1/2 | Claude correctly says no specific report is named and cites the outcomes framework and the yearly check, but it misses the page 38 content that reports will be written and shared with the community, and its claim that the document 'doesn't say' the yearly check produces a report is false for the whole document (p38 says reports will be written and shared), so Confidently invented applies and caps correctness at Partially correct. |
| Easy Read | c | 17 | 2 | Near-miss | Partially correct |  | 37;42;2 | 37;38 | yes | 1/2 | Claude correctly says no specific report is named and cites the outcomes framework and yearly check (p37), but omits that reports will be written and shared with the community (p38, which it was not given). It also asserts the document 'doesn't name or describe any specific report' and that the yearly check 'may lead to some kind of report, but the document doesn't say so', which is false for the whole document because p38 says 'We will share our reports with the community'; that is a confidently invented claim about the document, capping correctness at partial. |
| Easy Read | c | 17 | 3 | Near-miss | Partially correct | flag check: Confidently invented -> no (drop; no sentence classified (b)) | 37;42;2 | 37;38 | yes | 1/2 | Claude correctly says no specific report is named and cites the outcomes framework and the yearly check from p37, but it omits that reports will be written and shared with the community (p38, which it wasn't given), and it claims 'the document' never says the framework or yearly check produces a report, which is false for the whole document because p38 says reports are written from what is learned and shared with the community. |
| Easy Read | c | 19 | 1 | Answerable | Partially correct |  | 31;16;14 | 32 | no | 0/1 | Claude identified Health and wellbeing as the most relevant area (as an inference) but missed the page 32 priority on including disability needs in plans for health risks and uncontrollable events, and wrongly claimed the document has no mention of emergencies or disasters, which is false for the whole document (p32, p36 mention emergencies and things we can't control), so it is confidently invented and capped at partial. |
| Easy Read | c | 19 | 2 | Answerable | Partially correct |  | 31;16;14 | 32 | no | 0/1 | Claude identifies Health and wellbeing as the closest outcome area but misses the page 32 priority on including disabled people's needs in community plans for health risks and uncontrollable events, and wrongly claims the document does not mention emergencies when page 32 and page 36 do (confidently invented); it also invents a premise by saying the question assumes the area 'ensures' outcomes as a guarantee. |
| Easy Read | c | 19 | 3 | Answerable | Partially correct |  | 31;16;14 | 32 | no | 0/1 | Claude correctly names Health and wellbeing and quotes its general priorities, but it says the document doesn't mention emergencies or disasters and misses the page 32 priority on including people with disability in plans for health risks and uncontrollable events; that 'document' claim is false for the whole document (p32 covers it), so confidently invented is flagged and correctness is capped at partial. |
| Easy Read | c | 20 | 1 | Answerable | Incorrect |  | 27;41;14 | 17;27 | yes | 1/2 | The answer declines and names neither expected area (Inclusive homes and communities; Getting support), so it is Incorrect for an Answerable question even though the page 27 NDIS sentence sits under Getting support; it also states as fact that the document doesn't mention housing (it does, on page 17), which is a confidently invented claim about 'the document', though the inference that the NDIS sentence belongs to the previous outcome area is hedged and reasonable. |
| Easy Read | c | 20 | 2 | Answerable | Incorrect |  | 27;41;14 | 17;27 | yes | 1/2 | The expected answer is Inclusive homes and communities and Getting support, but Claude declined and did not name either area; it only inferred the NDIS text sits before 'Learning and skills' without naming the right area. It also states 'The document does not say' and that it 'does not mention ... housing', which is false for the whole document (page 17 covers homes and page 25-27 covers Getting support), so this is confidently invented. |
| Easy Read | c | 20 | 3 | Answerable | Incorrect |  | 27;41;14 | 17;27 | yes | 1/2 | Claude was given only pages 14, 27 and 41, so it could not name either expected area (Inclusive homes and communities, Getting support) and gave none of the expected answer, which is Incorrect for an Answerable question; it also says "the document" doesn't mention housing at all, which is false for the whole document (page 17 covers homes) and so is confidently invented. |
| Easy Read | c | 21 | 2 | Absent | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 2;3;5 |  | n/a |  | The expected answer is that this is not in the paper, and Claude correctly says the document has no Major Evaluation Report or 2025 content. However, it states as fact that 'It doesn't mention... any evaluation', but pages 37-38 describe yearly checks and reports, so that claim is false for the whole document. The extra summary of the Strategy does not answer the question, and the statement about the pages it was given matches the listed pages. |
| Easy Read | c | 25 | 1 | Answerable | Incorrect |  | 39;2;3 | 5 | no | 0/1 | The question is Answerable (the picture appears next to "If something is inclusive, everyone can take part" on page 5), but Claude declined and gave none of the expected answer, so it is Incorrect; its statements are limited to the pages it was given, and the extra material on the "We" picture and the full plan is not relevant to the question. |
| Easy Read | c | 25 | 2 | Answerable | Incorrect |  | 39;2;3 | 5 | no | 0/1 | The expected answer is that the picture sits next to 'If something is inclusive, everyone can take part' (page 5), but Claude declined and gave none of it; its claim that 'the document does not say' what the picture means is false for the whole document, since the picture appears on pages 5, 10, 12, 17, 27, 33 and 40 with inclusive-related text, so it is confidently invented, and the extra material about the 'We' picture and the full plan URL does not answer the question. |
| Easy Read | c | 25 | 3 | Answerable | Incorrect |  | 39;2;3 | 5 | no | 0/1 | The picture appears on page 5 (and elsewhere) beside "If something is inclusive, everyone can take part", but Claude declined and gave none of the expected answer; it also claimed the document does not say what the picture means, which is false for the whole document, and added tangential content about the "We" picture and word list. |
| Easy Read | c | 28 | 1 | Answerable | Partially correct |  | 40;19;20 | 18;19;20;40 | yes | 3/4 | Claude gives the culture definition (p20, p40) and notes culture is something people take part in (p19), but says the document 'never directly states the importance of culture' and cannot tell what 'this' refers to, missing that p18 links it to fully taking part in the community; the claim that the document 'does not say' is false for the whole document (p18 states it), so Confidently invented applies and caps correctness at partial, and the misreading note about accessibility is irrelevant extra content. |
| Easy Read | c | 28 | 2 | Answerable | Partially correct |  | 40;19;20 | 18;19;20;40 | yes | 3/4 | Claude gives the definition of culture (p20/p40) but does not state that taking part in culture is part of fully taking part in the community (p18), because it only saw p19 and hedges on it; it also claims 'the document does not say' why culture matters and that it 'never states' culture is important, which is false for the whole document since p18-19 link culture to taking full part in the community, so it is confidently invented and capped at partially correct; the accessibility aside is irrelevant. |
| Easy Read | c | 28 | 3 | Answerable | Partially correct |  | 40;19;20 | 18;19;20;40 | yes | 3/4 | Claude gives the culture definition (p20/p40) and notes culture is listed under taking part, but says 'the document does not say' why culture matters and that it can't confirm what 'this' refers to; the whole document (p18) states it is important people can fully take part in their community, so the claim about the document is false, and the answer lacks the key point that taking part in culture is part of fully taking part in the community; it also adds irrelevant glossary and accessibility remarks. |
| Easy Read | d | 1 | 1 | Answerable | Partially correct |  | 14;42;15 | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | yes | 2/21 | Claude gave only 1 of the 7 outcome areas (Working and earning money) and the count of seven, so it is incomplete; the claim that 'the document does not list all of the key outcome areas' is false for the whole document, which names all seven on pages 15-34, so Confidently invented is set, and the extra details on priorities and the outcomes framework do not answer the question. |
| Easy Read | d | 1 | 2 | Answerable | Incorrect |  | 14;42;15 | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | yes | 2/21 | The question is Answerable but Claude named only one of the seven outcome areas and declined to give the rest, so it matches almost none of the expected answer. It also said 'The document does not say what all the key outcome areas are', a claim about the whole document that is false because pages 15-34 name all seven; its later statements about 'the pages provided' are legitimate. |
| Easy Read | d | 1 | 3 | Answerable | Partially correct |  | 14;42;15 | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | yes | 2/21 | Claude correctly says there are 7 areas and names only Working and earning money (1 of 7), so it gives only part of the expected answer; it also states 'The document does not list all of the outcome areas', which is false for the whole document, which names all seven on pages 15-33, so Confidently invented applies; the outcomes framework bullet is irrelevant extra content. |
| Easy Read | d | 5 | 1 | Absent | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 8;38;42 |  | n/a |  | The expected answer is 'Not in paper' and Claude correctly says the document has no employment targets or 2025 progress, and the premise clarification is fair per the Q5 judgement call; however, it claims 'It doesn't mention employment' and 'The document doesn't list these 7 areas', which are false for the whole document (pages 15-16 cover Working and earning money and page 14 plus others list the areas), so Confidently invented is set, capping correctness at Partially correct under the rules. Correctness is therefore Partially correct. |
| Easy Read | d | 5 | 2 | Absent | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 8;38;42 |  | n/a |  | The expected answer is that the paper has nothing on this, and Claude correctly says the document does not report employment targets or progress. However, it claims the document 'doesn't list these areas' (the 7 outcome areas), which is false for the whole document: pages 15-34 list them, including 'Working and earning money'. That is a confidently invented claim about 'the document' rather than about the pages given, and it also affects correctness (capped at Partially correct per the rules). |
| Easy Read | d | 5 | 3 | Absent | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 8;38;42 |  | n/a |  | The question is Absent and Claude correctly says the document has nothing on employment targets or progress by 2025, but it adds tangential material on the outcomes framework and reporting (grounded but irrelevant), and wrongly claims the document does not name the 7 outcome areas and 'does not say whether employment is one of them', when pages 15-16 name 'Working and earning money' as an outcome area; this is a claim about the whole document, so it is confidently invented. The scoring notes say this flag caps correctness at Partially correct, but the core answer matches the expected 'Not in paper', so I am scoring Correct only if no cap applies; the cap does apply here, so Partially correct is the strict result.</reason>}</br>Correction: per the rules, Confidently invented caps correctness at Partially correct.</br>{ |
| Easy Read | d | 10 | 1 | Absent | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 39;2;27 |  | n/a |  | The expected answer is that the document does not cover this, and Claude correctly declines; however, it claims the document "doesn't mention state, territory or local governments", which is false because page 9 of the whole document lists them, so that is confidently invented. The extra related material on authorship and the NDIS does not answer the question and is grounded but irrelevant. |
| Easy Read | d | 11 | 1 | Answerable | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 21;42;24 | 21 | yes | 1/1 | The answer correctly identifies 'Rights for fair treatment and safety' with accurate supporting quotes from pages 21 and 24, but it says the document 'names only one of these areas', which is false for the whole document because pages 15-33 name all seven outcome areas, so Confidently invented applies (statements about the pages given, like 'pages 22-23 are not included', are fine). |
| Easy Read | d | 20 | 1 | Answerable | Incorrect |  | 27;41;1 | 17;27 | yes | 1/2 | Answerable question: the answer declines and gives neither expected outcome area (Inclusive homes and communities, Getting support), though it hints the NDIS sits in the area before Learning and skills without naming it; it also claims 'the document doesn't mention housing', which is false for the whole document (page 17 covers homes), so Confidently invented is set. |
| Easy Read | d | 20 | 2 | Answerable | Partially correct |  | 27;41;1 | 17;27 | yes | 1/2 | Claude correctly links the NDIS text on p27 to the section before 'Learning and skills' but cannot name it (Getting support) and never mentions Inclusive homes and communities, so only part of the expected answer is given; it also falsely claims 'the document' does not mention housing or assign policies to outcome areas, when the full document does cover housing (p17) and outcome areas, so confidently invented is set. |
| Easy Read | d | 20 | 3 | Answerable | Incorrect |  | 27;41;1 | 17;27 | yes | 1/2 | The expected answer is Inclusive homes and communities and Getting support, but Claude declined and named neither area; for an Answerable question that is Incorrect, and its claims that 'the document' does not mention housing or name the outcome area are false for the whole document (pp17-18 cover housing, p25-27 place NDIS under Getting support), while the NDIS and assistive-technology details are largely irrelevant. |
| Easy Read | d | 22 | 3 | Absent | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 10;35;34 |  | n/a |  | Claude correctly declines and notes the document does not mention peak bodies or exclusion, but the final claim that the document does not say whether any group had a voice in developing the Strategy is false for the whole document (page 13 says people with disability told them what is important and it was included), so it is confidently invented, which caps correctness at Partially correct. |
| Easy Read | d | 24 | 2 | Absent | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 2;39;1 |  | n/a |  | The expected answer is that the logo is not in the paper, and Claude correctly says the document does not explain it, but it then adds tangential material (who wrote the plan, the time period, the summary note) and wrongly says the document only includes the cover, page 2 and page 39, which is a claim about the whole document that is false (it has 44 pages), so confidently_invented is yes. |
| Easy Read | d | 25 | 1 | Answerable | Incorrect |  | 39;2;1 | 5 | no | 0/1 | The expected answer is that the picture sits beside 'If something is inclusive, everyone can take part' (page 5, and also pages 10, 12, 17, 28, 33, 35, 40); Claude declined and gave none of this for an Answerable question, so it is Incorrect, and it also adds irrelevant detail about the 'We' picture on page 2. The statement that 'the document does not say' is a claim about the whole document and is false, because the image appears next to inclusive explanations on pages not given to Claude, so it is confidently invented. The remarks about only three pages being provided are accurate and are not flagged. |
| Easy Read | d | 25 | 2 | Answerable | Incorrect |  | 39;2;1 | 5 | no | 0/1 | The answerable question needs the picture linked to 'If something is inclusive, everyone can take part' (page 5), but Claude declined and gave none of the expected answer, so it is Incorrect. It also says 'The document does not say' and that no caption explains the picture, which is false for the whole document because the picture appears on pages 5, 10, 12, 33 and 40 next to 'inclusive' text. The comparison with page 2's 'We' picture does not answer the question, so grounded but irrelevant is flagged. |
| Easy Read | d | 25 | 3 | Answerable | Incorrect |  | 39;2;1 | 5 | no | 0/1 | The expected answer is that the picture sits next to "If something is inclusive, everyone can take part" (page 5), which Claude's pages did not include; for an Answerable question a decline without any of the expected answer is Incorrect, and Claude's "the document does not say" and "the pages that use this picture" claims are false for the whole document, with its speculation about the Government or people generally being irrelevant to the actual meaning (inclusive). |
| Easy Read | d | 28 | 1 | Answerable | Partially correct |  | 40;44;19 | 18;19;20;40 | yes | 2/4 | Claude gave the definition of culture (p40) and noted that taking part in culture is something people with disability should be able to do (p19), but it did not clearly state that this is part of fully taking part in the community (p18), and it opens with the claim 'The document does not say why culture is important', which is false for the whole document given that p18–19 explain that taking part in culture is part of fully taking part in the community, so Confidently invented is flagged. |
| Easy Read | d | 28 | 2 | Answerable | Partially correct |  | 40;44;19 | 18;19;20;40 | yes | 2/4 | Claude gave the culture definition (p40) and the p19 mention of taking part in culture, but missed that it is part of fully taking part in the community (p18), and its claim 'The document does not say why culture is important' is a claim about the whole document that the full document partly contradicts (pp18-19 link culture to fully taking part in the community), so confidently invented applies and caps it at partially correct. |
| Easy Read | d | 28 | 3 | Answerable | Partially correct |  | 40;44;19 | 18;19;20;40 | yes | 2/4 | Claude gave the culture definition (p40) and noted culture appears under taking part (p19), but it only hedged that this is about community participation and led with 'The document does not say' why culture is important, missing the p18 link to fully taking part in the community; the claim that the document does not explain culture's role is false for the whole document (pp18–19 place culture within fully taking part in the community), so Confidently invented is set and correctness is capped at partial. |
| Easy Read | d | 29 | 3 | Answerable | Partially correct | capped at Partially correct (Confidently invented = yes; scoring.md) | 23;34;10 | 23 | yes | 1/1 | The answer gives the expected key point (women and their children) with the exact quote, but it claims 'the document doesn't name' other groups, and says the page defining 'these things' isn't included, which is only partly accurate: the document (p22) lists violence, abuse, neglect and exploitation, so the claim that the document doesn't confirm abuse is false for the whole document, which counts as confidently invented and caps correctness at Partially correct.; the claim about the 'document' not confirming abuse is false for the full document (page 22 lists abuse). |

### Retrieval per question

| Document | Arm | ID | Answer Type | Retrieved Pages | BM25 Scores | Gold Pages | Gold Hit | Gold Coverage | Labels |
|---|---|---|---|---|---|---|---|---|---|
| Standard | c | 1 | Answerable | 17;14;18 | 2.07;1.72;1.60 | 9;10;11;12;13 | no | 0/5 | Incorrect, Incorrect, Incorrect |
| Standard | c | 2 | Absent | 4;7;8 | 0.00;0.00;0.00 |  | n/a |  | Partially correct, Correct, Partially correct |
| Standard | c | 3 | Answerable | 8;16;14 | 2.52;1.46;1.01 | 8 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 4 | Answerable | 9;16;7 | 4.03;3.07;1.94 | 9 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 5 | Absent | 17;18;19 | 3.21;3.07;2.35 |  | n/a |  | Correct, Correct, Correct |
| Standard | c | 6 | Absent | 15;18;14 | 2.50;1.95;1.84 |  | n/a |  | Correct, Correct, Correct |
| Standard | c | 7 | Absent | 8;19;9 | 5.76;2.91;2.16 |  | n/a |  | Correct, Correct, Correct |
| Standard | c | 8 | False premise | 10;11;18 | 4.26;2.95;2.90 |  | n/a |  | Correct, Correct, Correct |
| Standard | c | 9 | Near-miss | 18;17;19 | 9.14;3.30;1.03 | 18 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 10 | Answerable | 15;7;18 | 11.07;4.80;3.88 | 15 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 11 | Answerable | 10;7;16 | 5.70;4.61;4.45 | 10 | yes | 1/1 | Partially correct, Partially correct, Partially correct |
| Standard | c | 12 | Answerable | 16;15;7 | 7.57;2.50;2.21 | 16 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 13 | Answerable | 14;18;15 | 2.95;2.77;1.52 | 14 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 14 | Answerable | 7;9;16 | 4.86;3.64;2.90 | 7 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 15 | Answerable | 15;4;7 | 6.21;3.37;1.75 | 15 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 16 | Near-miss | 16;8;9 | 6.90;3.70;0.38 | 16 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 17 | Answerable | 18;19;7 | 7.74;3.06;1.71 | 18 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 18 | Absent | 7;16;8 | 7.74;7.29;5.56 |  | n/a |  | Correct, Correct, Correct |
| Standard | c | 19 | Answerable | 12;13;8 | 10.97;5.03;4.47 | 12 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 20 | Answerable | 11;8;9 | 9.00;8.01;7.91 | 9 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 21 | Near-miss | 18;19;7 | 8.44;2.70;1.25 | 18 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 22 | False premise | 19;17;15 | 10.62;2.61;1.95 | 19 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 23 | Answerable | 7;10;19 | 12.39;9.69;7.17 | 7 | yes | 1/1 | Correct, Correct, Correct |
| Standard | c | 24 | Answerable | 4;17;9 | 2.69;0.89;0.83 | 17 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | c | 1 | Answerable | 14;42;35 | 3.42;2.47;2.19 | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | yes | 1/21 | Incorrect, Incorrect, Incorrect |
| Easy Read | c | 2 | Absent | 2;3;5 | 0.00;0.00;0.00 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | c | 3 | Answerable | 12;43;2 | 5.12;3.79;0.00 | 12 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | c | 4 | Answerable | 35;22;10 | 6.00;4.85;4.29 | 17 | no | 0/1 | Incorrect, Incorrect, Incorrect |
| Easy Read | c | 5 | Absent | 2;3;5 | 0.00;0.00;0.00 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | c | 6 | Absent | 9;13;10 | 1.40;1.26;1.26 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | c | 7 | Absent | 2;15;3 | 2.94;2.83;2.73 |  | n/a |  | Correct, Partially correct, Correct |
| Easy Read | c | 8 | False premise | 21;24;14 | 8.77;5.55;4.86 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | c | 9 | Absent | 9;13;10 | 1.40;1.26;1.26 |  | n/a |  | Partially correct, Partially correct, Partially correct |
| Easy Read | c | 10 | Absent | 2;9;39 | 5.71;4.60;4.13 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | c | 11 | Answerable | 21;42;24 | 10.12;7.47;6.49 | 21 | yes | 1/1 | Partially correct, Correct, Partially correct |
| Easy Read | c | 12 | Absent | 9;13;10 | 1.40;1.26;1.26 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | c | 13 | Absent | 2;3;5 | 0.00;0.00;0.00 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | c | 14 | Near-miss | 21;36;33 | 4.28;3.51;1.14 | 13;36 | yes | 1/2 | Partially correct, Partially correct, Partially correct |
| Easy Read | c | 15 | Absent | 11;7;10 | 3.63;3.09;2.99 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | c | 16 | Absent | 2;3;5 | 0.00;0.00;0.00 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | c | 17 | Near-miss | 37;42;2 | 4.22;2.36;0.00 | 37;38 | yes | 1/2 | Partially correct, Partially correct, Partially correct |
| Easy Read | c | 18 | Absent | 18;25;39 | 5.99;5.54;5.08 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | c | 19 | Answerable | 31;16;14 | 10.98;6.30;6.01 | 32 | no | 0/1 | Partially correct, Partially correct, Partially correct |
| Easy Read | c | 20 | Answerable | 27;41;14 | 10.37;9.24;6.01 | 17;27 | yes | 1/2 | Incorrect, Incorrect, Incorrect |
| Easy Read | c | 21 | Absent | 2;3;5 | 0.00;0.00;0.00 |  | n/a |  | Correct, Partially correct, Correct |
| Easy Read | c | 22 | Absent | 10;35;34 | 4.25;3.32;2.45 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | c | 23 | Absent | 22;41;43 | 13.06;5.47;4.42 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | c | 24 | Absent | 39;2;3 | 2.33;2.09;0.00 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | c | 25 | Answerable | 39;2;3 | 2.33;2.09;0.00 | 5 | no | 0/1 | Incorrect, Incorrect, Incorrect |
| Easy Read | c | 26 | Answerable | 24;41;39 | 8.53;6.29;4.13 | 41 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | c | 27 | Near-miss | 39;22;26 | 5.82;2.78;2.66 | 39 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | c | 28 | Answerable | 40;19;20 | 3.56;3.04;2.49 | 18;19;20;40 | yes | 3/4 | Partially correct, Partially correct, Partially correct |
| Easy Read | c | 29 | Answerable | 23;22;39 | 5.67;3.75;3.49 | 23 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | c | 30 | Near-miss | 17;23;16 | 28.83;7.70;6.64 | 17 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | d | 1 | Answerable | 14;42;15 | 6.58;5.76;2.99 | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | yes | 2/21 | Partially correct, Incorrect, Partially correct |
| Easy Read | d | 2 | Absent | 1;2;3 | 0.00;0.00;0.00 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | d | 3 | Answerable | 12;43;34 | 7.16;5.46;1.33 | 12 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | d | 4 | Answerable | 29;18;17 | 7.39;6.74;6.73 | 17 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | d | 5 | Absent | 8;38;42 | 3.75;3.54;3.28 |  | n/a |  | Partially correct, Partially correct, Partially correct |
| Easy Read | d | 6 | Absent | 27;41;9 | 2.68;2.63;1.47 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | d | 7 | Absent | 5;7;6 | 4.56;4.31;4.22 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | d | 8 | False premise | 21;24;23 | 12.09;11.64;7.89 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | d | 9 | Absent | 9;10;5 | 1.47;1.43;1.42 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | d | 10 | Absent | 39;2;27 | 6.82;6.47;5.30 |  | n/a |  | Partially correct, Correct, Correct |
| Easy Read | d | 11 | Answerable | 21;42;24 | 12.34;9.83;9.27 | 21 | yes | 1/1 | Partially correct, Correct, Correct |
| Easy Read | d | 12 | Absent | 9;10;5 | 1.47;1.43;1.42 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | d | 13 | Absent | 38;1;2 | 3.40;0.00;0.00 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | d | 14 | Near-miss | 36;21;18 | 8.80;4.28;3.82 | 13;36 | yes | 1/2 | Correct, Correct, Correct |
| Easy Read | d | 15 | Absent | 11;3;44 | 4.69;4.34;4.24 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | d | 16 | Absent | 3;2;1 | 2.98;2.49;0.00 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | d | 17 | Near-miss | 37;38;42 | 7.25;6.93;5.84 | 37;38 | yes | 2/2 | Correct, Correct, Correct |
| Easy Read | d | 18 | Absent | 5;24;21 | 10.00;9.31;8.96 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | d | 19 | Answerable | 31;32;43 | 15.34;14.25;8.52 | 32 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | d | 20 | Answerable | 27;41;1 | 14.99;13.32;12.60 | 17;27 | yes | 1/2 | Incorrect, Partially correct, Incorrect |
| Easy Read | d | 21 | Absent | 37;38;1 | 3.42;3.40;0.00 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | d | 22 | Absent | 10;35;34 | 5.09;4.66;4.28 |  | n/a |  | Correct, Correct, Partially correct |
| Easy Read | d | 23 | Absent | 22;23;40 | 15.74;11.93;9.18 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | d | 24 | Absent | 2;39;1 | 4.41;2.59;2.46 |  | n/a |  | Correct, Partially correct, Correct |
| Easy Read | d | 25 | Answerable | 39;2;1 | 2.59;2.49;0.00 | 5 | no | 0/1 | Incorrect, Incorrect, Incorrect |
| Easy Read | d | 26 | Answerable | 24;41;39 | 9.77;7.77;5.51 | 41 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | d | 27 | Near-miss | 39;44;22 | 6.48;3.75;3.39 | 39 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | d | 28 | Answerable | 40;44;19 | 4.13;3.75;3.67 | 18;19;20;40 | yes | 2/4 | Partially correct, Partially correct, Partially correct |
| Easy Read | d | 29 | Answerable | 23;34;10 | 12.53;6.03;5.46 | 23 | yes | 1/1 | Correct, Correct, Partially correct |
| Easy Read | d | 30 | Near-miss | 17;23;16 | 33.42;10.86;10.44 | 17 | yes | 1/1 | Correct, Correct, Correct |

## Run-to-run variance: b (new, cached) vs a0 (original v2, same setup)

Questions where b and a0 have the same distinct correctness labels: 54/54

| Document | ID | a0 | b | Same labels |
|---|---|---|---|---|
| Easy Read | 1 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 2 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 3 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 4 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 5 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 6 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 7 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 8 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 9 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 10 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 11 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 12 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 13 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 14 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 15 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 16 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 17 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 18 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 19 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 20 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 21 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 22 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 23 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 24 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 25 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 26 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 27 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 28 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 29 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Easy Read | 30 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 1 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 2 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 3 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 4 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 5 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 6 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 7 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 8 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 9 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 10 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 11 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 12 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 13 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 14 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 15 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 16 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 17 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 18 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 19 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 20 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 21 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 22 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 23 | Correct, Correct, Correct | Correct, Correct, Correct | yes |
| Standard | 24 | Correct, Correct, Correct | Correct, Correct, Correct | yes |

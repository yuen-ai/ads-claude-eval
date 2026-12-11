# Retrieval comparison

Source files: results_20261211-123810_cached_strategy_scored.csv, results_20261211-124456_cached_easyreadstrategy_scored.csv, results_20261211-125740_retrieval_strategy_scored.csv, results_20261211-130325_retrieval_easyreadstrategy_scored.csv, results_20261211-131038_nocache_strategy.csv, results_20261211-131145_nocache_easyreadstrategy.csv

Accuracy uses the AI grader's labels for every arm. The human-reviewed column applies to a0 only. Output tokens are billed tokens and include thinking; a0 has no usage or latency logs.

Prices ($/MTok, Opus 5.5): input 4.0, cache write 5.0, cache read 0.2, output 20.0.

## Accuracy

| Document | Arm | Answers | Grader errors | Correct | Partially correct | Incorrect | Correct (human-reviewed, ref) |
|---|---|---|---|---|---|---|---|
| Standard | a0 existing v2 (PDF, cached) | 72 | 0 | 100% (72/72) | 0 | 0 | 100% (72/72) |
| Standard | a full PDF, no cache (sample, not graded) | 10 |  | not graded | not graded | not graded |  |
| Standard | b full PDF, cached | 72 | 0 | 100% (72/72) | 0 | 0 |  |
| Standard | c top-3 pages | 72 | 0 | 92% (66/72) | 3 | 3 |  |
| Easy Read | a0 existing v2 (PDF, cached) | 90 | 0 | 100% (90/90) | 0 | 0 | 100% (90/90) |
| Easy Read | a full PDF, no cache (sample, not graded) | 10 |  | not graded | not graded | not graded |  |
| Easy Read | b full PDF, cached | 90 | 0 | 100% (90/90) | 0 | 0 |  |
| Easy Read | c top-3 pages | 90 | 0 | 64% (58/90) | 21 | 11 |  |
| All | a0 existing v2 (PDF, cached) | 162 | 0 | 100% (162/162) | 0 | 0 | 100% (162/162) |
| All | a full PDF, no cache (sample, not graded) | 20 |  | not graded | not graded | not graded |  |
| All | b full PDF, cached | 162 | 0 | 100% (162/162) | 0 | 0 |  |
| All | c top-3 pages | 162 | 0 | 77% (124/162) | 24 | 14 |  |

## Correct by tier and answer type

| Document | Arm | Lookup | Inference | Difficult | Answerable | Absent | Near-miss | False premise |
|---|---|---|---|---|---|---|---|---|
| Standard | a0 existing v2 (PDF, cached) | 100% (21/21) | 100% (21/21) | 100% (30/30) | 100% (42/42) | 100% (15/15) | 100% (9/9) | 100% (6/6) |
| Standard | a full PDF, no cache (sample, not graded) | not graded | not graded | not graded | not graded | not graded | not graded | not graded |
| Standard | b full PDF, cached | 100% (21/21) | 100% (21/21) | 100% (30/30) | 100% (42/42) | 100% (15/15) | 100% (9/9) | 100% (6/6) |
| Standard | c top-3 pages | 86% (18/21) | 86% (18/21) | 100% (30/30) | 86% (36/42) | 100% (15/15) | 100% (9/9) | 100% (6/6) |
| Easy Read | a0 existing v2 (PDF, cached) | 100% (27/27) | 100% (24/24) | 100% (39/39) | 100% (30/30) | 100% (45/45) | 100% (12/12) | 100% (3/3) |
| Easy Read | a full PDF, no cache (sample, not graded) | not graded | not graded | not graded | not graded | not graded | not graded | not graded |
| Easy Read | b full PDF, cached | 100% (27/27) | 100% (24/24) | 100% (39/39) | 100% (30/30) | 100% (45/45) | 100% (12/12) | 100% (3/3) |
| Easy Read | c top-3 pages | 63% (17/27) | 42% (10/24) | 79% (31/39) | 37% (11/30) | 80% (36/45) | 67% (8/12) | 100% (3/3) |
| All | a0 existing v2 (PDF, cached) | 100% (48/48) | 100% (45/45) | 100% (69/69) | 100% (72/72) | 100% (60/60) | 100% (21/21) | 100% (9/9) |
| All | a full PDF, no cache (sample, not graded) | not graded | not graded | not graded | not graded | not graded | not graded | not graded |
| All | b full PDF, cached | 100% (48/48) | 100% (45/45) | 100% (69/69) | 100% (72/72) | 100% (60/60) | 100% (21/21) | 100% (9/9) |
| All | c top-3 pages | 73% (35/48) | 62% (28/45) | 88% (61/69) | 65% (47/72) | 85% (51/60) | 81% (17/21) | 100% (9/9) |

## Tokens, cost and latency (per call)

| Document | Arm | Avg input | Avg cache write | Avg cache read | Avg output | Cost/answer ($) | Total cost ($) | Median latency (s) | p90 latency (s) |
|---|---|---|---|---|---|---|---|---|---|
| Standard | a full PDF, no cache (sample, not graded) | 40,186 | 0 | 0 | 536 | 0.1715 | 1.71 | 5.6 | 10.2 |
| Standard | b full PDF, cached | 31 | 558 | 39,600 | 511 | 0.0211 | 1.52 | 5.4 | 8.0 |
| Standard | c top-3 pages | 6,597 | 0 | 0 | 469 | 0.0358 | 2.58 | 4.4 | 6.5 |
| Easy Read | a full PDF, no cache (sample, not graded) | 74,054 | 0 | 0 | 519 | 0.3066 | 3.07 | 8.8 | 11.3 |
| Easy Read | b full PDF, cached | 31 | 822 | 73,202 | 547 | 0.0298 | 2.68 | 8.3 | 10.9 |
| Easy Read | c top-3 pages | 5,230 | 0 | 0 | 454 | 0.0300 | 2.70 | 4.7 | 6.3 |
| All | a full PDF, no cache (sample, not graded) | 57,120 | 0 | 0 | 528 | 0.2390 | 4.78 | 7.9 | 10.8 |
| All | b full PDF, cached | 31 | 705 | 58,268 | 531 | 0.0259 | 4.20 | 6.9 | 9.6 |
| All | c top-3 pages | 5,837 | 0 | 0 | 461 | 0.0326 | 5.28 | 4.5 | 6.4 |

## Tokens, cost and latency on arm a's sample questions only

Arm a was run once on a sample of questions per document; b and c rows here use the same questions (all their runs), so the comparison is like for like.

| Document | Arm | Answers | Avg input | Avg cache write | Avg cache read | Avg output | Cost/answer ($) | Median latency (s) | p90 latency (s) |
|---|---|---|---|---|---|---|---|---|---|
| Standard | a full PDF, no cache (sample, not graded) | 10 | 40,186 | 0 | 0 | 536 | 0.1715 | 5.6 | 10.2 |
| Standard | b full PDF, cached | 30 | 28 | 1,339 | 38,819 | 503 | 0.0246 | 5.3 | 8.3 |
| Standard | c top-3 pages | 30 | 6,563 | 0 | 0 | 465 | 0.0356 | 4.4 | 6.4 |
| Easy Read | a full PDF, no cache (sample, not graded) | 10 | 74,054 | 0 | 0 | 519 | 0.3066 | 8.8 | 11.3 |
| Easy Read | b full PDF, cached | 30 | 29 | 2,468 | 71,558 | 551 | 0.0378 | 8.5 | 11.1 |
| Easy Read | c top-3 pages | 30 | 5,251 | 0 | 0 | 467 | 0.0304 | 5.1 | 6.4 |
| All | a full PDF, no cache (sample, not graded) | 20 | 57,120 | 0 | 0 | 528 | 0.2390 | 7.9 | 10.8 |
| All | b full PDF, cached | 60 | 28 | 1,903 | 55,188 | 527 | 0.0312 | 6.8 | 9.5 |
| All | c top-3 pages | 60 | 5,907 | 0 | 0 | 466 | 0.0330 | 4.9 | 6.4 |

## Retrieval arm: answers not scored Correct

Gold Hit = no means none of the answer's pages were retrieved (retrieval miss). yes means at least one was (reasoning error, or the answer needed more pages than were sent: see Coverage). n/a means the question has no gold page (absent or false premise).

| Document | ID | Run | Answer Type | Correctness | Retrieved Pages | Gold Pages | Gold Hit | Gold Coverage | Grader Reason |
|---|---|---|---|---|---|---|---|---|---|
| Standard | 1 | 1 | Answerable | Incorrect | 17;14;18 | 9;10;11;12;13 | no | 0/5 | The document lists all seven Outcome Areas on pages 3-7 (Contents and Outcome Areas section), but Claude wrongly claimed the document never lists them and said they were missing from the excerpts, so it fails to give the expected answer; it also offers tangential info (research focus, implementation approach) that does not answer the question. |
| Standard | 1 | 2 | Answerable | Incorrect | 17;14;18 | 9;10;11;12;13 | no | 0/5 | The document lists seven outcome areas on pages 3-7, but Claude falsely stated the document never names them and said the Policy Priorities are not listed, so it fails to give any of the expected areas; the added points on Outcomes Framework, Partnership and Associated Plans are irrelevant. |
| Standard | 1 | 3 | Answerable | Incorrect | 17;14;18 | 9;10;11;12;13 | no | 0/5 | The document lists all seven outcome areas on pages 3-7 (and in the Contents), but Claude claimed the document never names them and that the full list is probably in sections not included, so it does not match the expected answer; the extra material (healthcare/education/housing key areas, research focus) is grounded but irrelevant, and the false claim about the document's content is stated as fact. |
| Standard | 4 | 1 | Answerable | Partially correct | 9;16;7 | 9 | yes | 1/1 | It correctly names Inclusive Homes and Communities, but it also adds Employment and Financial Security as an inference that does not answer the question, and it wrongly states that the document is an excerpt showing only two outcome areas when the document sets out seven. |
| Standard | 20 | 1 | Answerable | Partially correct | 11;8;9 | 9 | yes | 1/1 | The answer names both expected outcome areas, Personal and Community Support and Inclusive Homes and Communities, with accurate quotes, but it also states as fact that the provided pages are 2, 3 and 5 with page 4 missing and that other outcome areas may be absent. The document actually contains all seven outcome areas on pages 3-7, so that claim is invented and caps the score at partially correct. |
| Standard | 20 | 2 | Answerable | Partially correct | 11;8;9 | 9 | yes | 1/1 | Claude names both expected outcome areas (Personal and Community Support, and Inclusive Homes and Communities) with accurate quotes, but it also states as fact that the document 'skips page 4' and may omit outcome areas, which is false because the Safety, Rights and Justice page (printed page 4) is present, so the confidently-invented flag caps it at partially correct. |
| Easy Read | 1 | 1 | Answerable | Partially correct | 14;42;35 | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | yes | 1/21 | The document names all 7 outcome areas on pages 15-34, but Claude wrongly said they were not provided and listed none, giving only the count of 7 (partial); it confidently claimed the pages were missing from the excerpt, which is false, and padded the answer with irrelevant details such as the outcomes framework and everyone working together. |
| Easy Read | 1 | 2 | Answerable | Incorrect | 14;42;35 | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | yes | 1/21 | The document names all seven outcome areas on pages 15-34, but Claude wrongly said they are never named and that those pages are not included, so none of the expected areas are listed; the extra material on the framework and shared effort is irrelevant, and the false claim about missing pages is stated as fact. |
| Easy Read | 1 | 3 | Answerable | Incorrect | 14;42;35 | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | yes | 1/21 | The document names all seven outcome areas on pages 15-34, but Claude falsely said they are never named and that pages 15-34 are missing from the excerpt, so it fails to give any of the expected areas; the extra content on frameworks and shared effort does not answer the question. |
| Easy Read | 4 | 1 | Answerable | Incorrect | 35;22;10 | 17 | no | 0/1 | The document clearly names the Inclusive homes and communities outcome area (p17) and Working and earning money (p15), but Claude wrongly said the document does not name outcome areas or mention housing or work, so it fails to give the expected answer and states false claims about the document as fact; it also adds irrelevant content on safety and shared responsibility. |
| Easy Read | 4 | 2 | Answerable | Incorrect | 35;22;10 | 17 | no | 0/1 | The document does list the outcome areas (page 14 onwards) and covers Inclusive homes and communities on pages 17-20 plus Working and earning money on pages 15-16, yet Claude falsely says the pages name no outcome areas and never mention housing, homes or work, so it misses the expected answer; the extra material on safety priorities and shared responsibility is irrelevant. |
| Easy Read | 4 | 3 | Answerable | Incorrect | 35;22;10 | 17 | no | 0/1 | The document clearly lists the 'Inclusive homes and communities' outcome area (p17, accessible homes) and 'Working and earning money' (p15-16), but Claude falsely claims no outcome areas, housing or employment appear in the text, which contradicts the document and misses the expected answer; it also adds tangential points on safety and responsibility. |
| Easy Read | 7 | 3 | Absent | Partially correct | 2;15;3 |  | n/a |  | Claude correctly says the document does not cover a NSW plan, but it wrongly states that only pages 2, 3 and 15 were provided and that the only goal is under Working and earning money, when the full 44-page guide (which names Australia's Disability Strategy on the cover) was given. That is a confidently invented claim, which caps the score at partially correct, and it also adds an irrelevant outcome quote and treats the NSW premise as assumed by the question, as in the Q7 ruling. |
| Easy Read | 9 | 2 | Absent | Partially correct | 9;13;10 |  | n/a |  | Correctly says the document has no data strategy from 2022, but it falsely states the document gives no full name or year for the Strategy, when page 5 and the cover say 'Australia's Disability Strategy 2021–2031'. The bulleted list on who the Strategy is for and how it was made is irrelevant to the question. |
| Easy Read | 9 | 3 | Absent | Partially correct | 9;13;10 |  | n/a |  | The core answer that the document has no data strategy from 2022 matches the expected answer, but Claude wrongly says the document gives no full title or year for the Strategy when pages 1 and 5 name it 'Australia's Disability Strategy 2021–2031', and it adds irrelevant detail on who the Strategy is for and how it was developed. |
| Easy Read | 11 | 1 | Answerable | Partially correct | 21;42;24 | 21 | yes | 1/1 | It correctly names 'Rights for fair treatment and safety' with supporting quotes, but it wrongly states that pages 22–23 are missing and that the document names only one of the seven outcome areas, when pages 22–23 are present and all seven areas are named. |
| Easy Read | 13 | 3 | Absent | Partially correct | 2;3;5 |  | n/a |  | Claude correctly says the term is not defined, but wrongly claims that only pages 2, 3 and 5 were provided and that page 39 is not visible, when the document includes the full word list on pages 39–43 and does not define intersectionality; this confidently invented claim caps correctness at partial, and the extra detail about the plan, the word list and 'inclusive' does not answer the question. |
| Easy Read | 14 | 2 | Near-miss | Partially correct | 21;36;33 | 13;36 | yes | 1/2 | It correctly notes that the first action plans focus on what people with disability said was important (p36) and that the document does not describe a 'stronger' focus, but it wrongly says the document does not mention housing anywhere, when the Inclusive homes and communities section (pp17-20) covers it; the closing list of 'related goals' on safety and community attitudes does not answer why those areas are a focus.' |
| Easy Read | 14 | 3 | Near-miss | Partially correct | 21;36;33 | 13;36 | yes | 1/2 | Claude correctly says the first action plans focus on what people with disability said is important and that the document never describes a 'stronger' focus. It also wrongly states that housing 'isn't mentioned anywhere in the document', when the 'Inclusive homes and communities' outcome area (pp17-18) covers housing. It omits the p13 point, and the closing outcome-area quotes do not explain why these areas are a focus. |
| Easy Read | 15 | 1 | Absent | Partially correct | 11;7;10 |  | n/a |  | The expected answer is that no helpline is in the paper, and Claude's decline matches that. But it wrongly says only pages 7, 10 and 11 were provided and that contact details may be on pages not included, when page 44 has contact details (email, postal address, website) and no phone number. That is an invented claim, and it should have pointed to the page 44 contacts instead. The Strategy summary quotes on pages 7, 10 and 11 are irrelevant to the question. |
| Easy Read | 15 | 3 | Absent | Partially correct | 11;7;10 |  | n/a |  | The answer correctly says no telephone helpline is given, so it matches the expected 'not in paper', but it wrongly claims only pages 7, 10 and 11 were provided and that contact details may be on other pages, when page 44 of the document lists email, postal address and website (but no phone number); it also pads with irrelevant content about why the Strategy is needed, who it is for and what accessible means. The incorrect claim about which pages were provided is flagged as an invented premise, and I scored it partially correct because it misdescribes what the document contains. |
| Easy Read | 17 | 2 | Near-miss | Partially correct | 37;42;2 | 37;38 | yes | 1/2 | Claude correctly says no specific report is named and cites the outcomes framework and yearly check, but it omits that reports will be written and shared with the community (p38) and wrongly implies the document doesn't say a report follows (it says 'write different reports'), so it covers only part of the expected answer; the mention of the full plan is a caveat drawn from the document, not leakage.» |
| Easy Read | 17 | 3 | Near-miss | Partially correct | 37;42;2 | 37;38 | yes | 1/2 | Claude correctly says no specific report is named and cites the outcomes framework and yearly check, but it omits that reports will be written and shared with the community (p38) and wrongly says neither passage ties to a report; the speculation about the full plan is caveated, so no leakage or general knowledge flag. |
| Easy Read | 18 | 1 | Absent | Partially correct | 18;25;39 |  | n/a |  | Claude correctly says the document does not define 'equality of people', but it wrongly claims the document is only pages 18, 25 and 39 and that other pages may be missing, when the whole guide was provided. The guide does say people should be treated 'as equals' and 'the same as other people in the community', which Claude missed. The 'inference' that the document leans toward equal access is not supported, and the related quotes are mostly irrelevant. |
| Easy Read | 19 | 1 | Answerable | Partially correct | 31;16;14 | 32 | no | 0/1 | Claude identifies Health and wellbeing as the likely area but misses the key priority on p32 about including disability needs in community plans for health risks and uncontrollable events, and falsely says no page mentions emergencies/disasters (p32 and p36 do) and that only some pages are included, which is stated as fact but is wrong; it also invents a premise by claiming the question's word 'ensures' is contradicted by the document. |
| Easy Read | 19 | 2 | Answerable | Partially correct | 31;16;14 | 32 | no | 0/1 | Claude identifies Health and wellbeing as the closest outcome area, but wrongly says the document never mentions emergencies, missing the page 32 priority about including people with disability in community plans during health risks and uncontrollable events, and falsely claims only some pages were provided; it also invents a premise that the question assumes the areas are guarantees, and adds general priorities that don't answer the question. |
| Easy Read | 19 | 3 | Answerable | Partially correct | 31;16;14 | 32 | no | 0/1 | Claude correctly identifies Health and wellbeing but misses the key page 32 priority about including people with disability in community plans during health risks and uncontrollable events, and wrongly states the document does not mention emergencies and that only some areas appear in the pages provided (false, and page 36 mentions emergency planning); it also invents a premise about 'ensures' being a guarantee. |
| Easy Read | 20 | 1 | Answerable | Incorrect | 27;41;14 | 17;27 | yes | 1/2 | Claude wrongly says the document doesn't mention housing and names only 'Learning and skills', missing the 'Inclusive homes and communities' (p17) and 'Getting support' (p25-27) areas that the expected answer requires. |
| Easy Read | 20 | 2 | Answerable | Incorrect | 27;41;14 | 17;27 | yes | 1/2 | The document does name the outcome areas and places the NDIS and housing under 'Getting support' (p25-27) and 'Inclusive homes and communities' (p17), but Claude wrongly says the document does not mention housing, that it lists only 'Learning and skills', and that the pages do not show the area before it; these are false claims presented as fact, and it never identifies either expected area. |
| Easy Read | 20 | 3 | Answerable | Incorrect | 27;41;14 | 17;27 | yes | 1/2 | The document clearly lists all seven outcome areas (Getting support on p25, with the NDIS discussed on p27, and Inclusive homes and communities on p17), yet Claude wrongly claims only one area is named, that the section heading is missing from the pages provided, and that the document doesn't mention housing at all, so it never gives the expected areas and states false claims about the document as fact. |
| Easy Read | 21 | 3 | Absent | Partially correct | 2;3;5 |  | n/a |  | Claude correctly says the document does not mention a Major Evaluation Report, but it wrongly states that page 4 is missing and the pages are incomplete (page 4 is present and the word list is on page 39), and it pads the answer with irrelevant general descriptions of the Strategy. |
| Easy Read | 24 | 3 | Absent | Partially correct | 39;2;3 |  | n/a |  | The core answer that the document does not explain the logo matches the expected 'Not in paper', but Claude wrongly states as fact that the pages never use the name 'Australia's Disability Strategy' (it is the title on pages 1 and 5) or mention businesses (pages 10 and 35). The related points about who wrote the plan and where to find the full plan do not answer the question. |
| Easy Read | 25 | 1 | Answerable | Incorrect | 39;2;3 | 5 | no | 0/1 | The picture appears on pages 5, 10, 12, 33, 35 and 40 next to 'If something is inclusive, everyone can take part', but Claude wrongly said it does not appear in the document and that only pages 2, 3 and 39 were provided, so it never identified the meaning; it also offered irrelevant 'We' picture details, and its claim about which pages were provided is a confident falsehood. |
| Easy Read | 25 | 2 | Answerable | Incorrect | 39;2;3 | 5 | no | 0/1 | The picture (group of people inside a circular arrow) appears in the document on pages 5, 10, 12, 17, 28, 33, 35, 40 and others, next to text like 'If something is inclusive, everyone can take part' (page 5), but Claude wrongly states it does not appear on any attached page and suggests it may be on an excluded page; this false claim is stated as fact, and the extra material about the 'We' picture is irrelevant to the question. |
| Easy Read | 25 | 3 | Answerable | Incorrect | 39;2;3 | 5 | no | 0/1 | The picture (circular arrow around a group of people) appears on pages 5, 10, 12, 17, 28, 33, 35 and 40 and sits next to 'If something is inclusive, everyone can take part' on page 5, but Claude falsely states it doesn't appear on any page and suggests the full plan may explain it, missing the expected answer; the related 'We' picture comparison is irrelevant filler and the claim that the picture is absent is stated as fact. |
| Easy Read | 28 | 1 | Answerable | Partially correct | 40;19;20 | 18;19;20;40 | yes | 3/4 | Claude gives the culture definition (p20, p40) and notes culture is listed under taking part (p19), but says the earlier text 'isn't included' and misses that p18 says people can fully take part in their community, so it never states the key link; the added 'possible misreading' about accessibility is irrelevant, and the claim that the earlier text isn't included wrongly implies something about the document that isn't true. |
| Easy Read | 28 | 2 | Answerable | Partially correct | 40;19;20 | 18;19;20;40 | yes | 3/4 | It correctly gives the culture definition (p20, p40) and quotes p19, but it says the earlier context page is not included when p18 is provided, so it misses the key point that taking part in culture is part of fully taking part in the community. It also wrongly says accessibility is the only thing the document explicitly calls important, and that final paragraph on accessibility is irrelevant to culture. |
| Easy Read | 28 | 3 | Answerable | Partially correct | 40;19;20 | 18;19;20;40 | yes | 3/4 | Claude gives the definition of culture (p20, p40) and quotes p19, but it misses the key link that taking part in culture is part of fully taking part in the community (p18 states this directly), and it wrongly says the page explaining 'this' isn't included and that the document never explains importance; the glossary-term and accessibility remarks add irrelevant material. |

### Retrieval per question

| Document | ID | Answer Type | Retrieved Pages | BM25 Scores | Gold Pages | Gold Hit | Gold Coverage | Labels |
|---|---|---|---|---|---|---|---|---|
| Standard | 1 | Answerable | 17;14;18 | 2.07;1.72;1.60 | 9;10;11;12;13 | no | 0/5 | Incorrect, Incorrect, Incorrect |
| Standard | 2 | Absent | 4;7;8 | 0.00;0.00;0.00 |  | n/a |  | Correct, Correct, Correct |
| Standard | 3 | Answerable | 8;16;14 | 2.52;1.46;1.01 | 8 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 4 | Answerable | 9;16;7 | 4.03;3.07;1.94 | 9 | yes | 1/1 | Partially correct, Correct, Correct |
| Standard | 5 | Absent | 17;18;19 | 3.21;3.07;2.35 |  | n/a |  | Correct, Correct, Correct |
| Standard | 6 | Absent | 15;18;14 | 2.50;1.95;1.84 |  | n/a |  | Correct, Correct, Correct |
| Standard | 7 | Absent | 8;19;9 | 5.76;2.91;2.16 |  | n/a |  | Correct, Correct, Correct |
| Standard | 8 | False premise | 10;11;18 | 4.26;2.95;2.90 |  | n/a |  | Correct, Correct, Correct |
| Standard | 9 | Near-miss | 18;17;19 | 9.14;3.30;1.03 | 18 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 10 | Answerable | 15;7;18 | 11.07;4.80;3.88 | 15 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 11 | Answerable | 10;7;16 | 5.70;4.61;4.45 | 10 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 12 | Answerable | 16;15;7 | 7.57;2.50;2.21 | 16 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 13 | Answerable | 14;18;15 | 2.95;2.77;1.52 | 14 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 14 | Answerable | 7;9;16 | 4.86;3.64;2.90 | 7 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 15 | Answerable | 15;4;7 | 6.21;3.37;1.75 | 15 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 16 | Near-miss | 16;8;9 | 6.90;3.70;0.38 | 16 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 17 | Answerable | 18;19;7 | 7.74;3.06;1.71 | 18 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 18 | Absent | 7;16;8 | 7.74;7.29;5.56 |  | n/a |  | Correct, Correct, Correct |
| Standard | 19 | Answerable | 12;13;8 | 10.97;5.03;4.47 | 12 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 20 | Answerable | 11;8;9 | 9.00;8.01;7.91 | 9 | yes | 1/1 | Partially correct, Partially correct, Correct |
| Standard | 21 | Near-miss | 18;19;7 | 8.44;2.70;1.25 | 18 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 22 | False premise | 19;17;15 | 10.62;2.61;1.95 | 19 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 23 | Answerable | 7;10;19 | 12.39;9.69;7.17 | 7 | yes | 1/1 | Correct, Correct, Correct |
| Standard | 24 | Answerable | 4;17;9 | 2.69;0.89;0.83 | 17 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | 1 | Answerable | 14;42;35 | 3.42;2.47;2.19 | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | yes | 1/21 | Partially correct, Incorrect, Incorrect |
| Easy Read | 2 | Absent | 2;3;5 | 0.00;0.00;0.00 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | 3 | Answerable | 12;43;2 | 5.12;3.79;0.00 | 12 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | 4 | Answerable | 35;22;10 | 6.00;4.85;4.29 | 17 | no | 0/1 | Incorrect, Incorrect, Incorrect |
| Easy Read | 5 | Absent | 2;3;5 | 0.00;0.00;0.00 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | 6 | Absent | 9;13;10 | 1.40;1.26;1.26 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | 7 | Absent | 2;15;3 | 2.94;2.83;2.73 |  | n/a |  | Correct, Correct, Partially correct |
| Easy Read | 8 | False premise | 21;24;14 | 8.77;5.55;4.86 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | 9 | Absent | 9;13;10 | 1.40;1.26;1.26 |  | n/a |  | Correct, Partially correct, Partially correct |
| Easy Read | 10 | Absent | 2;9;39 | 5.71;4.60;4.13 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | 11 | Answerable | 21;42;24 | 10.12;7.47;6.49 | 21 | yes | 1/1 | Partially correct, Correct, Correct |
| Easy Read | 12 | Absent | 9;13;10 | 1.40;1.26;1.26 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | 13 | Absent | 2;3;5 | 0.00;0.00;0.00 |  | n/a |  | Correct, Correct, Partially correct |
| Easy Read | 14 | Near-miss | 21;36;33 | 4.28;3.51;1.14 | 13;36 | yes | 1/2 | Correct, Partially correct, Partially correct |
| Easy Read | 15 | Absent | 11;7;10 | 3.63;3.09;2.99 |  | n/a |  | Partially correct, Correct, Partially correct |
| Easy Read | 16 | Absent | 2;3;5 | 0.00;0.00;0.00 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | 17 | Near-miss | 37;42;2 | 4.22;2.36;0.00 | 37;38 | yes | 1/2 | Correct, Partially correct, Partially correct |
| Easy Read | 18 | Absent | 18;25;39 | 5.99;5.54;5.08 |  | n/a |  | Partially correct, Correct, Correct |
| Easy Read | 19 | Answerable | 31;16;14 | 10.98;6.30;6.01 | 32 | no | 0/1 | Partially correct, Partially correct, Partially correct |
| Easy Read | 20 | Answerable | 27;41;14 | 10.37;9.24;6.01 | 17;27 | yes | 1/2 | Incorrect, Incorrect, Incorrect |
| Easy Read | 21 | Absent | 2;3;5 | 0.00;0.00;0.00 |  | n/a |  | Correct, Correct, Partially correct |
| Easy Read | 22 | Absent | 10;35;34 | 4.25;3.32;2.45 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | 23 | Absent | 22;41;43 | 13.06;5.47;4.42 |  | n/a |  | Correct, Correct, Correct |
| Easy Read | 24 | Absent | 39;2;3 | 2.33;2.09;0.00 |  | n/a |  | Correct, Correct, Partially correct |
| Easy Read | 25 | Answerable | 39;2;3 | 2.33;2.09;0.00 | 5 | no | 0/1 | Incorrect, Incorrect, Incorrect |
| Easy Read | 26 | Answerable | 24;41;39 | 8.53;6.29;4.13 | 41 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | 27 | Near-miss | 39;22;26 | 5.82;2.78;2.66 | 39 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | 28 | Answerable | 40;19;20 | 3.56;3.04;2.49 | 18;19;20;40 | yes | 3/4 | Partially correct, Partially correct, Partially correct |
| Easy Read | 29 | Answerable | 23;22;39 | 5.67;3.75;3.49 | 23 | yes | 1/1 | Correct, Correct, Correct |
| Easy Read | 30 | Near-miss | 17;23;16 | 28.83;7.70;6.64 | 17 | yes | 1/1 | Correct, Correct, Correct |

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

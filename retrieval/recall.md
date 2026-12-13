# Retrieval recall

Recall@3 counts questions with at least one gold page (Absent and False premise questions without a gold page are left out). Retrieval is deterministic, so each question counts once, not once per run. Gold pages come from `gold_pages()` (override in `question_subtypes.csv`, else the Source column).

## Recall

| Document | Questions | With gold pages | Any gold in top 3 | All gold in top 3 | More than 3 gold pages |
|---|---|---|---|---|---|
| Standard | 24 | 18 | 17/18 (94%) | 17/18 (94%) | 1 |
| Easy Read | 30 | 14 | 11/14 (79%) | 6/14 (43%) | 2 |

## Rank of the best gold page, for answers not scored Correct

*Best gold rank (top 3)* is from the saved retrieved pages. *Best gold rank (all pages)* re-ranks every indexed page with BM25 locally (no API calls) to show where a missed gold page landed. *Rank 3 score* is the score of the last page that was sent; a gold page with the same score lost on the tie-break (page order).

## Standard (results_20261211-125740_retrieval_strategy_scored.csv)

| ID | Answer Type | Not Correct | Gold Pages | Retrieved | Best gold rank (top 3) | Best gold rank (all pages) | Best gold BM25 score | Rank 3 score |
|---|---|---|---|---|---|---|---|---|
| 1 | Answerable | Incorrect ×3 | 9;10;11;12;13 | 17;14;18 | not retrieved | 7 of 14 | 1.35 | 1.60 |
| 4 | Answerable | Partially correct ×1 | 9 | 9;16;7 | 1 | 1 of 14 | 4.03 | 1.94 |
| 20 | Answerable | Partially correct ×2 | 9 | 11;8;9 | 3 | 3 of 14 | 7.91 | 7.91 |

## Easy Read (results_20261211-130325_retrieval_easyreadstrategy_scored.csv)

| ID | Answer Type | Not Correct | Gold Pages | Retrieved | Best gold rank (top 3) | Best gold rank (all pages) | Best gold BM25 score | Rank 3 score |
|---|---|---|---|---|---|---|---|---|
| 1 | Answerable | Partially correct ×1, Incorrect ×2 | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | 14;42;35 | 1 | 1 of 42 | 3.42 | 2.19 |
| 4 | Answerable | Incorrect ×3 | 17 | 35;22;10 | not retrieved | 7 of 42 | 3.22 | 4.29 |
| 7 | Absent | Partially correct ×1 | - | 2;15;3 | n/a | n/a |  |  |
| 9 | Absent | Partially correct ×2 | - | 9;13;10 | n/a | n/a |  |  |
| 11 | Answerable | Partially correct ×1 | 21 | 21;42;24 | 1 | 1 of 42 | 10.12 | 6.49 |
| 13 | Absent | Partially correct ×1 | - | 2;3;5 | n/a | n/a |  |  |
| 14 | Near-miss | Partially correct ×2 | 13;36 | 21;36;33 | 2 | 2 of 42 | 3.51 | 1.14 |
| 15 | Absent | Partially correct ×2 | - | 11;7;10 | n/a | n/a |  |  |
| 17 | Near-miss | Partially correct ×2 | 37;38 | 37;42;2 | 1 | 1 of 42 | 4.22 | 0.00 |
| 18 | Absent | Partially correct ×1 | - | 18;25;39 | n/a | n/a |  |  |
| 19 | Answerable | Partially correct ×3 | 32 | 31;16;14 | not retrieved | 4 of 42 | 5.92 | 6.01 |
| 20 | Answerable | Incorrect ×3 | 17;27 | 27;41;14 | 1 | 1 of 42 | 10.37 | 6.01 |
| 21 | Absent | Partially correct ×1 | - | 2;3;5 | n/a | n/a |  |  |
| 24 | Absent | Partially correct ×1 | - | 39;2;3 | n/a | n/a |  |  |
| 25 | Answerable | Incorrect ×3 | 5 | 39;2;3 | not retrieved | 4 of 42 | 0.00 | 0.00 |
| 28 | Answerable | Partially correct ×3 | 18;19;20;40 | 40;19;20 | 1 | 1 of 42 | 3.56 | 2.49 |

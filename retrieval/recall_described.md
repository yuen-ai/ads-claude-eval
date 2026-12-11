# Retrieval recall: described pages vs existing BM25

Recall@3 counts questions with at least one gold page; Absent and False premise questions without one are left out. Gold pages come from `gold_pages()`. Retrieval is deterministic, so each question counts once. No answering calls were made.

- **BM25 (existing)**: section titles + page text; pages under 10 words and the contents page are not indexed.
- **BM25, same pages as described (control)**: the existing index text over the described index's page set, so the difference between this row and the described rows is the descriptions' own effect.
- **Described + Pictures line**: Claude's page description + section titles + page text; every page except the contents page.
- **Described, no Pictures line**: the same, with the description's Pictures line removed.

## Recall

| Document | Index | Pages indexed | Any gold in top 3 | All gold in top 3 | Questions with more than 3 gold pages |
|---|---|---|---|---|---|
| Standard | BM25 (existing) | 14 | 17/18 (94%) | 17/18 (94%) | 1 |
| Standard | BM25, same pages as described (control) | 19 | 18/18 (100%) | 17/18 (94%) | 1 |
| Standard | Described + Pictures line | 19 | 18/18 (100%) | 17/18 (94%) | 1 |
| Standard | Described, no Pictures line | 19 | 17/18 (94%) | 16/18 (89%) | 1 |
| Easy Read | BM25 (existing) | 42 | 11/14 (79%) | 6/14 (43%) | 2 |
| Easy Read | BM25, same pages as described (control) | 43 | 11/14 (79%) | 6/14 (43%) | 2 |
| Easy Read | Described + Pictures line | 43 | 13/14 (93%) | 9/14 (64%) | 2 |
| Easy Read | Described, no Pictures line | 43 | 13/14 (93%) | 9/14 (64%) | 2 |

Per-question columns: *top 3* in rank order; *rank* is the best gold page's rank among all indexed pages. Existing arm labels: C = Correct, P = Partially correct, I = Incorrect, one per run of the existing BM25 retrieval arm (answers were not rerun for the described index).

Column keys: `bm25` = BM25 (existing), `same` = BM25 same pages (control), `desc` = Described + Pictures line, `nopics` = Described, no Pictures line.

## Standard: per question

| ID | Answer Type | Gold Pages | Existing arm labels | bm25 top 3 | bm25 rank | same top 3 | same rank | desc top 3 | desc rank | nopics top 3 | nopics rank |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Answerable | 9;10;11;12;13 | I, I, I | 17;14;18 | 7 | 14;9;17 | 2 | 17;18;13 | 3 | 17;18;13 | 3 |
| 3 | Answerable | 8 | C, C, C | 8;16;14 | 1 | 8;16;14 | 1 | 8;16;14 | 1 | 8;14;16 | 1 |
| 4 | Answerable | 9 | P, C, C | 9;16;7 | 1 | 9;16;7 | 1 | 9;16;15 | 1 | 9;16;15 | 1 |
| 9 | Near-miss | 18 | C, C, C | 18;17;19 | 1 | 18;17;19 | 1 | 18;17;19 | 1 | 18;17;19 | 1 |
| 10 | Answerable | 15 | C, C, C | 15;7;18 | 1 | 15;7;18 | 1 | 15;17;18 | 1 | 15;7;18 | 1 |
| 11 | Answerable | 10 | C, C, C | 10;7;16 | 1 | 10;14;7 | 1 | 10;16;7 | 1 | 10;16;7 | 1 |
| 12 | Answerable | 16 | C, C, C | 16;15;7 | 1 | 16;15;7 | 1 | 16;15;7 | 1 | 16;15;7 | 1 |
| 13 | Answerable | 14 | C, C, C | 14;18;15 | 1 | 14;18;15 | 1 | 14;18;15 | 1 | 14;18;15 | 1 |
| 14 | Answerable | 7 | C, C, C | 7;9;16 | 1 | 7;9;16 | 1 | 7;9;16 | 1 | 7;9;16 | 1 |
| 15 | Answerable | 15 | C, C, C | 15;4;7 | 1 | 15;4;7 | 1 | 15;14;4 | 1 | 15;14;4 | 1 |
| 16 | Near-miss | 16 | C, C, C | 16;8;9 | 1 | 16;8;9 | 1 | 16;8;3 | 1 | 16;8;3 | 1 |
| 17 | Answerable | 18 | C, C, C | 18;19;7 | 1 | 18;19;14 | 1 | 18;2;19 | 1 | 18;19;17 | 1 |
| 19 | Answerable | 12 | C, C, C | 12;13;8 | 1 | 12;13;9 | 1 | 12;13;9 | 1 | 12;13;9 | 1 |
| 20 | Answerable | 9 | P, P, C | 11;8;9 | 3 | 11;9;8 | 2 | 11;15;9 | 3 | 11;15;9 | 3 |
| 21 | Near-miss | 18 | C, C, C | 18;19;7 | 1 | 18;19;7 | 1 | 18;19;7 | 1 | 18;19;7 | 1 |
| 22 | False premise | 19 | C, C, C | 19;17;15 | 1 | 19;17;20 | 1 | 19;17;20 | 1 | 19;17;20 | 1 |
| 23 | Answerable | 7 | C, C, C | 7;10;19 | 1 | 7;10;19 | 1 | 7;10;19 | 1 | 7;10;19 | 1 |
| 24 | Answerable | 17 | C, C, C | 4;17;9 | 2 | 4;17;9 | 2 | 17;4;3 | 1 | 4;9;7 | 4 |

## Easy Read: per question

| ID | Answer Type | Gold Pages | Existing arm labels | bm25 top 3 | bm25 rank | same top 3 | same rank | desc top 3 | desc rank | nopics top 3 | nopics rank |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Answerable | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | P, I, I | 14;42;35 | 1 | 14;42;35 | 1 | 14;42;15 | 1 | 14;42;15 | 1 |
| 3 | Answerable | 12 | C, C, C | 12;43;2 | 1 | 12;43;34 | 1 | 12;43;34 | 1 | 12;43;34 | 1 |
| 4 | Answerable | 17 | I, I, I | 35;22;10 | 7 | 35;22;10 | 7 | 29;18;17 | 3 | 17;22;35 | 1 |
| 11 | Answerable | 21 | P, C, C | 21;42;24 | 1 | 21;42;24 | 1 | 21;42;24 | 1 | 21;42;24 | 1 |
| 14 | Near-miss | 13;36 | C, P, P | 21;36;33 | 2 | 21;36;33 | 2 | 36;21;18 | 1 | 36;21;18 | 1 |
| 17 | Near-miss | 37;38 | C, P, P | 37;42;2 | 1 | 37;42;1 | 1 | 37;38;42 | 1 | 37;38;42 | 1 |
| 19 | Answerable | 32 | P, P, P | 31;16;14 | 4 | 31;16;14 | 4 | 31;32;43 | 2 | 31;32;43 | 2 |
| 20 | Answerable | 17;27 | I, I, I | 27;41;14 | 1 | 27;41;14 | 1 | 27;41;1 | 1 | 27;41;1 | 1 |
| 25 | Answerable | 5 | I, I, I | 39;2;3 | 4 | 39;2;1 | 5 | 39;2;1 | 5 | 39;2;1 | 5 |
| 26 | Answerable | 41 | C, C, C | 24;41;39 | 2 | 24;41;39 | 2 | 24;41;39 | 2 | 24;41;39 | 2 |
| 27 | Near-miss | 39 | C, C, C | 39;22;26 | 1 | 39;22;26 | 1 | 39;44;22 | 1 | 39;44;22 | 1 |
| 28 | Answerable | 18;19;20;40 | P, P, P | 40;19;20 | 1 | 40;19;20 | 1 | 40;44;19 | 1 | 40;19;44 | 1 |
| 29 | Answerable | 23 | C, C, C | 23;22;39 | 1 | 23;22;39 | 1 | 23;34;10 | 1 | 23;10;39 | 1 |
| 30 | Near-miss | 17 | C, C, C | 17;23;16 | 1 | 17;23;16 | 1 | 17;23;16 | 1 | 17;23;16 | 1 |

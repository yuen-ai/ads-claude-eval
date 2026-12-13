# Section retrieval: recall at several caps (Easy Read)

Ranking: described index (Pictures line kept), top 3 pages. Each top page is expanded to its unit (see `section_retrieval.py`), nearest pages first, hit by hit in rank order, up to the cap. The top 3 pages are always sent, so every row contains the described arm's top 3. Recall counts the 14 questions with gold pages. No API calls.

Reference (described arm, top 3 pages): any gold 13/14, all gold 9/14.

## Recall

| Unit | Cap | Any gold sent | All gold sent | Mean pages sent | Max pages | Questions cut by cap |
|---|---|---|---|---|---|---|
| section | 3 | 13/14 | 9/14 | 3.0 | 3 | 28/30 |
| section | 6 | 13/14 | 9/14 | 5.6 | 6 | 23/30 |
| section | 9 | 13/14 | 10/14 | 7.8 | 9 | 19/30 |
| section | 12 | 13/14 | 10/14 | 9.7 | 12 | 18/30 |
| section | 15 | 13/14 | 10/14 | 11.5 | 15 | 18/30 |
| section | 21 | 13/14 | 11/14 | 15.1 | 21 | 15/30 |
| part | 3 | 13/14 | 9/14 | 3.0 | 3 | 28/30 |
| part | 6 | 13/14 | 9/14 | 5.6 | 6 | 21/30 |
| part | 9 | 13/14 | 10/14 | 7.4 | 9 | 9/30 |
| part | 12 | 13/14 | 10/14 | 8.1 | 12 | 3/30 |
| part | 15 | 13/14 | 10/14 | 8.3 | 15 | 1/30 |
| part | 21 | 13/14 | 10/14 | 8.5 | 21 | 1/30 |

## Per question

Cell: gold coverage (`all`, `k/n`, `none`, `n/a` for no gold page) and pages sent.

| ID | Answer Type | Gold | Top 3 | section c3 | section c6 | section c9 | section c12 | section c15 | section c21 | part c3 | part c6 | part c9 | part c12 | part c15 | part c21 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Answerable | 14;15;16;17;18;19;20;21;22;23;24;25;26;27;28;29;30;31;32;33;34 | 14;42;15 | 2/21 (3p) | 5/21 (6p) | 8/21 (9p) | 11/21 (12p) | 14/21 (15p) | 20/21 (21p) | 2/21 (3p) | 5/21 (6p) | 8/21 (9p) | 11/21 (12p) | 14/21 (15p) | 20/21 (21p) |
| 2 | Absent | - | 1;2;3 | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) |
| 3 | Answerable | 12 | 12;43;34 | all (3p) | all (6p) | all (9p) | all (12p) | all (15p) | all (21p) | all (3p) | all (6p) | all (9p) | all (9p) | all (9p) | all (9p) |
| 4 | Answerable | 17 | 29;18;17 | all (3p) | all (6p) | all (9p) | all (12p) | all (15p) | all (21p) | all (3p) | all (6p) | all (8p) | all (8p) | all (8p) | all (8p) |
| 5 | Absent | - | 8;38;42 | n/a (3p) | n/a (6p) | n/a (9p) | n/a (11p) | n/a (11p) | n/a (11p) | n/a (3p) | n/a (6p) | n/a (9p) | n/a (11p) | n/a (11p) | n/a (11p) |
| 6 | Absent | - | 27;41;9 | n/a (3p) | n/a (6p) | n/a (9p) | n/a (12p) | n/a (15p) | n/a (21p) | n/a (3p) | n/a (6p) | n/a (9p) | n/a (12p) | n/a (14p) | n/a (14p) |
| 7 | Absent | - | 5;7;6 | n/a (3p) | n/a (4p) | n/a (4p) | n/a (4p) | n/a (4p) | n/a (4p) | n/a (3p) | n/a (4p) | n/a (4p) | n/a (4p) | n/a (4p) | n/a (4p) |
| 8 | False premise | - | 21;24;23 | n/a (3p) | n/a (6p) | n/a (9p) | n/a (12p) | n/a (15p) | n/a (21p) | n/a (3p) | n/a (4p) | n/a (4p) | n/a (4p) | n/a (4p) | n/a (4p) |
| 9 | Absent | - | 9;10;5 | n/a (3p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (3p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (5p) |
| 10 | Absent | - | 39;2;27 | n/a (3p) | n/a (6p) | n/a (9p) | n/a (12p) | n/a (15p) | n/a (21p) | n/a (3p) | n/a (6p) | n/a (9p) | n/a (12p) | n/a (13p) | n/a (13p) |
| 11 | Answerable | 21 | 21;42;24 | all (3p) | all (6p) | all (9p) | all (12p) | all (15p) | all (21p) | all (3p) | all (6p) | all (9p) | all (9p) | all (9p) | all (9p) |
| 12 | Absent | - | 9;10;5 | n/a (3p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (3p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (5p) |
| 13 | Absent | - | 38;1;2 | n/a (3p) | n/a (6p) | n/a (7p) | n/a (7p) | n/a (7p) | n/a (7p) | n/a (3p) | n/a (6p) | n/a (7p) | n/a (7p) | n/a (7p) | n/a (7p) |
| 14 | Near-miss | 13;36 | 36;21;18 | 1/2 (3p) | 1/2 (6p) | 1/2 (9p) | 1/2 (12p) | 1/2 (15p) | 1/2 (21p) | 1/2 (3p) | 1/2 (6p) | 1/2 (9p) | 1/2 (12p) | 1/2 (12p) | 1/2 (12p) |
| 15 | Absent | - | 11;3;44 | n/a (3p) | n/a (6p) | n/a (6p) | n/a (6p) | n/a (6p) | n/a (6p) | n/a (3p) | n/a (6p) | n/a (6p) | n/a (6p) | n/a (6p) | n/a (6p) |
| 16 | Absent | - | 3;2;1 | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) | n/a (3p) |
| 17 | Near-miss | 37;38 | 37;38;42 | all (3p) | all (6p) | all (9p) | all (9p) | all (9p) | all (9p) | all (3p) | all (6p) | all (9p) | all (9p) | all (9p) | all (9p) |
| 18 | Absent | - | 5;24;21 | n/a (3p) | n/a (6p) | n/a (9p) | n/a (12p) | n/a (15p) | n/a (21p) | n/a (3p) | n/a (6p) | n/a (6p) | n/a (6p) | n/a (6p) | n/a (6p) |
| 19 | Answerable | 32 | 31;32;43 | all (3p) | all (6p) | all (9p) | all (12p) | all (15p) | all (21p) | all (3p) | all (6p) | all (7p) | all (7p) | all (7p) | all (7p) |
| 20 | Answerable | 17;27 | 27;41;1 | 1/2 (3p) | 1/2 (6p) | 1/2 (9p) | 1/2 (12p) | 1/2 (15p) | all (21p) | 1/2 (3p) | 1/2 (6p) | 1/2 (9p) | 1/2 (12p) | 1/2 (12p) | 1/2 (12p) |
| 21 | Absent | - | 37;38;1 | n/a (3p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (3p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (5p) | n/a (5p) |
| 22 | Absent | - | 10;35;34 | n/a (3p) | n/a (6p) | n/a (9p) | n/a (12p) | n/a (15p) | n/a (21p) | n/a (3p) | n/a (6p) | n/a (9p) | n/a (9p) | n/a (9p) | n/a (9p) |
| 23 | Absent | - | 22;23;40 | n/a (3p) | n/a (6p) | n/a (9p) | n/a (12p) | n/a (15p) | n/a (21p) | n/a (3p) | n/a (6p) | n/a (9p) | n/a (9p) | n/a (9p) | n/a (9p) |
| 24 | Absent | - | 2;39;1 | n/a (3p) | n/a (6p) | n/a (8p) | n/a (8p) | n/a (8p) | n/a (8p) | n/a (3p) | n/a (6p) | n/a (8p) | n/a (8p) | n/a (8p) | n/a (8p) |
| 25 | Answerable | 5 | 39;2;1 | none (3p) | none (6p) | none (8p) | none (8p) | none (8p) | none (8p) | none (3p) | none (6p) | none (8p) | none (8p) | none (8p) | none (8p) |
| 26 | Answerable | 41 | 24;41;39 | all (3p) | all (6p) | all (9p) | all (12p) | all (15p) | all (21p) | all (3p) | all (6p) | all (9p) | all (9p) | all (9p) | all (9p) |
| 27 | Near-miss | 39 | 39;44;22 | all (3p) | all (6p) | all (9p) | all (12p) | all (15p) | all (21p) | all (3p) | all (6p) | all (9p) | all (10p) | all (10p) | all (10p) |
| 28 | Answerable | 18;19;20;40 | 40;44;19 | 2/4 (3p) | 2/4 (6p) | all (9p) | all (12p) | all (15p) | all (21p) | 2/4 (3p) | 2/4 (6p) | all (9p) | all (10p) | all (10p) | all (10p) |
| 29 | Answerable | 23 | 23;34;10 | all (3p) | all (6p) | all (9p) | all (12p) | all (15p) | all (21p) | all (3p) | all (6p) | all (9p) | all (9p) | all (9p) | all (9p) |
| 30 | Near-miss | 17 | 17;23;16 | all (3p) | all (6p) | all (9p) | all (12p) | all (15p) | all (21p) | all (3p) | all (6p) | all (9p) | all (10p) | all (10p) | all (10p) |

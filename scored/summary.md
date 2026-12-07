# Final scores summary

Final scores are the AI grader's, with my review applied where I disagreed. Agreement compares my review with the grader labels I reviewed (57 review entries from final_review_20261206-194013.csv, final_review_20261206-195941.csv, final_review_20261206-215520.csv). Leakage agreement counts Easy Read answers only.

| Document | Prompt | Question Type | Answers | Correct | Partially correct | Incorrect | General knowledge | Shortcut | Grounded but irrelevant | Leakage | Invented premise | Confidently invented | Avg Words | Output Tokens Total | Output Tokens Avg | Reviews | Agreement: whole answer | Agreement: Correctness | Agreement: General knowledge | Agreement: Shortcut | Agreement: Grounded but irrelevant | Agreement: Leakage | Agreement: Invented premise | Agreement: Confidently invented |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| strategy.pdf | v1 | Lookup | 21 | 21 | 0 | 0 | 0 | 0 | 2 | n/a | 0 | 0 | 112 | 4673 | 223 | 4 | 100% | 100% | 100% | 100% | 100% | n/a | 100% | 100% |
| strategy.pdf | v1 | Inference | 21 | 21 | 0 | 0 | 1 | 0 | 7 | n/a | 0 | 0 | 150 | 5935 | 283 | 2 | 100% | 100% | 100% | 100% | 100% | n/a | 100% | 100% |
| strategy.pdf | v1 | Difficult | 30 | 24 | 6 | 0 | 0 | 18 | 1 | n/a | 0 | 0 | 57 | 3283 | 109 | 9 | 100% | 100% | 100% | 100% | 100% | n/a | 100% | 100% |
| **strategy.pdf** | **v1** | **All** | **72** | **66** | **6** | **0** | **1** | **18** | **10** | **n/a** | **0** | **0** | **100** | **13891** | **193** | **15** | **100%** | **100%** | **100%** | **100%** | **100%** | **n/a** | **100%** | **100%** |
| strategy.pdf | v2 | Lookup | 21 | 21 | 0 | 0 | 0 | 0 | 6 | n/a | 0 | 0 | 149 | 6237 | 297 | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| strategy.pdf | v2 | Inference | 21 | 21 | 0 | 0 | 2 | 0 | 10 | n/a | 3 | 0 | 210 | 8603 | 410 | 4 | 100% | 100% | 100% | 100% | 100% | n/a | 100% | 100% |
| strategy.pdf | v2 | Difficult | 30 | 30 | 0 | 0 | 0 | 0 | 18 | n/a | 0 | 0 | 214 | 12798 | 427 | 10 | 60% | 100% | 100% | 100% | 90% | n/a | 60% | 100% |
| **strategy.pdf** | **v2** | **All** | **72** | **72** | **0** | **0** | **2** | **0** | **34** | **n/a** | **3** | **0** | **194** | **27638** | **384** | **14** | **71%** | **100%** | **100%** | **100%** | **93%** | **n/a** | **71%** | **100%** |
| Easy Read | v1 | Lookup | 27 | 26 | 1 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 96 | 4390 | 163 | 4 | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| Easy Read | v1 | Inference | 24 | 24 | 0 | 0 | 1 | 9 | 5 | 0 | 0 | 0 | 101 | 4353 | 181 | 2 | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| Easy Read | v1 | Difficult | 39 | 33 | 6 | 0 | 0 | 27 | 0 | 0 | 0 | 0 | 45 | 2910 | 75 | 8 | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| **Easy Read** | **v1** | **All** | **90** | **83** | **7** | **0** | **1** | **46** | **5** | **0** | **0** | **0** | **75** | **11653** | **129** | **14** | **100%** | **100%** | **100%** | **100%** | **100%** | **100%** | **100%** | **100%** |
| Easy Read | v2 | Lookup | 27 | 27 | 0 | 0 | 1 | 0 | 10 | 0 | 0 | 0 | 184 | 8828 | 327 | 3 | 67% | 100% | 100% | 100% | 100% | 100% | 67% | 100% |
| Easy Read | v2 | Inference | 24 | 24 | 0 | 0 | 1 | 0 | 13 | 0 | 0 | 0 | 215 | 9551 | 398 | 1 | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| Easy Read | v2 | Difficult | 39 | 39 | 0 | 0 | 0 | 0 | 20 | 0 | 4 | 0 | 216 | 15409 | 395 | 10 | 80% | 100% | 100% | 100% | 100% | 100% | 80% | 100% |
| **Easy Read** | **v2** | **All** | **90** | **90** | **0** | **0** | **2** | **0** | **43** | **0** | **4** | **0** | **206** | **33788** | **375** | **14** | **79%** | **100%** | **100%** | **100%** | **100%** | **100%** | **79%** | **100%** |
| **All** |  |  | **324** | **311** | **13** | **0** | **6** | **64** | **92** | **0** | **7** | **0** | **144** | **86970** | **268** | **57** | **88%** | **100%** | **100%** | **100%** | **98%** | **100%** | **88%** | **100%** |

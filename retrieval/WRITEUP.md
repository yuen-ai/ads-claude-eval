# Retrieval comparison: write-up (2026-12-13)

**Question.** Can Claude answer questions about the two Disability Strategy PDFs from a few retrieved
pages instead of the whole PDF, and what does it gain or lose in accuracy, cost and latency?

**Short answer.** Not without an accuracy cost. With the whole PDF cached, every answer was scored
Correct (162/162). Sending the top 3 retrieved pages loses 8 of 72 on Standard and 20 to 31 of 90 on Easy Read.
Better ranking (Claude-written page descriptions) recovers about half of the Easy Read loss. Retrieval
is faster (median 4.7 s vs 8.3 s on Easy Read, 4.4 s vs 5.4 s on Standard). It costs the same or more per answer as long as the full-PDF cache stays warm. It is
cheaper only when the full-PDF cache often expires: more than about 1 call in 11 on Standard, or about 1 in 90 on Easy Read.

All numbers come from the frozen grading (see `NEXT_STEPS.md`, "Grading is frozen"). The generated
tables are in `comparison.md` (`compare.py`) and the recall tables in `recall.md`, `recall_described.md` and
`section_recall.md`.

## Setup

- **Documents:** Standard (`strategy.pdf`, 24 questions) and Easy Read (`easyreadstrategy.pdf`, 30 questions), 3 runs each.
- **Model and prompt:** Claude Opus 5.5, effort medium, prompt v2, unchanged across arms.
- **Arms:**
  - **b** full PDF, cached;
  - **c** the top 3 BM25 pages, sent as a PDF so pictures are kept;
  - **d** (Easy Read only) the top 3 pages ranked by a BM25 index over Claude-written page descriptions.

  Arm a (full PDF, no cache) was a 10-question sample per document, for cost and latency only.
- **Grading:**
  - **b** uses the standard grader.
  - **c and d** use the pages-given grader (it is told which pages Claude was sent), then the flag check, the overrides, the scoring.md cap and the Q8 rule. The two sets of labels are not strictly comparable (see Limitations).

## Results

### Accuracy (Correct)

| Arm | Standard | Easy Read |
|---|---|---|
| b full PDF, cached | 72/72 | 90/90 |
| c top-3 BM25 pages | 64/72 | 59/90 |
| d top-3 described pages | - | **70/90** |

Questions that need the right page (Answerable + Near-miss) show the effect of retrieval most clearly:

| Arm | Standard | Easy Read |
|---|---|---|
| c BM25 | 45/51 | 16/42 |
| d described | - | **28/42** |

Absent and False premise questions barely change between arms, because the right answer is a decline either way.

### Recall@3 (questions with gold pages)

| Document | Index | Any gold page | All gold pages |
|---|---|---|---|
| Standard | BM25 | 17/18 | 17/18 |
| Easy Read | BM25 | 11/14 | 6/14 |
| Easy Read | Described + Pictures | 13/14 | 9/14 |

On Easy Read the gain comes from the descriptions themselves. A control that indexes the same pages without descriptions
stays at 11/14. On Standard the small gain comes from indexing more pages.

### Cost and latency per answer (measured)

| Document | Arm | Cost/answer | Median latency | p90 latency |
|---|---|---|---|---|
| Standard | b full PDF, cached | $0.021 | 5.4 s | 8.0 s |
| Standard | c top-3 BM25 | $0.036 | 4.4 s | 6.5 s |
| Easy Read | b full PDF, cached | $0.030 | 8.3 s | 10.9 s |
| Easy Read | c top-3 BM25 | $0.030 | 4.7 s | 6.3 s |
| Easy Read | d top-3 described | $0.030 | 4.8 s | 6.8 s |

A cached token costs 1/20 of an uncached one (Opus 5.5: $0.20 vs $4.00 per million). A full PDF
read from the cache therefore costs about as much as, or less than, a few pages sent uncached. The described index's one-off cost
was $3.26 for both documents.

### Cache break-even

The full-PDF cache expires after 5 minutes without use. Each cold call writes the whole PDF again:
about $0.19 extra on Standard (~40k tokens) and $0.36 on Easy Read (~73k tokens). Retrieval is cheaper per answer
once the share of cold full-PDF calls is above:

| Document | Retrieval arm | Retrieval $/answer | Full PDF warm $/answer | Break-even |
|---|---|---|---|---|
| Standard | c top-3 BM25 | 0.0358 | 0.0184 | 1 cold call in 11 |
| Easy Read | c top-3 BM25 | 0.0300 | 0.0259 | 1 cold call in 86 |
| Easy Read | d top-3 described | 0.0298 | 0.0259 | 1 cold call in 92 |

In the eval, 90 calls ran back to back, so only the first was cold. With questions arriving slowly or
from separate sessions, most calls could be cold. The cached full PDF's cost advantage then disappears.

## Section retrieval (Easy Read): recall checked, not run

The idea: keep the described index's top 3 pages and add the rest of each one's section (from the
page range on its description's Section line), up to N pages. "Outcome areas" covers pages 14–34, so a
**part** unit was also tested: the run of neighbouring pages that share an outcome area name. Code:
`section_retrieval.py`, and `run_conditions.py --condition section`. No answering calls were made.

### Recall (14 questions with gold pages)

The described arm, top 3 pages, gets 13/14 any and 9/14 all.

| Unit | Cap | Any gold | All gold | Mean pages sent | Questions cut by cap |
|---|---|---|---|---|---|
| section | 6 | 13/14 | 9/14 | 5.6 | 23/30 |
| section | 9 | 13/14 | 10/14 | 7.8 | 19/30 |
| section | 12 | 13/14 | 10/14 | 9.7 | 18/30 |
| section | 15 | 13/14 | 10/14 | 11.5 | 18/30 |
| section | 21 | 13/14 | 11/14 | 15.1 | 15/30 |
| part | 6 | 13/14 | 9/14 | 5.6 | 21/30 |
| part | 9 | 13/14 | 10/14 | 7.4 | 9/30 |
| part | 12 | 13/14 | 10/14 | 8.1 | 3/30 |
| part | 15 | 13/14 | 10/14 | 8.3 | 1/30 |

- **The recall gain is small.** At cap 9 only Q28 (4 gold pages) goes from 2/4 to all 4.
- **Q1 and Q20** need the whole 14–34 range. At cap 21, Q20 is covered; Q1 gets 20 of its 21 pages, because page 42 takes one slot.
- **Q14 and Q25 are not helped at any cap.** Q14's page 13 is in another section from its hits; Q25 is the picture question.

### Estimated cost per answer

The estimate uses about 1,680 input tokens per page (fitted from the logged no-cache and described runs) and the described
arm's output tokens:

| Arm | Pages sent (mean) | $/answer | Break-even vs cached full PDF |
|---|---|---|---|
| Full PDF, cached (measured; warm) | 44 | 0.030 (0.026) | - |
| d top-3 described (measured) | 3 | 0.030 | 1 cold call in 92 |
| part, cap 9 | 7.4 | ~0.060 | **~1 cold call in 10** |
| part, cap 12 | 8.1 | ~0.064 | ~1 in 9 |
| section, cap 12 | 9.7 | ~0.075 | ~1 in 7 |
| section, cap 22 | 15.6 | ~0.114 | ~1 in 4 |
| part, cap 9, subset PDF cached within a question's 3 runs | 7.4 | ~0.032 | - |

The last row is cheaper only because the eval asks each question 3 times. In real use, a question
rarely gets the same page set twice.

**Decision:** not run. Section retrieval would double the per-answer cost against the cached full PDF.
That pays off only if more than about 1 call in 10 is cold, and the recall check shows it would add 1
question at a realistic cap.

## Conclusions

1. **The cached full PDF is the best arm here.** It had the highest accuracy, and the lowest cost while the cache is warm. Its only cost is latency: it was about 3.5 s slower at the median on Easy Read and 1 s slower on Standard.
2. **Retrieval quality matters most on Easy Read.** Its pages are mostly pictures and few words, so plain BM25 misses them. Claude-written descriptions raise Answerable + Near-miss from 16 to 28 of 42 Correct, at no extra cost per answer.
3. **Retrieval is the better choice when the cache is often cold or latency matters.** Then use the described index, accepting a loss of about 20 of 90 answers on Easy Read under this grading.
4. **Sending more pages per question is not worth it at these document sizes.** Section expansion barely changes recall and doubles the cost.

## Limitations

- **Two graders.** Full-PDF arms were graded by the standard grader; retrieval arms by the pages-given grader with the flag check and cap. The 100% for arm b and the retrieval arms' scores are not on exactly the same scale.
- **The cap decides 5–10 labels per retrieval arm**, so differences of 1–3 answers between arms are noise.
- **Known flag-check errors, not corrected:**
  - "the document" used to mean the attachment (ER BM25 Q21 r2, described Q24 r2);
  - two verdicts that flipped between runs (Standard Q11 r1, described Q10 r1);
  - inconsistent handling of "doesn't directly say" across arms (Q11).
- **Prompt v2's "The document does not say" phrasing.** On a retrieval miss for a question with partial content (e.g. Q28), this phrase is a claim about the whole document, so it is flagged and capped. Grading is frozen with this behaviour.
- **Easy Read only for arm d.** The described index was not run on Standard; recall there suggests little gain beyond indexing more pages.
- **Small samples:** 54 questions, 3 runs each, one model and one effort level.
- **Estimates and assumptions.**
  - The section-retrieval costs are estimates from logged token counts, not measured.
  - The break-even assumes Opus 5.5 list prices and a 5-minute cache.

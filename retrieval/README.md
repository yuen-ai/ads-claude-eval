# Retrieval comparison

Compares answering from the full PDF with answering from the top 3 BM25-ranked PDF pages.
Prompt v2, the grader and `scoring.md` are reused unchanged. Nothing outside this folder is modified,
except `requirements.txt` (added `pypdf`).

| Arm | Claude gets | Source |
|---|---|---|
| a0 | full PDF, cached | existing `results/*prompt_v2*` and `scored/` (accuracy only) |
| a | full PDF, no cache | `run_conditions.py --condition nocache` |
| b | full PDF, cached (as `run_eval.py`) | `--condition cached` |
| c | PDF of the top 3 BM25 pages, in document order | `--condition retrieval` |

Retrieval ranks pages by their extracted text (plus section titles from the contents page), but sends
the pages themselves, so Claude sees the pictures. The grader always grades against the full PDF.

## Files
- `pages.py`: builds the page index and `index/extraction_report.md` (per-page flags and the BM25 top 3 for every question). No API calls.
- `retrieve.py`: BM25 ranking (`rank_bm25`) and subset-PDF building (`pypdf`).
- `run_conditions.py`: answers the questions for one arm and logs input, cache-write, cache-read and output tokens, latency, request ID, retrieved pages and gold-page hits.
- `score_conditions.py`: grades with `score_eval.py` and writes to `retrieval/scored/`.
- `compare.py`: writes `comparison.csv` and `comparison.md`: the cached arm from `scored/`, the retrieval arms (BM25, described) from the frozen `scored_pages_given/`, and the cache break-even.
- `section_retrieval.py`: section/part expansion of the described index's top pages; recall at several caps (`section_recall.md`) and a cost estimate. No API calls. The `section` condition in `run_conditions.py` uses it (not run).
- `WRITEUP.md`: the write-up of the comparison, from the frozen numbers.
- `describe.py`: Claude-written page descriptions (`index/<doc>_descriptions.jsonl`) and `DescribedPageRetriever`.
- `recall_described.py`: writes `recall_described.md`: recall of the described index next to BM25 and a same-pages control. No API calls.
- `score_conditions.py --pages-given`: grader told which pages Claude was sent; writes `scored_pages_given/`, then applies `grade_overrides.csv` and the scoring.md cap. See `NEXT_STEPS.md` for status and open decisions.
- `recall.py`: writes `recall.md`: recall@3 per document (any and all gold pages retrieved), questions with more than 3 gold pages, and the best gold page's rank for each answer not scored Correct. No API calls.
- `question_subtypes.csv`: answer type (Answerable / Absent / Near-miss / False premise) per question, and gold-page overrides where Source is blank or incomplete.

## Run (from the repo root)
```
./.venv/bin/python retrieval/pages.py
for doc in strategy.pdf easyreadstrategy.pdf; do
  for c in nocache cached retrieval; do
    ./.venv/bin/python retrieval/run_conditions.py --condition $c --document $doc
  done
done
./.venv/bin/python retrieval/score_conditions.py --all
./.venv/bin/python retrieval/compare.py
./.venv/bin/python retrieval/recall.py
```
To try a few questions first: `--ids 1,4,2,8,9 --runs 1`, then `compare.py --files ... --out comparison_test`.

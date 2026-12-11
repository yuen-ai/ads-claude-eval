"""Grade retrieval-comparison results with the existing grader (score_eval.py), unchanged.

The grader always gets the full PDF and scoring.md, whatever the condition, so an answer that
misses information on a page the retriever didn't fetch is scored as missing it.

Usage (from the repo root):
    ./.venv/bin/python retrieval/score_conditions.py retrieval/results/results_..._retrieval_strategy.csv [...]
    ./.venv/bin/python retrieval/score_conditions.py --all      # every results file not yet scored (skips nocache)

Writes retrieval/scored/<results name>_scored.csv. Nothing under the top-level scored/ is touched.
"""

import argparse
from pathlib import Path

import anthropic
from dotenv import load_dotenv

from common import RESULTS_DIR, ROOT, SCORED_DIR
import score_eval

# score_file() writes to score_eval.SCORED_DIR: point it at this folder so the original scored/ is untouched.
score_eval.SCORED_DIR = SCORED_DIR


def main() -> None:
    parser = argparse.ArgumentParser(description="Grade retrieval-comparison results files")
    parser.add_argument("results", nargs="*", help="Results files (paths)")
    parser.add_argument("--all", action="store_true", help="Grade every file in retrieval/results not yet graded")
    parser.add_argument("--rules", default=str(ROOT / "scoring.md"))
    args = parser.parse_args()

    if args.all:
        # Arm a (nocache) is for cost and latency only, so it is not graded.
        paths = [p for p in sorted(RESULTS_DIR.glob("results_*.csv"))
                 if "_nocache_" not in p.name and not (SCORED_DIR / f"{p.stem}_scored.csv").exists()]
    else:
        paths = [Path(p).resolve() for p in args.results]
    if not paths:
        parser.error("no results files to grade")

    load_dotenv(ROOT / ".env")
    client = anthropic.Anthropic()
    SCORED_DIR.mkdir(exist_ok=True)
    usage = score_eval.new_usage()
    for path in paths:
        score_eval.score_file(client, path, None, usage, Path(args.rules))
    score_eval.print_usage("\nGrader tokens this run", usage)


if __name__ == "__main__":
    main()

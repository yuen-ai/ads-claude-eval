"""Count the tokens in every saved Claude answer, with the free token-counting endpoint.

Usage:
    python count_output_tokens.py            # count answers not already in scored/output_tokens.csv
    python count_output_tokens.py --recount  # count every answer again

Each answer is counted as the content of one user message with claude-opus-5-5, the model that
wrote the answers. A message adds a small fixed overhead, so the count of a one-word message is
subtracted from each answer's count. Writes scored/output_tokens.csv; summarize_scores.py adds
the totals and averages to the summary.
"""

import argparse
from pathlib import Path

import anthropic
from dotenv import load_dotenv

from score_eval import HERE, MAIN_RESULTS_FILES, RESULTS_DIR, SCORED_DIR, read_csv, write_csv

MODEL = "claude-opus-5-5"
ONE_WORD = "Hello"
OUT_PATH = SCORED_DIR / "output_tokens.csv"
COLUMNS = ["Results File", "ID", "Run", "Output tokens"]


def count(client: anthropic.Anthropic, text: str) -> int:
    return client.messages.count_tokens(
        model=MODEL, messages=[{"role": "user", "content": text}],
    ).input_tokens


def main() -> None:
    parser = argparse.ArgumentParser(description="Count tokens in every saved Claude answer")
    parser.add_argument("--recount", action="store_true", help="Count every answer again")
    args = parser.parse_args()

    load_dotenv(HERE / ".env")
    # Token counting has its own rate limit: allow more retries than the default 2.
    client = anthropic.Anthropic(max_retries=6)

    done = {}
    if OUT_PATH.is_file() and not args.recount:
        _, rows = read_csv(OUT_PATH)
        done = {(r["Results File"], r["ID"], r["Run"]): r for r in rows}

    overhead = count(client, ONE_WORD)
    print(f"Overhead (one-word message {ONE_WORD!r}): {overhead} tokens")

    out = []
    for name in MAIN_RESULTS_FILES:
        _, rows = read_csv(RESULTS_DIR / name)
        counted = 0
        for r in rows:
            key = (name, r["ID"].strip(), r["Run"].strip())
            if key in done:
                out.append(done[key])
                continue
            answer = r["Claude Answer"]
            # The endpoint rejects empty content; an empty answer has no tokens.
            tokens = count(client, answer) - overhead if answer.strip() else 0
            out.append(dict(zip(COLUMNS, [*key, tokens])))
            counted += 1
        print(f"{name}: {len(rows)} answers ({counted} counted now)")

    SCORED_DIR.mkdir(exist_ok=True)
    write_csv(OUT_PATH, COLUMNS, out)
    total = sum(int(r["Output tokens"]) for r in out)
    print(f"Saved {OUT_PATH}: {len(out)} answers, {total:,} tokens")


if __name__ == "__main__":
    main()

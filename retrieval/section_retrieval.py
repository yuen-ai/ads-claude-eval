"""Section retrieval: rank pages with the described index, then send each top page's whole section.

For each of the top K pages (described index, Pictures line kept), the page range of its section is
read from the Section line of that page's description. Two section units:
    section  the range on the Section line as written, e.g. "Outcome areas (pages 14-34)"
    part     for a page inside a divided section ("Outcome areas > Getting support"), the run of
             consecutive pages, inside that range, that share a part name with it; else the same as section

Pages sent, capped at N:
    1. the top K pages themselves (so the set always contains the described arm's top K);
    2. then, hit by hit in rank order, the pages of its unit nearest the hit first, until N is reached.
A unit larger than the room left is cut to the pages nearest the hit. The pages are sent in document order.

Usage (from the repo root; no API calls):
    ./.venv/bin/python retrieval/section_retrieval.py                       # recall at several caps -> section_recall.md
    ./.venv/bin/python retrieval/section_retrieval.py --estimate --unit part --cap 9
"""

import argparse
import csv
import re
import statistics

from common import DOC_LABELS, DOCUMENTS, RESULTS_DIR, RETRIEVAL_DIR, ROOT, TOP_K, gold_pages, load_subtypes
from describe import DescribedPageRetriever, load_descriptions
from recall import markdown_table
from retrieve import Retrieved
from score_eval import read_csv

DOC = "easyreadstrategy.pdf"
UNITS = ["section", "part"]
CAPS = [3, 6, 9, 12, 15, 21]
PRICE = {"input": 4.00, "cache_write": 5.00, "cache_read": 0.20, "output": 20.00}  # Opus 5.5, $/MTok

SECTION_LINE = re.compile(r"^Section: (.+?) \(pages? (\d+)(?:[-–](\d+))?\)\.")


def parse_sections(doc: str) -> dict[int, dict]:
    """Per PDF page: section name, part names (lower case) and the section's page range, from its description."""
    out = {}
    for page, rec in load_descriptions(doc).items():
        m = SECTION_LINE.match(rec["description"].strip().splitlines()[0].strip())
        name, lo, hi = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
        section, _, parts = name.partition(" > ")
        out[page] = {"section": section.strip(), "parts": {p.strip().lower() for p in parts.split(";") if p.strip()},
                     "range": (lo, hi)}
    return out


def section_problems(sections: dict[int, dict]) -> list[str]:
    """Pages whose range doesn't contain them, or that disagree with another page of the same range."""
    problems = []
    for page, s in sorted(sections.items()):
        lo, hi = s["range"]
        if not lo <= page <= hi:
            problems.append(f"page {page}: range {lo}-{hi} does not contain the page")
        for other in range(lo, hi + 1):
            if other in sections and sections[other]["range"] != s["range"]:
                problems.append(f"page {page} says {lo}-{hi}, page {other} says "
                                f"{sections[other]['range'][0]}-{sections[other]['range'][1]}")
                break
    return problems


def unit_pages(sections: dict[int, dict], page: int, unit: str) -> list[int]:
    lo, hi = sections[page]["range"]
    parts = sections[page]["parts"]
    if unit == "section" or not parts:
        return list(range(lo, hi + 1))
    run = [page]
    for step in (-1, 1):
        p = page + step
        while lo <= p <= hi and p in sections and sections[p]["parts"] & parts:
            run.append(p)
            p += step
    return sorted(run)


class SectionRetriever:
    def __init__(self, doc: str, unit: str = "part", cap: int = 9, k: int = TOP_K):
        if unit not in UNITS:
            raise ValueError(f"unit must be one of {UNITS}")
        self.ranker = DescribedPageRetriever(doc, pictures=True)
        self.sections = parse_sections(doc)
        self.unit, self.cap, self.k = unit, cap, min(k, cap)

    @property
    def settings(self) -> str:
        return f"unit={self.unit};cap={self.cap};k={self.k}"

    def retrieve(self, question: str) -> tuple[Retrieved, list[int], bool]:
        """(top-K hits, pages to send in document order, whether the cap cut a unit short)."""
        hits = self.ranker.retrieve(question, self.k)
        sent = list(hits.pages)
        truncated = False
        for hit in hits.pages:
            unit = sorted(unit_pages(self.sections, hit, self.unit), key=lambda p: (abs(p - hit), p))
            for p in unit:
                if p in sent:
                    continue
                if len(sent) >= self.cap:
                    truncated = True
                    break
                sent.append(p)
        return hits, sorted(sent), truncated


def recall_report(caps: list[int]) -> None:
    subtypes = load_subtypes()
    _, questions = read_csv(ROOT / DOCUMENTS[DOC])
    sections = parse_sections(DOC)
    problems = section_problems(sections)

    summary, per_q = [], {}
    for unit in UNITS:
        for cap in caps:
            r = SectionRetriever(DOC, unit, cap)
            n = any_hit = all_hit = truncated = 0
            sizes = []
            for q in questions:
                qid = q["ID"].strip()
                hits, sent, cut = r.retrieve(q["Question"])
                sizes.append(len(sent))
                truncated += cut
                gold = gold_pages(DOC, q, subtypes)
                row = per_q.setdefault(qid, {"ID": qid, "Answer Type": subtypes[(DOC, qid)]["Answer Type"],
                                             "Gold": ";".join(map(str, gold)) or "-",
                                             "Top 3": ";".join(map(str, hits.pages))})
                if gold:
                    n += 1
                    a, b = bool(set(gold) & set(sent)), set(gold) <= set(sent)
                    any_hit += a
                    all_hit += b
                    mark = "all" if b else f"{len(set(gold) & set(sent))}/{len(gold)}" if a else "none"
                else:
                    mark = "n/a"
                row[f"{unit} c{cap}"] = f"{mark} ({len(sent)}p)"
            summary.append({
                "Unit": unit, "Cap": cap,
                "Any gold sent": f"{any_hit}/{n}", "All gold sent": f"{all_hit}/{n}",
                "Mean pages sent": f"{statistics.mean(sizes):.1f}", "Max pages": max(sizes),
                "Questions cut by cap": f"{truncated}/{len(questions)}",
            })

    md = ["# Section retrieval: recall at several caps (Easy Read)", "",
          "Ranking: described index (Pictures line kept), top 3 pages. Each top page is expanded to its unit "
          "(see `section_retrieval.py`), nearest pages first, hit by hit in rank order, up to the cap. "
          "The top 3 pages are always sent, so every row contains the described arm's top 3. "
          "Recall counts the 14 questions with gold pages. No API calls.", "",
          "Reference (described arm, top 3 pages): any gold 13/14, all gold 9/14.", ""]
    if problems:
        md += ["Section-line inconsistencies (the hit page's own line is used):", ""] + [f"- {p}" for p in problems] + [""]
    md += ["## Recall", ""] + markdown_table(summary, list(summary[0])) + [""]
    cols = ["ID", "Answer Type", "Gold", "Top 3"] + [f"{u} c{c}" for u in UNITS for c in caps]
    md += ["## Per question", "",
           "Cell: gold coverage (`all`, `k/n`, `none`, `n/a` for no gold page) and pages sent.", ""]
    md += markdown_table([per_q[k] for k in sorted(per_q, key=int)], cols) + [""]

    out = RETRIEVAL_DIR / "section_recall.md"
    out.write_text("\n".join(md), encoding="utf-8")
    print("\n".join(markdown_table(summary, list(summary[0]))))
    if problems:
        print("\nSection-line inconsistencies:\n" + "\n".join(f"- {p}" for p in problems))
    print(f"\nSaved {out}")


def latest(condition: str, doc: str):
    files = sorted(RESULTS_DIR.glob(f"results_*_{condition}_{doc.removesuffix('.pdf')}.csv"))
    with open(files[-1], encoding="utf-8-sig", newline="") as f:
        return files[-1].name, [r for r in csv.DictReader(f) if r.get("Stop Reason") != "error"]


def estimate(unit: str, cap: int, runs: int, grading: float) -> None:
    """Answering cost from logged usage: per-page tokens fitted from the nocache (all 44 pages) and described
    (3 pages) runs, which answer the same questions; output tokens from the described run."""
    _, questions = read_csv(ROOT / DOCUMENTS[DOC])
    r = SectionRetriever(DOC, unit, cap)
    sent = {q["ID"].strip(): len(r.retrieve(q["Question"])[1]) for q in questions}

    full_name, full = latest("nocache", DOC)
    desc_name, desc = latest("described", DOC)
    full_in = {x["ID"].strip(): int(x["Input Tokens"]) for x in full}
    desc_in = {x["ID"].strip(): int(x["Input Tokens"]) for x in desc}
    both = sorted(set(full_in) & set(desc_in), key=int)
    per_page = statistics.mean((full_in[i] - desc_in[i]) / (44 - 3) for i in both)
    out_tok = statistics.mean(int(x["Output Tokens"]) for x in desc)
    p90_out = sorted(int(x["Output Tokens"]) for x in desc)[int(0.9 * len(desc))]

    cost = 0.0
    tokens_in = []
    for qid, n in sent.items():
        base = desc_in.get(qid, statistics.mean(desc_in.values()))
        tin = base + per_page * (n - 3)
        tokens_in.append(tin)
        cost += runs * (tin * PRICE["input"] + out_tok * PRICE["output"]) / 1e6
    desc_cost = sum((int(x["Input Tokens"]) * PRICE["input"] + int(x["Output Tokens"]) * PRICE["output"]) / 1e6
                    for x in desc)
    print(f"Unit {unit}, cap {cap}: {len(questions)} questions x {runs} runs = {len(questions) * runs} calls, "
          f"mean {statistics.mean(sent.values()):.1f} pages sent")
    print(f"  ~{per_page:,.0f} input tokens per page (fitted from {full_name} and {desc_name}, {len(both)} questions)")
    print(f"  mean input ~{statistics.mean(tokens_in):,.0f} tokens/call; output {out_tok:,.0f} mean, {p90_out:,} p90 "
          f"(described run, thinking included)")
    print(f"  answering ~${cost:.2f} (described arm, 3 pages, cost ${desc_cost:.2f}); "
          f"grading ~${grading:.2f} (described arm's pages-given grading); total ~${cost + grading:.2f}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Section-retrieval recall and cost estimate (no API calls)")
    parser.add_argument("--caps", default=",".join(map(str, CAPS)))
    parser.add_argument("--estimate", action="store_true")
    parser.add_argument("--unit", choices=UNITS, default="part")
    parser.add_argument("--cap", type=int, default=9)
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--grading", type=float, default=1.22, help="Grading cost to add ($)")
    args = parser.parse_args()
    if args.estimate:
        estimate(args.unit, args.cap, args.runs, args.grading)
    else:
        recall_report([int(c) for c in args.caps.split(",")])


if __name__ == "__main__":
    main()

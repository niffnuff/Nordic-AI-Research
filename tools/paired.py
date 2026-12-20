#!/usr/bin/env python3
"""Summarize matched binary outcomes for two variants using Python 3.9+.

Run python3 tools/paired.py scores.csv
Exact CSV header and synthetic example (1 means pass, 0 means fail)

case,seed,metric,baseline,candidate
s01,42,speaker,0,1
s02,42,speaker,1,1
s03,42,speaker,1,0

Use one row per case, seed and metric. Include the ending condition in
the case ID. Use identical input and sampling settings for each pair.
Keep names and rubric definitions in the study report. Report failures
to generate separately. Verify coverage against the planned case list
before running. The tool cannot detect pairs missing from both arms.
Counts describe the sample. Repeated seeds within a scene are clustered.
"""
import csv
import re
import sys
from collections import Counter, defaultdict


def summarize(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, []) != "case,seed,metric,baseline,candidate".split(","):
        raise ValueError("expected case,seed,metric,baseline,candidate")
    counts = defaultdict(Counter)
    seen = set()
    for i, row in enumerate(rows, 2):
        if len(row) != 5 or any(not re.fullmatch(r"[A-Za-z0-9_.-]+", x)
                                for x in row[:3]):
            raise ValueError(f"invalid row or identifier on row {i}")
        case, seed, metric, before, after = row
        key = case, seed, metric
        if key in seen:
            raise ValueError(f"duplicate pair on row {i}")
        if before not in {"0", "1"} or after not in {"0", "1"}:
            raise ValueError(f"expected binary scores on row {i}")
        seen.add(key)
        counts[metric][before + after] += 1
    if not seen:
        raise ValueError("no pairs")
    yield "| Metric | Pairs | Baseline pass | Candidate pass | Gained | Lost | Both pass | Both fail | Change (pp) |"
    yield "|---|---:|---:|---:|---:|---:|---:|---:|---:|"
    for metric, c in sorted(counts.items()):
        n = sum(c.values())
        gain, loss, both, neither = (c[k] for k in ("01", "10", "11", "00"))
        delta = 100 * (gain - loss) / n
        yield (f"| {metric} | {n} | {both + loss} | {both + gain} | "
               f"{gain} | {loss} | {both} | {neither} | {delta:+.2f} |")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as stream:
            print("\n".join(summarize(stream)))
    except (ValueError, csv.Error, OSError) as exc:
        sys.exit(str(exc))

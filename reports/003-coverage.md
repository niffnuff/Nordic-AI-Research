# Every intervention count changed. Eleven of twelve texts stayed the same.

NAR-003 supplement · 20 December 2026 · [Data](../data/coverage-003.json) · [Main study](003-archive.md)

In V2368 versus V2369, the recorded number of interventions changed in **12 of 12** matched rows. Only **one** generated text changed. In another pair all twelve texts changed. Neither observation tells us whether the writing improved.

## Five comparisons from the later runs

The archive scan found 201 pairs of runs with exact matches across the seven input fields checked by the local comparison process. Of these, 91 pairs started after V2249. The table shows five selected pairs to illustrate the range. Matched inputs do not guarantee identical weights, runtime or a single isolated change.

| Runs | Matched rows | Text changed | Text identical | Explicitly capped per arm |
|---|---:|---:|---:|---:|
| V2249 / V2250 | 32/32 | 10/32 | 22/32 | 0/32 |
| V2253 / V2254 | 12/12 | 12/12 | 0/12 | 0/12 |
| V2357 / V2358 | 12/12 | 0/12 | 12/12 | 0/12 |
| V2368 / V2369 | 12/12 | 1/12 | 11/12 | 0/12 |
| V2387 / V2388 | 26/26 | 10/26 | 16/26 | 0/26 |

V2249 appears twice in this study. The main article reports 40 outputs against the original reference. The 32 matched rows here compare V2249 against its rotation control V2250. The comparison and denominator both changed. They cannot be combined. In V2387 versus V2388, output token counts differed in 10/26 and intervention counts differed in 4/26. The totals alone do not identify their overlap.

## What the archive scan covered

The earlier index contained 1,260 distinct result file hashes. The local archive extension through V2388 added 1,818, bringing the union to 3,078. We read all 1,818 additions by machine and found 228 distinct record layouts. A file hash identifies content. One experiment can leave several files.

| Family | Additional files |
|---|---:|
| Generation wrappers | 875 |
| Execution receipts | 108 |
| Retrieval probes | 31 |
| Graft validation | 178 |
| Coordinator evaluations | 46 |
| Training and other diagnostics | 580 |
| **Total** | **1,818** |

The scan examined 29 ZIP archives. A follow-up streamed all six large entries skipped on the first pass and verified their CRCs. The 247,926,098 bytes were model or adapter binaries. No models were loaded for that check.

## Why we cannot count rejections from a flag

Where an acceptance field was present, it was false in 723/723 quality records, 267/267 learning records and 56/56 architecture records. These fields can overlap. A false value alone cannot distinguish an unresolved assessment from a reviewed rejection. Across 876 version directories the review found 337 decision files. All 337 recorded an instruction to execute with the outcome still unresolved. Treating them as final verdicts would overstate what we know.

## How we caught four missing results

A first pass over 1,858 terminal attempts produced 1,858 private drafts. Fifty failed attempts and nine completed attempts lacked an exact result match. Four completed diagnostics had saved measurements in an alternative result format. We recovered those four and kept results from different attempts separate. **Five completed and fifty failed attempts still lack an exact local result match.** Missing fields are marked in their drafts.

The next observed result, V2389, received a draft after the inventory cutoff. Replaying all 1,859 drafts produced zero rewrites and zero errors. This verifies recovery and replay on the observed records. It does not test a full machine restart.

## Limits

This inventory covers available local mirrors. The comparison table summarizes archived records without publishing the private inputs or texts. We did not grade every output for literary quality. Counts of interventions, changed texts and accepted outputs answer different questions. The [publication review guide](../docs/publication-review.md) explains how we separate them.

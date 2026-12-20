# Nordic AI Research

What changes when we swap a model, merge its weights or rewrite a prompt? We publish practical comparisons, including failed experiments and trade-offs that a single score can hide.

## Research journal

| Study | Sample | Main result |
|---|---|---|
| [NAR-003 · The same score, different failures](reports/003-archive.md) | [13 archived comparisons](data/archive-003.json) · [10 matched trials](data/paired-003.csv) | A timed intervention restored one missing action and lost another. Both arms scored 1/10. |
| [NAR-002 · When a fix disappears under a control](reports/002-negative-results.md) | [60 observations and controls](reports/002-register.md) | A whitespace token reproduced 4/4 apparent fixes. Overall filtering hid 13/16 examples of reciprocal interaction in one recipe. |
| [NAR-001 · Equal-weight blends](reports/001-equal-weight-blends.md) | 8 scenes × 4 seeds × 4 variants | Fable × Qwen reached the required ending more often (11/12 vs 7/12). Fewer complete outputs passed (9/32 vs 11/32). |

[NAR-002 data](data/negative-results-002.json) · [NAR-001 measurements](data/comparison-001.json) · [Evidence fingerprints](data/provenance-001.json)

[Archive supplement](reports/003-coverage.md) · [Inventory and five matched comparisons](data/coverage-003.json)

## Methods and tools

See [how we review experiments for publication](docs/publication-review.md) for counting rules and examples. Use the [study template](docs/study-template.md) to record the hypothesis, controls, exclusions and limitations. The [paired comparison tool](tools/paired.py) counts gains and regressions on matched trials. A model can fix five cases and break five others without changing its total score.

Run these commands from the repository root with Python 3.9 or later. No third-party packages are required.

```sh
python3 tools/paired.py              # CSV format and synthetic example
python3 tools/paired.py data/paired-003.csv  # Recompute the NAR-003 comparison
python3 -m unittest discover -s tools
```

NAR-001 publishes aggregate counts only. The paired tool needs individual scores and cannot reconstruct them from those totals.

## Planned coverage

Model merges and layer transfers, model migration, prompt sensitivity, image and video comparisons, and research agents. Each published study will appear in the journal above.

## Publication scope

Reports distinguish observations from interpretations. These studies withhold private inputs, generated passages, model weights, generation code and raw logs. Each report explains its limits on independent replication.

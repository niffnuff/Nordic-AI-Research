# Nordic AI Research

Evidence-backed reports from practical AI experiments, beginning with model blending and source-constrained text generation evaluated on Vast infrastructure.

## First report

[Equal-weight model blends: a bounded 128-output comparison](reports/001-equal-weight-blends.md) compares Fable, Deckard, and two 50/50 weight blends. Fable passed 11/32 whole-output checks; each blend passed 9/32. A better exact-ending score did not translate into better overall acceptance.

[Aggregate measurements](data/comparison-001.json) and [evidence fingerprints](data/provenance-001.json) accompany the report.

## Publication scope

Reports separate measurements, interpretations, and unknowns. Counts retain their denominators and evaluation limits. This repository publishes aggregate findings; the underlying private materials are not distributed. It is not a reproducible benchmark release. No weights, implementation, prompts, generated passages, or raw execution logs are included.

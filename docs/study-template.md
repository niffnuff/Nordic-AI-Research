# Study title

Give the main result in one sentence with the comparison, unit and sample size. Mark the study as planned, exploratory, replicated or withdrawn. Assign a stable study ID and record the revision date.

## Question and prediction

What behaviour should change? What result would count against the prediction? Identify the primary measure and any retrospective checks.

## Comparison

| Item | Baseline | Candidate |
|---|---|---|
| Model and revision | | |
| Change under test | | |
| Runtime and precision | | |
| Input set and prompt version | | |
| Sampling, seeds and limits | | |
| Evaluation rubric and rater | | |

For merges, identify donors, layer ranges, tensor types and scaling. For migrations, record the source and target environments. For video, include frame count, resolution and motion settings. For research agents, compare the same evidence snapshot and budget, then track which proposed experiments yielded useful evidence.

## Sample and controls

Record independent cases, repeats per case, planned pairs, completed pairs, exclusions and generation failures by arm. Explain how input parity was checked and how outputs were blinded. Document any changes during the run. Separate incompatible runs.

## Results

Show counts and denominators for each measure. For matched binary outcomes, [paired.py](../tools/paired.py) generates a Markdown table from a reviewed CSV. Run `python3 tools/paired.py` for the format and a synthetic example. Each row represents one matched trial scored under one criterion. List gains and losses separately. Marginal totals alone cannot recover these counts.

Include one gain and one regression when available. Describe observable changes and use only examples cleared for public release. State whether repeated trials share a scene or source image.

## Interpretation and follow-up

Which result changed the next experiment? Which competing explanations remain? Record negative findings and identify the next comparison that could distinguish them.

## Evidence and reproduction

Link public artifacts by stable ID or commit. List withheld inputs and how that limits replication. Include commands for any public analysis. Record corrections here and link the superseded revision.

# From an experiment to a public report

The research loop generates private drafts. A person reviewing the evidence can combine several drafts into one study. Publication is a separate step.

## What counts as one record?

| Unit | Meaning | Example of a counting error |
|---|---|---|
| Attempt | One execution, with its own final status | A retry can share a job ID with an earlier attempt. |
| Result file | A saved artifact, deduplicated by file content | A copied file can appear under two archive roots. |
| Output | One generated response | Two settings can sample the same text. |
| Matched trial | The same input and seed under the compared settings | A second seed adds a repeat within a scene. |
| Study | A question supported by a set of comparisons | One baseline can contribute to several studies. |

These units answer different questions. Their counts cannot be added to estimate how many models were tested.

## What to check before publication

1. **Identity.** Trace the attempt to the saved result. Check that the executed intervention matches the design. Keep the earlier record when a later attempt repairs a failed one.
2. **Question.** Recover the recorded hypothesis and decision. Label a retrospective interpretation explicitly if no prediction survives.
3. **Comparability.** Check inputs, model revisions, seed, sampler, stop conditions, generation budget and assessor. Describe a deliberate change. Flag every unresolved mismatch.
4. **Outcome.** Separate completed generation, truncation, technical failure and semantic assessment. State the denominator for each measure. Explain reused cases.
5. **Counterexample.** Look for a gain that comes with a regression. If matched scores are available, report gains and losses separately. Do not recover individual outcomes from totals alone.
6. **Disclosure.** Publish only reviewed measurements, safe identifiers and cleared examples. Exclude private prompts, generated passages, internal paths, credentials and raw execution logs. State which evidence readers cannot independently inspect.

## Worked example

In [NAR-003](../reports/003-archive.md), V2000 and V2001 each retained the target action in one of ten trials. The success lists identify different seeds. This supports a paired comparison. The four error counts for V2249 have no corresponding list of eligible trials per category. They can be shown as counts, but cannot support percentages or a paired score table.

Use the [study template](study-template.md) to record the review. The [paired analysis script](../tools/paired.py) accepts binary outcomes for one or more metrics.

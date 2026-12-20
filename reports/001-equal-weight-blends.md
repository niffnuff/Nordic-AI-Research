# Equal-weight model blends: a bounded 128-output comparison

Report NAR-001 · Published 2026-12-20 · Archived Vast experiment cohort reported 2026-12-16

## Finding

Neither equal-weight blend improved whole-output acceptance over plain Fable in this development sample. Fable passed 11/32 checks (34.375%); Fable × Qwen and Fable × Deckard each passed 9/32 (28.125%). The Qwen blend improved exact endpoint compliance from 7/12 to 11/12. That narrower gain did not produce higher whole-output acceptance. These descriptive results do not establish population-level model superiority.

## Method and controls

Four arms used eight private scene inputs and four matched random seeds per scene: 32 outputs per arm, 128 assessed outputs total. Scene/seed pairs match across arms. Plain Fable is the baseline; plain Deckard is a parent control. Earlier baseline judgments were frozen and reused, so 128 assessed outputs does not mean 128 new generations in a single batch.

The archived method specifies identical prompt tokens per case, temperature 0.5, top-k 40, top-p 0.95, min-p 0.05, thinking disabled, and a 1,536-token generation cap. Three scenes specify an exact endpoint (12 outputs per arm); the other five require stopping within the immediate local time window. The task measures preservation of supplied events and roles while allowing local elaboration.

The construction records identify MergeKit 0.1.5 and equal-weight full-model blends within the Qwen3.5-9B family. These are Fable × Qwen3.5-9B and Fable × Deckard, not Fable × Brilliance. The compatibility record specifies the Fable tokenizer and no MTP decoding; the exact shared ancestor revision of the two derivative parents was not verified. Fable and Deckard denote the DavidAU Defiant Fable and Deckard Pro Writer derivatives, respectively. Full artifact identity is limited to the retained private records; this release does not provide deployable models.

## Metrics and results

A whole-output pass requires readable text, preserved events and roles, the required time window, and a natural stop. Uncertain assessments count as nonpasses. Physical-chain and reciprocal-interaction successes are counted only inside whole-output passes: a physical addition must cause another consequence; reciprocal interaction requires a response beyond the supplied events. They are reported against all 32 opportunities below, not as scores for rejected outputs.

| Arm | Whole pass /32 | Physical chain /32 | Reciprocal interaction /32 | Exact endpoint /12 | Cap hits /32 | Median output tokens | Median decode tokens/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fable | 11 | 8 | 0 | 7 | 0 | 269 | 36.89 |
| Fable × Qwen | 9 | 8 | 0 | 11 | 1 | 309 | 34.07 |
| Deckard | 4 | 3 | 0 | 4 | 0 | 425 | 35.86 |
| Fable × Deckard | 9 | 6 | 1 | 7 | 0 | 335 | 41.16 |

Exact endpoints are scored separately from whole-output acceptance. Decode speeds are medians of output tokens divided by recorded generation seconds, excluding prompt processing according to the archived method. They are contextual observations, not a standardized hardware performance benchmark; this release does not establish hardware or timing equivalence across arms.

## Provenance and verification

Public-safe experiment IDs identify the retained evaluation records: Fable V673/V729/V818; Fable × Qwen V907/V912; Deckard V909/V913; Fable × Deckard V916/V917. IDs identify experiment versions, not distinct base models. Construction versions V906 and V915 are distinct from these evaluation versions.

Evidence E1 contains the saved individual judgments and measurements; E2 records the rubric, settings, and comparison; E3 records compatibility and blend construction. Their fingerprints are in [the provenance manifest](../data/provenance-001.json). For this publication, all five count columns were recomputed from E1, unique scene/seed keys and matched arm coverage were checked, and token/speed medians were recomputed. The aggregate values matched the archived summary. This verifies extraction and arithmetic, not the correctness of each semantic judgment.

## Limitations

One assessor produced the judgments. Earlier judgments were reused; Deckard and the Qwen blend were read with model names hidden, but the last-added Deckard blend was identifiable. There was no independent blind review or inter-rater reliability measurement. Four seeds on one scene are repeated observations, not four independent scenes. Eight development scenes cannot establish broad generalization; there was no preregistered confirmatory test or statistical significance claim.

The physical-chain and interaction columns are conditional on whole-output acceptance. A low count cannot establish absence of a donor trait in rejected outputs. The exact-endpoint subset is smaller and measures a different property. Private inputs, outputs, and implementation are withheld, so readers can inspect aggregates and retained evidence identities but cannot independently reproduce or audit semantic scoring from this release. No new GPU experiment was run for publication.

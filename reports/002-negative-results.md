# When a fix disappears under a control

NAR-002 · 20 December 2026 · Retrospective review

[Browse all 60 observations](002-register.md) · [Inspect the data and source fingerprints](../data/negative-results-002.json)

A single whitespace token reproduced all four apparent speaker-attribution fixes in one experiment. In another, a hybrid showed reciprocal interaction in 13 of 16 outputs and passed the full assessment in none. Both findings changed what we could reasonably conclude about the models.

This review covers training, layer changes, routing, writing quality, evaluation mistakes and execution failures. The 60 entries include controls and recoveries. They overlap and do not represent 60 failed models.

## Four apparent fixes, two controls

The FFN39 intervention appeared to restore the intended speaker. If the donor supplied that identity, changing the donor to point at the opposite speaker should have mattered. The recipient still returned its own intended speaker in 4/4 cases. Then a simpler control reproduced all four saved recoveries by emitting a whitespace token.

The result is consistent with a change in when generation stopped. The four examples no longer support a claim that the donor transferred speaker identity. A future test should match the extra token and the opportunity to continue before comparing donor states.

## What the overall score hid

| Recipe and evaluation | Reciprocal interaction before filtering | Interaction plus overall pass | Overall pass |
|---|---:|---:|---:|
| V923 in V926 | 13/16 | 0/16 | 0/16 |
| V931 in V942 | 11/16 | 0/16 | 4/16 |

In V931, nine outputs contained a physical chain. Three also passed overall. None of the eleven with reciprocal interaction passed overall. If we retain only accepted outputs, every example of that interaction disappears from view. If we ignore the overall check, we overlook real errors such as changing the physical trigger or giving a character access to a sound they could not hear.

The practical decision is to keep both columns. A recipe can be unsuitable for deployment while still warranting a targeted test of one behaviour. These counts do not establish which donor supplied it.

A related mistake was to use the weak V1354 result to set aside a broader family of merges. Its V937-style intervention mixed 25% donor MLP weights in layers 12–19. V931 changed layers 8–23 and used a different donor in 24–31. The first result could not resolve the second design.

## A model can load correctly and still lose the action

V1351 combined Fable with a 25% Deckard contribution to MLP weights in layers 12–19. It also used projected Brilliance blocks 26–27 and Mistral block 7 during input processing. The archived build check found a numerical contribution from both expert modules. The hybrid generated all eight outputs.

In one trial, an object caught on an obstruction. The baseline described a change of grip that freed it, then continued past the requested stop. The hybrid waited for the obstruction to disappear. A reader could see the new state but could not tell which action produced it. The two failures call for different fixes.

| Blind assessment, four scenes × two seeds | Fable | V1351 | Change in passes |
|---|---:|---:|---:|
| Visible reaction | 8/8 | 7/8 | −1 |
| Reciprocal action (A → B → A) | 3/8 | 1/8 | −2 |
| Physical continuity | 4/8 | 1/8 | −3 |
| Correct ending | 4/8 | 4/8 | 0 |
| Reciprocity and overall pass together | 0/8 | 0/8 | 0 |

These are differences in totals. Equal totals can hide different failed cases. The combined build changed several components together, so this comparison cannot identify the responsible donor. Neither arm met the joint criterion even once.

## The prompt changed the comparison

A separate one-scene check held the scene, sampling, seed 771881 and core version fixed. The second series added an instruction for local actions and reactions. We counted whitespace-separated strings after stripping headings and separators. This measures length only.

| Archived label | Original → modified run | Original | Modified | Difference |
|---|---|---:|---:|---:|
| Fable | V1564 → V1669 | 339 | 327 | −12 |
| Deckard 50% | V1568 → V1670 | 327 | 332 | +5 |
| Deckard 75% | V1569 → V1671 | 316 | 412 | +96 |
| V923 | V1565 → V1672 | 420 | 482 | +62 |

The 75% variant went from the shortest output to the second longest. The modified Fable output also introduced nine lines beginning with a character name and colon. The other seven outputs had none. A length ranking would miss that formatting change.

A comparison between the original 75% output and a modified baseline would confound model and instruction. Within each pair, the instruction is the intervention. The counts cannot tell us whether the extra words supplied a missing causal step. One scene and one seed give no estimate of how often the effect recurs.

## When optimization improved the wrong thing

In paired C training, cross-entropy fell from 1.949283 to 1.143761. Left to generate its own answers, the model solved 0/10 unseen cases and followed 0/5 relevant changes. A second example came from the mixed QGK checkpoint. Training fit rose from 9/16 to 15/16 while development knowledge stayed at 3/8 and mapping dropped from 6/8 to 5/8.

We also saw the opposite problem in the measurement system. A numerical correction brought maximum error down from 0.701452 to zero across 72 checks. Those checks tested numerical agreement. Counting them as successful writing trials would inflate the evidence.

## When the system failed before the model could answer

All 53 distinct Inkling responses in one relation test exhausted their budget during reasoning. That configuration failed to deliver answers. The test left the underlying skill unresolved.

A separate December 4–7 inventory contained 602 attempts across 592 job IDs. Of those attempts, 544 finished and 58 were blocked. One blocked run had already committed a checkpoint. Seven planned routing variants never received engine IDs. A continuation wrapper ran only one of eleven intended cases, and the ten missing cases were subsequently run. A status label alone cannot distinguish these situations.

## How much of the archive does this cover?

The December 18 audit of two archive roots found 1,260 result files, 1,155 version IDs, 22,338 response records and 17,270 distinct raw texts. The difference of 5,068 records measures repeated text occurrences. It cannot tell us how much compute was wasted. A reused baseline can appear in several comparisons.

The audit verified 5,767 text hashes without a mismatch. Its semantic spot check covered four flagged and four unflagged cases. A matching hash tells us that the recorded text was preserved. It cannot tell us whether the assessor attributed an action to the right character. The number of distinct recipes wrongly rejected remains unknown.

## Evidence and limits

[Machine-readable observations](../data/negative-results-002.json) accompany this report. V1351 counts come from the archived blind comparison summary. Prompt lengths and line prefixes were counted again from the archived eight-output comparison. The [earlier blend results](001-equal-weight-blends.md) are reused where indicated. No new generations were commissioned. Private inputs, implementation details and output text are withheld. Readers can check the arithmetic, but independent semantic rescoring requires access to the underlying outputs.

Cases were selected retrospectively for diagnostic value. Repeated seeds share inputs, evaluation criteria vary between studies and some runs recur in more than one analysis. Do not pool the denominators or infer an archive-wide failure rate.


The version index spans V115 through V1473 with gaps. Later prompt probes are separately sourced. The first indexing pass identified only 14 explicit recipes. Prompt equivalence across the archive remains unverified. Older collections and 20 ZIP archives have incomplete semantic coverage. Four decision-log rows could not be parsed.

Of six explicit checkpoint rejections reviewed, four were supported for the intended use and two remained unresolved. No individual rejection in that small set was proven wrong. The broader decision to shelve a strategy is a separate question.

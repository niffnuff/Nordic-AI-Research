# The same score, different failures

NAR-003 · Retrospective archive extension · 20 December 2026

[Archive supplement](003-coverage.md) · [Data](../data/archive-003.json) · [Ten paired trials](../data/paired-003.csv) · [Earlier review](002-negative-results.md)

In a scene with water on the floor, a character slips, catches herself and deliberately touches the floor. A model can describe all the water in the room and still skip that last action. We used the touch as a narrow test of whether an intervention preserved a specified action.

## The win that moved to another seed

In the first panel, a Mistral block controlled when Fable doubled the attention odds for marked actions. The block supplied timing only. Its direct residual contribution was zero. In the second panel, the successful outputs moved to different seeds.

| Floor contact in the same scene | First ten seeds | Second ten seeds |
|---|---:|---:|
| Timed intervention | 2/10 · V1996 | 1/10 · V2000 |
| Null mask | 0/10 · V1998 | 1/10 · V2001 |
| Constant boost | 0/10 · V1997 | — |
| Shuffled timing | 1/10 · V1999 | — |
| Frozen integrated model | — | 1/10 |
| Plain Fable | — | 4/10 |

A dash means no value was used here. On seed 10464156 the timed intervention restored the touch but merged two speakers' lines. On seed 39555295 the null control preserved the touch and the intervention lost it. The other eight pairs missed it in both arms. **One gain and one loss produced exactly zero net change.** The frozen model's single success came on a third seed, 63196546.

The paired CSV was reconstructed from the archived seed list and the complete lists of passing seeds for V2000 and V2001. Baseline means V2001. Candidate means V2000. Run this from the repository root to verify the counts.

```sh
python3 tools/paired.py data/paired-003.csv
```

Normalizing the attention weights in V2004 and V2005 yielded 2/10 and 1/10 on the respective panels, with no truncation. These are repeated samplings of one scene. The initial advantage did not persist across seed panels.

## A different use of the same donor

An earlier experiment let the Mistral block feed a signal directly back into the host during generation. The OFF and ON arms used identical rendered inputs and prompt tokens across 44 cases in five scenes. Sampling used temperature 0.5, top-k 40, top-p 0.95 and min-p 0.05.

| Measure | OFF · V1985/1987 | ON · V1986/1988 |
|---|---:|---:|
| Deliberate floor contact | 0/10 | 0/10 |
| Required ending in that scene | 10/10 | 9/10 |
| Speakerphone action in another scene | 5/8 | 5/8 |
| Outputs reaching the token limit | 0/44 | 1/44 |

The first three rows concern specific scene subsets. One output restored a detail about the direction of the water but still skipped the touch. Another brought back an object after it had broken. The aggregate scores cannot show which details changed.

## What we found in the earlier records

| Comparison | Observation | What it establishes |
|---|---|---|
| Coordinate maps v3/v4 | Across two scenes, the revised branch produced 426 and 624 tokens against 537 and 422 for stock. A recipient control produced 726 and 525. | Output length moved in both directions. Only one seed was sampled. The lower-dose follow-up covered the development scene alone. |
| V86, forced Brilliance block 27 | The returned signal was 2.431% of the host state by RMS during input processing and averaged 2.944% during generation. The sampled token lists were identical in the audited case. | A branch can be active without changing the selected tokens. No saved comparison of final logits was available. |
| V593 vs V610–613 | Clean interaction fell from 5/12 to 2/12 with task arithmetic and 1/12 each with TIES, SCE and DARE-linear. Source errors rose from 3/12 to 8–9/12. | These methods combined projected return matrices of ranks 12, 24 and 12. The results apply to those interfaces. |
| V957–965 | Plain Fable and projection each had 4/6 clean outputs in the reviewed sample. Projection followed by tuning had 1/6. | The additional tuning step lost ground on this small sample. |

## Gains that came with a cost

- **V1569.** Mixing in 75% Deckard MLP output at layers 12–19 yielded interaction in 6/6 versus 5/6 for V923. Correct endings fell from 4/6 to 3/6. Both showed unsupported escalation in 2/6. The intervention mixed activations during inference. The [earlier prompt comparison](002-negative-results.md) reused this version for a different question.
- **V1596–1601.** Two pulsed schedules each preserved the ending in 1/6 compared with 3/6 for fixed 75%. These comparisons share a reference.
- **V1682.** Dialogue in prose format improved from 3/5 to 5/5 and endings from 4/5 to 5/5. Floor contact remained at 1/5. The build retained an earlier 25% weight blend. It cannot serve as a direct replication of the output mixture.
- **V1979–1982.** Both configurations preserved 10/10 endings. Floor contact appeared in 1/10 and 0/10 respectively. An obsolete attention setting remained in the V1979 design record. The archived execution review found that the code changed input processing and never applied that attention boost.
- **V2249.** The intervention changed 15/40 texts and none hit the cap. Two attribution-error counts dropped from 8 to 3 and 14 to 2. In another scene one character's count rose from 8 to 9 while another's fell from 6 to 5. Category denominators were unavailable. These counts cannot establish a global error rate or isolate the effect from a matched perturbation.

## Evidence and limits

We selected cases from retained run records and prior technical reviews to extend NAR-002. Version labels identify records and sometimes recur across studies. Only compare arms within a series. A clean output, a correct ending and a single restored action have different scoring rules. An earlier development example can appear in a later investigation.

The JSON contains the retained coordinate-map checkpoint fingerprint, per-arm observations and the denominators available for each study. The CSV enables independent arithmetic checks for one comparison. Private prompts, generated passages, assessment logs and model weights are withheld. These are historical judgments. We did not independently regrade the texts or run new inference for this report.

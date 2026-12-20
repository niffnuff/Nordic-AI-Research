# NAR-002 · Register of negative results and experimental errors

[Read the analysis](002-negative-results.md) · [Download the data](../data/negative-results-002.json)

Each row records an observation or a control. Several rows can describe one experiment. IDs such as A, B and C are local component labels. Development items were used during iteration. Capped outputs ran out of generation budget. A censored trial leaves the intended outcome partly or wholly unobserved.

## Training

| # | Study | Interpretation | Observation |
|---:|---|---|---|
| 1 | A16/B16 → A32/B32 | No gain | Each branch at each checkpoint scored 0/8 on rephrasings and 0/4 on training probes despite higher target-digit probability. |
| 2 | Dense C4 → C6 | Regression | 1/16 to 0/16. C4 passed 0/4 training, 1/4 rephrased and 0/8 unseen probes. |
| 3 | Signal gain | No gain | B and A+B each scored 0/8. The 5/5 oracle received a precomposed target direction and could not validate the router. |
| 4 | Paired C | Proxy failure | Cross-entropy fell from 1.949283 to 1.143761. Free answers passed 0/10 unseen cases and followed 0/5 relevant changes. |
| 5 | LINEAR, ONE, TWO | Confounded | Each passed 0/12 new and 0/12 training controls after two steps. ONE and TWO shared 12/12 logit fingerprints. Parameterizations also differed. |
| 6 | Frozen block 28 | No gain | Graft, old C and C disabled each scored 0/5. No optimization steps were taken. |
| 7 | q8 → q7 | Timing error | q8 acted after the first target logit and scored 0/8 held out. Earlier q7 placement restored access but scored 0/2 at each of two steps. |
| 8 | q7 checkpoints 14 and 15 | Censored | Each scored 0/8 on the same validation cases. Four completed incorrectly and four hit the cap at each checkpoint. |
| 9 | q7 checkpoints 15 → 25 | Censored | Training probes remained 0/8 with all capped. Most loss improvement concerned the start marker. |
| 10 | O gain 16 and 1024 | No gain | Free answers passed 0/6 and 0/2 respectively. Logit shifts did not establish selective use of B. |
| 11 | Small B readers | Generalization gap | B and h+B each yielded 0/8 novel whole values despite 20/20 training fit. Serial B reached 28/28 on its own check. |
| 12 | QGK 14 → 28 | Regression | Development mapping fell from 6/8 to 5/8. |
| 13 | QGK mixed checkpoint 30 | Generalization gap | Training fit rose from 9/16 to 15/16. Development knowledge stayed at 3/8 and mapping fell from 6/8 to 5/8. Inherited items stayed at 10/10. |
| 14 | Matched learning rates | Proxy failure | After eight further steps the higher rate had lower training loss but scored 4/8 versus 6/8 on development items. |
| 15 | CP44 E1 → E2 | Regression | 8/8 to 4/8 on identical weights and questions. This tests an inference switch. Disabling trained adapters cannot substitute for training a separate control. |
| 16 | Coverage and headers | No gain | Source checks stayed at 1/3 from checkpoint 8 to 16. Header balancing tied its parent at 6/8. A header swap leaked actions in 5/8. |

## Numerics and layers

| # | Study | Interpretation | Observation |
|---:|---|---|---|
| 17 | F16 schedule | Repaired | Maximum error 0.701452 exceeded 0.001. F32 KV with microbatch 2 restored 72/72 numerical checks with zero maximum error. |
| 18 | Q8 gradient | Wrong direction | Predicted cross-entropy change −0.000013794 versus measured +0.003032361. Agreement between gradient calculations missed the quantized forward error. |
| 19 | F32 recovery | Partial repair | Native and directional derivative results differed by 0.146898%. First-digit accuracy remained 4/12. |
| 20 | Layer 28 source KV | Weak control separation | Random or unrelated controls often produced effects of similar size. Specific source transfer remains unproven. |
| 21 | E2 omissions | Regression | Actions omitted in 4/6 versus 0/6 with E2 off. Expanded series 8/24 versus 0/24. Do not add the two samples. |
| 22 | FFN39 opposite owner | Alternative explanation | Opposite-owner donors still recovered the recipient’s intended owner in 4/4 cases. |
| 23 | Whitespace control | Alternative explanation | One emitted whitespace token reproduced 4/4 saved recoveries. Donor-state transfer was unnecessary to reproduce the observation. |
| 24 | Layer 15 repeated attention B | Censored | 4/4 outputs hit the token limit. |
| 25 | Layer 15 gain 0.25 BQ | Proxy failure | 4/4 reached natural end of sequence. Overall improvement remained unestablished. |
| 26 | Layer 15 full block H | Regression | 4/4 hit the cap, with repeated fragments and missing endings. |
| 27 | Duplicate 4, 12, 24 stock layers | Cost | About 81.8, 68.9 and 55.8 tokens/s versus 91.3 baseline. At 24 layers 2/4 capped. No accepted net gain. |
| 28 | Insert 4, 12, 24 donor layers | Cost | About 82.6, 69.3 and 56.1 tokens/s. At 24 layers 1/4 capped. No accepted quality gain. |
| 29 | Layer comparison protocol | Exposed cases | Both series reused four exposed cases. Cross-batch parity still failed despite passing cache and production checks. |

## Prose and routing

| # | Study | Interpretation | Observation |
|---:|---|---|---|
| 30 | A3B checkpoint 8 | Censored | Strict 2/10 unchanged. Fields fell from 21/48 to 12/48 as timeouts rose from 7 to 9. Incomplete artifact linkage prevents a final verdict. |
| 31 | Curve64 | Regression | A physical action became speech, the final line changed speaker and some outputs copied shorthand. |
| 32 | Prose-first 8 | Trade-off | Critical errors fell from 3/6 to 2/6 but a new attribution error appeared. Length compliance fell from 1/4 to 0/4. |
| 33 | Prose-first 32 | Trade-off | One action error disappeared. An unrequested exit and repeated dialogue appeared. |
| 34 | Whittle 224 steps | Observed error | The first line disappeared and an unsupported voice recognition appeared. |
| 35 | Serial finalization | Protocol change | Host 17/20 and specialist B 20/20 on matched inputs. Changing the final responder bypassed the latent C problem. |
| 36 | Serial pilot | Overlap | 23/24 fresh and 31/32 including eight reused items. Small perfect pilots cannot be counted again. |
| 37 | Free A and layout | Protocol change | A passed 3/4. Layout stayed 7/8 after normalization. Whole-sequence selection reached 8/8 locally with a changed decoder. |
| 38 | Facts before prose | No gain | Three matched follow-ups yielded 1/3 plain, 1/3 facts, 0/3 facts plus task. No complete pass. |
| 39 | Long-form pilot | Proxy failure | 116 writing calls. New whole questions 4/8, whole groups 0/2 and accepted longer proposals 0/2. |
| 40 | V359, V360, V367 | Unstable | Preferred hold duration and hybrid depended on scene and seed. |
| 41 | V379, V380 | Unstable | Hard and soft gates produced local gains and causal or state errors. No stable winner. |
| 42 | V363 attribution | Proxy failure | Explainer 155 correct, 0 wrong, 1 unknown out of 156. Knowledge source 7 correct, 24 wrong, 125 unknown out of 156. |
| 43 | V363 question intent | Observed error | 77 preserved, 20 changed or missing and 11 unknown out of 108. Informed recipients acquired invented firsthand testimony in 16/24 cases. |
| 44 | V368, V375 | Insufficient evidence | Short suffixes and untrained or zero-initialized interfaces established mechanics only. |
| 45 | Routing disabled | Cost accounting | Both donors still advanced. V379 and V380 also prefetched B context. Routing counts cannot establish compute saved. |

## Evaluation

| # | Study | Interpretation | Observation |
|---:|---|---|---|
| 46 | V15 | Insufficient evidence | Tied Fable on three legacy measures. Their definitions could not be fully recovered. The tie cannot settle narrative quality. |
| 47 | V1354 and V937 | Overgeneralization | A weak 25% MLP blend in layers 12–19 was used to shelve a broader strategy. V931 used layers 8–23 and a different donor in 24–31. |
| 48 | V923 evaluated in V926 | Filter effect | Reciprocity appeared in 13/16 before filtering. Overall acceptance was 0/16. |
| 49 | V931 evaluated in V942 | Filter effect | Reciprocity 11/16 before and 0/16 after filtering. Physical chains 9/16 before and 3/16 after. Overall acceptance 4/16. V942 is an evaluation of V931. |
| 50 | Manual review | Confirmed faults | Examples included a changed physical trigger, changed intent and invented access to a sound. Filter bias does not invalidate every rejection. |
| 51 | Inkling | Censored | All 53 distinct relation responses used the token budget during reasoning. Semantic ability remained unmeasured. |
| 52 | Input projection | Unresolved | One instruction projection error was documented. No individual model rejection could be securely linked to it. |
| 53 | V1351 | Regression | Physical continuity fell from 4/8 to 1/8. See report for all five measures. |
| 54 | V1564–V1565, V1568–V1569 and V1669–V1672 | Sensitivity | An instruction change shifted length by −12 to +96 words depending on variant. No quality inference from length alone. |
| 55 | NAR-001 blends | Trade-off | Both blends passed 9/32 overall versus Fable 11/32. The Qwen blend improved exact endings from 7/12 to 11/12. |

## Execution

| # | Study | Interpretation | Observation |
|---:|---|---|---|
| 56 | Curve128 | Administrative block | A stale local reservation rule blocked execution despite reported available balance. |
| 57 | CP44 QK | Status error | A checkpoint was committed before a result-path and state error marked the attempt blocked. |
| 58 | Process wrappers | Recovered | Finished measurements were recovered while preserving historical error statuses. |
| 59 | Continuation wrapper | Recovered | Only 1/11 planned cases initially ran. Continuation covered the ten missing cases. |
| 60 | Source routing | Never admitted | Seven planned arms lacked engine IDs. CPU checks passed but the validator did not support the configuration. |

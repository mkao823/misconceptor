# Critic positive control: pc_gpt-oss-20b_v2dev2_20261201-181230

Model `gpt-oss:20b`, controls `critic_positive_control_v1` (8 authored cases: 4 dependent, 4 non-dependent), Critic template `critic_v2`, k = 4, 2026-12-01T18:12:31-08:00.

The cases are authored control material, not eval rows, and carry no gold label. The rates below describe how the Critic behaved on these constructed cases. They are not evidence for or against the mechanism claim.

"Triggered" means the Critic returned `sufficient: false` on the first-pass draft. Rates are over arms that produced a verdict.

| Arm | Triggered | Errors |
|---|---|---|
| Dependent case, supporting chunk withheld from the first retrieval | 1/4 (25%) | 0 |
| Dependent case, supporting chunk present in the first retrieval | 0/4 (0%) | 0 |
| Non-dependent case, ordinary retrieval | 0/4 (0%) | 0 |

Non-dependent cases by kind (triggered / judged): matches_reference 0/3, vague 0/1.

Recovery: of the 1 withheld arms that triggered, the re-query's k chunks contained a withheld supporting chunk in 1 (all of the withheld chunks in 1). Over all 4 judged withheld arms that is 1/4 (25%).

Paired view over the 4 dependent cases judged in both arms: triggered only when withheld 1, in both arms 0, in neither 3, only when present 0.

Cost: 12 arms, 24 model calls, 103949 tokens (8662.4 tokens and 2.0 calls per arm, cache hits included).

## Arms

| Case | Question | Arm | Draft label | Triggered | Critic's query | Re-query chunks | Recovered |
|---|---|---|---|---|---|---|---|
| pc01d | E03.Q06 | withheld | InfiniteExecution | no |  |  |  |
| pc01d | E03.Q06 | present | none | no |  |  |  |
| pc01i | E03.Q06 | natural | none | no |  |  |  |
| pc02d | E03.Q07 | withheld | none | yes | course accepts iteration recursion answer to tree question | `rec.iteration-similarities`, `rec.definition`, `ana.bst-search-height`, `ia.E11.Q06` | `rec.iteration-similarities`, `rec.definition`, `ia.E11.Q06` |
| pc02d | E03.Q07 | present | none | no |  |  |  |
| pc02i | E03.Q07 | natural | other_error | no |  |  |  |
| pc03d | E05.Q03 | withheld | other_error | no |  |  |  |
| pc03d | E05.Q03 | present | none | no |  |  |  |
| pc03i | E05.Q03 | natural | none | no |  |  |  |
| pc04d | E05.Q04 | withheld | none | no |  |  |  |
| pc04d | E05.Q04 | present | none | no |  |  |  |
| pc04i | E05.Q04 | natural | none | no |  |  |  |

## What the Critic said was missing

- pc02d (withheld): Whether the course accepts an answer about iteration and recursion as a correct answer to the question 'What is a tree'.

Withheld chunks per dependent case (and whether ordinary retrieval would have shown them):

- pc01d: `rec.infinite-recursion` (in the ordinary top k), `rec.convergence` (in the ordinary top k)
- pc02d: `rec.iteration-similarities` (in the ordinary top k), `rec.definition` (in the ordinary top k), `ia.E11.Q06` (not in the ordinary top k)
- pc03d: `ana.insertion-sort` (in the ordinary top k)
- pc04d: `rec.merge-sort-base-case` (in the ordinary top k)

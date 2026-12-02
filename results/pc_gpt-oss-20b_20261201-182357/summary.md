# Critic positive control: pc_gpt-oss-20b_20261201-182357

Model `gpt-oss:20b`, controls `critic_positive_control_v1` (16 authored cases: 8 dependent, 8 non-dependent), Critic template `critic_v2`, k = 4, 2026-12-01T18:23:57-08:00.

The cases are authored control material, not eval rows, and carry no gold label. The rates below describe how the Critic behaved on these constructed cases. They are not evidence for or against the mechanism claim.

"Triggered" means the Critic returned `sufficient: false` on the first-pass draft. Rates are over arms that produced a verdict.

| Arm | Triggered | Errors |
|---|---|---|
| Dependent case, supporting chunk withheld from the first retrieval | 2/8 (25%) | 0 |
| Dependent case, supporting chunk present in the first retrieval | 0/8 (0%) | 0 |
| Non-dependent case, ordinary retrieval | 1/8 (12%) | 0 |

Non-dependent cases by kind (triggered / judged): matches_reference 0/5, vague 1/2, plainly_wrong 0/1.

Recovery: of the 2 withheld arms that triggered, the re-query's k chunks contained a withheld supporting chunk in 2 (all of the withheld chunks in 2). Over all 8 judged withheld arms that is 2/8 (25%).

Paired view over the 8 dependent cases judged in both arms: triggered only when withheld 2, in both arms 0, in neither 6, only when present 0.

Cost: 24 arms, 48 model calls, 210719 tokens (8780.0 tokens and 2.0 calls per arm, cache hits included).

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
| pc05d | E10.Q07 | withheld | BOsearchLinearScan | no |  |  |  |
| pc05d | E10.Q07 | present | BOsearchLinearScan | no |  |  |  |
| pc05i | E10.Q07 | natural | none | no |  |  |  |
| pc06d | E10.Q07 | withheld | other_error | no |  |  |  |
| pc06d | E10.Q07 | present | other_error | no |  |  |  |
| pc06i | E10.Q07 | natural | other_error | no |  |  |  |
| pc07d | E12.Q10 | withheld | other_error | no |  |  |  |
| pc07d | E12.Q10 | present | other_error | no |  |  |  |
| pc07i | E12.Q10 | natural | none | no |  |  |  |
| pc08d | E11.Q09 | withheld | other_error | yes | divide-and-conquer paradigm functions classes modular decomposition | `rec.divide-and-conquer`, `rec.definition`, `ia.E02.Q06`, `ia.E03.Q05` | `rec.divide-and-conquer` |
| pc08d | E11.Q09 | present | other_error | no |  |  |  |
| pc08i | E11.Q09 | natural | insufficient_evidence | yes | divide and conquer brief description required steps course notes | `ia.E07.Q07`, `rec.merge-sort-structure`, `rec.iteration-similarities`, `rec.iteration-differences` |  |

## What the Critic said was missing

- pc02d (withheld): Whether the course accepts an answer about iteration and recursion as a correct answer to the question 'What is a tree'.
- pc08d (withheld): Whether the course accepts modular decomposition into functions and classes as a correct description of divide-and-conquer.
- pc08i (natural): Whether the course requires the student to mention the three steps in a brief description of divide-and-conquer.

Withheld chunks per dependent case (and whether ordinary retrieval would have shown them):

- pc01d: `rec.infinite-recursion` (in the ordinary top k), `rec.convergence` (in the ordinary top k)
- pc02d: `rec.iteration-similarities` (in the ordinary top k), `rec.definition` (in the ordinary top k), `ia.E11.Q06` (not in the ordinary top k)
- pc03d: `ana.insertion-sort` (in the ordinary top k)
- pc04d: `rec.merge-sort-base-case` (in the ordinary top k)
- pc05d: `ana.balanced-vs-degenerate` (in the ordinary top k)
- pc06d: `ana.bst-search-height` (in the ordinary top k)
- pc07d: `ia.E10.Q07` (in the ordinary top k), `ana.bst-search-height` (in the ordinary top k)
- pc08d: `rec.divide-and-conquer` (in the ordinary top k)

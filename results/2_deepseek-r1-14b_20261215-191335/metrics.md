# Metrics for `2_deepseek-r1-14b_20261215-191335`

Condition 2 (rag), model `deepseek-r1:14b`, evaluated 2026-12-16T03:43:42+00:00.

- Predictions: 63 records, 0 errors, 1 cached calls
- Gold: 63 of 63 rows labelled
- Citation validity (model): 0.961 (49/51 records citing student spans)
- Coverage (not abstaining): 0.968

## Predicted label distribution

| label | n |
|---|---|
| none | 23 |
| BOsearchLinearScan | 13 |
| other_error | 9 |
| BObestCaseSmallestInput | 5 |
| BCevaluation | 4 |
| BObestWorstSwapped | 3 |
| BaseCaseNotNeeded | 2 |
| insufficient_evidence | 2 |
| MMstep | 2 |

## Scores

| metric | value |
|---|---|
| macro-F1 (over 7 gold classes) | 0.619 |
| 95% bootstrap CI (2000 resamples, seed 0) | [0.486, 0.735] |
| macro-F1 excluding `insufficient_evidence` | 0.626 |
| four-way macro-F1 (taxonomy / none / other_error / insufficient_evidence) | 0.636 |
| accuracy | 0.667 |
| coverage | 0.968 |
| accuracy on covered subset | 0.656 |
| rows scored / missing predictions | 63 / 0 |
| gold citation validity | 1.000 (22/22) |

## Per-class

| label | P | R | F1 | support | predicted |
|---|---|---|---|---|---|
| none | 0.913 | 0.808 | 0.857 | 26 | 23 |
| other_error | 0.556 | 0.357 | 0.435 | 14 | 9 |
| insufficient_evidence | 1.000 | 0.400 | 0.571 | 5 | 2 |
| BObestWorstSwapped | 0.667 | 1.000 | 0.800 | 2 | 3 |
| BObestCaseSmallestInput | 1.000 | 1.000 | 1.000 | 5 | 5 |
| BOsearchLinearScan | 0.538 | 0.875 | 0.667 | 8 | 13 |
| BOsearchVsSort | 0.000 | 0.000 | 0.000 | 3 | 0 |

## Confusion matrix (rows = gold, columns = predicted)

| gold \ pred | none | other_error | insufficient_evidence | BObestWorstSwapped | BObestCaseSmallestInput | BOsearchLinearScan | BOsearchVsSort | BCevaluation | BaseCaseNotNeeded | MMstep |
|---|---|---|---|---|---|---|---|---|---|---|
| none | 21 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| other_error | 0 | 5 | 0 | 1 | 0 | 3 | 0 | 3 | 1 | 1 |
| insufficient_evidence | 2 | 0 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| BObestWorstSwapped | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| BObestCaseSmallestInput | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| BOsearchLinearScan | 0 | 1 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 |
| BOsearchVsSort | 0 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| BCevaluation | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BaseCaseNotNeeded | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MMstep | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

_Caveat: rows cluster by question (7 questions), so a row-level bootstrap understates variance._

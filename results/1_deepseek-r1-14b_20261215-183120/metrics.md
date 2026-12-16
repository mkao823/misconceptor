# Metrics for `1_deepseek-r1-14b_20261215-183120`

Condition 1 (direct), model `deepseek-r1:14b`, evaluated 2026-12-16T03:12:23+00:00.

- Predictions: 62 records, 1 errors, 1 cached calls
- Gold: 63 of 63 rows labelled
- Citation validity (model): 0.980 (49/50 records citing student spans)
- Coverage (not abstaining): 1.000

## Predicted label distribution

| label | n |
|---|---|
| none | 25 |
| other_error | 11 |
| BOsearchLinearScan | 10 |
| BCevaluation | 4 |
| BObestCaseSmallestInput | 3 |
| InfiniteExecution | 2 |
| BaseCaseNotNeeded | 2 |
| BObestWorstSwapped | 2 |
| MMstep | 1 |
| RCwrite | 1 |
| RecursiveMethodNeedsIfElse | 1 |

## Scores

| metric | value |
|---|---|
| macro-F1 (over 7 gold classes) | 0.453 |
| 95% bootstrap CI (2000 resamples, seed 0) | [0.315, 0.566] |
| macro-F1 excluding `insufficient_evidence` | 0.529 |
| four-way macro-F1 (taxonomy / none / other_error / insufficient_evidence) | 0.431 |
| accuracy | 0.556 |
| coverage | 1.000 |
| accuracy on covered subset | 0.556 |
| rows scored / missing predictions | 63 / 1 |
| gold citation validity | 1.000 (22/22) |

## Per-class

| label | P | R | F1 | support | predicted |
|---|---|---|---|---|---|
| none | 0.760 | 0.731 | 0.745 | 26 | 25 |
| other_error | 0.455 | 0.357 | 0.400 | 14 | 11 |
| insufficient_evidence | 0.000 | 0.000 | 0.000 | 5 | 0 |
| BObestWorstSwapped | 0.500 | 0.500 | 0.500 | 2 | 2 |
| BObestCaseSmallestInput | 1.000 | 0.600 | 0.750 | 5 | 3 |
| BOsearchLinearScan | 0.700 | 0.875 | 0.778 | 8 | 10 |
| BOsearchVsSort | 0.000 | 0.000 | 0.000 | 3 | 0 |

## Confusion matrix (rows = gold, columns = predicted)

| gold \ pred | none | other_error | insufficient_evidence | BObestWorstSwapped | BObestCaseSmallestInput | BOsearchLinearScan | BOsearchVsSort | InfiniteExecution | BCevaluation | MMstep | BaseCaseNotNeeded | RCwrite | __missing__ | RecursiveMethodNeedsIfElse |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| none | 19 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |
| other_error | 3 | 5 | 0 | 1 | 0 | 1 | 0 | 0 | 2 | 1 | 1 | 0 | 0 | 0 |
| insufficient_evidence | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| BObestWorstSwapped | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BObestCaseSmallestInput | 0 | 2 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BOsearchLinearScan | 0 | 1 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BOsearchVsSort | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| InfiniteExecution | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BCevaluation | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MMstep | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BaseCaseNotNeeded | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RCwrite | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| __missing__ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RecursiveMethodNeedsIfElse | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

_Caveat: rows cluster by question (7 questions), so a row-level bootstrap understates variance._

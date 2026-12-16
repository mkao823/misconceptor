# Metrics for `1_devstral_20261215-182339`

Condition 1 (direct), model `devstral`, evaluated 2026-12-16T03:12:23+00:00.

- Predictions: 63 records, 0 errors, 1 cached calls
- Gold: 63 of 63 rows labelled
- Citation validity (model): 0.980 (48/49 records citing student spans)
- Coverage (not abstaining): 0.984

## Predicted label distribution

| label | n |
|---|---|
| other_error | 29 |
| none | 13 |
| BOsearchLinearScan | 9 |
| BObestWorstSwapped | 4 |
| MMlooping | 3 |
| BObestCaseSmallestInput | 2 |
| BaseCaseNotNeeded | 1 |
| BCevaluation | 1 |
| insufficient_evidence | 1 |

## Scores

| metric | value |
|---|---|
| macro-F1 (over 7 gold classes) | 0.473 |
| 95% bootstrap CI (2000 resamples, seed 0) | [0.312, 0.613] |
| macro-F1 excluding `insufficient_evidence` | 0.497 |
| four-way macro-F1 (taxonomy / none / other_error / insufficient_evidence) | 0.559 |
| accuracy | 0.556 |
| coverage | 0.984 |
| accuracy on covered subset | 0.548 |
| rows scored / missing predictions | 63 / 0 |
| gold citation validity | 1.000 (22/22) |

## Per-class

| label | P | R | F1 | support | predicted |
|---|---|---|---|---|---|
| none | 1.000 | 0.500 | 0.667 | 26 | 13 |
| other_error | 0.448 | 0.929 | 0.605 | 14 | 29 |
| insufficient_evidence | 1.000 | 0.200 | 0.333 | 5 | 1 |
| BObestWorstSwapped | 0.500 | 1.000 | 0.667 | 2 | 4 |
| BObestCaseSmallestInput | 1.000 | 0.400 | 0.571 | 5 | 2 |
| BOsearchLinearScan | 0.444 | 0.500 | 0.471 | 8 | 9 |
| BOsearchVsSort | 0.000 | 0.000 | 0.000 | 3 | 0 |

## Confusion matrix (rows = gold, columns = predicted)

| gold \ pred | none | other_error | insufficient_evidence | BObestWorstSwapped | BObestCaseSmallestInput | BOsearchLinearScan | BOsearchVsSort | BaseCaseNotNeeded | BCevaluation | MMlooping |
|---|---|---|---|---|---|---|---|---|---|---|
| none | 13 | 7 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 3 |
| other_error | 0 | 13 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| insufficient_evidence | 0 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| BObestWorstSwapped | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| BObestCaseSmallestInput | 0 | 2 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| BOsearchLinearScan | 0 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 |
| BOsearchVsSort | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| BaseCaseNotNeeded | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BCevaluation | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MMlooping | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

_Caveat: rows cluster by question (7 questions), so a row-level bootstrap understates variance._

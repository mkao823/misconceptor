# Metrics for `2_devstral_20261215-185641`

Condition 2 (rag), model `devstral`, evaluated 2026-12-16T03:31:41+00:00.

- Predictions: 63 records, 0 errors, 1 cached calls
- Gold: 63 of 63 rows labelled
- Citation validity (model): 1.000 (62/62 records citing student spans)
- Coverage (not abstaining): 0.984

## Predicted label distribution

| label | n |
|---|---|
| other_error | 22 |
| none | 21 |
| BObestCaseSmallestInput | 5 |
| BObestWorstSwapped | 4 |
| BOsearchLinearScan | 4 |
| BOsearchVsSort | 2 |
| BCwrite | 1 |
| BCevaluation | 1 |
| insufficient_evidence | 1 |
| MMlooping | 1 |
| BaseCaseNotNeeded | 1 |

## Scores

| metric | value |
|---|---|
| macro-F1 (over 7 gold classes) | 0.676 |
| 95% bootstrap CI (2000 resamples, seed 0) | [0.502, 0.809] |
| macro-F1 excluding `insufficient_evidence` | 0.733 |
| four-way macro-F1 (taxonomy / none / other_error / insufficient_evidence) | 0.625 |
| accuracy | 0.698 |
| coverage | 0.984 |
| accuracy on covered subset | 0.694 |
| rows scored / missing predictions | 63 / 0 |
| gold citation validity | 1.000 (22/22) |

## Per-class

| label | P | R | F1 | support | predicted |
|---|---|---|---|---|---|
| none | 0.952 | 0.769 | 0.851 | 26 | 21 |
| other_error | 0.500 | 0.786 | 0.611 | 14 | 22 |
| insufficient_evidence | 1.000 | 0.200 | 0.333 | 5 | 1 |
| BObestWorstSwapped | 0.500 | 1.000 | 0.667 | 2 | 4 |
| BObestCaseSmallestInput | 0.800 | 0.800 | 0.800 | 5 | 5 |
| BOsearchLinearScan | 1.000 | 0.500 | 0.667 | 8 | 4 |
| BOsearchVsSort | 1.000 | 0.667 | 0.800 | 3 | 2 |

## Confusion matrix (rows = gold, columns = predicted)

| gold \ pred | none | other_error | insufficient_evidence | BObestWorstSwapped | BObestCaseSmallestInput | BOsearchLinearScan | BOsearchVsSort | BCwrite | BCevaluation | MMlooping | BaseCaseNotNeeded |
|---|---|---|---|---|---|---|---|---|---|---|---|
| none | 20 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| other_error | 0 | 11 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| insufficient_evidence | 1 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BObestWorstSwapped | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BObestCaseSmallestInput | 0 | 0 | 0 | 1 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| BOsearchLinearScan | 0 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| BOsearchVsSort | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| BCwrite | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BCevaluation | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MMlooping | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BaseCaseNotNeeded | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

_Caveat: rows cluster by question (7 questions), so a row-level bootstrap understates variance._

# Metrics for `3_devstral_20261215-173543`

Condition 3 (taxonomy_fewshot), model `devstral`, evaluated 2026-12-16T03:12:23+00:00.

- Predictions: 63 records, 0 errors, 4 cached calls
- Gold: 63 of 63 rows labelled
- Citation validity (model): 1.000 (50/50 records citing student spans)
- Coverage (not abstaining): 0.952

## Predicted label distribution

| label | n |
|---|---|
| none | 16 |
| BOsearchLinearScan | 12 |
| BObestCaseSmallestInput | 8 |
| other_error | 6 |
| MMlooping | 6 |
| BaseCaseNotNeeded | 4 |
| BOsearchVsSort | 4 |
| insufficient_evidence | 3 |
| BCwrite | 2 |
| InfiniteExecution | 1 |
| BObestWorstSwapped | 1 |

## Scores

| metric | value |
|---|---|
| macro-F1 (over 7 gold classes) | 0.672 |
| 95% bootstrap CI (2000 resamples, seed 0) | [0.494, 0.791] |
| macro-F1 excluding `insufficient_evidence` | 0.742 |
| four-way macro-F1 (taxonomy / none / other_error / insufficient_evidence) | 0.564 |
| accuracy | 0.635 |
| coverage | 0.952 |
| accuracy on covered subset | 0.650 |
| rows scored / missing predictions | 63 / 0 |
| gold citation validity | 1.000 (22/22) |

## Per-class

| label | P | R | F1 | support | predicted |
|---|---|---|---|---|---|
| none | 1.000 | 0.615 | 0.762 | 26 | 16 |
| other_error | 1.000 | 0.429 | 0.600 | 14 | 6 |
| insufficient_evidence | 0.333 | 0.200 | 0.250 | 5 | 3 |
| BObestWorstSwapped | 1.000 | 0.500 | 0.667 | 2 | 1 |
| BObestCaseSmallestInput | 0.625 | 1.000 | 0.769 | 5 | 8 |
| BOsearchLinearScan | 0.667 | 1.000 | 0.800 | 8 | 12 |
| BOsearchVsSort | 0.750 | 1.000 | 0.857 | 3 | 4 |

## Confusion matrix (rows = gold, columns = predicted)

| gold \ pred | none | other_error | insufficient_evidence | BObestWorstSwapped | BObestCaseSmallestInput | BOsearchLinearScan | BOsearchVsSort | BaseCaseNotNeeded | InfiniteExecution | BCwrite | MMlooping |
|---|---|---|---|---|---|---|---|---|---|---|---|
| none | 16 | 0 | 2 | 0 | 1 | 0 | 0 | 2 | 1 | 1 | 3 |
| other_error | 0 | 6 | 0 | 0 | 1 | 3 | 1 | 1 | 0 | 1 | 1 |
| insufficient_evidence | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 2 |
| BObestWorstSwapped | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| BObestCaseSmallestInput | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| BOsearchLinearScan | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 0 | 0 | 0 |
| BOsearchVsSort | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| BaseCaseNotNeeded | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| InfiniteExecution | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BCwrite | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MMlooping | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

_Caveat: rows cluster by question (7 questions), so a row-level bootstrap understates variance._

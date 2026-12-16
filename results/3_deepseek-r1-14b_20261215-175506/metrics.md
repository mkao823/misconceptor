# Metrics for `3_deepseek-r1-14b_20261215-175506`

Condition 3 (taxonomy_fewshot), model `deepseek-r1:14b`, evaluated 2026-12-16T03:12:23+00:00.

- Predictions: 63 records, 0 errors, 4 cached calls
- Gold: 63 of 63 rows labelled
- Citation validity (model): 0.973 (36/37 records citing student spans)
- Coverage (not abstaining): 0.921

## Predicted label distribution

| label | n |
|---|---|
| none | 21 |
| other_error | 10 |
| BOsearchLinearScan | 10 |
| BObestCaseSmallestInput | 6 |
| insufficient_evidence | 5 |
| BOsearchVsSort | 3 |
| BCwrite | 2 |
| BObestWorstSwapped | 2 |
| InfiniteExecution | 1 |
| BCevaluation | 1 |
| MMlooping | 1 |
| RecursiveMethodNeedsIfElse | 1 |

## Scores

| metric | value |
|---|---|
| macro-F1 (over 7 gold classes) | 0.642 |
| 95% bootstrap CI (2000 resamples, seed 0) | [0.462, 0.779] |
| macro-F1 excluding `insufficient_evidence` | 0.682 |
| four-way macro-F1 (taxonomy / none / other_error / insufficient_evidence) | 0.616 |
| accuracy | 0.667 |
| coverage | 0.921 |
| accuracy on covered subset | 0.690 |
| rows scored / missing predictions | 63 / 0 |
| gold citation validity | 1.000 (22/22) |

## Per-class

| label | P | R | F1 | support | predicted |
|---|---|---|---|---|---|
| none | 0.952 | 0.769 | 0.851 | 26 | 21 |
| other_error | 0.600 | 0.429 | 0.500 | 14 | 10 |
| insufficient_evidence | 0.400 | 0.400 | 0.400 | 5 | 5 |
| BObestWorstSwapped | 0.500 | 0.500 | 0.500 | 2 | 2 |
| BObestCaseSmallestInput | 0.833 | 1.000 | 0.909 | 5 | 6 |
| BOsearchLinearScan | 0.600 | 0.750 | 0.667 | 8 | 10 |
| BOsearchVsSort | 0.667 | 0.667 | 0.667 | 3 | 3 |

## Confusion matrix (rows = gold, columns = predicted)

| gold \ pred | none | other_error | insufficient_evidence | BObestWorstSwapped | BObestCaseSmallestInput | BOsearchLinearScan | BOsearchVsSort | InfiniteExecution | BCwrite | BCevaluation | MMlooping | RecursiveMethodNeedsIfElse |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| none | 20 | 2 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 |
| other_error | 0 | 6 | 2 | 1 | 0 | 2 | 1 | 0 | 2 | 0 | 0 | 0 |
| insufficient_evidence | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| BObestWorstSwapped | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BObestCaseSmallestInput | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BOsearchLinearScan | 0 | 2 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| BOsearchVsSort | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| InfiniteExecution | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BCwrite | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BCevaluation | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MMlooping | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RecursiveMethodNeedsIfElse | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

_Caveat: rows cluster by question (7 questions), so a row-level bootstrap understates variance._

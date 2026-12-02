# Metrics for `4_gpt-oss-20b_20261201-182939`

Condition 4 (critic_loop), model `gpt-oss:20b`, evaluated 2026-12-02T03:05:31+00:00.

- Predictions: 62 records, 1 errors, 1 cached calls
- Gold: 63 of 63 rows labelled
- Citation validity (model): 1.000 (39/39 records citing student spans)
- Coverage (not abstaining): 0.984

## Predicted label distribution

| label | n |
|---|---|
| none | 24 |
| other_error | 21 |
| BOsearchLinearScan | 6 |
| BObestCaseSmallestInput | 4 |
| BObestWorstSwapped | 3 |
| BOsearchVsSort | 2 |
| BCwrite | 1 |
| insufficient_evidence | 1 |

## Scores

| metric | value |
|---|---|
| macro-F1 (over 7 gold classes) | 0.763 |
| 95% bootstrap CI (2000 resamples, seed 0) | [0.599, 0.891] |
| macro-F1 excluding `insufficient_evidence` | 0.835 |
| four-way macro-F1 (taxonomy / none / other_error / insufficient_evidence) | 0.713 |
| accuracy | 0.810 |
| coverage | 0.984 |
| accuracy on covered subset | 0.806 |
| rows scored / missing predictions | 63 / 1 |
| gold citation validity | 1.000 (22/22) |

## Per-class

| label | P | R | F1 | support | predicted |
|---|---|---|---|---|---|
| none | 0.958 | 0.885 | 0.920 | 26 | 24 |
| other_error | 0.619 | 0.929 | 0.743 | 14 | 21 |
| insufficient_evidence | 1.000 | 0.200 | 0.333 | 5 | 1 |
| BObestWorstSwapped | 0.667 | 1.000 | 0.800 | 2 | 3 |
| BObestCaseSmallestInput | 1.000 | 0.800 | 0.889 | 5 | 4 |
| BOsearchLinearScan | 1.000 | 0.750 | 0.857 | 8 | 6 |
| BOsearchVsSort | 1.000 | 0.667 | 0.800 | 3 | 2 |

## Confusion matrix (rows = gold, columns = predicted)

| gold \ pred | none | other_error | insufficient_evidence | BObestWorstSwapped | BObestCaseSmallestInput | BOsearchLinearScan | BOsearchVsSort | BCwrite | __missing__ |
|---|---|---|---|---|---|---|---|---|---|
| none | 23 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| other_error | 0 | 13 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| insufficient_evidence | 1 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| BObestWorstSwapped | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| BObestCaseSmallestInput | 0 | 0 | 0 | 1 | 4 | 0 | 0 | 0 | 0 |
| BOsearchLinearScan | 0 | 2 | 0 | 0 | 0 | 6 | 0 | 0 | 0 |
| BOsearchVsSort | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| BCwrite | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| __missing__ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Comparison with `3_gpt-oss-20b_20261122-045620`

- macro-F1 this = 0.763, other = 0.757
- paired bootstrap (this minus other): 0.006 [0.000, 0.021], p = 0.710
- McNemar exact: b = 0, c = 1, p = 1.000

_Caveat: rows cluster by question (7 questions), so a row-level bootstrap understates variance._

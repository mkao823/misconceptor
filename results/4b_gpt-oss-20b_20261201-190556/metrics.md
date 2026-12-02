# Metrics for `4b_gpt-oss-20b_20261201-190556`

Condition 4b (self_consistency), model `gpt-oss:20b`, evaluated 2026-12-02T03:53:04+00:00.

- Predictions: 63 records, 0 errors, 1 cached calls
- Gold: 63 of 63 rows labelled
- Citation validity (model): 0.974 (37/38 records citing student spans)
- Coverage (not abstaining): 0.984

## Predicted label distribution

| label | n |
|---|---|
| none | 26 |
| other_error | 19 |
| BOsearchLinearScan | 7 |
| BObestCaseSmallestInput | 5 |
| BObestWorstSwapped | 2 |
| BOsearchVsSort | 2 |
| BCwrite | 1 |
| insufficient_evidence | 1 |

## Scores

| metric | value |
|---|---|
| macro-F1 (over 7 gold classes) | 0.812 |
| 95% bootstrap CI (2000 resamples, seed 0) | [0.648, 0.914] |
| macro-F1 excluding `insufficient_evidence` | 0.892 |
| four-way macro-F1 (taxonomy / none / other_error / insufficient_evidence) | 0.749 |
| accuracy | 0.857 |
| coverage | 0.984 |
| accuracy on covered subset | 0.855 |
| rows scored / missing predictions | 63 / 0 |
| gold citation validity | 1.000 (22/22) |

## Per-class

| label | P | R | F1 | support | predicted |
|---|---|---|---|---|---|
| none | 0.962 | 0.962 | 0.962 | 26 | 26 |
| other_error | 0.684 | 0.929 | 0.788 | 14 | 19 |
| insufficient_evidence | 1.000 | 0.200 | 0.333 | 5 | 1 |
| BObestWorstSwapped | 1.000 | 1.000 | 1.000 | 2 | 2 |
| BObestCaseSmallestInput | 1.000 | 1.000 | 1.000 | 5 | 5 |
| BOsearchLinearScan | 0.857 | 0.750 | 0.800 | 8 | 7 |
| BOsearchVsSort | 1.000 | 0.667 | 0.800 | 3 | 2 |

## Confusion matrix (rows = gold, columns = predicted)

| gold \ pred | none | other_error | insufficient_evidence | BObestWorstSwapped | BObestCaseSmallestInput | BOsearchLinearScan | BOsearchVsSort | BCwrite |
|---|---|---|---|---|---|---|---|---|
| none | 25 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| other_error | 0 | 13 | 0 | 0 | 0 | 0 | 0 | 1 |
| insufficient_evidence | 1 | 3 | 1 | 0 | 0 | 0 | 0 | 0 |
| BObestWorstSwapped | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| BObestCaseSmallestInput | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 |
| BOsearchLinearScan | 0 | 2 | 0 | 0 | 0 | 6 | 0 | 0 |
| BOsearchVsSort | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 0 |
| BCwrite | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Comparison with `4_gpt-oss-20b_20261201-182939`

- macro-F1 this = 0.812, other = 0.763
- paired bootstrap (this minus other): 0.049 [-0.009, 0.134], p = 0.253
- McNemar exact: b = 0, c = 3, p = 0.250

_Caveat: rows cluster by question (7 questions), so a row-level bootstrap understates variance._

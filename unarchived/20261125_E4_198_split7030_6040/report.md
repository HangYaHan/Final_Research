# 2026-11-25 E4 198 random splits: 70/30 and 60/40

Status: exploratory. In-domain random splits; relative shape only.

## Key findings

- 70/30 best: PCA+MLP median rel-L2 0.0868.
- 60/40 best: PCA+MLP median rel-L2 0.0905.
- PCA+MLP median: 70/30 0.0868; 60/40 0.0905.
- BSpline+MLP median: 70/30 0.1359; 60/40 0.1333.
- BSpline+MLP minus PCA+MLP: 70/30 +0.0453 (better in 0% splits); 60/40 +0.0469 (better in 0% splits).
- MLP seed median std across methods/ratios: max 0.0057; 3-seed scan and 5-seed final are effectively identical.

## Data

- 198 pairs = E4 68 + SUN 11 + NEW119.
- G0 10 excluded from this experiment.
- 119 new pairs are one source/session; random split is not external validation.
- Pairing is file-order, not timestamp-based.

## Protocol

- Stratified by `dataset × batch`.
- 20 repeats per ratio.
- 70/30: train 138 / test 60.
- 60/40: train 118 / test 80.
- Per split: scaler, PCA, B-spline selection and all regressions fit on train only.
- B-spline parameters: 5-fold inner CV on each training set.
- MLP seeds: 3-seed scan, 5-seed final.
- Random split leaks same-source NEW119 across train/test; use grouped holdout for external evidence.

## Final 5-seed results

### 70/30

| method | n_test | repeats | rel-L2 mean | rel-L2 median | repeat median mean±std | SAM median | envelope median | MLP seed std |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PCA+MLP | 60 | 20 | 0.1946 | 0.0868 | 0.0923±0.0219 | 4.19 | 0.0766 | 0.0047 |
| PCA+XGBoost | 60 | 20 | 0.2472 | 0.1053 | 0.1161±0.0345 | 5.01 | 0.0962 | 0.0000 |
| BSplineSmooth+PCA+MLP | 60 | 20 | 0.2833 | 0.1184 | 0.1213±0.0277 | 5.49 | 0.0867 | 0.0057 |
| PCA+OLS | 60 | 20 | 0.2643 | 0.1337 | 0.1359±0.0257 | 6.42 | 0.1063 | 0.0000 |
| BSpline+MLP | 60 | 20 | 0.3168 | 0.1359 | 0.1375±0.0291 | 5.66 | 0.0986 | 0.0032 |
| PCA+Ridge | 60 | 20 | 0.2611 | 0.1367 | 0.1357±0.0221 | 6.86 | 0.1136 | 0.0000 |
| BSplineSmooth+PCA+Ridge | 60 | 20 | 0.3463 | 0.1514 | 0.1514±0.0227 | 7.75 | 0.1225 | 0.0000 |
| BSpline+Ridge | 60 | 20 | 0.3721 | 0.1544 | 0.1549±0.0207 | 7.84 | 0.1228 | 0.0000 |

### 60/40

| method | n_test | repeats | rel-L2 mean | rel-L2 median | repeat median mean±std | SAM median | envelope median | MLP seed std |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PCA+MLP | 80 | 20 | 0.2035 | 0.0905 | 0.0912±0.0195 | 4.28 | 0.0765 | 0.0029 |
| PCA+XGBoost | 80 | 20 | 0.2459 | 0.1056 | 0.1132±0.0306 | 4.90 | 0.0936 | 0.0000 |
| BSplineSmooth+PCA+MLP | 80 | 20 | 0.2844 | 0.1152 | 0.1137±0.0186 | 5.44 | 0.0836 | 0.0029 |
| PCA+OLS | 80 | 20 | 0.2735 | 0.1286 | 0.1330±0.0201 | 6.43 | 0.1061 | 0.0000 |
| PCA+Ridge | 80 | 20 | 0.2677 | 0.1320 | 0.1330±0.0159 | 6.65 | 0.1106 | 0.0000 |
| BSpline+MLP | 80 | 20 | 0.3230 | 0.1333 | 0.1360±0.0231 | 5.49 | 0.0938 | 0.0032 |
| BSplineSmooth+PCA+Ridge | 80 | 20 | 0.3461 | 0.1485 | 0.1484±0.0207 | 7.50 | 0.1178 | 0.0000 |
| BSpline+Ridge | 80 | 20 | 0.3764 | 0.1504 | 0.1518±0.0178 | 7.69 | 0.1181 | 0.0000 |

## MLP seed variance

| ratio | method | seed median mean | seed std | range |
|---|---|---:|---:|---:|
| 6040 | BSpline+MLP | 0.1323 | 0.0032 | 0.0099 |
| 6040 | BSplineSmooth+PCA+MLP | 0.1156 | 0.0029 | 0.0076 |
| 6040 | PCA+MLP | 0.0908 | 0.0029 | 0.0077 |
| 7030 | BSpline+MLP | 0.1368 | 0.0032 | 0.0095 |
| 7030 | BSplineSmooth+PCA+MLP | 0.1185 | 0.0057 | 0.0154 |
| 7030 | PCA+MLP | 0.0883 | 0.0047 | 0.0122 |

## Paired method deltas

| ratio | reference | candidate | mean delta | std | candidate better fraction |
|---|---|---|---:|---:|---:|
| 7030 | PCA+MLP | BSpline+MLP | 0.0453 | 0.0179 | 0.00 |
| 7030 | PCA+Ridge | BSpline+Ridge | 0.0192 | 0.0155 | 0.00 |
| 7030 | PCA+MLP | BSplineSmooth+PCA+MLP | 0.0279 | 0.0152 | 0.00 |
| 7030 | PCA+Ridge | BSplineSmooth+PCA+Ridge | 0.0157 | 0.0138 | 0.05 |
| 6040 | PCA+MLP | BSpline+MLP | 0.0469 | 0.0241 | 0.00 |
| 6040 | PCA+Ridge | BSpline+Ridge | 0.0188 | 0.0130 | 0.05 |
| 6040 | PCA+MLP | BSplineSmooth+PCA+MLP | 0.0246 | 0.0136 | 0.05 |
| 6040 | PCA+Ridge | BSplineSmooth+PCA+Ridge | 0.0154 | 0.0164 | 0.15 |

## B-spline selection frequency

| ratio | model | m | lambda | count |
|---|---|---:|---:|---:|
| 6040 | BSpline | 8 | 1.0 | 14 |
| 7030 | BSpline | 8 | 1.0 | 13 |
| 7030 | BSplineSmooth+PCA+Ridge | 40 | 100.0 | 13 |
| 6040 | BSplineSmooth+PCA+Ridge | 40 | 100.0 | 10 |
| 6040 | BSplineSmooth+PCA+Ridge | 40 | 10.0 | 6 |
| 7030 | BSplineSmooth+PCA+Ridge | 40 | 1.0 | 4 |
| 6040 | BSplineSmooth+PCA+Ridge | 40 | 1.0 | 4 |
| 7030 | BSplineSmooth+PCA+Ridge | 40 | 10.0 | 3 |
| 7030 | BSpline | 24 | 0.1 | 2 |
| 6040 | BSpline | 24 | 1.0 | 2 |
| 7030 | BSpline | 12 | 1.0 | 1 |
| 7030 | BSpline | 8 | 0.1 | 1 |
| 7030 | BSpline | 20 | 0.1 | 1 |
| 7030 | BSpline | 24 | 1.0 | 1 |
| 7030 | BSpline | 8 | 0.01 | 1 |
| 6040 | BSpline | 20 | 0.1 | 1 |
| 6040 | BSpline | 12 | 0.001 | 1 |
| 6040 | BSpline | 12 | 0.0 | 1 |
| 6040 | BSpline | 16 | 0.1 | 1 |

## Validation

- 20 repeats per ratio; 40 splits total.
- 70/30: train 138 / test 60; 60/40: train 118 / test 80.
- `split_assignments.csv`: 7920 rows; all train/test counts correct.
- `per_sample.csv`: 56000 rows; 0 non-finite metrics.
- 3-seed scan vs 5-seed final median rel-L2: max absolute difference `0.00174`.
- `validation_split.json` records the checks.

## Caveats

- Random split is in-domain, not cross-source generalization.
- 119 new samples are same session/source.
- frame_sat=1 persists with sat=0.
- No absolute SPD, Lux or CCT claim.
- No commit.

# 2026-11-25 E4 198 pairs + B-spline

Status: exploratory. Relative shape only; no absolute SPD, Lux or CCT conclusion.

## Key findings

- Old79 baseline reproduced: PCA+Ridge median rel-L2 `0.3385`, PCA+MLP `0.2790`.
- LOO198 NEW_119 median `0.037` is same-source leakage, not accuracy evidence.
- Grouped `new119` external: BSpline+MLP median `0.2321`, best; PCA+MLP `0.2430`; BSpline+Ridge `0.2834`.
- G0 external: PCA+MLP median `0.2449`; BSpline+MLP `0.2807`. B-spline not better on G0.
- B-spline+Ridge is consistently worse than PCA+Ridge; fixed basis plus linear regression is insufficient here.
- Adding 119 same-source samples does not improve the E4 subset LOO error.

## Data

- New pairs: 119.
- Pairing: file order (`pairing_method=file_order`); no timestamp pairing.
- TCS total vs HPCS Lux Spearman: 0.899.
- Lux range: 17.02 to 36407.35 lx.
- TCS max count: 49896; sat=0; frame_sat counts: {'0': 0, '1': 119}.
- 119 new samples are one source/session; LOO198 is same-source leaky.

## B-spline selection on old79

- B-spline basis: m=24, lambda=0.01, old79 LOO median=0.3761.
- Smoothing + PCA+Ridge: m=40, lambda=0.001, old79 LOO median=0.3324.

## LOO198

### E4_20261104

| method | n | rel-L2 mean | rel-L2 median | SAM median |
|---|---:|---:|---:|---:|
| PCA+MLP | 68 | 0.4104 | 0.3142 | 12.62 |
| BSplineSmooth+PCA+MLP | 68 | 0.4167 | 0.3306 | 13.03 |
| BSpline+MLP | 68 | 0.4397 | 0.3318 | 12.82 |
| PCA+XGBoost | 68 | 0.5202 | 0.4359 | 16.20 |
| PCA+Ridge | 68 | 0.5618 | 0.4883 | 19.04 |
| BSplineSmooth+PCA+Ridge | 68 | 0.5727 | 0.4998 | 19.02 |
| PCA+OLS | 68 | 0.5758 | 0.5101 | 20.54 |
| BSpline+Ridge | 68 | 0.6225 | 0.5505 | 19.07 |

### SUN_20261120

| method | n | rel-L2 mean | rel-L2 median | SAM median |
|---|---:|---:|---:|---:|
| PCA+MLP | 11 | 0.2106 | 0.1741 | 9.70 |
| BSplineSmooth+PCA+MLP | 11 | 0.2139 | 0.1849 | 9.70 |
| BSpline+MLP | 11 | 0.2261 | 0.1872 | 10.23 |
| PCA+XGBoost | 11 | 0.2487 | 0.2101 | 12.13 |
| BSpline+Ridge | 11 | 0.2514 | 0.2124 | 11.48 |
| PCA+OLS | 11 | 0.2423 | 0.2236 | 9.12 |
| BSplineSmooth+PCA+Ridge | 11 | 0.2533 | 0.2240 | 11.44 |
| PCA+Ridge | 11 | 0.2501 | 0.2282 | 11.38 |

### NEW_20261125

| method | n | rel-L2 mean | rel-L2 median | SAM median |
|---|---:|---:|---:|---:|
| PCA+MLP | 119 | 0.0654 | 0.0370 | 1.63 |
| BSplineSmooth+PCA+MLP | 119 | 0.0718 | 0.0431 | 2.04 |
| PCA+XGBoost | 119 | 0.0812 | 0.0447 | 2.34 |
| BSpline+MLP | 119 | 0.0739 | 0.0469 | 2.50 |
| PCA+OLS | 119 | 0.0907 | 0.0673 | 3.57 |
| PCA+Ridge | 119 | 0.0918 | 0.0765 | 4.06 |
| BSplineSmooth+PCA+Ridge | 119 | 0.0946 | 0.0788 | 4.22 |
| BSpline+Ridge | 119 | 0.0976 | 0.0809 | 4.36 |

## Grouped holdout

### batch1_31

| method | n | rel-L2 mean | rel-L2 median | SAM median |
|---|---:|---:|---:|---:|
| BSplineSmooth+PCA+MLP | 31 | 0.4923 | 0.4057 | 17.52 |
| PCA+MLP | 31 | 0.4867 | 0.4142 | 17.38 |
| PCA+OLS | 31 | 0.5566 | 0.4902 | 19.87 |
| BSpline+MLP | 31 | 0.6051 | 0.5440 | 19.45 |
| PCA+XGBoost | 31 | 0.6324 | 0.5716 | 23.63 |
| PCA+Ridge | 31 | 0.6364 | 0.6250 | 19.67 |
| BSplineSmooth+PCA+Ridge | 31 | 0.6555 | 0.6364 | 19.67 |
| BSpline+Ridge | 31 | 0.6945 | 0.6987 | 19.78 |

### batch2_23

| method | n | rel-L2 mean | rel-L2 median | SAM median |
|---|---:|---:|---:|---:|
| PCA+MLP | 23 | 0.5038 | 0.4599 | 21.21 |
| BSpline+MLP | 23 | 0.5755 | 0.5112 | 24.33 |
| BSpline+Ridge | 23 | 0.5424 | 0.5269 | 29.69 |
| BSplineSmooth+PCA+MLP | 23 | 0.5544 | 0.5296 | 27.69 |
| BSplineSmooth+PCA+Ridge | 23 | 0.5493 | 0.5787 | 31.54 |
| PCA+OLS | 23 | 0.5540 | 0.5888 | 32.67 |
| PCA+Ridge | 23 | 0.5592 | 0.5940 | 31.84 |
| PCA+XGBoost | 23 | 0.7425 | 0.6551 | 26.96 |

### batch3_14

| method | n | rel-L2 mean | rel-L2 median | SAM median |
|---|---:|---:|---:|---:|
| PCA+XGBoost | 14 | 0.9047 | 1.0119 | 26.61 |
| PCA+MLP | 14 | 0.9777 | 1.0549 | 27.12 |
| BSplineSmooth+PCA+MLP | 14 | 1.0057 | 1.0932 | 27.31 |
| PCA+Ridge | 14 | 1.0243 | 1.1011 | 29.15 |
| PCA+OLS | 14 | 1.0300 | 1.1126 | 28.66 |
| BSplineSmooth+PCA+Ridge | 14 | 1.0512 | 1.1314 | 29.13 |
| BSpline+MLP | 14 | 1.0347 | 1.1398 | 27.76 |
| BSpline+Ridge | 14 | 1.0960 | 1.1811 | 29.11 |

### sunlight_11

| method | n | rel-L2 mean | rel-L2 median | SAM median |
|---|---:|---:|---:|---:|
| BSplineSmooth+PCA+MLP | 11 | 0.2313 | 0.2046 | 10.46 |
| PCA+MLP | 11 | 0.2300 | 0.2107 | 10.12 |
| BSpline+MLP | 11 | 0.2587 | 0.2156 | 11.96 |
| PCA+XGBoost | 11 | 0.2810 | 0.2244 | 12.68 |
| BSpline+Ridge | 11 | 0.2686 | 0.2266 | 12.10 |
| BSplineSmooth+PCA+Ridge | 11 | 0.2702 | 0.2416 | 12.09 |
| PCA+Ridge | 11 | 0.2691 | 0.2466 | 12.03 |
| PCA+OLS | 11 | 0.2579 | 0.2492 | 11.61 |

### new119

| method | n | rel-L2 mean | rel-L2 median | SAM median |
|---|---:|---:|---:|---:|
| BSpline+MLP | 119 | 0.2345 | 0.2321 | 12.60 |
| PCA+OLS | 119 | 0.2487 | 0.2376 | 13.59 |
| PCA+MLP | 119 | 0.2479 | 0.2430 | 13.26 |
| BSplineSmooth+PCA+MLP | 119 | 0.2514 | 0.2462 | 13.65 |
| PCA+Ridge | 119 | 0.2902 | 0.2811 | 16.22 |
| BSplineSmooth+PCA+Ridge | 119 | 0.2910 | 0.2819 | 16.27 |
| BSpline+Ridge | 119 | 0.2902 | 0.2834 | 16.23 |
| PCA+XGBoost | 119 | 0.3485 | 0.3512 | 20.07 |

## G0 external

### G0 all

| method | n | rel-L2 mean | rel-L2 median | SAM median |
|---|---:|---:|---:|---:|
| PCA+MLP | 10 | 0.3177 | 0.2449 | 10.60 |
| BSplineSmooth+PCA+MLP | 10 | 0.3139 | 0.2707 | 11.31 |
| BSpline+MLP | 10 | 0.3468 | 0.2807 | 10.17 |
| PCA+XGBoost | 10 | 0.5173 | 0.3842 | 15.58 |
| BSpline+Ridge | 10 | 0.5989 | 0.4403 | 17.79 |
| PCA+Ridge | 10 | 0.5790 | 0.4548 | 17.91 |
| BSplineSmooth+PCA+Ridge | 10 | 0.5890 | 0.4612 | 17.89 |
| PCA+OLS | 10 | 0.5817 | 0.4809 | 19.58 |

### G0 LED

| method | n | rel-L2 mean | rel-L2 median | SAM median |
|---|---:|---:|---:|---:|
| PCA+MLP | 9 | 0.2643 | 0.2164 | 10.24 |
| BSplineSmooth+PCA+MLP | 9 | 0.2605 | 0.2424 | 10.38 |
| BSpline+MLP | 9 | 0.2927 | 0.2593 | 9.42 |
| BSpline+Ridge | 9 | 0.5479 | 0.3437 | 17.16 |
| PCA+Ridge | 9 | 0.5351 | 0.3621 | 17.41 |
| BSplineSmooth+PCA+Ridge | 9 | 0.5438 | 0.3631 | 17.37 |
| PCA+XGBoost | 9 | 0.5436 | 0.3856 | 17.02 |
| PCA+OLS | 9 | 0.5383 | 0.4034 | 18.60 |

## Validation

- Same loader/preprocess, old79 LOO, 1 MLP seed:
  - PCA+Ridge: median `0.3385`, mean `0.4178`.
  - PCA+MLP: median `0.2790`, mean `0.3407`.
- Matches prior old68+11 reference (PCA+Ridge `0.3385`, PCA+MLP `0.2799`).
- All per-sample metrics finite; 3960 LOO rows, 3960 grouped rows, 380 G0 rows.

## Caveats

- LOO198 includes 119 same-source samples; not a generalization estimate.
- New batch pairing is file-order, not timestamp-based.
- frame_sat=1 persists with sat=0; not independently validated saturation.
- B-spline is a fixed basis; results do not imply method novelty.
- No commit.

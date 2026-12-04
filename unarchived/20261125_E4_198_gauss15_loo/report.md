# 2026-11-25 Gaussian-smoothed HPCS targets: LOO198

Status: exploratory. All 198 HPCS targets were Gaussian-smoothed before training.

## Key findings

- PCA+MLP is best on ALL, NEW119, E4 and SUN under Gaussian target.
- ALL Gaussian median: PCA+MLP `0.0650`; BSpline+MLP `0.0736`; PCA+Ridge `0.1064`.
- NEW119 Gaussian median: PCA+MLP `0.0315`; BSpline+MLP `0.0325`.
- E4 Gaussian median: PCA+MLP `0.2257`; raw-model envelope `0.2488`.
- SUN Gaussian median: PCA+MLP `0.1586`; raw-model envelope `0.1570`.
- Gaussian target vs raw-model envelope: ALL `-0.0055`; E4 `-0.0231`; NEW119 `+0.0003`; SUN `+0.0016`.
- B-spline does not beat PCA+MLP on the Gaussian target.
- LOO NEW119 remains same-source and optimistic.

## Target processing

- Raw HPCS: peak-normalized, 400-780 nm, 1 nm.
- Gaussian: sigma = 15.0 nm, mode = reflect, then peak-normalized again.
- TCS sensor input unchanged: `raw / (gain * integration_ms)`.
- LOO198: each sample tested once; training on the other 197 smoothed targets.
- Example predictions come from different LOO folds, not one deployed model.

## Methods

- PCA+OLS, PCA+Ridge, PCA+MLP, PCA+XGBoost.
- BSpline+Ridge, BSpline+MLP.
- PCA K=8. MLP 13-32-16-8, alpha=0.01, 5 seeds.
- B-spline selected on smoothed old79: m=12, lambda=0.0.

## Primary results: Gaussian prediction vs Gaussian truth

### ALL

| method | n | Gaussian rel-L2 mean | Gaussian rel-L2 median | Gaussian SAM median | raw rel-L2 median | seed std |
|---|---:|---:|---:|---:|---:|---:|
| PCA+MLP | 198 | 0.1378 | 0.0650 | 3.14 | 0.1061 | 0.0051 |
| BSpline+MLP | 198 | 0.1393 | 0.0736 | 3.62 | 0.1139 | 0.0069 |
| PCA+XGBoost | 198 | 0.1803 | 0.0847 | 4.22 | 0.1279 | 0.0000 |
| PCA+Ridge | 198 | 0.1982 | 0.1064 | 5.95 | 0.1502 | 0.0000 |
| PCA+OLS | 198 | 0.1983 | 0.1084 | 6.09 | 0.1463 | 0.0000 |
| BSpline+Ridge | 198 | 0.2011 | 0.1143 | 6.02 | 0.1551 | 0.0000 |

### NEW119

| method | n | Gaussian rel-L2 mean | Gaussian rel-L2 median | Gaussian SAM median | raw rel-L2 median | seed std |
|---|---:|---:|---:|---:|---:|---:|
| PCA+MLP | 119 | 0.0561 | 0.0315 | 1.47 | 0.0692 | 0.0013 |
| BSpline+MLP | 119 | 0.0564 | 0.0325 | 1.55 | 0.0772 | 0.0035 |
| PCA+XGBoost | 119 | 0.0766 | 0.0463 | 2.27 | 0.0842 | 0.0000 |
| PCA+OLS | 119 | 0.0855 | 0.0656 | 3.63 | 0.0922 | 0.0000 |
| PCA+Ridge | 119 | 0.0874 | 0.0781 | 4.32 | 0.1028 | 0.0000 |
| BSpline+Ridge | 119 | 0.0902 | 0.0784 | 4.34 | 0.1116 | 0.0000 |

### E4

| method | n | Gaussian rel-L2 mean | Gaussian rel-L2 median | Gaussian SAM median | raw rel-L2 median | seed std |
|---|---:|---:|---:|---:|---:|---:|
| PCA+MLP | 68 | 0.2707 | 0.2257 | 10.53 | 0.5470 | 0.0197 |
| BSpline+MLP | 68 | 0.2724 | 0.2292 | 10.05 | 0.5959 | 0.0078 |
| PCA+XGBoost | 68 | 0.3525 | 0.3119 | 13.29 | 0.6678 | 0.0000 |
| PCA+Ridge | 68 | 0.3843 | 0.3549 | 15.12 | 0.6759 | 0.0000 |
| BSpline+Ridge | 68 | 0.3881 | 0.3551 | 15.13 | 0.6911 | 0.0000 |
| PCA+OLS | 68 | 0.3889 | 0.3620 | 16.57 | 0.6605 | 0.0000 |

### SUN

| method | n | Gaussian rel-L2 mean | Gaussian rel-L2 median | Gaussian SAM median | raw rel-L2 median | seed std |
|---|---:|---:|---:|---:|---:|---:|
| PCA+MLP | 11 | 0.1997 | 0.1586 | 8.75 | 0.1717 | 0.0178 |
| BSpline+MLP | 11 | 0.2128 | 0.1612 | 8.72 | 0.1812 | 0.0063 |
| PCA+XGBoost | 11 | 0.2370 | 0.1881 | 10.76 | 0.2045 | 0.0000 |
| PCA+OLS | 11 | 0.2410 | 0.2026 | 11.13 | 0.2081 | 0.0000 |
| PCA+Ridge | 11 | 0.2465 | 0.2046 | 11.76 | 0.2111 | 0.0000 |
| BSpline+Ridge | 11 | 0.2457 | 0.2046 | 11.76 | 0.2115 | 0.0000 |

## Raw detail loss

`raw rel-L2` above uses the same Gaussian prediction but compares against raw HPCS.
It is not used for method ranking.

## Raw model comparison

| group | method | Gaussian target median | raw model envelope median | delta |
|---|---|---:|---:|---:|
| ALL | PCA+MLP | 0.0650 | 0.0705 | -0.0055 |
| ALL | PCA+Ridge | 0.1064 | 0.1021 | +0.0043 |
| ALL | BSpline+MLP | 0.0736 | 0.0735 | +0.0001 |
| NEW_20261125 | PCA+MLP | 0.0315 | 0.0312 | +0.0003 |
| NEW_20261125 | PCA+Ridge | 0.0781 | 0.0714 | +0.0067 |
| NEW_20261125 | BSpline+MLP | 0.0325 | 0.0326 | -0.0001 |
| E4_20261104 | PCA+MLP | 0.2257 | 0.2488 | -0.0231 |
| E4_20261104 | PCA+Ridge | 0.3549 | 0.4030 | -0.0481 |
| E4_20261104 | BSpline+MLP | 0.2292 | 0.2352 | -0.0060 |
| SUN_20261120 | PCA+MLP | 0.1586 | 0.1570 | +0.0016 |
| SUN_20261120 | PCA+Ridge | 0.2046 | 0.1840 | +0.0205 |
| SUN_20261120 | BSpline+MLP | 0.1612 | 0.1680 | -0.0068 |

## Examples

| group | selection | pair_id | Gaussian rel-L2 | raw rel-L2 | Lux | CCT |
|---|---|---|---:|---:|---:|---:|
| NEW119 | best | NEW_20261125:new119:00034 | 0.0046 | 0.0547 | 6253.81 | 6455 |
| NEW119 | median | NEW_20261125:new119:00039 | 0.0220 | 0.0544 | 4160.22 | 6361 |
| NEW119 | worst | NEW_20261125:new119:00023 | 0.3468 | 0.3349 | 103.47 | 5445 |
| E4 | best | E4_20261104:batch2_23:00015 | 0.0324 | 0.2900 | 23892.57 | 4310 |
| E4 | median | E4_20261104:batch1_31:00018 | 0.2162 | 0.2837 | 4468.20 | 4326 |
| E4 | worst | E4_20261104:batch3_14:00009 | 0.6403 | 0.6913 | 253.11 | 2757 |
| SUN | best | SUN_20261120:sunlight_11:00006 | 0.0566 | 0.0859 | 3577.69 | 4678 |
| SUN | median | SUN_20261120:sunlight_11:00010 | 0.1474 | 0.1721 | 5609.07 | 4558 |
| SUN | worst | SUN_20261120:sunlight_11:00002 | 0.4633 | 0.5043 | 248.27 | 12233 |

## Validation

- Pairs: 198.
- LOO rows: 2772.
- Non-finite rows: 0.
- Gaussian recompute max abs diff: 0.000e+00.
- Saved predictions: `predictions/predicted_spectra_loo198.npz`.

## Caveats

- All 198 HPCS targets are Gaussian-smoothed before training; this changes the task target.
- LOO198 produces 198 different models; example predictions come from different folds.
- NEW119 samples are one source/session; LOO for them is same-source and optimistic.
- 119 new pairs are file-order paired, not timestamp-based.
- No absolute SPD, Lux or CCT claim.
- No commit.

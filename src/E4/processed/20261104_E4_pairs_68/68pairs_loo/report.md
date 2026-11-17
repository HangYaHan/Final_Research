# 68 paired TCS3448 / HPCS: LOO reconstruction

Status: exploratory. Relative spectral shape only; no absolute SPD claim.

- Training pairs: 68 = batch1 31 + batch2 23 + batch3 14.
- Validation: leave-one-out; each sample is excluded from its training fold.
- Current frames are excluded.
- TCS input: raw/(gain*T).
- HPCS target: peak-normalized, 400-780 nm, 1 nm.
- PCA components: k=8.
- Methods: PCA, PCA+Ridge, PCA+XGBoost, PCA+MLP.

## Summary

| method | n | rel-L2 mean | rel-L2 median | SAM mean | SAM median |
|---|---:|---:|---:|---:|---:|
| PCA | 68 | 0.3956 | 0.3070 | 14.83 | 14.62 |
| PCA+Ridge | 68 | 0.3702 | 0.3133 | 13.00 | 11.88 |
| PCA+XGBoost | 68 | 0.3736 | 0.3099 | 14.31 | 11.83 |
| PCA+MLP | 68 | 0.3177 | 0.2442 | 12.25 | 10.07 |

## Representative samples

- best: pair 15, mean rel-L2=0.1204
- median: pair 42, mean rel-L2=0.2907
- worst: pair 40, mean rel-L2=1.3350

## Caveats

- 68 samples are not independent; no physical source labels.
- Pairing is by file order, not by per-sample wall clock.
- Leave-one-out is not a substitute for physical-source-grouped validation.
- Do not use these numbers as a formal E4 result or as generalization evidence.

## Files

- `pairing_68.csv`
- `preprocess_68.csv`
- `truth_68.csv`
- `recon_68.csv`
- `metrics_68_per_sample.csv`
- `summary_68.csv`
- `fig_metrics_68pairs.png`
- `fig_metrics_by_sample_68pairs.png`
- `fig_recon_methods_68pairs.png`

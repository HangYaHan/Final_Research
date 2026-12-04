# 79 paired TCS3448 / HPCS: LOO reconstruction

Status: exploratory. Relative spectral shape only; no absolute SPD claim.

- Training pairs: 79 = E4 68 + sunlight 11.
- Validation: leave-one-out; each fold excludes the test pair from PCA and regression.
- TCS input: raw/(gain*T), 13 channels.
- HPCS target: peak-normalized, 400-780 nm, 1 nm.
- PCA k=8. Methods: PCA, PCA+Ridge, PCA+XGBoost, PCA+MLP.

## Summary

| method | n | rel-L2 mean | rel-L2 median | SAM mean | SAM median | peak MAE nm | centroid MAE nm |
|---|---:|---:|---:|---:|---:|---:|---:|
| PCA | 79 | 0.4355 | 0.3456 | 15.81 | 14.71 | 37.8 | 17.7 |
| PCA+Ridge | 79 | 0.4178 | 0.3385 | 14.51 | 14.14 | 44.5 | 15.9 |
| PCA+XGBoost | 79 | 0.4013 | 0.3387 | 14.80 | 12.95 | 47.6 | 15.4 |
| PCA+MLP | 79 | 0.3366 | 0.2799 | 12.78 | 12.46 | 39.6 | 13.7 |

## Caveats

- The 11 sunlight samples are one physical source session; LOO on them is optimistic.
- 79 samples are not independent.
- Leave-one-out is not a substitute for physical-source-grouped validation.

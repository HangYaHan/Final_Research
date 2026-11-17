# Combined 54-pair reconstruction and superposition check

Status: exploratory. Relative spectral shape only; no current HPCS truth.

- Training pairs: 54 (batch1 31 + batch2 23).
- Current sample: id=25, T=5000.26 ms, gain=x1024, sat=0.
- TCS input: raw/(gain*T); HPCS target: peak-normalized.
- PCA basis: training HPCS only; current not in training.
- Methods: PCA, PCA+Ridge, PCA+XGBoost, PCA+MLP, PCA+NN.

## Superposition

| combination | modality | rel-L2 | SAM deg | Pearson |
|---|---:|---:|---:|---:|
| 1+4->10 | TCS | 0.3747 | 21.99 | 0.8102 |
| 1+4->10 | HPCS | 0.1595 | 8.50 | 0.9711 |
| 1+7->11 | TCS | 0.1952 | 10.51 | 0.9517 |
| 1+7->11 | HPCS | 0.0721 | 3.70 | 0.9942 |
| 4+7->12 | TCS | 0.1607 | 8.29 | 0.9712 |
| 4+7->12 | HPCS | 0.2403 | 11.85 | 0.9398 |

## Files

- `pairing_54.csv`
- `superposition_check.csv`, `fig_superposition.png`
- `current_capture.csv`, `current_reconstruction.csv`, `current_reconstruction.png`
- `report.md`

## Caveats

- 54 pairs are still small; MLP/XGBoost are exploratory.
- Current frame has no paired HPCS reference; no accuracy claim.
- Legacy A is used only for PCA+NN.
- Superposition uses peak-normalized shape, not absolute amplitude.
- Pair index 7 means the 7th pair after deleting original S00007.

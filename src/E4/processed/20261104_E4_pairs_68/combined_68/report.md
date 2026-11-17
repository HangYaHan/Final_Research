# Combined 68-pair training and current reconstruction

Status: exploratory relative-shape output. No current HPCS truth.

- Training pairs: 68 = batch1 31 + batch2 23 + batch3 14.
- Current sample: id=15, T=5000.26 ms, gain=x2048, sat=0.
- TCS input: raw/(gain*T).
- HPCS target: peak-normalized, 400–780 nm, 1 nm.
- PCA basis: 68 training HPCS only.
- Current sample excluded from training.
- Methods: PCA, PCA+Ridge, PCA+XGBoost, PCA+MLP, PCA+NN.

## Files

- `pairing_68.csv`
- `current_capture.csv`
- `current_reconstruction.csv`
- `current_reconstruction.png`
- `report.md`

## Caveats

- 68 pairs remain small for MLP/XGBoost; exploratory.
- Current frame has no HPCS reference; no accuracy claim.
- Legacy A is used only for PCA+NN.
- Batch3 is included in file order as requested; timing was not used.

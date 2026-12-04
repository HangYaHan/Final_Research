# Handoff — 2026-11-25 TCS3448 198-pair experiments

Written: 2026-11-27  
Experiment label: `20261125`  
Workspace: `D:\Code\Final_Research`

This file is a handoff for another agent. It separates **file facts**, **run facts**, **user-confirmed choices**, **my interpretations**, and **unresolved items**. Do not treat `[INFERENCE]` as evidence.

---

## 0. Reading convention

Use these tags:

```text
[FACT-FILE]       directly read from a CSV/JSON/MD/file listing
[FACT-RUN]        observed in a command output
[USER-CONFIRMED]  explicitly confirmed by the user in this session
[INFERENCE]       my interpretation; not a file fact
[PENDING]         not verified
```

Important:

- The repository already had many modified/untracked files before this session. Do not attribute all `git status` changes to this work.
- This session did **not** commit.
- This session did **not** modify `src/E4/raw/`, existing `src/E4/processed/20261104_E4_pairs_68/`, or the old raw data.
- This session did **not** create `unarchived/20261125-00/`; that HPCS directory is user-provided input.

---

## 1. What was done in this session

### 1.1 Device export

- Exported 119 TCS3448 samples from COM7 `storage_scan`.
- Did not clear device storage.
- Wrote `unarchived/20261125_TCS3448_storage_export/`.

### 1.2 Merge

- Loaded existing old 79 pairs:
  - E4 68
  - SUN 11
- Added NEW119.
- Built 198 pairs:
  - TCS 68 + 11 + 119 = 198
  - HPCS 68 + 11 + 119 = 198
- G0 10 remained outside the 198 training set.

### 1.3 Raw-target evaluation

- Ran LOO198, grouped holdout and G0 external tests.
- Compared PCA methods and B-spline methods.
- Wrote `unarchived/20261125_E4_198_bspline/`.

### 1.4 Random split evaluation

- Stratified 70/30 and 60/40 splits, 20 repeats each.
- 70/30: train 138 / test 60.
- 60/40: train 118 / test 80.
- Wrote `unarchived/20261125_E4_198_split7030_6040/`.

### 1.5 Single model export

- Selected 60/40 repeat 14, PCA+MLP.
- Exported scaler, PCA, 5 MLP `.npz`, 80 test predictions, 9 examples.
- Wrote `unarchived/20261125_E4_198_split7030_6040/model_6040_repeat14_pca_mlp/`.

### 1.6 Gaussian-target evaluation

- Gaussian-smoothed all 198 HPCS targets.
- Ran LOO198 with 6 methods.
- Wrote `unarchived/20261125_E4_198_gauss15_loo/`.

### 1.7 Random 18 examples

- Randomly selected 18 Gaussian LOO198 PCA+MLP predictions.
- Two 3×3 figures, 9 per figure.
- Wrote `unarchived/20261125_E4_198_gauss15_loo/random18_examples/`.

---

## 2. Data inventory and conditions

### 2.1 TCS3448 119 samples

Path:

```text
unarchived/20261125_TCS3448_storage_export/
├─ DATA/S00001.CSV ... S00119.CSV   (119 files)
├─ logs/serial.log
└─ README.md
```

[FACT-FILE]

- Device: TCS3448 `storage_scan`.
- Port: COM7, 115200 8N1.
- Export command: `EXPORT`.
- Export date: 2026-11-25.
- 119 samples, `S00001`–`S00119`.
- Each CSV: one header row + one sample row.
- Device storage was not cleared.
- `samples=119, next_id=120` after export.

[FACT-FILE] Sample conditions:

- `sat=0` for all 119.
- `frame_sat=1` for all 119.
- Max raw count across all samples: `49896`.
- No count above 60000.
- Gain distribution:
  - `x64`: 2
  - `x128`: 29
  - `x256`: 49
  - `x512`: 31
  - `x1024`: 8
- Integration distribution:
  - `183.48 ms`: 103
  - `366.96 ms`: 9
  - `1464.92 ms`: 2
  - `2929.84 ms`: 3
  - `5000.26 ms`: 2

[INFERENCE] `frame_sat=1` and `sat=0` conflict is unresolved. The files are saved as-is; saturation status should not be treated as independently verified.

[FACT-FILE] TCS columns include:

```text
sample_id, ms, atime, astep, integration_ms, gain_idx, gain,
f1, f2, fz, f3, f4, fy, f5, fxl, f6, f7, f8, nir, vis,
sat, asat, dsat, als_valid, als_trig, frame_sat,
vis2, vis3, astatus_raw, again_status
```

### 2.2 HPCS 119 samples

Path:

```text
unarchived/20261125-00/OHS-145159.csv ... OHS-155931.csv
```

[FACT-FILE]

- 119 OHS files.
- User-provided input; not created by this session.
- Spectral range: 380–780 nm, 1 nm, 401 points.
- File times: `14:51:59`–`15:59:31`.
- Header contains:
  - `TEST`
  - Lux
  - CCT
  - Duv
  - CIE x, y
  - Ra and R1–R15
- Lux range: `17.02–36407.35 lx`.
- CCT range: `4794–8858 K`.
- 4 samples `<100 lx`; 7 samples `<500 lx`.
- 1 sample `>30000 lx`.

[USER-CONFIRMED] The 119 TCS and 119 OHS were paired by sorted filename order.

[FACT-FILE] Order-pairing support:

```text
TCS total response vs OHS Lux Spearman = 0.899
reversed order vs Lux Spearman = 0.116
```

[INFERENCE] This supports file-order pairing, but is not timestamp-level proof.

### 2.3 Old 79 pairs

Composition:

```text
E4 68 = batch1_31 + batch2_23 + batch3_14
SUN 11 = 2026-11-18 TCS export + 2026-11-20 HPCS
```

[FACT-FILE]

- Existing paths:
  - `src/E4/raw/20261104_E4_pairs_68/`
  - `unarchived/20261118_TCS3448_storage_export/`
  - `unarchived/20261120-00/`
- Used as existing inputs.
- This session did not re-collect or re-validate their raw acquisition conditions.

### 2.4 G0 10 pairs

Path:

```text
src/G0/raw/20261102_G0_pairing/
src/G0/processed/20261102_pairing.csv
```

[FACT-FILE]

- 10 paired rows used.
- Not included in the 198 training set.
- Used only as external test in `20261125_E4_198_bspline`.
- This session did not re-validate G0 raw conditions.

### 2.5 198-pair derived dataset

Path:

```text
unarchived/20261125_E4_198_bspline/data/pairs_198.csv
```

[FACT-FILE]

- 198 rows + header.
- Composition:
  - E4 `batch1_31`: 31
  - E4 `batch2_23`: 23
  - E4 `batch3_14`: 14
  - SUN `sunlight_11`: 11
  - NEW `new119`: 119
- TCS input: `raw / (gain * integration_ms)`.
- HPCS target: peak-normalized, 400–780 nm, 1 nm.
- No absolute SPD, Lux or CCT target.

[FACT-FILE] Pair files:

```text
data/pairs_new119.csv   119 rows
data/pairs_old79.csv     79 rows
data/pairs_198.csv      198 rows
```

### 2.6 Gaussian-smoothed 198 targets

Path:

```text
unarchived/20261125_E4_198_gauss15_loo/data/smoothed_targets_198.csv
```

[FACT-FILE]

- 198 rows × 381 spectral points.
- Processing:
  1. HPCS peak normalization
  2. Gaussian `sigma=15 nm`, `mode=reflect`
  3. Peak normalization again
- `sigma_config.json`:
  - 198 pairs
  - 381 points
  - smooth recompute max abs difference `0.0`
  - target peak max/min
- This is a changed task target, not post-processing of raw predictions.

### 2.7 Random split assignments

Path:

```text
unarchived/20261125_E4_198_split7030_6040/data/split_assignments.csv
```

[FACT-FILE]

- 7920 rows.
- 2 ratios × 20 repeats × 198 samples.
- Stratification: `dataset × batch`.
- 70/30: train 138 / test 60.
- 60/40: train 118 / test 80.
- `validation_split.json`: all split counts correct; train/test no overlap.
- Random split mixes same-source NEW119 across train and test.
- Therefore this is in-domain, not cross-source generalization.

---

## 3. File tree and key files

### 3.1 Session-created files/directories

```text
HANDOFF_AGENT_20261125.md

unarchived/20261125_TCS3448_storage_export/
├─ README.md
├─ DATA/S00001.CSV ... S00119.CSV
└─ logs/serial.log

unarchived/20261125_E4_198_bspline/
├─ report.md
├─ metrics.json
├─ validation_old79.json
├─ data/
│  ├─ pairs_new119.csv
│  ├─ pairs_old79.csv
│  ├─ pairs_198.csv
│  └─ preprocess_198.csv
├─ qc/
│  ├─ qc_summary.json
│  ├─ low_light.csv
│  └─ pairing_check.csv
├─ eval_loo198/
│  ├─ per_sample.csv
│  └─ summary.csv
├─ eval_grouped/
│  ├─ per_sample.csv
│  └─ summary.csv
├─ eval_external_g0/
│  ├─ per_sample.csv
│  └─ summary.csv
├─ eval_bspline/
│  ├─ selection_basis.csv
│  ├─ selection_smoothing.csv
│  └─ representation_198.csv
└─ figures/
   ├─ fig_metrics_loo198.png
   ├─ fig_metrics_grouped.png
   ├─ fig_bspline_basis.png
   ├─ fig_bspline_selection.png
   ├─ fig_recon_examples.png
   └─ fig_error_vs_lux.png

unarchived/20261125_E4_198_split7030_6040/
├─ report.md
├─ metrics.json
├─ validation_split.json
├─ data/
│  ├─ split_assignments.csv
│  ├─ split_counts.csv
│  ├─ per_sample.csv
│  ├─ per_repeat.csv
│  ├─ summary_scan3.csv
│  ├─ summary_final5.csv
│  ├─ bspline_selection.csv
│  ├─ bspline_selected.csv
│  └─ paired_delta.csv
├─ eval_mlp_seed/seed_variance.csv
├─ eval_split_7030/
│  ├─ per_sample.csv
│  ├─ per_repeat.csv
│  └─ summary.csv
├─ eval_split_6040/
│  ├─ per_sample.csv
│  ├─ per_repeat.csv
│  └─ summary.csv
├─ figures/
│  ├─ fig_split_metrics.png
│  ├─ fig_train_size_effect.png
│  ├─ fig_mlp_seed_spread.png
│  └─ fig_method_delta.png
└─ model_6040_repeat14_pca_mlp/
   ├─ report.md
   ├─ metrics.json
   ├─ validation.json
   ├─ model/
   │  ├─ config.json
   │  ├─ scaler.csv
   │  ├─ pca_mean.csv
   │  ├─ pca_components.csv
   │  ├─ mlp_seed_20261125.npz
   │  ├─ mlp_seed_20261126.npz
   │  ├─ mlp_seed_20261127.npz
   │  ├─ mlp_seed_20261128.npz
   │  ├─ mlp_seed_20261129.npz
   │  ├─ train_pairs.csv
   │  └─ test_pairs.csv
   ├─ predictions/
   │  ├─ predictions_6040_repeat14.csv
   │  └─ sample_metrics.csv
   ├─ examples/
   │  ├─ examples.csv
   │  └─ 9 example CSV files
   └─ figures/
      ├─ fig_recon_examples_6040_repeat14.png
      ├─ fig_seed_spread_6040_repeat14.png
      └─ fig_error_by_dataset_6040_repeat14.png

unarchived/20261125_E4_198_gauss15_loo/
├─ report.md
├─ metrics.json
├─ validation.json
├─ data/
│  ├─ smoothed_targets_198.csv
│  ├─ sigma_config.json
│  └─ bspline_selection.csv
├─ eval_loo198_gauss15/
│  ├─ per_sample.csv
│  ├─ per_seed.csv
│  └─ summary.csv
├─ predictions/
│  ├─ predicted_spectra_loo198.npz
│  └─ prediction_index.csv
├─ examples/
│  ├─ examples.csv
│  └─ 9 example CSV files
├─ figures/
│  ├─ fig_recon_examples_gauss15_loo.png
│  ├─ fig_seed_spread_gauss15_loo.png
│  └─ fig_raw_vs_gauss15.png
└─ random18_examples/
   ├─ README.md
   ├─ random18_examples.csv
   ├─ random18_spectra.csv
   ├─ fig_random18_gauss15_pca_mlp_1.png
   └─ fig_random18_gauss15_pca_mlp_2.png

src/E4/scripts/
├─ run_bspline_198.py
├─ run_split_198.py
├─ export_split6040_repeat14.py
├─ run_gauss15_loo198.py
└─ random18_gauss15_examples.py
```

Modified:

```text
unarchived/README.md
```

Not created by this session:

```text
unarchived/20261125-00/
unarchived/20261118_TCS3448_storage_export/
unarchived/20261120-00/
src/E4/raw/
src/E4/processed/20261104_E4_pairs_68/
src/G0/raw/
```

### 3.2 Row counts and purpose

[FACT-FILE]

```text
20261125_TCS3448_storage_export/DATA/   119 device CSV files
pairs_new119.csv                        119 rows
pairs_old79.csv                          79 rows
pairs_198.csv                           198 rows
E4_198_bspline/eval_loo198/per_sample.csv       3960 rows
E4_198_bspline/eval_grouped/per_sample.csv      3960 rows
E4_198_bspline/eval_external_g0/per_sample.csv   380 rows
split7030_6040/data/per_sample.csv            56000 rows
split7030_6040/data/split_assignments.csv       7920 rows
model_6040.../predictions_...csv               30480 rows
model_6040.../predictions/sample_metrics.csv      80 rows
model_6040.../examples/examples.csv                9 rows
gauss15_loo/eval_loo198_gauss15/per_sample.csv   2772 rows
gauss15_loo/predictions/prediction_index.csv      198 rows
random18_examples/random18_examples.csv            18 rows
random18_examples/random18_spectra.csv           6858 rows
```

---

## 4. Scripts: what each one does

### 4.1 `src/E4/scripts/run_bspline_198.py`

Purpose:

- Load old 79 + NEW119.
- Build 198 pairs and QC.
- Run raw-target LOO198, grouped holdout and G0 external.
- Compare:
  - PCA+OLS
  - PCA+Ridge
  - PCA+MLP
  - PCA+XGBoost
  - BSpline+Ridge
  - BSpline+MLP
  - BSplineSmooth+PCA+Ridge
  - BSplineSmooth+PCA+MLP
- Write `unarchived/20261125_E4_198_bspline/`.

Key facts:

- MLP seeds: 5.
- PCA K=8.
- B-spline basis selection on old79: selected `m=24, lambda=0.01`.
- B2 smoothing selection on old79: selected `m=40, lambda=0.001`.
- LOO198 results include `env_rel_l2` envelope metrics.
- Grouped test includes NEW119 as one held-out group.
- G0 external train=ALL198, test=G0 10.
- `validation_old79.json` records old79 baseline reproduction.

Known code nuance:

- `fit_predict_pca` / `fit_predict_spline` return batch predictions normalized by the global max across the test batch, not per spectrum.
- Evaluation metrics re-normalize each prediction per sample, so metrics are not affected.
- Do not reuse these raw batch arrays for export without row-wise normalization.

### 4.2 `src/E4/scripts/run_split_198.py`

Purpose:

- 70/30 and 60/40 stratified repeated random splits.
- 20 repeats per ratio.
- Per split:
  - sensor scaler
  - PCA K=8
  - B-spline params via inner 5-fold CV
  - PCA four methods
  - BSpline+Ridge/MLP
  - B2+PCA+Ridge/MLP
- MLP 5 seeds.
- 3-seed scan is derived from the first 3 of the 5 final seeds; it was not a separate run.
- Write `unarchived/20261125_E4_198_split7030_6040/`.

Key facts:

- It calls `run_bspline_198` functions.
- It writes raw and envelope metrics in `per_sample.csv`.
- `summary_final5.csv` has 16 rows.
- `per_sample.csv` has 56000 rows.
- `validation_split.json` checks counts and non-finite values.

### 4.3 `src/E4/scripts/export_split6040_repeat14.py`

Purpose:

- Recreate 60/40 repeat14 exactly with `run_split_198.make_split`.
- Train PCA+MLP on 118 raw targets.
- Export:
  - scaler
  - PCA mean/components
  - 5 MLP `.npz`
  - 80 test predictions
  - 9 examples
  - 3 figures
- Write `model_6040_repeat14_pca_mlp/`.

Key facts:

- Split seed: `20321139`.
- Repeat `14` is 0-based; 15th of 20.
- Train 118 / test 80.
- Test composition:
  - NEW119 48
  - E4 28
  - SUN 4
- Test median: `0.0590`.
- Existing repeat-14 reference: `0.0589`.
- Reloaded `.npz` vs saved prediction max abs difference: `2.07e-12`.
- Uses per-spectrum row normalization for exported predictions.

Important:

- This is the **best repeat by test median**, selected for illustration. Selection bias applies.

### 4.4 `src/E4/scripts/run_gauss15_loo198.py`

Purpose:

- Smooth all 198 HPCS targets with Gaussian.
- Run LOO198 with:
  - PCA+OLS
  - PCA+Ridge
  - PCA+MLP
  - PCA+XGBoost
  - BSpline+Ridge
  - BSpline+MLP
- No B2; target is already smoothed.
- Write `unarchived/20261125_E4_198_gauss15_loo/`.

Key facts:

- `sigma=15 nm`, `mode=reflect`.
- Primary metrics: Gaussian prediction vs Gaussian truth.
- Secondary metrics: Gaussian prediction vs raw truth.
- B-spline selected on smoothed old79: `m=12, lambda=0.0`.
- 5 MLP seeds.
- `per_sample.csv` 2772 rows.
- Non-finite rows 0.
- Smooth recompute max abs diff 0.0.
- `predicted_spectra_loo198.npz` stores LOO predictions.

Important:

- LOO198 gives 198 different models. Examples are not from one deployed model.
- No single Gaussian model was exported.

### 4.5 `src/E4/scripts/random18_gauss15_examples.py`

Purpose:

- Load Gaussian LOO198 PCA+MLP predictions.
- Randomly select 18 samples, fixed seed `20261125`.
- Write two 3×3 figures, 9 per figure.
- Write `random18_examples.csv` and `random18_spectra.csv`.
- Write `random18_examples/README.md` with legend.

Key facts:

- Composition: E4 9, NEW119 7, SUN 2.
- 18 samples; 18×381=6858 spectral rows.
- LOO predictions from different folds.

---

## 5. Commands and environment

### 5.1 TCS export command

```powershell
.venv\Scripts\python.exe src\G0\scripts\export_serial.py \
  --port COM7 --timeout 900 \
  --out unarchived\20261125_TCS3448_storage_export
```

### 5.2 Analysis commands

```powershell
.venv\Scripts\python.exe -B src\E4\scripts\run_bspline_198.py

.venv\Scripts\python.exe -B src\E4\scripts\run_split_198.py --repeats 20

.venv\Scripts\python.exe -B src\E4\scripts\export_split6040_repeat14.py

.venv\Scripts\python.exe -B src\E4\scripts\run_gauss15_loo198.py

.venv\Scripts\python.exe -B src\E4\scripts\random18_gauss15_examples.py
```

### 5.3 Environment

[FACT-RUN]

```text
Python 3.13.3
numpy 2.5.4
scipy 1.18.1
scikit-learn 1.9.1
xgboost 3.4.1
matplotlib 3.11.2
```

[FACT-RUN] `.venv` does not have pandas.

Consequences:

- The new scripts avoid pandas.
- Existing `pair89_common.py` imports pandas; direct use fails with:
  `ModuleNotFoundError: No module named 'pandas'`.

---

## 6. Results: facts only

These are file facts under their stated protocols. They are not universal claims.

### 6.1 Old79 baseline reproduction

[FACT-FILE] `20261125_E4_198_bspline/validation_old79.json`

```text
PCA+Ridge median rel-L2 = 0.3385
PCA+MLP   median rel-L2 = 0.2790
```

### 6.2 Raw-target LOO198 / grouped / G0

[FACT-FILE] `20261125_E4_198_bspline/eval_loo198/summary.csv`

Selected values:

```text
LOO198 E4 PCA+MLP median       = 0.3142
LOO198 SUN PCA+MLP median      = 0.1741
LOO198 NEW119 PCA+MLP median   = 0.0370

LOO198 E4 BSpline+MLP median   = 0.3318
LOO198 SUN BSpline+MLP median  = 0.1872
LOO198 NEW119 BSpline+MLP median = 0.0469
```

[FACT-FILE] `20261125_E4_198_bspline/eval_grouped/summary.csv`

```text
grouped new119 PCA+MLP median     = 0.2430
grouped new119 BSpline+MLP median = 0.2321
grouped new119 PCA+Ridge median   = 0.2811
```

[FACT-FILE] `20261125_E4_198_bspline/eval_external_g0/summary.csv`

```text
G0 all PCA+MLP median     = 0.2449
G0 all BSpline+MLP median = 0.2807
```

### 6.3 70/30 and 60/40 repeated splits

[FACT-FILE] `20261125_E4_198_split7030_6040/data/summary_final5.csv`

```text
70/30 PCA+MLP median     = 0.0868
70/30 BSpline+MLP median = 0.1359

60/40 PCA+MLP median     = 0.0905
60/40 BSpline+MLP median = 0.1333
```

[FACT-FILE] `eval_mlp_seed/seed_variance.csv`

```text
Max MLP seed median std reported in report.md = 0.0057
```

[FACT-FILE] `validation_split.json`

```text
scan3 vs final5 median abs max = 0.00174
scan3 vs final5 median abs mean = 0.00034
per_sample rows = 56000
nonfinite metrics = 0
```

### 6.4 60/40 repeat14 single model

[FACT-FILE] `model_6040_repeat14_pca_mlp/validation.json`

```text
split match = true
train = 118
test = 80
nonfinite predictions = 0
zero prediction samples = 0
recomputed test median = 0.05898
existing reference median = 0.05893
abs median difference = 5.39e-05
model reload vs saved prediction max abs diff = 2.07e-12
```

### 6.5 Gaussian-target LOO198

[FACT-FILE] `20261125_E4_198_gauss15_loo/eval_loo198_gauss15/summary.csv`

PCA+MLP primary Gaussian median:

```text
ALL     0.0650
NEW119  0.0315
E4      0.2257
SUN     0.1586
```

[FACT-FILE] Raw-model envelope reference:

```text
ALL     0.0705
NEW119  0.0312
E4      0.2488
SUN     0.1570
```

[FACT-FILE] Deltas Gaussian target minus raw-model envelope:

```text
ALL     -0.0055
NEW119  +0.0003
E4      -0.0231
SUN     +0.0016
```

[FACT-FILE] `validation.json`

```text
n_pairs = 198
per_sample rows = 2772
nonfinite rows = 0
smooth recompute max abs diff = 0.0
B-spline selection = m=12, lambda=0.0
```

### 6.6 Random 18 examples

[FACT-FILE] `random18_examples/`

```text
N = 18
composition = E4 9, NEW119 7, SUN 2
random seed = 20261125
spectral rows = 6858
figures = 2
legend: raw HPCS, Gaussian HPCS, 5-seed mean prediction, 5-seed range
```

---

## 7. Interpretations (not facts)

All items below are `[INFERENCE]`.

- Within the tested protocols, PCA+MLP has the lowest median rel-L2 among the compared methods.
- B-spline did not beat PCA+MLP in the tested settings. This does **not** mean B-spline is universally ineffective.
- Gaussian target compared with raw-model envelope:
  - ALL and E4 values are lower.
  - NEW119 and SUN are nearly unchanged or slightly higher.
  - Do not write “Gaussian smoothing generally improves reconstruction.”
- LOO198 on NEW119 is same-source and optimistic. It is not cross-source generalization.
- Random 70/30 and 60/40 splits mix same-source NEW119 across train/test. They are in-domain only.
- 60/40 repeat14 is the best repeat by test median. It is selected for illustration and is optimistic.
- The exported 60/40 repeat14 model is a single raw-target model. The Gaussian LOO results have no single deployed model.
- `B-spline` and `Gaussian smoothing` are different procedures; they should not be described as the same method.
- Differences of a few 0.001 rel-L2 should not be treated as stable without repeated splits or confidence intervals.

---

## 8. Do not claim

Do not write any of the following as established facts:

- “1 nm real resolution.”
- “Universal spectral reconstruction.”
- “Generalizes across unknown light sources.”
- “Absolute SPD / Lux / CCT accuracy.”
- “Gaussian smoothing always improves.”
- “B-spline is better/worse universally.”
- “Random 70/30 or 60/40 is external validation.”
- “LOO198 NEW119 is unbiased.”
- “The exported repeat14 model is the final model.”
- “The 119 samples are independent physical sources.”
- “The pairing is timestamp-verified.”

---

## 9. Known issues and open items

1. `[PENDING]` 119 TCS and 119 OHS are file-order paired, not timestamp paired.
2. `[PENDING]` `frame_sat=1` vs `sat=0` conflict is unresolved.
3. `[PENDING]` NEW119 are one source/session; LOO for NEW119 is optimistic.
4. `[PENDING]` Random splits leak same-source NEW119 into train/test.
5. `[PENDING]` 60/40 repeat14 is the best repeat by test performance; selection bias.
6. `[PENDING]` No single Gaussian-target model was exported; only LOO predictions.
7. `[PENDING]` Gaussian B-spline parameters were selected on smoothed old79, not per fold.
8. `[PENDING]` PCA K=8 was fixed; no K rescan in the 198 experiments.
9. `[PENDING]` No 12-channel NIR-removal ablation.
10. `[PENDING]` No absolute SPD/Lux/CCT calibration.
11. `[PENDING]` No independent saturation validation.
12. `[PENDING]` `.venv` lacks pandas; existing old scripts may fail.
13. `[PENDING]` No commit; `git status` contains pre-existing changes not from this session.

---

## 10. Code caveat: batch normalization

[FACT-FILE]

`run_bspline_198.fit_predict_pca()` and `fit_predict_spline()` normalize a batch by its global maximum. `metrics()` then normalizes each sample again, so reported metrics are per-sample.

Consequences:

- Evaluation metrics are not affected by the global batch normalization.
- Exported prediction arrays must be normalized per spectrum.
- `export_split6040_repeat14.py` uses `row_peak_normalize()`.
- `run_gauss15_loo198.py` uses `row_peak_normalize()` before storing predictions.
- If another script reuses `fit_predict_*` output directly, it must row-normalize before plotting or exporting.

---

## 11. Recommended reading order

```text
1. HANDOFF_AGENT_20261125.md
2. unarchived/README.md
3. unarchived/20261125_E4_198_bspline/report.md
4. unarchived/20261125_E4_198_bspline/metrics.json
5. unarchived/20261125_E4_198_split7030_6040/report.md
6. unarchived/20261125_E4_198_split7030_6040/metrics.json
7. unarchived/20261125_E4_198_gauss15_loo/report.md
8. unarchived/20261125_E4_198_gauss15_loo/metrics.json
9. model_6040_repeat14_pca_mlp/report.md
10. model_6040_repeat14_pca_mlp/validation.json
11. source scripts
```

---

## 12. Suggested next actions

These are suggestions, not completed work.

- Confirm whether the final paper model should be:
  - raw-target 60/40 repeat14 PCA+MLP, or
  - Gaussian-target LOO198 PCA+MLP, or
  - a new all-198 trained deployment model.
- Decide whether to add timestamp pairing or accept file-order pairing.
- Decide whether to run 12-channel NIR-removal ablation.
- Decide whether to re-select PCA K per fold.
- Decide whether to re-run Gaussian B-spline selection per fold.
- Decide whether to add confidence intervals / paired tests.
- Decide whether to use grouped NEW119 or G0 as the primary external evidence.

No further files should be treated as current results until these decisions are made.

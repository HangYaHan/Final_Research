# 2026-11-17 three monochromator scans

Status: exploratory. Relative shape only; no absolute SPD claim.

## Inputs

- 41 points per run, 400-800 nm, step 10 nm, 5 frames/point.
- All runs: 183.48 ms, gain x64.
- R1: `20261117_E2_mono_400-800` (goto per user; meta has no move_mode).
- R2: `20261117_E2_mono_400-800_R2_goto` (meta move_mode=goto).
- R3: `20261117_E2_mono_400-800_R3_step` (meta move_mode=step).
- P from `unarchived/400-1100nm光功率数据汇总.xlsx`.

## Calculation

- Per point: mean of 5 frames.
- R = mean_counts / (T * g * P); A = R * 10 nm.
- R_shape is row-normalized per channel.

## Findings

- R1 and R2 (both goto) are nearly identical: mean shape correlation 0.99999,
  RMS 0.0008.
- R3 (step) differs from R1/R2: mean shape correlation 0.9987, RMS 0.0165.
- R3 counts are higher by roughly 14% overall, with steps at 450 nm and 650 nm:
  400-440 ~1.01, 450-640 ~1.20-1.23, 650-760 ~1.10, 800 ~1.14.
- Peak positions mostly agree; fz shifts 440 -> 450 nm in R3.
- R3 scan is faster (about 155 s vs 191-192 s).
- Meta does not record slit/bandwidth/order-sorting filter; the 450/650 steps
  are consistent with an optical/filter state difference, not solely move mode.

## QC

- All runs report 0 sat_frames and 0 frame_sat_frames.
- Mean frame CV is about 0.1%.
- Dark was skipped in all runs.

## Files

- `data/R1_*`, `data/R2_*`, `data/R3_*`
- `data/run_summary.csv`, `data/timing.csv`, `data/run_comparison.csv`
- `figures/fig_three_runs_response_curves.png`
- `figures/fig_three_runs_overlay.png`
- `figures/fig_run_differences.png`
- `figures/fig_A_heatmaps.png`

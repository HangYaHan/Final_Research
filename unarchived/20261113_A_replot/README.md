# Latest monochromator scan: power-corrected response

Status: exploratory. Relative shape only; no absolute SPD claim.

## Mapping

- 81 files from `unarchived/data/tcs_single_*.csv`, sorted by filename.
- Wavelength: 400 + 5*i nm, 400-800 nm.
- `read_index` gaps 46->48 and 80->82 are recorded in `scan_index.csv`;
  they are not used as wavelength indices.
- All frames: 183.48 ms, gain x128.

## Calculation

- R = counts / (T * g * P); A = R * 5 nm.
- P from `unarchived/400-1100nm光功率数据汇总.xlsx`.
- R preserves cross-channel scale; R_shape is row-normalized.

## Flags

- `asat=1, dsat=1` appear on all 81 saved frames while `sat=0` and
  maximum counts remain below 65535.
- Per user confirmation, the frames are treated as not saturated and
  are not excluded; flags are recorded only in `scan_index.csv`.
- Do not cite these flags as a validated saturation measurement.

## Power-meter correction

- `fig_power_correction_comparison_new.png`: grey dashed = without P,
  colored = with P; both row-normalized.
- `power_correction_effect.csv`: per-channel correlation, peak before/after,
  peak shift, and RMS difference.
- The correction is multiplicative and common to all channels; it changes
  relative amplitude across wavelength, not the 13-channel ordering.

## Files

- `data/scan_index.csv`
- `data/R_response_400-800_step5.csv`
- `data/R_shape_400-800_step5.csv`
- `data/R_uncorrected_response_400-800_step5.csv`
- `data/R_uncorrected_shape_400-800_step5.csv`
- `data/power_correction_effect.csv`
- `data/A_shape_400-800_step5.csv`
- `figures/fig_power_corrected_curves_new.png`
- `figures/fig_power_correction_comparison_new.png`
- `figures/fig_curves_new_vs_prev.png`
- `figures/fig_A_heatmap_new.png`
- `figures/fig_curve_agreement.png`

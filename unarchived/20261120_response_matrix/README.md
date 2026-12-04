# A_shape response curves

Status: relative shape only; absolute A scale is not independently calibrated.

- Source: `src/E2/processed/20261117_E2_mono_three_runs_replot/data/`
- Matrix: 13 channels x 41 wavelengths, 400-800 nm, 10 nm step.
- Quantity: `A_shape = R_shape x 10 nm`; arbitrary relative units.
- NIR is not valid for the 400-800 nm scan.

## Figures

- `fig_A_shape_curves_R1.png`: R1 only, 13 per-channel curves.
- `fig_A_shape_curves_R2.png`: R2 only, 13 per-channel curves.
- `fig_A_shape_curves_R3.png`: R3 only, 13 per-channel curves.
- `fig_A_shape_curves_R1_R2_R3.png`: R1/R2/R3 overlay, per-channel raw A.
- `fig_A_shape_curves_normalized_R1_R2_R3.png`: each channel normalized to its own max.

## How to read

- x-axis: wavelength (nm).
- y-axis: A_shape in arbitrary units; compare shapes, not absolute height.
- R1 and R2 are nearly identical; R3 differs, especially around 450 nm and 650 nm.
- Do not use these curves as absolute spectral responsivity.

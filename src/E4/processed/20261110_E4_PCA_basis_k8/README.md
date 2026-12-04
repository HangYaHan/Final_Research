# 68 HPCS spectra: mean spectrum and PCA bases (K=8)

Status: exploratory. Peak-normalized relative shape only; no absolute SPD claim.

- Spectra: 68 HPCS files, 400-780 nm, 1 nm grid.
- PCA fit on all 68 peak-normalized spectra, `svd_solver=full`.
- Component sign convention: each PC is flipped so its largest-|loading| wavelength is positive.
- Mean spectrum peak: 448 nm; max 0.7323.
- Cumulative explained variance at K=8: 0.99906914.

## Files

- `data/mean_spectrum.csv`
- `data/pca_components_k8.csv`
- `data/pca_ev_k8.csv`
- `figures/fig_mean_spectrum.png`
- `figures/fig_pca_bases_k8.png`
- `figures/fig_pca_ev_bar.png`

## Caveats

- PCA components are statistical directions, not physical spectra; they can be negative.
- Signs are an arbitrary plotting convention, not a result.
- Inputs are peak-normalized, so the mean is not a physical lamp SPD.
- 68 spectra are not independent; do not use as generalization evidence.

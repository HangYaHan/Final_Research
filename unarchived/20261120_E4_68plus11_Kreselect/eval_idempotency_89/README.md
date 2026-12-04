# Idempotency: 89 pairs (G0 10 + E4 68 + sunlight 11)

Status: exploratory. Cycle consistency is not accuracy.

- 10 nm grid, 12 non-NIR channels, PCA k=8.
- A variants R1/R2/R3; per-fold PCA and data-driven Ridge exclude the test pair.
- 89 pairs include the 11 same-source sunlight samples.

## R1 summary

```text
a_variant           operator  n  cycle_x_median  cycle_x_mean  cycle_x_q95  cycle_y_median  fidelity_median  scale_ratio_y1_median  rel_l2_x1_median  rel_l2_x2_median
       R1             pca_ls 89    6.242072e-15  6.561518e-15 1.023332e-14    1.909331e-14     4.965323e+00               5.098786          0.924141          0.924141
       R1           pca_nnls 89    2.512335e-16  2.739565e-16 5.054521e-16    1.325095e-16     1.808874e+02             181.772439          0.732022          0.732022
       R1   pca_ridge_dd_raw 89    1.414677e+01  1.850656e+01 4.084889e+01    1.623489e+01     1.852120e+02             186.159297          0.317962          0.875124
       R1 pca_ridge_dd_shape 89    1.305108e-01  1.927518e-01 5.204105e-01    1.287903e-01     1.744026e+02             175.385960          0.145703          0.224716
       R1               pinv 89    1.105396e-15  1.469069e-15 3.708360e-15    7.184842e-16     7.095704e-16               1.000000          0.876277          0.876277
       R1         ridge_1e-2 89    4.048090e-01  3.669333e-01 4.746481e-01    2.459154e-02     5.185219e-02               0.994935          0.793111          0.701316
       R1         ridge_1e-3 89    1.157426e-01  1.052800e-01 1.285378e-01    9.488768e-03     1.101724e-02               0.998909          0.862887          0.853918
       R1         ridge_1e-4 89    1.418733e-02  1.291362e-02 1.571185e-02    1.244393e-03     1.265596e-03               0.999875          0.875180          0.873835
```

## Caveats

- Same A in forward and inverse; a wrong A can still cycle.
- New 11 are one physical source session.

# Mono idempotency with 89-pair prior

Status: exploratory. Cycle consistency is not accuracy.

- Prior PCA/Ridge fitted on 89 pairs (G0 10 + E4 68 + sunlight 11).
- Mono runs R1/R2/R3, 10 nm, 12 non-NIR channels.

## Summary

```text
          operator   n  cycle_x_median  cycle_x_mean  cycle_x_q95  cycle_y_median  fidelity_median  scale_ratio_y1_median  peak_shift_x1_median
            pca_ls 117    5.215723e-15  5.758248e-15 9.752335e-15    1.649296e-14     5.835209e+00               5.919985                -160.0
          pca_nnls 117    2.244438e-16  2.408439e-16 4.301141e-16    1.379541e-16     2.084395e+02             209.000495                -150.0
  pca_ridge_dd_raw 117    2.884095e+01  4.037889e+01 1.135452e+02    2.504158e+01     2.563995e+02             256.841429                 -20.0
pca_ridge_dd_shape 117    4.756657e-01  5.507136e-01 1.308907e+00    4.354939e-01     4.063119e+02             407.091846                 -10.0
              pinv 117    2.834750e-15  2.967196e-15 4.815703e-15    1.045587e-15     9.926384e-16               1.000000                   0.0
        ridge_1e-2 117    8.020123e-02  9.827621e-02 2.249026e-01    7.185653e-03     1.171997e-02               0.997036                   0.0
        ridge_1e-3 117    4.256591e-02  3.969825e-02 7.669133e-02    1.813677e-03     2.032518e-03               0.999675                   0.0
        ridge_1e-4 117    5.201987e-03  5.163214e-03 9.946945e-03    2.270950e-04     2.292574e-04               0.999966                   0.0
```

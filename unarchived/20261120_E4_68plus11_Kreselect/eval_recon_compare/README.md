# Truth vs reconstruction

Status: exploratory. HPCS truth is peak-normalized relative shape.

- LED: G0 10 labeled LED samples, external to the 79-pair model.
- Sunlight: 11 samples, model trained on E4 68 only; external.
- PCA k=8; Ridge alpha=0.1; MLP 13-32-16-8.

## Summary

```text
                    group    method  n  rel_l2_median  rel_l2_mean  sam_deg_median  peak_mae_nm  centroid_mae_nm
          LED_G0_external   PCA+MLP  9       0.320341     0.316648       11.897598    33.888889        13.076585
          LED_G0_external PCA+Ridge  9       0.298174     0.468141       14.866943    19.777778        21.852408
sunlight_train68_external   PCA+MLP 11       0.476685     0.456940       26.205061    78.181818        21.480361
sunlight_train68_external PCA+Ridge 11       0.487143     0.501773       26.649032    91.909091        24.898527
```

# K reselection on 68+11

Status: exploratory. LOO reconstruction, peak-normalized relative shape.

- K grid: [4, 6, 8, 10, 12, 15, 20].
- Selected K: **8**.
- Selection: joint normalized LOO median over PCA+Ridge and PCA+MLP.
- EV-only 99.9% criterion would choose K=12; reconstruction is worse there.

## Summary

```text
 k    method  cumulative_ev  rel_l2_median  rel_l2_mean  sam_deg_median  e4_rel_l2_median  sun_rel_l2_median  joint_score
 4 PCA+Ridge       0.959968       0.352012     0.412861       13.729812          0.356613           0.312506     1.024642
 4   PCA+MLP       0.959968       0.279427     0.329281       12.801139          0.278811           0.345096     1.024642
 6 PCA+Ridge       0.992030       0.336543     0.419264       14.123482          0.346519           0.307903     1.022930
 6   PCA+MLP       0.992030       0.291275     0.359213       12.240085          0.304343           0.275398     1.022930
 8 PCA+Ridge       0.997903       0.338525     0.417769       14.144005          0.341850           0.308721     1.002945
 8   PCA+MLP       0.997903       0.278503     0.328739       12.601483          0.277942           0.281984     1.002945
10 PCA+Ridge       0.999523       0.341531     0.419331       14.138602          0.342921           0.309064     1.061572
10   PCA+MLP       0.999523       0.308671     0.344282       12.350039          0.300730           0.321568     1.061572
12 PCA+Ridge       0.999883       0.341362     0.420212       14.138874          0.343018           0.308858     1.033845
12   PCA+MLP       0.999883       0.293367     0.357985       12.869971          0.291951           0.294778     1.033845
15 PCA+Ridge       0.999965       0.341192     0.419860       14.138906          0.342735           0.308702     1.130963
15   PCA+MLP       0.999965       0.347603     0.398445       13.939993          0.349012           0.269656     1.130963
20 PCA+Ridge       0.999989       0.340952     0.419788       14.138970          0.342696           0.308711     1.080975
20   PCA+MLP       0.999989       0.319958     0.380568       13.101578          0.314749           0.322161     1.080975
```

## Files

- `k_reconstruction_summary.csv`
- `fig_k_reconstruction.png`
- `fig_k_reconstruction_sun.png`

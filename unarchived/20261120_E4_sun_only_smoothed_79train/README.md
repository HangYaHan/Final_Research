# 只平滑太阳：79 对混合目标模型

状态：探索性。**E4 目标保持 raw；太阳目标 Gaussian 平滑**。一个共享 PCA+Ridge 模型。

## 1. 口径

```text
E4 68 目标 = raw 10 nm
太阳 11 目标 = Gaussian sigma=15 nm，10 nm
训练 = 79 对
主评估 = LOO 79
```

注意：这是**混合目标**，不是全平滑，也不是外部太阳。

- E4 指标：预测 vs raw。
- 太阳指标：预测 vs 平滑包络。
- 太阳 raw 指标：同一预测 vs 原始太阳谱，表示细节损失。
- **不计算 E4+太阳合并总 rel-L2**。

## 2. 选择

- Gaussian：只用于太阳。
- sigma 固定 **15 nm**，FWHM≈35.3 nm，对应 A 中位 FWHM 40 nm。
- K 网格 4/6/8/10/12；按 E4 raw 与太阳 envelope 的归一化联合分数选。
- 选中 **K=8**。
- Ridge α=0.1。
- 没有加 kNN/ExtraTrees/MLP/XGBoost。

### Sigma 敏感性

同一 K=8 下：

| sigma | E4 raw | 太阳 envelope | 太阳 raw |
|---:|---:|---:|---:|
| 0 | **0.3131** | **0.3145** | 0.3145 |
| 5 | 0.3189 | 0.3165 | 0.3138 |
| 10 | 0.3252 | 0.3169 | 0.3140 |
| **15** | **0.3291** | **0.3182** | **0.3128** |
| 20 | 0.3308 | 0.3201 | 0.3113 |
| 25 | 0.3323 | 0.3253 | 0.3099 |

事实：

- 太阳平滑后，太阳 envelope 没变好（0.3145 → 0.3182）。
- E4 raw 变差（0.3131 → 0.3291）。
- 太阳 raw 略降（0.3145 → 0.3128），但包络没降。

### K 选择

| K | E4 raw | 太阳 envelope | 联合分数 |
|---:|---:|---:|---:|
| 4 | 0.3399 | 0.3281 | 1.0331 |
| 6 | 0.3302 | 0.3174 | 1.0017 |
| **8** | **0.3291** | **0.3182** | **1.0012** |
| 10 | 0.3308 | 0.3187 | 1.0047 |
| 12 | 0.3314 | 0.3185 | 1.0052 |

K=8 联合最优；K=6 几乎相同。

## 3. 结果

| 组 | n | 目标 | rel-L2 中位 | SAM 中位 |
|---|---:|---|---:|---:|
| E4 68 | 68 | raw | **0.329** | 13.43° |
| 太阳 11 | 11 | envelope | **0.318** | 16.25° |
| 太阳 11 | 11 | raw | 0.313 | 15.98° |
| G0 LED 9 | 9 | raw | **0.289** | 14.77° |

对比：

- 只读口径下 sigma=0 的 E4 raw 是 0.313；本模型 0.329，**E4 退化**。
- 太阳 envelope 0.318，比 sigma=0 的 0.3145 略差。
- 太阳 raw 0.313，比 envelope 还好；平滑没有让太阳更好。
- K=8 没有救回混合目标带来的退化。

## 4. 判断

这个口径的结果是：

```text
E4 raw：变差
太阳 envelope：没有改善
太阳 raw：略好，但仍差
```

原因：共享 PCA 基同时拟合 raw E4 和 smoothed Sun，目标语义不一致；PCA 为兼顾两边牺牲了 E4。

不能写：

- “只平滑太阳改善太阳还原”
- “E4+太阳总 rel-L2”
- “太阳外部泛化”

可以写：

- “只平滑太阳的混合目标模型，E4 raw 退化，太阳包络未改善。”
- “若目标是太阳包络，应分开模型；若目标是统一包络，应全部平滑。”

## 5. 图

全部 PNG：`figures_all/`

- `fig_target_semantics.png`：E4 raw vs 太阳 smoothed。
- `fig_sigma_sensitivity.png`：sigma 对 E4/太阳的影响。
- `fig_k_selection_mixed.png`：K 联合选择。
- `fig_pca_coefficients_pc1_pc2.png`
- `fig_pca_coefficients_by_pc.png`
- `fig_recon_LOO79_E4_raw.png`
- `fig_recon_LOO79_sun_envelope.png`
- `fig_recon_LOO79_representative.png`
- `fig_recon_LED_aux_raw.png`
- `fig_metrics_grouped.png`

阅读说明：`figures_all/README.md`

## 6. 文件

- `data/targets_79_mixed.csv`
- `data/sigma_sensitivity.csv`
- `data/k_selection.csv`
- `data/metrics_loo79.csv`
- `data/metrics_led_aux.csv`
- `data/metrics_summary_by_group.csv`
- `data/pca_coefficients_79.csv`
- `data/pca_variance.csv`
- `data/config.csv`
- `model/model_mixed_79.npz`

## Caveats

- 混合目标，分组指标，不可合并总 rel-L2。
- 太阳 11 条同源；LOO 不是外部泛化。
- G0 LED 辅助集不在 79 训练中。
- 不 commit。

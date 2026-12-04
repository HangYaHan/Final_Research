# E4 平滑包络：79 对训练 + PCA 重选

状态：探索性。**11 条太阳光参与训练**；主评估是 LOO 79，不再用 train68→sun11 外部。

## 1. 口径修正

上一轮错误地把太阳光当外部测试。本轮：

- 训练：E4 68 + 太阳光 11 = **79 对**。
- 主评估：**LOO 79**。
- 不再报 `train68 → sun11` 作为主结果。
- G0 LED 9 只作辅助外部测试，单独标 `LED_G0_aux`。

## 2. 平滑

- HPCS 1 nm，Gaussian，`mode=reflect`。
- 平滑后峰归一化，重采样到 10 nm / 39 点。
- sigma 网格 0/5/10/15/20/25。
- A 通道 FWHM 中位 40 nm → sigma 上限 16.99 nm。
- 在 LOO 79 上自动选：**sigma=15 nm**，FWHM≈35.3 nm。

| sigma | LOO79 rel-L2 中位 | 可用 |
|---:|---:|---|
| 0 | 0.3145 | 是 |
| 5 | 0.3168 | 是 |
| 10 | 0.2896 | 是 |
| **15** | **0.2704** | **是** |
| 20 | 0.2328 | 否，超过 A FWHM |
| 25 | 0.2347 | 否 |

## 3. PCA K 重选

- K 网格 4/6/8/10/12。
- 选 LOO79 rel-L2 最小：**K=4**。
- 表示误差随 K 下降，但 LOO 基本平；K=4 最简且整体略好。

| K | LOO79 rel-L2 中位 | 表示残差中位 |
|---:|---:|---:|
| **4** | **0.2635** | 0.0446 |
| 6 | 0.2670 | 0.0184 |
| 8 | 0.2704 | 0.0074 |
| 10 | 0.2700 | 0.0011 |
| 12 | 0.2700 | 0.0005 |

## 4. 模型

- PCA k=4 + Ridge α=0.1。
- 训练 79 对。
- 保存：`model/model_smoothed_79.npz`。
- 没有加 kNN/ExtraTrees/MLP/XGBoost。

## 5. 结果

### LOO 79

| 组 | n | 包络 rel-L2 中位 | 包络 SAM | 原始 rel-L2 中位 | 原始 SAM |
|---|---:|---:|---:|---:|---:|
| 全部 79 | 79 | **0.263** | 12.51° | 0.478 | 15.68° |
| E4 68 | 68 | 0.234 | 10.84° | 0.516 | 15.41° |
| 太阳 11 | 11 | 0.323 | 16.54° | 0.320 | 16.79° |

### G0 LED 辅助外部

| 组 | n | 包络 rel-L2 中位 | 包络 SAM | 原始 rel-L2 中位 | 原始 SAM |
|---|---:|---:|---:|---:|---:|
| G0 LED 9 | 9 | **0.220** | 10.43° | 0.362 | 15.52° |

## 6. 判断

- 太阳光参与训练后，太阳 LOO 包络 **0.323**；比之前 `train68→sun11` 的 0.43 好。
- 但太阳包络 0.323 仍明显差于 E4 包络 0.234，LED 辅助 0.220。
- 太阳包络和原始误差几乎一样（0.323 vs 0.320）：**平滑不是太阳光的主要瓶颈**。
- E4 包络好，但原始误差高（0.234 vs 0.516）：细节被平滑掉，符合预期。
- K 从 4 到 12，LOO 基本不动；当前数据不足以支撑更高维回归。
- LOO79 对太阳仍是同源内部评估，不是外部泛化。

## 7. 图

全部 PNG：`figures_all/`

- `fig_smoothing_sigma_selection_79.png`
- `fig_k_selection_79.png`
- `fig_pca_coefficients_pc1_pc2.png`
- `fig_pca_coefficients_by_pc.png`
- `fig_recon_LOO79_E4.png`
- `fig_recon_LOO79_sun.png`
- `fig_recon_LOO79_representative.png`
- `fig_recon_LED_aux.png`
- `fig_metrics_LOO79.png`

阅读说明：`figures_all/README.md`

## 8. 文件

- `data/sigma_selection.csv`
- `data/k_selection.csv`
- `data/smoothed_targets_79.csv`
- `data/pca_coefficients_79.csv`
- `data/pca_variance.csv`
- `data/metrics_loo79.csv`
- `data/metrics_led_aux.csv`
- `data/metrics_summary.csv`
- `data/config.csv`
- `model/model_smoothed_79.npz`

## Caveats

- 平滑改变目标为包络，不是细节恢复。
- 太阳 11 条同源；LOO79 太阳子集不是外部泛化。
- G0 LED 辅助集不在 79 训练中，单独列出。
- 不 commit。

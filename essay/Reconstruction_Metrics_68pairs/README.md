# Reconstruction_Metrics_68pairs：68 对 LOO 指标

状态：exploratory。只评价相对光谱形状；不是绝对 SPD，也不是泛化性能。

## 协议

- 68 对 TCS3448 / HPCS 配对样本。
- leave-one-out：每次留 1 条，其余 67 条训练。
- 峰值归一化目标；400–780 nm，1 nm。
- PCA k=8，选择依据见 `essay/PCA_K_selection/`。
- CURRENT 帧已排除。

## 汇总

| 方法 | n | rel-L2 mean | rel-L2 median | SAM mean | SAM median |
|---|---:|---:|---:|---:|---:|
| PCA | 68 | 0.3956 | 0.3070 | 14.83° | 14.62° |
| PCA+Ridge | 68 | 0.3702 | 0.3133 | 13.00° | 11.88° |
| PCA+XGBoost | 68 | 0.3736 | 0.3099 | 14.31° | 11.83° |
| PCA+MLP | 68 | 0.3177 | 0.2442 | 12.25° | 10.07° |

- PCA+MLP 在这批 LOO 中 rel-L2 与 SAM 均最低。
- 只说明这批样本内部的相对排序，不说明跨光源泛化。

## 文件

- `summary_68pairs.csv`：四方法汇总指标。
- `metrics_68pairs_per_sample.csv`：68 × 4 逐样本指标。
- `fig_metrics_68pairs.png`：rel-L2 / SAM 均值柱状图。
- `fig_metrics_by_sample_68pairs.png`：逐样本误差分布箱线图。

数据来源：`src/E4/processed/20261104_E4_pairs_68/68pairs_loo/`。

## 限制

- 68 条样本非独立；无物理光源标签。
- 配对按文件顺序，不按逐样本墙钟。
- LOO 不是物理光源分组验证。
- 不写绝对 SPD、Lux 或正式 E4 结论。

# E4 平滑包络模型：Gaussian + PCA + Ridge

状态：探索性。**平滑改变任务目标**：这里还原的是低频包络，不是原始细节。

## 1. 数据加工

- 输入：HPCS 1 nm，400–780 nm。
- 平滑：Gaussian，`mode=reflect`。
- 平滑后每条重新峰归一化。
- 重采样到 10 nm / 39 点，和 A 网格对齐。
- sigma 只由 E4 68 的 LOO 选择，不看太阳外部。

自动选择：

| 项 | 值 |
|---|---:|
| A 通道 FWHM 中位 | 40.0 nm |
| sigma 上限 = FWHM / 2.355 | 16.99 nm |
| 被选 sigma | **15 nm** |
| 实际 FWHM | 35.3 nm |
| E4 LOO rel-L2 中位 | 0.199 |

候选：

| sigma | FWHM | 可用 | E4 LOO rel-L2 中位 |
|---:|---:|---|---:|
| 0 | 0 | 是 | 0.292 |
| 5 | 11.8 | 是 | 0.291 |
| 10 | 23.6 | 是 | 0.263 |
| **15** | **35.3** | **是** | **0.199** |
| 20 | 47.1 | 否，超过 A FWHM | 0.182 |
| 25 | 58.9 | 否 | 0.173 |

20/25 nm 数值更低，但已超过 A 通道中位 FWHM，不作为目标尺度。

## 2. 模型

只做 PCA + Ridge，**没有加 kNN/ExtraTrees/MLP/XGBoost**。

- 平滑目标上重选 K。
- K 候选 4/6/8/10/12；取“最小 K，且在最优 1% 内”。
- 选中 **K=6**。
- Ridge α=0.1。
- 训练：79 对（E4 68 + 太阳光 11）。

K 选择：

| K | E4 LOO env rel-L2 中位 |
|---:|---:|
| 4 | 0.2021 |
| **6** | **0.1988** |
| 8 | 0.1987 |
| 10 | 0.1988 |
| 12 | 0.1987 |

K=6 与 K=12 几乎相同，取更小 K。

## 3. 评估结果

指标分别对两种目标计算：

- `env`：预测 vs 平滑后 HPCS。
- `raw`：同一预测 vs 未平滑 HPCS，表示细节损失。

### LOO 79

| 组 | n | env rel-L2 中位 | env SAM 中位 | raw rel-L2 中位 | raw SAM 中位 |
|---|---:|---:|---:|---:|---:|
| 全部 | 79 | **0.267** | 12.69° | 0.463 | 15.68° |
| E4 68 | 68 | 0.241 | 11.36° | 0.500 | 15.67° |
| 太阳光 11 | 11 | 0.321 | 16.17° | 0.318 | 16.39° |

### 外部测试

| 组 | n | env rel-L2 中位 | env SAM 中位 | raw rel-L2 中位 | raw SAM 中位 |
|---|---:|---:|---:|---:|---:|
| LED 外部 | 9 | **0.197** | 10.73° | 0.371 | 15.46° |
| 太阳光外部 | 11 | **0.434** | 24.45° | 0.430 | 24.41° |

注意：

- LED：包络目标明显好于原始目标（0.197 vs 0.371），平滑确实起作用。
- 太阳光：包络目标 **0.434**，几乎等于原始目标 **0.430**；平滑没有把太阳外部救回来。
- 太阳光 LOO 也不比 raw 好（0.321 vs 0.318）；太阳光不是“细节太多”一个问题。
- 太阳光外部预测仍呈 LED 式双峰，和太阳宽包络不匹配。

## 4. 结论

- Gaussian σ=15 nm、K=6 是自动选择结果。
- 平滑对 LED 包络有效；对太阳光外部基本无效。
- 不能写“平滑后太阳光可还原”。
- 可以写“平滑把任务改成包络后，LED 包络误差下降；太阳光仍失败”。
- 762 nm 等窄吸收线被平滑掉；raw 指标保留，用来量化细节损失。

## 5. 图

全部 PNG：`figures_all/`

- `fig_smoothing_examples.png`
- `fig_smoothing_sigma_selection.png`
- `fig_k_selection_smoothed.png`
- `fig_recon_LED_envelope.png`
- `fig_recon_sun_envelope.png`
- `fig_recon_raw_vs_envelope.png`
- `fig_metrics_envelope_vs_raw.png`

看图说明：`figures_all/README.md`

## 6. 文件

- `data/sigma_selection.csv`
- `data/k_selection.csv`
- `data/smoothed_targets_79.csv`
- `data/metrics_loo79.csv`
- `data/metrics_external.csv`
- `data/summary.csv`
- `data/metrics_summary.csv`
- `data/config.csv`
- `model/model_smoothed.npz`

## Caveats

- 平滑不是信息恢复；它降低目标细节。
- sigma 由 E4 68 选，不用太阳外部调参。
- 太阳光 11 条同源，外部只有 `train68 -> sun11`。
- 本次不做 direct ML。
- 不 commit。

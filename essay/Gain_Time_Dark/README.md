# Gain / Time 线性度与暗响应

状态：preliminary。Gain/Time 来自 E1-TG S1；暗响应来自 G0 2026-10-29。均不是正式 E1 结论。

## 数据来源

- Gain/Time：`src/E1/processed/20261102_E1_TG_S1/`
- Gain/Time 原始 run：`src/E1/raw/20261102_E1_TG_S1/`
- Dark：`src/G0/processed/dark_summary.csv`、`dark_summary_overall.csv`
- Dark 原始 run：`src/G0/raw/20261029_G0_dark_T*_G*/`

## Gain/Time 条件

- T 扫描：2.78–400.32 ms，8 档，gain x64，30 帧 ×2。
- Gain 扫描：x1–x64，7 档，T=400.32 ms，30 帧 ×2。
- 暗场已采，全零；未做 HPCS 源监视；`CFG1/ASTATUS` 未回读。

## Gain/Time 结果

- 干净通道 `z/T` max/min < 1.05。
- 干净通道 `z/gain` max/min < 1.04；x1–x4 约 +2–3%，x8–x64 接近 1。
- 重复 CV < 0.4%。
- x64/T400 两 block 重叠 0.999–1.004。

## 暗响应

- 条件：遮光，3 积分时间 × 3 gain（x1/x128/x2048），30 帧/组。
- 最大 run 均值 1.9154 counts；最大单通道均值 2.4333 counts；最大单样本 4 counts，约 0.0061% FS。
- x128 三组全零；x1/x2048 仅 0–4 counts，gain 趋势非单调。
- E1-TG S1 另采 15 组暗场，20 帧/组，全部 peak=0。

## 边界

- F1/F8/NIR 在部分设置下计数低，量化/噪声受限，不单独下结论。
- G0 暗场为 2026-10-29 近似，不是正式 E1.1 暗场结论。
- 不写绝对 SPD、真实光谱分辨率或“正式 E1 通过”。
- G2/G3 未完成；仍需 HPCS 源监视与 gain 回读。

## 文件

### data/

- `t_linearity.csv`：T 扫描逐通道指标（log-log 斜率、`z/T` max/min、低信号标记）。
- `gain_linearity.csv`：Gain 扫描逐通道指标（斜率、`z/gain` max/min、相邻档比、重复 CV）。
- `samples_mean.csv`：逐样本 13 通道原始均值 counts。
- `dark_summary.csv`：暗场逐 run、逐通道 mean/sd/min/max。
- `dark_summary_overall.csv`：暗场逐 run 全通道汇总。

### figures/

- `fig01_T_linearity.png`：T 扫描原始 counts 与 `z/T` 归一化。
- `fig02_T_residual_heatmap.png`：T 扫描逐通道残差热图。
- `fig03_G_linearity.png`：Gain 扫描原始 counts 与 `z/gain` 归一化。
- `fig04_G_residual_heatmap.png`：Gain 扫描逐通道残差热图。
- `fig05_summary.png`：T/Gain 逐通道 max/min 汇总。
- `fig06_x64_overlap.png`：G1 x64 与 T block x64/T400 重叠检查。
- `fig07_dark_response.png`：G0 遮光暗响应；run 均值与逐通道均值。

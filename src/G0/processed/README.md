# G0 processed tables

## 2026-11-02 配对与去重

- `20261102_pairing.csv`：12 行；S00001 为 `trial`，S00002 为 `excluded/reference_zero`，S00003–S00012 为 `paired`。
- `20261102_HPCS_duplicates.csv`：10 行；记录保留文件、删除文件、时间和 E/CCT。
- 原始数据：`src/G0/raw/20261102_G0_pairing/`。
- 详细说明：`src/G0/raw/20261102_G0_pairing/README.md`（归档原文；标签/状态以本目录与审计输出为准）。
- 标签修正：#9 L1+L2 MAX；#10 L2+L3 MAX；#11 L1+L3 MAX；#12 L1+L2+L3 MAX。

## 2026-11-02 G0 审计与 preliminary

输出目录：`20261102_g0_audit/`。

- `meta.yaml`、`samples.csv`、`qc.csv`：run/sample metadata 与 QC；未知字段按 `missing/unknown` 记录。
- `missing_fields.csv`：源数据缺口与已接受偏差。
- `split_units.csv`：物理光源单元；G0 不分配 train/val/test。
- `sanity_summary.md`：点数、非零、饱和、零参考、配对顺序检查。
- `g0_acceptance.md`：C0 §10 验收表；dry-run 通过，严格 C0 为 `conditional`。
- `preliminary*.csv`、`preliminary_summary.md`：探索性检查，不是论文结果。

状态：

- 有效对 10 条；S00001 trial、S00002 零参考排除。
- 指标单测 9 项通过：`.venv\Scripts\python -m unittest discover -s src\G0\tests -v`。
- 暗场沿用 10/29 数据作为近似；几何由操作者确认但无照片；时间按采集顺序。
- 只有 S00005/S00006 是同源重复对照；S00009/S00010 修正标签后不是同源。

## 2026-10-29 暗场/受光汇总

数据来源：`src/G0/raw/20261029_G0_dark_T*_G*/`。

- `dark_summary.csv`：每 run、每通道的 mean/sd/min/max。
- `dark_summary_overall.csv`：每 run 全部通道汇总。

当前结果（遮光，30 帧/组）：

| 积分时间 | gain | 全通道均值 | 最大计数 |
|---|---|---:|---:|
| 400.32 ms | x1 | 0.046 | 3 |
| 400.32 ms | x128 | 0.000 | 0 |
| 400.32 ms | x2048 | 1.915 | 3 |
| 100.08 ms | x1 | 0.026 | 2 |
| 100.08 ms | x128 | 0.000 | 0 |
| 100.08 ms | x2048 | 1.736 | 3 |
| 11.12 ms | x1 | 0.080 | 4 |
| 11.12 ms | x128 | 0.000 | 0 |
| 11.12 ms | x2048 | 1.669 | 3 |

注意：

- 计数极低，符合遮光暗场；但 x128 全零，x1/x2048 有 0–3 计数，增益趋势不单调。
- 需要开灯/受光复测，确认 gain 与响应是否按预期变化。
- 这不是正式 E1.1 结论；G0 审计已完成，严格 C0 为 `conditional`。
- 不计算 hash。

### 暗场响应图

- `figures/g0_dark_response.png`、`figures/g0_dark_response.pdf`；脚本 `../scripts/plot_dark_summary.py`。
- 左：9 组 run 的 mean±sd 与单样本最大值；右：13 通道 × 9 组逐格均值。
- 最大 run 均值 1.915 counts，最大单通道均值 2.433 counts，最大单样本 4 counts；相对 65535 满量程 <0.007%。
- x128 三组全零；x1/x2048 仅 0–4 counts。图注标 preliminary，不是正式 E1.1。

## 受光验证

`light_summary.csv` 汇总手电筒受光运行。关键稳定组：

| 积分时间 | gain | 全通道均值 | 最大计数 |
|---|---|---:|---:|
| 100.08 ms | x128 | 455.68 | 1005 |
| 11.12 ms | x128 | 51.57 | 117 |
| 400.32 ms | x1 | 14.37 | 33 |
| 2.78 ms | x2048 | 230.16 | 524 |

归一化后与标称增益/积分时间大致相符，说明传感器和增益配置有响应。

注意：

- 早期 `light_001` 首帧有瞬态饱和；固件已加入 2 帧 warm-up 丢弃。
- `light_002`/`light_003` 是手电位置或开关变化导致的无效组，保留但不用于结论。
- 仍不是正式 E1.1；G0 2026-11-02 配对数据已归档并完成审计，严格 C0 为 `conditional`。

# unarchived

2026-11-18：单色光相关目录已迁入 `src/`；本目录只保留根文件和迁移记录。

## 当前保留

- `1.md`：PCA、Ridge、MLP 与响应矩阵 A 的讨论笔记。
- `400-1100nm光功率数据汇总.xlsx`：10 nm A 汇总使用的功率输入。
- `README.md`：本文件。

## 2026-11-18 设备导出

- `20261118_TCS3448_storage_export/`：从 COM7 TCS3448 `storage_scan` 导出 11 个样本（S00001–S00011），未清空设备存储。
- `DATA/` 为设备 CSV；`logs/serial.log` 为导出日志。
- 11 行均为 `sat=0` 但 `asat/dsat/frame_sat=1`；按未饱和保存，需复核。

## 2026-11-25 设备导出与 198 对实验

- `20261125_TCS3448_storage_export/`：COM7 TCS3448 `storage_scan` 导出 `S00001–S00119` 共 119 条；未清空设备存储。
- `20261125-00/`：HPCS-320 参考谱 119 条，时间 `14:51:59–15:59:31`；与 TCS 按文件名顺序配对。
- `20261125_E4_198_bspline/`：E4 68 + SUN 11 + NEW 119 = 198 对；LOO198、分组留出、G0 外部、B-spline 评估。
- 原始数据未复制；结果、图、`metrics.json`、`report.md` 均在本目录。
- 评估脚本：`src/E4/scripts/run_bspline_198.py`。
- 119 条同源、同 session；LOO198 不作泛化证据。`frame_sat=1` 与 `sat=0` 并存，待复核。

## 2026-11-25 70/30、60/40 重复划分

- `20261125_E4_198_split7030_6040/`：198 对按 `dataset × batch` 分层，70/30、60/40 各重复 20 次。
- 70/30：train 138 / test 60；60/40：train 118 / test 80。
- 每折训练集内做 5 折内层 CV 选 B-spline 参数；MLP 3-seed 扫描 + 5-seed 最终。
- 结果：随机划分下 PCA+MLP 最好；B-spline+MLP 未胜出。B-spline 常选 `m=8, λ=1` 或 `m=40, λ=100`，强平滑。
- 随机划分混入同源 NEW119，只算 in-domain，不作跨光源泛化。
- 脚本：`src/E4/scripts/run_split_198.py`。
- `model_6040_repeat14_pca_mlp/`：60/40 最佳 repeat 14 的 PCA+MLP 导出；含 scaler、PCA、5 个 MLP `.npz`、80 条测试预测、9 个示例谱和图。
- 该 repeat 是按测试中位 rel-L2 挑出的最佳一次，展示用，偏乐观；不是无偏泛化估计。
- 导出脚本：`src/E4/scripts/export_split6040_repeat14.py`。

## 2026-11-25 Gaussian 平滑目标 LOO198

- `20261125_E4_198_gauss15_loo/`：全部 198 条 HPCS 先 Gaussian `sigma=15 nm`、`reflect`、再峰值归一化，然后做 LOO198。
- 方法：PCA+OLS/Ridge/MLP/XGBoost、BSpline+Ridge/MLP；MLP 5 seeds。
- 主指标：Gaussian 预测 vs Gaussian 真值；raw 指标只表示细节损失。
- 结果：PCA+MLP 最好；ALL 中位 `0.0650`，NEW119 `0.0315`，E4 `0.2257`，SUN `0.1586`。
- 与 raw 模型 envelope 比：ALL `-0.0055`，E4 `-0.0231`，NEW119 `+0.0003`，SUN `+0.0016`；提升有限。
- LOO 示例来自 198 个不同折的模型，不是单一模型。
- `random18_examples/`：从 LOO198 PCA+MLP 随机抽 18 条，两张 3×3 图各 9 条；含 `random18_examples.csv`、`random18_spectra.csv` 和图例说明。
- 脚本：`src/E4/scripts/run_gauss15_loo198.py`、`src/E4/scripts/random18_gauss15_examples.py`。

## 迁入 src

| 原目录 | 新位置 |
|---|---|
| `20261110_E4_PCA_basis_k8/` | `src/E4/processed/20261110_E4_PCA_basis_k8/` |
| `20261117_E2_mono_400-800/` | `src/E2/raw/20261117_E2_mono_400-800/` |
| `20261117_E2_mono_400-800_R2_goto/` | `src/E2/raw/20261117_E2_mono_400-800_R2_goto/` |
| `20261117_E2_mono_400-800_R3_step/` | `src/E2/raw/20261117_E2_mono_400-800_R3_step/` |
| `20261117_E2_mono_three_runs_replot/` | `src/E2/processed/20261117_E2_mono_three_runs_replot/` |
| `20261118_E2_A_check_78pairs/` | `src/E2/processed/20261118_E2_A_check_78pairs/` |
| `20261118_E2_mono_A_selfcheck/` | `src/E2/processed/20261118_E2_mono_A_selfcheck/` |
| `20261118_E4_idempotency_78pairs/` | `src/E4/processed/20261118_E4_idempotency_78pairs/` |
| `20261118_E4_mono_idempotency/` | `src/E4/processed/20261118_E4_mono_idempotency/` |

## essay 副本

- `essay/PCA_basis_k8/`：U01 的完整副本。
- `essay/E2_mono_R1/`：U05 的 `meta.yaml`、`samples.csv`、`qc.csv` 副本。
- `essay/A_check_78pairs/`：U09 的完整副本。

## 已删除

2026-11-18 删除 5 nm 旧管线：

- `20261110_TCS3448_export/`
- `20261111_A_step1/`
- `20261113_A_replot/`
- `data/`（2026-11-13 的 81 个单帧）

旧脚本在 `src/E2/scripts/legacy/`，只作追溯。

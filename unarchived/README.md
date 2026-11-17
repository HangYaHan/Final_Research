# unarchived

2026-11-10 完成归档；之后新增临时分析输出，见文末。归档记录：

- `20261102_TCS3448_S00013-S00021/` → `src/E1/raw/20261102_TCS3448_S00013-S00021/`
- `20261104_TCS3448_31samples/`、`20261104-HPCS_31samples/`、`20261104_TCS3448_batch2_24samples/`、`20261104-HPCS_batch2_23samples/`、`20261104_TCS3448_batch3_14samples/`、`20261104-HPCS_batch3_14samples/` → `src/E4/raw/20261104_E4_pairs_68/{batch1_31,batch2_23,batch3_14}/{tcs,hpcs}/`
- `20261104_TCS3448_31samples/analysis_pca/` → `src/E4/processed/20261104_E4_pairs_68/batch1_31_pca/`
- `20261104_combined_54/`、`20261104_combined_68/` → `src/E4/processed/20261104_E4_pairs_68/`

按决定删除：

- `20261103_TCS3448_live_spectrum/`（含 analysis）
- `20261103_TCS3448_latest3/`（含 analysis）
- `20261102-00/` 6 个 HPCS 文件
- `200W钨灯单色光功率测量_400-1100nm.xlsx`

功率数据等重新严格测量；旧 xlsx 已删除，相关 legacy 派生结果只标 `legacy`。

## 2026-11-10 K 值分析

- `20261110_E4_K_selection/`：68 条 HPCS 光谱的 PCA K 扫描；累计解释方差与样本内/LOO 表示误差；exploratory。
- 已归档到 `essay/PCA_K_selection/`，源目录已删除。
- 脚本：`src/E4/scripts/analyze_k_selection.py`。

## 2026-11-10 PCA 均值谱与 K=8 基

- `20261110_E4_PCA_basis_k8/`：68 条 HPCS 的均值谱、前 8 个 PCA 基、EV 占比；exploratory。
- 脚本：`src/E4/scripts/pca_basis_export.py`。

## 2026-11-11 A_shape step 1–2

- `20261111_A_step1/`：400–800 nm 光功率曲线、A/R 热图与曲线、功率校准前后对比；exploratory。
- 脚本：`src/E2/scripts/step1_power_and_A.py`、`src/E2/scripts/step2_curves_and_power_compare.py`。
- 400–470 与 790–800 nm 标 suspect，未解决前不作最终 A。

正式位置：

- E1 数据：`src/E1/raw/`
- E4 数据：`src/E4/raw/`
- E4 派生结果：`src/E4/processed/`

新收件先放这里，但不要在归档副本上继续编辑。

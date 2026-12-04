# 迁移台账

2026-12-02 记录重建阶段调整。12 月 1 日连续反演与分波段平滑的脚本和派生结果在当前工作区原位复核，提交 `99ec738` 收录模板基线脚本。新补采进入 E4，型号组与采集批次按 [P2-01 验证方案](experiments/20261202_WHITE_LED_VALIDATION.md) 留出。

2026-11-27 今日台架与外场的 23 份 HPCS 原始导出从 `unarchived/` 挪入 `src/G0/raw/20261127_HPCS_bench_reference/reference/`。文件内容沿用原件，逐份校验大小和 manifest 条目，更新 E2 脚本、结果及相关台账中使用的路径。配对关系和证据资格见 `docs/notes/experiments/20261127_LED_ambient_bench.md`。

2026-11-27 在根目录创建 `rebuild/`，登记旧资产及用途，记录相对谱包络重构方案。首轮探索诊断脚本写入 `src/E2/scripts/`，派生结果写入 `src/E2/processed/relative_envelope_exploration/`。诊断临时引用现有配对和响应文件，未迁移或改写原始资产。

最后更新：2026-11-02
状态：C0 v1.0 已冻结；19 篇文献 PDF 与全文索引已建；G0 2026-11-02 数据已归档；代码迁移待执行；旧数据不进入仓库。

## 1. 迁移原则

1. `docs/manuscript/` 是唯一正文源，不再复制第二份正文。
2. 所有实验数据重新采集；旧数据不进入新训练/验证/测试/标定。
3. 实验原始数据放 `src/<experiment_id>/raw/<YYYYMMDD>_<run_id>`；`src/**/raw/` 不进 git。
4. 旧数据不链接、不迁移、不进入仓库。
5. 旧代码可迁移，旧结果只标 `legacy`。
6. 每个迁入资产登记来源、去向、大小、状态。
7. 不迁 `.git`、`.venv`、`__pycache__`、模型 checkpoint、压缩包、重复 PDF。
8. 不修改 `D:\Code\Graduation`、`D:\Code\TCS3448` 原文件。

## 2. 磁盘现状

### 2.1 Final_Research

| 路径 | 现状 |
|---|---|
| `docs/manuscript/` | 六章需求稿，已就位 |
| `docs/notes/experiments/` | `EXPERIMENT_PLAN.md`、`C0_DATA_PROTOCOL.md` |
| `docs/notes/theory/` | `measurement_to_pca_svd.md` |
| `docs/refs/` | 20 条文献元数据、19 篇 PDF、`text/` Markdown、本地 FTS5 索引、技术索引 R01–R13、crosswalk |
| `docs/archive/import_2026-10-27/` | 原 `unarchived` 四份文件，只读归档 |
| `src/C0/` | HPCS320、TCS3448 手册与参考资产 |
| `src/G0/` | G0 2026-11-02 数据：11 个唯一 HPCS、12 条 TCS、配对/去重表；raw 不进 git |
| `src/E1/raw/` | S00013–S00021、2026-11-02 E1-TG S1；raw 不进 git |
| `src/E4/raw/` | 2026-11-04 68 对 TCS/HPCS，按 batch1/2/3 分目录；raw 不进 git |
| `src/E4/processed/` | 31 对 PCA、combined 54/68、legacy 381 点；登记 `src/E4/manifest.csv` |
| `src/teaching/` | `toy_spectrometer.py` |
| `MainText/`、`src/tcs3448/`、`src/legacy_dye/`、`talks/` | 待填充或待迁移 |

### 2.2 Graduation（legacy，只读）

| 路径 | 规模/内容 | 处理 |
|---|---|---|
| `data/raw/` | 约 3.17 GB；`group2_white`、`group3_mixed` | 不链接、不迁移 |
| `data/pure_mixed/RESULT_bg_more/` | 约 5.14 GB；含 5.15 GB checkpoint | 不迁移 |
| `src/` | PyQt5 GUI、ROI/清洗、XGBoost | 可迁入 `src/legacy_dye/` |
| `final/` | 六章需求稿、notes、refs、TODO | 选择性迁入 |
| `doc/`、`proposal/`、`Midterm/` | 开题、中期、旧稿 | 归档 |
| `unarchived/` | 旧 PDF、7z、早期代码 | 默认不迁 |

### 2.3 TCS3448（代码可用，数据 legacy）

| 路径 | 规模/内容 | 处理 |
|---|---|---|
| `src/` | 6 个可构建 `.cpp` | 迁入 `src/tcs3448/` |
| `lib/` | 驱动、OLED、按键、datasheet | 迁入 |
| `tools/` | 标定/诊断/重建/绘图 | 迁入 |
| `result/` | 派生 CSV 与 summary | 只作 legacy，不引用 |
| `data/` | **不存在** | 原始数据缺口，不保留 |

## 3. 本阶段已完成的规范化

| 来源 | 正式目标 | 状态 |
|---|---|---|
| `unarchived/01_参考文献索引.md` | `docs/refs/technical_index_2026-10-27.md` | 完成 |
| `unarchived/02_E0-E5实验包.md` | `docs/notes/experiments/EXPERIMENT_PLAN.md` | 完成，已改写为 C0 + E1–E5 重采版 |
| `unarchived/03_从光电测量到PCA_SVD的数学推导.md` | `docs/notes/theory/measurement_to_pca_svd.md` | 完成 |
| `unarchived/04_toy_spectrometer.py` | `src/teaching/toy_spectrometer.py` | 完成，输出改到 `src/teaching/processed/toy/` |
| `unarchived/` 原件 | `docs/archive/import_2026-10-27/` | 完成，只读归档 |
| 新建 | `docs/notes/experiments/C0_DATA_PROTOCOL.md` | 完成，v1.0 已冻结 |
| 新建 | `docs/refs/technical_crosswalk.csv` | 完成 |
| `unarchived/hpcs-320.md`、`EXAMPLE.csv`；HPCS-320 手册 PDF | `src/C0/HPCS320/` | 完成，取消文件哈希 |
| `unarchived/TCS3448_DS001121_1-01.pdf` | `src/C0/TCS3448/` | 完成，v1-01；refs 另存 v2-00 |
| `unarchived/20261102_TCS3448_S00013-S00021/` | `src/E1/raw/20261102_TCS3448_S00013-S00021/` | 完成，2026-11-10 |
| `unarchived/20261104_*` 六批 TCS/HPCS | `src/E4/raw/20261104_E4_pairs_68/{batch1_31,batch2_23,batch3_14}/{tcs,hpcs}/` | 完成，2026-11-10；68 对合并为一个 run |
| `unarchived/20261104_TCS3448_31samples/analysis_pca/`、`20261104_combined_54/`、`20261104_combined_68/` | `src/E4/processed/20261104_E4_pairs_68/` | 完成，2026-11-10 |
| `unarchived/20261103_TCS3448_live_spectrum/`、`latest3/`、`20261102-00/`、功率表 xlsx | 删除 | 完成，2026-11-10；功率待重测 |

## 4. 待迁入文本

| 来源 | 目标 | 状态 |
|---|---|---|
| `Graduation/final/notes/scope.md` | `docs/notes/scope.md` | 完成 |
| `Graduation/final/notes/decisions.md` | `docs/notes/decisions.md` | 完成 |
| `Graduation/final/notes/archive/outline_v0.1_original.md` | `docs/notes/archive/outline_v0.1_original.md` | 完成 |
| `Graduation/final/refs/*` | `docs/refs/` | 待比对合并 |
| `Graduation/proposal/report.md`、`questionnaire.md` | `docs/archive/proposal/` | 完成 |
| `Graduation/Midterm/report_outline.md`、`outline_review.md`、`requirements.md`、`tcs3448-colorimeter/*`、`figures/generate.py` | `docs/archive/midterm/` | 完成 |
| `Graduation/doc/*.md`、旧论文稿 | `docs/archive/legacy/` | 完成 |
| 根目录旧论文大纲建议 | `docs/archive/legacy/outline_advice_2026-05.md` | 完成 |

## 5. 待迁入代码

| 来源 | 目标 | 状态 |
|---|---|---|
| `TCS3448/{src,lib,tools,platformio.ini,AGENTS.md}` | `src/tcs3448/` | 待执行 |
| `TCS3448/TODO.md` | `docs/notes/tcs3448_todo.md` | 待执行 |
| `TCS3448/result/*.csv` | 不迁 | 旧结果只作 legacy |
| `Graduation/src/*` | `src/legacy_dye/` | 待执行，保持相对导入 |
| `Fuck_Compile/*` | 暂不迁 | TODO |
| `Spectrum_ML_44/*` | 暂不迁 | TODO |

## 6. 新数据目录

### 6.1 根目录

```text
src/<experiment_id>/raw/<YYYYMMDD>_<run_id>/
```

约定：

- `src/**/raw/` 不进 git。
- 采集后按文本约定视为只读，脚本只读不写。
- 不加 ACL，不依赖 Windows 文件夹只读属性。
- 旧数据不链接、不复制。

### 6.2 run 目录

```text
<YYYYMMDD>_<run_id>/
├─ meta.yaml
├─ samples.csv
├─ frames/
├─ dark/
├─ reference/
├─ geometry/
├─ logs/
└─ qc.csv
```

### 6.3 实验包目录

```text
src/<experiment_id>/
├─ raw/           # 原始数据，不进 git
├─ processed/     # 派生数据
├─ scripts/       # 实验脚本
├─ results/       # 结果表
└─ manifest.csv   # 资产清单
```

## 7. 旧数据

旧数据不进入仓库，不建 junction，不进入新实验。历史路径只在迁移记录或项目上下文中作文字说明；不恢复旧的 `data/` 或 `LEGACY_DATA` 索引。

## 8. TCS3448 数据白名单

默认保留：

1. 固件与驱动源码；
2. `tools/` 标定/重建脚本；
3. `result/*_summary.csv`；
4. datasheet；
5. `AGENTS.md`、`TODO.md`。

默认不保留：

1. `MONO.CSV`；
2. `absolute_response.csv` 与 `A`；
3. `SIX/`、`standard/`；
4. power 表；
5. `direct_group_*.csv`、`synth_group_*.csv`；
6. 旧 `rel≈0.11/0.23/2.3` 结论文本。

例外：新大纲明确需要、来源/日期/参数/单位齐全、已知局限、登记在案。

## 9. 资产清单字段

`src/<experiment_id>/manifest.csv` 在首次新数据采集后生成：

```text
asset_id,path,bytes,run_id,experiment_id,
created_at,source,qc_status,derived_from,notes
```

状态：`current`、`legacy`、`missing`、`external`、`todo`。

## 10. 迁移记录

| 时间 | 阶段 | 动作 | 状态 |
|---|---|---|---|
| 2026-10-27 | 0 | 上下文、迁移台账、TODO、README/AGENTS/.gitignore | 完成 |
| 2026-10-27 | 1 | `unarchived` 四份材料规范化 | 完成 |
| 2026-10-27 | 1 | C0 草案、实验计划重写 | 完成 |
| 2026-10-27 | 1 | 技术索引与 crosswalk | 完成 |
| 2026-10-27 | 1 | 新 raw 根目录与 junction | 完成 |
| 2026-10-27 | 1 | 旧数据 legacy 索引 | 完成 |
| 2026-10-27 | 1 | scope/decisions/proposal/Midterm/legacy 文本迁移 | 完成 |
| 2026-10-28 | 1 | 删除 `docs/archive/proposal/`、`midterm/`、`legacy/`（含旧代码） | 完成 |
| 2026-10-28 | 1 | C0 v1.0 冻结；数据改为 `src/<experiment_id>/raw`；取消 hash | 完成 |
| 2026-10-28 | 1 | C0 资产移到 `src/C0/`；G0 入口保留 `src/G0/raw` | 完成 |
| 2026-10-28 | 1 | MarkItDown 逐页转换 + SQLite FTS5 文献库 | 完成 |
| 2026-11-02 | 1 | TCS3448 storage_scan 12 条样本导出；S00001 试采 | 完成 |
| 2026-11-02 | 1 | HPCS 11 个唯一文件归档；删除 10 个完全重复文件 | 完成 |
| 2026-11-10 | 1 | `unarchived` 数据归档：E1 S00013–21，E4 68 对合并；修 E4/E1 路径 | 完成 |
| 2026-11-10 | 1 | 删除 11-03 live/latest3、20261102-00、旧功率表 xlsx | 完成 |
| 2026-11-02 | 1 | G0 配对表与重复记录生成；数据移到 `src/G0/raw/20261102_G0_pairing/` | 完成 |
| 2026-10-27 | 2 | TCS3448 代码、Graduation src | 待执行 |
| 2026-10-27 | 3 | 新数据采集与 manifest | 待 C0/G0 |

## 11. 不做什么

1. 不把 8.31 GB 旧数据复制进仓库。
2. 不把 5.15 GB checkpoint 复制进仓库。
3. 不链接 Graduation 旧数据。
4. 不把旧稿改写成新正文。
5. 不在迁移阶段修改实验结论或补造数据。
6. 不把 `Graduation/final` 与 `docs/manuscript` 维护成两份正文。
7. 不在 C0/G0 前搭采集软件或启动 E1。

## 12. 待确认

1. HPCS-320 序列号、校准日期与测量几何；绝对量按厂家校准、未独立验证。
2. 单色仪带宽/杂散/order-sorting、功率计波长校准与几何。
3. 学校最终论文模板位置。
4. LED 30/32、通道 13/14、染料 9/31、样本 8000/4000 的口径。
5. 文献 PDF 位置；R02–R13 中哪些已实际取得。
6. 是否保留任何旧结果作为历史对照；默认不保留。

## 7. 2026-11-18 单色光 5 nm 旧管线清理

- 删除 `unarchived/20261110_TCS3448_export/`（U02）：5 nm 旧管线原始 TCS 导出；相对 U05–U07 不可用。
- 删除 `unarchived/20261111_A_step1/`（U03）：第一版 5 nm A，旧、suspect，已被 U08 取代。
- 删除 `unarchived/20261113_A_replot/`（U04）：第二版 5 nm A；与 U08 平均形状相关约 0.926，长波尾部异常。
- 删除 `unarchived/data/`（U13）：2026-11-13 的 81 个单帧；U04 的输入，随 U04 一起删除。
- 旧脚本移到 `src/E2/scripts/legacy/`：`step1_power_and_A.py`、`step2_curves_and_power_compare.py`、`replot_latest_scan.py`；仅保留追溯，不再运行。
- 当前单色光主线保留：U05、U06、U07、U08；U09–U12 为基于 U08 的验证结果。
- `essay/` 未引用 U02/U03/U04/U13；本次删除不改变 essay 内容。
- 删除依据：用户判断 5 nm 旧管线结果相对 U05–U07 明显有误；具体对照记录见 `docs/notes/VERIFY.md` 的 2026-11-18 条目。

## 8. 2026-11-18 单色光工作目录迁入 src

| 原 `unarchived/` | 新位置 |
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

- U01/U05/U09 同时复制到 `essay/`：`PCA_basis_k8/`、`E2_mono_R1/`、`A_check_78pairs/`。
- U05 只复制 `meta.yaml`、`samples.csv`、`qc.csv`；`frames/` 和 `logs/` 仅在新 raw 目录。
- 脚本路径同步更新：`mono_common.py`、`replot_three_mono_runs.py`、`check_A_78pairs.py`、`check_A_mono_self.py`、`pair78_common.py`、`test_idempotency_78pairs.py`、`test_idempotency_mono.py`、`pca_basis_export.py`。
- 重跑结果数量与数值不变；`unarchived/` 仅剩 `1.md`、功率 xlsx、`README.md`。
- 不 commit。

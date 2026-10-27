# 迁移台账

最后更新：2026-10-27
状态：阶段 1 文本迁移基本完成；代码迁移待执行；旧数据全部降级为 legacy；新数据重新采集。

## 1. 迁移原则

1. `docs/manuscript/` 是唯一正文源，不再复制第二份正文。
2. 所有实验数据重新采集；旧数据不进入新训练/验证/测试/标定。
3. 新原始数据放 `D:\Data\Final_Research\raw`，工作区通过 `data/raw` junction 访问。
4. 旧数据不链接、不迁移；只在 `docs/data/LEGACY_DATA.md` 登记路径与问题。
5. 旧代码可迁移，旧结果只标 `legacy`。
6. 每个迁入资产登记来源、去向、大小、哈希、状态。
7. 不迁 `.git`、`.venv`、`__pycache__`、模型 checkpoint、压缩包、重复 PDF。
8. 不修改 `D:\Code\Graduation`、`D:\Code\TCS3448` 原文件。

## 2. 磁盘现状

### 2.1 Final_Research

| 路径 | 现状 |
|---|---|
| `docs/manuscript/` | 六章需求稿，已就位 |
| `docs/notes/experiments/` | `EXPERIMENT_PLAN.md`、`C0_DATA_PROTOCOL.md` |
| `docs/notes/theory/` | `measurement_to_pca_svd.md` |
| `docs/refs/` | 20 条文献元数据、技术索引 R01–R13、crosswalk |
| `docs/archive/import_2026-10-27/` | 原 `unarchived` 四份文件，只读归档 |
| `docs/data/` | `LEGACY_DATA.md` |
| `src/teaching/` | `toy_spectrometer.py` |
| `data/raw/` | junction → `D:\Data\Final_Research\raw` |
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
| `unarchived/04_toy_spectrometer.py` | `src/teaching/toy_spectrometer.py` | 完成，输出改到 `data/processed/toy/` |
| `unarchived/` 原件 | `docs/archive/import_2026-10-27/` | 完成，只读归档 |
| 新建 | `docs/notes/experiments/C0_DATA_PROTOCOL.md` | 完成草案 |
| 新建 | `docs/refs/technical_crosswalk.csv` | 完成 |
| 新建 | `docs/data/LEGACY_DATA.md` | 完成 |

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
| `TCS3448/result/*.csv` | 不迁；只登记在 `docs/data/LEGACY_DATA.md` | 旧结果只作 legacy |
| `Graduation/src/*` | `src/legacy_dye/` | 待执行，保持相对导入 |
| `Fuck_Compile/*` | 暂不迁 | TODO |
| `Spectrum_ML_44/*` | 暂不迁 | TODO |

## 6. 新数据目录

### 6.1 根目录

```text
D:\Data\Final_Research\raw\
```

工作区：

```powershell
cmd /c mklink /J "D:\Code\Final_Research\data\raw" "D:\Data\Final_Research\raw"
```

约定：

- `data/raw` 不进 git。
- 新数据只写入 `D:\Data\Final_Research\raw`。
- 旧数据不链接、不复制。
- 备份策略独立于本仓库。

### 6.2 run 目录

```text
<YYYYMMDD>_<experiment_id>_<run_id>/
├─ meta.yaml
├─ frames/
├─ dark/
├─ reference/
├─ logs/
├─ qc.csv
└─ checksums.sha256
```

### 6.3 工作区数据目录

```text
data/
├─ raw/           # junction
├─ interim/       # 按 run 清洗后的中间数据
├─ processed/     # 分析用数据
├─ legacy/        # 旧数据索引，不放原始文件
└─ manifest.csv   # 新数据资产清单
```

## 7. 旧数据登记

旧数据只登记在 `docs/data/LEGACY_DATA.md`，包括：

- 路径、规模、日期；
- 为什么不用；
- 已知问题：缺 metadata、单位不明、几何不一致、划分泄漏、A 失配等；
- 状态统一为 `legacy`；
- 不写 hash，不进入新 manifest。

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

`data/manifest.csv` 在首次新数据采集后生成：

```text
asset_id,path,sha256,bytes,run_id,experiment_id,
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

1. HPCS-320 输出单位与绝对标定状态。
2. 单色仪带宽/杂散/order-sorting、功率计波长校准与几何。
3. 学校最终论文模板位置。
4. LED 30/32、通道 13/14、染料 9/31、样本 8000/4000 的口径。
5. 文献 PDF 位置；R02–R13 中哪些已实际取得。
6. 是否保留任何旧结果作为历史对照；默认不保留。

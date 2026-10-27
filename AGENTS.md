# AGENTS.md — Final_Research

## Purpose

本仓库是硕士毕业论文的唯一工作区。论文主题：低成本光谱编码器件的计算光谱仪构建与光谱重建。

目标是让正文、数据、代码、图表和结论都可追溯。不要为了“看起来完整”而补造数据、指标或实验。

## Read first

按顺序读：

1. `docs/notes/PROJECT_CONTEXT.md`
2. `docs/manuscript/ch01_intro.md` 至 `ch06_validation.md`
3. `G_TODO.md`
4. `docs/notes/experiments/EXPERIMENT_PLAN.md`、`C0_DATA_PROTOCOL.md`
5. `docs/notes/scope.md`、`docs/notes/decisions.md`
6. `docs/notes/TODO.md`
7. `docs/notes/MIGRATION.md`

## Source hierarchy

1. `docs/manuscript/`：当前正文大纲与章节需求。
2. `G_TODO.md`：全局总领 TODO。
3. `docs/notes/experiments/`：当前实验计划与 C0 数据约定。
4. `docs/notes/scope.md`、`decisions.md`：范围与待定决策。
5. `docs/notes/archive/outline_v0.1_original.md`：完整旧大纲，只追溯。
6. `docs/archive/`：开题、中期、旧稿，历史材料。
7. `legacy` 结果：未复核前不得写成正文结论。

`docs/notes/TODO.md` 只负责论文写作、图、表、引用，不承担全局实验调度。

出现冲突时，按上述顺序裁决；仍不明确就停下来问，不要自行编造统一口径。

## Hard rules

1. 不写“通用光谱恢复”“1 nm 真实分辨率”等超出证据的结论。
2. 不把平台搭建、SVD、现成模型组合称为方法创新。
3. 不把厂家归一化相对曲线当绝对响应。
4. 相对谱、绝对 SPD、色度参数分开评价。
5. 训练/验证/测试按物理光源或灯组隔离；PCA、通道选择、归一化、超参只由训练/验证数据产生。
6. 三组 `rel` 若协议或单位不同，分别报告，不横比。
7. `rms(log)` 必须注明计算区间与剔除标准。
8. 区分光谱网格间隔与可分辨双峰间距。
9. 未完成的方法不能写成成果。
10. 旧结果只能标 `legacy`，不能当 `current`。
11. 所有实验数据重新采集；旧数据不进入新训练/验证/测试/标定。
12. C0 未冻结、G0 未通过，不启动 E1；HPCS-320 状态未确认前不承诺绝对 SPD/Lux。

## Path rules

- 正文只写在 `docs/manuscript/`。不要另建第二份 manuscript。
- 研究笔记、决策、迁移记录写在 `docs/notes/`。
- 历史材料放 `docs/archive/`，不要混入正文。
- 可运行代码放 `src/`；旧染料管线放 `src/legacy_dye/`，定位为 legacy。
- 新原始数据放 `D:\Data\Final_Research\raw`，通过 `data/raw` junction 访问；不链接 Graduation。
- 小派生数据放 `data/processed/`；旧数据只登记在 `docs/data/LEGACY_DATA.md`。
- 最终导出物放 `MainText/`；图表源文件按章节放 `MainText/figures/chXX/`、`MainText/tables/chXX/`。
- 正文数字只来自 `results/metrics.json` 或已登记的表。
- 图、表、实验使用稳定 ID，例如 `FIG-3-9`、`TAB-4-2`、`P0-01`。

## Data policy

- 旧数据不链接、不迁移；只登记在 `docs/data/LEGACY_DATA.md`。
- 不迁 5.15 GB `More_iterator/xgboost_results` 权重。
- 不迁未确认的 TCS3448 原始标定数据。
- TCS3448 默认只保留：固件/驱动/工具、`result/*_summary.csv`、datasheet、`AGENTS.md`、`TODO.md`。
- 每个新采集资产登记到 `data/manifest.csv`；每个 run 写 `checksums.sha256`。
- QC 与 hash 规则见 `docs/notes/experiments/C0_DATA_PROTOCOL.md`。
- 缺失资产写 `missing`，不要用推测数据填。

## Code rules

- TCS3448 子项目使用 PlatformIO；每个 env 只编译一个 `src/*.cpp`，见 `platformio.ini`。
- 活动驱动在 `lib/TCS3448/`，`docs/TCS3448/` 或 datasheet 只读。
- 不要删除 `calculateCCTLux()` 里的项目标定仿射变换和有效性守护，除非有新的标定证据并记录决策。
- 新脚本放 `src/` 对应子目录，不要散落在仓库根目录。
- 修改代码后运行能运行的最小验证，并在 `docs/notes/VERIFY.md` 记录命令与结果。

## Git and privacy

- 未经明确要求，不 commit、不 push、不建 PR。
- 不提交 `.venv/`、`__pycache__/`、模型权重、原始大数据、压缩包。
- 不把学号、身份证号、密钥、密码写进仓库；个人信息只引用开题报告。
- 不修改 `D:\Code\Graduation`、`D:\Code\TCS3448` 中的原文件；迁移只读源文件。

## Current phase

C0 数据与评价约定冻结中。下一步：确认 HPCS-320/单色仪/功率计状态，冻结 C0，完成 G0 dry-run。C0/G0 未通过，不启动 E1，也不搭采集软件。

## Communication

- 与用户用中文。
- 先给结论，再给证据路径。
- 不确定就标注“待核”，不要猜。
- 计划变更时更新 `G_TODO.md`、`docs/notes/experiments/EXPERIMENT_PLAN.md` 与 `MIGRATION.md`。
- 论文写作任务放 `docs/notes/TODO.md`，不要塞回全局 TODO。

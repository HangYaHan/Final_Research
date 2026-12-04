# G_TODO — 全局总领 TODO

最后更新：2026-11-10
定位：全局工作流、里程碑与跨项目杂项。
- 论文写作执行：`docs/notes/TODO.md`
- 实验计划：`docs/notes/experiments/EXPERIMENT_PLAN.md`
- 数据约定：`docs/notes/experiments/C0_DATA_PROTOCOL.md`
- 迁移台账：`docs/notes/MIGRATION.md`
- 项目上下文：`docs/notes/PROJECT_CONTEXT.md`

状态：`[ ]` 未开始｜`[~]` 进行中｜`[x]` 完成｜`[?]` 待确认｜`[!]` 阻塞｜`[-]` 不做

## 0. 当前阶段

- [~] 2026-12-02 重建优先项：单盏白光 LED 直照下对未见型号的 400–780 nm 相对谱重建。先执行独立验证与补采协议，A/B/C 与 8 个外场场景用于诊断。详见 [P2-01 验证方案](docs/notes/experiments/20261202_WHITE_LED_VALIDATION.md)。

- [~] 2026-11-27 重构优先项：可见光相对谱包络的户外外推。已完成 R3 正向与反演探索诊断，下一步补齐 G0/曝光重复性和 R3 宽带交叉验证，再按场景锁定新测试。见 `rebuild/ambient_envelope.md`。

- [x] C0 数据与评价约定：已冻结 v1.0
- [~] G0 10 条 dry-run 全链路可追溯（dry-run 完成；严格 C0 `conditional`）
  - TCS3448 串口调试已完成：COM4、传感器 ID OK、30 帧采集成功。
  - 已支持 T/g 命令；遮光 3 T × 3 g 暗场已采，每组 30 帧。
  - 暗场汇总：`src/G0/processed/dark_summary*.csv`；受光验证通过，`light_summary.csv`。
  - `storage_scan` 脱机存储版已上传，`I/S/V/EXPORT/CLEAR` 自测通过。
  - Page A 过曝 `OVR`、Page B `FILES`、K1 样本详情已写；待用户确认 OLED 按键。
  - 2026-11-02 数据已归档到 `src/G0/raw/20261102_G0_pairing/`；S00001 为试采，S00002 HPCS 全零，排除；S00003–S00012 为 10 条有效配对。
  - HPCS 10 个完全重复文件已删除；配对表：`src/G0/processed/20261102_pairing.csv`。
  - 标签：#2/#3 ENV，#4 L1 MAX，#5 L2 MAX，#6 L2 MAX diff gain/time，#7 L3 RANDOM，#8 L3 MAX，#9 L1+L2 MAX，#10 L2+L3 MAX，#11 L1+L3 MAX，#12 L1+L2+L3 MAX。
  - [x] G0 审计输出：`src/G0/processed/20261102_g0_audit/`；含 meta/samples/qc、缺失清单、split units、sanity、G0 验收表。
  - [x] 指标代码与单测：`src/G0/scripts/metrics.py`、`src/G0/tests/test_metrics.py`；9 项通过。
  - [x] Preliminary：`preliminary*.csv`、`preliminary_summary.md`；仅探索，不作结论。
  - [~] 严格 C0 验收：`conditional`；暗场为 10/29 近似、几何无照片、无逐样本墙钟；不得写成 G0 完全通过。
  - 下一步：E1 前补精确暗场/几何记录或确认接受偏差；G0 严格通过前不启动 E1。
- [~] E1 线性、曝光、增益、噪声
  - [x] Legacy 预分析：旧 09-18 TCS3448 扫描 + 新功率表重算响应；输出 `src/E1/processed/legacy_tcs3448_20260918/`，不是当前 A。
  - [x] S00013–S00021 已归档到 `src/E1/raw/20261102_TCS3448_S00013-S00021/`；gain 预检输出 `src/E1/processed/20261102_gain_linearity_S00013-S00021/`。
  - [~] Gain 预检：x1–x16 响应形状稳定；x32/x64 形状变化，源漂移/通道增益不一致无法区分，不能判传感器 gain 非线性；按键切档跳变待查。
  - 正式 E1 未开始；T 线性、稳定源 gain 重复和 CFG1/ASTATUS 回读需新采集。
  - [x] E1-TG 采集要求已导出：`docs/notes/experiments/E1_TG_ACQUISITION_REQUIREMENTS.md`、`E1_TG_QUICK_CHECKLIST.md`、`src/E1/settings/E1_TG_BLOCKS.csv`、`src/E1/scripts/e1_capture.py`。
  - [~] 2026-11-02 S1 已采 T block + G1 light/dark：`src/E1/raw/20261102_E1_TG_S1/`；初步 T/gain 线性良好，暗场全零。
  - [ ] G2/G3 需 S2/S3；HPCS 源监视；CFG1/ASTATUS 回读。
- [ ] E2 A 重新标定与正向验证
- [ ] E3 先验维度、AB_k、白化、通道选择
- [~] E4 统一协议下的算法比较
  - [x] Legacy A 插值 381 点四算法冒烟：`src/E4/processed/legacy_interp_381/`；仅探索，不是 current A 或论文结果。
  - [x] 2026-11-04 68 对 TCS/HPCS 已归档到 `src/E4/raw/20261104_E4_pairs_68/`；分析产物在 `src/E4/processed/20261104_E4_pairs_68/`；见 `src/E4/README.md`、`manifest.csv`。
  - [x] 68 对 LOO 四方法：`src/E4/processed/20261104_E4_pairs_68/68pairs_loo/`；MLP 最好；essay 已拆分还原/叠加/指标。
  - [x] 2026-11-10 起弃用 PCA+NN；历史 31/54 结果标 superseded。
  - [x] 68 条 HPCS K 扫描：`unarchived/20261110_E4_K_selection/`；K99.9=8；LOO 表示误差无内部最低点。
  - [!] 68 对缺 `meta.yaml/samples.csv/qc.csv`、光源标签和逐样本墙钟；仅文件顺序配对，不能作物理光源分组验证或正式结论。
  - [!] 2026-11-03 live/latest3 数据已删除；功率表 xlsx 已删除，等待严格重测。
- [ ] E5 分级泛化与整机验证
- [ ] 论文成稿

## 1. 实验与数据主线

- [x] 冻结 C0：单位、metadata、QC、划分、指标。
- [x] 实验原始数据放 `src/<experiment_id>/raw/<YYYYMMDD>_<run_id>/`；`src/**/raw/` 不进 git。
- [x] 旧数据不做索引、不链接、不迁移。
- [ ] 单色仪、功率计、光斑/几何审计。
- [ ] 采集与 QC 流程。
- [x] 建立 `src/E1/raw/`、`processed/`、`manifest.csv` 结构。
- [~] HPCS-320 输出与绝对标定状态
  - 手册、规格摘要与 `EXAMPLE.csv` 已归档到 `src/C0/HPCS320/`。
  - 绝对量按厂家校准与一级照度准确度使用；不是独立溯源。
  - 校准日期、序列号待补；几何用照片 + 备注记录。
- [~] TCS3448 手册与改装
  - v1-01 存 `src/C0/TCS3448/`；v2-00 存 `docs/refs/papers/20_...pdf`。
  - 余弦矫正器参数 `unknown`；旧 A 不作本机响应，E2 必须重标。
- 详细实验步骤见 `docs/notes/experiments/EXPERIMENT_PLAN.md`。

## 2. 文献与知识库

- [x] 归档已下载 PDF
  - `unarchived/` 19 篇（01–18、20）移到 `docs/refs/papers/`；`metadata.csv` 路径全部可解析。
- [ ] 核对所有文章 PDF 版本
  - 对齐 `docs/refs/metadata.csv` 的 `access_status`、`pdf_path`、`verified`。
  - 缺 PDF 标 `TODO`；付费标准只留元数据。
- [x] 建立 PDF→Markdown 管线
  - MarkItDown 逐页转换，保留页码；文本型 PDF，不做 OCR。
  - 输出 `docs/refs/text/`；手册输出到 `src/C0/<device>/`。
- [x] 建立本地文献库
  - SQLite FTS5，CLI 检索，返回 ID 与页码。
  - 脚本：`src/refs/extract.py`、`build_index.py`、`search.py`、`check.py`。
- [ ] 后续新文献按 `docs/refs/README.md` 流程维护。
- [~] 合并 R01–R13 与现有 01–20
  - 保留旧编号；新增从 21 开始。
  - 已建 `docs/refs/technical_crosswalk.csv`；`metadata.csv` 待更新。
- [ ] 补充论文（对象待确认：正文/小论文/参考文献）。

## 3. 器件、仪器与资料

- [x] TCS3448 手册
  - `docs/refs/papers/20_ams_osram_tcs3448_datasheet.pdf`：v2-00，2026-06-03。
  - `src/C0/TCS3448/TCS3448_DS001121_1-01.pdf`：v1-01，2025-02-06，作版本对照。
- [x] 补充 HPCS-320 资料与参数
  - 手册、规格摘要、`EXAMPLE.csv` 已归档到 `src/C0/HPCS320/`。
- [ ] 补充单色仪、功率计资料与参数。
- [ ] 核对口径：30/32 路 LED、13/14 通道、9/31 染料单元、8000/4000 样本。

## 4. 代码与数据基础设施

- [x] 新采集数据目录规范（见 C0）。
- [x] metadata schema、QC 字段（C0 v1.0 已冻结）。
- [ ] 采集软件方案：G0 先做最小串口读取，不做完整软件。
- [ ] 迁移 TCS3448 代码与染料 legacy 代码。
- [ ] 建立 `results/metrics.json` 与图表生成流程。
- [ ] 维护 `src/<experiment_id>/manifest.csv`。

## 5. 论文写作与提交

- [ ] 章节写作：见 `docs/notes/TODO.md`。
- [ ] 图表、指标、引用一致性检查。
- [ ] 学校模板、格式、查重、提交。
- [ ] 答辩材料与 talk。

## 6. 暂不做

- [-] 旧数据不并入新实验。
- [-] C0/G0 前不搭完整采集软件。
- [-] 暂不纳入 Fuck_Compile、Spectrum_ML_44。

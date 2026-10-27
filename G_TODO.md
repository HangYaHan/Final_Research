# G_TODO — 全局总领 TODO

最后更新：2026-10-27
定位：全局工作流、里程碑与跨项目杂项。
- 论文写作执行：`docs/notes/TODO.md`
- 实验计划：`docs/notes/experiments/EXPERIMENT_PLAN.md`
- 数据约定：`docs/notes/experiments/C0_DATA_PROTOCOL.md`
- 迁移台账：`docs/notes/MIGRATION.md`
- 项目上下文：`docs/notes/PROJECT_CONTEXT.md`

状态：`[ ]` 未开始｜`[~]` 进行中｜`[x]` 完成｜`[?]` 待确认｜`[!]` 阻塞｜`[-]` 不做

## 0. 当前阶段

- [~] C0 数据与评价约定
- [ ] G0 10 条 dry-run 全链路可追溯
- [ ] E1 线性、曝光、增益、噪声
- [ ] E2 A 重新标定与正向验证
- [ ] E3 先验维度、AB_k、白化、通道选择
- [ ] E4 统一协议下的算法比较
- [ ] E5 分级泛化与整机验证
- [ ] 论文成稿

## 1. 实验与数据主线

- [~] 冻结 C0：单位、metadata、QC、hash、划分、指标。
- [x] 建立新数据根目录 `D:\Data\Final_Research\raw`。
- [x] 建 `data/raw` junction，不链接 Graduation。
- [x] 旧数据只做 legacy 索引，不迁移、不引用。
- [ ] 单色仪、功率计、光斑/几何审计。
- [ ] 采集与 QC 流程。
- [?] HPCS-320 输出与绝对标定状态
  - 确认导出纵坐标单位、是否绝对辐照度标定、校准日期、波长范围/间隔、测量几何。
  - 阻塞 C0/G0；确认前 `absolute_spd_allowed=false`、`lux_allowed=false`。
- 详细实验步骤见 `docs/notes/experiments/EXPERIMENT_PLAN.md`。

## 2. 文献与知识库

- [ ] 更新所有文章 PDF 版本
  - 对齐 `docs/refs/metadata.csv` 的 `access_status`、`pdf_path`、`verified`。
  - 缺 PDF 标 `TODO`；付费标准只留元数据。
- [ ] 寻找 PDF 转文本工具
  - 候选：PyMuPDF、pdftotext、marker；只处理开放或已授权文献。
  - 完成标准：选型理由、命令、输出目录、失败样例。
- [ ] 考虑搭建知识库
  - 先明确用途：阅读卡片、全文检索、引用管理。
  - 优先评估 Zotero + Better BibTeX；暂不自建 RAG/向量库。
- [~] 合并 R01–R13 与现有 01–20
  - 保留旧编号；新增从 21 开始。
  - 已建 `docs/refs/technical_crosswalk.csv`；`metadata.csv` 待更新。
- [ ] 补充论文（对象待确认：正文/小论文/参考文献）。

## 3. 器件、仪器与资料

- [ ] 补充 TCS3448 手册
  - 核对 DS001121 修订号、发布日期、SHA256。
  - 存放 `docs/datasheets/`，同步 `docs/refs/metadata.csv`。
- [ ] 补充单色仪、功率计、HPCS-320 的资料与参数。
- [ ] 核对口径：30/32 路 LED、13/14 通道、9/31 染料单元、8000/4000 样本。

## 4. 代码与数据基础设施

- [x] 新采集数据目录规范（见 C0）。
- [~] metadata schema、QC 字段、SHA-256 清单（C0 草案已写，待冻结）。
- [ ] 采集软件方案（暂缓，C0/G0 后再定）。
- [ ] 迁移 TCS3448 代码与染料 legacy 代码。
- [ ] 建立 `results/metrics.json` 与图表生成流程。
- [ ] 维护 `data/manifest.csv`。

## 5. 论文写作与提交

- [ ] 章节写作：见 `docs/notes/TODO.md`。
- [ ] 图表、指标、引用一致性检查。
- [ ] 学校模板、格式、查重、提交。
- [ ] 答辩材料与 talk。

## 6. 暂不做

- [-] 旧数据不并入新实验。
- [-] C0/G0 前不搭采集软件。
- [-] 暂不纳入 Fuck_Compile、Spectrum_ML_44。

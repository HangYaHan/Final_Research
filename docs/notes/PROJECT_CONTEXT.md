# 项目上下文

最后更新：2026-10-28
状态：C0 v1.0 已冻结；G0 2026-11-02 数据已归档并完成审计，严格 C0 状态为 `conditional`。

## 文档定位

本文件是论文工作的唯一上下文入口，回答：

1. 这篇论文要解决什么问题；
2. 已经有哪些系统、数据、代码；
3. 哪些结论可信，哪些只能算历史材料；
4. 当前缺口和待定决策是什么；
5. 写作时必须遵守哪些边界。

事实来源优先级：

1. `docs/manuscript/`：当前正文大纲与章节需求，最高优先级。
2. `G_TODO.md`：全局总领 TODO。
3. `docs/notes/experiments/EXPERIMENT_PLAN.md`、`C0_DATA_PROTOCOL.md`：当前实验与数据约定。
4. `docs/notes/TODO.md`：论文写作执行。
5. `docs/notes/scope.md`、`docs/notes/decisions.md`：范围与待定决策。
6. `docs/notes/archive/outline_v0.1_original.md`：完整旧大纲，仅用于追溯。
7. `docs/archive/`：开题、中期、旧稿，历史材料。
8. `TCS3448/`、`Graduation/` 中的旧结果：一律 legacy，不得写成正文结论。

## 1. 基本信息

- 学校/学院：华中科技大学 集成电路学院。
- 学位：硕士研究生，2024 级；学号与姓名见开题报告，不在仓库内重复记录。
- 导师：张道礼。
- 开题题目：《基于有机染料滤光阵列的色温传感光谱仪》。
- 中期调整后方向：《基于低成本光谱编码器件的计算光谱仪构建与光谱重建研究》。
- 当前论文工作区：`D:\Code\Final_Research`。
- 正文源：`docs/manuscript/`，Markdown 维护。
- 新原始数据根目录：`src/<experiment_id>/raw/<YYYYMMDD>_<run_id>/`；`src/**/raw/` 不进 git。
- 旧资料库：`D:\Code\Graduation`、`D:\Code\TCS3448`，只读参考；旧数据不链接、不并入新实验。
- 当前实验计划：C0（数据与评价约定）→ G0 → E1 → G1 → E2 → G2 → E3 → E4 → E5。
- 所有实验数据重新采集；旧数据只作 legacy。

## 2. 论文定位

论文不是单纯做一个“便宜光谱仪”，也不是以某个神经网络结构为核心创新。当前定位是：

> 在低成本、低通道数、响应非理想的可见光光谱编码系统中，建立传感器观测与入射光谱之间的稳定映射，并评估不同编码硬件、不同光谱分布和不同标定误差下的重建能力。

落笔顺序：

1. 真实系统与数据；
2. 可靠标定与正向一致性；
3. 有效测量维度、标定失配、先验分布分析；
4. 有针对性的重建方法；
5. 跨光源测试与系统级光色参数验证。

当前六章结构：

1. 绪论；
2. 计算光谱测量模型与评价理论；
3. 实验系统构建、数据集与响应矩阵标定；
4. 有效编码维度与标定失配对重建性能的影响；
5. 光谱重建方法探索与针对性优化；
6. 系统性能验证与总结展望。

## 3. 三套实验系统

### 3.1 可编程随机光谱生成平台

作用：为训练、标定和评估提供可控、可重复、带 ground truth 的混合光谱。

组成：

- 积分球混光腔体；
- 多路 LED 灯组，独立控制强度；
- 定制控制电路与串口通信；
- 上位机软件：随机强度、单通道调节、批量采集、配置保存；
- 参考光谱仪 HPCS-320，记录真实 SPD。

报告中称已积累约 8000 组样本，采集效率约 1–2 秒/组。仓库可见数据与“8000 组”的关系需要重新核对，不能直接把文件数当独立光源数。

待核口径：

- 中期报告写“32 路 LED”；
- `LightsDebugger` 与 `Fuck_Compile` 的串口协议写“30 路 LED，DA AD + 30 字节”；
- 需要确认“32 个插槽/灯位”和“30 个可控通道”的实际关系。

### 3.2 有机染料调制灰度相机

作用：验证低成本、可 CMOS 集成的光谱编码路线。

已知工作：

- 筛选 30 余种有机染料；
- 以 DMSO 为溶剂、PVP 为成膜剂；
- 接触式打印在 CMOS 芯片上；
- 接入积分球平台，采集相机灰度响应与参考光谱的配对数据；
- 训练 ResNet、XGBoost 等重建模型。

已知问题：

- 通道响应重叠度高；
- 染料薄膜长期稳定性未验证；
- 缺乏可靠的逐通道响应矩阵；
- 训练集内表现好，真实室内照明泛化差。

当前定位：对照/前期探索，不预设独立章节。是否进入第四章“不同编码体系对照”，由 D-04 决定。

待核口径：

- 旧论文稿写“9 个滤光单元”；
- `pure_mixed/RESULT_bg_more/pics.csv` 为 31 个 ROI 特征；
- 中期报告写“数十个”。
- 需要确认最终有效单元数、ROI 定义和是否有响应矩阵。

### 3.3 TCS3448 多通道光谱传感器

作用：当前主系统，强调商用器件、可复现采集、逐波长标定和系统级光色输出。

硬件与固件：

- ESP32-S3-DevKitC-1；
- ams-OSRAM TCS3448，I2C 地址 `0x59`；
- 0.96 寸 OLED，6 按键；
- PlatformIO + Arduino；
- 多环境构建，每个 env 只编译一个 `src/*.cpp`；
- 13 级 AGC、闪烁检测、CCT/Lux/xy 输出。

通道口径：

- 官方称 14-channel：11 spectral + clear + IR + flicker；
- 当前重建矩阵 `A` 为 13×261；
- 论文必须写清哪些通道用于重建、哪些仅辅助，不能把 flicker 当独立光谱通道。

标定与验证：

- 单色仪扫描 380–900 nm，step 2 nm，得到 261 点；
- 绝对响应 `A`：13×261；
- 6 组标准色温光源，各 5 次重复；
- 公开 LSPDD 室内光谱用于合成训练；
- 旧结果：direct `rel≈0.11`、PCA、synth `≈2.3`，协议不同，不能横比。

当前仓库状态：

- 代码、固件、工具、datasheet 在 `TCS3448/`；
- 原始数据目录 `data/` 不存在；
- `MONO.CSV`、`absolute_response.csv`、`SIX/`、`standard/`、power 表均未随仓库保留；
- `result/` 只有派生 CSV 与 summary。

## 4. 数据与代码资产

### 4.1 Graduation（legacy，不链接）

- 总数据约 8.31 GB。
- `data/raw/group2_white/`：约 2.04 GB，14,000 个文件，`g1`/`g2` 各 4,000 组图片与光谱。
- `data/raw/group3_mixed/`：约 1.14 GB，4,000 组混合样本，图片 + cleaned 光谱 + ROI 文件。
- `data/pure_mixed/RESULT_bg_more/`：约 5.14 GB，主要是 `More_iterator/xgboost_results` 的 checkpoint 和图片。
- `src/`：PyQt5 数据管理 GUI、ROI/配对/清洗、XGBoost 训练与推理。
- `doc/`、`proposal/`、`Midterm/`：开题、中期、旧稿、旧大纲、数学说明。
- `unarchived/`：旧 PDF、7z、早期代码，体积大，默认不迁。

### 4.2 TCS3448（代码可用，旧数据 legacy）

- `src/`：`main`、`collect_train`、`mono_scan`、测试程序。
- `lib/`：TCS3448 驱动、OLED、按键、datasheet。
- `tools/`：单色仪功率处理、绝对响应、诊断、PCA、direct/synth 重建、绘图。
- `result/`：6 组 direct/PCA/synth 曲线与 summary。
- `TODO.md`、`AGENTS.md`：当前状态与关键坑。

### 4.3 Final_Research

- `docs/manuscript/`：六章需求稿，当前正文源。
- `docs/refs/`：20 条文献元数据、BibTeX、阅读队列、CIE 1931 数据、技术索引 R01–R13、`text/` 全文 Markdown 与本地 FTS5 索引。
- `docs/notes/experiments/`：`EXPERIMENT_PLAN.md`、`C0_DATA_PROTOCOL.md`。
- `docs/notes/theory/`：`measurement_to_pca_svd.md`，理论讲义。
- `docs/notes/`：本文件、迁移台账、论文写作 TODO。
- `src/teaching/`：`toy_spectrometer.py`，教学/单元测试。
- `src/G0/raw/20261102_G0_pairing/`：2026-11-02 G0 数据；12 条 TCS（S00001 试采）、11 个唯一 HPCS。
- `src/G0/processed/20261102_pairing.csv`：S00002–S00012 与 HPCS 的配对表。
- `src/G0/processed/20261102_HPCS_duplicates.csv`：已删除的 10 个 HPCS 完全重复文件记录。
- `MainText/`、`src/tcs3448/`、`src/legacy_dye/`、`talks/`：待填充或待迁移。
- `src/<experiment_id>/raw/`：实验原始数据；采集后按文本约定视为只读，不进 git。

## 5. 已知技术问题

按证据强度分层，正文不能混写。

### 5.1 TCS3448 标定

- `A` 与真实读数失配：`rms(log ratio)=0.44`，平均约 1.36×。
- 逐通道偏差：F1 低 2.82×、NIR 低 1.69×、FZ 高 1.60×、F8 低 1.43×、F5 低 1.29×；宽带通道接近 1.0。
- 剔除坏通道后 `rms` 降到 0.206，约 1.15×，视为标定残余地板。
- 波长平移 ±6 nm 无效，暂不支持“波长错位”解释。
- 短波 P(λ) 不可信：380 nm 可信度 0.036，390 nm 0.118，400 nm 0.240，410 nm 0.405；单色仪设 380 nm 时主峰实际在 664 nm，存在散射/漏光。
- 失配根因未定：可能是 P(λ) 形状/几何、传感器非线性、带外响应不可移植。

### 5.2 TCS3448 重建

- 场景约束：可见光重建可剔除 NIR；室内照明 SPD 低维，PCA k=2–4 可能足够。
- 干净通道候选：`[F2,F3,F4,FY,FXL,F6,F7,VIS]`，去掉 `F1/FZ/F5/F8/NIR` 是旧方案，需重新验证。
- 旧结果只能作线索，不能直接写进正文。

### 5.3 染料路线

- 训练集内重建良好，真实照明泛化差。
- 缺少同光源、响应矩阵、重复测量、SNR、时间稳定性，难以做严格可比实验。
- 若不能形成可比数据，按 D-04 弱化或放附录。

### 5.4 平台与数据

- “8000 组”不是 8000 个独立测试光源。
- 同一 LED 组合的重复采集、饱和样本、失败样本、随机种子需要统计。
- 训练/验证/测试必须按物理光源或灯组隔离，不能只随机拆分。
- PCA 基、通道选择、归一化系数、超参只能由训练/验证数据产生。

## 6. 口径冲突清单

| 项 | 说法 A | 说法 B | 处理 |
|---|---|---|---|
| LED 数量 | 32 路/插槽（中期、README） | 30 路可控（LightsDebugger、Fuck_Compile） | C0/E1 前核对硬件与协议后定稿 |
| TCS3448 通道 | 官方 14-channel | 重建矩阵 13 维 | 正文写清 13 个重建通道与辅助通道 |
| 染料单元 | 旧稿 9 个 | 数据 31 个 ROI | 核对最终阵列与 ROI 定义 |
| 数据规模 | 中期约 8000 组 | `group3_mixed` 4000 组配对 | 分别写采集文件数、独立光源数、可用样本数 |
| 旧重建指标 | direct ≈0.11 | PCA/synth 不同协议 | 不跨协议横比，标注协议与单位 |

## 7. 缺失资产与未决状态

1. **HPCS-320 厂家校准**：手册与样例已归档到 `src/C0/HPCS320/`；型号、系统版本、波长范围/间隔、FWHM、波长/照度准确度已记录。绝对量按厂家校准与一级照度准确度使用，未独立溯源；序列号、校准日期、几何待补。
2. **单色仪/功率计参数待确认**：实际带宽、杂散、order-sorting、波长校准、光斑几何。
3. G0 2026-11-02 数据已归档到 `src/G0/raw/20261102_G0_pairing/`；12 条 TCS 中 S00001 为试采，S00002 HPCS 全零排除，S00003–S00012 为 10 条有效对。审计输出在 `src/G0/processed/20261102_g0_audit/`；严格 C0 为 `conditional`，缺口为暗场近似、几何无照片、无逐样本墙钟。
4. TCS3448 旧原始标定数据：`MONO.CSV`、`absolute_response.csv`、`A`、`SIX/`、`standard/`、power 表均不迁；旧结果只作 legacy。
5. 文献 PDF：`docs/refs/metadata.csv` 记录已下载，但 `papers/` 不存在；技术索引 R02–R13 多为 `TODO`。
6. 学校最终论文模板：Word/LaTeX 模板未找到。
7. 32/30 路 LED 的最终硬件清单与控制协议说明。
8. 染料阵列的最终版图、响应矩阵、稳定性记录。
9. 最终图表生成脚本与 `results/metrics.json`。

## 8. 已定决策

| ID | 决策 | 状态 |
|---|---|---|
| M-01 | 正文以 `docs/manuscript/` 六章大纲为准 | 已定 |
| M-02 | 所有数据重新采集；实验原始数据放 `src/<experiment_id>/raw`，不链接 Graduation | 已定 |
| M-03 | 旧数据、旧结果只作 legacy，不进入新训练/验证/测试/标定 | 已定 |
| M-04 | 正文用 Markdown 维护，`MainText/` 只放导出物 | 已定 |
| M-05 | Fuck_Compile、Spectrum_ML_44 暂不纳入，先记 TODO | 已定 |
| M-06 | E0 取消，拆为 C0 数据与评价约定；C0 冻结后才启动 E1 | 已定 |
| M-07 | `G_TODO.md` 为全局总领 TODO；`docs/notes/TODO.md` 只负责论文写作 | 已定 |
| M-08 | 旧数据不建 junction，不进入仓库 | 已定 |

## 9. 开放决策

以下决策沿用 `docs/notes/decisions.md`（原 `Graduation/final/notes/decisions.md`），需有证据后回写结论、日期和影响章节。

- **D-01 第四章中心变量**：以 `AB_k` 有效测量维度为中心，还是以正向模型失配为中心，或两者并重。
- **D-02 第五章主方法**：物理约束后处理、先验/失配补偿，或基线足够、转为比较/负结果。
- **D-03 第六章 Lux 验证**：是否具备绝对光谱/照度参考、余弦响应和独立测试条件。当前 HPCS-320 按厂家校准使用，未独立溯源；`lux_allowed=true` 但必须记录几何。
- **D-04 染料路线**：非主体、对照研究、独立章节三选一；先做数据可用性审查。
- **D-05 操作性定义**：“可见光”“通用”“分辨率”“微型”的论文内定义。
- **D-06 染料专题进入位置**：与 D-04 联动，不能形成严格可比实验则不放主线。

## 10. 写作规则

1. 不预设“通用光谱恢复”或“1 nm 真实分辨率”。
2. 不把平台搭建、SVD、现成模型组合本身称为方法创新。
3. 不把厂家归一化相对曲线直接当绝对响应。
4. 相对谱与绝对 SPD 分开评价；谱形、测光、色度不混成一个指标。
5. 训练/验证/测试严格隔离；PCA、通道选择、归一化、超参只由训练/验证数据产生。
6. 图、表、实验用稳定 ID；正文只引用 ID；数字只来自 `results/metrics.json` 或已登记的表。
7. 三组 `rel` 若协议/单位不同，分别报告，不横比。
8. `rms(log)` 必须注明计算区间与剔除标准。
9. 区分光谱网格间隔与可分辨的双峰间距。
10. 未完成的方法不能写成成果。
11. 旧结果未复核前只写“历史观察”，不写“本文结论”。
12. 正文中的定量主张必须能追到图、表或指标文件。

## 11. 当前阶段

阶段：C0 v1.0 已冻结；G0 严格 C0 为 `conditional`；E1-TG 预采集进行中，S1 的 T/G1 已采；E4 68 对配对数据已归档但仅探索。

已完成：

- 阶段 0：上下文、迁移台账、全局/写作 TODO、README/AGENTS/.gitignore；
- `unarchived/` 四份材料已规范化并归档；
- 建立 `EXPERIMENT_PLAN.md`（E0 → C0，重采版）；
- 建立并冻结 `C0_DATA_PROTOCOL.md` v1.0；
- 实验原始数据改为 `src/<experiment_id>/raw`；`src/**/raw/` 不进 git；
- 迁入 `scope.md`、`decisions.md`、旧大纲；开题、中期、旧稿已删除；旧数据索引已移除；
- HPCS-320 手册、规格摘要与 `EXAMPLE.csv` 已归档到 `src/C0/HPCS320/`；
- TCS3448 datasheet v1-01 已归档到 `src/C0/TCS3448/`，余弦矫正器参数记 `unknown`；
- 建立 MarkItDown 逐页转换与 SQLite FTS5 文献库（`docs/refs/text/`、`index.sqlite`）；
- G0 2026-11-02 数据已归档；HPCS 10 个完全重复文件已删除；配对表已建（1 trial + 1 excluded + 10 paired）；审计、指标单测与 preliminary 已生成。
- 用 2026-09-18 旧 TCS3448 单色扫描 + 新 200W 钨灯功率表完成 legacy 响应重算；输出 `src/E1/processed/legacy_tcs3448_20260918/`，不是当前 A。
- S00013–S00021 已归档到 `src/E1/raw/20261102_TCS3448_S00013-S00021/`；gain 预检见 `src/E1/processed/20261102_gain_linearity_S00013-S00021/`。x1–x16 响应形状稳定；x32/x64 形状变化，源漂移/通道增益不一致无法区分，不能判传感器 gain 非线性。
- 2026-11-04 68 对 TCS3448/HPCS 配对数据已归档到 `src/E4/raw/20261104_E4_pairs_68/`，分析在 `src/E4/processed/20261104_E4_pairs_68/`；缺 meta/samples/qc、光源标签和逐样本墙钟，仅文件顺序配对，只能标探索。
- 2026-11-03 `live_spectrum`/`latest3` 已删除；旧功率表 xlsx 已删除，等待严格重测。
- E1-TG 采集要求已导出：`docs/notes/experiments/E1_TG_ACQUISITION_REQUIREMENTS.md`、`E1_TG_QUICK_CHECKLIST.md`、`src/E1/settings/E1_TG_BLOCKS.csv`、`src/E1/scripts/e1_capture.py`。
- 2026-11-02 S1 已采 T block + G1 light/dark：`src/E1/raw/20261102_E1_TG_S1/`；初步 T/gain 线性良好，暗场全零；G2/G3 未完成。

未完成：

- HPCS-320 序列号、校准日期、测量几何确认；
- 单色仪/功率计参数确认；功率数据需严格重测（旧 xlsx 已删除）；
- G0 严格 C0 收尾：精确暗场、几何记录、逐样本时间或确认接受偏差；
- E4 68 对补 metadata/光源标签后才能做分组验证；
- E1 G2/G3、HPCS 源监视、CFG1/ASTATUS 回读；E2–E5；
- 代码迁移、写作工作流、最终导出。

## 12. 参考来源

- `D:\Code\Final_Research\docs\manuscript\ch01_intro.md` 至 `ch06_validation.md`
- `D:\Code\Final_Research\docs\notes\scope.md`
- `D:\Code\Final_Research\docs\notes\decisions.md`
- `D:\Code\Final_Research\docs\notes\archive\outline_v0.1_original.md`
- `D:\Code\Graduation\proposal\report.md`
- `D:\Code\Graduation\Midterm\report_outline.md`
- `D:\Code\Graduation\doc\毕业论文初稿-建议.md`
- `D:\Code\TCS3448\AGENTS.md`
- `D:\Code\TCS3448\TODO.md`
- `D:\Code\Final_Research\docs\refs\metadata.csv`
- `D:\Code\Final_Research\docs\notes\experiments\EXPERIMENT_PLAN.md`
- `D:\Code\Final_Research\docs\notes\experiments\C0_DATA_PROTOCOL.md`
- `D:\Code\Final_Research\docs\notes\theory\measurement_to_pca_svd.md`
- `D:\Code\Final_Research\docs\refs\technical_index_2026-10-27.md`
- `D:\Code\Final_Research\docs\archive\import_2026-10-27\`

# 论文写作 TODO

定位：只负责论文写作、图、表、引用与写作检查。
- 全局总领：`G_TODO.md`
- 实验计划：`docs/notes/experiments/EXPERIMENT_PLAN.md`
- 数据约定：`docs/notes/experiments/C0_DATA_PROTOCOL.md`
- 迁移台账：`docs/notes/MIGRATION.md`

状态：`[ ]` 未开始｜`[~]` 进行中｜`[x]` 完成｜`[?]` 待确认

## A. 章节状态

- [ ] 前置：题目、摘要、关键词、目录、符号表。
- [ ] 第一章 绪论：背景、现状、研究问题、章节安排。
- [ ] 第二章 计算光谱测量模型与评价理论。
- [ ] 第三章 实验系统构建、数据集与响应矩阵标定。
- [ ] 第四章 有效编码维度与标定失配对重建性能的影响。
- [ ] 第五章 光谱重建方法探索与针对性优化。
- [ ] 第六章 系统性能验证与总结展望。
- [ ] 参考文献、致谢、附录。

章节需求见 `docs/manuscript/ch01_intro.md` 至 `ch06_validation.md`。

## B. 待补图

输出目录：`MainText/figures/chXX/`。状态默认 `planned`。

| ID | 章节 | 图名 | 类型 | 依赖 | 输出文件 | 状态 |
|---|---|---|---|---|---|---|
| FIG-1-1 | 1.1 | 两类仪器框图 | 示意 | 文献 | `figures/ch01/fig_ch1_01_two_instrument_classes.pdf` | planned |
| FIG-1-2 | 1.3 | 研究路线及章间依赖 | 示意 | 章节结构 | `figures/ch01/fig_ch1_02_research_route.pdf` | planned |
| FIG-2-1 | 2.1 | 传感器正向模型 | 示意 | C0 | `figures/ch02/fig_ch2_01_forward_model.pdf` | planned |
| FIG-2-2 | 2.2 | 光谱子空间示意 | 示意 | E3 | `figures/ch02/fig_ch2_02_spectral_subspace.pdf` | planned |
| FIG-3-1 | 3.1 | 系统总框图 | 示意 | 系统资料 | `figures/ch03/fig_ch3_01_system_architecture.pdf` | planned |
| FIG-3-2 | 3.1 | 实物及两种光路 | 照片/示意 | 系统资料 | `figures/ch03/fig_ch3_02_optical_paths.pdf` | planned |
| FIG-3-3 | 3.2 | 不同 LED 基谱及随机谱 | 实测 | 新数据 | `figures/ch03/fig_ch3_03_led_basis_spectra.pdf` | planned |
| FIG-3-4 | 3.2 | 采集时序 | 示意 | 系统日志 | `figures/ch03/fig_ch3_04_acquisition_timing.pdf` | planned |
| FIG-3-5 | 3.2 | 数据 PCA 分布 | 实测 | E3 | `figures/ch03/fig_ch3_05_dataset_pca.pdf` | planned |
| FIG-3-6 | 3.3 | 电路/光学结构 | 示意 | 系统资料 | `figures/ch03/fig_ch3_06_sensor_structure.pdf` | planned |
| FIG-3-7 | 3.3 | 系统程序流程 | 示意 | 代码 | `figures/ch03/fig_ch3_07_software_flow.pdf` | planned |
| FIG-3-8 | 3.4 | 标定装置 | 示意/照片 | 标定资料 | `figures/ch03/fig_ch3_08_calibration_setup.pdf` | planned |
| FIG-3-9 | 3.4 | 各通道响应 | 实测 | E2 | `figures/ch03/fig_ch3_09_channel_responses.pdf` | planned |
| FIG-3-10 | 3.5 | 测量—预测散点 | 实测 | E2 | `figures/ch03/fig_ch3_10_measured_predicted.pdf` | planned |
| FIG-3-11 | 3.5 | 残差随波长/通道 | 实测 | E2 | `figures/ch03/fig_ch3_11_residuals.pdf` | planned |
| FIG-4-1 | 4.2 | 通道相关热图 | 实测 | E3 | `figures/ch04/fig_ch4_01_channel_correlation.pdf` | planned |
| FIG-4-2 | 4.2 | A/M_k 奇异值 | 实测 | E3 | `figures/ch04/fig_ch4_02_singular_values.pdf` | planned |
| FIG-4-3 | 4.2 | PCA k—表示误差与反演误差 | 实测 | E3 | `figures/ch04/fig_ch4_03_pca_dimension.pdf` | planned |
| FIG-4-4 | 4.3 | 通道数—误差箱线图 | 实测 | E3 | `figures/ch04/fig_ch4_04_channel_ablation.pdf` | planned |
| FIG-4-5 | 4.3 | 所选子集/响应 | 实测 | E3 | `figures/ch04/fig_ch4_05_selected_channels.pdf` | planned |
| FIG-4-6 | 4.4 | 残差热图 | 实测 | E2/E3 | `figures/ch04/fig_ch4_06_residual_heatmap.pdf` | planned |
| FIG-4-7 | 4.4 | 扰动幅度—谱误差 | 实测 | E3 | `figures/ch04/fig_ch4_07_perturbation_sensitivity.pdf` | planned |
| FIG-4-8 | 4.4 | 坏通道前后对比 | 实测 | E2/E3 | `figures/ch04/fig_ch4_08_bad_channel_comparison.pdf` | planned |
| FIG-4-9 | 4.5 | 数据嵌入及典型谱 | 实测 | E3/E5 | `figures/ch04/fig_ch4_09_domain_embedding.pdf` | planned |
| FIG-4-10 | 4.5 | 三协议误差 | 实测 | E4 | `figures/ch04/fig_ch4_10_protocol_errors.pdf` | planned |
| FIG-5-1 | 5.1 | 划分和无泄漏流程 | 示意 | C0/E4 | `figures/ch05/fig_ch5_01_split_protocol.pdf` | planned |
| FIG-5-2 | 5.2 | 基线误差分布 | 实测 | E4 | `figures/ch05/fig_ch5_02_baseline_errors.pdf` | planned |
| FIG-5-3 | 5.3 | 方法 A 流程与约束损失 | 示意 | E4 | `figures/ch05/fig_ch5_03_method_a_flow.pdf` | planned |
| FIG-5-4 | 5.3 | λ 敏感性 | 实测 | E4 | `figures/ch05/fig_ch5_04_lambda_sensitivity.pdf` | planned |
| FIG-5-5 | 5.4 | 误差补偿框图 | 示意 | E4 | `figures/ch05/fig_ch5_05_error_compensation.pdf` | planned |
| FIG-5-6 | 5.5 | 典型谱对照 | 实测 | E4 | `figures/ch05/fig_ch5_06_spectra_comparison.pdf` | planned |
| FIG-5-7 | 5.5 | 分灯组误差 | 实测 | E4/E5 | `figures/ch05/fig_ch5_07_per_lamp_errors.pdf` | planned |
| FIG-6-1 | 6.1 | 样机与软件界面 | 照片/截图 | 系统 | `figures/ch06/fig_ch6_01_prototype_ui.pdf` | planned |
| FIG-6-2 | 6.1 | 测量工作流 | 示意 | 系统 | `figures/ch06/fig_ch6_02_measurement_workflow.pdf` | planned |
| FIG-6-3 | 6.2 | 测试灯谱 | 实测 | E5 | `figures/ch06/fig_ch6_03_test_lamp_spectra.pdf` | planned |
| FIG-6-4 | 6.2 | xy 散点 | 实测 | E5 | `figures/ch06/fig_ch6_04_xy_scatter.pdf` | planned |
| FIG-6-5 | 6.2 | CCT/Lux 误差 | 实测 | E5 | `figures/ch06/fig_ch6_05_cct_lux_errors.pdf` | planned |

## C. 待补表

输出目录：`MainText/tables/chXX/`。状态默认 `planned`。

| ID | 章节 | 表名 | 依赖 | 输出文件 | 状态 |
|---|---|---|---|---|---|
| TAB-1-1 | 1.1 | 应用所需指标 | 文献 | `tables/ch01/tab_ch1_01_application_requirements.csv` | planned |
| TAB-1-2 | 1.2 | 文献对比 | 文献 | `tables/ch01/tab_ch1_02_literature_comparison.csv` | planned |
| TAB-1-3 | 1.4 | 章节—问题—证据映射 | 章节结构 | `tables/ch01/tab_ch1_03_chapter_evidence_map.csv` | planned |
| TAB-2-1 | 2.1 | 符号和量纲 | C0 | `tables/ch02/tab_ch2_01_symbols_units.csv` | planned |
| TAB-2-2 | 2.2 | 误差定义 | C0/E3 | `tables/ch02/tab_ch2_02_error_definitions.csv` | planned |
| TAB-2-3 | 2.3 | 算法输入、先验、优势、计算代价 | E4 | `tables/ch02/tab_ch2_03_algorithm_comparison.csv` | planned |
| TAB-2-4 | 2.4 | 指标定义/单位/使用前提 | C0 | `tables/ch02/tab_ch2_04_metric_definitions.csv` | planned |
| TAB-3-1 | 3.2 | 数据集构成 | C0 | `tables/ch03/tab_ch3_01_dataset_composition.csv` | planned |
| TAB-3-2 | 3.3 | 通道定义与增益档位 | C0/E1 | `tables/ch03/tab_ch3_02_channel_gain.csv` | planned |
| TAB-3-3 | 3.4 | 扫描参数与误差源 | E2 | `tables/ch03/tab_ch3_03_scan_parameters.csv` | planned |
| TAB-3-4 | 3.5 | 数据质量汇总 | C0/E1/E2 | `tables/ch03/tab_ch3_04_data_quality.csv` | planned |
| TAB-4-1 | 4.1 | 假设—自变量—控制量—结果指标 | 章节设计 | `tables/ch04/tab_ch4_01_hypotheses.csv` | planned |
| TAB-4-2 | 4.3 | 全 13 与优化 8 通道对比 | E3 | `tables/ch04/tab_ch4_02_channel_subsets.csv` | planned |
| TAB-4-3 | 4.5 | 失败归因排查 | E3/E5 | `tables/ch04/tab_ch4_03_failure_attribution.csv` | planned |
| TAB-4-4 | 4.6 | 观测—支持证据—拟采取方法 | E3/E4 | `tables/ch04/tab_ch4_04_observation_actions.csv` | planned |
| TAB-5-1 | 5.1 | 对比方法与参数预算 | E4 | `tables/ch05/tab_ch5_01_method_budget.csv` | planned |
| TAB-5-2 | 5.2 | 精度/参数/推理时延 | E4 | `tables/ch05/tab_ch5_02_baseline_performance.csv` | planned |
| TAB-5-3 | 5.4 | 候选收益/风险 | E4 | `tables/ch05/tab_ch5_03_candidate_risk.csv` | planned |
| TAB-5-4 | 5.5 | 消融 | E4 | `tables/ch05/tab_ch5_04_ablation.csv` | planned |
| TAB-5-5 | 5.5 | 鲁棒性 | E4 | `tables/ch05/tab_ch5_05_robustness.csv` | planned |
| TAB-5-6 | 5.6 | 最终方法选择依据 | E4 | `tables/ch05/tab_ch5_06_method_selection.csv` | planned |
| TAB-6-1 | 6.1 | 时间与稳定性 | 系统 | `tables/ch06/tab_ch6_01_timing_stability.csv` | planned |
| TAB-6-2 | 6.2 | 分光源性能 | E5 | `tables/ch06/tab_ch6_02_per_source_performance.csv` | planned |
| TAB-6-3 | 6.3 | 目标—完成证据—局限 | 第三—五章 | `tables/ch06/tab_ch6_03_objective_evidence.csv` | planned |

## D. 引用与文献

- [ ] 合并 R01–R13 与现有 01–20，更新 `metadata.csv`。
- [ ] 核对 `technical_crosswalk.csv` 与 `metadata.csv` 一致。
- [x] 归档已下载 PDF 到 `docs/refs/papers/`（19 篇，2026-10-28）；未取得标 `TODO`。
- [x] 建立 MarkItDown 逐页转换与 SQLite FTS5 文献库。
- [ ] 后续新文献按 `docs/refs/README.md` 流程维护。
- [ ] 按 GB/T 7714 核对作者、卷期页、DOI。
- [ ] 正文引用与 `references.bib` 一致。
- [ ] 厂家资料只作器件事实来源。
- [ ] CIE 标准只引元数据，不提交受限全文。

## E. 写作检查

- [ ] 每个定量主张能追到图、表或 `results/metrics.json`。
- [ ] 每章“判定边界”没有被写成普适结论。
- [ ] 图号、表号、章节引用一致。
- [ ] 三组 `rel` 没有在协议/单位不同的情况下直接比较。
- [ ] `rms(log)` 注明计算区间与剔除标准。
- [ ] 相对谱与绝对 SPD 分开写。
- [ ] 不把网格间隔写成真实分辨率。
- [ ] 旧结果只写“历史观察”，不写“本文结论”。

## F. 口径与待确认

- [ ] LED 数量：30 还是 32。
- [ ] TCS3448：13 维还是 14 维；哪些通道用于重建。
- [ ] 染料单元：9 个还是 31 个 ROI。
- [ ] 数据规模：8000 组还是 4000 组配对；如何定义独立光源。
- [ ] HPCS-320 是否绝对标定；决定 Lux/绝对 SPD 能否写。
- [ ] 学校模板与格式要求。

## G. 待补正文材料

- [ ] 系统实物照片、光路图、界面截图。
- [ ] 采集软件流程与版本号。
- [ ] 标定装置照片与参数表。
- [ ] 典型成功/失败案例。
- [ ] 适用范围声明。

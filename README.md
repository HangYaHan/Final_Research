# Final_Research

毕业论文工作区：低成本光谱编码器件的计算光谱仪构建与光谱重建。

当前阶段：**C0 v1.0 已冻结**；**G0 2026-11-02 数据已归档**，G0 验收与数据分析待完成。E1 未启动。

## 入口

| 文件 | 作用 |
|---|---|
| `G_TODO.md` | 全局总领 TODO |
| `src/G0/README.md` | G0 数据、调试与脱机存储入口 |
| `src/G0/raw/20261102_G0_pairing/README.md` | 2026-11-02 G0 原始数据与配对说明 |
| `src/G0/processed/20261102_pairing.csv` | 12 条 TCS 与 11 个 HPCS 的配对表 |
| `docs/manuscript/` | 正文六章大纲与章节需求 |
| `docs/notes/PROJECT_CONTEXT.md` | 项目上下文、资产、缺口、口径冲突 |
| `docs/notes/experiments/EXPERIMENT_PLAN.md` | C0/E1–E5 实验计划 |
| `docs/notes/experiments/C0_DATA_PROTOCOL.md` | 单位、metadata、QC、划分、指标 |
| `docs/notes/TODO.md` | 论文写作、图、表、引用 |
| `docs/notes/MIGRATION.md` | 迁移台账 |
| `docs/notes/theory/measurement_to_pca_svd.md` | 理论与数学讲义 |
| `docs/refs/` | 文献、BibTeX、CIE、技术索引 |
| `docs/archive/` | 导入归档 |

## 目录

```text
Final_Research/
├─ docs/
│  ├─ manuscript/        # 正文源，Markdown
│  ├─ notes/
│  │  ├─ experiments/    # EXPERIMENT_PLAN, C0_DATA_PROTOCOL
│  │  ├─ theory/         # 数学讲义
│  │  ├─ archive/        # 旧大纲
│  │  ├─ PROJECT_CONTEXT.md
│  │  ├─ MIGRATION.md
│  │  └─ TODO.md         # 论文写作
│  ├─ refs/              # 文献与技术索引
│  └─ archive/           # 导入归档
├─ src/
│  ├─ C0/                # HPCS320、TCS3448 手册与参考资产
│  ├─ G0/                # G0 dry-run 数据与调试
│  │  ├─ raw/            # 原始数据，不进 git
│  │  ├─ processed/      # 暗场/受光/配对派生表
│  │  ├─ scripts/        # 串口采集、导出、汇总
│  │  └─ tcs3448/        # PlatformIO debug_scan / storage_scan
│  ├─ E1/                # E1 实验包
│  │  ├─ raw/            # 原始数据，不进 git
│  │  └─ processed/      # 派生数据
│  ├─ refs/              # PDF 抽取与 FTS5 检索脚本
│  └─ teaching/          # toy_spectrometer.py
├─ MainText/             # 最终导出物
├─ results/metrics.json  # 正文数字唯一来源（待建）
├─ talks/
└─ G_TODO.md
```

## 数据政策

- 实验原始数据：`src/<experiment_id>/raw/<YYYYMMDD>_<run_id>/`。
- `src/**/raw/` 不进 git；采集后按文本约定视为只读，不加 ACL。
- 派生数据：`src/<experiment_id>/processed/`。
- 每个实验包的资产登记在 `src/<experiment_id>/manifest.csv`；不计算文件哈希。
- 不链接 `Graduation`；旧数据不进入新实验。
- 不迁 8.31 GB 旧数据与 5.15 GB checkpoint。
- 旧 TCS3448 结果只作 legacy，不引用为 current。
- 新数据采集前必须冻结 C0；G0 通过才进入 E1。

## 写作规则

- 不预设“通用光谱恢复”或“1 nm 真实分辨率”。
- 平台搭建、SVD、现成模型组合不算方法创新。
- 相对谱与绝对 SPD 分开评价。
- 训练/验证/测试按物理光源/批次隔离。
- 图表用稳定 ID；正文数字只来自 `results/metrics.json` 或登记表。
- 三组 `rel` 协议不同不横比；`rms(log)` 注明区间与剔除标准。
- 未完成的方法不能写成成果。

## 下一步

1. 完成 G0 元数据/QC/指标代码验收，并读取 `20261102_pairing.csv` 做数据分析。
2. 确认单色仪/功率计状态。
3. E1 线性/噪声。
4. E2 A 标定与正向验证。
5. E3–E5。

详见 `G_TODO.md` 与 `docs/notes/experiments/EXPERIMENT_PLAN.md`。

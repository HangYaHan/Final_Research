# Final_Research

毕业论文工作区：低成本光谱编码器件的计算光谱仪构建与光谱重建。

当前阶段：**C0 数据与评价约定冻结中**。所有实验数据重新采集；旧数据只作 legacy。

## 入口

| 文件 | 作用 |
|---|---|
| `G_TODO.md` | 全局总领 TODO |
| `docs/manuscript/` | 正文六章大纲与章节需求 |
| `docs/notes/PROJECT_CONTEXT.md` | 项目上下文、资产、缺口、口径冲突 |
| `docs/notes/experiments/EXPERIMENT_PLAN.md` | C0/E1–E5 实验计划 |
| `docs/notes/experiments/C0_DATA_PROTOCOL.md` | 单位、metadata、QC、hash、划分、指标 |
| `docs/notes/TODO.md` | 论文写作、图、表、引用 |
| `docs/notes/MIGRATION.md` | 迁移台账 |
| `docs/notes/theory/measurement_to_pca_svd.md` | 理论与数学讲义 |
| `docs/data/LEGACY_DATA.md` | 旧数据索引，只读 |
| `docs/refs/` | 文献、BibTeX、CIE、技术索引 |
| `docs/archive/` | 开题、中期、旧稿、导入归档 |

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
│  ├─ data/              # 旧数据/资产索引
│  └─ archive/           # 开题、中期、旧稿、导入归档
├─ src/
│  └─ teaching/          # toy_spectrometer.py
├─ data/
│  ├─ raw/               # junction -> D:\Data\Final_Research\raw
│  ├─ interim/           # 清洗中间数据
│  ├─ processed/         # 分析数据
│  └─ legacy/            # 旧数据索引
├─ MainText/             # 最终导出物
├─ results/metrics.json  # 正文数字唯一来源（待建）
├─ talks/
└─ G_TODO.md
```

## 数据政策

- 新原始数据：`D:\Data\Final_Research\raw`。
- `data/raw` 是 junction，不进 git。
- 不链接 `Graduation`；旧数据只登记在 `docs/data/LEGACY_DATA.md`。
- 不迁 8.31 GB 旧数据与 5.15 GB checkpoint。
- 旧 TCS3448 结果只作 legacy，不引用为 current。
- 原始文件采集后立即计算 SHA-256；每 run 写 `checksums.sha256`。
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

1. 确认 HPCS-320、单色仪、功率计状态。
2. 冻结 C0。
3. G0 dry-run。
4. E1 线性/噪声。
5. E2 A 标定与正向验证。
6. E3–E5。

详见 `G_TODO.md` 与 `docs/notes/experiments/EXPERIMENT_PLAN.md`。

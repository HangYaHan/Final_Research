# data

新数据目录。原始数据外置，工作区只保留 junction 与小派生数据。

## 目录

```text
data/
├─ raw/           # junction -> D:\Data\Final_Research\raw；不进 git
├─ interim/       # 按 run 清洗后的中间数据
├─ processed/     # 分析用数据
├─ legacy/        # 旧数据索引，不放原始文件
└─ manifest.csv   # 新数据资产清单（首次采集后生成）
```

## 规则

- 原始文件采集后立即计算 SHA-256。
- 每个 run 写 `checksums.sha256` 与 `qc.csv`。
- 旧数据不链接；登记见 `docs/data/LEGACY_DATA.md`。
- 数据约定见 `docs/notes/experiments/C0_DATA_PROTOCOL.md`。

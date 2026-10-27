# 验证记录

最后更新：2026-10-27

## 2026-10-27 阶段 1 文档与数据骨架

### Python 环境

命令：

```powershell
python --version
python -c "import numpy, matplotlib; print(numpy.__version__, matplotlib.__version__)"
```

结果：

```text
Python 3.14.3
numpy 2.4.4
matplotlib 3.10.9
```

### toy_spectrometer.py

命令：

```powershell
python src\teaching\toy_spectrometer.py
```

结果：通过。关键输出：

```text
A*x1 = [3. 3.]  A*x2 = [3. 3.]
rank(A)= 2
singular values: [3.1623 0.    ]
bad prior: AB rank=1
good prior: AB singular values=[2.618 0.382], rank=2
whitening: W Sigma W^T = [[1. 0.] [0. 1.]]
```

输出目录：`data/processed/toy/`。

说明：脚本中的 Ridge 示例仅用于演示小奇异值/正则化，不表示 Ridge 在所有情况下优于最小二乘。该脚本不产生论文结果。

### 新原始数据 junction

命令：

```powershell
Get-Item -LiteralPath "D:\Code\Final_Research\data\raw" | Select-Object FullName,LinkType,Target
```

结果：

```text
FullName : D:\Code\Final_Research\data\raw
LinkType : Junction
Target   : {D:\Data\Final_Research\raw}
```

状态：通过。新原始数据根目录已建立；尚未采集数据。

### 文本迁移检查

已确认存在：

```text
docs/notes/scope.md
docs/notes/decisions.md
docs/notes/archive/outline_v0.1_original.md
docs/notes/experiments/EXPERIMENT_PLAN.md
docs/notes/experiments/C0_DATA_PROTOCOL.md
docs/notes/theory/measurement_to_pca_svd.md
docs/refs/technical_index_2026-10-27.md
docs/refs/technical_crosswalk.csv
docs/data/LEGACY_DATA.md
src/teaching/toy_spectrometer.py
data/README.md
data/legacy/README.md
```

`unarchived/` 四份原文件已移入 `docs/archive/import_2026-10-27/`。

### 未执行

- 未运行 E1/E2；
- 未搭建采集软件；
- 未迁移旧原始数据；
- 未迁移 TCS3448/染料代码；
- 未更新 `docs/refs/metadata.csv`；
- 未 commit。

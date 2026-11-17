# PCA_K_selection：68 条 HPCS 光谱的 PCA 维度 K 选择

状态：exploratory。只评价峰值归一化后的相对光谱形状；不是绝对 SPD，也不是正式 E4 结论。

## 数据与协议

- 输入：68 条 HPCS 光谱，400–780 nm，1 nm 网格。
- 不读取 TCS3448 通道；只做光谱表示误差。
- 每条光谱先峰值归一化，与 `analyze_31_pca.py` 一致。
- K 范围：1–30。
- 表示误差：PCA 投影后再投影回光谱空间，与真实光谱比较。
- 同时报告 in-sample 与 leave-one-out（LOO）表示误差。

## 解释方差

- K=4：累计 EV 95%
- K=5：累计 EV 99%
- K=8：累计 EV 99.9%

## 表示误差

- LOO 最小值：K=30，rel-L2 均值 0.0030，SAM 均值 0.16°。
- LOO 曲线在 K=1–30 内无内部极小，一直下降到扫描边界。
- 首次进入 LOO 最小值 5% 范围：K=26，rel-L2 均值 0.0031。
- 建议值（parsimonious）：K=8。
  - LOO rel-L2 均值 0.0192；SAM 均值 0.93°。
  - K=5→8：LOO rel-L2 0.0516→0.0192；累计 EV 0.990633→0.999069。
- 若只追求表示精度：K=26，LOO rel-L2 均值 0.0031。

## 选定 K 值

| K | 累计 EV | in-sample rel-L2 | LOO rel-L2 | LOO SAM (°) |
|---:|---:|---:|---:|---:|
| 1 | 0.656019 | 0.2549 | 0.2621 | 11.14 |
| 2 | 0.797580 | 0.1325 | 0.1430 | 6.47 |
| 3 | 0.911301 | 0.0986 | 0.1080 | 5.41 |
| 4 | 0.977850 | 0.0596 | 0.0682 | 3.19 |
| 5 | 0.990633 | 0.0432 | 0.0516 | 2.37 |
| 8 | 0.999069 | 0.0126 | 0.0192 | 0.93 |
| 10 | 0.999809 | 0.0059 | 0.0114 | 0.54 |
| 15 | 0.999976 | 0.0020 | 0.0055 | 0.29 |
| 20 | 0.999988 | 0.0014 | 0.0034 | 0.18 |
| 26 | 0.999992 | 0.0011 | 0.0031 | 0.17 |
| 30 | 0.999994 | 0.0010 | 0.0030 | 0.16 |

## 文件

- `data/k_sweep.csv`：K=1–30 的 EV、in-sample/LOO 误差汇总。
- `data/per_sample_representation_error.csv`：68 样本 × 30 K × 2 折的逐样本误差。
- `figures/fig_cumulative_variance.png`：累计解释方差。
- `figures/fig_representation_error.png`：表示误差随 K 变化。

图只画到 K=20；CSV 含到 K=30。

## 复现

- 脚本：`src/E4/scripts/analyze_k_selection.py`
- 输入：`src/E4/raw/20261104_E4_pairs_68/{batch1_31,batch2_23,batch3_14}/hpcs/`

```powershell
.venv\Scripts\python src\E4\scripts\analyze_k_selection.py --out <输出目录>
```

## 限制

- 68 条光谱并非独立；重复光源族会抬高解释方差。
- 无物理光源标签，不是分组验证。
- 表示误差不是 TCS→光谱的重建误差。
- LOO 最小值与 K=26 不能当泛化证据；近重复光谱会驱动该行为。
- 不写绝对 SPD、Lux 或正式 E4 结论。

PCA k=8 的重建指标见 `essay/Reconstruction_Metrics_68pairs/`。

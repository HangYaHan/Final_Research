# E4 实验包

状态：探索性。C0 v1.0 已冻结；G0 为 `conditional`，E1 未正式通过，E2/G2 未完成。本目录数据不得写成正式 E4 结论。

## 当前数据

`raw/20261104_E4_pairs_68/`：2026-11-04 采集的 TCS3448 与 HPCS-320 配对数据，共 68 对。

| batch | TCS 训练样本 | HPCS 参考 | CURRENT 样本 | 说明 |
|---|---:|---:|---|---|
| `batch1_31` | 31 | 31 | 无 | 文件顺序配对 |
| `batch2_23` | 23 | 23 | `CURRENT_S00025.CSV` | 原 S00007 已删除；CURRENT 不入训练 |
| `batch3_14` | 14 | 14 | `CURRENT_S00015.CSV`、`CURRENT_S00016.CSV` | 两帧 CURRENT 不入训练 |

- 配对依据：同 batch 内文件名顺序；不是时间戳配对。
- TCS 输入：`raw / (gain * integration_ms)`。
- HPCS 目标：峰值归一化，400–780 nm，1 nm 网格。
- 2026-11-10 起弃用 `PCA+NN`；历史 31/54 结果保留但标 `superseded`，当前 68pairs 只用四方法。

## Metadata 缺口

本批数据**不满足 C0 完整 run 结构**：

- 无 `meta.yaml`、`samples.csv`、`qc.csv`；
- TCS CSV 只有设备导出字段；无光源 ID、几何、ND、逐样本墙钟；
- `batch2` 的 `ms` 字段中途回绕，不能用于时间配对；
- HPCS 文件含仪器时间与 CCT/Lux，但未写入配对表；
- 因此只能做文件顺序配对，不能做物理光源分组验证。

缺失项按事实记录为 `missing`，不得补造。

## 目录

```text
src/E4/
├─ raw/
│  └─ 20261104_E4_pairs_68/
│     ├─ batch1_31/{tcs,hpcs}/
│     ├─ batch2_23/{tcs,hpcs}/
│     └─ batch3_14/{tcs,hpcs}/
├─ processed/
│  └─ 20261104_E4_pairs_68/
│     ├─ batch1_31_pca/
│     ├─ combined_54/
│     ├─ combined_68/
│     └─ 68pairs_loo/
├─ scripts/
├─ requirements.txt
├─ manifest.csv
└─ README.md
```

## 脚本

- `analyze_68pairs.py`：全部 68 对，LOO，四种方法；CURRENT 排除。
- `analyze_31_pca.py`：batch1 31 对，LOO，四种 PCA 方法。
- `analyze_combined_54.py`：batch1+batch2 54 对，叠加检查 + CURRENT 推理。
- `analyze_combined_68.py`：batch1+batch2+batch3 68 对，CURRENT 推理。
- `plot_31_recon.py`：31 对重建对比图。
- `analyze_k_selection.py`：68 条 HPCS 的 K 扫描；输出 `unarchived/20261110_E4_K_selection/`。
- `export_embedded_models.py`：68 对拟合 PCA/Ridge/MLP，导出固件 C 数组。
- `analyze_live_capture.py`：通用 live capture 分析；2026-11-03 数据已删除，`--run` 必填。

默认路径已指向 `src/E4/raw/` 与 `src/E4/processed/`；`--run/--ref/--data-root/--out` 可覆盖。

## 规则

- `raw/` 采集后只读，不进 git。
- 派生结果只写 `processed/`，登记到 `manifest.csv`。
- 不把本目录数字写成 `current` 结果；不作绝对 SPD、Lux、CCT 结论。
- 不做物理光源分组前，不宣称泛化性能。

# 68pairs：68 对 TCS3448 / HPCS 还原对比

状态：exploratory。相对光谱形状；不是绝对 SPD。

## 数据

- 68 对 = batch1 31 + batch2 23 + batch3 14。
- 验证：leave-one-out；每条样本都从训练折中排除。
- CURRENT 帧已排除，不放入本目录。
- TCS 输入：`raw / (gain * T)`。
- HPCS 目标：峰值归一化，400–780 nm，1 nm。
- 方法：PCA、PCA+Ridge、PCA+XGBoost、PCA+MLP。

## 图

`fig_recon_methods_68pairs.png`：代表样本 best / median / worst。

- best：pair 15，mean rel-L2 0.1204
- median：pair 42，mean rel-L2 0.2907
- worst：pair 40，mean rel-L2 1.3350

## 数据文件

- `pairing_68.csv`：68 对配对表。
- `preprocess_68.csv`：13 通道归一化输入与 HPCS 峰值。
- `truth_68.csv`：68 条 HPCS 峰值归一化参考谱。
- `recon_68.csv`：68 样本 × 四方法 × 381 波长的 LOO 重建结果。

指标表与指标图见 `essay/Reconstruction_Metrics_68pairs/`。

## 限制

- 68 条样本非独立；无物理光源标签。
- 配对按文件顺序，不按逐样本墙钟。
- LOO 不是物理光源分组验证，不能写泛化性能。
- 不写绝对 SPD、Lux 或正式 E4 结论。

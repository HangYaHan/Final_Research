# 图片阅读说明

本目录汇总本轮全部 31 张 PNG。完整文件名见 `figure_index.csv`。

## 通用规则

- 横轴：波长 400–780 nm。
- 纵轴：峰归一化相对强度，0–1；不是绝对 SPD。
- 黑线：HPCS-320 实测参考谱。
- 蓝线：PCA+Ridge 还原。
- 红线虚线：PCA+MLP 还原。
- `rel-L2` 越低越好；`SAM` 越低越好；0 为理想。
- 不同图组不要横比协议：LOO、外部测试、idempotency 是不同任务。
- 太阳光实测在 760 nm 附近的尖谷是真实太阳/大气吸收线；k=8 平滑 PCA 跟不上，看到“模型太光滑”是正常现象。

## 01 模型图

文件前缀：`01_model__`

- `fig_model_mean_spectrum.png`：79 条训练谱的均值谱。看峰位和宽谱形状。
- `fig_model_pca_bases.png`：前 8 个 PCA 载荷。看每个 PC 对应哪种起伏；PC 不是物理光谱，可正可负。
- `fig_model_pca_ev.png`：单 PC 与累计解释方差。K=8 累计 99.79%。
- `fig_model_coefficients_pc1_pc2.png`：79 条真值谱在 PC1–PC2 的分布。蓝圆=E4 68，红三角=太阳光 11。太阳光整体在 PC1 正方向，PC2 有一个低照度离群点。
- `fig_model_coefficients_by_pc.png`：逐 PC 箱线。看太阳光与 E4 的分布是否重叠；不重叠说明旧分布覆盖不足。

## 02 K 重选图

文件前缀：`02_k_reconstruction__`

- `fig_k_reconstruction.png`：
  - 左：79 对全部 LOO rel-L2 中位 vs K。
  - 右：E4 68 子集。
  - 虚线：K=8。
  - 看点：Ridge 在 K=6–8 附近平台；MLP 在 K=8 最低；K=10/12 没有更好。
- `fig_k_reconstruction_sun.png`：太阳光 11 子集的同一扫描。太阳光子集也会受 K 影响，但同源，不能当独立验证。

结论：K=8 是重构折中；K=12 只满足 99.9% EV，不满足重构最优。

## 03 K 表示误差图

文件前缀：`03_k_representation__`

- `fig_cumulative_variance.png`：79 条谱累计解释方差。
- `fig_representation_error.png`：in-sample 与 LOO 表示误差随 K 变化。表示误差一直下降，不能直接当重构最优。

## 04 PCA 基图（79 条）

文件前缀：`04_pca_basis__`

- `fig_mean_spectrum.png`：79 条均值谱。
- `fig_pca_bases_k8.png`：k=8 PCA 载荷。
- `fig_pca_ev.png`：EV 柱状/累计。

用途：看新 79 基本身，不是准确率图。

## 05 旧 68 vs 新 79 对比

文件前缀：`05_basis_comparison__`

- `fig_pca_ev_old_vs_new.png`：旧 68 与新 79 的 EV 对比。
- `fig_mean_old_vs_new.png`：两条均值谱；峰值 448→449 nm，形状相关 0.9977。
- `fig_pca_loadings_old_vs_new.png`：前 4 个 PC 载荷；基本重合。
- `fig_coefficients_old_basis_pc1_pc2.png`：79 条谱投影到**旧 68 基**的 PC1–PC2。太阳光 11 条落在旧系数云外，尤其 PC1 正方向。

看点：前 5 维稳定；PC7/PC8 改写，最大主角度 53.82°。

## 06 LOO 还原图

文件前缀：`06_loo__`

- `fig_metrics_79pairs.png`：四种方法 79 对 LOO 的均值 rel-L2 与 SAM。柱越低越好。
- `fig_metrics_by_sample_79pairs.png`：逐样本箱线；看离散度和离群样本。
- `fig_loo_old_vs_new.png`：旧 68-only vs 新 79 的均值 rel-L2。红柱普遍更高，说明并入 11 条后整体 LOO 没变好。

## 07 Idempotency 图

文件前缀：`07_idempotency__`

- `fig_cycle_error_by_operator.png`：R1 的 `cycle_x` 箱线，纵轴 log。靠近 0 表示往返自洽。
- `fig_cycle_vs_truth.png`：`cycle_x` vs `rel-L2`。左上角好；但 `cycle_x` 小不等于准确，必须看纵轴。

## 08 单色仪 Idempotency 图

文件前缀：`08_mono_idempotency__`

- `fig_mono_cycle_by_operator.png`：单色仪扫描下各 operator 的 `cycle_x`。
- `fig_mono_cycle_vs_wavelength.png`：`pca_ridge_dd_shape` 的 `cycle_x` 随波长变化。看哪些波段往返最不稳定。

## 09 A 前向检查图

文件前缀：`09_A_check__`

- `fig_A_by_batch.png`：R1/R2/R3 下按 batch 的 A 前向 rel-L2 中位。
- `fig_A_per_channel.png`：逐通道残差箱线。
- `fig_A_residual_heatmap_R1.png` / `_R2` / `_R3`：行=样本对，列=13 通道，颜色=相对残差。越暗越好；亮条说明该通道 A 形状失配。

## 10 实测 vs 还原图（重点）

文件前缀：`10_recon__`

### `fig_recon_representative_LED_sun.png`

2×3 代表样本：

- 上排：LED，G0 9 条中的 best / median / worst（按 Ridge rel-L2）。
- 下排：太阳光，11 条中的 best / median / worst。
- 黑=实测，蓝=Ridge，红虚线=MLP。
- 每个子图标题给 `rel` 和 `SAM`。
- 只在同排内比较；LED 与太阳光不是同一分布。

### `fig_recon_LED_external.png`

- 9 个 LED 样本，G0 标签 L1/L2/L3。
- 模型训练集是 79（E4 68 + 太阳光 11），G0 **不在训练集**，所以是外部测试。
- 标题里的 `rel` 是 Ridge 的 rel-L2。
- 看点：
  - L3 MAX 最好，rel=0.131。
  - L3 RANDOM 最差，rel=1.600；Ridge 出现大幅偏离并触 0。
  - 蓝色曲线触 0 表示还原出负值后被截断，是失败信号。

### `fig_recon_sunlight_external.png`

- 11 条太阳光，模型只用 E4 68 训练，太阳光 **不在训练集**，所以是外部测试。
- 标题 `S00001`–`S00011` 与 `data/pairs_11.csv` 对应。
- 看点：
  - 整体 rel-L2 约 0.43–0.62，明显差于 LED。
  - 760 nm 附近黑色尖谷是太阳吸收线；蓝/红曲线都太光滑，跟不上。
  - S00003–S00009 的大轮廓接近；S00002、S00010、S00011 偏差大。
  - 低照度 S00001/S00002 的 PC2 系数是离群点，和模型图对应。

结论：当前 k=8 + Ridge/MLP 对 LED 形状可部分还原；对太阳光只能学到宽谱趋势，不能恢复窄吸收结构。

## 注意

- 这些图只用于相对谱形状分析。
- 太阳光 11 条同源；不要写“泛化到太阳光”。
- LED 只有 G0 9 条有明确 LED 标签；E4 68 的物理光源标签缺失。
- 不把 rel-L2/SAM 换算成绝对 SPD、Lux 或 CCT 精度。

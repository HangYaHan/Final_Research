# 图片阅读说明

全部 PNG，目录 `figures_all/`。

## 通用规则

- 横轴：400–780 nm。
- 纵轴：峰归一化相对强度。
- 灰线：未平滑 HPCS 原始谱。
- 黑线：Gaussian 平滑后的目标包络。
- 蓝线：PCA+Ridge 还原。
- `env`：预测 vs 平滑包络的 rel-L2。
- `raw`：同一预测 vs 原始 HPCS 的 rel-L2。
- 数值越低越好；`env` 低不代表细节恢复。

## fig_smoothing_sigma_selection_79.png

- 蓝：LOO79 rel-L2 vs sigma。
- 橙：表示误差 vs sigma。
- 红虚线：选中 sigma=15。
- 灰点线：A 中位 FWHM 对应的 sigma 上限。

看点：20/25 nm 数值更低，但超过 A FWHM，不选。

## fig_k_selection_79.png

- 左：LOO79 rel-L2 与表示误差 vs K。
- 右：LOO79 SAM vs K。
- 红虚线：选中 K=4。

看点：

- 表示误差随 K 下降。
- LOO79 从 K=4 到 12 基本不动。
- K=4 最简，且 rel-L2 略最低。

## fig_pca_coefficients_pc1_pc2.png

79 条平滑谱在 PC1–PC2 的分布：

- 蓝圆：E4 68。
- 红三角：太阳 11。
- 太阳整体在 PC1 正方向，PC2 更集中。

## fig_pca_coefficients_by_pc.png

逐 PC 箱线：

- 左：E4；右：Sun。
- 看太阳与 E4 的系数是否重叠。
- PC1 不重叠，说明太阳需要额外基方向。

## fig_recon_LOO79_E4.png

12 条 E4 代表样本，3×4：

- 标题格式 `b1_31:00001 env=...`：batch + tcs_id。
- 灰=raw，黑=包络，蓝=还原。
- 看点：包络通常贴合；raw 的细节峰、窄谷丢失。

## fig_recon_LOO79_sun.png

11 条太阳光 LOO，3×4：

- 标题 `S00001`–`S00011`。
- 灰=raw，黑=包络，蓝=还原。
- 看点：
  - S00004、S00006 最好，env 0.15/0.18。
  - S00001、S00002 最差，env 0.51/0.58。
  - 蓝线仍呈 LED 式双峰，太阳宽包络匹配不稳定。

## fig_recon_LOO79_representative.png

2×3 代表样本：

- 上排 E4，下排太阳。
- 每排 best/median/worst。
- 标题同时给 env 和 raw。
- 看点：E4 best 的 env=0.030，但 raw=0.604；细节损失很大。

## fig_recon_LED_aux.png

G0 LED 9 条辅助外部：

- 灰=raw，黑=包络，蓝=还原。
- 标题给 G0 标签和 env。
- 看点：L3 MAX 最好，L3 RANDOM 最差（env=0.716）。

## fig_metrics_LOO79.png

- 蓝：包络 rel-L2/SAM；红：原始 rel-L2/SAM。
- 四组：LOO79 all、E4、Sun、G0 LED aux。
- 看点：
  - LED aux 包络明显优于 raw。
  - Sun 包络≈raw，平滑没解决太阳。
  - E4 包络好但 raw 高，说明细节被平滑。

## 注意

- 这是包络任务，不是原始细节恢复。
- LOO79 对太阳是同源内部评估，不是外部泛化。
- G0 LED 辅助集不在 79 训练中。
- 不 commit。

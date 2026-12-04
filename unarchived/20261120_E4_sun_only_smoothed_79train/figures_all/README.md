# 图片阅读说明

全部 PNG，目录 `figures_all/`。

## 通用规则

- 横轴：400–780 nm。
- 纵轴：峰归一化相对强度。
- **E4 目标 = raw**；**太阳目标 = Gaussian 平滑包络**。
- 灰线：原始谱；黑线：当前组的目标；蓝/红线：还原。
- `target`：预测 vs 该组目标。
- `raw`：预测 vs 原始谱。
- E4 与太阳指标**分组看，不可合并总 rel-L2**。

## fig_target_semantics.png

左：E4 目标保持 raw。
右：太阳原始灰线 vs 平滑后红线。

看点：这个模型的目标不是统一的；这是混合目标。

## fig_sigma_sensitivity.png

- 蓝：E4 raw。
- 红：太阳 envelope。
- 灰：太阳 raw。
- 红虚线：固定 sigma=15。

看点：

- 太阳平滑后，太阳 envelope 没有下降。
- sigma 增大，E4 raw 明显变差。
- 太阳 raw 略降，但不等于包络改善。

## fig_k_selection_mixed.png

- 左：E4 raw 与太阳 envelope vs K。
- 右：E4/Sun 归一化联合分数。
- 红虚线：选中 K=8。

看点：K=6/8 几乎同分；K=4 明显差。

## fig_pca_coefficients_pc1_pc2.png

混合目标 PCA 的 PC1–PC2：

- 蓝圆：E4。
- 红三角：太阳。
- 看太阳是否落在 E4 云外。

## fig_pca_coefficients_by_pc.png

逐 PC 箱线：

- 左：E4；右：Sun。
- 看两组的系数分布是否分离。

## fig_recon_LOO79_E4_raw.png

12 条 E4 代表样本：

- 黑：raw 目标。
- 蓝：还原。
- 标题：`b1_31:00001 rel=...`。
- 看点：多数 E4 还原偏差较大，尤其双峰位置和幅度。

## fig_recon_LOO79_sun_envelope.png

11 条太阳光：

- 灰：raw。
- 黑：平滑目标。
- 红：还原。
- 标题：S00001–S00011 + env rel。
- 看点：S00004、S00006 较好；S00001/S00002 差；红色预测仍偏 LED 双峰。

## fig_recon_LOO79_representative.png

2×3：

- 上排 E4，下排太阳。
- 每排 best/median/worst。
- E4 黑线是 raw 目标；太阳还有黑线平滑目标。

## fig_recon_LED_aux_raw.png

G0 LED 9 条辅助外部：

- 黑：raw 目标。
- 蓝：还原。
- 看点：不是主结论；G0 不在 79 训练中。

## fig_metrics_grouped.png

- 左：分组 target rel-L2 中位。
- 右：分组 target SAM 中位。
- 三组：E4 raw、Sun envelope、LED aux raw。
- **没有合并总 rel-L2**。

## 重要限制

- 混合目标；E4 和太阳不可合并比较。
- 太阳 11 条同源；LOO 不是外部泛化。
- 平滑不是信息恢复。
- 不 commit。

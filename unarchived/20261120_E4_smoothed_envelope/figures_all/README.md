# 图片阅读说明

本轮全部图为 PNG，目录 `figures_all/`。

## 通用规则

- 横轴：400–780 nm。
- 纵轴：峰归一化相对强度。
- 黑线：平滑后的目标包络。
- 灰线：未平滑 HPCS 原始谱。
- 蓝线：PCA+Ridge 还原。
- `env`：对平滑目标的误差。
- `raw`：同一预测对原始 HPCS 的误差。
- 数值越低越好；`env` 低不代表细节还原。

## fig_smoothing_examples.png

左：太阳 S00006；右：LED L2 MAX。

- 灰线：raw 1 nm。
- 浅灰/深灰：sigma=5/10。
- 蓝粗线：选中的 sigma=15。
- 红：sigma=20。

看点：

- 太阳 762 nm 尖谷在 sigma=15 被明显抹平。
- LED 的 450 nm 小峰也被平滑掉。
- 平滑改变的是目标，不是传感器能力。

## fig_smoothing_sigma_selection.png

- 蓝：E4 LOO rel-L2 vs sigma。
- 橙：E4 表示误差 vs sigma。
- 红虚线：选中 sigma=15。
- 灰点线：A 中位 FWHM 对应的 sigma 上限。

看点：sigma=20/25 数值更低，但超过 A 中位 FWHM，不选。

## fig_k_selection_smoothed.png

- 蓝：E4 LOO rel-L2 vs K。
- 橙：E4 LOO SAM vs K。
- 红虚线：选中 K=6。

看点：K=6 已在平台，继续增大 K 没有实质改善。

## fig_recon_LED_envelope.png

9 条 LED 外部测试，3×3：

- 灰：raw HPCS。
- 黑：平滑包络目标。
- 蓝：还原。
- 标题：G0 标签 + env rel-L2。

看点：

- L3 MAX 最好，env=0.077。
- L1 MAX/L2 MAX 中等。
- L3 RANDOM 最差，env=0.714；预测出双峰，和实测不符。
- 蓝线触 0 表示还原为负后被截断。

## fig_recon_sun_envelope.png

11 条太阳光外部测试，3×4：

- 灰：raw HPCS。
- 黑：平滑包络。
- 蓝：还原。
- 标题：S00001–S00011 + env rel-L2。

看点：

- 多数预测呈 LED 式双峰，与太阳宽包络不匹配。
- S00003–S00009 相对较好，env 约 0.38–0.44。
- S00001/S00002 最差，env 约 0.52/0.59。
- 平滑没有解决外部太阳问题。

## fig_recon_raw_vs_envelope.png

同一预测 vs raw 与 envelope：

- 上排 LED，下排太阳。
- 每排 best/median/worst。
- 灰=raw，黑=envelope，蓝=recon。

看点：

- LED best 的 envelope 很好，但 raw 仍差（0.648），说明细节丢失。
- 太阳的 envelope 也不匹配，不只是细节问题。

## fig_metrics_envelope_vs_raw.png

- 蓝：env rel-L2；红：raw rel-L2。
- 三组：LOO79、LED 外部、太阳外部。
- 右图 SAM。

看点：

- LED 外部 env 明显低于 raw。
- 太阳外部 env≈raw，平滑无效。
- LOO79 的 env 低于 raw，但其中太阳子集没有改善。

## 重要限制

- 这是包络任务，不是原始光谱细节恢复。
- 太阳光 11 条同源；外部只有 `train68 -> sun11`。
- 不把 env 指标写成“太阳光谱还原精度”。
- 不 commit。

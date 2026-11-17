# E1-TG S1 初步分析

状态：preliminary。暗场已采；未做 HPCS 源监视；不是正式 E1 结论。

运行：`src/E1/raw/20261102_E1_TG_S1`  
光源：1 号光源 S1；COM6；串口捕获；不用按键。

## 暗场

- T block：8 个 T，各 20 帧；全部 peak=0。
- G1：7 个 gain，T=400.32 ms，各 20 帧；全部 peak=0。
- 分析已按 setting_id 做暗减；实际贡献为零。

## T 线性

- 8 个 T：2.78–400.32 ms；gain x64；每点 30 帧 ×2。
- 大部分通道 `z/T` max/min <1.05；低信号 F1/F8/NIR 例外。
- 干净通道：
  - FZ 1.004，F3 1.022，F4 1.010，FY 1.009，F5 1.003，FXL 1.004，F6 1.013，F7 1.004，VIS 1.009。
- F1 1.316、F8 1.181、NIR 1.071：最低 T 只有 2–4 counts，量化/噪声主导，不能当非线性。
- 峰值随 T 基本严格倍增：82, 165, 330, 661, 1323, 2977, 5956, 11916。

## Gain 线性

- G1：T=400.32 ms，gain x1–x64；每档 30 帧 ×2。
- 非低信号通道 `z/gain` max/min <1.04；相邻档比值 0.97–1.01。
- 低信号 F1 1.184、NIR 1.083；F2/F8 也标低信号，但数值仍接近 1.03。
- 重复性：duplicate CV 最大 <0.4%，源强在本 block 内稳定。
- 峰值：190, 381, 764, 1484, 2964, 5936, 11938。
- x64/T400 与 T block 的 x64/T400 差约 0.2%。

## 结论

- 在 S1、当前设置下，T 和 gain 都表现出良好线性。
- 低信号短波/NIR 通道受量化限制，不能单独下结论。
- 仍需：
  - HPCS 源监视；
  - `CFG1`/`ASTATUS` 实际 gain 回读；
  - G2/G3（S2/S3）；
  - 正式验收后再写 E1 结论。

## 文件

图包含全部 13 通道；灰色或虚线表示低信号，数值仍保留但不作结论。

- `t_linearity.csv`
- `gain_linearity.csv`
- `samples_mean.csv`
- `figures/README.md`
- `figures/fig01_T_linearity.png`
- `figures/fig02_T_residual_heatmap.png`
- `figures/fig03_G_linearity.png`
- `figures/fig04_G_residual_heatmap.png`
- `figures/fig05_summary.png`
- `figures/fig06_x64_overlap.png`

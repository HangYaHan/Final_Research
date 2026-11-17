# E1 实验包

状态：预采集进行中。C0 v1.0 已冻结；G0 为 `conditional`；S1 的 T/G1 已采，G2/G3 和源监视未完成。

已完成预分析：

- Legacy 响应：2026-09-18 旧 TCS3448 单色扫描 + 新功率表，见 `processed/legacy_tcs3448_20260918/`；不是当前 A。旧功率表 xlsx 已于 2026-11-10 删除，等待严格重测。
- Gain 预检：S00013–S00021（T=100.08 ms，x1–x64），见 `processed/20261102_gain_linearity_S00013-S00021/`。x1–x16 响应形状稳定；x32/x64 形状变化，源漂移/通道增益不一致无法区分，不能判传感器 gain 非线性。
- 原始数据：`src/E1/raw/20261102_TCS3448_S00013-S00021/`。
- 2026-11-03 的 `live_spectrum` 与 `latest3` 数据已按决定删除，不再保留。

## E1-TG 采集入口

- 要求：`docs/notes/experiments/E1_TG_ACQUISITION_REQUIREMENTS.md`
- 检查表：`docs/notes/experiments/E1_TG_QUICK_CHECKLIST.md`
- 设置模板：`src/E1/settings/E1_TG_BLOCKS.csv`
- 串口采集：`src/E1/scripts/e1_capture.py`
- 分析：`src/E1/scripts/e1_tg_analysis.py`
- 正式采集只用串口，不用按键切增益。
- 本机 2026-11-02 换线后端口为 `COM6`（CH340）；以 `serial.tools.list_ports` 实际枚举为准。
- 2026-11-02 已采 S1 的 T block 和 G1 light/dark：`src/E1/raw/20261102_E1_TG_S1/`；分析见 `src/E1/processed/20261102_E1_TG_S1/`。暗场已完成（全零）；G2/G3、HPCS 源监视未完成。

## 目录

```text
src/E1/
├─ raw/            # 原始数据；不进 git；采集后按文本约定视为只读
│  └─ <YYYYMMDD>_<run_id>/
│     ├─ meta.yaml
│     ├─ samples.csv
│     ├─ frames/
│     ├─ dark/
│     ├─ reference/
│     ├─ geometry/
│     ├─ logs/
│     └─ qc.csv
├─ processed/      # 派生数据
├─ scripts/        # E1 采集/分析脚本
├─ settings/       # 采集设置模板
├─ results/        # 汇总表
└─ manifest.csv    # 资产清单
```

## 规则

- `raw/` 只读约定靠文档与脚本约束，不加 ACL。
- 脚本只读 `raw/`，只写 `processed/`、`results/`、`manifest.csv`。
- 不计算文件哈希。
- TCS3448 已加余弦矫正器，参数 `unknown`；旧 A 不作本机响应，E2 必须重标。
- E1 只评价线性、积分时间、增益、暗场、噪声、重复性；不输出绝对 SPD/Lux。

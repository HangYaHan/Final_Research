# E1-TG 数据采集要求：积分时间与增益线性

版本：v0.1  
日期：2026-11-02  
状态：待在新电脑执行；不是 E1 正式结论  
适用：TCS3448 `storage_scan` + 串口捕获  
配套：`E1_TG_QUICK_CHECKLIST.md`、`src/E1/settings/E1_TG_BLOCKS.csv`

## 1. 目标与边界

目标：

1. 验证积分时间 `T` 的线性。
2. 验证增益 `g` 的线性。
3. 给出每通道有效动态范围和可用设置。

不评价：

- 绝对 SPD、Lux、响应矩阵 `A`。
- 光谱重建精度。
- 旧 `A` 或旧扫描响应。
- 按键切档行为本身。

## 2. 克隆后先确认

另一台电脑不会带：

- `.venv/`
- `src/**/raw/`
- `src/E1/raw/`（不进 git）；`unarchived/` 已清空
- `D:\Code\TCS3448` 旧数据
- 当前设备 SPIFFS 中的历史样本

环境：

```powershell
git clone <repo>
cd Final_Research
python -m venv .venv
.venv\Scripts\pip install pyserial numpy matplotlib
```

COM 口按新电脑改，例如 `COM5`。不要写死旧机器的 `COM4`。

## 3. 硬件与光源

### 3.1 首选：稳定宽带源

- 200W 钨灯 + 固定光阑/积分球/扩散片。
- 覆盖全部 13 通道。
- 灯预热 20–30 min。
- 固定灯电流、距离、角度、光斑。
- 用 HPCS-320 在每个 block 前后记录参考谱。

### 3.2 备选：单色仪固定波长

- 固定 450/550/650 nm 三个波长。
- 只能评价对应波段通道，不能声称全通道。
- 每个波长单独 block；不同波长不横比。

### 3.3 源稳定判定

每个 block 前后 HPCS：

- 光谱形状 cosine ≥ 0.999。
- 照度漂移 ≤ 1%。
- 不满足：该 block 作废，重做。

## 4. 控制要求

正式采集只用串口，不用 K2/K3 按键。

串口协议：

```text
I
G <0..12>
T <atime> <astep>
R <n>
```

增益索引：

```text
0:x0.5  1:x1  2:x2  3:x4  4:x8  5:x16  6:x32
7:x64  8:x128  9:x256  10:x512  11:x1024  12:x2048
```

必须记录：

- 请求 `gain_idx`
- 行内 `gain_idx` / `gain`
- 峰值、`sat`
- 若固件已加 `G?`：`CFG1[4:0]`、`ASTATUS[3:0]`

请求值与实际值不一致：停止。

## 5. 满量程与动态范围

```text
fullscale = min(65535, (atime+1) * (astep+1))
sat_threshold ≈ 98% fullscale
```

关键：

- 改 `T` 会同时改 fullscale。
- 不能靠改 `T` 避开高增益饱和。
- 高增益段用 ND/光阑/低源强。
- 每个设置目标峰值 **10–80% fullscale**，优先 30–60%。

`astep=999` 时：

| T (ms) | atime | fullscale |
|---:|---:|---:|
| 2.78 | 0 | 1000 |
| 5.56 | 1 | 2000 |
| 11.12 | 3 | 4000 |
| 22.24 | 7 | 8000 |
| 44.48 | 15 | 16000 |
| 100.08 | 35 | 36000 |
| 200.16 | 71 | 65535 |
| 400.32 | 143 | 65535 |

## 6. 采集 Block

| Block | 固定 | 扫描 | 源 |
|---|---|---|---|
| T | gain x64 | T=2.78–400.32 ms | S1 |
| G1 | T=100.08 ms | x1–x64 | S1 |
| G2 | T=100.08 ms | x64–x512 | S2（ND） |
| G3 | T=100.08 ms | x512–x2048 | S3（ND） |

规则：

- 每设置 30 帧。
- 每设置重复 2 次，顺序打乱。
- 每设置配暗场 10–30 帧。
- 丢前 2 帧 warm-up。
- 重叠档：G1/G2 的 `x64`，G2/G3 的 `x512`。
- 不能用 T 调饱和；只能调源强/ND。

设置模板：`src/E1/settings/E1_TG_BLOCKS.csv`。  
`source_level`/`nd_filter` 由现场填写。

## 7. 每设置流程

1. 设 `T`。
2. 设 `G`。
3. 查 `I`。
4. 采 1 帧预检。
5. 峰值不在 10–80% fullscale：调源/ND，不改 T 避饱和。
6. 采 30 帧。
7. 记录 mean、SD、peak、sat。
8. `sat=1`、峰值 >80%、实际 gain 不符、帧数不足：作废。

## 8. 数据布局

```text
src/E1/raw/YYYYMMDD_E1_TG_001/
├─ meta.yaml
├─ samples.csv
├─ frames/
├─ dark/
├─ reference/
├─ geometry/
├─ logs/
└─ qc.csv
```

`samples.csv` 至少含：

```text
sample_id,run_id,kind,block,setting_id,repeat,timestamp,
T_ms,atime,astep,gain_idx,gain_label,source_level,nd_filter,
frames_file,frame_count,peak,sat_frames,qc_status,
gain_cfg1,gain_astatus,notes
```

`frames/<sample_id>.csv` 保留设备行字段，并加 `frame_index`。  
`dark/<sample_id>_dark.csv` 同格式。

## 9. 采集命令

先按现场填写 settings CSV，再运行：

```powershell
.venv\Scripts\python src\E1\scripts\e1_capture.py `
  --port COM5 `
  --out src\E1\raw\20261102_E1_TG_001 `
  --settings src\E1\settings\E1_TG_BLOCKS.csv `
  --block T `
  --repeat 2 `
  --frames 30
```

暗场：

```powershell
.venv\Scripts\python src\E1\scripts\e1_capture.py `
  --port COM5 `
  --out src\E1\raw\20261102_E1_TG_001 `
  --settings src\E1\settings\E1_TG_BLOCKS.csv `
  --block T `
  --kind dark `
  --repeat 1 `
  --frames 20
```

G1/G2/G3 重复上述命令，改 `--block`。

## 10. 分析要求

暗减：

```text
z = y - d
```

### 10.1 T 线性

固定 gain：

```text
z = a + b*T
```

报告：

- `z/T`
- 斜率、截距、相对残差
- max/min
- 重复性 SD/SNR

初判：

- 有效区：峰值 10–80% fullscale，SNR >20。
- `z/T` max/min ≤1.05，且无单调趋势。

### 10.2 Gain 线性

固定 T：

```text
z / g_nom
```

报告：

- 相邻档实测比值 / 标称比值
- log-log 斜率
- 重叠档拼接误差

初判：

- 相邻增益比偏差 ±5% 内。
- 重叠档一致。

### 10.3 联合检查

```text
z / (T * g_nom)
```

对有效设置检查是否近似常数。

## 11. 验收与停止

通过：

- 所有有效设置 `sat=0`。
- T 线性、gain 线性至少一段可重复。
- 源谱形状与漂移达标。
- 实际 gain 可确认。

停止：

- 实际 gain 与请求不符。
- `sat=1` 或峰值 >80%。
- 源谱 cosine <0.999 或 E 漂移 >1%。
- 暗场缺失。
- 帧数不足/I2C 错误。
- 设备重启，串口重新出现 `#READY`。

## 12. 交付物

- `src/E1/processed/YYYYMMDD_E1_TG_001/t_linearity.csv`
- `gain_linearity.csv`
- `valid_range.csv`
- `repeatability.csv`
- `source_monitor.csv`
- `summary.md`
- 更新 `src/E1/manifest.csv`
- 更新 `docs/notes/VERIFY.md`

## 13. 已知坑

- 按键无去抖，切档会多步跳；正式采集不用按键。
- `setGain()` 不检查 I2C 写失败，也没有回读；建议先加 `G?`。
- 当前 `#INFO` 的 gain 是本地变量，不等于传感器实际 AGAIN。
- 过曝只标 `sat=1`，不会自动改增益。
- 13–21 的 x32/x64 响应形状变了；不能当 gain 非线性证据。
- 旧扫描/旧 A 只作 legacy，不是当前响应。

## 14. 参考

- `docs/notes/experiments/C0_DATA_PROTOCOL.md`
- `docs/notes/experiments/EXPERIMENT_PLAN.md`
- `src/E1/README.md`
- `docs/notes/VERIFY.md`
- `src/G0/README.md`

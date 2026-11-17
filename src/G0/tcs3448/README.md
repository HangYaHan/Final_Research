# TCS3448 G0 debug

最小 PlatformIO 工程，只读复制 `D:\Code\TCS3448\lib\TCS3448` 驱动。

- 板卡：ESP32-S3-DevKitC-1
- 端口：COM4（CH340）
- I2C：SDA=20，SCL=21
- 固定：ATIME=35，ASTEP=999，gain=x128，AGC off
- 输出：13 通道原始 counts + 饱和标志
- 不调用 `calculateCCTLux()`，不输出 CCT/Lux

## 编译上传

```powershell
C:\Users\Dxr\.platformio\penv\Scripts\platformio.exe run -e debug_scan -t upload --upload-port COM4
```

## 串口

115200 8N1。命令：

```text
I      信息
R 30   采 30 帧
S      单帧
RAW 3  只读诊断：ASTATUS/STATUS2 + 全 18 槽，3 帧
AF 0|1 关闭/开启 FDEN（ADC5；默认开启，FD_GAIN=x0.5）
CLR    清 STATUS 饱和位（条件解除后才会保持 0）
?      帮助
```

## 调试记录

2026-10-29：

- 编译、上传 COM4 成功。
- 传感器 ID 返回 `OK`。
- 固定 `ATIME=35 / ASTEP=999 / gain=x128`，采 30 帧成功。
- 当前读数最大 7 counts，通道稳定，看起来像遮光或传感器未受光。
- 数据：`src/G0/raw/20261029_G0_debug_003/`。
- 状态读取暂关闭；饱和度先由原始 counts 离线判断。
- 已支持 `T <atime> <astep>` 和 `G <gain_idx>` 命令。
- 遮光暗场已采 3 T × 3 g，每组 30 帧；汇总见 `src/G0/processed/dark_summary*.csv`。
- x128 三组全零；x1/x2048 有 0–3 counts，需受光复测确认增益趋势。
- 手电筒受光验证通过：x128/100 ms 均值 455.68；x128/11 ms 51.57；x1/400 ms 14.37；x2048/2.78 ms 230.16。
- 增益/积分时间缩放大致符合标称，传感器响应正常。
- 已加入 2 帧 warm-up 丢弃，避免配置切换后的首帧瞬态。
- 受光汇总：`src/G0/processed/light_summary.csv`。

## storage_scan

脱机存储版，env：

```text
storage_scan
```

功能：

- 13 通道原始 counts；自动增益默认开，可用 `AE 0` 关闭并固定 T/g
- Page A：K1 存 1 条；K2/K3 改 gain；K4 切积分预设；K5 无；K6 去 Page B
- Page B：K1 查看当前样本；K2/K3 翻列表；K6 返回 Page A
- Page A 显示实时峰值 `PK` 和过曝 `OVR:YES/NO`
- Page B 显示文件总数 `FILES:N`
- 每条样本单独存 `/S00001.CSV`；CSV 末尾含 `sat,asat,dsat,als_valid,als_trig,frame_sat,vis2,vis3,astatus_raw,again_status`
- `frame_sat` 来自 ASTATUS 0x94，和该帧 ALS 数据锁存对应；`asat/dsat` 仅作 STATUS2 诊断
- `vis2/vis3` 为 18 通道 SMUX 的额外 VIS/CLEAR 读出；`astatus_raw`/`again_status` 用于帧状态诊断
- 配置存 `/CONFIG.CSV`
- 上位机命令：`I / STATE / ABORT / RESET / AE 0|1 / T <atime> <astep> / G <gain_idx> / AF 0|1 / CLR / A / S / V <id> / R <n> / RAW [n] / EXPORT / CLEAR / ?`
- `AE 0` 关闭自动增益/自动换档，`R` 使用固定 monitor 设置；`AE 1` 恢复自动。
- `ABORT` 清除卡住的 `capture_active/busy/stream`；`RESET` 软重启 ESP32；capture 超时自动恢复。
- `#INFO` 含 `wtime/wen/busy/capture/stream` 诊断字段；`STATE` 返回硬件/固件状态与 `ALS_TRIG` 等标志。
- WTIME 动态配置：`T ≤711.68ms` 用自动节拍；更长积分关闭 WEN，改为连续测量。
- 导出脚本：`src/G0/scripts/export_serial.py`
- 实时 GUI：`src/G0/gui/tcs_live_gui.py`（Tkinter；扫描连接、13 通道实时柱状图、fullscale/peak%、设备/固件/辅助三行状态、VIS2/VIS3 百分比、ASTATUS/AGAIN、frame_sat 红字、Auto/Continuous 状态按钮、T/G 预设、Apply settings、Read once、Last single read、Save last single、Reset、stale 看门狗）
- GUI 集成时间：正常组 ≤711.68 ms；实验组 `996–8000 ms` 标 `[exp]`，WEN=0。
- Reset 后：Auto OFF 时恢复 reset 前 T/g；Auto ON 时恢复自动；固件默认保守组合 `2.78ms/x0.5`。
- GUI 保存：`src/G0/gui/data/tcs_single_YYYYMMDD_HHMMSS.csv`；`data/` 已加入 `.gitignore`。

构建状态：编译成功。  
上传状态：2026-11-13 已上传 COM7 成功（端口由 COM6 变为 COM7）；`I/STATE/ABORT/RESET/AE/T/G/R` 自测通过。当前 `ae=1, mon_atime=65, mon_astep=999, samples=81, next_id=82`；上传未擦 SPIFFS。

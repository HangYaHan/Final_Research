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

### OLED 相对谱包络

测量页按 K1 保存成功后立即进入 `R3 11CH` 谱图。横轴为 400–780 nm，纵轴为峰值归一化的相对强度。`PK` 显示包络最大值对应的网格波长。谱图页按 K6 回测量页，回测量页后按 K6 进入样本列表。列表 K2/K3 选样本，K1 查看详情，再按 K1 进入物理反演；旧 PCA 系列页面可从谱图继续按 K1 查看。

物理反演使用 R3 响应矩阵，去掉 NIR 和 F8，先做固定参数的正则化非负最小二乘，再以 σ = 20 nm 平滑。串口 `P <id>` 可读回设备计算的 381 点归一化包络，用于验证。物理反演页面检查文件中的饱和标志与锁存增益。

补采前先台架核验新版曝光。手动模式用 `AE 0`、`T <atime> <astep>`、`G <gain_idx>` 设置同一套预览和存储曝光，然后用 `S` 保存。用 `AE 1` 恢复自动模式。自动拍摄按曝光量在支持的档位中逐步试探，要求硬件帧饱和为零且最大 ALS 计数不超过软件满量程的 90%。切档后会读回配置、丢弃过渡帧并核验锁存增益。串口 `#CAPTURE_DONE` 同时记录 ALS 饱和和独立的闪烁饱和字段 `fd_sat`。CSV 表头保持兼容，`sat` 现同时反映硬件帧饱和和软件峰值保护。采集时的 ALS 峰值检查包括 VIS2、VIS3。

脱机存储版，env：

```text
storage_scan
```

功能：

- 13 通道原始 counts；自动增益默认开，可用 `AE 0` 关闭并固定 T/g
- Page A：户外默认手动 x4 / 44.48 ms。K1 存 1 条；K2 降增益；K3 升增益；K4 循环切换 2.78、11.12、44.48、183.48、366.96 ms；K5 切换自动与手动；K6 去 Page B。
- `WAIT FRAME` 等待新配置下的读数，`SAT - LOWER G/T` 表示需降曝光，`FRAME OK` 表示最新监视帧通过状态检查。K1 触发独立实拍，手动保存也检查锁存增益及 ALS 饱和。成功后 `LAST` 为最近样本 ID。
- Page B：K1 查看当前样本；K2/K3 翻列表；K6 返回 Page A
- Page A 显示实时峰值 `PK` 和过曝 `OVR:YES/NO`
- Page B 显示文件总数 `FILES:N`
- 每条样本单独存 `/S00001.CSV`；CSV 末尾含 `sat,asat,dsat,als_valid,als_trig,frame_sat,vis2,vis3,astatus_raw,again_status`
- `frame_sat` 来自 ASTATUS 0x94，和该帧 ALS 数据锁存对应；`asat/dsat` 仅作 STATUS2 诊断
- `vis2/vis3` 为 18 通道 SMUX 的额外 VIS/CLEAR 读出；`astatus_raw`/`again_status` 用于帧状态诊断
- 配置存 `/CONFIG.CSV`
- 上位机命令：`I / STATE / ABORT / RESET / AE 0|1 / T <atime> <astep> / G <gain_idx> / A / S / V <id> / R <n> / EXPORT / CLEAR / ?`
- `AE 0` 关闭自动增益/自动换档，`R` 使用固定 monitor 设置；`AE 1` 恢复自动。
- 自动曝光：26 级 capture stage，目标 58% fullscale，可接受 35–80%；monitor 在 gain 到边界后自动选 `2.78/11.12/44.48/183.48 ms`，可接受 15–85%。
- `ABORT` 清除卡住的 `capture_active/busy/stream`；`RESET` 软重启 ESP32；capture 超时自动恢复。
- `#INFO` 含 `wtime/wen/busy/capture/stream` 诊断字段；`STATE` 返回硬件/固件状态与 `ALS_TRIG` 等标志。
- WTIME 动态配置：`T ≤711.68ms` 用自动节拍；更长积分关闭 WEN，改为连续测量。
- 导出脚本：`src/G0/scripts/export_serial.py`
- 实时 GUI：`src/G0/gui/tcs_live_gui.py`（Tkinter；扫描连接、13 通道实时柱状图、fullscale/peak%、设备/固件/辅助三行状态、VIS2/VIS3 百分比、ASTATUS/AGAIN、frame_sat 红字、Auto/Continuous 状态按钮、T/G 预设、Apply settings、Read once、Last single read、Save last single、Reset、stale 看门狗）
- GUI 集成时间：正常组 ≤711.68 ms；实验组 `996–8000 ms` 标 `[exp]`，WEN=0。
- Reset 后：Auto OFF 时恢复 reset 前 T/g；Auto ON 时恢复自动；固件默认保守组合 `2.78ms/x0.5`。
- GUI 保存：`src/G0/gui/data/tcs_single_YYYYMMDD_HHMMSS.csv`；`data/` 已加入 `.gitignore`。

构建状态：编译成功。  
上传状态：2026-11-13 已上传 COM7 成功（端口由 COM6 变为 COM7）；`I/STATE/ABORT/RESET/AE/T/G/R` 自测通过。2026-11-18 先执行 `CLEAR`（清空前 `samples=81, next_id=82`，未导出，不可恢复）；随后设备采到并导出 `S00001–S00011` 共 11 个样本，导出副本在 `unarchived/20261118_TCS3448_storage_export/`。2026-11-25 再执行 `CLEAR`（清空前 `samples=11, next_id=12`，副本已存在），清后 `samples=0, next_id=1`。上传未擦 SPIFFS。

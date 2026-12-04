# src/G0

[2026-11-27 台架数据索引](../../docs/notes/experiments/20261127_LED_ambient_bench.md) 记录了各次采集的条件、原始文件、固件状态及待核事项。

补采前台架调试可使用新版 **TCS3448 台架工作台**。在仓库根目录运行：

```powershell
.venv/Scripts/python.exe -B src/G0/gui/tcs_bench.py
```

选择设备串口并连接 `storage_scan`（115200 8N1）。连接后可查看设备状态，应用手动曝光或开启自动曝光，读取 1–500 帧监视数据，拍摄并存入设备，以及按 ID 查看已存样本。通道图显示 13 个采集通道及可用的 VIS2/VIS3，诊断区显示请求与锁存增益、ALS 饱和及固件提供的独立闪烁饱和字段。手动配置能否用于存储由烧录的固件实现决定，补采请使用已修复版本。

“保存会话帧 CSV”导出本次应用收到的监视帧及读回样本，包含主机接收时间和串口名。“导出设备样本”先核对设备的样本总数，完整接收并校验后，在所选位置新建带时间的目录，保留逐样本 `DATA/Sxxxxx.CSV` 和 `logs/serial.log`。正式采集请选择 `src/G0/raw/` 下对应位置并按 C0 登记。“保存串口日志”另存当前会话的命令和响应，可用于追查换档或超时。

G0 dry-run 数据、TCS3448 调试与脱机存储入口。

```text
src/G0/
├─ tcs3448/              # PlatformIO debug_scan / storage_scan
├─ scripts/              # 串口采集、导出、汇总、配对
├─ raw/                  # 原始数据，不进 git
└─ processed/            # 暗场/受光/配对/去重/审计/preliminary
```

## 2026-11-02 G0 数据分析入口

- 原始数据：`raw/20261102_G0_pairing/`
- TCS：`tcs/S00001.CSV`–`S00012.CSV`；S00001 为试采。
- HPCS：`hpcs/` 11 个唯一文件；10 个完全重复文件已删除。
- 配对表：`processed/20261102_pairing.csv`
- 重复记录：`processed/20261102_HPCS_duplicates.csv`
- 审计输出：`processed/20261102_g0_audit/`
- manifest：`manifest.csv`
- 标签：S00002/S00003 ENV；S00004 L1 MAX；S00005 L2 MAX；S00006 L2 MAX diff gain/time；S00007 L3 RANDOM；S00008 L3 MAX；S00009 L1+L2 MAX；S00010 L2+L3 MAX；S00011 L1+L3 MAX；S00012 L1+L2+L3 MAX。
- TCS 每文件 21 字段，原始 counts；HPCS 为 GB18030、401 点。
- TCS `ms` 是设备 uptime，不是墙钟；配对按 HPCS 时间顺序，不按墙钟同步。
- S00002 HPCS 全零、E=0；排除。有效对为 S00003–S00012 共 10 条。
- G0 dry-run 链路已完成；严格 C0 仍为 `conditional`：暗场为 10/29 近似、几何无照片、无逐样本墙钟。见 `processed/20261102_g0_audit/g0_acceptance.md`。

```powershell
.venv\Scripts\python src\G0\scripts\g0_audit.py
.venv\Scripts\python -m unittest discover -s src\G0\tests -v
.venv\Scripts\python src\G0\scripts\preliminary_20261102.py
```

## TCS3448 调试

```powershell
cd src\G0\tcs3448
C:\Users\Dxr\.platformio\penv\Scripts\platformio.exe run -e debug_scan -t upload --upload-port COM4
```

串口协议：`I` 查信息；`R 30` 采 30 帧；`S` 单帧；`?` 帮助。

```powershell
.venv\Scripts\pip install pyserial
.venv\Scripts\python src\G0\scripts\capture_serial.py --port COM4 --frames 30 --source debug
```

输出到 `src/G0/raw/<日期>_G0_debug_001/`：`meta.yaml`、`samples.csv`、`frames/raw.csv`、`logs/serial.log`、`qc.csv`。不计算 hash。

遮光暗场 3 T × 3 g 汇总：`src/G0/processed/dark_summary.csv`、`dark_summary_overall.csv`。
手电筒受光验证汇总：`src/G0/processed/light_summary.csv`。传感器响应与增益/积分时间缩放大致相符。

## storage_scan 脱机存储

```powershell
cd src\G0\tcs3448
C:\Users\Dxr\.platformio\penv\Scripts\platformio.exe run -e storage_scan -t upload --upload-port COM4
```

- Page A：K1 存 1 条；K2/K3 改 gain；K4 切积分预设；K6 去 Page B。
- Page B：K1 查看当前样本；K2/K3 翻列表；K6 返回 Page A。
- Page A 显示 `PK` 与 `OVR:YES/NO`；Page B 显示 `FILES:N`。
- 每条样本单独存 `/S00001.CSV`，配置存 `/CONFIG.CSV`。
- 串口命令：`I/G/T/P/S/V/R/EXPORT/CLEAR`。
- 导出到电脑：

```powershell
.venv\Scripts\python src\G0\scripts\export_serial.py --port COM4 --out src\G0\raw\20261102_G0_export
```

数据写 ESP32-S3 片内 SPIFFS，不接电脑时用充电宝供电。2026-11-02 记录：已上传 COM4；`I/S/V/EXPORT/CLEAR` 自测通过；最后一次查询 `samples=12, T=200.16ms, gain=x32`。2026-11-18 当前设备在 COM7：先清空，后采到并导出 `S00001–S00011`；当前 `samples=11, next_id=12`，导出在 `unarchived/20261118_TCS3448_storage_export/`。

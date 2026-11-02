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

脱机存储版，env：

```text
storage_scan
```

功能：

- 13 通道原始 counts，AGC off
- Page A：K1 存 1 条；K2/K3 改 gain；K4 切积分预设；K5 无；K6 去 Page B
- Page B：K1 查看当前样本；K2/K3 翻列表；K6 返回 Page A
- Page A 显示实时峰值 `PK` 和过曝 `OVR:YES/NO`
- Page B 显示文件总数 `FILES:N`
- 每条样本单独存 `/S00001.CSV`
- 配置存 `/CONFIG.CSV`
- 上位机命令：`I/G/T/P/S/V/R/EXPORT/CLEAR`
- 导出脚本：`src/G0/scripts/export_serial.py`

构建状态：编译成功。  
上传状态：已上传 COM4 成功；`I/S/V/EXPORT/CLEAR` 自测通过。设备当前为 `storage_scan`，最后一次查询为 `T=200.16ms, gain=x32, samples=12`。12 条样本已导出并归档到 `src/G0/raw/20261102_G0_pairing/`；设备内数据尚未清除。

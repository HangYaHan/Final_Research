# 验证记录

最后更新：2026-10-27

## 2026-10-27 阶段 1 文档与数据骨架

### Python 环境

命令：

```powershell
python --version
python -c "import numpy, matplotlib; print(numpy.__version__, matplotlib.__version__)"
```

结果：

```text
Python 3.14.3
numpy 2.4.4
matplotlib 3.10.9
```

### toy_spectrometer.py

命令：

```powershell
python src\teaching\toy_spectrometer.py
```

结果：通过。关键输出：

```text
A*x1 = [3. 3.]  A*x2 = [3. 3.]
rank(A)= 2
singular values: [3.1623 0.    ]
bad prior: AB rank=1
good prior: AB singular values=[2.618 0.382], rank=2
whitening: W Sigma W^T = [[1. 0.] [0. 1.]]
```

输出目录：`src/teaching/processed/toy/`。

说明：脚本中的 Ridge 示例仅用于演示小奇异值/正则化，不表示 Ridge 在所有情况下优于最小二乘。该脚本不产生论文结果。

### 新原始数据 junction

命令：

```powershell
Get-Item -LiteralPath "D:\Code\Final_Research\data\raw" | Select-Object FullName,LinkType,Target
```

结果：

```text
FullName : D:\Code\Final_Research\data\raw
LinkType : Junction
Target   : {D:\Data\Final_Research\raw}
```

状态：通过。新原始数据根目录已建立；尚未采集数据。

### 文本迁移检查

已确认存在：

```text
docs/notes/scope.md
docs/notes/decisions.md
docs/notes/archive/outline_v0.1_original.md
docs/notes/experiments/EXPERIMENT_PLAN.md
docs/notes/experiments/C0_DATA_PROTOCOL.md
docs/notes/theory/measurement_to_pca_svd.md
docs/refs/technical_index_2026-10-27.md
docs/refs/technical_crosswalk.csv
docs/data/LEGACY_DATA.md
src/teaching/toy_spectrometer.py
data/README.md
data/legacy/README.md
```

`unarchived/` 四份原文件已移入 `docs/archive/import_2026-10-27/`。

### 未执行

- 未运行 E1/E2；
- 未搭建采集软件；
- 未迁移旧原始数据；
- 未迁移 TCS3448/染料代码；
- 未更新 `docs/refs/metadata.csv`；
- 未 commit。

> 2026-10-28：以上 `data/`、`LEGACY_DATA` 相关记录为历史；这些路径已移除。

## 2026-10-28 PDF 抽取与文献库

环境：

```powershell
py -3.13 -m venv .venv
.venv\Scripts\pip install "markitdown[pdf]" pypdf
```

命令：

```powershell
.venv\Scripts\python src\refs\extract.py
.venv\Scripts\python src\refs\build_index.py
.venv\Scripts\python src\refs\check.py
.venv\Scripts\python src\refs\search.py "spectrometer" --limit 5
```

结果：

```text
19 篇文献转换成功，共 356 页
检查：19 documents，0 errors，0 warnings
索引 tokenizer=trigram
检索 "spectrometer" 返回 01 / page 11 等结果
```

手册：

```text
src/C0/TCS3448/datasheet.md   58 页
src/C0/HPCS320/manual.md      35 页，第 1 页为图片页，无文本
```

说明：MarkItDown 逐页转换，保留 `<!-- page: N -->`；不做 OCR；不计算 hash。

## 2026-10-28 C0 v1.0 冻结检查

- `C0_DATA_PROTOCOL.md` 版本为 v1.0，状态已冻结。
- 主指标区间：400–780 nm；原始保存 380–780 nm。
- 重建 13 维：F1/F2/FZ/F3/F4/FY/F5/FXL/F6/F7/F8/NIR/VIS；flicker 不入模。
- HPCS-320 绝对量按厂家校准使用，`absolute_spd_verified=false`；必须记录几何。
- TCS3448 余弦矫正器参数 `unknown`；E2 必须重标 A。
- 原始数据路径：`src/<experiment_id>/raw/<YYYYMMDD>_<run_id>/`，含 `meta.yaml`、`samples.csv`、frames/dark/reference/geometry/logs/qc。
- C0 资产在 `src/C0/`；G0 入口在 `src/G0/raw/`。

## 2026-10-29 G0 TCS3448 串口调试

命令：

```powershell
C:\Users\Dxr\.platformio\penv\Scripts\platformio.exe run -e debug_scan -t upload --upload-port COM4
.venv\Scripts\python src\G0\scripts\capture_serial.py --port COM4 --frames 30 --source current_setup --out src\G0\raw\20261029_G0_debug_003
```

结果：

```text
编译成功
上传 COM4 成功
传感器 ID: OK
30 帧采集完成
最大原始计数: 7
饱和帧: 0
```

数据：`src/G0/raw/20261029_G0_debug_003/`。当前读数很低，需确认传感器是否遮光或未受光。

### 遮光暗场 3 T × 3 g

命令示例：

```powershell
.venv\Scripts\python src\G0\scripts\capture_serial.py --port COM4 --frames 30 --source dark_covered --atime 143 --astep 999 --gain 12 --out src\G0\raw\20261029_G0_dark_006_x2048_400ms
```

共 9 组，每组 30 帧，全部 0 饱和。汇总：

```text
src/G0/processed/dark_summary.csv
src/G0/processed/dark_summary_overall.csv
```

结果：

```text
x128: 三组全部 0 counts
x1:   全通道均值 0.026–0.080，最大 4
x2048: 全通道均值 1.67–1.92，最大 3
```

说明：计数极低，符合遮光暗场；但增益趋势不单调，需受光复测确认。该批为 G0 调试数据，不是正式 E1.1 结论。

### 手电筒受光验证

命令示例：

```powershell
.venv\Scripts\python src\G0\scripts\capture_serial.py --port COM4 --frames 30 --source flashlight --atime 35 --astep 999 --gain 8 --out src\G0\raw\20261029_G0_light_004_T35_G8_warm
```

结果：

```text
x128 / 100.08 ms: mean_all=455.68, max=1005
x128 / 11.12 ms:  mean_all=51.57, max=117
x1 / 400.32 ms:   mean_all=14.37, max=33
x2048 / 2.78 ms:  mean_all=230.16, max=524
```

归一化后与标称增益/积分时间大致相符，传感器响应正常。固件已加 2 帧 warm-up 丢弃。汇总：`src/G0/processed/light_summary.csv`。

### storage_scan 编译与上传

```powershell
C:\Users\Dxr\.platformio\penv\Scripts\platformio.exe run -e storage_scan
```

结果：编译成功，`firmware.bin` 377105 bytes，RAM 6.2%，Flash 11.3%。

上传：

```powershell
C:\Users\Dxr\.platformio\penv\Scripts\platformio.exe run -e storage_scan -t upload --upload-port COM4
```

结果：成功。

串口自测：

```text
CLEAR -> #CLEARED
I -> #INFO,atime=35,astep=999,T=100.08ms,gain_idx=8,gain=x128,agc=off,samples=0
S -> #STORED,id=1,sat=0
EXPORT -> #EXPORT_BEGIN / #FILE,S00001.CSV / CSV header + row / #EXPORT_END
CLEAR -> 样本数归零
```

导出脚本测试：

```powershell
.venv\Scripts\python src\G0\scripts\export_serial.py --port COM4 --out src\G0\raw\20261029_G0_export_test
```

结果：`files=1`，`S00001.CSV` 159 bytes。CSV 字段数与 header 一致。测试后已 CLEAR，设备恢复 `T=35/999, gain=x128, samples=0`。

### storage_scan 两页 UI 与按键修复

- 加入 Page A / Page B：Page A 状态与频谱，Page B 样本列表。
- K6 切换页面；Page B 中 K2/K3 翻页。
- K1 存样本后显示 `SAVED #id`。
- 去掉 K5 连存 30 条和 `B` 命令。
- 按键改为统一边沿检测。
- 编译、上传 COM4 成功。
- `S/EXPORT/CLEAR` 串口自测通过。
- Page A 增加 `PK` 与 `OVR:YES/NO`；Page B 增加 `FILES:N`。
- Page B K1 读取当前 `Sxxxxx.CSV`，详情显示 T/gain/sat/13 通道。
- 串口 `V 1` 验证通过：`S00001` 的 id/ms/atime/astep/T/gain/sat/13 通道全部正确。
- OLED 显示与 K1/K2/K3/K6 实际按键效果需用户在设备上确认。

### 2026-11-02 导出全部样本

```powershell
.venv\Scripts\python src\G0\scripts\export_serial.py --port COM4 --out unarchived\20261102_TCS3448_G0_export
```

结果：`files=12`，导出 `S00001.CSV`–`S00012.CSV`。每个文件 21 字段，header 与数据行字段数一致；全部 `sat=0`。原始串口日志：`logs/serial.log`。

### 2026-11-02 G0 归档与 HPCS 去重

- 归档目录：`src/G0/raw/20261102_G0_pairing/`。
- 保留 TCS 12 条；S00001 标 `trial`，S00002–S00012 参与配对。
- HPCS 保留 11 个唯一文件；删除 10 个完全重复文件。
- 重复对：401 点光谱、照度、CCT 完全相同，时间差 4–8 秒；保留后保存文件。
- 配对表：`src/G0/processed/20261102_pairing.csv`（12 行；1 trial + 1 excluded + 10 paired）。
- 重复记录：`src/G0/processed/20261102_HPCS_duplicates.csv`（10 行）。
- `unarchived/20261102-00/` 保留 15:00 前 6 个 HPCS 文件；`unarchived/20261102_TCS3448_G0_export/` 已清空删除。

## 2026-11-02 G0 审计、指标单测与 preliminary

### G0 审计

```powershell
.venv\Scripts\python src\G0\scripts\g0_audit.py
```

结果：

```text
wrote src\G0\manifest.csv rows=48
wrote src\G0\processed\20261102_g0_audit
```

输出：`meta.yaml`、`samples.csv`、`qc.csv`、`missing_fields.csv`、`split_units.csv`、`sanity_summary.md`、`g0_acceptance.md`。

结论：S00001 试采、S00002 零参考排除；S00003–S00012 为 10 条有效对。严格 C0 状态为 `conditional`，原因：暗场为 10/29 近似、几何无照片、无逐样本墙钟。

### 指标单测

```powershell
.venv\Scripts\python -m unittest discover -s src\G0\tests -v
```

结果：

```text
Ran 9 tests in 0.002s
OK
```

覆盖：rel-L2、RMSE、SAM、零向量、CIE 1931 xy、Δu'v'、CCT、波段积分、质心、峰值波长。

### Preliminary

```powershell
.venv\Scripts\python src\G0\scripts\preliminary_20261102.py
```

结果：

```text
wrote src\G0\manifest.csv rows=48
wrote preliminary outputs to ...\src\G0\processed\20261102_g0_audit
```

关键观察：

- S00005/S00006 同源重复：形状 cosine=0.99998，rel-L2=0.0064，按曝光归一化尺度比=0.9905；参考 E 差 0.38%，CCT 差 1.0。
- HPCS 元数据 xy 与 CIE 1931 积分最大差 0.0012。
- n=10，单帧，T/g 不同；无 A，不能算重建精度。所有 preliminary 结果只作探索。

### 说明

- 未改 raw；审计输出放 processed。
- 未 commit。
- `manifest.csv` 记录 raw/derived/code，不计算 hash。

## 2026-11-02 Legacy TCS3448 响应重算

命令（系统 Python，需 openpyxl/numpy/matplotlib）：

```powershell
python src\E1\scripts\legacy_response_20260918.py
```

输入：

- 旧扫描：`D:\Code\TCS3448\data\20260918-133220\MONO.CSV`
- 旧对照：同目录 `absolute_response.csv`
- 新功率：`unarchived\200W钨灯单色光功率测量_400-1100nm.xlsx`

结果：

```text
new response: 251 points, 400-900 nm
power: 400-1100 nm, 71 points
```

输出：`src/E1/processed/legacy_tcs3448_20260918/`。

关键点：

- 旧 MONO 主扫描 261 点，380–900 nm，step 2 nm，gain x2048；跳过前 5 行调试。
- 新功率表 400–1100 nm、step 10 nm、mW；插值到 2 nm 网格。
- 计算 `R = raw / P_new`；积分时间未在旧归档中记录，因此不是物理绝对灵敏度。
- 旧/新功率形状相关 0.833，rms(log)=0.835；响应差异不能直接归因于新的传感器失配。
- 多数通道旧/新归一化响应相关 >0.96；FZ 0.914、VIS 0.704 较差。
- 不是当前 A；E2 必须重新标定。

## 2026-11-02 TCS3448 S00013-S00021 导出与 gain 线性预检

设备只读查询：`storage_scan`，COM4，`samples=29, next_id=30`，当前 `gain=x2048`。

导出：

```powershell
.venv\Scripts\python src\G0\scripts\export_serial.py --port COM4 --out unarchived\20261102_TCS3448_export_all
```

结果：29 个文件。按用户要求只保留 S00013–S00021：

```text
unarchived/20261102_TCS3448_S00013-S00021/
├─ DATA/S00013.CSV ... S00021.CSV
├─ logs/export_S00013-S00021.log
└─ README.md
```

未清除设备数据；未改设备配置。

分析：

```powershell
python src\E1\scripts\gain_linearity_20261102.py
```

输出：`src/E1/processed/20261102_gain_linearity_S00013-S00021/`。

结果：

```text
S00013-S00021: T=100.08 ms, sat=0, gains x1/x2/x4/x8/x16/x32/x64
x1/x8 duplicates: CV < 2.3%
source shape cosine vs x8: x1-x16 > 0.9998; x32 0.9943; x64 0.9880
```

结论：

- x1–x16 响应形状稳定；x32/x64 形状变蓝，源漂移或通道增益不一致，无法区分。
- x8→x16 宽带通道比值约 1.00–1.01，可作初步一致证据。
- x32/x64 的 `counts/gain` 上升不能当传感器 gain 非线性；源/通道形状变化混淆。
- F1/F2/F8/NIR 在 x8 低信号，百分比不可当结论。
- 本批不是正式 E1；需稳定源、重复档、CFG1/ASTATUS 回读。
- 设备按键切增益跳档仍未复现/定位；当前只保留证据，不改固件。`buttons.read()` 无去抖，样本序列出现 x64→x512、x256→当前 x2048，符合多次跳档；下一步用串口 `G 11`/`G 12` 加 `CFG1`/`ASTATUS` 回读复现。

## 2026-11-02 E1-TG 采集要求导出与采集脚本冒烟

新增：

- `docs/notes/experiments/E1_TG_ACQUISITION_REQUIREMENTS.md`
- `docs/notes/experiments/E1_TG_QUICK_CHECKLIST.md`
- `src/E1/settings/E1_TG_BLOCKS.csv`
- `src/E1/scripts/e1_capture.py`

编译：

```powershell
.venv\Scripts\python -m py_compile src\E1\scripts\e1_capture.py
```

结果：通过。

冒烟命令（临时目录，不参与正式数据）：

```powershell
.venv\Scripts\python src\E1\scripts\e1_capture.py --port COM4 --out <temp> --settings <temp>\smoke.csv --block SMOKE --repeat 1 --frames 1 --warmup 0
```

结果：

```text
smoke_light_r1: T=100.08 gain=x2048 peak=517 sat=0 ok
```

说明：

- 解析 `storage_scan` 的 `R 1` 输出成功；写 frames、samples、qc、meta、serial.log 成功。
- 冒烟未存储样本，未清除设备数据；设备仍为 `T=100.08 ms, gain=x2048`。
- 临时目录已删除。
- 正式采集脚本尚未接入 `CFG1`/`ASTATUS` 回读；要求文档已将其列为采集前控制项。

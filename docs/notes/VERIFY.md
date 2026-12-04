# 验证记录

## 2026-11-27 HPCS 路径归档核验

- 今日 23 份 HPCS 原始导出迁至 `src/G0/raw/20261127_HPCS_bench_reference/reference/`，文件大小与迁前一致，G0 manifest 中逐份存在。
- 归档后以 `.venv/Scripts/python.exe -B` 分别执行 `src/E2/scripts/audit_envelope_representation.py`、`audit_latent_then_envelope.py`、`evaluate_learned_spectrum_prior.py`，三项成功。今日源文件旧路径已从活动分析和 manifest 迁移。

## 2026-11-27 原谱学习先验小样本试验

- `.venv/Scripts/python.exe -B src/E2/scripts/evaluate_learned_spectrum_prior.py` 通过，生成四种方法对 11 条光谱的 44 行指标、381 点逐波长输出和两张图。训练分别排除整盏 LED 或整批外场，未使用同轮连拍作为独立训练样本。
- 三盏 LED 留出中，岭回归先验加 R3 约束的原谱误差中位数为 5.67%，无最终平滑的物理反演为 11.54%。只用三盏 LED 训练后对八条外场测试，前者中位数为 56.51%，PCA+Ridge 八条无有效非负输出。图中无效输出不计为零误差。小样本探索不用于部署。

## 2026-11-27 宽带与候选蓝峰反演

- `.venv/Scripts/python.exe -B src/E2/scripts/audit_optional_blue_peak.py` 成功，比较三盏 LED 的正式首轮与八组外场数据。全部输出有效。候选规则允许 LED B、C 的 450 nm 蓝峰，却高估相对峰高。S00130 也出现明显宽带误差加重，未部署。
- 输出见 `src/E2/processed/20261127_optional_blue_peak/`。省略通道用于敏感性诊断。候选峰中心仍由全体通道选定，省略通道的误差不能解释为独立交叉验证。

## 2026-11-27 LED 正式区分采集脚本

- `.venv/Scripts/python.exe -B src/G0/scripts/capture_led_identification.py A 1 --port COM6` 通过。试读验证 x4 / 183.48 ms 后，读取 10 帧，峰值 264，四项饱和标志及配置不一致计数均为零。原始帧、串口日志和诊断已落盘登记，HPCS 文件待收。

## 2026-11-27 ESP32 OLED 物理反演

- `.venv/Scripts/python.exe -B src/E2/scripts/export_r3_oled_model.py` 生成 11 通道 R3 常量。使用主机 g++ 编译同一求解器，以 8 条外场帧对照 Python。
- COM7 的 131 个样本已导出并逐份读回验证，备份在 `src/G0/raw/20261127_172256_G0_r3_preflash_backup/`。运行 `platformio.exe run -e storage_scan -t upload --upload-port COM7` 成功，设备重启后仍有 131 条。
- 实机通过串口 `P <id>` 读取 S00124–S00131 的 381 点结果，逐点对照 Python 的去 F8、去 NIR 两阶段反演，峰值归一化绝对差的最大值为 0.00004297。实体按键与 OLED 外观未现场观察。

## 2026-11-27 户外独立采集固件

- `platformio.exe run -e storage_scan` 在 `src/G0/tcs3448/` 成功。默认手动 x4 / 44.48 ms，增加 Page A 按键曝光选择、监视 QC 和最近样本 ID。手动存储拒收 ALS 数字或模拟饱和。
- 通过 COM7 导出并核验 123 个样本至 `src/G0/raw/20261127_164107_G0_field_preflash_backup/`。首次烧录遇到启动曝光配置错误，加入延迟和有限次重试后重新烧录，`platformio.exe run -e storage_scan -t upload --upload-port COM7` 成功。发 `RESET` 后直接读到两条 x4 / 44.48 ms 监视帧，锁存增益匹配。设备仍报告 123 条样本，S00123 回读与备份一致。按键与 OLED 显示待现场核验。

## 2026-11-27 先拟合入射谱再取包络

- `.venv/Scripts/python.exe -B src/E2/scripts/audit_latent_then_envelope.py` 成功，写出当前室内场景的模拟与实测对照，以及 198 条历史 HPCS 光谱的成对仿真指标（396 行）。
- 沿用正则系数 0.03 时，当前室内场景基线重现约 16.5%–16.6% 的实测包络误差。两阶段路线约 8.25%–8.45%。历史使用 HPCS 生成理想通道，未使用旧 TCS 观测。未据此次场景选定最终参数，跨场景实机验证待采。

## 2026-11-27 室内环境光包络表示诊断

- `.venv/Scripts/python.exe -B src/E2/scripts/audit_envelope_representation.py` 成功。对两条 HPCS 参考完成直接非负拟合及两类仿真通道各五档正则对照，输出 22 个对照条目及 381 个波长点。
- 同一平滑基直接拟合包络误差约 0.49%–0.50%，497 nm 误差约 +0.0003 至 +0.0004。原正则强度 0.03 下，用原始谱仿真通道时 497 nm 误差约 −0.14，用平滑包络仿真通道时改为约 +0.06。前者符合设备观测原始光谱的实验逻辑。两条参考来自同一室内场景，正则扫描用于解释现象，待独立验证后选参。

## 2026-11-27 室内环境光通道残差回放

- `.venv/Scripts/python.exe -B src/E2/scripts/audit_ambient_channel_replay.py` 成功。对两条 HPCS 参考分别验证全部通道残差回放能复现实测反演，输出逐通道、逐帧及图件。
- 五帧单独反演在 497 nm 的峰归一化值为 0.4405–0.4440。两条参考中，合成无噪声通道已出现约 0.137–0.140 的低估，实测通道再降低约 0.055–0.059。F3 单通道残差回放降低约 0.048–0.049。此回放检验反演对当前残差的敏感性，通道失配成因待核。

最后更新：2026-10-27

## 2026-10-27 阶段 1 文档与数据骨�?

### Python 环境

命令�?

```powershell
python --version
python -c "import numpy, matplotlib; print(numpy.__version__, matplotlib.__version__)"
```

结果�?

```text
Python 3.14.3
numpy 2.4.4
matplotlib 3.10.9
```

### toy_spectrometer.py

命令�?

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

输出目录：`src/teaching/processed/toy/`�?

说明：脚本中�?Ridge 示例仅用于演示小奇异�?正则化，不表�?Ridge 在所有情况下优于最小二乘。该脚本不产生论文结果�?

### 新原始数�?junction

命令�?

```powershell
Get-Item -LiteralPath "D:\Code\Final_Research\data\raw" | Select-Object FullName,LinkType,Target
```

结果�?

```text
FullName : D:\Code\Final_Research\data\raw
LinkType : Junction
Target   : {D:\Data\Final_Research\raw}
```

状态：通过。新原始数据根目录已建立；尚未采集数据�?

### 文本迁移检�?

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

`unarchived/` 四份原文件已移入 `docs/archive/import_2026-10-27/`�?

### 未执�?

- 未运�?E1/E2�?
- 未搭建采集软件；
- 未迁移旧原始数据�?
- 未迁�?TCS3448/染料代码�?
- 未更�?`docs/refs/metadata.csv`�?
- �?commit�?

> 2026-10-28：以�?`data/`、`LEGACY_DATA` 相关记录为历史；这些路径已移除�?

## 2026-10-28 PDF 抽取与文献库

环境�?

```powershell
py -3.13 -m venv .venv
.venv\Scripts\pip install "markitdown[pdf]" pypdf
```

命令�?

```powershell
.venv\Scripts\python src\refs\extract.py
.venv\Scripts\python src\refs\build_index.py
.venv\Scripts\python src\refs\check.py
.venv\Scripts\python src\refs\search.py "spectrometer" --limit 5
```

结果�?

```text
19 篇文献转换成功，�?356 �?
检查：19 documents�? errors�? warnings
索引 tokenizer=trigram
检�?"spectrometer" 返回 01 / page 11 等结�?
```

手册�?

```text
src/C0/TCS3448/datasheet.md   58 �?
src/C0/HPCS320/manual.md      35 页，�?1 页为图片页，无文�?
```

说明：MarkItDown 逐页转换，保�?`<!-- page: N -->`；不�?OCR；不计算 hash�?

## 2026-10-28 C0 v1.0 冻结检�?

- `C0_DATA_PROTOCOL.md` 版本�?v1.0，状态已冻结�?
- 主指标区间：400�?80 nm；原始保�?380�?80 nm�?
- 重建 13 维：F1/F2/FZ/F3/F4/FY/F5/FXL/F6/F7/F8/NIR/VIS；flicker 不入模�?
- HPCS-320 绝对量按厂家校准使用，`absolute_spd_verified=false`；必须记录几何�?
- TCS3448 余弦矫正器参�?`unknown`；E2 必须重标 A�?
- 原始数据路径：`src/<experiment_id>/raw/<YYYYMMDD>_<run_id>/`，含 `meta.yaml`、`samples.csv`、frames/dark/reference/geometry/logs/qc�?
- C0 资产�?`src/C0/`；G0 入口�?`src/G0/raw/`�?

## 2026-10-29 G0 TCS3448 串口调试

命令�?

```powershell
C:\Users\Dxr\.platformio\penv\Scripts\platformio.exe run -e debug_scan -t upload --upload-port COM4
.venv\Scripts\python src\G0\scripts\capture_serial.py --port COM4 --frames 30 --source current_setup --out src\G0\raw\20261029_G0_debug_003
```

结果�?

```text
编译成功
上传 COM4 成功
传感�?ID: OK
30 帧采集完�?
最大原始计�? 7
饱和�? 0
```

数据：`src/G0/raw/20261029_G0_debug_003/`。当前读数很低，需确认传感器是否遮光或未受光�?

### 遮光暗场 3 T × 3 g

命令示例�?

```powershell
.venv\Scripts\python src\G0\scripts\capture_serial.py --port COM4 --frames 30 --source dark_covered --atime 143 --astep 999 --gain 12 --out src\G0\raw\20261029_G0_dark_006_x2048_400ms
```

�?9 组，每组 30 帧，全部 0 饱和。汇总：

```text
src/G0/processed/dark_summary.csv
src/G0/processed/dark_summary_overall.csv
```

结果�?

```text
x128: 三组全部 0 counts
x1:   全通道均�?0.026�?.080，最�?4
x2048: 全通道均�?1.67�?.92，最�?3
```

说明：计数极低，符合遮光暗场；但增益趋势不单调，需受光复测确认。该批为 G0 调试数据，不是正�?E1.1 结论�?

### 手电筒受光验�?

命令示例�?

```powershell
.venv\Scripts\python src\G0\scripts\capture_serial.py --port COM4 --frames 30 --source flashlight --atime 35 --astep 999 --gain 8 --out src\G0\raw\20261029_G0_light_004_T35_G8_warm
```

结果�?

```text
x128 / 100.08 ms: mean_all=455.68, max=1005
x128 / 11.12 ms:  mean_all=51.57, max=117
x1 / 400.32 ms:   mean_all=14.37, max=33
x2048 / 2.78 ms:  mean_all=230.16, max=524
```

归一化后与标称增�?积分时间大致相符，传感器响应正常。固件已�?2 �?warm-up 丢弃。汇总：`src/G0/processed/light_summary.csv`�?

### storage_scan 编译与上�?

```powershell
C:\Users\Dxr\.platformio\penv\Scripts\platformio.exe run -e storage_scan
```

结果：编译成功，`firmware.bin` 377105 bytes，RAM 6.2%，Flash 11.3%�?

上传�?

```powershell
C:\Users\Dxr\.platformio\penv\Scripts\platformio.exe run -e storage_scan -t upload --upload-port COM4
```

结果：成功�?

串口自测�?

```text
CLEAR -> #CLEARED
I -> #INFO,atime=35,astep=999,T=100.08ms,gain_idx=8,gain=x128,agc=off,samples=0
S -> #STORED,id=1,sat=0
EXPORT -> #EXPORT_BEGIN / #FILE,S00001.CSV / CSV header + row / #EXPORT_END
CLEAR -> 样本数归�?
```

导出脚本测试�?

```powershell
.venv\Scripts\python src\G0\scripts\export_serial.py --port COM4 --out src\G0\raw\20261029_G0_export_test
```

结果：`files=1`，`S00001.CSV` 159 bytes。CSV 字段数与 header 一致。测试后�?CLEAR，设备恢�?`T=35/999, gain=x128, samples=0`�?

### storage_scan 两页 UI 与按键修�?

- 加入 Page A / Page B：Page A 状态与频谱，Page B 样本列表�?
- K6 切换页面；Page B �?K2/K3 翻页�?
- K1 存样本后显示 `SAVED #id`�?
- 去掉 K5 连存 30 条和 `B` 命令�?
- 按键改为统一边沿检测�?
- 编译、上�?COM4 成功�?
- `S/EXPORT/CLEAR` 串口自测通过�?
- Page A 增加 `PK` �?`OVR:YES/NO`；Page B 增加 `FILES:N`�?
- Page B K1 读取当前 `Sxxxxx.CSV`，详情显�?T/gain/sat/13 通道�?
- 串口 `V 1` 验证通过：`S00001` �?id/ms/atime/astep/T/gain/sat/13 通道全部正确�?
- OLED 显示�?K1/K2/K3/K6 实际按键效果需用户在设备上确认�?

### 2026-11-02 导出全部样本

```powershell
.venv\Scripts\python src\G0\scripts\export_serial.py --port COM4 --out unarchived\20261102_TCS3448_G0_export
```

结果：`files=12`，导�?`S00001.CSV`–`S00012.CSV`。每个文�?21 字段，header 与数据行字段数一致；全部 `sat=0`。原始串口日志：`logs/serial.log`�?

### 2026-11-02 G0 归档�?HPCS 去重

- 归档目录：`src/G0/raw/20261102_G0_pairing/`�?
- 保留 TCS 12 条；S00001 �?`trial`，S00002–S00012 参与配对�?
- HPCS 保留 11 个唯一文件；删�?10 个完全重复文件�?
- 重复对：401 点光谱、照度、CCT 完全相同，时间差 4�? 秒；保留后保存文件�?
- 配对表：`src/G0/processed/20261102_pairing.csv`�?2 行；1 trial + 1 excluded + 10 paired）�?
- 重复记录：`src/G0/processed/20261102_HPCS_duplicates.csv`�?0 行）�?
- `unarchived/20261102-00/` 保留 15:00 �?6 �?HPCS 文件；`unarchived/20261102_TCS3448_G0_export/` 已清空删除�?

## 2026-11-02 G0 审计、指标单测与 preliminary

### G0 审计

```powershell
.venv\Scripts\python src\G0\scripts\g0_audit.py
```

结果�?

```text
wrote src\G0\manifest.csv rows=48
wrote src\G0\processed\20261102_g0_audit
```

输出：`meta.yaml`、`samples.csv`、`qc.csv`、`missing_fields.csv`、`split_units.csv`、`sanity_summary.md`、`g0_acceptance.md`�?

结论：S00001 试采、S00002 零参考排除；S00003–S00012 �?10 条有效对。严�?C0 状态为 `conditional`，原因：暗场�?10/29 近似、几何无照片、无逐样本墙钟�?

### 指标单测

```powershell
.venv\Scripts\python -m unittest discover -s src\G0\tests -v
```

结果�?

```text
Ran 9 tests in 0.002s
OK
```

覆盖：rel-L2、RMSE、SAM、零向量、CIE 1931 xy、Δu'v'、CCT、波段积分、质心、峰值波长�?

### Preliminary

```powershell
.venv\Scripts\python src\G0\scripts\preliminary_20261102.py
```

结果�?

```text
wrote src\G0\manifest.csv rows=48
wrote preliminary outputs to ...\src\G0\processed\20261102_g0_audit
```

关键观察�?

- S00005/S00006 同源重复：形�?cosine=0.99998，rel-L2=0.0064，按曝光归一化尺度比=0.9905；参�?E �?0.38%，CCT �?1.0�?
- HPCS 元数�?xy �?CIE 1931 积分最大差 0.0012�?
- n=10，单帧，T/g 不同；无 A，不能算重建精度。所�?preliminary 结果只作探索�?

### 说明

- 未改 raw；审计输出放 processed�?
- �?commit�?
- `manifest.csv` 记录 raw/derived/code，不计算 hash�?

## 2026-11-02 Legacy TCS3448 响应重算

命令（系�?Python，需 openpyxl/numpy/matplotlib）：

```powershell
python src\E1\scripts\legacy_response_20260918.py
```

输入�?

- 旧扫描：`D:\Code\TCS3448\data\20260918-133220\MONO.CSV`
- 旧对照：同目�?`absolute_response.csv`
- 新功率：`unarchived\200W钨灯单色光功率测量_400-1100nm.xlsx`

结果�?

```text
new response: 251 points, 400-900 nm
power: 400-1100 nm, 71 points
```

输出：`src/E1/processed/legacy_tcs3448_20260918/`�?

关键点：

- �?MONO 主扫�?261 点，380�?00 nm，step 2 nm，gain x2048；跳过前 5 行调试�?
- 新功率表 400�?100 nm、step 10 nm、mW；插值到 2 nm 网格�?
- 计算 `R = raw / P_new`；积分时间未在旧归档中记录，因此不是物理绝对灵敏度�?
- �?新功率形状相�?0.833，rms(log)=0.835；响应差异不能直接归因于新的传感器失配�?
- 多数通道�?新归一化响应相�?>0.96；FZ 0.914、VIS 0.704 较差�?
- 不是当前 A；E2 必须重新标定�?

## 2026-11-02 TCS3448 S00013-S00021 导出�?gain 线性预检

设备只读查询：`storage_scan`，COM4，`samples=29, next_id=30`，当�?`gain=x2048`�?

导出�?

```powershell
.venv\Scripts\python src\G0\scripts\export_serial.py --port COM4 --out unarchived\20261102_TCS3448_export_all
```

结果�?9 个文件。按用户要求只保�?S00013–S00021�?

```text
unarchived/20261102_TCS3448_S00013-S00021/
├─ DATA/S00013.CSV ... S00021.CSV
├─ logs/export_S00013-S00021.log
└─ README.md
```

未清除设备数据；未改设备配置�?

分析�?

```powershell
python src\E1\scripts\gain_linearity_20261102.py
```

输出：`src/E1/processed/20261102_gain_linearity_S00013-S00021/`�?

结果�?

```text
S00013-S00021: T=100.08 ms, sat=0, gains x1/x2/x4/x8/x16/x32/x64
x1/x8 duplicates: CV < 2.3%
source shape cosine vs x8: x1-x16 > 0.9998; x32 0.9943; x64 0.9880
```

结论�?

- x1–x16 响应形状稳定；x32/x64 形状变蓝，源漂移或通道增益不一致，无法区分�?
- x8→x16 宽带通道比值约 1.00�?.01，可作初步一致证据�?
- x32/x64 �?`counts/gain` 上升不能当传感器 gain 非线性；�?通道形状变化混淆�?
- F1/F2/F8/NIR �?x8 低信号，百分比不可当结论�?
- 本批不是正式 E1；需稳定源、重复档、CFG1/ASTATUS 回读�?
- 设备按键切增益跳档仍未复�?定位；当前只保留证据，不改固件。`buttons.read()` 无去抖，样本序列出现 x64→x512、x256→当�?x2048，符合多次跳档；下一步用串口 `G 11`/`G 12` �?`CFG1`/`ASTATUS` 回读复现�?

## 2026-11-02 E1-TG 采集要求导出与采集脚本冒�?

新增�?

- `docs/notes/experiments/E1_TG_ACQUISITION_REQUIREMENTS.md`
- `docs/notes/experiments/E1_TG_QUICK_CHECKLIST.md`
- `src/E1/settings/E1_TG_BLOCKS.csv`
- `src/E1/scripts/e1_capture.py`

编译�?

```powershell
.venv\Scripts\python -m py_compile src\E1\scripts\e1_capture.py
```

结果：通过�?

冒烟命令（临时目录，不参与正式数据）�?

```powershell
.venv\Scripts\python src\E1\scripts\e1_capture.py --port COM4 --out <temp> --settings <temp>\smoke.csv --block SMOKE --repeat 1 --frames 1 --warmup 0
```

结果�?

```text
smoke_light_r1: T=100.08 gain=x2048 peak=517 sat=0 ok
```

说明�?

- 解析 `storage_scan` �?`R 1` 输出成功；写 frames、samples、qc、meta、serial.log 成功�?
- 冒烟未存储样本，未清除设备数据；设备仍为 `T=100.08 ms, gain=x2048`�?
- 临时目录已删除�?
- 正式采集脚本尚未接入 `CFG1`/`ASTATUS` 回读；要求文档已将其列为采集前控制项�?

### 2026-11-02 更换线缆�?COM6 复核

发现端口：`COM6`，`USB-SERIAL CH340`�?

查询�?

```text
#INFO,atime=35,astep=999,T=100.08ms,gain_idx=12,gain=x2048,agc=off,samples=29,next_id=30
```

`V 21` 读取成功，字段与之前导出一致�?

采集脚本冒烟�?

```powershell
.venv\Scripts\python src\E1\scripts\e1_capture.py --port COM6 --out <temp> --settings <temp>\smoke_com6.csv --block SMOKE --repeat 1 --frames 1 --warmup 0
```

结果�?

```text
smoke_com6_light_r1: T=100.08 gain=x2048 peak=749 sat=0 ok
```

结论：COM6 串口通信�?`I`/`V`/`R` 采集链路可用；未存储样本、未清除设备数据。临时目录已删除�?

## 2026-11-02 E1-TG S1 采集（T + G1�?

设备：COM6，`storage_scan`，S1 光源。串口采集，不用按键�?

采集�?

```powershell
.venv\Scripts\python src\E1\scripts\e1_capture.py --port COM6 --out src\E1\raw\20261102_E1_TG_S1 --settings src\E1\settings\E1_TG_BLOCKS.csv --block T --repeat 2 --frames 30
.venv\Scripts\python src\E1\scripts\e1_capture.py --port COM6 --out src\E1\raw\20261102_E1_TG_S1 --settings src\E1\settings\E1_TG_S1_G1_T400.csv --block G1 --repeat 2 --frames 30
```

说明：G1 �?S1 较弱，改�?`T=400.32 ms`；x64 �?T block �?x64/T400 重叠�?

结果�?

```text
T block: 16 light samples, 8 T × 2, all sat=0
G1 block: 14 light samples, 7 gains × 2, all sat=0
```

峰值：

```text
T:  82, 165, 330, 661, 1323, 2977, 5956, 11916
G1: 190, 381, 764, 1484, 2964, 5936, 11938
```

初步分析�?

```powershell
python src\E1\scripts\e1_tg_analysis.py
```

输出：`src/E1/processed/20261102_E1_TG_S1/`�?

- T：非低信号通道 `z/T` max/min <1.05；F1/F8/NIR 低信号，量化主导�?
- Gain：非低信号通道 `z/gain` max/min <1.04；相邻档比�?0.97�?.01�?
- G1 duplicate CV 最�?<0.4%�?
- x64 重叠：T block 11916 vs G1 11938，差�?0.2%�?
- 已采暗场：T block 8×20 帧、G1 7×20 帧，全部 peak=0；分析已暗减�?
- 尚未�?HPCS 源监视；`gain_cfg1`/`gain_astatus` 仍为 unknown�?
- 图：`src/E1/processed/20261102_E1_TG_S1/figures/`�? 张；`figures/README.md` 有说明�?
- 不是正式 E1 结论�?

## 2026-11-02 Legacy A 插�?381 点算法冒�?

状态：legacy/exploratory，不�?current A，不是论文结果�?

输入：`D:\Code\TCS3448\data\20260918-133220\response_matrix.csv`�?3×261�?80�?00 nm，step 2 nm），线性插值到 400�?80 nm�? nm�?81 点�?

命令�?

```powershell
.venv\Scripts\pip install scipy scikit-learn
.venv\Scripts\python src\E4\scripts\legacy_interp_381.py
```

输出：`src/E4/processed/legacy_interp_381/`，含 `a_interp_381.csv`、`summary.csv`、`per_sample.csv`、`report.md`�?

合成集（228 �?public SPD�?% 噪声�?5 条测试）�?

```text
NNLS        rel-L2=0.9834  SAM=79.516
smooth      rel-L2=0.1093  SAM=4.769
PCA+Ridge   rel-L2=0.0398  SAM=1.969
PCA+MLP     rel-L2=0.0447  SAM=2.238
```

真实旧数�?6 对（SIX/standard）：NNLS 0.9943、smooth 0.6959�? 
当前 G0 10 对（current y + legacy A）：NNLS 0.9933、smooth 0.8078�?

结论�?3×381 欠定，单�?NNLS 只给稀疏解；PCA 先验明显更好。插值不增加信息；旧 A �?current 装置不匹配，真实检查偏差大，不能进正文�?

图：

```powershell
.venv\Scripts\python src\E4\scripts\plot_legacy_interp_381.py
```

输出：`src/E4/processed/legacy_interp_381/figures/`�?

- `fig01_synthetic_examples.png`：LED/INC/Halo 三条测试�?+ 四方法�?
- `fig02_synthetic_rel_l2_box.png`�?5 条测试谱 rel-L2 分布�?
- `fig03_real_examples.png`：旧 SIX 2 �?+ 当前 G0 2 条�?
- `fig04_a_interp_channels.png`：插�?A 曲线�?
- `fig05_pca_variance.png`：PCA 方差�?

## 2026-11-03 在线 TCS3448 采集与相对谱

设备：COM6，`storage_scan`，当前环境光；输出到 `unarchived/20261103_TCS3448_live_spectrum/`�?

命令�?

```powershell
.venv\Scripts\python src\E1\scripts\e1_capture.py --port COM6 --out unarchived\20261103_TCS3448_live_spectrum --settings unarchived\20261103_TCS3448_live_spectrum\settings_probe.csv --block PROBE --repeat 1 --frames 5 --warmup 2
.venv\Scripts\python src\E1\scripts\e1_capture.py --port COM6 --out unarchived\20261103_TCS3448_live_spectrum --settings unarchived\20261103_TCS3448_live_spectrum\settings_probe2.csv --block PROBE2 --repeat 1 --frames 5 --warmup 2
.venv\Scripts\python src\E1\scripts\e1_capture.py --port COM6 --out unarchived\20261103_TCS3448_live_spectrum --settings unarchived\20261103_TCS3448_live_spectrum\settings_signal.csv --block SIGNAL --repeat 3 --frames 30 --warmup 2
.venv\Scripts\python src\E4\scripts\analyze_live_capture.py
```

结果�?

```text
probe: x1/x4/x16/x64 + x256/x512/x1024/x2048 + T=400/711 ms; all sat=0
signal: gain x2048, T=711.68 ms, 90 frames, peak=6836-7092
peak/(gain*ms) at x16-x2048: 0.0044-0.0047
shape cosine at x16-x2048: >0.999 (x4 quantization-limited)
sensor CV: 5.4-13.2%; f8/nir lowest counts
```

重建：`analysis/spectrum_recommended.csv`、`analysis/fig_spectra.png`、`analysis/report.md`�? 
A：`D:\Code\TCS3448\data\20260918-133220\absolute_response.csv`，插值到 400�?80 nm/1 nm�? 
方法：NNLS、SVD k=8/10/13、平滑正�?alpha=1000、强平滑 alpha=1e5�? 
推荐：`smooth_a1000`，relative residual 1.03%，peak 539 nm；只作相�?shape，不作绝对谱/论文结论�? 
未采实时暗场；暗场按零处理；�?HPCS 参考，不能�?rel-L2/SAM�?

## 2026-11-03 storage_scan 固件自动曝光

修改：`src/G0/tcs3448/src/storage_scan.cpp`�?

- 新增串口命令 `A`：一次自动曝光，目标 45%，允�?30�?0%�?
- `S` 存单条前先执�?`A`；`R` 仍按当前设置流式采，不自动改设置�?
- 自动曝光�?T/g 线性调 `atime/gain`，`astep=999`；打�?`#AE_PROBE` �?`#AE`�?
- 当前环境光在 x2048/T711.68ms 仍只有约 9% fullscale，`#AE` 返回 `under_target`；这是光弱，不是过曝�?

烧录�?

```powershell
cd src\G0\tcs3448
C:\Users\Dxr\.platformio\penv\Scripts\platformio.exe run -e storage_scan -t upload --upload-port COM6
```

结果：`SUCCESS`；串口测�?`I` 正常，`A` 正常返回 `#AE,status=under_target`，未改样本数（samples=29）�?

配套 PC 脚本：`src/E2/scripts/pair_capture.py`；`--firmware-ae` 直接调用固件 `A`，不加则�?PC 侧二分搜索。`py_compile` 通过。未执行 CLEAR�?

## 2026-11-03 固件持续自动曝光�?5 s 尝试（后被实测修正）

修改：`src/G0/tcs3448/src/storage_scan.cpp`�?

- `ae_auto` 默认开；上电自动曝光一次�?
- 空闲时用 `updateLive()` 的新帧做一步自动曝光；区间 30�?0%，目�?45%�?
- `chooseExposure` 同时搜索 gain、ATIME、ASTEP；此版曾试到 4.98 s，后续实测长积分 `I2C_READ`，最终上限修正为 711.68 ms�?
- `readFrame` 的等待次数按当前积分时间放大�? s 积分不会�?800 ms 超时�?
- `S` 仅在 `ae_auto` 开时自动曝光；`R` 不自动改设置�?
- OLED Page A 同步显示 `AE:ON/OFF`、`AE OK/LOW/ADJ`、峰值百分比�?
- 配置保存增加 `ae_auto` 字段；旧 4 字段配置兼容�?
- 串口新增 `AE ON`、`AE OFF`、`AE` 状态；`A` 仍是一次自动曝光�?

烧录：`SUCCESS`�? 
上电实测�?

```text
#AE,status=ok,atime=238,astep=6999,T=4650.94ms,gain_idx=12,gain=x2048,peak=32225,fraction=0.492
#INFO,...,ae=auto,samples=29,next_id=30
```

结论（已修正）：4.65 s 设置后续�?`S`/流式读时出现 `I2C_READ`，不能作为稳定工作点；最终固件上限收敛为 711.68 ms。上电自动曝光已加一次重试，避免复位后首�?I2C 未就绪。OLED Page A 同步显示 `AE:ON`、`AE OK`、峰值百分比。未执行 CLEAR�?

## 2026-11-03 快探�?+ 慢采�?+ K5

修改：`src/G0/tcs3448/src/storage_scan.cpp`�?

- 快探测独立于采集�?0 个短曝光候选，3 帧中值，区间 8�?0%；不再用 4�? s 采集帧判断光强�?
- 采集曝光�?probe �?counts/exposure 推算；实�?5 s/2.8 s/1.4 s 长积分出�?`I2C_READ`，最终上限收敛到 **711.68 ms**；带 ±20% 死区，避免锁�?抖动�?
- 空腔时间 `updateLive()` 改为快探测，UI �?0.5�? s 更新；采�?T/g 只作为目标显示�?
- `storeOne()` 和串�?`A` 使用快探测，再采一帧�?
- K5：短按立即快探测；长�?1 s 切换 `AE ON/OFF`�?
- OLED Page A：`C:` 采集 T/g，`P:` probe T/g/百分比，`N:` 样本�?+ AE 状态�?
- `#PROBE` �?`#AE` 都输出，PC 脚本 `--firmware-ae` 可解析�?

烧录：`SUCCESS`�? 
弱光实测�?

```text
#PROBE,status=AE LOW,gain=x64,T=100.08ms,peak=714,fraction=0.020,sat=0,capT=711.68ms,capGain=x2048
#AE,status=AE LOW,atime=255,astep=999,T=711.68ms,gain_idx=12,gain=x2048
```

结论：弱光时 probe 自动升到 x64/100 ms，采集切�?711.68 ms/x2048；近光时 probe 会降档，采集 T/g 随之缩短。当前光源状态以串口 `#PROBE` 为准�?

## 2026-11-03 5 帧平�?+ 1 warmup

修改：`src/G0/tcs3448/src/storage_scan.cpp`、`src/E2/scripts/pair_capture.py`�?

- OLED K1 / `S`：先 warmup 1 帧，再采 5 帧，�?5 帧均值；任一帧饱和则 `sat=1`�?
- 串口输出 `#STORED,id=...,sat=...,frames=5`�?
- PC 配对脚本默认 `--frames 5 --warmup 1`�?
- 实测：`#STORED,id=30,sat=0,frames=5`�?
- 5 s 采集多次失败（`I2C_READ`），当前固件上限�?711.68 ms�? s 需要额外硬�?驱动排查�?


## 2026-11-03 Button poll fix
- Removed continuous auto AE fastProbe from main loop.
- Added 25 ms debounce in buttons library.
- Added busy guard and #BTN log.
- Build/upload storage_scan SUCCESS.
- CLEAR -> samples=0, next_id=1.

## 2026-11-03 5 s verification
- T 255 7025 -> T=5000.26ms.
- Single-frame S at 5 s stored successfully: #STORED id=8, frames=1; no I2C_READ.
- R 2 at 5 s: first row OK, second read failed.
- Failure log: #DBG_READ,attempts=830,status2=0x14; status2 0x14 = ASAT_DIGITAL set, AVALID=0.
- With G 0 (x0.5), R 2 produced a second row of zeros instead of I2C_READ.
- R 5 at 100 ms works normally.
- storeOne now applies config and waits settle before one frame; streamFrames waits settle per frame.
- Manual 5 s single frame works; automatic AE remains capped at 711.68 ms.
- Test samples cleared; restored T=711.68ms, gain=x2048, AE=auto.

## 2026-11-03 auto AE 5 s single-frame
- AE_ASTEP_OPTIONS={999,7025}; AE_MAX_MS=5000.26; setCaptureMax uses 7025.
- Dark S: #PROBE AE LOW capT=5000.26ms; #STORED id=4 frames=1; elapsed 14.13 s; no I2C_READ.
- Near S: #PROBE capT=678.32ms; #STORED id=1 frames=1; elapsed 3.37 s.
- S/K1 now always one-shot AE then one frame; AE ON/OFF removed; K5 long removed.
- OLED estimate was stale because it was computed before fastProbe; now updated after probe.
- Test sample id=4 added; prior samples left intact.

## 2026-11-03 capture timing + saturation UI
- Added #CAPTURE_AE, #CAPTURE_DONE (elapsed/estimate/delta/sat/peak/fullscale), #WARN SATURATED.
- OLED Page A shows OVR when stored frame is saturated; flash shows OVEREXPOSED.
- Estimate after probe changed from settle+2T+200 to settle+T+500.
- Measured T=508.74ms: elapsed=1158ms, estimate=1577ms; T=5000.26ms: elapsed=11841ms, estimate=11600ms.
- Gain/integration linearity check at fixed light: x2048/T100=653 peak; x2048/T508=3282 peak (ratio ~5.02).
- Low-gain zero readings were consistent with very low light; gain sweep x0.5..x2048 scaled as expected.
- Saturation UI not yet triggered with a new saturated capture; code path uses satAny from stored frame.

## 2026-11-03 saturated-frame retry
- storeOne now captures, validates, and saves separately.
- If sat=1, saturated frame is not saved; exposure is reduced from peak/fullscale and retried up to 3 attempts.
- Added #CAPTURE_RETRY; final failure returns #ERROR,code=SATURATED and OLED OVEREXPOSED.
- Normal dark S: T=5000.26ms, elapsed=11856ms, estimate=11600ms, sat=0, peak=20363.
- Normal short S: T=511.52ms, elapsed=1414ms, estimate=1724ms, sat=0.
- Retry was not physically triggered yet; bright-light K1 test pending.
- Note: transient low-light frames can store peak=2 even though probe saw light; this is source instability, not gain scaling.
- Existing saturated samples id16/id17 remain and must not be used.

## 2026-11-03 nonblocking single-loop refactor
- Removed blocking fastProbe/store path from runtime.
- Sensor polling now uses readAllChannels once per loop; no settle delay.
- AGC uses latest valid frame to adjust gain/T/astep; capture is a state machine.
- Capture waits for a fresh frame after request; serial I responds during 4.7 s capture.
- Measured: T=4707.28ms, estimate=13308ms, elapsed=11384ms, sat=0, peak=29515.
- AGC at boot selected T=4707.28ms from 711.68ms based on fraction 0.068.
- Old blocking functions remain unused; cleanup pending.
- Physical K1/K5 timing not yet tested; serial path confirmed responsive.
- Saturated retry code path retained; no new saturated frame available in this test.

## 2026-11-03 storage_scan clean rewrite
- Replaced patched storage_scan.cpp with a from-scratch nonblocking monitor/capture implementation based on original TCS3448 loop/AGC structure.
- MONITOR: fixed 100.08 ms, gain adjusted every 4 valid frames toward 5-80% fullscale.
- CAPTURE: gain/atime/astep target computed from monitor peak, target 45% of capture fullscale.
- Capture waits a fresh frame via millis; no settle delay in loop.
- Measured: T=4980.73ms, estimate=6576ms, elapsed=6082ms, sat=0; serial I responds during capture.
- Boot monitor gain moved x128 -> x256 -> x1024 -> x2048 in low light; CAP_TARGET updated from monitor frames.
- Saturation retry retained: saturated capture is not saved; up to 3 attempts.
- Existing sample files retained; physical K1/K5 and close-lamp AGC test still need operator verification.
- Old blocking storage_scan backed up outside repo at C:\Users\Dxr\AppData\Local\Temp\opencode\storage_scan_broken_backup.cpp.

## 2026-11-03 183 ms monitor + gain-first x1024
- MON_ATIME=65, MON_ASTEP=999 -> monitor T=183.48ms, fullscale=65535.
- Gain cap changed from x2048 to x1024 for monitor and capture.
- Capture selection is gain-first at 183ms base; integration extends only when gain range is insufficient; strong light can reduce T.
- UI statuses added: ADJ T, AGC, SETTLE, SAT, MON.
- Measured monitor AGC x128->x256->x512->x1024; fullscale=65535.
- Capture at 4980.73ms/x1024: elapsed=6092ms, estimate=6576ms, sat=0, peak=722.
- CAP_TARGET changed to T=333.60ms/x1024 at mon_fraction=0.248, then back to 4980.73ms at 0.009 (source changed during test).
- Serial I responds during capture.
- Physical close-lamp response still needs operator verification.
- Test sample id=33 added; older samples retained.

## 2026-11-03 12-stage capture exposure
- Monitor fixed at 183.48ms, fullscale 65535; monitor AGC cap x1024.
- Added 12 capture stages S1..S12 with gain-first table; T range 2.78ms..5000.26ms.
- Stage candidate selected by closest log exposure from monitor frame; switches after 2 frames; capture inhibited during switch.
- Saturated capture drops one stage and retries up to 3 attempts; S1 saturation rejected.
- UI shows Sx/12, monitor pk/65535, capture stage, ADJ STAGE/SETTLE/SAT.
- Build/upload storage_scan SUCCESS.
- Low-light test: cap_stage stayed S12/12, T=5000.26ms, elapsed=6108ms, estimate=6600ms, sat=0, peak=738; serial I responded during capture.
- Bright-light stage switching not yet physically tested.
- Test sample id=34 added; older samples retained.

## 2026-11-03 extended 15-stage / 8 s capture
- Added S13 x1024/8s, S14 x2048/5s, S15 x2048/8s; MAX_CAPTURE_MS=8000.26.
- Monitor remains 183.48ms, fullscale65535, gain cap x1024; capture gain cap x2048.
- 8s config: ATIME=255, ASTEP=11240, T=8000.00ms, fullscale65535.
- Measured low light S15: estimate=10199ms, elapsed=9708ms, sat=0, peak=516; serial I responded during capture.
- Build/upload SUCCESS; test sample id=35 added.
- Bright-stage switching and x2048 linearity still need operator verification.

## 2026-11-04 31-pair PCA comparison
- Script: src/E4/scripts/analyze_31_pca.py.
- Input: 31 TCS samples + 31 HPCS OHS; file/time order pairing.
- Input normalization: raw/(gain*T); HPCS peak-normalized; grid 400-780 nm/1 nm.
- LOO validation; k=8; legacy A for PCA+NN.
- PCA mean rel-L2=0.3428, SAM=16.14 deg.
- PCA+Ridge=0.3301, SAM=11.93 deg.
- PCA+XGBoost=0.3735, SAM=13.28 deg.
- PCA+MLP=0.2968, SAM=11.52 deg.
- PCA+NN=0.4781, SAM=21.82 deg.
- Outputs: unarchived/20261104_TCS3448_31samples/analysis_pca/.
- LOO only; no independent physical-source groups; exploratory, not manuscript result.
- Added xgboost>=3.4 to src/E4/requirements.txt.

## 2026-11-04 combined 54-pair / current inference
- Captured current S00025: T=5000.26ms, gain=x1024, sat=0.
- Trained PCA methods on batch1 31 + batch2 23 = 54 pairs; current excluded from training.
- Superposition peak-normalized shape (batch2 after deleting S00007; 7th pair=S00008):
  - 1+4->10: TCS rel=0.3747 SAM=21.99; HPCS rel=0.1595 SAM=8.50.
  - 1+7->11: TCS rel=0.1952 SAM=10.51; HPCS rel=0.0721 SAM=3.70.
  - 4+7->12: TCS rel=0.1607 SAM=8.29; HPCS rel=0.2403 SAM=11.85.
- Outputs: unarchived/20261104_combined_54/.
- Current has no HPCS truth; reconstruction only, no accuracy claim.

## 2026-11-04 combined 68-pair current inference
- Captured current S00015: T=5000.26ms, gain=x2048, sat=0, stage S14.
- Training: batch1 31 + batch2 23 + batch3 14 = 68 pairs; current excluded.
- Script: src/E4/scripts/analyze_combined_68.py.
- Output: unarchived/20261104_combined_68/current_reconstruction.png and CSV.
- Current has no HPCS truth; relative reconstruction only.
- PCA+NN remains visibly deviant; MLP/Ridge/PCA similar; 68 pairs still exploratory.

## 2026-11-04 embedded PCA UI
- Generated src/G0/tcs3448/src/model_params.h from 68 pairs: PCA k=8, OLS, Ridge, MLP 13-32-16-8.
- Firmware page B state machine: LIST -> DETAIL -> PCA -> PCA+Ridge -> PCA+MLP -> LIST; K6 back.
- Inference normalizes saved sample by gain*T, runs embedded model, normalizes, draws 100-point curve.
- Build/upload storage_scan SUCCESS; RAM 6.7%, Flash 11.5%.
- Physical K1/K6 navigation and on-device curve rendering still need operator verification.
- PCA+NN/XGBoost not included in embedded UI.

## 2026-11-04 G0 dark response figure
- Command: `.venv\Scripts\python src\G0\scripts\plot_dark_summary.py`.
- Inputs: `src/G0/processed/dark_summary.csv`, `dark_summary_overall.csv`.
- Outputs: `src/G0/processed/figures/g0_dark_response.png` (2492x1048), `.pdf`.
- Counts: 9 runs x 13 channels; max run mean=1.9154, max single sample=4, max per-channel mean=2.4333.
- Max single sample=4 counts = 0.0061% of 65535 full scale; x128 runs all zero.
- Figure marked preliminary G0 debug data; not formal E1.1 result.

## 2026-11-10 unarchived archive preflight
- Decision: move to `src/E1/raw/` + `src/E4/raw/`; 68 pairs merged into one run with batch subdirs.
- Delete targets (recorded before deletion):
  - `unarchived/20261103_TCS3448_live_spectrum/` (35 files)
  - `unarchived/20261103_TCS3448_latest3/` (12 files)
  - `unarchived/20261102-00/` (6 HPCS files)
  - power-meter xlsx (deleted; 23661 bytes)
- Destination dirs absent before move.
- Code fixes planned: E4 stale `20261104-00` ref, hardcoded `unarchived/` paths, E1 staged-raw paths, legacy xlsx glob.

## 2026-11-10 unarchived archive verify
- Counts after move: batch1 31 TCS + 31 HPCS; batch2 23 + 23 + 1 CURRENT; batch3 14 + 14 + 2 CURRENT.
- `src/E1/raw/20261102_TCS3448_S00013-S00021/DATA`: 9 CSV.
- `unarchived/`: only `README.md`.
- `src/E4/manifest.csv`: 181 rows; all paths resolve.
- `src/E1/manifest.csv`: all relative paths resolve; xlsx row path=`missing`, status=`source_missing`.
- Code compile: `python -m py_compile` on E1/E4 updated scripts, OK.
- Rerun with temp output `C:\Users\Dxr\AppData\Local\Temp\opencode\e4_verify`:
  - `analyze_31_pca.py`: PCA rel-L2 0.3428 / SAM 16.14; Ridge 0.3301/11.93; XGBoost 0.3735/13.28; MLP 0.2968/11.52; NN 0.4781/21.82.
  - `summary.csv`, `pca_variance.csv`: identical to archived outputs.
  - `analyze_combined_54.py`: superposition metrics identical; `superposition_check.csv`, `current_reconstruction.csv` identical.
  - `analyze_combined_68.py`: `current_reconstruction.csv`, `pairing_68.csv` identical.
  - `plot_31_recon.py`: OK; representative best/median/worst = 9/22/31.
  - `export_embedded_models.py --out <temp>`: header identical to `src/G0/tcs3448/src/model_params.h`.
- Default outputs regenerated in place after path fix: 31/54/68 metrics identical; report paths now point to `src/E4/raw/...`.
- `plot_31_recon.py` default run: representative best/median/worst = 9/22/31.
- Remaining `unarchived` refs in code: only docstring/help text noting deletion.
- No git commit.

## 2026-11-10 E4 68-spectrum K selection
- Command: `.venv\Scripts\python src\E4\scripts\analyze_k_selection.py`.
- Input: 68 HPCS spectra from `src/E4/raw/20261104_E4_pairs_68/*/hpcs/`; 400-780 nm, 1 nm, peak-normalized.
- Output: `unarchived/20261110_E4_K_selection/`.
- Counts: `k_sweep.csv` 30 rows; `per_sample_representation_error.csv` 4080 rows (68 spectra x 30 K x 2 folds).
- Cumulative EV: K95=4, K99=5, K99.9=8; final cumulative EV=0.9999942; monotonic check passed.
- LOO representation error: minimum at K=30 (boundary), rel-L2=0.0030; no interior minimum; K=26 is first within 5% of minimum, rel-L2=0.0031.
- K=8: cumulative EV=0.999069, LOO rel-L2=0.0192, LOO SAM=0.93 deg.
- Suggested K in report: 8 (parsimonious, 99.9% EV); K=26 only as pure representation precision, not generalization evidence.
- No TCS channels read; no raw/processed files modified.

## 2026-11-10 E4 68-pair LOO reconstruction
- Command: `.venv\Scripts\python src\E4\scripts\analyze_68pairs.py`.
- Input: 68 pairs from `src/E4/raw/20261104_E4_pairs_68/`; CURRENT frames excluded.
- Output: `src/E4/processed/20261104_E4_pairs_68/68pairs_loo/`.
- Decision 2026-11-10: PCA+NN removed from E4; earlier 31/54 results with NN are `superseded`.
- Counts: summary 4 rows (n=68); per-sample metrics 272 rows; recon 103632 rows; truth 68 rows.
- LOO summary: PCA 0.3956 rel-L2 / 14.83 deg; PCA+Ridge 0.3702 / 13.00; PCA+XGBoost 0.3736 / 14.31; PCA+MLP 0.3177 / 12.25.
- Representative samples: best pair 15 (0.1204), median pair 42 (0.2907), worst pair 40 (1.3350).
- Essay restructure: `essay/68pairs/`, `essay/Superposition_Verification/`, `essay/Reconstruction_Metrics_68pairs/`; old `essay/E4_68pairs/` removed.
- No current/31/NN files remain in essay; copies byte-identical; E4 manifest all paths resolve.
- No commit.

## 2026-11-10 TCS3448 storage_scan CLEAR
- Port: `COM6`, 115200 8N1 (CH340; README 记 COM4，端口已变).
- Command: `.venv\Scripts\python C:\Users\Dxr\AppData\Local\Temp\opencode\tcs_clear.py`; 脚本先发 `I`，确认 `#INFO` 后发 `CLEAR`，再发 `I` 复核.
- Before: `samples=26, next_id=27`; `mon_gain=x1024, mon_T=183.48ms, cap_stage=S14/15, cap_gain=x2048, cap_atime=255, cap_astep=7025, cap_T=5000.26ms`.
- Response: `#CLEARED`.
- After: `samples=0, next_id=1`; 其余配置字段不变.
- 26 条设备内样本未导出即删除（用户明确选择“直接 CLEAR”）；不可恢复。`/CONFIG.CSV` 保留.
- No repo raw/processed files modified; no commit.

## 2026-11-10 归档 K 选择实验到 essay
- 源：`unarchived/20261110_E4_K_selection/`；目标：`essay/PCA_K_selection/`.
- 复制：`data/k_sweep.csv`（30 数据行）、`data/per_sample_representation_error.csv`（4080 数据行）、`figures/fig_cumulative_variance.png`、`figures/fig_representation_error.png`；与源逐字节一致.
- 新建 `essay/PCA_K_selection/README.md`；`essay/Reconstruction_Metrics_68pairs/README.md` 增加 K=8 依据的交叉引用.
- 复现：`.venv\Scripts\python src\E4\scripts\analyze_k_selection.py --out C:\Users\Dxr\AppData\Local\Temp\opencode\k_repro`；输出 CSV/PNG 与归档逐字节一致；打印 `K95=4 K99=5 K99.9=8`、`suggested K=8`.
- 归档后删除源目录 `unarchived/20261110_E4_K_selection/`（用户确认）.
- No commit.

## 2026-11-10 PCA 均值谱与 K=8 基导出
- 脚本：`src/E4/scripts/pca_basis_export.py`；输入 68 条 HPCS（400–780 nm，1 nm，峰值归一化）.
- 输出：`src/E4/processed/20261110_E4_PCA_basis_k8/`.
- 数据：`data/mean_spectrum.csv` 381 行；`data/pca_components_k8.csv` 381 行 × 9 列；`data/pca_ev_k8.csv` 8 行.
- 图：`figures/fig_mean_spectrum.png`、`figures/fig_pca_bases_k8.png`、`figures/fig_pca_ev_bar.png`.
- 校验：μ 峰值 448 nm、max 0.7323；累计 EV(K=8)=0.99906914，与 `essay/PCA_K_selection/data/k_sweep.csv` 的 `ev_ratio` 最大绝对差 0.0；PC 符号约定已固定（最大 |loading| 处为正）.
- 说明：基向量为统计方向，非物理光谱；仅相对形状，不作绝对 SPD 或泛化证据.
- No commit.

## 2026-11-11 A_shape step 1：P(λ) 与透过矩阵

> 2026-11-18：本段对应 U03，目录已删除；仅保留历史记录。

- 脚本：`src/E2/scripts/step1_power_and_A.py`；运行 `python src\E2\scripts\step1_power_and_A.py`.
- 输入：`unarchived/400-1100nm光功率数据汇总.xlsx`（取 400–800 nm）、`unarchived/20261110_TCS3448_export/DATA/S00001–S00081.CSV`.
- 映射：S00001=400 nm，S00081=800 nm，步长 5 nm；严格线性、dark=0、标称 T×g；`R=counts/(T·g·P)`，`A=R·5 nm`.
- 输出：`unarchived/20261111_A_step1/`.
- 数据：`power_400-800_step5.csv` 81 行；`A_shape_400-800_step5.csv` 81×13；`R_response_400-800_step5.csv` 81×13；`R_shape_400-800_step5.csv` 81×13（每行峰值=1）.
- 图：`fig_power_400-800.png`（峰 620 nm, 595.0 μW）；`fig_transmission_matrix_A.png`（左 A log 色标，右 R 归一化；475/790 竖线，400–470 与 790–800 阴影）.
- 校验：P 81 点；A/R 81 行；R_shape 每行 max=1；A 保留跨通道尺度（行 max 2.63/1.83/…/0.255）.
- 说明：400–470 与 790–800 标 suspect，未解决前不作最终 A；5 nm 网格，非 1 nm 分辨率.
- No commit.

## 2026-11-11 A_shape step 2：曲线版与功率校准对比

> 2026-11-18：本段对应 U03，目录已删除；仅保留历史记录。

- 脚本：`src/E2/scripts/step2_curves_and_power_compare.py`；运行 `python src\E2\scripts\step2_curves_and_power_compare.py`.
- 输入：step 1 的 `power`、`A_shape`、`R_response`；未校准由 `R_uncorr = R_corr × P` 反算.
- 输出仍为 `unarchived/20261111_A_step1/`.
- 图：`fig_transmission_curves.png`（左原始 A log y，右归一化 R）；`fig_power_correction_comparison.png`（13 面板，灰虚线未校准 vs 彩色已校准）.
- 数据：`R_uncorrected_response_400-800_step5.csv`、`R_uncorrected_shape_400-800_step5.csv`、`power_correction_effect.csv`（13 行）.
- 校验：`R_uncorr/R_corr` 与逐行常数最大偏差 1.7e-13；两组归一化行 max=1.
- 结果：多数通道形状相关 0.966–0.999、峰移 0 或 −5 nm；最大变化 `vis` 峰 640→695 nm，相关 0.979，rms 0.091.
- 说明：功率校准为乘性公共因子，主要改相对幅度；不修复 475/790 换档不连续.
- No commit.

## 2026-11-11 TCS3448 live GUI MVP
- 文件：`src/G0/gui/tcs_live_gui.py`；运行 `.venv\Scripts\python src\G0\gui\tcs_live_gui.py`.
- 功能：单按钮 `Scan & Connect`；扫描串口并手shake `I`；连接后同按钮变 `Disconnect`；后台循环 `R 1`；13 柱状图实时显示 monitor counts。
- 实现：Tkinter + pyserial；worker 线程 + `queue`；只发 `I` 与 `R 1`，不发 `CLEAR/S/EXPORT`。
- 冒烟测试：`python -m py_compile` 通过；无显示窗口脚本连接 `COM6` 成功，读取 `gain=x1024, T=183.48ms, peak=802`，13 通道值正常，随后断开。
- 测试前后设备 `samples=81, next_id=82` 未变；`cap_stage` 因 monitor 自动增益从 S13 变 S15，属预期。
- 说明：`R 1` 使用 monitor 设置，显示的是实时监视值，不是固定曝光测量。
- No commit.

## 2026-11-11 TCS3448 AE/T/G 固件与 GUI 扩展
- 固件：`src/G0/tcs3448/src/storage_scan.cpp`
  - `mon_atime/mon_astep` 改为变量；新增 `auto_exposure`，默认 true.
  - 新命令：`AE 0|1`、`T <atime> <astep>`、`G <gain_idx>`.
  - `AE 0` 时 `autoGainMonitor()` 与 `updateCaptureStage()` 直接 return；`R` 用固定 monitor 设置.
  - `T` 校验 atime 0–255、astep 1–65535、积分 ≤8000.26 ms；`G` 0–12；`GAIN_MAX` 改为 x2048.
  - `#INFO` 增加 `ae,mon_atime,mon_astep,mon_gain_idx,fullscale`；帮助更新.
- 编译：`platformio.exe run -e storage_scan`，SUCCESS，RAM 6.7%，Flash 12.1%.
- 上传：`platformio.exe run -e storage_scan -t upload --upload-port COM6`，SUCCESS；未执行 erase.
- 上传后 `I`：`ae=1,mon_atime=65,mon_astep=999,fullscale=65535,samples=81,next_id=82`；SPIFFS 样本保留.
- 命令验证：`AE 0` → `ae=0`；`T 35 999` → `mon_T=100.08ms,fullscale=36000`；`G 8` → `mon_gain=x128`；`AE 1` 后自动增益恢复并可调.
- GUI：`src/G0/gui/tcs_live_gui.py`
  - 新增 `Auto exposure`、`Continuous acquisition`、`Integration` 预设、`Gain` 下拉、`Apply`.
  - Auto ON：手动控件置灰；Auto OFF：可设 T/G 并 Apply.
  - Continuous OFF：worker 停止循环，Apply 只读一帧.
  - 命令后以 `#INFO` 回读为准；缺新字段时提示 `firmware update required`.
- 冒烟测试（headless Tk）：
  - AE ON + Cont ON：连接 COM6，13 通道实时读数正常.
  - AE OFF + Cont ON：`T=183.48ms, G=x128`，读数正常.
  - AE OFF + Cont OFF：Apply 后单帧读数正常.
  - AE ON + Cont OFF：AE 切回 auto，单帧读数正常.
  - 全部测试前后 `samples=81, next_id=82` 未变；未发 `CLEAR/S/EXPORT`.
- No commit.

## 2026-11-11 TCS3448 卡死恢复与 Apply/Read Once 重构
- 固件：`src/G0/tcs3448/src/storage_scan.cpp`
  - 新增 `ABORT`：清 `capture_active/busy/stream_remaining` 并回 monitor；返回 `#ABORTED` + `#INFO`.
  - 新增 `RESET`：`#RESETTING` → `ESP.restart()`.
  - 新增 capture 超时：`elapsed > capture_estimate_ms*2+3000` → `failCapture("CAPTURE_TIMEOUT")`.
  - `#INFO` 增加 `busy/capture/stream`.
- 编译/上传：`platformio.exe run -e storage_scan`、`-t upload --upload-port COM6`，均 SUCCESS；未擦 SPIFFS.
- ABORT 验证：`S` 启动 8000ms capture 后 `#INFO` 显示 `busy=1,capture=1`；`ABORT` 后 `busy=0,capture=0,stream=0`；`samples` 保持 81.
- RESET 验证：发送 `RESET` 后设备重启；重新打开 COM6 可读 `#INFO`，`samples=81`.
- GUI：`src/G0/gui/tcs_live_gui.py`
  - 新增 `Reset`、`Read once`；`Apply settings` 只应用设置，不读取.
  - Auto ON：Apply/手动控件禁用；Auto OFF：可设 T/G 后 Apply.
  - Continuous ON：循环读，Read once 禁用；Continuous OFF：Read once 启用.
  - Apply/Reset 期间原子持有 `io_lock`，worker 暂停，避免 `R 1` 插入命令序列.
  - stale 看门狗：超过 `max(3s, 2×T+2s)` 无新帧提示；`SENSOR_BUSY` 不直接断开.
  - Reset：`ABORT` → `RESET` → 关闭串口 → DTR/RTS 脉冲兜底 → 2.5s 后自动重连.
- 端到端测试（headless Tk）：
  - 正常连接、实时读数、Read once、Auto OFF + Apply T/G 均通过.
  - 人为 `S` 制造 `SENSOR_BUSY` → 状态 stale；按 Reset 后自动重连并恢复实时读数.
  - 测试前后 `samples=81, next_id=82` 未变；未发 `CLEAR/S/EXPORT`（除人为 `S` 已被 ABORT 取消）.
- No commit.

## 2026-11-11 GUI Read Once 同步与状态按钮修复
- 问题：Read Once 后柱状图看似未更新；长积分（5000/8000ms）时 `read_once` 固定 3s 超时导致无数据/断开；勾选框 `×` 易误读.
- 修复 `src/G0/gui/tcs_live_gui.py`：
  - `Auto exposure` / `Continuous` 改为状态按钮，文字显示 `ON/OFF`，去掉勾选框.
  - `Read once` 连接后始终可点；Continuous ON 时自动关闭 Continuous 再读一帧.
  - 新增 `Last single read` 独立行：`#N | 时间 | peak | gain | T | sat`；live 读数不覆盖.
  - info 行增加 `read #N` 与毫秒时间戳；每次读取可见刷新.
  - `read_once` 超时按 `max(3s, 2×T+2s)` 动态计算；超时/错误不再静默.
  - 新增 `interrupt_read`：Apply/Read Once/Reset 可中断正在等待的长积分读取，命令不再被 5000ms 帧阻塞.
  - `read_once` 无数据时抛 `TimeoutError`；单次读取显示 `single read error`，连续读取进入 stale.
- 测试：
  - 假串口：Continuous ON → Read Once 自动变 OFF，恰好一帧，`Last single read #1` 更新；按钮文字 `Continuous: OFF`.
  - 假串口无响应：单次读取 3s 后显示 `single read error: no stream row`.
  - 真实 COM6（T=5000.26ms）：Read Once 自动关 Continuous，等待约 5s 后 `Last single read #1 peak=16832`；恢复 Continuous 后继续读数.
  - 真实 COM6（T=183.48ms）：Apply 后 info 显示 `T=183.48ms, gain=x128`；Read Once 更新 `#1`；Reset 后重连并恢复读数.
  - 测试前后 `samples=81, next_id=82` 未变；未发 `CLEAR/S/EXPORT`.
- No commit.

## 2026-11-11 TCS3448 WTIME 修复与状态机显示
- 根因：固件固定 `wait_time=38`（≈108.4ms），小于积分时间；datasheet 要求 WTIME ≥ 积分时间，否则 `ALS_TRIG=1`，导致长积分读数不更新/固定。
- 固件 `src/G0/tcs3448/src/storage_scan.cpp`：
  - 新增 `configureWaitFor()`：
    - `T ≤ 711.68ms`：`WEN=1`，`WTIME = min(255, ceil(T/2.78)-1+2)`
    - `T > 711.68ms`：`WEN=0`，`WTIME=255`
  - `applyMonitor()` / `applyCapture()` 均调用；删除硬编码 38.
  - `#INFO` 增加 `wtime,wen`.
  - 新增 `STATE` 命令；输出 `app,hw,pon,als_en,wen,sai,int_busy,als_valid,als_trig,asat,dsat,wtime,wt_ms`.
  - 驱动 `rtrobot_tcs3448` 增加轻量 `readStatus4()`；`STATE` 不调用完整 `getStatus()`.
- 实测 `#INFO`：
  - 183.48ms：`wtime=67, wen=1`（≈189.04ms）
  - 5000.26ms：`wtime=255, wen=0`
- 实测 `#STATE`：
  - 183.48ms：`hw=ACTIVE_WAIT, als_trig=0`
  - 5000.26ms：`hw=ACTIVE_FREE, wen=0, als_trig=0`
- 5000.26ms、x128、R 3 帧：`ms` 递增（74550/81140/96140），counts 变化；与 183.48ms 的 `counts/(T·g)` 比例接近 27.25.
- 残余：5000ms 帧间隔实测约 6–15s（非稳定 5s），需继续查 WEN=0 的 free-run 节拍；本轮不写结论.
- GUI：`src/G0/gui/tcs_live_gui.py`
  - 新增两行状态：
    - `设备: ... (INIT/SLEEP/IDLE/ACTIVE_WAIT/ACTIVE_FREE/SLEEP_SAI) | 数据: ... | 饱和: ...`
    - `固件: ... (MON/SETTLE/STREAM/ADJ_STAGE/AGC/SAT/BUSY) | 测量周期 ... | 节拍错误 ...`
  - 连接/Apply/ReadOnce/Reset 后立即请求；之后 1s 轮询；`io_lock` 忙则跳过，不打断长积分.
  - `ALS_TRIG/ASAT/DSAT` 标红.
- 保存按钮按范围约定暂缓.
- 测试前后 `samples=81, next_id=82` 未变；未发 `CLEAR/S/EXPORT`.
- No commit.

## 2026-11-13 帧级饱和标志、Save last single、积分挡位
- 端口：COM6 不可用，设备枚举为 COM7（CH340）；固件已上传 COM7.
- 固件 `storage_scan.cpp`：
  - `CSV_HEADER` 末尾增加 `asat,dsat,als_valid,als_trig`；`formatRow()` 同步写入.
  - `pollSensor()` 每帧读取 `STATUS2/STATUS4`，更新 `last_asat/last_dsat/last_als_trig`；成功读帧时 `last_valid=1`.
  - 旧 `readSample()` 只取前 21 字段，新增列不影响旧样本读取.
- 实测 CSV：
  - 183.48ms 行 flags `sat=0,asat=0,dsat=0,als_valid=1,als_trig=0`.
  - 5000.26ms 行 flags 相同；13 通道最大 `fy=220`，未见当前帧 DSAT.
  - 早前 GUI 显示 DSAT 更可能是 `STATE` 异步状态/旧帧；现以帧级 flags 为准.
- GUI `src/G0/gui/tcs_live_gui.py`：
  - 积分正常组：2.78–711.68 ms（16 档）；实验组 `[exp] 996.15/1503.99/2011.82/3007.97/4004.12/5000.26/8000.00 ms`.
  - 实验组 Apply 提示 `experimental: WEN=0, not for A calibration`.
  - 新增 `Save last single`；默认 `src/G0/gui/data/tcs_single_YYYYMMDD_HHMMSS.csv`；有单次结果时启用，断开后仍可保存.
  - CSV 字段：`timestamp,port,read_index,sample_id,ms,atime,astep,integration_ms,gain_idx,gain,sat,asat,dsat,als_valid,als_trig,f1...vis`.
  - `Last single read` 增加 `ASAT/DSAT`.
  - `.gitignore` 增加 `src/G0/gui/data/`.
- 保存实测：`src/G0/gui/data/tcs_single_20261113_202422.csv`，字段与读数一致；`als_valid=1`.
- `samples=81, next_id=82` 未变；未发 `CLEAR/S/EXPORT`.
- No commit.

## 2026-11-13 最新单色光扫描重新绘制

> 2026-11-18：本段对应 U04/U13，目录已删除；仅保留历史记录。

- 脚本：`src/E2/scripts/replot_latest_scan.py`；运行 `.venv\Scripts\python src\E2\scripts\replot_latest_scan.py`.
- 输入：`unarchived/data/tcs_single_*.csv` 81 个；按文件顺序映射 400–800 nm/5 nm；全部 183.48 ms、x128.
- `read_index` 缺口 46→48、80→82 记录在 `scan_index.csv`，未当波长索引.
- P：`unarchived/400-1100nm光功率数据汇总.xlsx` 400–800 nm.
- 计算：`R=counts/(T·g·P)`；`A=R·5 nm`；R_shape 逐通道峰值归一化.
- 输出：`unarchived/20261113_A_replot/`；`scan_index.csv`、`R_response`、`R_shape`、`A_shape`；4 张图.
- 校验：81 点；R_shape 每行 max=1；A=13×81；P 无缺失.
- 与 `20261111_A_step1` 归一化相关：f4 0.986、f7 0.982、fy 0.968、fxl 0.959、f6 0.950、f3 0.931、f8 0.918、f5 0.909、f1 0.839、f2 0.778、fz 0.719、vis 0.626、nir 0.540；峰移多为 0/+5 nm，fz −20、vis +40.
- 新曲线在 700–780 nm 出现额外长波尾部（f1/f2 等），需查杂散/order-sorting 后再作最终 A.
- 81 帧 `asat=dsat=1`，但 `sat=0`、最大 counts <65535；按用户确认视为未饱和，未排除、未标 suspect，flags 仅记录.
- 追加功率校准前后对比：
  - `fig_power_correction_comparison_new.png`：13 面板，灰虚线=不用 P，彩色=用 P，均逐通道归一化.
  - `R_uncorrected_response/shape`、`power_correction_effect.csv`.
  - 影响最大：f1 相关 0.707、rms 0.338；f2 相关 0.843；fz 0.939；vis 峰移 +45 nm.
  - f4/f5/f6/f7/fxl/f8 相关 ≥0.995 左右；功率校正在蓝端改变相对幅度最大.
- No commit.

## 2026-11-13 ASTATUS 帧饱和、fullscale 显示、Reset 恢复设置
- 驱动 `rtrobot_tcs3448`：
  - `readAllChannels()` 先读 `STATUS2.AVALID`，再读 `ASTATUS 0x94`（锁存 36 字节数据），最后读 ALS 数据.
  - `data` 增加 `asat_status/again_status`；`frame_sat` 来自 ASTATUS bit7.
- 固件 `storage_scan.cpp`：
  - CSV 末尾增加 `frame_sat`；`STATE` 增加 `frame_sat`.
  - `asat/dsat` 保留为 STATUS2 诊断，不再代表帧饱和.
  - 默认 monitor 改为保守组合：`atime=0/astep=999`（2.78ms）、`gain=x0.5`；开机/Reset 后由自动增益逐步调整.
- GUI：
  - info 行显示 `peak/fullscale (%)`；`fullscale` 来自 `#INFO`，缺省按 `min(65535,(atime+1)(astep+1))` 计算.
  - 红字改用 `frame_sat`；`asat/dsat` 仅作 STATUS2 debug 显示.
  - `Last single read` 显示 `frame_sat`；`Save last single` CSV 增加 `frame_sat`.
  - Reset：Auto OFF 时恢复 reset 前 T/g；Auto ON 时恢复自动；若恢复失败，固件保守默认仍生效.
- 实测：
  - 上传 COM7 后 `#INFO`：`mon_T=2.78ms, mon_gain=x1, fullscale=1000, wtime=2, wen=1`（自动增益启动中）.
  - `STATE`：`frame_sat=0, als_trig=0`；CSV header 末尾含 `frame_sat`.
  - GUI Reset 前 `183.48ms/x128/AE OFF`，Reset 后自动恢复为 `183.48ms/x128/AE manual`，`fullscale=65535`.
  - 假数据 `frame_sat=1`：设备状态行与 Last single 行均变红；`frame_sat=0` 恢复.
  - `samples=81, next_id=82` 未变；未发 `CLEAR/S/EXPORT`.
- No commit.

## 2026-11-13 VIS2/VIS3 与 ASTATUS 诊断暴露
- 驱动：`astatus_raw` 写入 `rtrobot_tcs3448_data_t`（ASTATUS 原始字节）.
- 固件：
  - CSV 末尾增加 `vis2,vis3,astatus_raw,again_status`.
  - `STATE` 增加 `vis2,vis3,astatus_raw,again_status`.
  - `last_vis2/last_vis3` 来自 18 通道 SMUX 的额外 VIS/CLEAR 读出.
- GUI：
  - 新增辅助状态行：`VIS2=count/fullscale (%) | VIS3=... | ASTATUS=0x.. | AGAIN=x...`.
  - `VIS2/VIS3` 超过 fullscale 时该行标红；`frame_sat` 仍单独控制主状态红字.
  - `Save last single` CSV 增加 `vis2,vis3,astatus_raw,again_status`.
- 实测 COM7（保守默认 2.78ms）：
  - `STATE`：`vis2=23, vis3=23, astatus_raw=12, again_status=12, frame_sat=0`.
  - GUI 辅助行：`VIS2=24/1000 (2.4%) | VIS3=24/1000 (2.4%) | ASTATUS=0x0C | AGAIN=x2048`.
  - CSV header 末尾含 `vis2,vis3,astatus_raw,again_status`.
- 说明：`frame_sat` 是整帧 OR，VIS2/VIS3 饱和可解释“13 柱不高但 frame_sat=1”；现有数据可据此定位.
- `samples=81, next_id=82` 未变；未 commit.

## 2026-11-17 三组单色光扫描响应曲线

> 2026-11-18：U08 已移除 20261113 对照；下方“vs 20261113”仅作历史记录。

- 脚本：`src/E2/scripts/replot_three_mono_runs.py`；运行 `.venv\Scripts\python src\E2\scripts\replot_three_mono_runs.py`.
- 输入：`src/E2/raw/20261117_E2_mono_400-800{,_R2_goto,_R3_step}`；41 点、400–800/10 nm、5 帧/点、183.48 ms/x64.
- R1：meta 无 move_mode，按用户说明与日志记为 goto；R2 meta goto；R3 meta step.
- 计算：每点 5 帧均值；`R=counts/(T·g·P)`；`A=R·10 nm`；P 来自 `400-1100nm光功率数据汇总.xlsx`；R_shape 逐通道归一化.
- 输出：`src/E2/processed/20261117_E2_mono_three_runs_replot/`；每组 samples/R/A；`run_summary/timing/run_comparison`；4 张图.
- 结果：
  - R1 vs R2（goto）：平均 shape corr 0.99999，RMS 0.0007–0.0008.
  - R3 vs R1/R2：平均 corr 0.9987，RMS ~0.010–0.017.
  - R3 counts 整体高约 14%，450/650 nm 有台阶；400–440≈1.01、450–640≈1.20–1.23、650–760≈1.10、800≈1.14.
  - 时长：R1/R2 191/192 s；R3 155 s.
  - 峰位大多一致；R3 fz 440→450 nm.
  - QC：全部 `sat_frames=0/frame_sat_frames=0`；帧 CV ~0.1%；dark skipped.
  - vs 20261113：三组平均 shape corr ≈0.926，最低 nir ~0.46–0.47；旧曲线长波尾部更强.
- 说明：450/650 台阶更像滤光片/光路状态差异；meta 未记录 slit/bandwidth/filter，不能只归因于 goto/step.
- No commit.

## 2026-11-18 78 对 A 前向检查与幂等性

- 脚本：
  - `src/E4/scripts/pair78_common.py`
  - `src/E2/scripts/check_A_78pairs.py`
  - `src/E4/scripts/test_idempotency_78pairs.py`
- 命令：
  - `.venv\Scripts\python src\E2\scripts\check_A_78pairs.py`
  - `.venv\Scripts\python src\E4\scripts\test_idempotency_78pairs.py`
- 数据：78 对 = G0 10 对 + E4 68 对；排除 G0 S00001/S00002 与 E4 CURRENT 帧。
- 统一网格：400–780 nm，10 nm；TCS `raw/(gain*T_ms)`，未做暗减；HPCS 逐样本峰值归一化。
- A：20261117 R1/R2/R3 的 10 nm 矩阵；每样本只拟合 1 个全局尺度；主指标排除 NIR。
- 输出：
  - `src/E2/processed/20261118_E2_A_check_78pairs/`
  - `src/E4/processed/20261118_E4_idempotency_78pairs/`
- A 检查（R1，n=78）：`rel_l2_no_nir` 中位 0.2331，余弦中位 0.9724，SAM 中位 13.48°；R2/R3 基本相同。
- A 检查分层（R1）：G0 0.1825；E4 batch1 0.2532；batch2 0.2084；batch3 0.5291。batch3 明显差，需查配对/光源/几何。
- 空对照（打乱 HPCS 配对，100 次）：R1 中位 rel-L2 均值 0.3418，范围 0.2872–0.3922。
- 幂等性（R1，n=78）：
  - `pinv`：cycle_x 中位 1.10e-15。
  - `pca_ls`：cycle_x 中位 1.36e-14。
  - `pca_nnls`：cycle_x 中位 3.75e-16；本批未触发明显 active-set 差异。
  - `ridge_1e-3`：cycle_x 中位 0.1158；`ridge_1e-2` 0.4070。
  - `pca_ridge_dd_raw`：cycle_x 中位 8.25；A 尺度不匹配使其输入远离训练尺度。
  - `pca_ridge_dd_shape`：cycle_x 中位 0.1187；scale-aware 对照。
- 结论：线性伪逆/PCA-LS 的循环闭合是代数恒等；循环误差小不等于谱准（pinv rel-L2 中位 0.8839）。幂等性只能作流水线自检，不能作精度证据。
- 校验：两个输出目录均生成；A 检查 234 行 = 78×3；幂等性 1872 行 = 78×3×8；CSV 无 NaN；图非空。
- No commit.

## 2026-11-18 单色光 A 自检与幂等性

- 脚本：
  - `src/E2/scripts/mono_common.py`
  - `src/E2/scripts/check_A_mono_self.py`
  - `src/E4/scripts/test_idempotency_mono.py`
- 命令：
  - `.venv\Scripts\python src\E2\scripts\check_A_mono_self.py`
  - `.venv\Scripts\python src\E4\scripts\test_idempotency_mono.py`
- 数据：直接使用生成 A 的 R1/R2/R3 10 nm 单色扫描；41 点，400–800 nm，5 帧均值；TCS `mean counts/(T*g)`；未做暗减。
- A 自检：
  - 同 run 自检（A 列 vs 同 run 实测）：R1 中位 6.64e-11，max 3.12e-10；R2 中位 7.73e-11；R3 中位 8.15e-11。
  - 自检接近机器精度，只说明代码/对齐一致，不是 A 准确。
  - 跨扫描：R1→R2 中位 1.85e-4，max 5.01e-4；R1→R3 中位 1.81e-3，max 8.28e-3；R2→R3 中位 1.68e-3。跨扫描才是重复性信息。
  - 尺度范围 0.01289–0.05950；与 `P/Δλ` 一致。
- 单色光幂等性（R1/R2/R3 × 39 点 × 8 算子 = 936 行）：
  - `pinv`：cycle_x 中位 2.83e-15，max 7.60e-15。
  - `pca_ls`：cycle_x 中位 1.70e-14；但重建谱不是 delta，峰位中位移 −150 nm，fidelity 中位 1.57。
  - `pca_nnls`：cycle_x 中位 4.57e-16；本批未触发明显 active-set 差异。
  - `ridge_1e-4/1e-3/1e-2`：cycle_x 中位 5.20e-3 / 4.26e-2 / 8.02e-2。
  - `pca_ridge_dd_raw`：cycle_x 中位 11.06；单色输入对数据驱动模型是 OOD。
  - `pca_ridge_dd_shape`：cycle_x 中位 0.555；尺度归一化后仍不闭合。
- 结论：同批单色光的自检和循环闭合主要是代数恒等；不能作为 A 准确或算法精度证据。数据驱动结果只反映 OOD，不反映宽带性能。
- 输出：
  - `src/E2/processed/20261118_E2_mono_A_selfcheck/`
  - `src/E4/processed/20261118_E4_mono_idempotency/`
- 校验：A 自检 123 行 = 3×41；逐通道 1599 行 = 3×41×13；跨扫描 369 行 = 9×41；幂等性 936 行 = 3×39×8；CSV 无 NaN；图非空。
- No commit.

## 2026-11-18 5 nm 旧管线停用

- 删除：
  - `unarchived/20261110_TCS3448_export/`（U02）
  - `unarchived/20261111_A_step1/`（U03）
  - `unarchived/20261113_A_replot/`（U04）
  - `unarchived/data/`（U13）
- 原因：U02/U03/U04/U13 属 5 nm 旧管线；U04 与 U08（10 nm 三扫汇总）平均形状相关约 0.926，长波尾部异常；按用户判断，不再作为 current A。
- 旧脚本移到 `src/E2/scripts/legacy/`，仅保留追溯：
  - `step1_power_and_A.py`
  - `step2_curves_and_power_compare.py`
  - `replot_latest_scan.py`
- 当前 A 主线：`src/E2/raw/20261117_E2_mono_*` + `src/E2/processed/20261117_E2_mono_three_runs_replot/`。
- U08 已移除 20261113 对照：`previous_comparison.csv` 与 `fig_three_vs_previous.png` 不再生成。
- U09–U12 保留；它们依赖 U08 的 10 nm A，不依赖 U04。
- 本次删除不改变 essay 内容。
- No commit.

## 2026-11-18 单色光工作目录迁移

- U01：`src/E4/processed/20261110_E4_PCA_basis_k8/`
- U05：`src/E2/raw/20261117_E2_mono_400-800/`
- U06：`src/E2/raw/20261117_E2_mono_400-800_R2_goto/`
- U07：`src/E2/raw/20261117_E2_mono_400-800_R3_step/`
- U08：`src/E2/processed/20261117_E2_mono_three_runs_replot/`
- U09：`src/E2/processed/20261118_E2_A_check_78pairs/`
- U10：`src/E2/processed/20261118_E2_mono_A_selfcheck/`
- U11：`src/E4/processed/20261118_E4_idempotency_78pairs/`
- U12：`src/E4/processed/20261118_E4_mono_idempotency/`
- U01/U05/U09 复制到 `essay/PCA_basis_k8/`、`essay/E2_mono_R1/`、`essay/A_check_78pairs/`；U05 只复制 meta/samples/qc。
- 脚本路径已更新；重跑 U08、U09、U10、U11、U12、U01 后数值不变。
- `unarchived/` 仅剩 `1.md`、`400-1100nm光功率数据汇总.xlsx`、`README.md`。
- No commit.

## 2026-11-18 TCS3448 设备存储清空

- 端口：`COM7`（CH340），115200 8N1。
- 脚本：`src/G0/scripts/clear_storage.py`；运行 `.venv\Scripts\python src\G0\scripts\clear_storage.py --port COM7 --yes`.
- 清空前 `#INFO`：`samples=81, next_id=82, busy=0, capture=0, stream=0`。
- 清空前配置：`mon_gain=x2048, mon_T=2.78ms, ae=1`；`cap_stage=S12/15, cap_gain=x1024, cap_T=5000.26ms`。
- 清空前 `#STATE`：`app=MON, hw=ACTIVE_WAIT, frame_sat=0, als_trig=0`。
- 用户选择：直接清空，不导出；81 条设备样本不可恢复。
- `CLEAR` 返回 `#CLEARED`；清空后 `#INFO`：`samples=0, next_id=1`；配置字段未变。
- `/CONFIG.CSV` 未删除；只清 `/Sxxxxx.CSV`。
- No commit.

## 2026-11-18 storage_scan 自动曝光重调

- 固件：`src/G0/tcs3448/src/storage_scan.cpp`
- capture stage：由 15 级改为 26 级；中低段曝光步长约 2×，不再 4× 跳变。
- capture 目标：`CAP_TARGET_FRACTION=0.58`；可接受区间 `CAP_ACCEPT_MIN=0.35` 到 `CAP_ACCEPT_MAX=0.80`；当前 stage 预测峰值在区间内不换挡。
- monitor：增加积分阶梯 `2.78 / 11.12 / 44.48 / 183.48 ms`；gain 优先，gain 到边界后再改 monitor T。
- monitor 可接受区间：`0.15–0.85` fullscale；检查周期由 4 帧改为 2 帧。
- 编译：`platformio.exe run -e storage_scan`，SUCCESS；RAM 6.7%，Flash 12.2%。
- 上传：`platformio.exe run -e storage_scan -t upload --upload-port COM7`，SUCCESS。
- 上电后低环境光自动过程：`x0.5/2.78ms` → `x2048/183.48ms`；cap stage 从 S26 调到 S24。说明低光下 monitor T 阶梯生效。
- 手动验证长积分：`AE 0`、`T 255 11240`、`G 11`，`R 1` 返回 peak 44729/65535（约 68%），说明 8 s/x1024 采集链路正常。
- `S` 复测：stage S24，`T=8000ms/gain=x1024`，peak 29533/65535（约 45%），sat=0，存储后已 `CLEAR`。
- 待核：一次在刚完成 monitor T 切换后执行 `S`，曾出现 peak 1972 的低峰值；随后复测正常。采新数据前若刚换挡/换光强，建议丢弃首个样本或先看 `STATE/peak`。
- 当前恢复：`AE 1`、monitor `x0.5/2.78ms`，`samples=0, next_id=1`；自动曝光会按新逻辑重新升档。
- 注意：capture stage 编号已改变，旧 S12/S15 记录不能与新编号直接比较；旧设备样本已清空。
- No commit.

## 2026-11-18 TCS3448 设备样本导出

- 端口：`COM7`，115200 8N1；设备：`storage_scan`。
- 命令：`.venv\Scripts\python src\G0\scripts\export_serial.py --port COM7 --out unarchived\20261118_TCS3448_storage_export`.
- 导出前 `#INFO`：`samples=11, next_id=12, cap_stage=S25/26`。
- 结果：`files=11`，`S00001.CSV`–`S00011.CSV`，每文件 1 行样本；`logs/serial.log` 已保存。
- 设备未清空；导出为只读复制。
- QC flags：11 行全部 `sat=0`、`asat=1`、`dsat=1`、`als_valid=1`、`frame_sat=1`；与已知 frame_sat flag 行为一致，需按未饱和保存并复核，不能写成已验证饱和测量。
- 无 HPCS 配对、无逐样本墙钟；`ms` 为设备 uptime。
- No commit.

## 2026-11-20 E4 68+11 model suite

- Scripts: `src/E4/scripts/pair89_common.py`, `src/E4/scripts/run_68plus11_suite.py`.
- Commands: `python src\E4\scripts\run_68plus11_suite.py --stage pairs`; `--stage model`; `--stage pca`; `--stage k`; `--stage loo`; `--stage idem`; `--stage mono`; `--stage acheck`; `--stage compare`.
- Output: `unarchived/20261120_E4_68plus11_model/` (79 train pairs, 89 eval pairs).
- Model: PCA k=8, Ridge alpha=0.1, cumulative EV=0.997903.
- Checks: 97 output files; no NaN in LOO, idempotency, A-check, mono tables; 11 sunlight pairs file-order paired.
- No commit.

## 2026-11-20 E4 68+11 K reselection

- Script: `src/E4/scripts/run_kreselect_suite.py`.
- Commands: `python src\E4\scripts\run_kreselect_suite.py --stage k`; `--stage evals`; `--stage recon`; `--stage figures`; `--stage manifest`.
- Output: `unarchived/20261120_E4_68plus11_Kreselect/`.
- K grid: 4,6,8,10,12,15,20; joint Ridge/MLP LOO score selects K=8; K=12 only for 99.9% EV.
- Recon external: G0 LED 9 samples; sunlight 11 with train68 model.
- Figures: 31 PNG in `figures_all/` plus guide.
- No commit.

## 2026-11-20 A_shape response curve figures

- Script: `src/E2/scripts/plot_A_response_curves.py`.
- Command: `python src\E2\scripts\plot_A_response_curves.py`.
- Output: `unarchived/20261120_response_matrix/`.
- Figures: 5 PNG curves; no heatmaps; R1/R2/R3 single and overlay, plus normalized overlay.
- No commit.

## 2026-11-20 Response matrix math note

- Script: `src/E2/scripts/response_matrix_math.py`.
- Command: `python src\E2\scripts\response_matrix_math.py`.
- Output: `unarchived/20261120_response_matrix_math/`.
- A: 12 non-NIR channels x 39 wavelengths; rank 12; cond(R1)=57.96; effective rank 99%=9.
- Sun full nullspace median 0.076; 750-770 nm nullspace median 0.698; detrended 740-780 median 0.998.
- Figures: 6 PNG curves; no heatmaps.
- No commit.

## 2026-11-20 Smoothed envelope model

- Script: `src/E4/scripts/run_smoothed_envelope.py`.
- Command: `python src\E4\scripts\run_smoothed_envelope.py`.
- Output: `unarchived/20261120_E4_smoothed_envelope/`.
- Gaussian smoothing: sigma grid 0/5/10/15/20/25; A median FWHM cap 16.99 nm; selected sigma=15 nm.
- PCA K grid 4/6/8/10/12 on smoothed target; selected K=6; Ridge alpha=0.1.
- External sun: train68 -> sun11; LED: train79 -> G0 LED 9.
- No direct ML models added.
- No commit.

## 2026-11-20 Smoothed envelope 79-train

- Script: `src/E4/scripts/run_smoothed_envelope_79train.py`.
- Command: `python src\E4\scripts\run_smoothed_envelope_79train.py`.
- Output: `unarchived/20261120_E4_smoothed_envelope_79train/`.
- Training: 79 pairs (E4 68 + Sun 11), LOO79 primary; no train68->sun external.
- Gaussian sigma auto: 15 nm; A FWHM cap 16.99 nm.
- PCA K auto: 4; Ridge alpha=0.1.
- LOO79 envelope rel-L2 median: all 0.2635, E4 0.2335, Sun 0.3233.
- G0 LED auxiliary external: 9 samples, envelope median 0.2198.
- No direct ML. No commit.

## 2026-11-20 Sun-only smoothing, 79-train mixed target

- Script: `src/E4/scripts/run_sun_only_smoothed_79.py`.
- Command: `python src\E4\scripts\run_sun_only_smoothed_79.py`.
- Output: `unarchived/20261120_E4_sun_only_smoothed_79train/`.
- Targets: E4 raw 10 nm; Sun Gaussian sigma=15 nm; 79 pairs; LOO79.
- K selected: 8 by group-normalized joint score; Ridge alpha=0.1.
- Results: E4 raw 0.3291; Sun envelope 0.3182; Sun raw 0.3128; G0 LED aux raw 0.2893.
- No combined total rel-L2. No direct ML. No commit.
## 2026-11-27 相对谱包络探索核查

- `.venv/Scripts/python.exe -B src/E2/scripts/audit_relative_envelope.py` 成功，写出 198 条逐样本结果、381 点构造谱对和汇总 JSON。程序验证同通道谱对非负且预测通道相对差小于 1e-6。
- 输入采用 R3 步进扫描的派生响应与已有配对索引。结果为探索诊断，详情见 `rebuild/ambient_envelope.md`。

## 2026-11-27 TCS3448 存储曝光修复

- 在 `src/G0/tcs3448/` 运行 `C:/Users/Dxr/.platformio/penv/Scripts/platformio.exe run -e storage_scan -e debug_scan`，最终两个环境均编译通过。
- `git diff --check -- src/G0/tcs3448` 通过。
- 2026-11-27 实机先从 COM7 导出并逐文件核对 119 个样本，再运行 `platformio.exe run -e storage_scan -t upload --upload-port COM7`，烧录成功，启动后仍报告 119 个样本。关灯下以 x0.5 / 2.78 ms、x128 / 183.48 ms、x0.5 / 2.78 ms 分别读 12 帧。36 帧锁存增益全部匹配，饱和标志全部为零。详见 `src/G0/raw/20261127_141731_G0_postflash_lamp_off/`。开灯与自动存储待验证。
- 同日开灯扫描与自动存储台架验证完成。自动拍摄在 x256 / 183.48 ms 检出 ALS 帧饱和并拒收，`fd_sat=0`。降回 x128 / 183.48 ms 重新测量并保存 S00120，回读确认设置增益与锁存增益一致、饱和标志清零、峰值 1483、设备样本数从 119 增至 120。全程约 12.8 秒，详见 `src/G0/raw/20261127_142250_G0_auto_capture/`。
- 同日复查 S00121/S00122 及最新两份 HPCS。旧 OLED 的分母是本次试探的等待公式，不能预测整次自动拍摄。修改后 OLED 分别显示累计耗时、当前积分设置和试探编号，串口增加该次试探实际耗时。运行 `platformio.exe run -e storage_scan` 成功，计时改动尚未烧录。

## 2026-11-27 TCS3448 台架工作台

- 通过 `.venv/Scripts/python.exe -B -` 运行离线冒烟检查。导入 `src/G0/gui/tcs_bench.py`，使用 2026-11-25 的 119 份真实设备 CSV 测试行解析和完整导出。路径型非法文件名、样本 ID 不符、缺少数据行及设备报告数量不符均被拦截。
- 创建 Tk 窗口，用模拟固件回包验证连接握手、依序配置手动曝光、读取监视帧、拍摄状态、设备样本查看及导出写盘。
- 通过 `.venv/Scripts/python.exe -B -` 调用工作台串口线程，连接实际 COM7 设备并验证 `I` 与 `STATE` 的回包。实机拍摄、导出和新版固件的调档行为待验证。

## 2026-12-01 TCS3448 带外响应候选矩阵

- 运行 `python -B src/E2/scripts/extend_tcs3448_response.py` 成功。用 `python -B -` 检查 13×53 维度、533 个 R3 实测值与原 `R3_A_shape.csv` 在数值精度内一致、4 个估算值与 152 个空白的来源状态逐点一致、有效值均非负，以及 PNG 可读取。
- `git diff --check` 通过。输出见 `src/E2/processed/20261201_tcs3448_band_extension/`。带外响应仍待实测，F1 与 NIR 的厂家先验未写入候选矩阵。

- 按后续要求运行 `python -B src/E2/scripts/plot_measured_response_edges.py`，仅以本机 R3 为输入。结果见 `src/E2/processed/20261201_tcs3448_measured_edge_scenarios/`，PNG 通过 Pillow 读取验证。带外曲线是边界延拓情景，供敏感性分析。
- 运行 `python -B src/E2/scripts/plot_r3_extended_response.py` 生成 13 路实测与外推曲线。用 `python -B -` 逐路验证实测响应值与 R3 完全一致，归一化峰值为 1，厂家先验只用于 F1 和 NIR，PNG 可读取。
- 同一命令导出 `R3_A_extended_380-900_step10.csv`。用 `python -B -` 核对矩阵为 13×53、原始通道顺序、400–800 nm 实测区与原 R3 矩阵在数值精度内一致，且全矩阵逐点等于导出响应表中的 `R × 10 nm`。带外列为外推。
\n2026-12-01：运行 .venv/Scripts/python -B src/E2/scripts/profile_blue_peak.py，输出 11 个样本的候选谱、残差与对照图。单帧场景不估计重复波动。
2026-12-01：.venv/Scripts/python -B src/E2/scripts/profile_blue_height.py 生成按灯留出的峰高范围诊断图和指标，缺可行解时记录 feasible=False 并回退宽带背景。
2026-12-01：运行 .venv/Scripts/python -B src/E2/scripts/compare_peak_height_rules.py；11 个样本、每例 5 种规则，固定背景及候选库，比较训练灯峰高范围。
2026-12-01：.venv/Scripts/python -B src/E2/scripts/audit_peak_library_oracle.py；生成 11 组同库 HPCS 选谱和通道选谱对照、逐通道差与重复帧标准差。
2026-12-01：.venv/Scripts/python -B src/E2/scripts/holdout_peak_channels.py；3 个样本各 11 次留出加全通道基线，留出的通道不参与背景、峰或尺度拟合。
2026-12-01：.venv/Scripts/python -B src/E2/scripts/test_external_led_library.py；验证 10 条 HPCS 谱在 400–780 nm 上完整且有限，回放 3 盏 LED 和 8 个外场配对。
2026-12-01：.venv/Scripts/python -B src/E2/scripts/test_led_pair_mixtures.py；11 个场景使用同一矩阵对比单模板与双模板候选；导出逐场景 PNG。
2026-12-01：.venv/Scripts/python -B src/E2/scripts/invert_multiscale_smooth.py；11 组多尺度非负反演逐通道选择正则强度，导出 11 张图。
2026-12-01：.venv/Scripts/python -B src/E2/scripts/invert_conditional_smoothing.py；11 场景检验分波段权重与逐通道门限。
2026-12-01：.venv/Scripts/python -B src/E2/scripts/compare_regional_smoothing.py；11 例各四种权重，样本内固定全局正则系数，导出 11 张分面图。

## 2026-12-02 单盏白光 LED 稳健连续反演诊断

- `.venv/Scripts/python.exe -B src/E2/scripts/diagnose_robust_white_led.py` 退出码 0，输出目录为 `src/E2/processed/20261202_white_led_huber_diagnostic/`。
- 逐例核对统一平滑 rel-L2 与 12 月 1 日连续反演 CSV 一致（绝对容差 1e-9）。4,191 条逐波长记录、242 条逐通道记录、11 张 1440×810 PNG 均通过核对，Pillow 可读取全部图。 `git diff --check` 通过。

## 2026-12-02 白灯同读数异谱构造

- `.venv/Scripts/python.exe -B src/E2/scripts/construct_white_led_collision.py` 成功。回读 CSV 检查两谱均非负，有 381 个波长点。12 路仿真响应的相对 L2 差为 2.9e-14。对照图通过读取检查。结果为 R3 线性模型仿真。

## 2026-12-02 LED 与环境光实测近邻

- `.venv/Scripts/python.exe -B src/E2/scripts/compare_measured_led_ambient.py` 成功。交叉比较 3 盏 LED 与 8 个外场及 1 个室内环境光场景，生成 27 条排序记录。两组输出各核对 381 个波长点、12 路单位 L2 归一化读数和 PNG。归一化基于实际计数，现场配对及光源标签的局限沿用 11 月 27 日记录。

## 2026-12-02 逐通道残差加权
运行 `.venv/Scripts/python.exe -B src/E2/scripts/compare_channel_weights.py` 成功。11 例基线原谱误差复现，11 通道分别乘 0.5、2，共 242 条结果，11 张逐例分面 PNG 通过读取检查。固定原正则，按 σ=20 nm 包络评估。逐例谱与汇总在 `src/E2/processed/20261202_channel_weights/`。

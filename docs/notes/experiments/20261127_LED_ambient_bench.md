# 2026-11-27 TCS3448 与 HPCS 台架数据索引

本日包含遮光、室内弱环境光、固定 LED、固件换版验证、室内 LED 主导混合光、LED 重复性测试和一批脱机外场数据回读。外场各样本的现场标签和 HPCS 配对待登记。记录用于 G0 与响应诊断，正式实验资格依 C0 验收。

## TCS 原始数据

均在 `src/G0/raw/` 下。监视 CSV 保存设备原始帧，`Sxxxxx.CSV` 是按设备样本 ID 回读的存储帧。串口日志保存主机时间戳、命令与回包。诊断 JSON 保存计算和采用的 QC 条件。部分采集或写盘出现的时序问题已保留在对应记录。

| 运行目录 | 主要文件 | 条件与备注 |
|---|---|---|
| `20261127_140800_G0_dark_preflight/` | `dark_frames.csv`、`serial.log`、`diagnostic.json` | 遮光，x0.5、2.78 ms，20 帧。首帧锁存旧增益原样保留。 |
| `20261127_141023_G0_weak_ambient_preflight/` | 8 份档位 CSV、日志、诊断 | 弱环境光，80 帧。最高档组内计数变化，原因待核。 |
| `20261127_141314_G0_fixed_light_preflight/` | 3 份监视 CSV、日志、诊断 | 固定灯开，旧固件，36 帧。最低档 `dsat=1`，锁存饱和为零。 |
| `20261127_141444_G0_lamp_off/` | `off_repeat1.csv`、`off_repeat2.csv`、日志、诊断 | 关灯，旧固件，24 帧，`dsat` 持续为 1。 |
| `20261127_141558_G0_preflash_backup/` | `DATA/S00001.CSV` 至 `DATA/S00119.CSV`、`serial.log` | 烧录前设备已有 119 个样本的核验备份。 |
| `20261127_141731_G0_postflash_lamp_off/` | 3 份档位 CSV、日志、诊断 | 新固件，关灯 36 帧。状态位均清零，锁存增益匹配。 |
| `20261127_141910_G0_postflash_lamp_on/` | 8 份档位 CSV、日志、诊断 | 新固件固定 LED 扫描，96 帧。x256 / 183.48 ms 报饱和，低档复测恢复。 |
| `20261127_142250_G0_auto_capture/` | `S00120.CSV`、日志、诊断 | 固定 LED，自动升档后拒收过曝帧，回退并保存。 |
| `20261127_143151_G0_latest_readback/` | `S00121.CSV`、`S00122.CSV`、串口日志 | 回读两条固定 LED 存储帧，均无饱和。 |
| `20261127_143916_G0_ambient_bracket1/` | `S00123.CSV`、日志、诊断 | 室内 LED 主导混合光。自动拍摄约 4 分钟，主机超时后重新连接回读，保存帧 `dsat=1`，待核。 |
| `20261127_145825_G0_LED_repeatability/` | `x64_first.csv`、`x4_first.csv`、`x8.csv`、`x4_return.csv`，两轮日志与诊断 | 固定 LED 重复性第一组，x64 的 20 帧饱和仍保留。x4 → x8 → x4 的 60 帧无饱和，未同步采 HPCS。 |
| `20261127_150236_G0_LED2_repeatability/` | `low3_step1_g3.csv`、`low3_step2_g4.csv`、`low3_step3_g3.csv`、日志、诊断 | 第二盏固定 LED，x4 → x8 → x4，183.48 ms，每档 20 帧。全部无饱和、锁存增益匹配，未同步采 HPCS。 |
| `20261127_151141_G0_LED3_repeatability/` | 3 份监视 CSV、`serial.log`、`diagnostic.json` | 第三盏 LED，x4 → x8 → x4，183.48 ms，共 60 帧。操作者确认电池耗尽。x8 第 4 帧出现过渡，第 5 帧起仅余低背景。整组排除出跨档和重复性比较，原始帧及自动计算留档。 |
| `20261127_153257_G0_ambient_manual_bracket/` | `T131_G11.csv`、`serial.log`、`diagnostic.json` | 室内 LED 主导混合光手动夹测，x1024 / 366.96 ms，5 帧无饱和且锁存增益匹配。 |
| `20261127_162710_G0_new_indoor_bracket/` | 各曝光档 CSV、`serial.log`、`diagnostic.json` | 新室内场景，操作者确认 LED 占主要，其他光源成分待核。采用 `T131_G05.csv` 的 x16 / 366.96 ms 共 5 帧，均无饱和且锁存增益匹配。高档试探帧保留。 |
| `20261127_165230_G0_field_export/` | `DATA/S00124.CSV` 至 `DATA/S00131.CSV`、`serial.log`、`diagnostic.json` | 脱机新增 8 个样本，均为 x16 / 366.96 ms，饱和标志为 0 且锁存增益匹配。操作者确认对应 8 份新 HPCS，按顺序配对；场景标签待登记。 |
| `20261127_182114_G0_LED_identification_A_round1/` | `A_round1_frames.csv`、预览帧、`serial.log`、`diagnostic.json` | LED 区分实验 A 灯第一轮，x4 / 183.48 ms，10 帧监视数据，全部无饱和且锁存增益匹配。未采 HPCS。 |
| `20261127_182254_G0_LED_identification_B_round1/` | `B_round1_frames.csv`、预览帧、`serial.log`、`diagnostic.json` | LED 区分实验 B 灯第一轮，同为 x4 / 183.48 ms，10 帧无饱和、锁存增益匹配。未采 HPCS。 |
| `20261127_182438_G0_LED_identification_C_round1/` | `C_round1_frames.csv`、预览帧、`serial.log`、`diagnostic.json` | LED 区分实验 C 灯第一轮，同为 x4 / 183.48 ms，10 帧无饱和、锁存增益匹配。未采 HPCS。 |
| `20261127_184348_G0_LED_formal_A_round1/` | `A_round1_frames.csv`、预览帧、`serial.log`、`diagnostic.json` | A 灯正式采集第 1 轮，x4 / 183.48 ms，10 帧，峰值 264，全部通过设备状态检查。操作者确认先采 HPCS，参考文件待补。 |
| `20261127_184510_G0_LED_formal_B_round1/` | `B_round1_frames.csv`、预览帧、`serial.log`、`diagnostic.json` | B 灯正式采集第 1 轮，x4 / 183.48 ms，10 帧，峰值 277–278，全部通过设备状态检查。操作者确认先采 HPCS，参考文件待补。 |
| `20261127_184716_G0_LED_formal_C_round1/` | `C_round1_frames.csv`、预览帧、`serial.log`、`diagnostic.json` | C 灯正式采集第 1 轮，x4 / 183.48 ms，10 帧，峰值 208，全部通过设备状态检查。操作者确认先采 HPCS，参考文件待补。 |

## HPCS 与衍生对照

本日提供的 23 份 HPCS 原件已归档到 `src/G0/raw/20261127_HPCS_bench_reference/reference/`。下表仅列文件名，配对与验收状态见表内对应的分析记录和 manifest。原件以采集资产保留，三份示意对照继续标为排除。

| 原件 | 条件及分析路径 |
|---|---|
| `OHS-143413.csv` | 固定 LED，与 S00120 先后测量。R3 对照在 `src/E2/processed/20261127_R3_fixed_lamp_S00120/`。 |
| `OHS-143643.csv`、`OHS-143804.csv` | 固定 LED，和 S00121/S00122 做交叉比较，一一配对待核。结果在 `src/E2/processed/20261127_latest_readback_comparison/`。 |
| `OHS-144715.csv`、`OHS-145719.csv` | 室内 LED 主导混合光，S00123 的候选夹测参考。两仪时钟关系及夹测顺序待核，结果在 `src/E2/processed/20261127_ambient_bracket_S00123/`。 |
| `OHS-154146.csv`、`OHS-154257.csv` | 手动夹测的两条 HPCS 参考，依据操作者采集顺序与最新文件匹配，两仪时钟关系待核。R3 和反演结果在 `src/E2/processed/20261127_ambient_manual_bracket/`。 |
| `OHS-163557.csv`、`OHS-163752.csv` | 新室内 LED 主导场景的两条候选夹测参考，依据操作者顺序和最新导出匹配，两仪时钟关系待核。固定设置对照结果在 `src/E2/processed/20261127_new_indoor_envelope/`。 |
| `OHS-183859.csv`、`OHS-183904.csv`、`OHS-183909.csv` | 操作者确认与第一轮 A、B、C 对应，仅为说明形状差异的示意对照。采集条件未严格控制，误差数字不用于正式性能评价、调参或独立验证。示意图和逐波长数据在 `src/E2/processed/20261127_led_identification_raw_comparison/`。 |
| `OHS-185211.csv`、`OHS-185425.csv`、`OHS-185543.csv` | 操作者确认按文件时间依次对应正式第 1 轮 A、B、C。未经平滑的原谱与 R3 中间谱、OLED 输出的对照在 `src/E2/processed/20261127_led_formal_round1_reference/`。两仪时钟待核，第 2 轮换距离验证待采。 |
| `OHS-165623.csv` 至 `OHS-165956.csv` 的 8 份导出 | 操作者确认对应 S00124–S00131，按 HPCS 文件时间、TCS 样本 ID 分别升序匹配。逐对配对及冻结设置下的正向和反演对照在 `src/E2/processed/20261127_field8_envelope/`。 |

资产索引见 `src/G0/manifest.csv` 与 `src/E2/manifest.csv`。原始串口文件需按 C0 保留，饱和、首帧错档与未核配对等问题保留在记录中。运行目录的时间使用主机时间，HPCS 文件名中的时间使用参考仪自身时钟。

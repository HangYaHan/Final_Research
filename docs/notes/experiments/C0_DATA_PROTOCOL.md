# C0 数据与评价约定

版本：v1.0 已冻结
日期：2026-10-28
状态：C0 已冻结；G0 2026-11-02 数据已归档并完成审计，严格 C0 状态为 `conditional`。
适用范围：所有新采集数据；旧数据不适用。
配套计划：`docs/notes/experiments/EXPERIMENT_PLAN.md`

## 0. 定位与门槛

C0 不是实验包，不产生论文结论。它冻结：

1. 我们恢复的物理量是什么、单位是什么；
2. 每样本数据必须带哪些 metadata；
3. 什么数据算合格、什么必须剔除；
4. 训练/验证/测试如何隔离；
5. 指标如何定义、如何报告；
6. G0 dry-run 如何验收。

规则：

- C0 已冻结（v1.0）；G0 未通过，不启动 E1。
- HPCS-320 绝对量按厂家校准与一级照度准确度使用；不是独立溯源。`absolute_spd_allowed=true`，但论文必须注明依据和几何。
- 旧数据不进入本约定；旧结果不引用为 current。

## 1. 量与单位

| 符号 | 含义 | 约定 |
|---|---|---|
| `y_raw` | 传感器原始 ADC counts | 不直接当 SPD |
| `d` | 同 T/g 下的暗响应 | 每次采集配套记录 |
| `z` | 暗校正后的响应 | `z=y_raw-d` |
| `G` | 曝光/增益归一化因子 | 优先实测档间比例，不直接用标称 g×T |
| `x` | 目标光谱 | 必须声明是相对 SPD 还是绝对光谱辐照度 |
| `A` | 响应矩阵 | 与 x 的单位和离散积分约定配套 |
| `n` | 测量误差 | 由 E1 估计 |

### 1.1 两种任务

- **shape_target**：只评价光谱形状；必须声明归一化方式（峰值、面积、L2 等）。
- **absolute_target**：评价绝对 SPD；按 HPCS-320 厂家绝对校准使用，注明“厂家校准、未独立验证”。
- **Lux**：可用 HPCS-320 的照度输出；必须绑定测量几何，并注明厂家一级准确度 ±4% 读数 ±1 个读数。

### 1.2 禁止

- 不把 ADC counts 写成 W/(m²·nm)。
- 不把相对谱峰值归一化后直接算 Lux。
- 不把不同归一化方式的谱误差混在同一张表。

## 2. 参考仪、光源与几何

### 2.1 HPCS-320 状态（厂家校准，未独立验证）

已记录（详见 `src/C0/HPCS320/README.md`）：

- 型号：HPCS-320 精华版；系统版本 1.38.3；
- 波长范围 380–780 nm；样例间隔 1 nm；光谱带宽 FWHM 4 nm；
- 波长准确度 ±0.5 nm；照度准确度一级（±4% 读数 ±1 个读数）；
- 样例单位 `[mW/m2/nm]`；手册称 P(λ) 为相对光谱功率分布，需在论文中说明；
- 样例日期 2026-09-16，积分时间 15 ms，暗信号 3136，峰值信号 52615。

绝对量使用前提：

- 使用 HPCS-320 的绝对光谱/照度输出；
- 每次测量记录几何照片 + 备注；
- 论文注明“厂家校准、未独立溯源”，不写成独立绝对标定；
- 序列号、校准日期暂缺时写 `unknown`。

当前状态：

```yaml
reference_status: manufacturer_calibrated
relative_spd_allowed: true
absolute_spd_allowed: true
absolute_spd_verified: false
lux_allowed: true
lux_basis: manufacturer_class_1_plus_geometry
```

### 2.2 单色仪

必须记录：

- 型号、狭缝宽度、实际带宽；
- 波长设定与实际波长误差；
- 带外杂散、order-sorting 滤光片状态；
- 扫描步长、起止波长、每点重复帧数；
- 光斑位置与入射角。

### 2.3 功率计

必须记录：

- 型号、探头、波长校准设置；
- 有效面积、光斑覆盖；
- 读数单位与不确定度；
- 与传感器芯片的几何关系。

功率计读数 W 不等于 W/(m²·nm)；转换成光谱辐照度需要面积、带宽和几何。

### 2.4 TCS3448 余弦矫正器

TCS3448 已加装余弦矫正器，参数暂记 `unknown`：

```yaml
modification: cosine_corrector
model: unknown
thickness_mm: unknown
distance_mm: unknown
aperture_change: unknown
install_date: unknown
```

- 厂商 irradiance responsivity 和旧 A 不能直接作为本机响应。
- E1 只评价线性、曝光、增益、暗场和噪声。
- E2 必须重新标定 A，并记录矫正器与几何。
- 绝对 SPD/Lux 不能用旧 A 推导。

## 3. 波长网格与 A 的约定

### 3.1 默认网格

C0 冻结：

- 原始保存：380–780 nm，1 nm；
- 主指标计算：400–780 nm，1 nm；
- 380–400 nm 保留但不进入主指标，单独标注低信噪/短波异常；
- 单色仪扫描：380–900 nm、step 2 nm，用于观察带外响应；
- 1 nm 是网格间隔，不是真实分辨率。

若 400–410 nm 重复性差，可把主指标改为 410–780 nm，并在结果中注明。

### 3.2 A 的离散化

连续模型：

```text
z_i = ∫ R_i(λ) E_λ(λ) dλ + n_i
```

若 `x_j = E_λ(λ_j)` 是采样点上的光谱辐照度密度，则：

```text
A_ij = R_i(λ_j) Δλ_j
z ≈ A x + n
```

若参考仪输出的是每个 bin 内的积分能量/辐照度，则 `A` 不再重复乘 `Δλ`。必须在 C0 中明确选哪一种，不能同一批数据混用。

### 3.3 单位一致性检查

- `A`、`x`、`y` 的归一化必须来自同一套 T/g 约定。
- 使用实测档间增益比，不直接用厂商标称增益。
- 不能把厂家归一化相对曲线直接当绝对响应。

## 4. Metadata schema

### 4.1 每样本最小必填

```text
sample_id, run_id, timestamp, source,
tcs_raw_file, hpcs_reference_file, dark_file,
atime, astep, gain, integration_time_ms, saturation,
geometry_note, geometry_photo, qc_status, notes
```

可选字段：`source_family`、`batch_id`、`gain_effective`、`operator`、`firmware_commit`、`script_commit`、`tcs_timestamp`、`hpcs_timestamp`。

### 4.2 文件分工

- `meta.yaml`：run 级信息，如实验 ID、日期、操作者、仪器、默认几何。
- `samples.csv`：一行一个样本，保存上表字段。
- `qc.csv`：run 级 QC 汇总；样本级问题写 `samples.csv` 的 `qc_status` 和 `notes`。
- 几何照片放 `geometry/`，文件名写进 `geometry_photo`。

### 4.3 YAML 模板

```yaml
experiment_id: null
run_id: null
date: null
operator: null
reference_instrument: HPCS-320
sensor: TCS3448
default_optics:
  geometry_note: null
  geometry_photo: null
notes: null
```

### 4.4 samples.csv 示例

```csv
sample_id,run_id,timestamp,source,tcs_raw_file,hpcs_reference_file,dark_file,atime,astep,gain,integration_time_ms,saturation,geometry_note,geometry_photo,qc_status,notes
E1_20261029_001_s03,20261029_E1_001,2026-10-29T14:32:10+08:00,LED_mix_03,frames/E1_20261029_001_s03.csv,reference/E1_20261029_001_s03_ref.csv,dark/E1_20261029_001_s03_dark.csv,35,999,128,100.08,false,"同轴 300 mm，0°",geometry/20261029_001.jpg,ok,
```

### 4.5 通道口径

- 官方 14-channel：11 spectral + clear + IR + flicker。
- C0 冻结的重建 13 维：`F1, F2, FZ, F3, F4, FY, F5, FXL, F6, F7, F8, NIR, VIS`。
- `VIS` 作为 clear 通道；`flicker` 不作为独立光谱通道。
- 后续如与固件通道名不一致，以本列表和实际 CSV 列名对照表为准。

## 5. 目录与文件命名

### 5.1 原始数据根目录

```text
src/<experiment_id>/raw/<YYYYMMDD>_<run_id>/
├─ meta.yaml
├─ samples.csv
├─ frames/
├─ dark/
├─ reference/
├─ geometry/
├─ logs/
└─ qc.csv
```

- `src/**/raw/` 不进 git。
- 采集完成后按文本约定视为只读；脚本只读不写。
- 不加 ACL，不依赖 Windows 文件夹只读属性。

### 5.2 命名

```text
frames/<sample_id>.csv
dark/<sample_id>_dark.csv
reference/<sample_id>_ref.csv
logs/<run_id>.log
```

`sample_id` 必须唯一；不得用“1、2、3”这类跨 run 重复编号。

## 6. manifest

### 6.1 规则

- 每个实验包在 `src/<experiment_id>/manifest.csv` 记录每个资产。
- 派生文件记录由哪个 raw 文件生成。
- 不计算文件哈希。

### 6.2 manifest 字段

```text
asset_id, path, bytes, run_id, experiment_id,
created_at, source, qc_status, derived_from, notes
```

## 7. QC

### 7.1 单帧

- 饱和：接近 ADC 满量程即标记。
- 暗场缺失或与当前 T/g 不匹配。
- metadata 不完整。
- 光源不稳定：参考谱漂移。
- 几何变化：光斑、距离、入射角。
- 重复帧。
- 通道异常：全零、跳变、固定值。

### 7.2 单 run

- 有效帧数、剔除帧数、剔除原因。
- 重复测量均值、标准差、相对标准差。
- 弱/中/强信号 SNR。
- 暗计数漂移、饱和比例。
- 参考仪与传感器时间对齐误差。

### 7.3 qc_status

```text
ok, saturated, dark_missing, metadata_missing,
source_unstable, geometry_changed, duplicate, excluded
```

QC 必须记录剔除，不得静默删除。

## 8. 数据划分

### 8.1 单位

按以下单位隔离：

- 物理灯具；
- 原始 LED 发射单元；
- 批次/装调日期。

不能只按随机行拆分。

### 8.2 层级

```text
L1 同分布独立组合
L2 leave-one-physical-source-out
L3 跨类别（LED → 卤钨/日光/荧光）
L4 复杂 SPD（窄带、双峰、多峰）
```

### 8.3 规则

- 外层测试先定义并冻结。
- 内层训练/验证负责调参。
- PCA、噪声估计、通道选择、归一化系数、超参只能来自训练/验证。
- 同一物理光源的重复测量不能跨 train/test。

## 9. 指标

| 指标 | 定义/说明 | 使用条件 |
|---|---|---|
| rel-L2 | `||xhat-x||₂ / max(||x||₂, ε)` | 声明归一化方式 |
| RMSE | 同时报告归一化与物理单位 | 绝对量任务用物理单位 |
| SAM | 光谱角；零向量单独处理 | 形状评价 |
| xy | CIE 1931 色度坐标 | 适用光谱范围 |
| Δu'v' | CIE 1976 色差 | 适用光谱范围 |
| CCT | McCamy 或指定方法 | 仅在适用域内报告 |
| Lux | `K_m ∫ E_λ V(λ) dλ` | 仅绝对标定合格时 |

规则：

- 形状任务与绝对量任务分开报告。
- 正向回投残差 `||A xhat-y||` 不等于 `||xhat-x||`。
- 三组 `rel` 协议不同不横比。
- `rms(log)` 必须注明区间与剔除标准。

## 10. G0 dry-run 验收

用 10 条样本走通：

```text
原始文件 → metadata → QC → 参考谱配对 → 指标代码测试
```

验收项：

- [ ] 任选一条样本可追溯采集参数、单位、原始文件、参考谱。
- [ ] `meta.yaml` 与 `samples.csv` 字段完整。
- [ ] `qc_status` 有明确结论。
- [ ] 参考谱与传感器时间对齐。
- [ ] 指标代码在 toy 数据上通过单元测试。
- [ ] 划分表已定义，未使用测试集调参。
- [ ] HPCS-320 绝对量注明厂家校准与几何；TCS3448 改装参数已记录。

G0 不通过，不启动 E1。

## 11. 待确认

1. HPCS-320 序列号、校准日期；绝对量按厂家校准、未独立验证。
2. 单色仪实际带宽、杂散、order-sorting 状态。
3. 功率计波长校准与几何。
4. 主指标区间：400–780 nm；若 400–410 重复性差，改 410–780 nm。
5. TCS3448 固定配置：ATIME、ASTEP、gain、积分时间、AGC 策略。
6. 数据集划分的具体物理光源清单。
7. TCS3448 余弦矫正器型号、厚度、距离、孔径；当前 `unknown`。

## 12. 变更记录

| 日期 | 版本 | 变更 |
|---|---|---|
| 2026-10-27 | v0.1 | 建立 C0；E0 取消；旧数据全部降级为 legacy |
| 2026-10-28 | v1.0 | 冻结 C0：取消 hash；数据放 `src/<experiment_id>/raw`；HPCS 绝对量按厂家校准；主指标 400–780 nm；TCS3448 余弦矫正器 unknown |

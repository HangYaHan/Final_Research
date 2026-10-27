# C0 数据与评价约定

版本：v0.1 草案
日期：2026-10-27
状态：采集前冻结中；HPCS-320 状态待确认。
适用范围：所有新采集数据；旧数据不适用。
配套计划：`docs/notes/experiments/EXPERIMENT_PLAN.md`

## 0. 定位与门槛

C0 不是实验包，不产生论文结论。它冻结：

1. 我们恢复的物理量是什么、单位是什么；
2. 每帧数据必须带哪些 metadata；
3. 什么数据算合格、什么必须剔除；
4. 训练/验证/测试如何隔离；
5. 指标如何定义、如何报告；
6. G0 dry-run 如何验收。

规则：

- C0 未冻结，不启动 E1。
- G0 未通过，不启动 E1。
- HPCS-320 状态未确认前：`absolute_spd_allowed=false`、`lux_allowed=false`。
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
- **absolute_target**：评价绝对 SPD；必须保存可溯源的辐射度尺度。只有 HPCS-320 绝对标定合格时才启用。
- **Lux**：只有绝对 SPD 或独立绝对照度标定合格时才报告。

### 1.2 禁止

- 不把 ADC counts 写成 W/(m²·nm)。
- 不把相对谱峰值归一化后直接算 Lux。
- 不把不同归一化方式的谱误差混在同一张表。

## 2. 参考仪、光源与几何

### 2.1 HPCS-320 状态（待确认）

必须记录：

- 型号、序列号、校准日期；
- 导出纵坐标单位：W/nm、W/(m²·nm)、相对 SPD 或其他；
- 是否绝对辐照度标定；
- 是否有独立照度/Lux 标定；
- 波长范围、采样间隔、分辨率/带宽；
- 测量几何：距离、孔径、入射角、光斑大小；
- 导出文件格式与版本。

在确认前：

```yaml
reference_status: pending
absolute_spd_allowed: false
lux_allowed: false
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

## 3. 波长网格与 A 的约定

### 3.1 默认网格

建议先锁定：

- 分析区间：380–780 nm；
- 分析步长：1 nm（仅表示网格，不表示真实分辨率）；
- 单色仪扫描：按实际需要，可 380–900 nm、step 2 nm，但必须注明；
- 重采样：在物理单位下积分/重采样，避免插值后总能量失真。

最终网格在 C0 冻结时确认。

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

### 4.1 每帧必填

```text
sample_id, run_id, experiment_id,
source_id, source_family, batch_id,
wavelength_nm, reference_value, reference_unit,
raw_channels, dark_channels,
atime, astep, gain_nominal, gain_effective,
integration_time_ms, saturation,
measurement_geometry, acquisition_time,
firmware_commit, script_commit,
operator, qc_status, notes
```

### 4.2 YAML 模板

```yaml
sample_id: null
run_id: null
experiment_id: null
source:
  source_id: null
  source_family: null
  batch_id: null
reference:
  instrument: HPCS-320
  value: null
  unit: null
  wavelength_nm: null
  calibration_date: null
sensor:
  model: TCS3448
  channels: []
  atime: null
  astep: null
  gain_nominal: null
  gain_effective: null
  integration_time_ms: null
  firmware_commit: null
optics:
  geometry: null
  distance_mm: null
  aperture: null
  incidence_angle_deg: null
acquisition:
  time: null
  operator: null
  script_commit: null
qc:
  status: null
  saturation: null
  notes: null
```

### 4.3 通道口径

- 官方 14-channel：11 spectral + clear + IR + flicker。
- 当前重建若用 13 维，必须写清是哪 13 个、哪些仅辅助。
- flicker 不作为独立光谱通道。

## 5. 目录与文件命名

### 5.1 原始数据根目录

```text
D:\Data\Final_Research\raw\
└─ <YYYYMMDD>_<experiment_id>_<run_id>\
   ├─ meta.yaml
   ├─ frames\
   ├─ dark\
   ├─ reference\
   ├─ logs\
   ├─ qc.csv
   └─ checksums.sha256
```

工作区通过 junction 访问：

```text
data/raw -> D:\Data\Final_Research\raw
```

### 5.2 命名

```text
frames/<sample_id>.csv
dark/<sample_id>_dark.csv
reference/<sample_id>_ref.csv
logs/<run_id>.log
```

`sample_id` 必须唯一；不得用“1、2、3”这类跨 run 重复编号。

## 6. Hash 与 manifest

### 6.1 规则

- 原始文件采集后立即计算 SHA-256。
- 每个 run 写 `checksums.sha256`。
- 全局 `data/manifest.csv` 记录每个资产。
- 派生文件记录由哪个 raw hash 生成。
- hash 不一致，默认数据不可用于正文。

### 6.2 manifest 字段

```text
asset_id, path, sha256, bytes, run_id, experiment_id,
created_at, source, qc_status, derived_from, notes
```

### 6.3 命令示例

```powershell
Get-FileHash -Algorithm SHA256 .\frames\sample_0001.csv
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
原始文件 → SHA-256 → metadata → QC → 参考谱配对 → 指标计算
```

验收项：

- [ ] 任选一条样本可追溯采集参数、单位、原始文件 hash、参考谱。
- [ ] `meta.yaml` 字段完整。
- [ ] `checksums.sha256` 可验证。
- [ ] `qc_status` 有明确结论。
- [ ] 参考谱与传感器时间对齐。
- [ ] 指标代码在 toy 数据上通过单元测试。
- [ ] 划分表已定义，未使用测试集调参。
- [ ] HPCS-320 状态已记录；未确认时绝对量任务关闭。

G0 不通过，不启动 E1。

## 11. 待确认

1. HPCS-320 导出纵坐标单位与绝对标定状态。
2. 单色仪实际带宽、杂散、order-sorting 状态。
3. 功率计波长校准与几何。
4. 最终分析波长网格：380–780 nm / 1 nm 是否合适。
5. TCS3448 固定配置：ATIME、ASTEP、gain、积分时间、AGC 策略。
6. 数据集划分的具体物理光源清单。
7. 是否保留任何旧数据作为历史对照；默认不保留。

## 12. 变更记录

| 日期 | 版本 | 变更 |
|---|---|---|
| 2026-10-27 | v0.1 | 建立 C0；E0 取消；旧数据全部降级为 legacy |

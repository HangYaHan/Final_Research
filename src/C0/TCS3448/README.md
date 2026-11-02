# TCS3448 C0 asset

来源：`unarchived/TCS3448_DS001121_1-01.pdf`（2026-10-28 归档）。

## 文件

| 文件 | 说明 |
|---|---|
| `TCS3448_DS001121_1-01.pdf` | ams OSRAM TCS3448 datasheet，DS001121 v1-01，2025-02-06，58 页 |
| `datasheet.md` | MarkItDown 逐页转换，带页码锚点 |

## 版本说明

- 本文件是 **v1-01 / 2025-02-06**。
- `docs/refs/papers/20_ams_osram_tcs3448_datasheet.pdf` 是较新的 **v2-00 / 2026-06-03**，61 页。
- 正式引用与寄存器核对优先用 v2-00；本目录保留 v1-01 作为 G0 归档和版本差异对照。

## 用途

- G0 阶段核对通道、ATIME/ASTEP、增益档位、ADC、SMUX 时序。
- 不做文件哈希。
- 手册参数不等于整机线性度验证；E1 仍需实测 TCS3448 原始数据。

## 余弦矫正器改装

TCS3448 已加装余弦矫正器，具体参数待补：

```yaml
modification: cosine_corrector
model: unknown
thickness_mm: unknown
distance_mm: unknown
aperture_change: unknown
install_date: unknown
```

影响：

- 角响应、有效孔径、étendue 和光谱透过率已改变。
- 厂商 irradiance responsivity 表不能直接当作本机响应。
- 旧 A 和旧标定系数只能作 legacy。
- E1 可测线性、积分时间、增益、暗场、噪声和重复性。
- 不得由 E1 直接得出绝对 SPD/Lux 结论。
- E2 必须重新标定 A，并记录矫正器与几何。

## 缺项

- TCS3448 原始 counts、暗帧、重复帧
- 采集时的 ATIME/ASTEP/gain、固件版本、通道映射
- 单色仪与功率计实测数据

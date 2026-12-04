# 2026-11-25 TCS3448 storage export

Status: raw device export; exploratory.

## Source

- Device: TCS3448 `storage_scan`
- Port: `COM7`, 115200 8N1
- Command: `EXPORT`
- Export time: 2026-11-25
- Samples: `S00001.CSV`–`S00119.CSV` (119)
- Device storage was **not** cleared after export (`samples=119, next_id=120`).

## Files

- `DATA/S00001.CSV`–`S00119.CSV`: one header + one sample row each.
- `logs/serial.log`: serial export log.

## QC flags

All 119 rows:

```text
sat=0
asat=1
dsat=1
als_valid=1
als_trig=0
frame_sat=1
```

`frame_sat=1` 与 `sat=0` 同时出现，延续之前 `storage_scan` 的已知 flag 行为；先按未饱和记录保存，不作为已验证饱和测量。使用前应结合原始 counts、通道峰值和实验条件复核。

Acquisition settings:

- gain: `x64` 2, `x128` 29, `x256` 49, `x512` 31, `x1024` 8
- integration_ms: `183.48` 103, `366.96` 9, `1464.92` 2, `2929.84` 3, `5000.26` 2

## Limits

- 无 HPCS 参考谱；不是配对数据。
- 无逐样本墙钟；`ms` 是设备 uptime。
- 采集条件以每行 `atime/astep/integration_ms/gain` 为准。
- 不主张绝对 SPD、Lux 或 CCT。
- 不把本次导出当正式 E1/E2 或论文结果。

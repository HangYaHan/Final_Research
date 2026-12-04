# 2026-11-18 TCS3448 storage export

Status: raw device export; exploratory.

## Source

- Device: TCS3448 `storage_scan`
- Port: `COM7`, 115200 8N1
- Command: `EXPORT`
- Export time: 2026-11-18
- Samples: `S00001.CSV`–`S00011.CSV` (11)
- Device storage was **not** cleared after export.

## Files

- `DATA/S00001.CSV`–`S00011.CSV`: one header + one sample row each.
- `logs/serial.log`: serial export log.

## QC flags

All 11 rows:

```text
sat=0
asat=1
dsat=1
als_valid=1
frame_sat=1
```

`frame_sat=1` 与 `sat=0` 同时出现，延续之前 `storage_scan` 的已知 flag 行为；先按未饱和记录保存，不作为已验证饱和测量。使用前应结合原始 counts、通道峰值和实验条件复核。

## Limits

- 无 HPCS 参考谱；不是配对数据。
- 无逐样本墙钟；`ms` 是设备 uptime。
- 采集条件以每行 `atime/astep/integration_ms/gain` 为准。
- 不主张绝对 SPD、Lux 或 CCT。
- 不把本次导出当正式 E1/E2 或论文结果。

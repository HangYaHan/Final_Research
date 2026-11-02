# E1-TG 采集一页检查表

## 开始前

- [ ] 新电脑已 `git clone`
- [ ] `.venv` 已建，已装 `pyserial numpy matplotlib`
- [ ] COM 口已确认
- [ ] 设备固件为 `storage_scan`
- [ ] `I` 能返回 `#INFO`
- [ ] 光源预热 20–30 min
- [ ] 几何、距离、角度、光斑固定
- [ ] 不用按键切增益
- [ ] 正式采集只用串口 `G`/`T`/`R`

## 每个 block 前

- [ ] 设置 `source_level` / `nd_filter`
- [ ] HPCS 记录源谱
- [ ] 形状 cosine ≥0.999
- [ ] 照度漂移 ≤1%
- [ ] 预检峰值 10–80% fullscale
- [ ] 暗场设置相同 T/gain

## 每个设置

- [ ] 设 T
- [ ] 设 gain
- [ ] 读回实际 gain
- [ ] 丢 2 帧 warm-up
- [ ] 采 30 帧
- [ ] `sat=0`
- [ ] 峰值 10–80% fullscale
- [ ] 帧数完整
- [ ] 记录 mean/SD/peak

## Block

- [ ] T: x64，T=2.78–400.32 ms
- [ ] G1: T100.08，x1–x64，S1
- [ ] G2: T100.08，x64–x512，S2
- [ ] G3: T100.08，x512–x2048，S3
- [ ] 重叠档 x64、x512 一致
- [ ] 每设置重复 2 次

## 停止条件

- [ ] 实际 gain 不符
- [ ] `sat=1` 或 >80% fullscale
- [ ] 源谱 cosine <0.999
- [ ] 照度漂移 >1%
- [ ] 暗场缺失
- [ ] 帧数不足/I2C 错误
- [ ] 设备重启 `#READY`

## 完成后

- [ ] `samples.csv` 完整
- [ ] `qc.csv` 完整
- [ ] `manifest.csv` 更新
- [ ] `VERIFY.md` 记录
- [ ] 不写正文结论
- [ ] 不 commit 原始数据

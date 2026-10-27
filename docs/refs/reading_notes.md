# 文献阅读队列

来源：`notes/archive/outline_v0.1_original.md` 文献阅读建议。
状态字段：下载状态见 `metadata.csv`；阅读状态默认 `unread`。

## 阅读优先级

- 核心先读：[01] Xue 2024、[02] Zhang 2025、[03] Guan 2023、[04] Gao 2022。
- 应用评价：[05] cost-effective integrated spectrometers。
- 具体论证：其余代表工作、标准、厂家资料。

## 队列

| ID | Key | 下载 | 阅读 | 读的目的 | 主要用途 |
|---|---|---|---|---|---|
| 01 | `xue2024advances` | 已下载 | unread | 编码分类、算法、系统性能评价 | 第一、四章 |
| 02 | `zhang2025reconstructive` | 已下载 | unread | 总体研究框架与硬件-算法协同 | 第一章 |
| 03 | `guan2023review` | 已下载 | unread | 微型计算光谱仪架构 | 第一章 |
| 04 | `gao2022computational` | 已下载 | unread | 逆问题和重建算法综述 | 第一、二、五章 |
| 05 | `li2022advances` | 已下载 | unread | 可制造性、应用导向评价 | 绪论、系统指标 |
| 06 | `peters2025integrated` | 已下载 | unread | 架构比较及物理性能限制 | 绪论 |
| 07 | `coppola2024iphaos` | 已下载 | unread | 比较文献性能口径 | 第一章 |
| 08 | `gamez2016compressed` | 已下载 | unread | 稀疏/低维先验基本背景 | 第二章 |
| 09 | `bec2021principles` | 已下载 | unread | 仪器应用与性能评价借鉴 | 非可见光直接对照 |
| 10 | `wang2026advances` | 已下载 | unread | 探测器编码/响应矩阵/稳定性 | 第一、四章 |
| 11 | `bao2015colloidal` | 已下载 | unread | 滤光阵列代表工作 | 染料去留讨论 |
| 12 | `redding2013compact` | 已下载 | unread | 标定及响应多样性 | 第一章 |
| 13 | `yang2019single` | 已下载 | unread | 低维响应编码代表 | 第一章 |
| 14 | `zhu2019compact` | 已下载 | unread | 商用 CMOS 相关背景 | 第一、三章 |
| 15 | `zhang2024miniature` | 已下载 | unread | 滤阵与重建对照 | 第一章 |
| 16 | `zhang2024snapshot` | 已下载 | unread | 数据驱动谱重建 | 第五章 |
| 17 | `yao2023integrated` | 已下载 | unread | 通道数量与测试协议示例 | 第四章 |
| 18 | `yao2023broadband` | 已下载 | unread | 分辨率评价需实验定义 | 第六章 |
| 19 | `cie2018colorimetry` | 官方开放数据集 | unread | XYZ、xy 等规范 | 第二、六章 |
| 20 | `amsosram2026tcs3448` | 已下载 | unread | 官方通道构成、接口与性能 | 第三章 |

## 技术讨论补充索引

2026-10-27 讨论新增 R01–R13，覆盖 TCS3448 手册、计量标准、PCA/SVD、物理一致性重建。见：

- `docs/refs/technical_index_2026-10-27.md`
- `docs/refs/technical_crosswalk.csv`

R01 对应现有 20，R04 对应现有 19；新增条目从 21 开始。未取得全文的标 `TODO`。

## 阅读记录模板

```text
ID:
读到的核心主张:
可引用的原句/页码:
与本文的关系:
支持/反驳本文哪条主张:
可能放入章节:
限制与不能外推之处:
阅读日期:
```

## 注意

- 每条主张至少对应 1—2 篇直接来源。
- 文献比较避免异指标横比。
- 正式引用前按学校 GB/T 7714 要求核实作者、卷期页。
- 厂家资料只作器件事实来源，不作为独立性能结论。

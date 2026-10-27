# 旧数据索引（legacy）

最后更新：2026-10-27
状态：只读登记；不得作为 current 引用。

## 1. 原则

1. 所有新实验数据重新采集。
2. 旧数据不链接、不迁移、不进入新训练/验证/测试/标定。
3. 旧结果不进入正文定量结论；只能作为问题线索或历史背景。
4. 本文件只登记路径、规模、问题和状态，不复制原始文件。
5. 旧数据不补 hash，不进入新 `data/manifest.csv`。

## 2. Graduation 旧数据

| 资产 | 路径 | 规模 | 状态 | 主要问题 |
|---|---|---|---|---|
| group2_white | `D:\Code\Graduation\data\raw\group2_white` | 约 2.04 GB；14,000 文件 | legacy | 缺统一 metadata；重复/试采未清；划分未按物理光源 |
| group3_mixed | `D:\Code\Graduation\data\raw\group3_mixed` | 约 1.14 GB；4,000 组配对 | legacy | 单位、几何、批次信息不足；训练/测试泄漏风险 |
| pure_mixed 结果 | `D:\Code\Graduation\data\pure_mixed\RESULT_bg_more` | 约 5.14 GB | legacy | 含 5.15 GB checkpoint；旧 XGBoost 结果，不引用 |
| group1_single | `D:\Code\Graduation\data\raw\group1_single` | 空 | missing | 无可用数据 |
| merged | `D:\Code\Graduation\data\merged` | 空 | missing | 无可用数据 |

## 3. TCS3448 旧数据

| 资产 | 路径 | 规模 | 状态 | 主要问题 |
|---|---|---|---|---|
| MONO.CSV | 仓库中不存在 | missing | missing | 原始单色仪扫描缺失 |
| absolute_response / A | 仓库中不存在 | missing | missing | 旧 A 无法复现 |
| SIX / standard | 仓库中不存在 | missing | missing | 旧验证集缺失 |
| power 表 | 仓库中不存在 | missing | missing | 光功率标定缺失 |
| result/*.csv | `D:\Code\TCS3448\result` | 约 200 KB | legacy | 派生曲线；协议/单位未统一，不引用 |

## 4. 旧代码

| 资产 | 路径 | 状态 | 处理 |
|---|---|---|---|
| 染料相机管线 | `D:\Code\Graduation\src` | legacy | 可迁入 `src/legacy_dye/`，不改结论 |
| TCS3448 固件/工具 | `D:\Code\TCS3448` | 可复用 | 迁入 `src/tcs3448/`，旧结果不进正文 |
| 旧论文稿 | `D:\Code\Graduation\doc\毕业论文初稿-建议.md` | legacy | 归档，不作为当前正文 |

## 5. 已知旧结论处置

| 旧结论 | 处置 |
|---|---|
| `rms(log)=0.44`，坏通道后 0.206 | 只作问题线索；新 A 重标后重新计算 |
| `rel≈0.11/0.23/2.3` | 不作新基线；协议不同，不横比 |
| 380 nm 主峰在 664 nm | 只作现象记录；根因需新实验证据 |
| 染料训练集内良好、真实照明差 | 可作研究动机；需可比协议后才写对照 |
| “8000 组” | 与仓库可见 4000 组配对不一致；不作为独立光源数 |

## 6. 访问规则

- 不建立 `data/raw` 到 Graduation 的 junction。
- 如需查看旧文件，直接访问原路径；只读。
- 任何旧结果若要进入正文，必须在新协议下重新生成对应指标，并记录协议差异。

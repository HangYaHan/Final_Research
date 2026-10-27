# 技术文献索引：2026-10-27 讨论

> 仅覆盖本日讨论：TCS3448 的积分时间、增益、线性与噪声；单色仪和功率计标定；低维先验、PCA/SVD、物理一致性重建；绝对/相对 SPD 与光色参数。不是此前“20 篇综述”清单的复制。**提供链接不意味着已取得全文**；厂商手册可能更新，请在实验记录中锁定所下载版本。

## 与现有文献库的关系

- 现有 01–20 编号保留，不重排。
- 本索引的 R01 对应现有 20（TCS3448 datasheet）；R04 对应现有 19（CIE 015）。
- R03、R05–R13 作为新增条目，从 21 开始编号。
- 映射见 `docs/refs/technical_crosswalk.csv`。
- 下文 `references/` 统一对应本仓库 `docs/refs/`。

## 推荐结构

```text
docs/refs/
  README.md
  metadata.csv
  references.bib
  technical_index_2026-10-27.md
  technical_crosswalk.csv
  datasheets/                       # 厂商手册
  standards/                        # 标准索引；受限 PDF 不公开提交
  papers/                           # 开放/授权 PDF
  notes/                            # 阅读卡片、页码、图号
```

使用 `local_path` 指定将来下载后的预期存放位置；没有实际下载的文献标记 `TODO`。建议对本地 PDF 记录版本、发布日期、SHA256、使用页码；不要把网页示意图当作自采图。

## A. 首要资料：厂商与物理计量

| ID | 资料 | 类型与本次用途 | 官方/可访问链接 | local_path / 状态 |
|---|---|---|---|---|
| R01 | ams OSRAM, **TCS3448 Data Sheet**, DS001121（实验时核对手头修订号） | 一手资料：ATIME/ASTEP、增益档位、ADC、通道配置、光学特性；手册参数不等于你的整机线性度验证 | [官方产品页](https://ams-osram.com/products/sensor-solutions/ambient-light-color-spectral-proximity-sensors/ams-tcs3448-spectral-color-sensor) | `references/datasheets/TCS3448_DS001121_version-to-check.pdf` / TODO |
| R02 | ams OSRAM, **TCS3448 Evaluation Kit / software documentation** | 了解通道读出、自动增益与采集时序；具体文件以产品页下载区为准 | [官方产品页](https://ams-osram.com/products/sensor-solutions/ambient-light-color-spectral-proximity-sensors/ams-tcs3448-spectral-color-sensor) | `references/datasheets/TCS3448_EVK.pdf` / TODO |
| R03 | CIE, **The Basis of Physical Photometry, 3rd Edition**, CIE 018:2019, DOI: 10.25039/TR.018.2019 | 辐射量与光度量、683 lm/W、照度定义 | [CIE 官方](https://www.cie.co.at/publications/basis-physical-photometry-3rd-edition) | `references/standards/CIE_018_2019.md`（先记录索引，正式标准依法获取） |
| R04 | CIE, **Colorimetry, 4th Edition**, CIE 015:2018 | XYZ、xy、标准观察者；注意所选波长覆盖 | [CIE 官方检索](https://cie.co.at/publications/colorimetry-4th-edition) | `references/standards/CIE_015_2018.md` |
| R05 | NIST, **Radiometry and Photometry** 相关资料 | 辐射功率、辐照度、辐亮度及绝对标定术语；作为计量学背景，不替代你自己的仪器手册 | [NIST 检索](https://www.nist.gov/search?query=radiometry%20photometry%20spectral%20irradiance) | `references/notes/NIST_radiometry.md` |
| R06 | Ocean Insight / Ocean Optics, **Integration Time and Scans to Average** | 参考商用光谱仪怎样区分一次硬件积分与独立帧平均；不同型号实现细节不适用于直接推断TCS3448 | [官方支持检索](https://www.oceanoptics.com/) | `references/notes/integration_vs_average.md` |

## B. 直接相关的重建方法论文

| ID | 文献 | 用途与迁移边界 | 链接 | local_path / 状态 |
|---|---|---|---|---|
| R07 | Lin, Y.-T. & Finlayson, G. D., **Physically Plausible Spectral Reconstruction**, *Sensors* 20(21), 6399 (2020). DOI: 10.3390/s20216399 | 物理前向一致性、曝光变化鲁棒性与同色异谱；原文主要是相机 RGB→谱，不可直接声称已经在TCS3448上验证 | [开放全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC7665140/) / [DOI](https://doi.org/10.3390/s20216399) | `references/papers/2020_Lin_Physically_Plausible_Spectral_Reconstruction.pdf` / TODO |
| R08 | **Spectral Reflectance Recovery from the Quadcolor Camera Signals Using the Interpolation and Weighted Principal Component Analysis Methods**, *Sensors* 22(16), 6288 (2022). DOI: 10.3390/s22166288 | PCA/wPCA、测量通道与表示基；研究目标是**物体反射率**，并非光源绝对SPD，需要注意任务差别 | [开放全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC9416231/) / [DOI](https://doi.org/10.3390/s22166288) | `references/papers/2022_Quadcolor_Weighted_PCA.pdf` / TODO |
| R09 | Jolliffe, I. T. & Cadima, J., **Principal component analysis: a review and recent developments**, *Phil. Trans. R. Soc. A* 374, 20150202 (2016). DOI: 10.1098/rsta.2015.0202 | PCA中心化、主成分、解释方差；数学基础阅读 | [DOI](https://doi.org/10.1098/rsta.2015.0202) | `references/papers/2016_Jolliffe_Cadima_PCA_review.pdf` / TODO |
| R10 | Halko, N., Martinsson, P. G. & Tropp, J. A., **Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions**, *SIAM Review* 53(2), 217–288 (2011). DOI: 10.1137/090771806 | SVD和低秩近似的进阶阅读；理解原理即可，13×261矩阵用普通SVD足够 | [DOI](https://doi.org/10.1137/090771806) | `references/papers/2011_Halko_Matrix_Decompositions.pdf` / TODO |
| R11 | Golub, G. H. & Van Loan, C. F., **Matrix Computations**, 4th ed. (2013) | 秩、SVD、条件数、最小二乘；教材索引而非开放全文 | [出版社](https://www.press.jhu.edu/books/title/10678/matrix-computations) | `references/notes/Golub_VanLoan_reading.md` |
| R12 | Hansen, P. C., **Discrete Inverse Problems: Insight and Algorithms** (2010) | 病态问题、正则化与截断SVD；教材索引 | [SIAM DOI](https://doi.org/10.1137/1.9780898718836) | `references/notes/Hansen_inverse_problems.md` |
| R13 | Candès, E. J., Romberg, J. & Tao, T., **Robust uncertainty principles: Exact signal reconstruction from highly incomplete frequency information**, *IEEE TIT* 52(2), 489–509 (2006). DOI: 10.1109/TIT.2005.862083 | 低维先验、稀疏恢复的理论背景；**并不能直接保证你的13通道测量满足压缩感知条件** | [DOI](https://doi.org/10.1109/TIT.2005.862083) | `references/papers/2006_Candes_Robust_Uncertainty.pdf` / TODO |

## C. C0 与 E1—E5 阅读映射

| 实验包 | 先读 | 阅读时摘录的问题 |
|---|---|---|
| C0 数据协议 | R03–R05、R07 | 参考光谱究竟是SPD、辐照度还是反射率？光色转换使用什么标准函数？ |
| E1 物理特性 | R01、R02、R06 | ATIME/ASTEP和增益、暗响应、ADC量程；长曝光与平均是否区分？ |
| E2 矩阵标定 | R01、R05、R08 | 单色仪有限带宽、参考功率和响应矩阵的单位；正向预测能否解释实测响应？ |
| E3 可恢复性 | R08–R12 | PCA表示误差 vs AB的稳定性；奇异值、噪声和白化 |
| E4 算法 | R07–R09、R12 | 数据驱动初值、物理一致性、正则化、曝光变化 |
| E5 泛化 | R07、R08 | 数据集依赖；相机反射率问题不能直接等同于光源SPD |

## D. 文献管理建议

每篇文献建立简短阅读卡：**核心假设 / 数学公式 / 数据集类型 / 评价指标 / 论文结果 / 能迁移至本课题的部分 / 不能迁移的部分 / 页码**。任何“作者证明”“手册保证”等说法都要回到原文逐项核验。尤其注意实际数据手册版本、光谱轴单位、光谱采样间距，以及论文中光源发射SPD与反射率恢复的任务差异。

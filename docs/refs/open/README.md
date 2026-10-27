# CIE 015:2018 的开放替代资料

CIE 015:2018《Colorimetry, 4th Edition》全文是付费标准，不公开。不要在仓库里放非授权 PDF。

## 已保存的官方开放数据

| 文件 | 内容 | 来源 |
|---|---|---|
| `CIE_xyz_1931_2deg.csv` | CIE 1931 2° 观察者颜色匹配函数，1 nm 步长 | CIE Open Access Datasets |
| `CIE_xyz_1931_2deg.csv_metadata.json` | 官方元数据、来源、校验信息 | CIE Open Access Datasets |

官方页面：

- 数据集：https://cie.co.at/datatable/cie-1931-colour-matching-functions-2-degree-observer
- 标准：https://cie.co.at/publications/colorimetry-4th-edition

## 引用

标准：

```text
CIE. CIE 015:2018 Colorimetry, 4th Edition. Vienna: Commission Internationale de l'Eclairage, 2018.
DOI: 10.25039/TR.015.2018
```

数据集：

```text
CIE. Colour-matching functions of CIE 1931 standard colorimetric observer.
Vienna: Commission Internationale de l'Eclairage, 2019.
DOI: 10.25039/CIE.DS.xvudnb9b
```

## 使用建议

- 论文引用标准：CIE 015:2018。
- 实际计算 XYZ/xy：使用本目录 1 nm CMF 数据，或开源 `colour-science`。
- CCT、色差、显色指数等公式：引用 CIE 015:2018 对应条款；开源实现可用 `colour-science` 或 `luxpy`，只作计算工具。
- 不要把“数据集开放”写成“标准全文开放”。
- 不要把 1 nm 采样间隔写成仪器光谱分辨率。

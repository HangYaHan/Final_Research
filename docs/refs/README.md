# 参考文献目录

## 结构

```text
refs/
├─ README.md          # 本说明
├─ metadata.csv       # 20 条文献元数据与获取状态，唯一状态源
├─ references.bib     # BibTeX
├─ reading_notes.md   # 阅读队列、用途、记录模板
├─ technical_index_2026-10-27.md  # 技术讨论补充索引 R01–R13
├─ technical_crosswalk.csv        # R 编号与现有 01–20 的映射
├─ papers/            # 已获取 PDF
└─ open/              # 官方开放数据集（CIE CMF 等）
```

`technical_index_2026-10-27.md` 补充计量、PCA/SVD、物理一致性重建资料；不代表全文已取得。新增条目尚未写入 `metadata.csv` 的，先以 crosswalk 的 `TODO` 状态为准。

## 命名

```text
<id>_<firstauthor>_<year>_<shorttitle>.pdf
```

例：`01_xue_2024_advances_miniaturized_computational_spectrometers.pdf`

## 当前下载状态

已下载 19 篇：01—18、20。PDF 统一在 `papers/`。

19 CIE 015:2018 是付费标准，全文不公开。已下载官方开放数据：

- `open/CIE_xyz_1931_2deg.csv`：CIE 1931 2° 观察者颜色匹配函数，1 nm。
- `open/CIE_xyz_1931_2deg.csv_metadata.json`：官方元数据。
- 数据 DOI：`10.25039/CIE.DS.xvudnb9b`。
- 标准 DOI：`10.25039/TR.015.2018`。
- 计算实现可用开源 `colour-science`；正式引用仍写 CIE 015:2018。

## 规则

- `metadata.csv` 是状态唯一来源；下载后更新 `access_status`、`pdf_path`、`verified`。
- 不绕过付费墙，不使用非授权镜像。
- 自动下载只使用出版社 OA、PMC/Europe PMC、arXiv、机构库等公开入口。
- 12 的 PDF 来自 arXiv，正式引用时核对出版社版本。
- 19 是付费标准；只保存官方开放数据集，不保存盗版全文。
- 20 为 datasheet revision v2-00，PDF 创建日期 2026-06-03。
- 正式引用前按 GB/T 7714 核实作者、卷期页。

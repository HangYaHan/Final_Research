# src/refs

文献 PDF 的逐页 Markdown 抽取与本地检索脚本。

```powershell
.venv\Scripts\python src\refs\extract.py
.venv\Scripts\python src\refs\build_index.py
.venv\Scripts\python src\refs\check.py
.venv\Scripts\python src\refs\search.py "spectrometer"
```

- `extract.py`：MarkItDown 逐页转换 `docs/refs/papers/`，输出 `docs/refs/text/`。
- `build_index.py`：建立 `docs/refs/index.sqlite` 的 FTS5 索引。
- `search.py`：CLI 检索，返回文献 ID、页码和片段。
- `check.py`：检查 PDF/文本覆盖、页码和空页。

规则：文本型 PDF；不做 OCR；不提取图片；不计算 hash。详细流程见 `docs/refs/README.md`。

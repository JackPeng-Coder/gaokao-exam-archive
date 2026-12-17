# 目录数据说明（catalog）

| 文件 | 说明 |
| --- | --- |
| `papers.csv` | 本仓库总目录（3391 行）：`seq,id,year,subject,area,paper_type,scope,exam_mode,comprehensive,coverage_regions,pages,quality_flags,notes,display_title,rel_dir,slug,pdf_path,docx_path,md_path,formats,built,text_built,pdf_mode,docx_mode,md_ocr,text_pdf_pages,pdf_chars,pdf_images,body_chars,pdf_bytes,docx_bytes,md_bytes,source_repo,source_path,source_url,ocr_source` |
| `coverage_matrix.csv` | 上游 biabwish 2008–2026 年「年份 × 科目 × 地区」覆盖矩阵（5,301 行，含状态/范围/卷型/建议路径） |
| `missing_or_partial.csv` | 剩余缺失/占位格清单（120 行：missing 116、placeholder 4；原始上游 364 行，本轮补全后剩余） |
| `summary_by_year_subject.csv` | 上游按年份×科目汇总的应覆盖/已覆盖/缺失格数 |
| `region_paper_type_history.csv` | 各地区逐年高考模式与语数外/综合选考卷型变迁（589 行） |
| `upstream_biabwish_manifest.csv` | 上游 2008–2026 年 2,662 套完整试卷的原始清单 |
| `quality_report.csv` | 带自动质检标记的试卷清单 |
| `supplements.csv` | 本轮补全的 223 套试卷清单（对应缺口格、来源、标记、三格式路径） |
| `stats.json` | 汇总统计（年份、科目、地区、来源、构建大小、质检计数） |

字段取值说明：

- `quality_flags`：分号分隔。`title_year_YYYY` 表示首页标题年份为 YYYY 且与目录年份不一致；其余见 `docs/QUALITY.md`。
- `pdf_mode`：`text_rewrite`（由文本 blocks 排版生成的可检索文本 PDF，当前全部记录；部分记录页末内嵌原卷页面影像）。
- `docx_mode`：`text_rewrite`（由同一文本源生成的可编辑 DOCX，当前全部记录；部分记录页末内嵌原卷页面影像）。
- `text_pdf_pages` / `pdf_chars` / `pdf_images`：文本 PDF 的排版页数、可提取字符数、内嵌原卷页面影像数（无页面影像的记录为 0）。
- `md_ocr`：文本来源。`pypdf` / `rapidocr`（2008–2026 上游 OCR）、`pymupdf`（历史卷文本层）、`pymupdf+rapidocr`（含 1977 等历史纯扫描卷 OCR）、`pymupdf-textlayer`。
- `built` / `text_built`：三格式是否已生成并通过校验。

许可与来源：见 [`SOURCES.md`](../SOURCES.md) 与 [`NOTICE.md`](../NOTICE.md)。

# 构建脚本说明

本目录包含从上游公开数据重建整个档案库的脚本（可检索文本为主，可选内嵌/链接原卷页面影像）。依赖见根目录 `requirements.txt`（Python 3.10+）。PDF/DOCX 需要系统安装 `SimSun`、`SimHei`、`KaiTi` 字体（Windows 默认有 `/Windows/Fonts/simsun.ttc`、`simhei.ttf`、`STKAITI.TTF`；其他系统可通过环境变量 `GAOKAO_FONTS_DIR` 指定字体目录）。

## 流水线

| 步骤 | 脚本 | 作用 |
| ---: | --- | --- |
| 0 | `00_fetch_upstream.py` | 用 git 部分克隆/稀疏检出把上游拉入 `upstream/`（不下载 mp3）：biabwish 的 PDF+Markdown+data/indexes/docs；deekur 两个仓库仅检出 1952–2007 年路径，并生成 `work_deekur_pre2008.json` 历史卷清单供步骤 1 读取。`upstream/` 不随仓库分发。 |
| 1 | `01_build_catalog.py` | 合并 biabwish 2,662 套（2008–2026 九科）与 deekur 508 套（1952–2007 数学/物理），解析历史卷文件名与上游变体 Markdown，运行启发式质检，生成 `work/records.json` 与 `catalog/` 元数据/缺口语料。 |
| 1b | `02_ocr_hist_scans.py` | 对 1952–2007 纯扫描历史卷（约 182 套，含 1977 各省卷）逐页 RapidOCR，写入文字版 MD 并更新 `work/status/<seq>.json`。每个 ONNX 进程 1 个 intra-op 线程，建议 `--workers 8~10`；已完成的记录自动跳过，可断点续跑。 |
| 2 | `02_build_text_formats.py` | 解析每卷 MD 为统一文本 blocks（含可选 `image` block），生成三种产物：Markdown、可编辑 DOCX（python-docx）、可检索文本 PDF（ReportLab，嵌入字体子集）。页面影像 blocks 在 DOCX/PDF 中内嵌、MD 中保留相对链接；更新 `work/status/<seq>.json`（页数/字符数/体积/内嵌图片数）。支持 `--workers`、`--limit`、`--start/--end`、`--year/--subject`、`--force`。 |
| 2 依赖 | `textdoc.py` | 共享 Markdown 解析器、块序列化器、DOCX 与 PDF 渲染器（宋体/黑体/楷体、页眉页脚、PAGE/NUMPAGES 域、表格、编号画布页码、等比图片嵌入）。 |
| 3 | `03_finalize_catalog.py` | 合并构建状态（`text_built`、`text_pdf_pages`、`pdf_chars`、`pdf_images`、`body_chars`、体积、MD 来源）到 `catalog/papers.csv`、`catalog/stats.json`、`catalog/quality_report.csv`。 |
| 4 | `04_build_indexes.py` | 生成根 `README.md`、各科 `archive/<科目>/README.md`、`indexes/*.md`、`docs/COVERAGE.md`、`docs/QUALITY.md`、`catalog/README.md`。 |
| 5 | `05_verify.py` | 逐卷校验：PDF 可打开/可渲染/可选文本；DOCX 合法 OOXML/正文文本/PAGE 页脚；MD 元数据/页码/正文及 `assets/` 图片引用存在；有 MD 图片引用的记录须在 PDF/DOCX 中含对应内嵌图片；索引链接可达。计算 SHA-256 写入 `catalog/artifact_checksums.csv`（含 `md_image_refs`），输出 `catalog/verification_report.json` 与 `docs/VERIFICATION.md`。 |
| 6 | `06_audit_corpus.py` | 只读独立语料审查：按规范化正文指纹统计重复/共用卷副本，核对 MD YAML 与 `catalog/papers.csv` 元数据、分页标记、图片引用、残留 OCR 水印与解析/回忆版启发式标记，输出 JSON 摘要（`--output catalog/audit_corpus_report.json`）。 |

## 典型重建命令

```bash
pip install -r requirements.txt
python tools/00_fetch_upstream.py
python tools/01_build_catalog.py
python tools/02_ocr_hist_scans.py --workers 10        # 历史扫描卷 OCR（耗时较长，可断点续跑）
python tools/02_build_text_formats.py --workers 8
python tools/03_finalize_catalog.py
python tools/04_build_indexes.py
python tools/05_verify.py
python tools/06_audit_corpus.py --output catalog/audit_corpus_report.json
```

> 说明：`01_build_catalog.py` 依赖 `work_deekur_pre2008.json`（由 `00_fetch_upstream.py` 生成）；`02_ocr_hist_scans.py` 在全新环境会处理全部约 189 套文本层过少的历史卷（39 套扫描页较少 + 约 150 套纯扫描），本仓库最终状态中所有 508 套历史卷均已具备文本。`01_build_catalog.py` 仅生成上游基础目录；最终 3,391 条目录中的 223 条补充/替换卷、2,477 套页面影像、`text_fingerprint`/`same_text_as` 字段及 2026-12-18 质检补标由独立补全/审查流程加入（见 `docs/AUDIT.md`），这些后处理脚本未全部保留在仓库中，逐卷记录以 `catalog/supplements.csv`、`catalog/shared_text_groups.csv` 与 `catalog/papers.csv` 为准。

## 文本 blocks 与三种格式

- 每卷 Markdown 经 `textdoc.parse_archive_md` 解析为 blocks：`p`（段落）、`h2`/`h3`（小标题）、`page`（`### 第 N 页` 分页标记）、`note`、`bullet`、`table`（Markdown 表格）、`image`（`![alt](assets/...)` 原卷页面影像）。OCR 自动换行会按题号/选项/大题标记重新合并为段落。
- 同一份 blocks 既序列化回 MD，也渲染为 DOCX 与 PDF，因此三种格式文字与图片引用一致。
- **PDF**：A4，左/右 50 pt，上/下 54 pt；标题黑体 16.5 pt，正文宋体 10.4 pt / 行距 17.4 pt，`wordWrap='CJK'`；页眉显示「年份 · 科目 · 地区 · 卷种」与「高考真题档案 · 文本版」；页脚含来源与「第 X 页 / 共 Y 页」；字体子集嵌入；原卷页面影像等比缩放后内嵌。
- **DOCX**：A4，页边距 2.0/2.2 cm；正文宋体 + Times New Roman 10.5 pt、1.35 倍行距；标题黑体 16 pt；页眉页脚与 `PAGE`/`NUMPAGES` 域；表格使用 `Table Grid` 并重复表头；原卷页面影像以居中图片段落内嵌。
- **MD**：YAML front matter 字段：`title, year, subject, area, paper_type, scope, exam_mode, comprehensive, coverage_regions, original_pages, quality_flags, source_repo, source_url, text_source, text_version, formats, layout`；`layout` 标注三种格式均同源文本，并说明页面影像的链接/内嵌方式。

## 忽略项

`upstream/`、`work/`、`work_*.json`、`work_*.log` 等由 `.gitignore` 忽略。`archive/`、`catalog/`、`indexes/`、`docs/` 为最终产物与报告。

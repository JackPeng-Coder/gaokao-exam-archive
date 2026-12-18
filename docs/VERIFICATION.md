# 产物校验报告

校验时间：2026-12-17 17:20:45；校验脚本：`tools/05_verify.py`。

> **2026-12-18 独立审查、第二轮水印清理、第三轮物理替换与第四轮 29 套物理补图更新**：第一轮基线校验结论（3×3,391 个产物通过）适用于未变化记录；同日第二轮清理 363 条正文水印并重建其 MD/DOCX/PDF（1,089 个文件），用 `05_verify.check_one` 对 363 套重建产物逐条复核 0 错误，全部 3,391 个 MD 哈希复核一致。第三轮将 `seq 2682`（2023 上海物理）替换为 YLXDXX LaTeX 学生版并新增 6 页页面影像：PDF 11 页 / 4,488 字符 / 6 张内嵌影像，MD 3,047 字符 / 6 条图片引用，DOCX 3,006 字符 / 6 张图片，`check_one` 0 错误。`catalog/artifact_checksums.csv` 与下表总量/样例已同步为第三轮结果；链接与清理明细详见 [`AUDIT.md`](AUDIT.md)、[`catalog/watermark_cleanup_report.csv`](../catalog/watermark_cleanup_report.csv)。

## 1. 校验结果汇总

| 检查项 | 结果 |
| --- | ---: |
| 目录记录 | 3391 |
| PDF 可打开、可渲染、含可选文本（>30 字符） | 3391/3391 |
| DOCX 为合法 OOXML、含正文文本、含页码页脚 | 3391/3391 |
| MD 含 YAML 元数据（`text_version: true`/`layout`/`source_url`）、`### 第 1 页` 标记与正文 | 3391/3391 |
| 产物级错误总数 | 0 |
| 索引/README 相对链接检查（审查后复核） | 41402 条，失效 0 条（基线 41,342 条） |
| PDF 总页数（文本重排后） | 35,272 页 |
| PDF 可提取字符总数 | 23,391,716 字符 |
| 含原卷页面影像的试卷数（PDF / DOCX / MD） | 2507 / 2507 / 2507 套 |
| PDF 内嵌原卷页面影像总数 / DOCX 内嵌图片总数 | 13677 张 / 13677 张 |
| MD 原卷页面影像引用 / 缺失文件 | 13677 条 / 0 条 |
| DOCX 正文文本总数 | 18,352,295 字符 |
| MD 正文文本总数 | 18,182,770 字符 |
| PDF / DOCX / MD 总体积 | 1684.9 MB / 893.6 MB / 47.9 MB |
| 清洗后 MD 仍残留的已知水印模式行（仅 3 类窄模式） | 0 行 |
| 其他 OCR 水印片段（`ocr_watermark_residue`，第二轮清理后） | 0 条（原 363 条已清理并重建） |
| 校验耗时 | 44.7 秒 |

## 2. 格式与文本来源分布

- PDF 模式：`text_rewrite` 3391 套
- DOCX 模式：`text_rewrite` 3391 套
- MD 文本来源：`pypdf` 2382 套；`pymupdf` 319 套；`rapidocr` 318 套；`pymupdf+rapidocr` 182 套；`pymupdf-textlayer` 71 套；`html-text` 47 套；`latex-student-pdf-text` 1 套；`structured-yaml` 36 套；`renrendoc-preview-text` 28 套；`structured-json-latex` 4 套；`latex-markdown` 2 套；`docx-text` 1 套

> 三种格式以可检索文本为主体：PDF 由 ReportLab 排版并嵌入宋体/黑体/楷体子集，DOCX 为 python-docx 可编辑文本，MD 为同源 Markdown；部分记录在对应页末附从上游原卷 PDF 渲染的灰度页面影像（`assets/` 目录，PDF/DOCX 内嵌、MD 相对链接），用于对照原卷插图、公式与版式。

## 3. SHA-256 校验样例

全部文件的 SHA-256、页数、字符数见 [`catalog/artifact_checksums.csv`](../catalog/artifact_checksums.csv)。

| 试卷 | 原卷页数 | 文本 PDF 页数 / 字符 / 内嵌影像 | PDF 体积 / SHA-256 前 16 位 | DOCX 字符 / 体积 / SHA-256 前 16 位 | MD 字符 / 体积 / SHA-256 前 16 位 |
| --- | ---: | --- | --- | --- | --- |
| 2025年普通高等学校招生全国统一考试 数学（新高考全国Ⅰ卷） | 30 | 46 / 29,102 / 21 | 1411 KB / `24bc653057138943` | 17,546 / 957 KB / `a1fa5ea03be93ddf` | 18,030 / 48 KB / `22acfc0254366688` |
| 2024年普通高等学校招生全国统一考试 语文（新高考全国Ⅰ卷） | 9 | 17 / 10,252 / 9 | 1319 KB / `64b1059eee4f1ac1` | 8,395 / 785 KB / `fa419087150d9d9f` | 8,699 / 27 KB / `3e820bc33a8e7336` |
| 1952年高考 物理试卷（全国卷） | 3 | 3 / 2,692 / 0 | 141 KB / `1fb29437c0781046` | 2,329 / 42 KB / `4be8e3a16d3102e8` | 2,116 / 6 KB / `b6f2af28011b7f25` |
| 2025年普通高等学校招生全国统一考试 英语（新高考全国Ⅰ卷） | 11 | 10 / 22,040 / 1 | 271 KB / `4e7e09bc0e1104eb` | 17,492 / 145 KB / `a670f6291aacec4e` | 17,321 / 25 KB / `760ae850f76812ce` |
| 1977年高考 数学试卷（云南卷）（适用于：云南） | 5 | 2 / 2,390 / 0 | 112 KB / `a5cff15a70f66849` | 2,069 / 41 KB / `b5b5fbe0c899bb2b` | 1,943 / 5 KB / `781324e101e8f495` |

## 4. 错误明细

无。全部记录通过产物级校验。

## 5. 复现校验

```bash
python tools/05_verify.py
```

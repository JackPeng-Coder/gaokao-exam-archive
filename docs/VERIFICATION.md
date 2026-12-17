# 产物校验报告

校验时间：2026-12-17 13:34:35；校验脚本：`tools/05_verify.py`。

## 1. 校验结果汇总

| 检查项 | 结果 |
| --- | ---: |
| 目录记录 | 3378 |
| PDF 可打开、可渲染、含可选文本（>30 字符）且内嵌位图 = 0 | 3378/3378 |
| DOCX 为合法 OOXML、含正文文本、无 drawing/media（0 图片）、含页码页脚 | 3378/3378 |
| MD 含 YAML 元数据（`text_version: true`/`layout`/`source_url`）、`### 第 1 页` 标记与正文 | 3378/3378 |
| 产物级错误总数 | 0 |
| 索引/README 相对链接检查 | 41185 条，失效 0 条 |
| PDF 总页数（文本重排后） | 15,444 页 |
| PDF 可提取字符总数 | 21,070,010 字符 |
| PDF 内嵌位图总数 | 0 |
| DOCX 正文文本总数 / 内嵌图片总数 | 17,835,210 字符 / 0 张 |
| MD 正文文本总数 | 17,079,684 字符 |
| PDF / DOCX / MD 总体积 | 649.6 MB / 152.8 MB / 45.0 MB |
| 清洗后 MD 仍残留的已知水印模式行 | 0 行 |
| 校验耗时 | 13.3 秒 |

## 2. 格式与文本来源分布

- PDF 模式：`text_rewrite` 3378 套
- DOCX 模式：`text_rewrite` 3378 套
- MD 文本来源：`pypdf` 2389 套；`rapidocr` 322 套；`pymupdf` 319 套；`pymupdf+rapidocr` 182 套；`pymupdf-textlayer` 72 套；`structured-yaml` 36 套；`renrendoc-preview-text` 28 套；`html-text` 23 套；`structured-json-latex` 4 套；`latex-markdown` 2 套；`docx-text` 1 套

> 三种格式均为纯文字版：PDF 由 ReportLab 排版并嵌入宋体/黑体/楷体子集，DOCX 为 python-docx 可编辑文本，MD 为同源 Markdown；校验确认 PDF 位图=0、DOCX drawing/media=0。

## 3. SHA-256 校验样例

全部文件的 SHA-256、页数、字符数见 [`catalog/artifact_checksums.csv`](../catalog/artifact_checksums.csv)。

| 试卷 | 原卷页数 | 文本 PDF 页数 / 字符 / 位图 | PDF 体积 / SHA-256 前 16 位 | DOCX 字符 / 体积 / SHA-256 前 16 位 | MD 字符 / 体积 / SHA-256 前 16 位 |
| --- | ---: | --- | --- | --- | --- |
| 2025年普通高等学校招生全国统一考试 数学（新高考全国Ⅰ卷） | 30 | 13 / 25,968 / 0 | 196 KB / `36d2876beb1d4cdb` | 17,489 / 53 KB / `cdd57a165f0d1c52` | 16,992 / 46 KB / `bd4a2ad65195ebb5` |
| 2024年普通高等学校招生全国统一考试 语文（新高考全国Ⅰ卷） | 9 | 6 / 9,172 / 0 | 341 KB / `66bb5e4931721280` | 8,345 / 52 KB / `b4fd16944081391f` | 8,235 / 25 KB / `15911b039b156edc` |
| 1952年高考 物理试卷（全国卷） | 3 | 3 / 2,692 / 0 | 141 KB / `1fb29437c0781046` | 2,329 / 42 KB / `4be8e3a16d3102e8` | 2,116 / 6 KB / `b6f2af28011b7f25` |
| 2025年普通高等学校招生全国统一考试 英语（新高考全国Ⅰ卷） | 11 | 8 / 21,856 / 0 | 134 KB / `f1e07099b91ca814` | 17,480 / 50 KB / `508894ef945e1e4b` | 17,263 / 24 KB / `f59d95097cf2019d` |
| 1977年高考 数学试卷（云南卷）（适用于：云南） | 5 | 2 / 2,390 / 0 | 112 KB / `a5cff15a70f66849` | 2,069 / 41 KB / `b5b5fbe0c899bb2b` | 1,943 / 5 KB / `781324e101e8f495` |

## 4. 错误明细

无。全部记录通过产物级校验。

## 5. 复现校验

```bash
python tools/05_verify.py
```

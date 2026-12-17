# 数据来源与整理方法 · Sources & Provenance

本档案库不是官方发布渠道，而是对多个公开开源整理项目的**纯文字再归档**：从公开 OCR 文本、PDF 文本层与扫描件 OCR 中提取试题文字，重新分类并统一排版为 **Markdown / DOCX / PDF 三种文字版**。每份试卷在 `catalog/papers.csv` 中都记录了 `source_repo`、`source_path`、`source_url`，Markdown 文件头部 YAML 也保留来源链接，可逐卷回溯。

## 1. 直接数据来源（文本提取来源，仓库不分发原始扫描件）

| 来源项目 | 版本 / 提交 | 贡献范围 | 数量 | 说明 |
| --- | --- | --- | ---: | --- |
| [biabwish/gaokao-papers-index](https://github.com/biabwish/gaokao-papers-index) | `6246d6d` (2026-09-22) | **2008–2026 年，九科**（语文、数学、英语、物理、化学、生物、政治、历史、地理），全国卷与 31 个省级地区卷 | 2,662 套 | 使用其 OCR / 文本提取 Markdown（上游由 `pypdf`、`RapidOCR` 等生成）与覆盖矩阵元数据；不复制其 PDF/MP3 原件。 |
| [deekur/gaokaomath](https://github.com/deekur/gaokaomath) | `579ca9a` | **1952–2007 年数学**（含 1958 分省卷、1977 各省卷、2000–2007 春季高考等） | 351 套 | 仅取 2007 年及以前；优先使用 PDF 内嵌文本层，纯扫描卷用 RapidOCR 识别。 |
| [deekur/gaokaophysics](https://github.com/deekur/gaokaophysics) | `5f5a32a` | **1952–2007 年物理**（含 1958 分省卷、1977 各省卷、春季高考理综物理部分等） | 157 套 | 仅取 2007 年及以前；同上。 |

> 合计 **3,170 套试卷**：2008–2026 年九科 2,662 套；1952–2007 年数学 351 套、物理 157 套。1966–1976 年高考停招，无试卷。

## 2. 上游目录与元数据沿用

- `catalog/coverage_matrix.csv`、`catalog/missing_or_partial.csv`、`catalog/summary_by_year_subject.csv`、`catalog/region_paper_type_history.csv`、`catalog/upstream_biabwish_manifest.csv` 来自 biabwish/gaokao-papers-index 的 `data/` 目录，用于呈现 2008–2026 年九科 × 31 省的应收/实收覆盖情况。
- `catalog/papers.csv` 是本仓库整合后的总目录，新增 1952–2007 年数学、物理记录和每卷的文本来源、构建状态、页数/字符数/体积、质检标记。

## 3. 由源文件到三种文字版的转换规则

为了保证一致性，每套试卷先解析为统一的**文本 blocks**（标题、提示、`第 N 页` 分页标记、小标题、段落、列表、表格），三种格式全部由同一份 blocks 生成：

| 产物 | 生成规则 | 说明 |
| --- | --- | --- |
| **MD** | 由 blocks 序列化为 Markdown（YAML 元数据 + `### 第 N 页` + 段落/表格/小标题）。 | 可检索、可 `grep`、可喂给 AI；调换了题目顺序或重排了段落以适配纯文本阅读。 |
| **DOCX** | 用 `python-docx` 生成可编辑 Word：A4、宋体/Times New Roman 正文、黑体标题、楷体提示、页眉页脚与 `PAGE`/`NUMPAGES` 域、Markdown 表格转 Word 表格。 | **纯文字、可编辑、无图片**；文字、段落、表格均可在 Word 中直接修改。 |
| **PDF** | 用 ReportLab 从同一 blocks 排版：A4、宋体正文/黑体标题/楷体提示（字体子集嵌入）、页眉页脚、`第 X 页 / 共 Y 页`、真实表格。 | **纯文字、可选可搜可复制、内嵌位图 0 张**；不是扫描件，也不是把 DOCX 转成图片。 |

无论 MD、DOCX 还是 PDF，**均不包含原卷扫描页、整页截图或插图位图**。几何图、地图、实验装置图、化学结构式等在纯文字版中缺失；公式、上下标、表格与图形题描述由 OCR/文本层产生，可能存在错漏。需要核对原卷版式与插图时，请使用每条记录的 `source_url`。

### 文本来源与 OCR

- **2008–2026 九科（2,662 套）**：直接使用 biabwish 上游 OCR/文本提取 Markdown（`pypdf` 2,396 套、`rapidocr` 266 套），清理常见推广水印/页眉页脚行后重新解析排版。
- **1952–2007 数学/物理（508 套）**：326 套直接提取 PDF 内嵌文本层；182 套纯扫描卷（含 1977 年各省卷等）用 RapidOCR 逐页识别后写入文本版。

## 4. 已调研、可供后续补缺或校订的开源项目（未直接复制）

- [qingshuo/China-Gaokao-Papers-Collection](https://github.com/qingshuo/China-Gaokao-Papers-Collection)：925 套完整卷（1987–2026），含 SHA-256、核验状态与补充答案。
- [DxAThing/Gaokao-Math-Problems-Compilation](https://github.com/DxAThing/Gaokao-Math-Problems-Compilation)：1952–2026 数学 LaTeX/TikZ 重排（777 卷、16,321 题、3,599 幅矢量图，CC BY-SA 4.0），适合校订数学公式文字。
- [YLXDXX/gaokao-physics-archive](https://github.com/YLXDXX/gaokao-physics-archive)：物理 LaTeX 重排档案，可校订公式与统一版式。
- [MuqueX/gaokao-geography](https://github.com/MuqueX/gaokao-geography)：地理真题、答案与评分细则，双域名核验 184 套。
- [Jillax/gaokao-history-papers](https://github.com/Jillax/gaokao-history-papers)：2015–2026 新高考历史 131 套归档。
- [Zaxaerith/GaokaoCHN](https://github.com/Zaxaerith/GaokaoCHN)、[GaokaoENG](https://github.com/Zaxaerith/GaokaoENG)、[GaokaoGEO](https://github.com/Zaxaerith/GaokaoGEO)：语文、英语、地理 Word 版真题（原生可编辑文本，可补全本库部分卷的缺失题目/答案）。
- [ZhangYixuan-in-BUPT/gaokao-english-exam-database](https://github.com/ZhangYixuan-in-BUPT/gaokao-english-exam-database)：2008–2026 英语 233 套结构化题库。
- [rainewhk/gaokao](https://github.com/rainewhk/gaokao)、[OpenLMLab/GAOKAO-Bench](https://github.com/OpenLMLab/GAOKAO-Bench)、[OpenMOSS/GAOKAO-MM](https://github.com/OpenMOSS/GAOKAO-MM)：九科题目级结构化数据与带图选择题基准。
- [chenghuaning/Gaokao_Chemistry](https://github.com/chenghuaning/Gaokao_Chemistry)：高考化学真题与专题资料。

## 5. 已知缺口与质检标记

- biabwish 2008–2026 覆盖矩阵中仍有 **363 个「年份 × 科目 × 地区」格**为缺失/占位（见 `catalog/missing_or_partial.csv` 与 `docs/COVERAGE.md`），主要集中在 2008–2011 年早期地方卷及 2024–2026 年部分自主命题选考科目。
- 1952–2007 年除数学、物理外的其他科目尚未纳入本版本：公开开源整理中这些早期科目的完整原卷高度分散，后续可借助上表项目继续补齐。
- 上游 OCR/文件存在少量已知问题，已在 `catalog/quality_report.csv` 中标记：`title_year_*`（首页标题年份与目录年份不一致）、`analysis_version`（疑似解析版而非空白原卷）、`recalled_version`（回忆版）、`source_uncertain`（来源存疑，如 1958 安徽数学）、`region_unknown`（1958 数学一套地区不明）等。标记不等于定论，欢迎提交 Issue 指正。
- **纯文字版固有限制**：公式、上下标、几何图/地图/实验图/结构式缺失或错漏；DOCX 与 PDF 使用统一的文本重排版式，不复刻原卷分栏、字号与插图位置。

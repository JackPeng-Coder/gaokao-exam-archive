# 质量说明与质检标记

## 1. 三种格式的定位与保真度

| 格式 | 定位 | 保真度 | 使用建议 |
| --- | --- | --- | --- |
| `.pdf` | 可检索文本 PDF | 由纯文本 blocks 排版生成：A4 页面、宋体/黑体/楷体（子集嵌入）、页眉页脚与页码、标题/分隔线/表格；文字可选可搜；**不嵌入任何扫描页或位图** | 打印、阅读、全文检索（首选） |
| `.docx` | 可编辑文本 DOCX | 与 PDF 同源的可编辑 Word：A4 页面、宋体/Times New Roman 正文、黑体标题、页眉页脚与 PAGE/NUMPAGES 域、表格；**不含整页图片** | 二次编辑、批注、教师组卷、复制粘贴 |
| `.md` | 可检索 Markdown | 与 PDF/DOCX 同源的纯文本 Markdown：YAML 元数据、`### 第 N 页` 分页标记、表格/小标题；2008–2026 来自上游 OCR/pypdf 文本，1952–2007 中 391 套为 PDF 文本层、182 套为 RapidOCR 文本 | 全文检索、版本管理、AI/语料处理、快速浏览 |

> **纯文字版说明**：本仓库的 PDF / DOCX / MD **全部为文字版**，不包含扫描图片或整页截图。三种格式由同一份文本 blocks 生成，因此内容一致。也因此，原卷中的几何图、地图、实验装置图、化学结构式与复杂公式无法以图片形式呈现——OCR 文本对公式/上下标/图形题可能有错漏，需核对原始来源（每条记录均保留 `source_url`）。

## 2. 自动质检标记汇总

质检规则基于上游 OCR Markdown 首页文本与历史文件名启发式判断，仅为复核提示，**不是定论**。完整清单见 [`catalog/quality_report.csv`](../catalog/quality_report.csv)。

| 标记 | 含义 | 涉及试卷数 |
| --- | --- | ---: |
| `watermarked_source` | 上游扫描原卷/OCR 首页出现学科网、雪山学社、微信公众号等第三方水印；本仓库文本版已尽力清理 OCR 水印行，原卷水印请核对 source_url | 418 |
| `analysis_version` | 首页含「参考答案与试题解析 / 答案与解析」等，疑似解析版而非空白原卷 | 16 |
| `recalled_version` | 首页标题/说明含「回忆（版）」，为考生回忆整理而非官方原卷 | 14 |
| `title_year_mismatch` | 首页标题明确写出的年份与目录年份不一致（如 2019 年目录下文件实为 2016 年卷） | 7 |
| `source_uncertain` | 历史文件名标注「来源网络，不确定真实性」（如 1958 安徽数学） | 1 |
| `region_unknown` | 历史文件名标注「不明」（如 1958 数学一套地区不明） | 1 |
| `choice_section_note` | 历史文件名含选做/文理选做说明 | 1 |

**本轮补充试卷标记**（共 120 套，逐卷见 [`catalog/supplements.csv`](../catalog/supplements.csv)）：`supplement` 120 套；`qingshuo_curated` 44 套；`muque_verified_full` 23 套；`supplement_partial_or_unverified_source` 9 套；`pre2008_geo_partial_source` 4 套；`deekur_physics_textlayer` 16 套；`jillax_catalog` 24 套；`jillax_image_ocr_source` 8 套；`supplement_partial_source` 2 套；`replaced_source_qingshuo` 2 套；`source_verified_clean` 2 套。

## 3. 需要重点复核的试卷（非水印、非补充来源类标记）

| 序号 | 年份 | 科目 | 地区 | 卷种 | 标记 | 文件 |
| ---: | ---: | --- | --- | --- | --- | --- |
| 14 | 1958 | 数学 | 全国 | 全国卷 | region_unknown | [PDF](../archive/数学/1958/全国/全国卷/1958_数学_全国卷.pdf) |
| 19 | 1958 | 数学 | 安徽 | 安徽卷 | source_uncertain | [PDF](../archive/数学/1958/安徽/安徽卷/1958_数学_安徽卷.pdf) |
| 128 | 1978 | 数学 | 全国 | 全国卷 | choice_section_note | [PDF](../archive/数学/1978/全国/全国卷/1978_数学_全国卷.pdf) |
| 516 | 2008 | 语文 | 山东 | 山东卷 | analysis_version | [PDF](../archive/语文/2008/山东/山东卷/2008_语文_山东卷.pdf) |
| 537 | 2008 | 数学 | 四川 | 四川卷 | analysis_version | [PDF](../archive/数学/2008/四川/四川卷/2008_数学_四川卷.pdf) |
| 737 | 2009 | 数学 | 湖南 | 湖南卷 | analysis_version | [PDF](../archive/数学/2009/湖南/湖南卷/2009_数学_湖南卷.pdf) |
| 900 | 2010 | 语文 | 四川 | 四川卷 | analysis_version | [PDF](../archive/语文/2010/四川/四川卷/2010_语文_四川卷.pdf) |
| 920 | 2010 | 数学 | 四川 | 四川卷 | analysis_version | [PDF](../archive/数学/2010/四川/四川卷/2010_数学_四川卷.pdf) |
| 993 | 2010 | 化学 | 山东 | 山东理综 | analysis_version | [PDF](../archive/化学/2010/山东/山东理综/2010_化学_山东理综.pdf) |
| 1063 | 2010 | 历史 | 天津 | 天津文综 | analysis_version | [PDF](../archive/历史/2010/天津/天津文综/2010_历史_天津文综.pdf) |
| 1065 | 2010 | 历史 | 广东 | 广东文综 | analysis_version | [PDF](../archive/历史/2010/广东/广东文综/2010_历史_广东文综.pdf) |
| 1131 | 2011 | 数学 | 天津 | 天津卷 | analysis_version | [PDF](../archive/数学/2011/天津/天津卷/2011_数学_天津卷.pdf) |
| 1137 | 2011 | 数学 | 浙江 | 浙江卷 | analysis_version | [PDF](../archive/数学/2011/浙江/浙江卷/2011_数学_浙江卷.pdf) |
| 1192 | 2011 | 物理 | 浙江 | 浙江理综 | title_year_2010 | [PDF](../archive/物理/2011/浙江/浙江理综/2011_物理_浙江理综.pdf) |
| 1214 | 2011 | 化学 | 山东 | 山东理综 | analysis_version | [PDF](../archive/化学/2011/山东/山东理综/2011_化学_山东理综.pdf) |
| 1371 | 2012 | 数学 | 广东 | 广东卷 | analysis_version | [PDF](../archive/数学/2012/广东/广东卷/2012_数学_广东卷.pdf) |
| 1750 | 2014 | 语文 | 广西 | 广西卷 | analysis_version | [PDF](../archive/语文/2014/广西/广西卷/2014_语文_广西卷.pdf) |
| 2070 | 2016 | 生物 | 四川 | 四川理综 | analysis_version | [PDF](../archive/生物/2016/四川/四川理综/2016_生物_四川理综.pdf) |
| 2266 | 2019 | 语文 | 江西 | 浙江卷 | title_year_2016; analysis_version | [PDF](../archive/语文/2019/江西/浙江卷/2019_语文_江西浙江卷.pdf) |
| 2338 | 2020 | 语文 | 全国 | 上海卷 | title_year_2019 | [PDF](../archive/语文/2020/全国/上海卷/2020_语文_上海卷.pdf) |
| 2347 | 2020 | 语文 | 安徽 | 江苏卷 | title_year_2017; analysis_version | [PDF](../archive/语文/2020/安徽/江苏卷/2020_语文_安徽江苏卷.pdf) |
| 2430 | 2021 | 语文 | 全国 | 全国乙卷 | title_year_2022 | [PDF](../archive/语文/2021/全国/全国乙卷/2021_语文_全国乙卷.pdf) |
| 2433 | 2021 | 语文 | 全国 | 新高考全国Ⅱ卷 | title_year_2023 | [PDF](../archive/语文/2021/全国/新高考全国Ⅱ卷/2021_语文_新高考全国Ⅱ卷.pdf) |
| 2436 | 2021 | 语文 | 浙江 | 浙江卷 | title_year_2024 | [PDF](../archive/语文/2021/浙江/浙江卷/2021_语文_浙江卷.pdf) |
| 2682 | 2023 | 物理 | 上海 | 上海卷 | recalled_version | [PDF](../archive/物理/2023/上海/上海卷/2023_物理_上海卷.pdf) |
| 2842 | 2024 | 化学 | 上海 | 上海卷 | recalled_version | [PDF](../archive/化学/2024/上海/上海卷/2024_化学_上海卷.pdf) |
| 2914 | 2024 | 地理 | 上海 | 上海卷 | recalled_version | [PDF](../archive/地理/2024/上海/上海卷/2024_地理_上海卷.pdf) |
| 2971 | 2025 | 化学 | 上海 | 上海卷 | recalled_version | [PDF](../archive/化学/2025/上海/上海卷/2025_化学_上海卷.pdf) |
| 2974 | 2025 | 化学 | 北京 | 北京卷 | recalled_version | [PDF](../archive/化学/2025/北京/北京卷/2025_化学_北京卷.pdf) |
| 2985 | 2025 | 化学 | 浙江 | 浙江卷 | recalled_version | [PDF](../archive/化学/2025/浙江/浙江卷/2025_化学_浙江卷.pdf) |
| 3048 | 2025 | 地理 | 上海 | 上海卷 | recalled_version | [PDF](../archive/地理/2025/上海/上海卷/2025_地理_上海卷.pdf) |
| 3100 | 2026 | 化学 | 江苏 | 江苏卷 | recalled_version | [PDF](../archive/化学/2026/江苏/江苏卷/2026_化学_江苏卷.pdf) |
| 3103 | 2026 | 化学 | 浙江 | 浙江卷 | recalled_version | [PDF](../archive/化学/2026/浙江/浙江卷/2026_化学_浙江卷.pdf) |
| 3111 | 2026 | 生物 | 全国 | 新高考全国Ⅰ卷 | recalled_version | [PDF](../archive/生物/2026/全国/新高考全国Ⅰ卷/2026_生物_新高考全国Ⅰ卷.pdf) |
| 3143 | 2026 | 历史 | 全国 | 新高考全国Ⅱ卷 | recalled_version | [PDF](../archive/历史/2026/全国/新高考全国Ⅱ卷/2026_历史_新高考全国Ⅱ卷.pdf) |
| 3144 | 2026 | 历史 | 全国 | 福建卷 | recalled_version | [PDF](../archive/历史/2026/全国/福建卷/2026_历史_福建卷.pdf) |
| 3157 | 2026 | 地理 | 全国 | 新高考全国Ⅱ卷 | recalled_version | [PDF](../archive/地理/2026/全国/新高考全国Ⅱ卷/2026_地理_新高考全国Ⅱ卷.pdf) |
| 3271 | 2023 | 历史 | 上海 | 上海卷 | recalled_version | [PDF](../archive/历史/2023/上海/上海卷/2023_历史_上海卷.pdf) |

## 4. 其他已知限制

- **OCR 文字**：数学公式、上下标、分式、化学式与有机结构式在 OCR 文本中常有错漏或顺序错乱；不要以 MD 作为公式依据，请以 PDF/DOCX 为准。
- **历史扫描卷的文本来源**：1952–2007 年 508 套数学/物理中，391 套有 PDF 文本层可直接提取，182 套纯扫描卷（含 1977 年各省卷等）由 RapidOCR 逐页识别；全部 3290 套均已生成文字版 MD/DOCX/PDF。早期扫描件印刷模糊、公式多，OCR 错漏率高于现代试卷。
- **不保留扫描原件**：为贯彻「全部文字版」要求，本仓库不存放上游扫描 PDF 或页面图片；如需核对原卷版式、插图与原始字体，请通过每条记录的 `source_url` 访问上游原件。
- **上游版本差异**：同一套全国卷在不同省份的扫描件清晰度/水印可能不同；本库按上游目录保留一份，不做多版本合并。
- **历史卷来源**：1952–2007 年数学、物理来自 deekur 项目，其中 1958 年安徽卷已标注来源存疑，1958 年一套数学卷地区不明；1977 年各省卷包含部分地市初试卷/预选卷，命名中已保留说明。
- **反馈**：发现错配、缺页、解析版误标为原卷等问题，请提交 GitHub Issue 并注明 `catalog/papers.csv` 中的 `seq` 或文件路径。

# 质量说明与质检标记

## 1. 三种格式的定位与保真度

| 格式 | 定位 | 保真度 | 使用建议 |
| --- | --- | --- | --- |
| `.pdf` | 可检索文本 PDF（部分附原卷页面影像） | 由文本 blocks 排版生成：A4 页面、宋体/黑体/楷体（子集嵌入）、页眉页脚与页码、标题/分隔线/表格；文字可选可搜；2008–2026 年部分基础卷在对应页末内嵌上游原卷 PDF 渲染的灰度页面影像（JPEG），用于对照插图、公式与版式 | 打印、阅读、全文检索（首选） |
| `.docx` | 可编辑文本 DOCX（部分附原卷页面影像） | 与 PDF 同源的可编辑 Word：A4 页面、宋体/Times New Roman 正文、黑体标题、页眉页脚与 PAGE/NUMPAGES 域、表格；2008–2026 年部分基础卷在对应页末内嵌同源原卷页面影像，正文段落与文字仍可直接编辑 | 二次编辑、批注、教师组卷、复制粘贴 |
| `.md` | 可检索 Markdown（可链接原卷页面影像） | 与 PDF/DOCX 同源的 Markdown：YAML 元数据、`### 第 N 页` 分页标记、表格/小标题；2008–2026 来自上游 OCR/pypdf 文本，1952–2007 中 390 套为 PDF 文本层、182 套为 RapidOCR 文本；有页面影像处以 `assets/` 相对路径链接引用 | 全文检索、版本管理、AI/语料处理、快速浏览 |

> **文本为主、原卷影像为辅说明**：三种格式以同一份可检索文本 blocks 为主体。仓库不存放上游整份扫描 PDF；2008–2026 年 2477 套基础卷共 13483 页从上游原卷 PDF 渲染为灰度 JPEG（2021–2026 年为 100 dpi/品质 60，2008–2020 年为 90 dpi/品质 55；`assets/`，约 789.4 MB），置于对应页末用于对照原卷插图、地图、实验装置图、化学结构式与版式。其余记录仍为纯文字重排，公式/上下标/图形题 OCR 文本可能有错漏，完整原卷请核对 `source_url`。原卷影像可能保留上游水印（见 `watermarked_source` 标记）。

## 2. 自动质检标记汇总

质检规则基于上游 OCR Markdown 首页文本与历史文件名启发式判断，仅为复核提示，**不是定论**。完整清单见 [`catalog/quality_report.csv`](../catalog/quality_report.csv)。

| 标记 | 含义 | 涉及试卷数 |
| --- | --- | ---: |
| `watermarked_source` | 上游扫描原卷/OCR 首页出现学科网、雪山学社、微信公众号等第三方水印；本仓库文本版已尽力清理 OCR 水印行，原卷水印请核对 source_url | 409 |
| `analysis_version` | 首页含「参考答案与试题解析 / 答案与解析」等，疑似解析版而非空白原卷 | 8 |
| `recalled_version` | 首页标题/说明含「回忆（版）」，为考生回忆整理而非官方原卷 | 7 |
| `title_year_mismatch` | 首页标题明确写出的年份与目录年份不一致（如 2019 年目录下文件实为 2016 年卷） | 0 |
| `source_uncertain` | 历史文件名标注「来源网络，不确定真实性」（如 1958 安徽数学） | 1 |
| `region_unknown` | 历史文件名标注「不明」（如 1958 数学一套地区不明） | 1 |
| `choice_section_note` | 历史文件名含选做/文理选做说明 | 1 |

**本轮补充试卷标记**（共 223 套，逐卷见 [`catalog/supplements.csv`](../catalog/supplements.csv)）：`supplement` 223 套；`qingshuo_curated` 44 套；`muque_verified_full` 23 套；`supplement_partial_or_unverified_source` 9 套；`pre2008_geo_partial_source` 4 套；`deekur_physics_textlayer` 16 套；`jillax_catalog` 27 套；`jillax_image_ocr_source` 11 套；`gaokzx_catalog` 46 套；`gaokzx_image_ocr_source` 46 套；`renrendoc_catalog` 29 套；`renrendoc_text_source` 30 套；`scsqw_catalog` 1 套；`scsqw_text_source` 1 套；`gztcc_catalog` 19 套；`gztcc_text_source` 18 套；`gztcc_image_ocr_source` 8 套；`zujuan_catalog` 1 套；`zujuan_text_source` 1 套；`sohu_catalog` 1 套；`sohu_text_source` 1 套；`zxxk_catalog` 2 套；`zxxk_text_source` 10 套；`supplement_partial_source` 45 套；`replaced_source_qingshuo` 2 套；`source_verified_clean` 2 套；`replaced_source_structured_math` 6 套；`source_structured_latex` 6 套；`replaced_source_zxxk` 8 套；`replaced_source_gztcc` 7 套；`replaced_source_jiaoxi` 1 套；`jiaoxi_text_source` 1 套；`replaced_source_renrendoc` 1 套；`jinchutou_catalog` 1 套；`jinchutou_text_source` 1 套；`mapped_common_paper` 10 套。

## 3. 需要重点复核的试卷（非水印、非补充来源类标记）

| 序号 | 年份 | 科目 | 地区 | 卷种 | 标记 | 文件 |
| ---: | ---: | --- | --- | --- | --- | --- |
| 14 | 1958 | 数学 | 全国 | 全国卷 | region_unknown | [PDF](../archive/数学/1958/全国/全国卷/1958_数学_全国卷.pdf) |
| 19 | 1958 | 数学 | 安徽 | 安徽卷 | source_uncertain | [PDF](../archive/数学/1958/安徽/安徽卷/1958_数学_安徽卷.pdf) |
| 128 | 1978 | 数学 | 全国 | 全国卷 | choice_section_note | [PDF](../archive/数学/1978/全国/全国卷/1978_数学_全国卷.pdf) |
| 516 | 2008 | 语文 | 山东 | 山东卷 | analysis_version | [PDF](../archive/语文/2008/山东/山东卷/2008_语文_山东卷.pdf) |
| 900 | 2010 | 语文 | 四川 | 四川卷 | analysis_version | [PDF](../archive/语文/2010/四川/四川卷/2010_语文_四川卷.pdf) |
| 993 | 2010 | 化学 | 山东 | 山东理综 | analysis_version | [PDF](../archive/化学/2010/山东/山东理综/2010_化学_山东理综.pdf) |
| 1063 | 2010 | 历史 | 天津 | 天津文综 | analysis_version | [PDF](../archive/历史/2010/天津/天津文综/2010_历史_天津文综.pdf) |
| 1065 | 2010 | 历史 | 广东 | 广东文综 | analysis_version | [PDF](../archive/历史/2010/广东/广东文综/2010_历史_广东文综.pdf) |
| 1214 | 2011 | 化学 | 山东 | 山东理综 | analysis_version | [PDF](../archive/化学/2011/山东/山东理综/2011_化学_山东理综.pdf) |
| 1750 | 2014 | 语文 | 广西 | 广西卷 | analysis_version | [PDF](../archive/语文/2014/广西/广西卷/2014_语文_广西卷.pdf) |
| 2070 | 2016 | 生物 | 四川 | 四川理综 | analysis_version | [PDF](../archive/生物/2016/四川/四川理综/2016_生物_四川理综.pdf) |
| 2842 | 2024 | 化学 | 上海 | 上海卷 | recalled_version | [PDF](../archive/化学/2024/上海/上海卷/2024_化学_上海卷.pdf) |
| 2914 | 2024 | 地理 | 上海 | 上海卷 | recalled_version | [PDF](../archive/地理/2024/上海/上海卷/2024_地理_上海卷.pdf) |
| 2971 | 2025 | 化学 | 上海 | 上海卷 | recalled_version | [PDF](../archive/化学/2025/上海/上海卷/2025_化学_上海卷.pdf) |
| 3048 | 2025 | 地理 | 上海 | 上海卷 | recalled_version | [PDF](../archive/地理/2025/上海/上海卷/2025_地理_上海卷.pdf) |
| 3386 | 2026 | 生物 | 上海 | 上海卷 | recalled_version | [PDF](../archive/生物/2026/上海/上海卷/2026_生物_上海卷.pdf) |
| 3387 | 2026 | 政治 | 贵州 | 贵州卷 | recalled_version | [PDF](../archive/政治/2026/贵州/贵州卷/2026_政治_贵州卷.pdf) |
| 3388 | 2026 | 地理 | 贵州 | 贵州卷 | recalled_version | [PDF](../archive/地理/2026/贵州/贵州卷/2026_地理_贵州卷.pdf) |

## 4. 其他已知限制

- **OCR 文字**：数学公式、上下标、分式、化学式与有机结构式在 OCR 文本中常有错漏或顺序错乱；不要以 MD 作为公式依据，请以 PDF/DOCX 为准。
- **历史扫描卷的文本来源**：1952–2007 年 508 套数学/物理中，390 套有 PDF 文本层可直接提取，182 套纯扫描卷（含 1977 年各省卷等）由 RapidOCR 逐页识别；全部 3391 套均已生成文字版 MD/DOCX/PDF。早期扫描件印刷模糊、公式多，OCR 错漏率高于现代试卷。
- **原卷页面影像范围**：仓库不存放上游整份扫描 PDF；目前仅对 2008–2026 年 biabwish 基础卷中未被替换/映射的 2477 套、13483 页按页渲染灰度 JPEG（`archive/.../assets/`，约 789.4 MB），置于对应页末，用于对照插图、公式与版式。补充卷、被替换文本卷与映射复用卷尚未批量附页面影像，仍为纯文字重排；如需核对原卷版式、插图与原始字体，可通过每条记录的 `source_url` 访问上游原件。页面影像可能保留上游水印，已在 `watermarked_source` 标记中提示。
- **上游版本差异**：同一套全国卷在不同省份的扫描件清晰度/水印可能不同；本库按上游目录保留一份，不做多版本合并。
- **历史卷来源**：1952–2007 年数学、物理来自 deekur 项目，其中 1958 年安徽卷已标注来源存疑，1958 年一套数学卷地区不明；1977 年各省卷包含部分地市初试卷/预选卷，命名中已保留说明。
- **反馈**：发现错配、缺页、解析版误标为原卷等问题，请提交 GitHub Issue 并注明 `catalog/papers.csv` 中的 `seq` 或文件路径。

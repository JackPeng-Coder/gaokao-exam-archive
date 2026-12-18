# 质量说明与质检标记

## 1. 三种格式的定位与保真度

| 格式 | 定位 | 保真度 | 使用建议 |
| --- | --- | --- | --- |
| `.pdf` | 可检索文本 PDF（部分附原卷页面影像） | 由文本 blocks 排版生成：A4 页面、宋体/黑体/楷体（子集嵌入）、页眉页脚与页码、标题/分隔线/表格；文字可选可搜；2008–2026 年部分基础卷在对应页末内嵌上游原卷 PDF 渲染的灰度页面影像（JPEG），用于对照插图、公式与版式 | 打印、阅读、全文检索（首选） |
| `.docx` | 可编辑文本 DOCX（部分附原卷页面影像） | 与 PDF 同源的可编辑 Word：A4 页面、宋体/Times New Roman 正文、黑体标题、页眉页脚与 PAGE/NUMPAGES 域、表格；2008–2026 年部分基础卷在对应页末内嵌同源原卷页面影像，正文段落与文字仍可直接编辑 | 二次编辑、批注、教师组卷、复制粘贴 |
| `.md` | 可检索 Markdown（可链接原卷页面影像） | 与 PDF/DOCX 同源的 Markdown：YAML 元数据、`### 第 N 页` 分页标记、表格/小标题；2008–2026 来自上游 OCR/pypdf 文本，1952–2007 中 390 套为 PDF 文本层、182 套为 RapidOCR 文本；有页面影像处以 `assets/` 相对路径链接引用 | 全文检索、版本管理、AI/语料处理、快速浏览 |

> **文本为主、原卷影像为辅说明**：三种格式以同一份可检索文本 blocks 为主体。仓库不存放上游整份扫描 PDF；2008–2026 年 2,477 套 biabwish 基础卷（13,483 页）、YLXDXX/web.crsnet.cn 学生版/重排对照物理 148 套（875 页：30 套现代学生版 194 页 + 118 套 1952–2007 历史物理学生版重排对照 681 页）、deekur/gaokaomath 历史数学源 PDF 页面影像 351 套（1,048 页）、deekur/gaokaophysics 历史物理源 PDF 页面影像 40 套（236 页）、MuqueX/gaokao-geography 地理源 PDF 页面影像 12 套（90 页）、第十六轮 biabwish 无影像记录原卷 PDF 158 套（1,804 页）、qingshuo 数学源 PDF 35 套（73 页）、第十七轮 Jillax 历史记录 13 套（144 页）及第十八轮 gaokzx.com 整页图版 45 套（552 页）共 **3,279 套 / 18,305 页**从原卷/学生版/源 PDF/公开图版/文章页图版渲染为灰度 JPEG（现代卷与源 PDF 100 dpi/品质 60，2008–2020 基础卷 90 dpi/品质 55；`assets/`，约 1,156.3 MB），置于对应页末或文末用于对照插图、地图、实验装置图、化学结构式与版式（历史物理 118 套为学生版重排版对照影像，非原扫描页，原 OCR 文本保留；历史数学 351 套为 deekur/gaokaomath 同源 PDF 页面影像（部分含参考解答页），历史物理 40 套为 deekur/gaokaophysics 同源 PDF 页面影像，地理 12 套为 MuqueX/gaokao-geography 源 PDF 页面影像，第十六轮 158 套 biabwish 与 35 套 qingshuo 均为源 PDF 页面影像，第十七轮 13 套为 Jillax 历史源 PDF/公开图版页面影像，第十八轮 45 套为 gaokzx 文章页整页图版）。其余 **112 条**记录仍为纯文字重排，公式/上下标/图形题 OCR 文本可能有错漏，完整原卷请核对 `source_url`。原卷影像可能保留上游水印（见 `watermarked_source` 标记）。

## 2. 质检标记汇总（含 2026-12-18 独立复核补标与水印清理）

质检规则结合上游 OCR Markdown 首页文本、历史文件名与独立语料审查（`docs/AUDIT.md`），仅为复核提示，**不是定论**。完整清单见 [`catalog/quality_report.csv`](../catalog/quality_report.csv)。

| 标记 | 含义 | 涉及记录数 |
| --- | --- | ---: |
| `watermarked_source` | 上游扫描原卷/OCR 首页或页面影像含学科网、雪山学社、微信公众号等第三方水印（原卷影像本身可能仍带水印，请核对 `source_url`） | 409 |
| `ocr_watermark_residue` | 正文文本中残留 OCR 水印片段（如 `[来源:学科网ZXXK]`、`雪山学社`、`公众号·晚风2025`、`微信搜《高三答案公众号》` 等）；2026-12-18 第二轮已清理原 363 条并重建 MD/DOCX/PDF，当前 0 条（明细见 [`catalog/watermark_cleanup_report.csv`](../catalog/watermark_cleanup_report.csv)） | 0 |
| `analysis_version` | 含「参考答案与试题解析 / 答案与解析 / 解析版 / 详细解析」等答案与解析，为解析版或含答案卷而非空白原卷；2026-12-18 复核补标 17 条补充/替换来源 | 24 |
| `recalled_version` | 标题/说明含「回忆（版）」或基于考生回忆整理，为回忆版而非完整官方原卷；2026-12-18 复核补标 2023 上海地理、2026 上海地理、2026 上海数学 3 条 | 10 |
| `title_year_mismatch` | 首页标题明确写出的年份与目录年份不一致（当前为 0） | 0 |
| `source_uncertain` | 历史文件名标注「来源网络，不确定真实性」（如 1958 安徽数学） | 1 |
| `region_unknown` | 历史文件名标注「不明」（如 1958 数学一套地区不明） | 1 |
| `choice_section_note` | 历史文件名含选做/文理选做说明 | 1 |

**本轮补充试卷标记**（共 223 套，逐卷见 [`catalog/supplements.csv`](../catalog/supplements.csv)）：`supplement` 223 套；`qingshuo_curated` 44 套；`muque_verified_full` 23 套；`supplement_partial_or_unverified_source` 9 套；`pre2008_geo_partial_source` 4 套；`deekur_physics_textlayer` 16 套；`jillax_catalog` 27 套；`jillax_image_ocr_source` 11 套；`gaokzx_catalog` 46 套；`gaokzx_image_ocr_source` 46 套；`renrendoc_catalog` 29 套；`renrendoc_text_source` 30 套；`scsqw_catalog` 1 套；`scsqw_text_source` 1 套；`gztcc_catalog` 19 套；`gztcc_text_source` 18 套；`gztcc_image_ocr_source` 8 套；`zujuan_catalog` 1 套；`zujuan_text_source` 1 套；`sohu_catalog` 1 套；`sohu_text_source` 1 套；`zxxk_catalog` 2 套；`zxxk_text_source` 10 套；`supplement_partial_source` 45 套；`replaced_source_qingshuo` 2 套；`source_verified_clean` 2 套；`replaced_source_structured_math` 6 套；`source_structured_latex` 6 套；`replaced_source_zxxk` 8 套；`replaced_source_gztcc` 7 套；`replaced_source_jiaoxi` 1 套；`jiaoxi_text_source` 1 套；`replaced_source_renrendoc` 1 套；`jinchutou_catalog` 1 套；`jinchutou_text_source` 1 套；`mapped_common_paper` 10 套。

## 3. 需要重点复核的试卷（解析版/含解析、回忆版、历史来源存疑；不含纯水印与补充来源类标记）

共 37 条（按序号排序）。其中 `analysis_version` 24 条、`recalled_version` 10 条、历史来源/选做标记 3 条。

| 序号 | 年份 | 科目 | 地区 | 卷种 | 标记 | 文件 |
| ---: | ---: | --- | --- | --- | --- | --- |
| 14 | 1958 | 数学 | 全国 | 全国卷 | region_unknown | [PDF](../archive/数学/1958/全国/全国卷/1958_数学_全国卷.pdf) |
| 19 | 1958 | 数学 | 安徽 | 安徽卷 | source_uncertain | [PDF](../archive/数学/1958/安徽/安徽卷/1958_数学_安徽卷.pdf) |
| 128 | 1978 | 数学 | 全国 | 全国卷 | choice_section_note | [PDF](../archive/数学/1978/全国/全国卷/1978_数学_全国卷.pdf) |
| 516 | 2008 | 语文 | 山东 | 山东卷 | analysis_version | [PDF](../archive/语文/2008/山东/山东卷/2008_语文_山东卷.pdf) |
| 900 | 2010 | 语文 | 四川 | 四川卷 | analysis_version | [PDF](../archive/语文/2010/四川/四川卷/2010_语文_四川卷.pdf) |
| 993 | 2010 | 化学 | 山东 | 山东理综 | analysis_version | [PDF](../archive/化学/2010/山东/山东理综/2010_化学_山东理综.pdf) |
| 1037 | 2010 | 政治 | 广东 | 广东文综 | analysis_version | [PDF](../archive/政治/2010/广东/广东文综/2010_政治_广东文综.pdf) |
| 1063 | 2010 | 历史 | 天津 | 天津文综 | analysis_version | [PDF](../archive/历史/2010/天津/天津文综/2010_历史_天津文综.pdf) |
| 1065 | 2010 | 历史 | 广东 | 广东文综 | analysis_version | [PDF](../archive/历史/2010/广东/广东文综/2010_历史_广东文综.pdf) |
| 1192 | 2011 | 物理 | 浙江 | 浙江理综 | analysis_version | [PDF](../archive/物理/2011/浙江/浙江理综/2011_物理_浙江理综.pdf) |
| 1214 | 2011 | 化学 | 山东 | 山东理综 | analysis_version | [PDF](../archive/化学/2011/山东/山东理综/2011_化学_山东理综.pdf) |
| 1265 | 2011 | 政治 | 广东 | 广东文综 | analysis_version | [PDF](../archive/政治/2011/广东/广东文综/2011_政治_广东文综.pdf) |
| 1374 | 2012 | 数学 | 江西 | 江西卷 | analysis_version | [PDF](../archive/数学/2012/江西/江西卷/2012_数学_江西卷.pdf) |
| 1750 | 2014 | 语文 | 广西 | 广西卷 | analysis_version | [PDF](../archive/语文/2014/广西/广西卷/2014_语文_广西卷.pdf) |
| 2070 | 2016 | 生物 | 四川 | 四川理综 | analysis_version | [PDF](../archive/生物/2016/四川/四川理综/2016_生物_四川理综.pdf) |
| 2842 | 2024 | 化学 | 上海 | 上海卷 | recalled_version | [PDF](../archive/化学/2024/上海/上海卷/2024_化学_上海卷.pdf) |
| 2914 | 2024 | 地理 | 上海 | 上海卷 | recalled_version | [PDF](../archive/地理/2024/上海/上海卷/2024_地理_上海卷.pdf) |
| 2971 | 2025 | 化学 | 上海 | 上海卷 | recalled_version | [PDF](../archive/化学/2025/上海/上海卷/2025_化学_上海卷.pdf) |
| 2974 | 2025 | 化学 | 北京 | 北京卷 | analysis_version | [PDF](../archive/化学/2025/北京/北京卷/2025_化学_北京卷.pdf) |
| 2985 | 2025 | 化学 | 浙江 | 浙江卷 | analysis_version | [PDF](../archive/化学/2025/浙江/浙江卷/2025_化学_浙江卷.pdf) |
| 3048 | 2025 | 地理 | 上海 | 上海卷 | recalled_version | [PDF](../archive/地理/2025/上海/上海卷/2025_地理_上海卷.pdf) |
| 3100 | 2026 | 化学 | 江苏 | 江苏卷 | analysis_version | [PDF](../archive/化学/2026/江苏/江苏卷/2026_化学_江苏卷.pdf) |
| 3103 | 2026 | 化学 | 浙江 | 浙江卷 | analysis_version | [PDF](../archive/化学/2026/浙江/浙江卷/2026_化学_浙江卷.pdf) |
| 3111 | 2026 | 生物 | 全国 | 新高考全国Ⅰ卷 | analysis_version | [PDF](../archive/生物/2026/全国/新高考全国Ⅰ卷/2026_生物_新高考全国Ⅰ卷.pdf) |
| 3143 | 2026 | 历史 | 全国 | 新高考全国Ⅱ卷 | analysis_version | [PDF](../archive/历史/2026/全国/新高考全国Ⅱ卷/2026_历史_新高考全国Ⅱ卷.pdf) |
| 3144 | 2026 | 历史 | 全国 | 福建卷 | analysis_version | [PDF](../archive/历史/2026/全国/福建卷/2026_历史_福建卷.pdf) |
| 3157 | 2026 | 地理 | 全国 | 新高考全国Ⅱ卷 | analysis_version | [PDF](../archive/地理/2026/全国/新高考全国Ⅱ卷/2026_地理_新高考全国Ⅱ卷.pdf) |
| 3177 | 2023 | 地理 | 上海 | 上海卷 | recalled_version | [PDF](../archive/地理/2023/上海/上海卷/2023_地理_上海卷.pdf) |
| 3191 | 2026 | 地理 | 上海 | 上海卷 | recalled_version | [PDF](../archive/地理/2026/上海/上海卷/2026_地理_上海卷.pdf) |
| 3246 | 2026 | 数学 | 上海 | 上海卷 | recalled_version | [PDF](../archive/数学/2026/上海/上海卷/2026_数学_上海卷.pdf) |
| 3371 | 2025 | 英语 | 上海 | 上海卷 | analysis_version | [PDF](../archive/英语/2025/上海/上海卷/2025_英语_上海卷.pdf) |
| 3373 | 2025 | 化学 | 广西 | 广西卷 | analysis_version | [PDF](../archive/化学/2025/广西/广西卷/2025_化学_广西卷.pdf) |
| 3386 | 2026 | 生物 | 上海 | 上海卷 | recalled_version | [PDF](../archive/生物/2026/上海/上海卷/2026_生物_上海卷.pdf) |
| 3387 | 2026 | 政治 | 贵州 | 贵州卷 | recalled_version | [PDF](../archive/政治/2026/贵州/贵州卷/2026_政治_贵州卷.pdf) |
| 3388 | 2026 | 地理 | 贵州 | 贵州卷 | recalled_version | [PDF](../archive/地理/2026/贵州/贵州卷/2026_地理_贵州卷.pdf) |
| 3391 | 2024 | 英语 | 上海 | 上海卷 | analysis_version | [PDF](../archive/英语/2024/上海/上海卷/2024_英语_上海卷.pdf) |
| 3392 | 2023 | 生物 | 上海 | 上海卷 | analysis_version | [PDF](../archive/生物/2023/上海/上海卷/2023_生物_上海卷.pdf) |

## 4. 其他已知限制与独立审查补充

- **OCR 文字**：数学公式、上下标、分式、化学式与有机结构式在 OCR 文本中常有错漏或顺序错乱（含 `□` 等替换符）；不要以 MD 作为公式依据，请对照 PDF/DOCX 所附原卷页面影像或 `source_url`。
- **文本水印清理（第二轮已完成）**：独立审查曾在 363 条记录正文中发现可识别的 OCR 水印片段（145 条同时有 `watermarked_source`，218 条为补标；354 条附页面影像、9 条为纯文本，正文共约 1.64 万字符）。2026-12-18 第二轮已对全部 363 条清理正文水印，并重建其 MD、DOCX、PDF（363 套 × 3 格式 = 1,089 个产物），同步更新 SHA-256、字符数与体积；`ocr_watermark_residue` 当前为 0（逐卷清理前后哈希见 [`catalog/watermark_cleanup_report.csv`](../catalog/watermark_cleanup_report.csv)）。`watermarked_source` 409 条仍保留，因为页面影像本身可能仍带水印，无法通过文本清洗去除。
- **共用卷重复副本与计数口径**：3,391 条目录记录按规范化正文指纹去重后为 2,735 份不同文本（2008–2026 年 2,879 条记录 → 2,227 份不同文本；1952–2007 年 512 条均互异）。其余 656 条为 120 组正文完全相同的跨省/共用卷副本（如 2012 年多省共用全国卷、2024 年辽宁卷/内蒙古卷等由上游按省份分别保存，2023–2026 年亦有 41 组），为保持与上游省级目录及覆盖矩阵一一对应而原样保留；逐组见 [`catalog/shared_text_groups.csv`](../catalog/shared_text_groups.csv)。因此 README 中「实收/独立试卷」一律按目录记录数计，不代表内容互异的试卷数。
- **补充卷页码标记**：32 条补充/结构化文本记录全文只有一个 `### 第 1 页` 标记（未按原卷页数分页），其 `original_pages` 仍保留上游原卷页数；这是预览文本/结构化转录的限制，不影响正文可检索性。
- **历史扫描卷的文本来源**：1952–2007 年 508 条中，326 条有 PDF 文本层（`pymupdf` / `pymupdf-textlayer`），182 条纯扫描卷（含 1977 年各省卷等）由 RapidOCR 逐页识别；全部 3,391 条均已生成文字版 MD/DOCX/PDF。早期扫描件印刷模糊、公式多，OCR 错漏率高于现代试卷。
- **2023 上海物理升级（2026-12-18 第三轮）**：`seq 2682` 由高考直通车解析版（`analysis_version`）替换为 [YLXDXX/gaokao-physics-archive](https://github.com/YLXDXX/gaokao-physics-archive) 的 LaTeX 学生版（空白卷，无参考答案）；正文取自 web.crsnet.cn 学生版 PDF 的 LaTeX 排版文本层（非 OCR，6 页），并将 6 页学生版 PDF 渲染为灰度页面影像附于对应页末（`assets/2023_物理_上海卷_p01..p06.jpg`，约 0.37 MB）。`analysis_version` 25 → **24**，含原卷页面影像的目录记录 2,477 → **2,478**、页面影像 13,483 → **13,489** 页（约 789.7 MB），原卷示意图与矢量公式可通过页末影像对照。
- **物理补充卷页面影像补全（2026-12-18 第四轮）**：依据 [web.crsnet.cn](https://web.crsnet.cn)（YLXDXX/gaokao-physics-archive 配套学生版 PDF 阅览站）为 29 条无影像物理记录补入 188 页学生版页面影像（2008–2011 全国Ⅰ/宁夏/重庆/安徽/福建/浙江理综物理，2024–2026 天津/福建/重庆/贵州/浙江/北京/上海/海南/广西/全国理综及 2025 福建物理；合计约 13.4 MB），逐条重建 MD/DOCX/PDF 并复核 0 错误；明细见 [`catalog/crs_page_image_additions.csv`](../catalog/crs_page_image_additions.csv)。含原卷页面影像记录 2,478 → **2,507 条**、页面影像 13,489 → **13,677 页**、体积 789.7 → **803.2 MB**；无页面影像记录降至 **884 条**。
- **历史物理卷学生版重排对照影像补全（2026-12-18 第五轮）**：依据 [web.crsnet.cn](https://web.crsnet.cn) / YLXDXX 学生版 PDF（1952–2007，去重 116 份）为 118 条历史物理记录补入 681 页学生版重排版对照影像（100 dpi 灰度 JPEG，约 46.8 MB；其中 seq 326/328 共用 2003 全国、seq 371/372 共用 2004 广东广西学生版 PDF）；保留原 OCR 文本与原卷页数（`pages` 仍为原卷页数），仅追加文末对照影像并重建三格式，`05_verify.check_one` 逐条复核 0 错误。明细见 [`catalog/crs_history_page_image_additions.csv`](../catalog/crs_history_page_image_additions.csv)。含页面影像记录 2,507 → **2,625 条**、页面影像 13,677 → **14,358 页**、影像体积 803.2 → **850.0 MB**；无影像记录 884 → **766 条**（物理仅剩 40 条：1977 年 30 条无学生版 PDF，另 9 条历史变体 + 2009 全国新课标 1 条）。
- **历史数学卷源 PDF 页面影像补全（2026-12-18 第六轮）**：从 [deekur/gaokaomath](https://github.com/deekur/gaokaomath) main 树中匹配 351 套历史数学源 PDF，先对文件大小 ≤500 KB 的 84 套逐页渲染 100 dpi 灰度 JPEG（品质 60）；本轮成功下载并补入 **73 套 / 321 页**（约 19.3 MB；其余 11 套因网络限速未完成下载，另有 267 套 >500 KB 待后续分批处理），保留原文本层/OCR 文本与原卷页数，逐条重建 73/73 `check_one` 0 错误。明细见 [`catalog/deekur_math_page_image_additions.csv`](../catalog/deekur_math_page_image_additions.csv)。含页面影像记录 2,625 → **2,698 条**、页面影像 14,358 → **14,679 页**、影像体积 850.0 → **869.3 MB**；无影像记录 766 → **693 条**（物理 40、数学 278、地理 4、补充/替换等 371）。
- **历史数学卷源 PDF 页面影像补全第二批（2026-12-18 第七轮）**：补全上一轮因外网限速未下完的剩余 11 套 ≤500 KB 小档源 PDF，并通过 GitHub Contents API 新增下载 40 套 500–525 KB 档源 PDF（本批共 **51 套 / 98 页**，源 PDF 共 24.74 MB，渲染 100 dpi 灰度 JPEG 约 8.6 MB）；保留原文本与原卷页数，逐条重建 51/51 `check_one` 0 错误。明细见 [`catalog/deekur_math_page_image_additions_r7.csv`](../catalog/deekur_math_page_image_additions_r7.csv)。含页面影像记录 2,698 → **2,749 条**、页面影像 14,679 → **14,777 页**、影像体积 869.3 → **877.9 MB**；无影像记录 693 → **642 条**（物理 40、数学 227、地理 4、补充/替换等 371）。
- **历史数学卷源 PDF 页面影像补全第三批（2026-12-18 第八轮）**：通过 git 稀疏检出（`git clone --filter=blob:none --no-checkout --depth 1` + `sparse-checkout set` 120 个路径 + `checkout HEAD -- .`）一次拉取 120 套 525–542 KB 档源 PDF（源文件 64.73 MB、227 页），逐页渲染 100 dpi 灰度 JPEG（品质 60，约 21.8 MB）。保留原文本与原卷页数，逐条重建 120/120 `check_one` 0 错误。明细见 [`catalog/deekur_math_page_image_additions_r8.csv`](../catalog/deekur_math_page_image_additions_r8.csv)。含页面影像记录 2,749 → **2,869 条**、页面影像 14,777 → **15,004 页**、影像体积 877.9 → **899.6 MB**；无影像记录 642 → **522 条**（物理 40、数学 107、地理 4、补充/替换等 371）。
- **历史数学卷源 PDF 页面影像补全第四批（2026-12-18 第九轮）**：通过 git 稀疏检出（`sparse-checkout set --no-cone` 60 个路径 + `http.version=HTTP/1.1` `checkout HEAD -- .`）拉取 60 套 543–726 KB 档源 PDF（源文件 36.22 MB、122 页），逐页渲染 100 dpi 灰度 JPEG（品质 60，约 12.4 MB）。保留原文本与原卷页数，逐条重建 60/60 `check_one` 0 错误。明细见 [`catalog/deekur_math_page_image_additions_r9.csv`](../catalog/deekur_math_page_image_additions_r9.csv)。含页面影像记录 2,869 → **2,929 条**、页面影像 15,004 → **15,126 页**、影像体积 899.6 → **912.0 MB**；无影像记录 522 → **462 条**（物理 40、数学 47、地理 4、补充/替换等 371）。
- **历史数学卷源 PDF 页面影像补全第五批（2026-12-18 第十轮）**：git 整包拉取剩余大档时遇 `early EOF`，改用 GitHub Git Blobs API（`Accept: application/vnd.github.raw`，8 线程）逐文件取回 27 套 726 KB–4.00 MB 档源 PDF（源文件 62.28 MB、139 页；剩余 20 套约 94.8 MB 待后续），逐页渲染 100 dpi 灰度 JPEG（品质 60，约 8.2 MB）。保留原文本与原卷页数，逐条重建 27/27 `check_one` 0 错误；历史数学 331/351 已完成页面影像覆盖，剩余 20 套（数学 20 条）待后续。明细见 [`catalog/deekur_math_page_image_additions_r10.csv`](../catalog/deekur_math_page_image_additions_r10.csv)。含页面影像记录 2,929 → **2,956 条**、页面影像 15,126 → **15,265 页**、影像体积 912.0 → **920.2 MB**；无影像记录 462 → **435 条**（物理 40、数学 20、地理 4、补充/替换等 371）。
- **历史数学卷源 PDF 页面影像补全第六批（2026-12-18 第十一轮）**：通过 GitHub Git Blobs API（`Accept: application/vnd.github.raw`，8 线程）取回 13 套大档源 PDF（源文件 54.56 MB、97 页；剩余 7 套约 40.3 MB 待后续），逐页渲染 100 dpi 灰度 JPEG（品质 60，约 6.5 MB）。保留原文本与原卷页数，逐条重建 13/13 `check_one` 0 错误；历史数学 344/351 已完成页面影像覆盖，剩余 7 套（数学 7 条）待后续。明细见 [`catalog/deekur_math_page_image_additions_r11.csv`](../catalog/deekur_math_page_image_additions_r11.csv)。含页面影像记录 2,956 → **2,969 条**、页面影像 15,265 → **15,362 页**、影像体积 920.2 → **926.7 MB**；无影像记录 435 → **422 条**（物理 40、数学 7、地理 4、补充/替换等 371）。
- **历史数学卷源 PDF 页面影像补全第七批（2026-12-18 第十二轮）**：通过 GitHub Git Blobs API（`Accept: application/vnd.github.raw`，8 线程）取回 6 套 4.75–7.29 MB 档源 PDF（源文件 34.80 MB、37 页），逐页渲染 100 dpi 灰度 JPEG（品质 60，约 3.7 MB）。保留原文本与原卷页数，逐条重建 6/6 `check_one` 0 错误；历史数学 350/351 已完成页面影像覆盖，仅余 1 套 seq 94（约 5.46 MB）待后续。明细见 [`catalog/deekur_math_page_image_additions_r12.csv`](../catalog/deekur_math_page_image_additions_r12.csv)。含页面影像记录 2,969 → **2,975 条**、页面影像 15,362 → **15,399 页**、影像体积 926.7 → **930.3 MB**；无影像记录 422 → **416 条**（物理 40、数学 1、地理 4、补充/替换等 371）。
- **历史数学卷源 PDF 页面影像补全第八批（2026-12-18 第十三轮）**：seq 94（1977 陕西数学，5.46 MB）改用 **HTTP Range 分块下载**（256 KB × 21 块、8 并发，raw.githubusercontent.com）成功取回，渲染 100 dpi 灰度 JPEG（品质 60，344,230 字节 / 约 0.34 MB）；保留原文本与原卷页数，重建 1/1 `check_one` 0 错误；**历史数学 351/351 全部完成页面影像覆盖**。明细见 [`catalog/deekur_math_page_image_additions_r13.csv`](../catalog/deekur_math_page_image_additions_r13.csv)。含页面影像记录 2,975 → **2,976 条**、页面影像 15,399 → **15,406 页**、影像体积 930.3 → **930.7 MB**；无影像记录 416 → **415 条**（物理 40、数学已清零、地理 4、补充/替换等 371）。
- **历史物理卷源 PDF 页面影像补全（2026-12-18 第十四轮）**：通过 GitHub Git Blobs API（`Accept: application/vnd.github.raw`，8 线程）取回剩余 40 套 1952–2007/2009 历史物理源 PDF（1977 各省 30 套 + 历史变体 9 套 + 2009 全国新课标 1 套；源文件 58.32 MB、236 页），逐页渲染 100 dpi 灰度 JPEG（品质 60，约 12.8 MB）。保留原文本与原卷页数，逐条重建 40/40 `check_one` 0 错误；**物理 530/530 全部完成页面影像覆盖**。明细见 [`catalog/deekur_physics_page_image_additions_r14.csv`](../catalog/deekur_physics_page_image_additions_r14.csv)。含页面影像记录 2,976 → **3,016 条**、页面影像 15,406 → **15,642 页**、影像体积 930.7 → **943.4 MB**；无影像记录 415 → **375 条**（物理、数学已清零，剩余地理 4、补充/替换等 371）。
- **地理卷源 PDF 页面影像补全（2026-12-18 第十五轮）**：从 [MuqueX/gaokao-geography](https://github.com/MuqueX/gaokao-geography) 的 43 条无影像地理记录中选取 12 条有明确源 PDF 的记录，经 Git Blobs API（raw 媒体类型，8 线程）取回 12 份源 PDF（28.38 MB、90 页），逐页渲染 100 dpi 灰度 JPEG（品质 60，约 6.7 MB）；保留原文本与原卷页数，逐条重建 12/12 `check_one` 0 错误。明细见 [`catalog/muque_geo_page_image_additions_r15.csv`](../catalog/muque_geo_page_image_additions_r15.csv)。含页面影像记录 3,016 → **3,028 条**、页面影像 15,642 → **15,732 页**、影像体积 943.4 → **950.1 MB**；无影像记录 375 → **363 条**（英语 124、政治 54、历史 41、数学 41、地理 31、化学 30、生物 30、语文 12）。同时更正第十四轮“地理 4、其他 371”的分类笔误：实际为上述 375 条分布（地理 43、无物理/数学）。
- **biabwish 无影像卷与 qingshuo 数学源 PDF 页面影像补全（2026-12-18 第十六轮）**：针对库内 158 条来源为 biabwish/gaokao-papers-index 但此前无页面影像的记录（英语 117、政治 23、历史 9、生物 3、语文 3、地理 2、化学 1），从其 `source_path` 对应的上游原卷 PDF 取回 158 份源 PDF（44,362,909 字节、1,804 页，页数与目录 `pages` 全部一致；经 raw.githubusercontent.com 256 KB Range 分块下载与重试，脚本 `_fetch_biab_r16.py`），逐页渲染 100 dpi 灰度 JPEG（品质 60），生成 134,990,380 字节（约 135.0 MB）页面影像；针对 35 条 qingshuo/China-Gaokao-Papers-Collection 数学记录（2008–2013 补充卷），经 Git Blobs API（raw 媒体类型，8 线程）取回 35 份源 PDF（17,401,851 字节、73 页，页数全部一致），逐页渲染 100 dpi 灰度 JPEG（品质 60），生成 6,938,904 字节（约 6.9 MB）。共 **193 条 / 1,877 页 / 141,929,284 字节（约 141.9 MB）**；保留原文本与 `pages`/`original_pages`，文末追加“第十六轮补入…页面影像”说明及全部图片引用；逐条重建 MD/DOCX/PDF，193/193 `check_one` 0 错误。明细见 [`catalog/r16_page_image_additions.csv`](../catalog/r16_page_image_additions.csv)。含页面影像记录 3,028 → **3,221 条**、页面影像 15,732 → **17,609 页**、影像体积 950.1 → **1,092.1 MB**；无影像记录 363 → **170 条**（历史 32、政治 31、化学 29、地理 29、生物 27、语文 9、英语 7、数学 6）。同时明确：`06_audit_corpus.py` 与 `_finalize_round16.py` 计算文本指纹时剔除 `> 附：…轮补入…` 补图附录说明，故去重口径仍为 2,735 份不同文本 / 656 条副本 / 120 组。
- **Jillax 历史源 PDF 与公开图版页面影像补全（2026-12-18 第十七轮）**：针对无影像记录中来源为 [Jillax/gaokao-history-papers](https://github.com/Jillax/gaokao-history-papers) 的 27 条历史记录，选取其中 12 条有明确源 PDF 的记录（2024 河北/广西/福建/贵州/海南、2024 天津、2025 天津/福建/海南、2026 北京/河北/重庆）与 1 条“公开图版”HTML（2024 江西，内含 9 张 1080×1526 整页 PNG）。12 份源 PDF 经 GitHub Git Blobs API（raw 媒体类型，6 线程）取回，合计 47,168,945 字节（约 47.17 MB）、135 页，页数与目录 `pages` 全部一致；逐页渲染 100 dpi 灰度 JPEG（品质 60）。2024 江西 HTML 源文件 8,250,541 字节，9 张内嵌 RGBA PNG 合成白底后转灰度 JPEG（品质 60，保持 1080×1526），明细见 [`catalog/r17_page_image_additions.csv`](../catalog/r17_page_image_additions.csv)。共 **13 条 / 144 页 / 18,394,254 字节（约 18.4 MB）**，源文件合计 55,419,486 字节（约 55.42 MB）；保留原文本与 `pages`/`original_pages`，文末追加“第十七轮补入…页面影像”说明及全部图片引用；逐条重建 MD/DOCX/PDF，13/13 `check_one` 0 错误。含页面影像记录 3,221 → **3,234 条**、页面影像 17,609 → **17,753 页**、影像体积 1,092.1 → **1,110.5 MB**；无影像记录 170 → **157 条**（政治 31、化学 29、地理 29、生物 27、历史 19、语文 9、英语 7、数学 6）。
- **gaokzx.com 文章页整页图版补全（2026-12-18 第十八轮）**：库内 46 条 gaokzx.com 北京高考在线补充卷此前仅有 RapidOCR 文本、无页面影像。本轮抓取 46 篇文章 HTML（其中 45 篇正文图版数量与目录 `pages` 完全一致；2024 政治江西 seq 3337 文章仅 14 张图版而目录 15 页，暂不纳入），从正文内容图 URL 提取整页图版 552 张（源图多为 1654×2339/1820×2573 等灰度 JPEG；84 批不同尺寸均按长边不超过 1170 px 等比缩放，再以灰度 JPEG 品质 60 保存，合计 **45,869,038 字节 / 约 45.9 MB**；45 个文章页 HTML 合计 6,648,042 字节）。保留原文本与 `pages`/`original_pages`，文末追加“第十八轮补入…页面影像”说明与全部图片引用；逐条重建 MD/DOCX/PDF，45/45 `check_one` 0 错误。明细见 [`catalog/r18_page_image_additions.csv`](../catalog/r18_page_image_additions.csv)。含页面影像记录 3,234 → **3,279 条**、页面影像 17,753 → **18,305 页**、影像体积 1,110.5 → **1,156.3 MB**；无影像记录 157 → **112 条**（地理 29、历史 19、化学 15、政治 15、生物 14、语文 8、数学 6、英语 6）。
- **原卷页面影像范围**：仓库不存放上游整份扫描 PDF；目前对 2008–2026 年 biabwish 基础卷中未被替换/映射的 2,477 条、第十六轮 158 条 biabwish 无影像记录原卷、YLXDXX/web.crsnet.cn 学生版/重排对照物理 148 条、deekur/gaokaomath 历史数学 351 条、deekur/gaokaophysics 历史物理 40 条、MuqueX/gaokao-geography 地理 12 条、qingshuo 数学源 PDF 35 条、第十七轮 Jillax 历史 13 条及第十八轮 gaokzx 整页图版 45 条，共 **3,279 条、18,305 页**按页渲染灰度 JPEG（`archive/.../assets/`，约 1,156.3 MB），置于对应页末或文末，用于对照插图、公式与版式。补充卷、被替换文本卷与映射复用卷尚未批量附页面影像，仍有 **112 条**记录为纯文字重排；如需核对原卷版式、插图与原始字体，可通过每条记录的 `source_url` 访问上游原件。页面影像可能保留上游水印，已在 `watermarked_source` 标记中提示。
- **上游版本与影像差异**：同一套全国卷在不同省份的扫描件清晰度/水印可能不同；本库按上游目录保留各省副本，不做多版本合并。公式与题目文字由 OCR/文本层产生，错漏可能同时存在于 MD/DOCX/PDF。
- **历史卷来源**：1952–2007 年数学、物理来自 deekur 项目，其中 1958 年安徽卷已标注来源存疑，1958 年一套数学卷地区不明；1977 年各省卷包含部分地市初试卷/预选卷，命名中已保留说明。
- **反馈**：发现错配、缺页、解析版误标为原卷等问题，请提交 GitHub Issue 并注明 `catalog/papers.csv` 中的 `seq` 或文件路径。

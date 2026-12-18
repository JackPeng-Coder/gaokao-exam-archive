# 数据来源与整理方法 · Sources & Provenance

本档案库不是官方发布渠道，而是对多个公开开源整理项目的**再归档**：从公开 OCR 文本、PDF 文本层与扫描件 OCR 中提取试题文字，重新分类并统一排版为 **Markdown / DOCX / PDF 三种格式**；2008–2026 年部分 biabwish 基础卷另从上游原卷 PDF 渲染页面灰度影像（`assets/`，2,477 套 / 13,483 页），加上 YLXDXX/web.crsnet.cn 学生版物理 30 套 / 194 页、1952–2007 历史物理学生版重排对照 118 套 / 681 页及 deekur/gaokaomath 历史数学源 PDF 页面影像 73 套 / 321 页，共 **2,698 套 / 14,679 页 / 约 869.3 MB**，置于对应页末或文末用于对照插图与版式。每份试卷在 `catalog/papers.csv` 中都记录了 `source_repo`、`source_path`、`source_url`，Markdown 文件头部 YAML 也保留来源链接，可逐卷回溯。

## 1. 直接数据来源（文本提取来源，仓库不分发原始扫描件）

| 来源项目 | 版本 / 提交 | 贡献范围 | 数量 | 说明 |
| --- | --- | --- | ---: | --- |
| [biabwish/gaokao-papers-index](https://github.com/biabwish/gaokao-papers-index) | `6246d6d` (2026-09-22) | **2008–2026 年，九科**（语文、数学、英语、物理、化学、生物、政治、历史、地理），全国卷与 31 个省级地区卷 | 2,662 套（实收 2,660） | 使用其 OCR / 文本提取 Markdown（上游由 `pypdf`、`RapidOCR` 等生成）与覆盖矩阵元数据；其中 2 套误标重复语文文件已移除；不复制其整份 PDF/MP3 原件。2008–2026 年 2,477 套未被替换/映射的基础卷另从其原卷 PDF 渲染 13,483 页灰度页面影像（`assets/`，详见第 3 节）。 |
| [deekur/gaokaomath](https://github.com/deekur/gaokaomath) | `579ca9a` | **1952–2007 年数学**（含 1958 分省卷、1977 各省卷、2000–2007 春季高考等） | 351 套 | 仅取 2007 年及以前；优先使用 PDF 内嵌文本层，纯扫描卷用 RapidOCR 识别。2026-12-18 第六轮为其中 73 套（≤500 KB 源 PDF 档）补入 321 页源 PDF 渲染灰度页面影像（约 19.3 MB），明细见 `catalog/deekur_math_page_image_additions.csv`。 |
| [deekur/gaokaophysics](https://github.com/deekur/gaokaophysics) | `5f5a32a` | **1952–2007 年物理**（含 1958 分省卷、1977 各省卷、春季高考理综物理部分等） | 157 套 | 仅取 2007 年及以前；同上。 |
| [qingshuo/China-Gaokao-Papers-Collection](https://github.com/qingshuo/China-Gaokao-Papers-Collection) | 2026-12 抓取 | **本轮补全**：2008–2011 数学文理、2024–2026 数学/物理缺卷 | 44 套 | 填补 27 个缺口格（数学 18、物理 9）；从 PDF 文本层提取。 |
| [MuqueX/gaokao-geography](https://github.com/MuqueX/gaokao-geography) | 2026-12 抓取 | **本轮补全**：地理（2006–2007 四川/重庆文综地理；2008–2011 重庆；2022–2026 多地缺卷） | 36 套 | 填补 31 个缺口格 + 4 套 2006–2007 地理；结构化 YAML 文本，含答案/评分要点。 |
| [Jillax/gaokao-history-papers](https://github.com/Jillax/gaokao-history-papers) | 2026-12 抓取 | **本轮补全**：2018–2026 历史缺卷 | 27 套 | 填补 27 个缺口格；网页整理版/Word/PDF 文本层与 11 套图版 OCR（含 2024 江西内嵌图 OCR）；原 2023 上海历史回忆版已改用高考直通车完整试题文本。 |
| [gaokzx.com 北京高考在线](https://www.gaokzx.com/gk/shitiku/141763.html) | 2026-12 抓取 | **本轮补全**：2024–2026 语文/英语/化学/生物/政治缺卷 | 46 套 | 填补 52 个缺口格（2026 年 29 格、2025 年 6 格、2024 年 17 格）；2026 黑吉辽蒙政治与 2025 陕晋宁青政治各为跨省共用卷（各对应 4 格）；图版文章逐页 RapidOCR 转文字，含原页参考答案/评分参考。2024 文章 130052 标题为“海南化学”但图片实为“福建历史”，已核对剔除。 |
| [renrendoc.com 人人文库](https://www.renrendoc.com/) | 2026-12 抓取 | **本轮补全**：2024 年语文/英语/化学/生物/政治缺卷（含 2024 天津化学、2025 广西化学）；**替换**：2011 浙江物理（原文件实为 2010 浙江理综物理，预览含完整第14—25题试题及第14—24题答案解析，第25题答案解析截断）；2023 年上海生物（预览含第1—54题及第55题题干）；2025 年全国卷（新疆、西藏）化学/生物/政治/历史/地理及天津/贵州/海南化学、天津/上海/江西/广西/海南/贵州生物、上海/浙江/海南政治 | 29 套补充 + 1 套替换 | 填补 38 个缺口格（2024 年 14 格 + 2025 年全国卷 10 格 + 2025 地方卷 13 格 + 2023 上海生物 1 格）；网页预览文本，题目主体完整或部分，含部分答案/解析或仅学生版题目；公式、图表及页末解析/后续题目有缺失，逐卷见 `catalog/supplements.csv` 备注；2024 天津化学另据高考直通车同题页面补入 7 道题较完整文本。 |
| [四川省情网 scsqw.cn](https://scsqw.cn/scyx/scgkt/2000nyh/yy/content_19920) | 2026-12 抓取 | **本轮补全**：2012 年四川英语 | 1 套 | 填补 1 个缺口格；四川省地方志工作办公室公开网页文本（含答案），HTML 文本提取，听力音频与图表缺失。 |
| [高考直通车 app.gaokaozhitongche.com](https://app.gaokaozhitongche.com/newsexam/pc/KDVLrkVw) | 2026-12 抓取 | **本轮补全**：2024 年上海生物、上海政治、上海英语（6月）；2025 年天津英语（笔试第二次）、上海英语；2026 年上海语文、海南物理、江西政治；2021 年重庆政治、2022 年河北政治；2026 年新疆/西藏全国理综化学/生物、全国文综政治/历史/地理（图片版 OCR）；2026 年上海生物、贵州政治、贵州地理（回忆版/不完全版图片 OCR）；**替换**：2021 全国乙卷语文、2021 新高考全国Ⅱ卷语文、2021 浙江卷语文（原文件分别为 2022/2023/2024 年误标卷）；2023 上海历史（原 Jillax 回忆整理）、2023 上海物理（原 biabwish 回忆版） | 19 套（含 2023 上海历史）+ 4 套替换 | 填补 24 个缺口格；网页文本 10 套补充（其中 2021 重庆政治无参考答案，其余含试题/答案或解析）；新疆/西藏 5 套由图片版逐页 RapidOCR 转文字，同时填补新疆、西藏两格；2026 上海生物/贵州政治/贵州地理 3 套页面明确标注为回忆版/不完全版，内容有阙漏、无完整答案，仅作缺口最后手段补充并标注 `recalled_version`；另 3 套语文替换为正确年份网页文本；公式、结构式、地图/示意图识别错漏较多；逐卷标注 `supplement_partial_source`。 |
| [搜狐号 sohu.com](https://www.sohu.com/a/1062842127_120886047) | 2026-12 抓取 | **本轮补全**：2026 年北京语文 | 1 套 | 填补 1 个缺口格；网页文本提取（官方版试题及答案），含完整试题与答案要点；原卷插图/图表缺失、答案末尾不完整。 |
| [学科网单卷分析 zxxk.com](https://www.zxxk.com/activity/gaokaozhentiyanjiu/shijuan/) | 2026-12 抓取 | **本轮补全**：2026 年北京英语（笔试）、广西物理（2 套补充卷）；**替换**：2025 北京化学、2025 浙江化学、2026 江苏化学、2026 浙江化学、2026 福建生物（新高考全国Ⅰ卷）、2026 云南历史（新高考全国Ⅱ卷）、2026 福建历史、2026 广西地理（新高考全国Ⅱ卷）（8 套） | 2 套补充 + 8 套替换 | 填补 2 个缺口格；试题卡片 HTML 文本提取，含试题及参考答案/解析；北京英语听说考试未包含、原卷图表/图片缺失；广西物理及替换卷的公式、符号、结构式、装置图/地图/示意图在提取中缺失或错漏；2026 江苏化学原文件实为物理回忆内容，已修正。 |
| [教习网 51jiaoxi.com](https://www.51jiaoxi.com/doc-13265309.html) | 2026-12 抓取 | **替换**：2020 年上海语文（原文件实为 2019 上海春季语文） | 1 套替换 | 替换误标卷；教习网网页预览文本含完整试题、参考答案及评分说明；原卷图表/插图缺失，OCR/排版可能有错漏。 |
| [金锄头文库 jinchutou.com](https://www.jinchutou.com/shtml/854b429450936095e30e46f9e04cc2d4.html) | 2026-12 抓取 | **本轮补全**：2019 年上海政治 | 1 套 | 填补 1 个缺口格；网页预览文本含完整试题及选择题/材料分析题答案要点、评分标准；论述题答案示例1在预览末尾截断，答案示例2缺失；原卷图表缺失，OCR/排版可能有错漏。 |
| [学科网组卷网 zujuan.xkw.com](https://zujuan.xkw.com/thematiclist/16pt7931ct15048n634762.html) | 2026-12 抓取 | **本轮补全**：2024 年海南政治 | 1 套 | 填补 1 个缺口格；Playwright 渲染提取完整试题（22 道选择题 + 5 道非选择题），题号按原卷整理补全；页面仅提供试题、无参考答案，图表/漫画缺失。 |
| [deekur/gaokaophysics](https://github.com/deekur/gaokaophysics)（2008–2026 部分） | `5f5a32a` | **本轮补全**：2008–2011 安徽/福建/重庆/辽宁/宁夏理综物理；2025–2026 全国理综（西藏/新疆）；2026 重庆物理 | 16 套 | 填补 21 个缺口格；从 PDF 文本层提取。 |
| [YLXDXX/gaokao-physics-archive](https://github.com/YLXDXX/gaokao-physics-archive) + [web.crsnet.cn](https://web.crsnet.cn/papers/2023/%E4%B8%8A%E6%B5%B7) | 2026-12-18 抓取 | **替换 + 页面影像补全**：2023 年上海物理（替换解析版，6 页）；2008–2011 全国Ⅰ/宁夏/重庆/安徽/福建/浙江理综物理、2024–2026 天津/福建/重庆/贵州/浙江/北京/上海/海南/广西/全国理综及 2025 福建物理（29 条补入 188 页） | 1 套替换 + 29 套补图 | 2023 上海物理改用 LaTeX 学生版（空白卷，无参考答案），正文取自学生版 PDF 的 LaTeX 排版文本层（非 OCR）；上述 30 套均从 web.crsnet.cn 学生版 PDF 渲染灰度页面影像（共 194 页，约 13.8 MB，置于文末/页末）；`analysis_version` 25 → 24，含原卷页面影像记录 2,477 → 2,507，页面影像 13,483 → 13,677 页。逐条见 `catalog/crs_page_image_additions.csv`。 |
| [YLXDXX/gaokao-physics-archive](https://github.com/YLXDXX/gaokao-physics-archive) + [web.crsnet.cn](https://web.crsnet.cn)（历史物理补图） | 2026-12-18 抓取 | **学生版重排对照影像补全**：1952–1965、1978–2007 历史物理 118 套（去重 116 份学生版 PDF；排除 1977 年 30 套、9 套无对应/不完整变体及 1 套 2009 全国新课标） | 118 套补图 | 从 web.crsnet.cn / YLXDXX 学生版 PDF 渲染 681 页灰度对照影像（100 dpi / JPEG 品质 60，约 46.8 MB）置于各卷文末，保留原 OCR 文本与原卷页数；逐条重建 118/118 校验 0 错误；含影像记录 2,507 → 2,625 条、页面影像 13,677 → 14,358 页（约 850.0 MB），无影像记录 884 → 766 条。逐条见 [`catalog/crs_history_page_image_additions.csv`](catalog/crs_history_page_image_additions.csv)。 |

> 合计 **3,391 条归档记录**（按规范化正文去重后为 **2,735 份不同文本**；656 条为 120 组正文完全相同的跨省/共用卷副本，见 [`catalog/shared_text_groups.csv`](catalog/shared_text_groups.csv)）：2008–2026 年九科 2,879 条（原始 2,660 + 补充 219；含 652 条共用卷副本、2,223 份不同文本）；1952–2007 年数学 351 条、物理 157 条、地理 4 条（补充 2006–2007 四川/重庆文综地理，均互异）。1966–1976 年高考停招，无试卷。共 223 条补充试卷记录逐卷记录于 `catalog/supplements.csv`。

## 2. 上游目录与元数据

- `catalog/coverage_matrix.csv`、`catalog/missing_or_partial.csv`、`catalog/summary_by_year_subject.csv` 以 biabwish/gaokao-papers-index 的 `data/` 目录为底稿，已合并本轮补全；`catalog/region_paper_type_history.csv`、`catalog/upstream_biabwish_manifest.csv` 保留上游原样。
- 补全后的覆盖矩阵中，补充行状态为 `present_extra`、范围 `extra`；另有 20 个共用全国卷映射格为 `present_common_mapped`：2008 安徽/福建/辽宁综合科 15 格（全国Ⅰ卷），2015 广西文综政治（新课标全国Ⅱ卷），2018 广东文综地理（新课标全国Ⅰ卷），2011 贵州文综历史（全国大纲卷，复用内蒙古文综），以及 2019 江西语文、2020 安徽语文（新课标全国Ⅰ卷；原误配的 2016 浙江/2017 江苏语文重复文件已移除）；见 `catalog/common_mappings.csv`。`missing_or_partial.csv` 已移除被填补的缺口格（364 → 120 行）。`catalog/supplements.csv` 列出每套补充试卷对应的缺口格、来源、质检标记与三格式路径。
- `catalog/papers.csv` 是本仓库整合后的总目录（3,391 行），含文本来源、构建状态、页数/字符数/体积、质检标记与文本指纹（`text_fingerprint` / `same_text_as`）。注意：上游对同一份共用全国卷/跨省卷常按省份分别保存，本库原样保留 656 条正文完全相同的副本（120 组），因此 3,391 条目录记录对应 2,735 份不同文本；逐组见 `catalog/shared_text_groups.csv`。2026-12-18 独立审查的哈希核验、语料审查与补标结果见 `docs/AUDIT.md`。

## 3. 由源文件到三种格式的转换规则

为了保证一致性，每套试卷先解析为统一的**文本 blocks**（标题、提示、`第 N 页` 分页标记、小标题、段落、列表、表格、图片链接），三种格式全部由同一份 blocks 生成：

| 产物 | 生成规则 | 说明 |
| --- | --- | --- |
| **MD** | 由 blocks 序列化为 Markdown（YAML 元数据 + `### 第 N 页` + 段落/表格/小标题 + 可选的 `assets/` 图片引用）。 | 可检索、可 `grep`、可喂给 AI；调换了题目顺序或重排了段落以适配文本阅读。 |
| **DOCX** | 用 `python-docx` 生成可编辑 Word：A4、宋体/Times New Roman 正文、黑体标题、楷体提示、页眉页脚与 `PAGE`/`NUMPAGES` 域、Markdown 表格转 Word 表格；图片 blocks 以居中图片段落内嵌。 | **文本可编辑**；有页面影像的记录在对应页末内嵌图片。文字、段落、表格均可在 Word 中直接修改。 |
| **PDF** | 用 ReportLab 从同一 blocks 排版：A4、宋体正文/黑体标题/楷体提示（字体子集嵌入）、页眉页脚、`第 X 页 / 共 Y 页`、真实表格；图片 blocks 以等比缩放图片内嵌。 | **文字可选可搜可复制**；有页面影像的记录在对应页末内嵌灰度 JPEG；不是扫描件，也不是把 DOCX 转成图片。 |

目前 **2,698 套 / 14,679 页**附页面影像（约 869.3 MB）：其中 2008–2026 年 2,477 套 biabwish 基础卷、13,483 页，YLXDXX/web.crsnet.cn 学生版/重排对照物理 148 套、875 页（30 套现代学生版 194 页 + 118 套 1952–2007 历史物理学生版重排对照 681 页），以及 deekur/gaokaomath 历史数学源 PDF 73 套、321 页（约 19.3 MB）；08–26 基础卷及现代/历史物理由 `work/add_original_page_images.py` 从上游原卷/学生版 PDF 自动识别整页扫描、可见插图/公式图片或矢量图表/表格页面，按灰度 JPEG 渲染到各卷 `assets/`（2021–2026 年 100 dpi/品质 60，2008–2020 年 90 dpi/品质 55；页宽统一不超过约 1170 px），并在对应页末插入 Markdown 图片语法（替代文本为“第 N 页原卷影像（含插图/公式/版式）”，相对链接指向同目录 `assets/` 下的 JPEG）。页面影像可能保留上游水印；第六轮另对 73 套历史数学卷从其 deekur/gaokaomath 源 PDF 渲染 321 页页面影像（100 dpi / JPEG 品质 60，约 19.3 MB）置于文末，原文本与原卷页数保留。另 118 套历史物理卷保留原 OCR 文本与原卷页数，仅在文末追加学生版重排版对照影像（非原扫描页），原 OCR 公式/上下标识别错漏仍需对照影像或 `source_url` 校订。其余补充卷、被替换文本卷与映射复用卷目前仍为纯文字重排（无影像记录 693 条），几何图、地图、实验装置图、化学结构式等需通过每条记录的 `source_url` 核对原卷。公式、上下标、表格与图形题描述由 OCR/文本层产生，可能存在错漏。

### 文本来源与 OCR

- **2008–2026 九科（biabwish 原始 2,660 套，已剔除 2 套重复误标文件）**：直接使用 biabwish 上游 OCR/文本提取 Markdown，清理常见推广水印/页眉页脚行后重新解析排版；补充卷 219 套来自 qingshuo、MuqueX、Jillax、deekur、gaokzx、renrendoc（含 2023 上海生物预览）、金锄头文库（2019 上海政治预览）、四川省情网、高考直通车（含 2021 重庆政治、2022 河北政治、2024 上海英语、2026 新疆/西藏文综理综图片版 OCR，以及 2026 上海生物/贵州政治/贵州地理回忆版图片 OCR）、学科网组卷网、搜狐号与学科网单卷分析（2026 北京英语、广西物理）；另替换 3 套 2021 语文误标卷（全国乙/新高考全国Ⅱ/浙江）。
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

- 2008–2026 覆盖矩阵共 5,301 格：原始上游有效覆盖 4,935 格（已剔除 2019 江西语文、2020 安徽语文 2 个误配本地格）；本轮补充 226 格 + 共用全国卷映射 20 格后 **已覆盖 5,181 格（97.74%）**，剩余 **120 个「年份 × 科目 × 地区」格**为缺失/占位（见 `catalog/missing_or_partial.csv` 与 `docs/COVERAGE.md`），其中 2024 年缺口已清零，剩余集中在 2008–2011 年早期地方卷（辽宁/安徽/福建/江西/湖北/重庆/宁夏等）及 2018–2023、2026 年部分选考科目。
- 1952–2007 年已纳入数学、物理及 2006–2007 地理（四川/重庆文综地理部分）；语文、英语、化学、生物、政治、历史等早期科目尚未系统纳入，公开开源整理中这些早期科目的完整原卷高度分散，后续可借助 SOURCES 第 4 节项目继续补齐。
- **已替换修复**：2024 上海数学、2025 福建物理改用 qingshuo 完整文本；2025 北京化学、2025 浙江化学、2026 江苏化学、2026 浙江化学、2026 福建生物（新高考全国Ⅰ卷）、2026 云南历史（新高考全国Ⅱ卷）、2026 福建历史、2026 广西地理（新高考全国Ⅱ卷）改用学科网单卷分析试题卡片文本（含参考答案/解析，内嵌公式图/结构式/装置图/地图/示意图未保留）；2021 全国乙卷语文、2021 新高考全国Ⅱ卷语文、2021 浙江卷语文改用高考直通车正确年份网页文本（原文件分别为 2022 全国甲卷、2023 新高考Ⅱ卷、2024 新高考Ⅰ卷）；2020 上海语文改用教习网预览文本（原文件实为 2019 上海春季语文）；2011 浙江物理改用人人文库 2011 浙江理综物理解析预览文本（含完整第14—25题试题及第14—24题答案解析，第25题答案解析在预览末尾截断）；2023 上海历史改用高考直通车完整试题文本（第一至第四部分，第1—14题，页面未附参考答案；原 Jillax 回忆整理）；2023 上海物理先由 biabwish 回忆版改用高考直通车解析文本，2026-12-18 第三轮又替换为 YLXDXX/gaokao-physics-archive LaTeX 学生版（空白卷，无参考答案）并附 6 页页面影像；2024 上海化学、2024 上海地理、2025 上海化学改用高考直通车较清晰的回忆版文本（仍保留 `recalled_version`，原水印 OCR 版已清除 `watermarked_source`）；2026-12-18 第五轮为 118 条 1952–2007 历史物理补入 web.crsnet.cn 学生版重排版对照影像 681 页（保留原 OCR 文本与原卷页数，见 [`catalog/crs_history_page_image_additions.csv`](catalog/crs_history_page_image_additions.csv)）；第六轮为 73 条 1952–2007 历史数学补入 deekur/gaokaomath 源 PDF 页面影像 321 页（约 19.3 MB，保留原文本与原卷页数，见 [`catalog/deekur_math_page_image_additions.csv`](catalog/deekur_math_page_image_additions.csv)）；2019 江西语文、2020 安徽语文改为复用新课标全国Ⅰ卷文本，并移除 2 套 2016 浙江/2017 江苏语文重复误标文件；另 6 套原解析版数学卷（2008 四川、2009 湖南、2010 四川、2011 天津、2011 浙江、2012 广东）改用 [LightYourJourney/gaokao-math-latex](https://github.com/LightYourJourney/gaokao-math-latex) 与 [mattochxueii/henan-gaokao-database](https://github.com/mattochxueii/henan-gaokao-database)（源自 DxAThing LaTeX 语料）的文理试题+答案 LaTeX 文本。2026-12-18 独立审查又为 17 条含答案/解析的来源补加 `analysis_version`、为 3 条回忆版补加 `recalled_version`、为 363 条正文残留水印片段的记录补加 `ocr_watermark_residue`；同日第二轮已清理该 363 条正文水印并重建 MD/DOCX/PDF，`ocr_watermark_residue` 清零（明细见 `catalog/watermark_cleanup_report.csv`）。当前 `analysis_version` 24 条（2023 上海物理已于第三轮替换）、`recalled_version` 10 条、`watermarked_source` 409 条，另 656 条为 120 组正文相同的共用卷副本（见 `docs/AUDIT.md` 与 `docs/QUALITY.md`）。
- 上游 OCR/文件存在少量已知问题，已在 `catalog/quality_report.csv` 中标记：`title_year_*`（首页标题年份与目录年份不一致，当前 0）、`analysis_version`（解析版或含答案与解析，共 24 条，含 2026-12-18 复核补标 17 条及第三轮替换 2023 上海物理后减 1 条）、`recalled_version`（回忆版/回忆整理，共 10 条，含复核补标 3 条）、`watermarked_source`（来源页面/OCR 水印，409 条）、`ocr_watermark_residue`（正文文本残留 OCR 水印片段；第一轮复核新增 363 条，第二轮已全部清理并重建，当前 0 条）、`source_uncertain`（来源存疑，如 1958 安徽数学）、`region_unknown`（1958 数学一套地区不明）等。标记不等于定论，欢迎提交 Issue 指正。
- **保真度限制**：2,698 条 / 14,679 页附页面灰度影像（biabwish 2,477 条 + YLXDXX/web.crsnet.cn 学生版物理 30 条 + 1952–2007 历史物理学生版重排版对照 118 条 + deekur/gaokaomath 历史数学源 PDF 73 条），**693 条**补充卷、被替换文本卷、映射复用卷及部分历史卷无页面影像（其中数学 278 条）；纯文字重排部分公式、上下标、几何图/地图/实验图/结构式缺失或错漏；DOCX 与 PDF 使用统一的文本重排版式，页面影像仅置于对应页末作为对照，不复刻原卷连续分栏、字号与图文混排位置。独立审查另确认：原 363 条正文 OCR 水印残留已于 2026-12-18 第二轮全部清理并重建三格式（当前 0 条，`watermarked_source` 409 条来源页面水印仍在）、32 条补充卷仅有单一 `第 1 页` 标记、部分页面仅含页面影像而无 OCR 文字；详见 `docs/AUDIT.md` 与 `docs/QUALITY.md`。

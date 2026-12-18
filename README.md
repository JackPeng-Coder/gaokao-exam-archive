# 中国高考真题档案库 · Gaokao Exam Archive

> **1952–2026 年 · 九科 · 全国卷与各省自主命题卷 · 每套试卷均提供 Markdown / DOCX / PDF 三种格式**
>
> 按「科目 → 年份 → 地区 → 卷种」统一分类；三种格式同源排版，正文为可检索、可编辑文字；2008–2026 年部分基础卷及 2026-12-18 补入的 148 套物理卷、351 套历史数学卷、40 套历史物理源 PDF 卷、12 套地理源 PDF 卷在对应页末/文末附原卷或源 PDF 页面影像（`assets/`，PDF/DOCX 内嵌、MD 相对链接），用于对照插图、公式与版式。PDF/DOCX 构建工具优先使用仓库内置开源中文字体（Noto Serif SC / Noto Sans SC / ZCOOL XiaoWei，SIL OFL 1.1）；第二十二轮已将 95 条纯文本无影像记录迁移至开源字体，第二十三轮迁移 100 条含影像批次 2，第二十四轮再迁移 100 条含影像批次 3，累计 295 条；其余 3,096 条含页面影像记录仍为宋体/黑体/楷体子集待分批迁移；MD 为纯文本源。
>
> **口径提示（2026-12-18 独立审查）**：目录共 **3,391 条**归档记录，对应 **2,735 份不同文本**的试卷；另有 **656 条**与同卷文本完全相同的跨省/共用卷副本（原样保留以对应各省目录与覆盖矩阵）。全部 3,391 个 MD 的 SHA-256 与清单一致，抽样 41 套 PDF/DOCX/MD 均通过校验；同日第二轮已清理 **363 条**正文残留 OCR 水印并重建其 MD/DOCX/PDF（`ocr_watermark_residue` 当前为 **0**）；第三至五轮将 2023 上海物理替换为 YLXDXX 学生版，并依据 web.crsnet.cn 为 148 套物理卷补入学生版页面/重排对照影像（含 118 套 1952–2007 历史物理卷、681 页）；第六至十三轮依据 deekur/gaokaomath 源 PDF 为 **351 套历史数学卷**（84 套 ≤500 KB 小档 + 40 套 500–525 KB 档 + 120 套 525–542 KB 档 + 60 套 543–726 KB 档 + 27 套 726 KB–4.00 MB 档 + 13 套 3.0–4.7 MB 档 + 6 套 4.75–7.29 MB 档 + 1 套 5.46 MB 档，历史数学 351/351 全部补图）补入 **1048 页**页面影像（约 80.7 MB）。第十四轮依据 deekur/gaokaophysics 源 PDF 为 **40 套历史物理卷**（1977 各省 30 套 + 9 套历史变体 + 2009 全国新课标 1 套）补入 **236 页**页面影像（约 12.8 MB）。第十五轮依据 MuqueX/gaokao-geography 源 PDF 为 **12 套地理卷**补入 **90 页**页面影像（约 6.7 MB），并更正上一轮无影像分类笔误。第十六轮依据 biabwish/gaokao-papers-index 原卷 PDF 为 **158 条无影像记录**补入 **1,804 页**页面影像（约 135.0 MB）、依据 qingshuo/China-Gaokao-Papers-Collection 数学源 PDF 为 **35 条数学记录**补入 **73 页**页面影像（约 6.9 MB），共 **193 条 / 1,877 页 / 约 141.9 MB**（源 PDF 61.76 MB）。第十七轮依据 Jillax/gaokao-history-papers 的 12 套历史源 PDF（135 页）与 1 套公开图版 HTML（9 页内嵌整页 PNG）为 **13 条历史记录**补入 **144 页**页面影像（约 18.4 MB，源文件 55.42 MB）。第十八轮从 gaokzx.com 北京高考在线 45 篇文章页提取 **552 张整页图版**（源图按长边不超过 1170 px 等比缩放并转灰度 JPEG 品质 60，约 45.9 MB）为 **45 条记录**补入页面影像；另有 1 条 gaokzx 记录因文章仅 14 张图版而目录标注 15 页，本轮暂未纳入。第十九轮针对高考直通车（app.gaokaozhitongche.com）16 条无影像记录提取文章正文内嵌整页/题解图版 **217 张**（长边≤1170 px 转灰度 JPEG 品质 60，约 17.8 MB；源 HTML 1.79 MB；图版含平台水印，已为 16 条补标 `watermarked_source`）。第二十轮核对 seq 3337（2024 政治江西）：原目录 pages=15 系 OCR 将末页拆成两页，原卷页脚标注“第14页/共14页”且文章正文 14 张整页图版；已将 pages 更正为 14 并补入 14 页页面影像（长边≤1170 px 转灰度 JPEG 品质 60，约 1.43 MB，源 HTML 150 KB）。第二十一轮将 2024 上海化学（seq 2842）由高考直通车回忆版（8 页带平台水印图版）替换为 qingshuo 收录的 5 页空白试题 PDF（无参考答案，PDF 文本层），移除旧 8 页水印图版并补入 5 页干净页面影像，`recalled_version` 10 → 9、`watermarked_source` 425 → 424。当前含页面影像记录 **3,296 条**、页面影像 **18,533 页 / 约 1,175.3 MB**，无页面影像记录 **95 条**（地理 27、历史 19、化学 12、生物 12、政治 11、数学 6、语文 5、英语 3）。详见 [`docs/AUDIT.md`](docs/AUDIT.md)、[`catalog/watermark_cleanup_report.csv`](catalog/watermark_cleanup_report.csv) 与 [`catalog/shared_text_groups.csv`](catalog/shared_text_groups.csv)。

[![Papers](https://img.shields.io/badge/Papers-3391-blue)](#-数据总览)
[![Formats](https://img.shields.io/badge/Formats-PDF%20%7C%20DOCX%20%7C%20MD-green)](#-三种格式)
[![Years](https://img.shields.io/badge/Years-1952--2026-orange)](#-数据总览)
[![Subjects](https://img.shields.io/badge/Subjects-9-red)](#-数据总览)
[![Notice](https://img.shields.io/badge/Use-Educational%20%26%20Research-lightgrey)](NOTICE.md)

## 📊 数据总览

| 项目 | 数量 |
| --- | ---: |
| 归档目录记录（均具备 PDF + DOCX + MD） | **3391 条**（其中 **2735 份不同文本**） |
| 共用文本副本（正文完全相同的跨省/共用卷） | **656 条**（120 组，原样保留；见 [`catalog/shared_text_groups.csv`](catalog/shared_text_groups.csv)） |
| 原卷页数（目录记录） | 约 **25,095 页**（第二十轮 seq 3337 15→14；第二十一轮 seq 2842 由 1 页 HTML 文本改为 qingshuo 5 页空白 PDF，1→5） |
| 文本重排 PDF 实际页数 | **39,869 页**（按 A4 文本流重新分页） |
| PDF 可检索字符总数 | 约 **2396 万字符**（内嵌页面影像 18533 张） |
| 原卷/学生版重排页面影像（灰度 JPEG） | **18533 页 / 1175.3 MB**（2008–2026 年 2477 套 biabwish 基础卷 13,483 页 + 第十六轮 158 套 biabwish 无影像记录原卷 1,804 页 + 148 套 YLXDXX/web.crsnet.cn 学生版/重排对照物理卷 875 页（含 118 套历史物理 681 页 / 46.8 MB）+ 351 套 deekur/gaokaomath 历史数学源 PDF 1,048 页 / 80.7 MB + 40 套 deekur/gaokaophysics 历史物理源 PDF 236 页 / 12.8 MB + 12 套 MuqueX/gaokao-geography 源 PDF 地理 90 页 / 6.7 MB + 35 套 qingshuo 数学源 PDF 73 页 / 6.9 MB + 第十七轮 13 套 Jillax 历史记录 144 页 / 18.4 MB + 第十八轮 45 套 gaokzx 整页图版 552 页 / 45.9 MB + 第十九轮 16 套高考直通车内嵌图版 217 页 / 17.8 MB + 第二十轮 1 套 gaokzx 补图 14 页 / 1.43 MB；第二十一轮 seq 2842 换源：旧 8 页 gztcc 水印图版 → 新 5 页 qingshuo 空白 PDF 图版（净 -3 页 / -0.19 MB）；其他补充卷与未附影像记录待扩展） |
| 年份范围 | **1952–2026**（1966–1976 年高考停招） |
| 2008–2026：九科 × 31 省 × 19 年覆盖矩阵 | **5181/5301 格（97.74%）** |
| 2008–2026：目录记录 | **2879 条**（九科：语文、数学、英语、物理、化学、生物、政治、历史、地理；其中 **2223 份不同文本** + 656 条共用卷副本） |
| 1952–2007：历史试卷 | **512 条**（均文本互异；数学 351、物理 157、地理 4） |
| 本轮补录（原缺口格 + 2006–2007 地理） | **223 套**，填补 **226** 个 2008–2026 覆盖缺口格；另以全国Ⅰ卷共用卷映射填补 **20** 格 |
| 质检标记（可重叠） | 解析版/含答案与解析 **24** 条 · 回忆/回忆整理 **9** 条 · 正文残留 OCR 水印 **0** 条（第二轮已清理 363 条并重建） · 来源页面/OCR 水印 **424** 条（第十九轮新增 16 条、第二十一轮移除 1 条，详见 [`docs/QUALITY.md`](docs/QUALITY.md)） |
| 仓库内文件体积（PDF + DOCX + MD） | 约 2.95 GB |
| 最后重建 / 独立审查 / 页面影像补全 | 2026-12-17 / **2026-12-18**（[`docs/AUDIT.md`](docs/AUDIT.md)）/ **2026-12-18 第三至二十四轮** |

### 各科入口

| 科目 | 套数 | 年份覆盖 | 入口 |
| --- | ---: | --- | --- |
| **语文** | 224 | 2008–2026 | [科目索引](archive/语文/README.md) · [按年浏览](indexes/by-subject.md#语文) |
| **数学** | 654 | 1952–2026 | [科目索引](archive/数学/README.md) · [按年浏览](indexes/by-subject.md#数学) |
| **英语** | 229 | 2008–2026 | [科目索引](archive/英语/README.md) · [按年浏览](indexes/by-subject.md#英语) |
| **物理** | 530 | 1952–2026 | [科目索引](archive/物理/README.md) · [按年浏览](indexes/by-subject.md#物理) |
| **化学** | 362 | 2008–2026 | [科目索引](archive/化学/README.md) · [按年浏览](indexes/by-subject.md#化学) |
| **生物** | 361 | 2008–2026 | [科目索引](archive/生物/README.md) · [按年浏览](indexes/by-subject.md#生物) |
| **政治** | 300 | 2008–2026 | [科目索引](archive/政治/README.md) · [按年浏览](indexes/by-subject.md#政治) |
| **历史** | 359 | 2008–2026 | [科目索引](archive/历史/README.md) · [按年浏览](indexes/by-subject.md#历史) |
| **地理** | 372 | 2006–2026 | [科目索引](archive/地理/README.md) · [按年浏览](indexes/by-subject.md#地理) |

### 年份 × 科目速览（2008–2026，目录记录数，含共用卷副本）

| 年份 | 语文 | 数学 | 英语 | 物理 | 化学 | 生物 | 政治 | 历史 | 地理 | 合计 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2008](indexes/by-year.md#y2008) | 12 | 34 | 14 | 29 | 26 | 26 | 11 | 26 | 27 | 205 |
| [2009](indexes/by-year.md#y2009) | 12 | 34 | 12 | 30 | 26 | 26 | 11 | 26 | 27 | 204 |
| [2010](indexes/by-year.md#y2010) | 14 | 31 | 12 | 31 | 28 | 28 | 15 | 28 | 29 | 216 |
| [2011](indexes/by-year.md#y2011) | 20 | 35 | 25 | 28 | 25 | 25 | 25 | 27 | 29 | 239 |
| [2012](indexes/by-year.md#y2012) | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 279 |
| [2013](indexes/by-year.md#y2013) | 17 | 20 | 18 | 14 | 14 | 14 | 14 | 14 | 14 | 139 |
| [2014](indexes/by-year.md#y2014) | 18 | 19 | 18 | 15 | 15 | 15 | 16 | 15 | 15 | 146 |
| [2015](indexes/by-year.md#y2015) | 15 | 16 | 15 | 14 | 14 | 14 | 14 | 14 | 14 | 130 |
| [2016](indexes/by-year.md#y2016) | 9 | 10 | 9 | 10 | 10 | 10 | 9 | 9 | 9 | 85 |
| [2017](indexes/by-year.md#y2017) | 9 | 9 | 8 | 9 | 9 | 9 | 9 | 9 | 9 | 80 |
| [2018](indexes/by-year.md#y2018) | 8 | 8 | 8 | 9 | 9 | 9 | 8 | 9 | 9 | 77 |
| [2019](indexes/by-year.md#y2019) | 9 | 8 | 8 | 9 | 9 | 9 | 9 | 9 | 9 | 79 |
| [2020](indexes/by-year.md#y2020) | 12 | 10 | 10 | 10 | 10 | 10 | 9 | 10 | 10 | 91 |
| [2021](indexes/by-year.md#y2021) | 9 | 7 | 7 | 16 | 16 | 16 | 15 | 16 | 16 | 118 |
| [2022](indexes/by-year.md#y2022) | 8 | 8 | 8 | 16 | 16 | 16 | 15 | 16 | 16 | 119 |
| [2023](indexes/by-year.md#y2023) | 7 | 7 | 9 | 21 | 21 | 21 | 20 | 21 | 21 | 148 |
| [2024](indexes/by-year.md#y2024) | 6 | 6 | 8 | 26 | 26 | 26 | 27 | 27 | 27 | 179 |
| [2025](indexes/by-year.md#y2025) | 3 | 5 | 5 | 29 | 29 | 27 | 20 | 29 | 27 | 174 |
| [2026](indexes/by-year.md#y2026) | 5 | 5 | 4 | 26 | 28 | 29 | 22 | 23 | 29 | 171 |

### 历史长卷（1952–2007）

- 覆盖 **1952–1965** 统一高考全国卷与 1958 年分省卷、**1977** 恢复高考各省卷（含部分地市初试/预选）、**1978–2007** 全国卷与分省卷、**2000–2007** 春季高考（数学、物理）。
- 本轮补充 **2006–2007 四川/重庆文科综合地理部分** 4 套（来自 MuqueX/gaokao-geography 结构化文本），使历史区间科目扩展到数学、物理、地理。
- 早期试卷来自 [deekur/gaokaomath](https://github.com/deekur/gaokaomath) 与 [deekur/gaokaophysics](https://github.com/deekur/gaokaophysics)，地理补充来自 [MuqueX/gaokao-geography](https://github.com/MuqueX/gaokao-geography)，详见 [`indexes/by-year.md`](indexes/by-year.md) 与 [`docs/COVERAGE.md`](docs/COVERAGE.md)。

## 🆕 本轮补全进展

| 来源 | 新增试卷 | 填补原缺口格 | 主要贡献 |
| --- | ---: | ---: | --- |
| [qingshuo/China-Gaokao-Papers-Collection](https://github.com/qingshuo/China-Gaokao-Papers-Collection) | 44 | 18 数学 + 9 物理 = 27 格 | 2008–2011 安徽/福建/湖北/重庆 数学文理 32 套；2024–2026 天津/福建/重庆/贵州物理、北京/上海/浙江数学物理等 |
| [MuqueX/gaokao-geography](https://github.com/MuqueX/gaokao-geography) | 36 | 31 格 | 2008–2011 重庆文综地理；2022–2026 北京/天津/上海/河北/江苏/福建/江西/广西/海南/重庆/贵州/浙江/河南/湖北/云南/甘肃地理（含 2006–2007 四川/重庆 4 套历史地理） |
| [Jillax/gaokao-history-papers](https://github.com/Jillax/gaokao-history-papers) | 27 | 27 格 | 2018–2026 上海/天津/河北/浙江/福建/江西/广西/海南/湖北/北京/贵州/重庆/甘肃历史（含网页整理版、Word 版、PDF 文本层与 11 套图版 OCR；2023 上海历史回忆版已改用高考直通车完整试题文本） |
| [gaokzx.com 北京高考在线](https://www.gaokzx.com/gk/shitiku/141763.html) | 46 | 52 格 | 2024–2026 全国各省市高考试题及答案汇总专题图版 OCR（含原页答案/评分参考）：2026 天津语文/英语、北京/天津/上海/山东/湖北/江西/广西/海南/重庆/甘肃化学、北京/天津/江苏/浙江/广西/重庆/甘肃生物、天津/上海/江苏/浙江/安徽/甘肃/黑吉辽蒙政治；2025 陕晋宁青与甘肃政治、甘肃生物；2024 福建/江西/重庆/贵州化学、江苏/广西/海南/重庆/贵州生物、天津/河北/江苏/福建/江西/广西/重庆/甘肃政治（2024 海南化学条目图片实为福建历史，已核对剔除） |
| [renrendoc.com 人人文库](https://www.renrendoc.com/) | 29 | 38 格 | 另替换 2011 浙江物理误标卷（完整第14—25题试题及第14—24题答案解析）；2024 年天津/上海语文、天津英语、广西/海南化学、天津/福建生物、全国甲卷文综政治（四川/陕西/内蒙古/宁夏/青海 5 格）与贵州政治；2025 年全国卷（新疆、西藏）化学、生物、政治、历史、地理，以及天津/贵州/海南化学、天津/上海/江西/广西/海南/贵州生物、上海/浙江/海南政治网页预览文本；题目主体完整，含部分答案/解析或仅学生版题目，公式/图表与页末解析有缺失 |
| [四川省情网 scsqw.cn](https://scsqw.cn/scyx/scgkt/2000nyh/yy/content_19920) | 1 | 1 格 | 2012 四川英语；四川省地方志工作办公室公开网页文本（含答案），听力音频与图表缺失 |
| [高考直通车 app.gaokaozhitongche.com](https://app.gaokaozhitongche.com/newsexam/pc/KDVLrkVw) | 19 | 24 格 | 2024 上海生物/政治，2025 天津英语（笔试第二次）/上海英语，2026 上海语文/海南物理/江西政治网页文本；2026 新疆/西藏全国理综化学/生物、全国文综政治/历史/地理图片版逐页 RapidOCR（5 套覆盖 10 格，公式/图表识别错漏较多）；截图/图表与听力部分缺失，逐卷见 `catalog/supplements.csv` |
| [学科网组卷网 zujuan.xkw.com](https://zujuan.xkw.com/thematiclist/16pt7931ct15048n634762.html) | 1 | 1 格 | 2024 海南政治；Playwright 渲染提取完整试题（22 道选择题 + 5 道非选择题），仅试题无答案，图表/漫画缺失；题号与表格按原卷整理 |
| [搜狐号 sohu.com](https://www.sohu.com/a/1062842127_120886047) | 1 | 1 格 | 2026 北京语文；网页文本提取（官方版试题及答案），含完整试题与答案要点，原卷插图/图表缺失、答案末尾不完整 |
| [学科网单卷分析 zxxk.com](https://www.zxxk.com/activity/gaokaozhentiyanjiu/shijuan/) | 2 | 2 格 | 2026 北京英语（笔试 Q1–44）；试题卡片 HTML 文本提取，含完整试题与参考答案/解析；听说考试、原卷图表缺失 |
| [deekur/gaokaophysics](https://github.com/deekur/gaokaophysics) | 16 | 21 格 | 2008–2011 安徽/福建/重庆/辽宁/宁夏理综物理；2025–2026 全国理综（西藏/新疆）、2026 重庆物理 |
| [教习网 51jiaoxi.com](https://www.51jiaoxi.com/doc-13265309.html) | — | — | **替换**：2020 上海语文（原文件实为 2019 上海春季语文）；网页预览文本含完整试题、参考答案及评分说明，原卷图表缺失 |
| [金锄头文库 jinchutou.com](https://www.jinchutou.com/shtml/854b429450936095e30e46f9e04cc2d4.html) | 1 | 1 格 | 2019 上海政治；网页预览文本含完整试题及选择题/材料分析题答案要点，论述题答案示例末尾截断，原卷图表缺失 |
| 共用全国卷映射（无新文件，复用已有全国卷文本） | — | 20 格 | 2008 安徽/福建/辽宁综合科 15 格（全国Ⅰ卷）；2015 广西文综政治（新课标全国Ⅱ卷）1 格；2018 广东文综地理（新课标全国Ⅰ卷）1 格；2011 贵州文综历史（全国大纲卷，复用内蒙古文综）1 格；2019 江西语文、2020 安徽语文（全国Ⅰ卷）2 格；逐格记录于 [`catalog/common_mappings.csv`](catalog/common_mappings.csv) |
| **合计** | **223 套 + 映射** | **246 格** | 2008–2026 覆盖格 4,935 → **5181**（97.74%）；缺失/占位 363 → **120** |

> 补充试卷全部为文本版（MD / DOCX / PDF，目前未附原卷页面影像），逐卷来源、对应缺口格与质检标记见 [`catalog/supplements.csv`](catalog/supplements.csv)；共用卷映射见 [`catalog/common_mappings.csv`](catalog/common_mappings.csv)。其中 MuqueX 23 套为 `full + verified`、9 套为 partial/unverified、4 套为 2006–2007 partial；Jillax 含 2 套部分题面、11 套图版 OCR（2023 上海历史回忆版已改用高考直通车完整试题文本）；gaokzx 共 46 套为 2024–2026 图版 RapidOCR 文本（含原页参考答案，其中 2 套跨省共用卷分别对应 4 个省级缺口格；2024 海南化学条目因站点图片错配已剔除）；renrendoc 共 29 套为 2024–2025 年网页预览文本（公式/图表及页末解析有缺失）；高考直通车共 19 套补充、另替换 3 套 2021 语文（全国乙/新高考全国Ⅱ/浙江），含 2008–2026 年网页文本 10 套补充及 3 套替换（试题/答案主体完整或部分，图表/听力缺失并逐卷标注）、2026 新疆/西藏全国理综化学/生物及全国文综政治/历史/地理图片版 OCR 5 套（覆盖 10 格，OCR 公式/图表错漏较多），以及 2026 上海生物/贵州政治/贵州地理回忆版/不完全版图片 OCR 3 套（内容有阙漏、无完整答案，已标注 `recalled_version`）；组卷网 1 套为 2024 海南政治完整试题（无答案，图表缺失）；搜狐号 1 套为 2026 北京语文网页文本（官方版试题及答案）；学科网单卷分析 2 套为 2026 北京英语笔试完整试题及解析；其余为 qingshuo 整理文本、四川省情网网页文本与 deekur 物理 PDF 文本层。部分/未完全核验来源已如实标记，请按 `source_url` 复核。

### 原卷页面影像增强（2008–2026 年）

- 对 2008–2026 年 biabwish 基础卷中未被替换/映射的 **2477 套**，从其上游原卷 PDF 自动识别含扫描原页、可见插图/公式图片或矢量图表/表格的页面，按页渲染为灰度 JPEG（2021–2026 年 100 dpi/品质 60，2008–2020 年 90 dpi/品质 55），共 **13483 页 / 789.4 MB**，存放在各卷同目录 `assets/` 下。
- 对应页末插入 Markdown 图片语法（替代文本为“第 N 页原卷影像（含插图/公式/版式）”，相对链接指向同目录 `assets/` 下的 JPEG），并在 DOCX/PDF 中内嵌为图片，保留同页可检索文本。目前覆盖 2008–2026 年 2477 套 biabwish 基础卷；另于 2026-12-18 第三轮为 2023 上海物理（YLXDXX 学生版）新增 6 页，第四轮为 29 条物理补充/替换卷（2008–2011 地方理综、2024–2026 地方卷等）新增 188 页 web.crsnet.cn/YLXDXX 学生版页面影像，第五轮为 118 套 1952–2007 历史物理卷补入 681 页 web.crsnet.cn 学生版重排版对照影像（约 46.8 MB，明细见 [`catalog/crs_history_page_image_additions.csv`](catalog/crs_history_page_image_additions.csv)）；第六轮为 73 套 1952–2007 历史数学卷补入 321 页 deekur/gaokaomath 源 PDF 页面影像（约 19.3 MB，明细见 [`catalog/deekur_math_page_image_additions.csv`](catalog/deekur_math_page_image_additions.csv)）；第七轮补入 51 套（11 套剩余 ≤500 KB 小档 + 40 套 500–525 KB 中等档）98 页源 PDF 页面影像（约 8.6 MB，明细见 [`catalog/deekur_math_page_image_additions_r7.csv`](catalog/deekur_math_page_image_additions_r7.csv)）；第八轮经 git 稀疏检出补入 120 套 525–542 KB 档历史数学源 PDF 227 页页面影像（约 21.8 MB，明细见 [`catalog/deekur_math_page_image_additions_r8.csv`](catalog/deekur_math_page_image_additions_r8.csv)）；第九轮继续以 git 稀疏检出补入 60 套 543–726 KB 档历史数学源 PDF 122 页页面影像（约 12.4 MB，明细见 [`catalog/deekur_math_page_image_additions_r9.csv`](catalog/deekur_math_page_image_additions_r9.csv)）；第十轮通过 GitHub Git Blobs API（`Accept: application/vnd.github.raw`）取回 27 套 726 KB–4.00 MB 档历史数学源 PDF 139 页页面影像（约 8.2 MB，明细见 [`catalog/deekur_math_page_image_additions_r10.csv`](catalog/deekur_math_page_image_additions_r10.csv)）；第十一轮继续以 Git Blobs API 取回 13 套大档历史数学源 PDF 97 页页面影像（约 6.5 MB，明细见 [`catalog/deekur_math_page_image_additions_r11.csv`](catalog/deekur_math_page_image_additions_r11.csv)）；第十二轮取回 6 套最大档源 PDF 37 页页面影像（约 3.7 MB，明细见 [`catalog/deekur_math_page_image_additions_r12.csv`](catalog/deekur_math_page_image_additions_r12.csv)）；第十三轮以 HTTP Range 分块下载取回最后 1 套 seq 94（1977 陕西数学）7 页页面影像（约 0.34 MB，明细见 [`catalog/deekur_math_page_image_additions_r13.csv`](catalog/deekur_math_page_image_additions_r13.csv)），历史数学 351/351 全部完成；第十四轮以 Git Blobs API 取回剩余 40 套 deekur/gaokaophysics 历史物理源 PDF 236 页页面影像（约 12.8 MB，明细见 [`catalog/deekur_physics_page_image_additions_r14.csv`](catalog/deekur_physics_page_image_additions_r14.csv)），物理 530/530 全部完成；第十五轮由 MuqueX/gaokao-geography 源 PDF 渲染 12 套地理卷 90 页页面影像（约 6.7 MB，明细见 [`catalog/muque_geo_page_image_additions_r15.csv`](catalog/muque_geo_page_image_additions_r15.csv)）；第十六轮依据 biabwish/gaokao-papers-index 原卷 PDF 为 158 条无影像记录补入 1,804 页页面影像（约 135.0 MB）、依据 qingshuo 数学源 PDF 为 35 条数学记录补入 73 页页面影像（约 6.9 MB），共 193 条 / 1,877 页 / 约 141.9 MB（源 PDF 61.76 MB，明细见 [`catalog/r16_page_image_additions.csv`](catalog/r16_page_image_additions.csv)），无影像记录由 363 条降至 170 条；第十七轮依据 Jillax/gaokao-history-papers 的 12 套历史源 PDF（135 页）及 1 套公开图版 HTML（9 页内嵌整页 PNG 转灰度 JPEG）为 13 条历史记录补入 144 页页面影像（约 18.4 MB，源文件 55.42 MB，明细见 [`catalog/r17_page_image_additions.csv`](catalog/r17_page_image_additions.csv)），无影像记录降至 157 条；第十八轮从 gaokzx.com 北京高考在线 45 篇文章页提取 552 张整页图版（源图长边缩放至 ≤1170 px、灰度 JPEG 品质 60，约 45.9 MB，源 HTML 6.65 MB，明细见 [`catalog/r18_page_image_additions.csv`](catalog/r18_page_image_additions.csv)），无影像记录降至 112 条（1 条 gaokzx 记录因文章 14 张图版与目录 15 页不符暂未纳入）；第十九轮从高考直通车 16 条记录的文章正文提取 217 张内嵌整页/题解图版（缩放转灰度 JPEG 品质 60，约 17.8 MB，源 HTML 1.79 MB，含平台水印，明细见 [`catalog/r19_page_image_additions.csv`](catalog/r19_page_image_additions.csv)），无影像记录降至 96 条并为这 16 条补标 `watermarked_source`（409 → 425）；第二十轮核对 seq 3337 文章 14 张图版与原卷页脚“第14页/共14页”，将 pages 15 → 14 更正并补入 14 页页面影像（约 1.43 MB，源 HTML 150 KB，明细见 [`catalog/r20_page_image_additions.csv`](catalog/r20_page_image_additions.csv)），无影像记录降至 95 条；第二十一轮将 seq 2842（2024 上海化学）由高考直通车回忆版替换为 qingshuo 收录的 2024 上海化学空白试题 PDF（`papers/2024/SH/化学/上海化学-试题-p.pdf`，5 页、1,318,706 字节、无参考答案，PDF 文本层提取），移除旧 8 页 gztcc 水印图版，补入新 5 页干净页面影像（292,344 字节），`recalled_version` 10 → 9、`watermarked_source` 425 → 424，页数 1 → 5；明细见 [`catalog/r21_replacement_page_image_changes.csv`](catalog/r21_replacement_page_image_changes.csv)；其余补充卷（gaokzx/gztcc 等）、被替换文本卷与映射复用卷尚未批量附影像。
- 存储策略：2021–2026 年采用 100 dpi / 长边不超过约 1170 px / JPEG 品质 60；2008 年起沿用瘦身档 90 dpi / JPEG 品质 55（长边仍不超过约 1170 px）。当前累计 **3296 套、18533 页、1175.3 MB**（含第二十一轮 seq 2842 换源与净 -3 页，第二十轮 gaokzx seq 3337 补图 14 页，第十九轮高考直通车内嵌图版 16 套、217 页，第十八轮 gaokzx 整页图版 45 套、552 页，第十七轮 Jillax 历史记录 13 套、144 页，第十六轮 biabwish 无影像记录原卷 158 套、1,804 页，qingshuo 数学源 PDF 35 套、73 页，YLXDXX/web.crsnet.cn 学生版/重排对照物理 148 套、875 页、deekur/gaokaomath 历史数学源 PDF 351 套、1,048 页、deekur/gaokaophysics 历史物理源 PDF 40 套、236 页，以及 MuqueX/gaokao-geography 地理源 PDF 12 套、90 页）。其中 95 条无页面影像的纯文本记录（第二十二轮）、100 条含影像记录（第二十三轮批次 2）及 100 条含影像记录（第二十四轮批次 3）的 PDF/DOCX 已改用开源字体（Noto Serif SC / Noto Sans SC / ZCOOL XiaoWei）重建，累计 295 条；biabwish 2008–2026 基础卷已完成一轮页面影像覆盖；后续聚焦剩余 3,096 条含影像记录的字体迁移、补充卷、被替换/映射卷与插图裁剪/原位呈现方案；若仓库体积进一步接近托管平台软上限，可用脚本 `--dpi` / `--quality` 参数继续下调品质或仅保留图表页，并在本说明与校验报告中同步记录实际参数。
- 复现命令：`python work/add_original_page_images.py --years 2008,2009,2010,2011,2012,2013,2964,2015,2016,2017,2018,2019,2020 --dpi 90 --quality 55`、`python work/add_original_page_images.py --years 2021,2022,2023,2024,2025`、`python work/add_original_page_images.py --years 2026`（依赖 `upstream/biabwish` 原始 PDF，不随仓库分发），随后按构建流程重建对应 `seq` 的 MD/DOCX/PDF。

## 🧭 快速导航

| 想找什么 | 去哪里 |
| --- | --- |
| 按科目浏览全部试卷 | [`indexes/by-subject.md`](indexes/by-subject.md) |
| 按年份浏览（1952–2026） | [`indexes/by-year.md`](indexes/by-year.md) |
| 按省份/地区浏览，查看覆盖与缺口 | [`indexes/by-region.md`](indexes/by-region.md) |
| 一张表看全部 3391 套试卷 + 三格式链接 | [`indexes/full-catalog.md`](indexes/full-catalog.md) |
| 机器可读 CSV 目录 | [`catalog/papers.csv`](catalog/papers.csv) |
| 覆盖范围、缺失格与下一步补全 | [`docs/COVERAGE.md`](docs/COVERAGE.md) |
| 格式保真度、质检标记与已知问题 | [`docs/QUALITY.md`](docs/QUALITY.md) |
| 产物校验报告（逐卷检查、SHA-256、索引链接） | [`docs/VERIFICATION.md`](docs/VERIFICATION.md) |
| 全面独立审查报告（重复文本、残留水印、质检标记复核） | [`docs/AUDIT.md`](docs/AUDIT.md) · [`catalog/shared_text_groups.csv`](catalog/shared_text_groups.csv) · [`catalog/watermark_cleanup_report.csv`](catalog/watermark_cleanup_report.csv) |
| 数据来源、转换规则与致谢 | [`SOURCES.md`](SOURCES.md) |
| 版权与使用声明 | [`NOTICE.md`](NOTICE.md) |

### 精选直达（2026 / 2025 / 2024 全国卷）

- **2026 语文（新高考全国Ⅰ卷）** — [PDF](archive/语文/2026/全国/新高考全国Ⅰ卷/2026_语文_新高考全国Ⅰ卷.pdf) · [DOCX](archive/语文/2026/全国/新高考全国Ⅰ卷/2026_语文_新高考全国Ⅰ卷.docx) · [MD](archive/语文/2026/全国/新高考全国Ⅰ卷/2026_语文_新高考全国Ⅰ卷.md)
- **2026 数学（新高考全国Ⅰ卷）** — [PDF](archive/数学/2026/全国/新高考全国Ⅰ卷/2026_数学_新高考全国Ⅰ卷.pdf) · [DOCX](archive/数学/2026/全国/新高考全国Ⅰ卷/2026_数学_新高考全国Ⅰ卷.docx) · [MD](archive/数学/2026/全国/新高考全国Ⅰ卷/2026_数学_新高考全国Ⅰ卷.md)
- **2026 英语（新高考全国Ⅰ卷）** — [PDF](archive/英语/2026/全国/新高考全国Ⅰ卷/2026_英语_新高考全国Ⅰ卷.pdf) · [DOCX](archive/英语/2026/全国/新高考全国Ⅰ卷/2026_英语_新高考全国Ⅰ卷.docx) · [MD](archive/英语/2026/全国/新高考全国Ⅰ卷/2026_英语_新高考全国Ⅰ卷.md)
- **2026 生物（新高考全国Ⅰ卷）** — [PDF](archive/生物/2026/全国/新高考全国Ⅰ卷/2026_生物_新高考全国Ⅰ卷.pdf) · [DOCX](archive/生物/2026/全国/新高考全国Ⅰ卷/2026_生物_新高考全国Ⅰ卷.docx) · [MD](archive/生物/2026/全国/新高考全国Ⅰ卷/2026_生物_新高考全国Ⅰ卷.md)
- **2026 政治（新高考全国Ⅰ卷）** — [PDF](archive/政治/2026/全国/新高考全国Ⅰ卷/2026_政治_新高考全国Ⅰ卷.pdf) · [DOCX](archive/政治/2026/全国/新高考全国Ⅰ卷/2026_政治_新高考全国Ⅰ卷.docx) · [MD](archive/政治/2026/全国/新高考全国Ⅰ卷/2026_政治_新高考全国Ⅰ卷.md)
- **2026 地理（新高考全国Ⅰ卷）** — [PDF](archive/地理/2026/全国/新高考全国Ⅰ卷/2026_地理_新高考全国Ⅰ卷.pdf) · [DOCX](archive/地理/2026/全国/新高考全国Ⅰ卷/2026_地理_新高考全国Ⅰ卷.docx) · [MD](archive/地理/2026/全国/新高考全国Ⅰ卷/2026_地理_新高考全国Ⅰ卷.md)
- **2025 语文（新高考全国Ⅰ卷）** — [PDF](archive/语文/2025/全国/新高考全国Ⅰ卷/2025_语文_新高考全国Ⅰ卷.pdf) · [DOCX](archive/语文/2025/全国/新高考全国Ⅰ卷/2025_语文_新高考全国Ⅰ卷.docx) · [MD](archive/语文/2025/全国/新高考全国Ⅰ卷/2025_语文_新高考全国Ⅰ卷.md)
- **2025 数学（新高考全国Ⅰ卷）** — [PDF](archive/数学/2025/全国/新高考全国Ⅰ卷/2025_数学_新高考全国Ⅰ卷.pdf) · [DOCX](archive/数学/2025/全国/新高考全国Ⅰ卷/2025_数学_新高考全国Ⅰ卷.docx) · [MD](archive/数学/2025/全国/新高考全国Ⅰ卷/2025_数学_新高考全国Ⅰ卷.md)
- **2025 英语（新高考全国Ⅰ卷）** — [PDF](archive/英语/2025/全国/新高考全国Ⅰ卷/2025_英语_新高考全国Ⅰ卷.pdf) · [DOCX](archive/英语/2025/全国/新高考全国Ⅰ卷/2025_英语_新高考全国Ⅰ卷.docx) · [MD](archive/英语/2025/全国/新高考全国Ⅰ卷/2025_英语_新高考全国Ⅰ卷.md)

## 📁 目录结构

```text
gaokao-exam-archive/
├── archive/                      # 试卷正文（按科目优先分类）
│   └── <科目>/<年份>/<地区>/<卷种>/
│       ├── <年份_科目_卷种>.pdf    # 可检索文本 PDF（A4 重排；累计 295 条记录嵌开源 Noto Serif SC/Noto Sans SC/ZCOOL XiaoWei 子集，其余 3,096 条嵌宋体/黑体/楷体子集；部分记录页末内嵌原卷页面影像）
│       ├── <年份_科目_卷种>.docx   # 可编辑文本 DOCX（A4、累计 295 条用 Noto Serif SC/Noto Sans SC/ZCOOL XiaoWei，其余 3,096 条用旧宋体/黑体/楷体、PAGE 域、表格；部分记录页末内嵌原卷页面影像）
│       ├── <年份_科目_卷种>.md     # 可检索 Markdown（YAML 元数据 + 同源文本 blocks + 可选 assets/ 图片链接）
│       └── assets/                 # 可选：原卷页面灰度影像（2008–2026 年；MD 相对链接、DOCX/PDF 内嵌）
├── catalog/                      # papers.csv、覆盖矩阵、缺口清单、统计、质检报告、SHA-256
├── indexes/                      # 按科目 / 按年份 / 按地区 / 完整目录
├── docs/                         # COVERAGE.md、QUALITY.md、VERIFICATION.md、AUDIT.md
├── tools/                        # 可复现构建脚本（00 拉取 → 01 目录 → 01b 历史卷 OCR → 02 生成文字三格式 → 03 汇总 → 04 索引 → 05 校验 → 06 语料审查）
├── SOURCES.md                    # 来源、提交版本、转换规则、后续补全参考项目
├── NOTICE.md                     # 版权、免责与侵权处理
└── LICENSE                       # 脚本与原创元数据 MIT；试卷内容版权归原权利人
```

示例：

```text
archive/数学/2025/全国/新高考全国Ⅰ卷/
├── 2025_数学_新高考全国Ⅰ卷.pdf
├── 2025_数学_新高考全国Ⅰ卷.docx
└── 2025_数学_新高考全国Ⅰ卷.md

archive/物理/1952/全国/全国卷/
├── 1952_物理_全国卷.pdf
├── 1952_物理_全国卷.docx
└── 1952_物理_全国卷.md
```

## 📄 三种格式

| 格式 | 形态 | 说明 |
| --- | --- | --- |
| **PDF** | 可检索文本 PDF（部分附原卷页面影像） | 由文本 blocks 通过 ReportLab 排版：A4、默认 Noto Serif SC 正文/Noto Sans SC 标题/ZCOOL XiaoWei 提示（开源字体子集嵌入；累计 295 条已迁移，其余 3,096 条仍为宋体/黑体/楷体）、页眉页脚、`第 X 页 / 共 Y 页`、Markdown 表格转真实表格；**文字可选、可搜、可复制**；2008–2026 年部分基础卷页末内嵌原卷页面灰度影像。 |
| **DOCX** | 可编辑文本 Word（部分附原卷页面影像） | 与 PDF 同源的 `python-docx` 文档：A4、Noto Serif SC 正文/Noto Sans SC 标题/ZCOOL XiaoWei 提示（累计 295 条已迁移，其余 3,096 条仍为宋体/黑体/楷体字体名）、页眉页脚与 PAGE/NUMPAGES 域、真实表格；**段落与文字可直接编辑**；2008–2026 年部分基础卷页末内嵌原卷页面影像。 |
| **MD** | 可检索 Markdown（可链接原卷页面影像） | 与 PDF/DOCX 同源的文本：YAML 元数据（年份/科目/地区/卷种/原卷页数/来源链接/质检标记）、`### 第 N 页` 分页标记、表格与小标题；有页面影像处以相对路径链接 `assets/`；可直接 `grep`、喂给 AI 或做版本管理。 |

> **三者同源、文本与影像互补**：每套试卷的 MD、DOCX、PDF 由同一份解析后的文本 blocks 生成；2008–2026 年部分基础卷另附从上游原卷 PDF 渲染的页面影像（位于对应页末），用于对照插图、地图、实验图、化学结构式与原卷版式。头部保留 `source_url` 可核对上游原卷。补充卷、被替换文本卷与映射复用卷目前仍以纯文字重排为主，公式、上下标、图形题的文字由 OCR/文本层产生，可能有错漏（见 [`docs/QUALITY.md`](docs/QUALITY.md)）。

## ✅ 覆盖范围与已知缺口（诚实说明）

- **2008–2026 九科**：覆盖矩阵 5301 格中已覆盖 **5181 格（97.74%）**（原始上游有效覆盖 4,935 格 + 本轮补充 226 格 + 共用卷映射 20 格），另有仅解析 0 格、缺失/占位 **120 格（2.26%）**。剩余缺口按科目：语文 24、英语 25、化学 14、生物 14、政治 18、历史 15、地理 10；主要集中在 2008–2011 年早期地方卷（辽宁/安徽/福建/江西/湖北/重庆/宁夏等）及 2018–2023、2026 年部分自主命题选考科目（政治、化学、生物、英语、历史、地理）。逐格清单见 [`catalog/missing_or_partial.csv`](catalog/missing_or_partial.csv)。
- **1952–2007**：收录数学 351 套、物理 157 套，以及本轮补充的 **2006–2007 四川/重庆文科综合地理部分 4 套**；其余科目早期试卷在公开开源整理中高度分散，尚未纳入本版本，欢迎按 `SOURCES.md` 第 4 节线索贡献。
- **答案/评分细则/听力**：当前以完整试卷文本为主，未系统收录答案、评分细则与英语听力音频（MuqueX 地理补充与 deekur 物理文本层中自带的部分答案/解析随文保留）。
- **原卷/源 PDF 页面影像覆盖范围**：目前 **3,296 套 / 18,533 页 / 约 1,175.3 MB**（biabwish 2008–2026 基础卷 2,477 套 / 13,483 页 + 第十六轮 biabwish 无影像记录原卷 158 套 / 1,804 页 + YLXDXX/web.crsnet.cn 学生版物理 30 套 / 194 页 + 1952–2007 历史物理学生版重排对照 118 套 / 681 页 + deekur/gaokaomath 历史数学源 PDF 351 套 / 1,048 页 + deekur/gaokaophysics 历史物理源 PDF 40 套 / 236 页 + MuqueX/gaokao-geography 地理源 PDF 12 套 / 90 页 + qingshuo 数学源 PDF 35 套 / 73 页 + 第十七轮 Jillax 历史 12 套源 PDF / 135 页与 1 套公开图版 HTML / 9 页 + 第十八轮 gaokzx 整页图版 45 套 / 552 页 + 第十九轮高考直通车文章内嵌图版 16 套 / 217 页 + 第二十轮 gaokzx seq 3337 整页图版 14 页；第二十一轮 seq 2842 换源为 qingshuo 空白 PDF 5 页，旧 gztcc 8 页已移除），在对应页末或文末附灰度页面影像，用于对照插图、地图、实验装置图、化学结构式与版式；仍有 **95 条**目录记录为纯文字重排（地理 27、历史 19、化学 12、生物 12、政治 11、数学 6、语文 5、英语 3），这些信息需通过 `source_url` 查看上游原卷。历史物理 118 套为 YLXDXX 学生版重排版对照影像、40 套为 deekur/gaokaophysics 同源 PDF 页面影像，历史数学 351 套为 deekur/gaokaomath 同源 PDF 页面影像，地理 12 套为 MuqueX/gaokao-geography 源 PDF 页面影像，第十六轮 158 套 biabwish 与 35 套 qingshuo 为同源 PDF 页面影像，第十七轮 13 套为 Jillax 历史源 PDF/公开图版页面影像，第十八轮 45 套为 gaokzx 文章页整页图版，第十九轮 16 套为高考直通车文章内嵌整页/题解图版（含平台水印），第二十轮 1 套为 gaokzx 补图并更正 seq 3337 页数，第二十一轮 seq 2842 为 qingshuo 空白源 PDF 替换回忆版；均保留原文本。
- **质量标记**：自动检测＋2026-12-18 独立复核后，共标记解析版/含答案与解析 **24 条**（`analysis_version`）、回忆/回忆整理 **9 条**（`recalled_version`，第二十一轮移除 2024 上海化学后减 1 条）、来源页面/OCR 水印 **424 条**（`watermarked_source`，第十九轮新增 16 条、第二十一轮移除 1 条）、标题年份与目录年份不一致 **0 条**；原补标的 **363 条** `ocr_watermark_residue` 已于同日第二轮全部清理正文水印并重建三格式，当前残留 **0 条**。全部记录见 [`catalog/quality_report.csv`](catalog/quality_report.csv)、清理明细 [`catalog/watermark_cleanup_report.csv`](catalog/watermark_cleanup_report.csv)，说明见 [`docs/QUALITY.md`](docs/QUALITY.md) 与 [`docs/AUDIT.md`](docs/AUDIT.md)。这些标记是复核提示，不代表已替换或已核验。补充试卷的来源与 partial/未核验/图版 OCR 等标记见 [`catalog/supplements.csv`](catalog/supplements.csv)。
- **已替换修复**：已将 2 套原标记为回忆版的试卷（**2024 上海数学**、**2025 福建物理**）替换为 qingshuo 收录的完整文本；将 **8 套原标记为回忆版/误标的试卷**替换为学科网单卷分析试题卡片文本（2025 北京化学、2025 浙江化学、2026 江苏化学、2026 浙江化学、2026 福建生物/新高考全国Ⅰ卷、2026 云南历史/新高考全国Ⅱ卷、2026 福建历史、2026 广西地理/新高考全国Ⅱ卷）；将 **3 套原年份误标的 2021 语文卷**（2021 全国乙卷、2021 新高考全国Ⅱ卷、2021 浙江卷）替换为高考直通车正确年份文本；将 **2020 上海语文**（原文件实为 2019 上海春季语文）替换为教习网预览文本；将 **2011 浙江物理**（原文件实为 2010 浙江理综物理）、**2023 上海历史**、**2023 上海物理**替换为含完整试题的来源文本；将 **2024 上海化学、2024 上海地理、2025 上海化学** 3 套水印 OCR 回忆版替换为高考直通车较清晰的回忆版文本（保留 `recalled_version`，清除 `watermarked_source`）；将 **2019 江西语文、2020 安徽语文** 两个误配本地文件格改为复用新课标全国Ⅰ卷文本；将 **6 套原解析版数学卷**替换为 LaTeX/结构化试题文本。2026-12-18 审查又为 17 条含答案/解析的来源补加 `analysis_version`、为 3 条回忆版补加 `recalled_version`、为 363 条文本水印残留补加 `ocr_watermark_residue`；同日第二轮已清理该 363 条正文水印并重建 MD/DOCX/PDF、`ocr_watermark_residue` 清零；第三轮将 **2023 上海物理**（高考直通车解析版）替换为 YLXDXX/gaokao-physics-archive 的 LaTeX 学生版（空白卷，无参考答案）及 web.crsnet.cn 学生版 PDF 渲染的 6 页原卷页面影像，正文取自 LaTeX 排版 PDF 文本层（非 OCR）；第四轮为 **29 条物理补充/替换卷**（2008–2011 地方理综、2024–2026 天津/福建/重庆/贵州/浙江/北京/上海/海南/广西等）补入 188 页 web.crsnet.cn 学生版原卷页面影像（约 13.4 MB），逐条重建并校验通过；第五轮为 **118 套 1952–2007 历史物理卷**（去重 116 份学生版 PDF）补入 681 页 web.crsnet.cn 学生版重排版对照影像（约 46.8 MB），保留原 OCR 文本与原卷页数，逐条重建并校验 0 错误（见 [`catalog/crs_history_page_image_additions.csv`](catalog/crs_history_page_image_additions.csv)）；第六轮为 **73 套 1952–2007 历史数学卷**补入 deekur/gaokaomath 源 PDF 页面影像 321 页（约 19.3 MB），保留原文本与原卷页数，逐条重建并校验 0 错误（见 [`catalog/deekur_math_page_image_additions.csv`](catalog/deekur_math_page_image_additions.csv)）；第七轮继续补入 **51 套**历史数学源 PDF 页面影像 98 页（约 8.6 MB：11 套为上一轮未下完的 ≤500 KB 小档、40 套为 500–525 KB 中等档），保留原文本与原卷页数，逐条重建并校验 0 错误（见 [`catalog/deekur_math_page_image_additions_r7.csv`](catalog/deekur_math_page_image_additions_r7.csv)）；第八轮改用 git 稀疏检出（`--filter=blob:none --no-checkout --depth 1` + `sparse-checkout set`）一次获取 **120 套 525–542 KB 档**历史数学源 PDF（64.73 MB、227 页），渲染 21.8 MB 页面影像并逐条重建校验 0 错误（见 [`catalog/deekur_math_page_image_additions_r8.csv`](catalog/deekur_math_page_image_additions_r8.csv)）；第九轮继续通过 git 稀疏检出（配合 `http.version=HTTP/1.1`）获取 **60 套 543–726 KB 档**源 PDF（36.22 MB、122 页），渲染 12.4 MB 页面影像并逐条重建校验 0 错误（见 [`catalog/deekur_math_page_image_additions_r9.csv`](catalog/deekur_math_page_image_additions_r9.csv)）；第十轮因 git 整包拉取剩余大档遇 `early EOF`，改用 GitHub Git Blobs API（raw 媒体类型）逐文件取回 **27 套**（62.28 MB、139 页；仍余 20 套约 94.8 MB 待后续），渲染 8.2 MB 页面影像并逐条重建校验 0 错误（见 [`catalog/deekur_math_page_image_additions_r10.csv`](catalog/deekur_math_page_image_additions_r10.csv)）；第十一轮以 Git Blobs API 取回 **13 套**（54.56 MB、97 页），渲染 6.5 MB 页面影像并逐条重建校验 0 错误（见 [`catalog/deekur_math_page_image_additions_r11.csv`](catalog/deekur_math_page_image_additions_r11.csv)）；第十二轮取回 **6 套**（34.80 MB、37 页），渲染 3.7 MB 页面影像并逐条重建校验 0 错误（见 [`catalog/deekur_math_page_image_additions_r12.csv`](catalog/deekur_math_page_image_additions_r12.csv)）；第十三轮以 HTTP Range 分块下载（21 块 ×256 KB，8 并发）取回最后 **1 套** seq 94（1977 陕西数学，5.46 MB），渲染 0.34 MB 页面影像并逐条重建校验 0 错误（见 [`catalog/deekur_math_page_image_additions_r13.csv`](catalog/deekur_math_page_image_additions_r13.csv)），历史数学 351/351 全部完成；第十四轮以 Git Blobs API 取回剩余 **40 套** deekur/gaokaophysics 历史物理源 PDF（58.32 MB、236 页），渲染 12.8 MB 页面影像并逐条重建校验 0 错误（见 [`catalog/deekur_physics_page_image_additions_r14.csv`](catalog/deekur_physics_page_image_additions_r14.csv)），物理 530/530 全部完成；第十五轮由 MuqueX/gaokao-geography 源 PDF 渲染 **12 套地理卷** 90 页页面影像（28.38 MB 源 PDF，渲染 6.7 MB），逐条重建校验 0 错误（见 [`catalog/muque_geo_page_image_additions_r15.csv`](catalog/muque_geo_page_image_additions_r15.csv)），并更正上一轮无影像科目分类笔误；第十六轮通过 raw 分块与 GitHub Git Blobs API 取回 **158 套 biabwish 无影像记录原卷 PDF**（44.36 MB、1,804 页）与 **35 套 qingshuo 数学源 PDF**（17.40 MB、73 页），渲染 **141.9 MB** 页面影像（biabwish 135.0 MB + qingshuo 6.9 MB），逐条重建校验 193/193 0 错误（见 [`catalog/r16_page_image_additions.csv`](catalog/r16_page_image_additions.csv)），无影像记录 363 → **170 条**；第十七轮从 Jillax/gaokao-history-papers 取回 12 套历史源 PDF（47.17 MB、135 页）并解析 1 套公开图版 HTML 内嵌 9 页整页 PNG，为 13 条历史记录补入 144 页页面影像（约 18.4 MB），逐条重建校验 0 错误（见 [`catalog/r17_page_image_additions.csv`](catalog/r17_page_image_additions.csv)），无影像记录降至 157 条；第十八轮从 gaokzx.com 北京高考在线 45 篇文章页提取 552 张整页图版（源图长边缩放至 ≤1170 px 并转灰度 JPEG 品质 60，源 HTML 6.65 MB，渲染 45.9 MB），为 45 条记录补入页面影像，逐条重建校验 0 错误（见 [`catalog/r18_page_image_additions.csv`](catalog/r18_page_image_additions.csv)），无影像记录降至 112 条；另有 1 条 gaokzx 记录（2024 政治江西，文章 14 张图版、目录 15 页）暂未纳入；第十九轮从高考直通车（app.gaokaozhitongche.com）16 条记录的文章正文提取 217 张内嵌整页/题解图版，缩放转灰度 JPEG（约 17.8 MB，源 HTML 1.79 MB），逐条重建校验 0 错误（见 [`catalog/r19_page_image_additions.csv`](catalog/r19_page_image_additions.csv)），无影像记录降至 96 条，并为这 16 条补标 `watermarked_source`（409 → 425）；第二十轮核对 seq 3337（2024 政治江西）原卷页脚“第14页/共14页”与文章 14 张图版，将 pages 15 → 14 更正并补入 14 页页面影像（约 1.43 MB，源 HTML 150 KB），逐条重建校验 0 错误（见 [`catalog/r20_page_image_additions.csv`](catalog/r20_page_image_additions.csv)），无影像记录降至 95 条，原卷页数合计 25,092 → 25,091；第二十一轮将 2024 上海化学（seq 2842）由高考直通车回忆版替换为 qingshuo 收录的 5 页空白试题 PDF（无参考答案，文本层提取），移除旧 8 页带水印图版并补入 5 页干净页面影像，`recalled_version` 10 → 9、`watermarked_source` 425 → 424，pages 1 → 5（原卷页数合计 25,091 → 25,095）。当前仍需重点复核的解析/含解析卷 24 条当前仍需重点复核的解析/含解析卷 24 条、回忆版 10 条（含 2026 上海生物、贵州政治、贵州地理等不完整回忆版），历史遗留问题见 `docs/QUALITY.md`。
- **为什么不能声称「百分之百有史以来全部」？** 1966–1976 年高考停招无卷；部分早期地方卷、副题/预选卷、2024–2026 部分选考卷在公开网络中没有可靠完整原卷；1977 年前部分科目原件散佚。本仓库以**可追溯、可复现、尽可能全**为原则，明确列出覆盖矩阵与缺口，并持续补全。

## 🔍 质检标记速查

`catalog/papers.csv` 的 `quality_flags` 字段（分号分隔，空为无自动标记）：

- `title_year_YYYY`：首页标题明确写出的年份为 YYYY，与目录年份不一致（例如目录 2019 年下的文件实为 2016 年卷）。
- `analysis_version`：含「参考答案与试题解析 / 答案与解析 / 解析版」等答案与解析，为解析版或含答案卷而非空白原卷（共 24 条，含本轮复核补标的 17 条补充/替换来源，第三轮替换 2023 上海物理后减 1 条）。
- `recalled_version`：标题/说明含「回忆（版）」或基于考生回忆整理，非完整官方原卷（共 9 条；原 10 条，第二十一轮替换 seq 2842 2024 上海化学后减 1 条；此前复核补标 2023 上海地理、2026 上海地理、2026 上海数学）。
- `watermarked_source`：上游原卷/OCR 首页出现学科网、雪山学社、微信公众号等水印（共 424 条，其中第十九轮新增 16 条高考直通车内嵌图版，第二十一轮替换 seq 2842 后移除 1 条）。
- `ocr_watermark_residue`：正文文本中仍残留 `[来源:学科网…]`、`雪山学社`、公众号名等 OCR 水印片段；2026-12-18 第二轮已对原 363 条全部清理并重建 MD/DOCX/PDF，当前 **0 条**（清理前后 SHA-256 见 `catalog/watermark_cleanup_report.csv`）。
- `source_uncertain` / `region_unknown`：历史卷来源存疑或地区不明。
- `choice_section_note`：历史文件名含选做/文理选做说明。
- `supplement`：本轮补充试卷（同时带有 `qingshuo_curated` / `muque_verified_full` / `supplement_partial_or_unverified_source` / `pre2008_geo_partial_source` / `jillax_catalog` / `jillax_image_ocr_source` / `gaokzx_catalog` / `gaokzx_image_ocr_source` / `renrendoc_catalog` / `renrendoc_text_source` / `scsqw_catalog` / `scsqw_text_source` / `gztcc_catalog` / `gztcc_text_source` / `gztcc_image_ocr_source` / `zujuan_catalog` / `zujuan_text_source` / `sohu_catalog` / `sohu_text_source` / `zxxk_catalog` / `zxxk_text_source` / `deekur_physics_textlayer` 等来源/质量标记）。

## 🛠️ 复现与更新

```bash
pip install -r requirements.txt
python tools/00_fetch_upstream.py              # 拉取上游 PDF/OCR 元数据（不随仓库分发）
python tools/01_build_catalog.py               # 整合上游元数据 + 历史卷，生成 work/records.json 与 catalog
python tools/02_ocr_hist_scans.py --workers 10 # 历史纯扫描卷 OCR（1977 等约 170 套，本版已全部完成）
python tools/02_build_text_formats.py --workers 8  # 生成全部 MD / DOCX / PDF（内嵌/链接已有原卷页面影像）
python tools/03_finalize_catalog.py            # 合并构建状态、页数、字符数、体积与统计
python tools/04_build_indexes.py               # 生成 README、indexes/、docs/COVERAGE.md、docs/QUALITY.md
python tools/05_verify.py                      # 校验 3×3391 个产物、文本层、页面影像引用/内嵌计数、MD 与链接
python tools/06_audit_corpus.py                # 独立语料审查（MD 规范化查重、水印残留、页码/元数据一致性）
```

> 注：`00–05` 流水线对应 2026-12-17 的主体重建；223 条补充/替换卷与 2477 套基础卷页面影像、1 套 YLXDXX 学生版页面影像由后续补全脚本并入最终目录（脚本未随仓库保留），`catalog/papers.csv`、`catalog/supplements.csv` 与 `docs/AUDIT.md` 记录了逐卷来源与复核结果。

上游原始数据放在 `upstream/`（已 gitignore，不随仓库分发）：`upstream/biabwish`（biabwish/gaokao-papers-index @ `6246d6d`）与 `upstream/deekur`（deekur 两个仓库 2007 年及以前 PDF），仅用于文本提取与 2008–2026 年页面影像渲染；**仓库本身不存放上游整份扫描 PDF，仅在各卷 `assets/` 中存放从原卷 PDF 渲染的页面灰度 JPEG**。

## 🙏 来源与致谢

- **2008–2026 九科原卷 OCR 文本与元数据**：[biabwish/gaokao-papers-index](https://github.com/biabwish/gaokao-papers-index)（主库 2,662 套、覆盖矩阵与缺口审计）。
- **1952–2007 数学 / 物理文本来源**：[deekur/gaokaomath](https://github.com/deekur/gaokaomath)、[deekur/gaokaophysics](https://github.com/deekur/gaokaophysics)（文本层提取 + RapidOCR）。
- **本轮补全来源**：[qingshuo/China-Gaokao-Papers-Collection](https://github.com/qingshuo/China-Gaokao-Papers-Collection)、[MuqueX/gaokao-geography](https://github.com/MuqueX/gaokao-geography)、[Jillax/gaokao-history-papers](https://github.com/Jillax/gaokao-history-papers)、[deekur/gaokaophysics](https://github.com/deekur/gaokaophysics) 2008–2026 物理卷；逐卷见 [`catalog/supplements.csv`](catalog/supplements.csv)。
- 其他可补全来源与社区项目见 [`SOURCES.md`](SOURCES.md)。

## ⚖️ 版权与免责声明

本项目为**非官方**教育研究资料归档。高考真题、答案及评分标准的著作权归各命题机构、教育考试院、出版单位等原权利人所有；本仓库仅作学习、教学研究与史料保存之用，**不得用于商业用途**。`LICENSE` 中的 MIT 许可仅覆盖本仓库原创的构建脚本、目录结构、索引与说明文字，不覆盖试卷原文及转换内容。若权利人认为内容侵权，请通过 GitHub Issues 联系删除。完整声明见 [`NOTICE.md`](NOTICE.md)。

# 全面独立审查报告（2026-12-18）

> 审查对象：[`JackPeng-Coder/gaokao-exam-archive`](https://github.com/JackPeng-Coder/gaokao-exam-archive) `main` 分支，基线提交 `716c20c`（2026-12-17，3,391 条目录记录 / 约 2.60 GB 产物）。
> 审查目标：在不破坏既有三格式产物的前提下，独立核对「目录—文件—哈希—链接」一致性，复核质检标记与重复口径，量化 OCR/水印/缺口等残余问题，并修正可在元数据层安全修复的缺陷。
> 复现：`python tools/06_audit_corpus.py --output catalog/audit_corpus_report.json`；审查明细见 [`catalog/audit_corpus_report.json`](../catalog/audit_corpus_report.json)、[`catalog/audit_sample_checks.csv`](../catalog/audit_sample_checks.csv)、[`catalog/shared_text_groups.csv`](../catalog/shared_text_groups.csv)。

## 1. 结论摘要

| 检查项 | 结果 |
| --- | --- |
| 目录记录 | 3,391 条（1952–2026，九科；年份 1966–1976 停招无卷） |
| 规范化正文去重 | **2,735 份不同文本**；656 条为 120 组正文完全相同的跨省/共用卷副本 |
| 2008–2026 覆盖矩阵 | 5,181/5,301 格（97.74%）；缺失/占位 120 格（missing 116、placeholder 4） |
| 全部 MD 复核 | 3,391/3,391 个 MD 通过 SHA-256 与大小核对（基线清单）；0 缺失、0 不符 |
| 二进制抽样复核 | 41 条记录 ×（PDF+DOCX+MD）= 123 个文件，SHA-256 全部与清单一致；0 错误（[明细](../catalog/audit_sample_checks.csv)） |
| YAML 元数据与目录一致性 | year / subject / area / paper_type / quality_flags / source_url 全部一致（修订并同步 MD 前置元数据后 0 不符） |
| 页码标记 | 3,391/3,391 条均有 `### 第 1 页` 且页号从 1 连续递增；0 异常 |
| MD 图片引用 | 13,483 条引用，与目录 `pdf_images` 逐条一致，0 不符 |
| 既有产物级校验（基线 `05_verify.py`） | 3,391/3,391 PDF/DOCX/MD 通过；产物错误 0；索引链接 41,342 条、失效 0（基线快照） |
| 审查后相对链接复核 | **41,400 条链接、失效 0 条**（基于审查更新后的目录/文档树、新增审查/清理文件；覆盖 README、索引、各科 README 与 docs） |
| 审查补标 | `analysis_version` 8 → **25**；`recalled_version` 7 → **10**；新增 `ocr_watermark_residue` **363** |
| 审查期间内容改动（第一轮） | **未改动任何试卷正文或 PDF/DOCX 二进制**；仅更新 382 个 MD 的 YAML `quality_flags` 行及对应哈希/体积（正文、图片引用、PDF/DOCX 均不变） |
| 第二轮水印清理重建（2026-12-18） | 清理 **363 条**正文水印并重建 **1,089 个** MD/DOCX/PDF；`ocr_watermark_residue` 363 → **0**；重建产物用 `05_verify.check_one` 逐条复核 **0 错误**；全量 3,391 个 MD 哈希复核 **0 不符**（见第 9 节与 [`catalog/watermark_cleanup_report.csv`](../catalog/watermark_cleanup_report.csv)） |

**总体判断**：作为「文本可检索 + 原卷页面影像对照」的归档库，目录、三格式产物、哈希与索引整体自洽，覆盖口径与已知缺口披露较充分；但不应声称「100% 收录所有高考卷」或「3,391 份内容互异的独立试卷」。第二轮清理后，当前主要残余问题为：① 2008–2011 年 109 格及 2018–2023/2026 年 11 格缺口；② 来源页面影像上的水印仍无法靠文本清洗去除（409 条 `watermarked_source`）；③ 914 条目录记录无原卷页面影像（多为补充卷），且 OCR 公式/图表错漏，纯文本重排不等于“完美文字版”；④ **24 条**为解析版或含答案/解析（2023 上海物理已于第三轮替换为空白学生版，见第 10 节）、10 条为回忆整理版，不能当作空白原卷使用。

## 2. 审查方法与证据

1. **全量 MD 抓取核对**：从 `main` 原始地址抓取全部 3,391 个 `.md`（47.9 MB），逐文件计算 SHA-256 与字节数，与 `catalog/artifact_checksums.csv` 比对：3,391/3,391 一致。
2. **二进制分层抽样**：固定随机种子 `20261218` 随机抽取 18 条，另加入 23 条边界/高风险记录（最早年份、水印、解析版、回忆版、2026 替换/补充卷、最短正文等），共 41 条；抓取每条 PDF/DOCX/MD 并计算 SHA-256，用 PyMuPDF 打开/渲染 PDF、检查页数与内嵌图片数，用 zipfile 检查 DOCX OOXML、页脚与媒体文件。结果：41/41 全部通过，0 个哈希不符；逐条结果见 [`catalog/audit_sample_checks.csv`](../catalog/audit_sample_checks.csv)。
3. **全量语料审查**（`tools/06_audit_corpus.py`）：解析全部 3,391 个 MD 的 YAML、页码、图片引用与正文；计算规范化正文 SHA-1 指纹（去空白、Markdown 标记、图片链接）查重；用独立正则复核解析版/回忆版/水印残留。
4. **目录与文档交叉核对**：将 `papers.csv`、`quality_report.csv`、`supplements.csv`、`coverage_matrix.csv`、`missing_or_partial.csv`、`stats.json`、`artifact_checksums.csv` 与 README/COVERAGE/QUALITY 中的口径逐项核对。
5. **缺口可补性抽查**：检索公开来源与高考直通车站点（其 sitemap 覆盖 4,544 个 `/newsexam/pc/` 页面），核对 2026 年缺口科目。未发现可靠的完整原卷；部分搜索结果明显为 AI 生成/模拟题或旧卷伪标，未纳入仓库。

## 3. 重复副本与计数口径（重要）

按规范化正文比对，3,391 条目录记录仅对应 **2,735 份不同文本**；**656 条**（120 组）为正文逐字相同的副本，2023–2026 年亦有 41 组。这些副本来自上游将同一份全国卷/跨省卷按省份分别保存（例如 2012 年全国卷被分别保存为云南/内蒙古/吉林/宁夏/山西/新疆/河北/河南/海南/黑龙江等），本库为保持与上游省级目录及覆盖矩阵一一对应而原样保留。

| 年份 | 目录记录 | 不同文本 | 重复副本 |
| ---: | ---: | ---: | ---: |
| 2008 | 205 | 118 | 87 |
| 2009 | 204 | 118 | 86 |
| 2010 | 216 | 125 | 91 |
| 2011 | 239 | 114 | 125 |
| 2012 | 279 | 136 | 143 |
| 2013 | 139 | 137 | 2 |
| 2014 | 146 | 145 | 1 |
| 2015 | 130 | 130 | 0 |
| 2016 | 85 | 85 | 0 |
| 2017 | 80 | 80 | 0 |
| 2018 | 77 | 77 | 0 |
| 2019 | 79 | 77 | 2 |
| 2020 | 91 | 90 | 1 |
| 2021 | 118 | 118 | 0 |
| 2022 | 119 | 119 | 0 |
| 2023 | 148 | 123 | 25 |
| 2024 | 179 | 144 | 35 |
| 2025 | 174 | 145 | 29 |
| 2026 | 171 | 142 | 29 |
| **2008–2026 合计** | **2,879** | **2,223** | **656** |
| 1952–2007 | 512 | 512 | 0 |
| **全库合计** | **3,391** | **2,735** | **656** |

**审查修订**：在 `catalog/papers.csv` 新增 `text_fingerprint`（规范化正文 SHA-1 前 12 位）与 `same_text_as`（同文本组代表序号）；新增 `catalog/shared_text_groups.csv` 列出 120 组逐条成员；README/COVERAGE/QUALITY/SOURCES 的「独立试卷」一律改为「目录记录 / 不同文本」双口径。未删除副本，以免破坏省级目录与覆盖格的对应关系。

## 4. 质检标记复核与修订

### 4.1 解析版/含解析（`analysis_version`：8 → 25；第三轮替换后当前 24）

> 2026-12-18 第三轮已将 `2682`（2023 物理上海）由高考直通车解析版替换为 YLXDXX LaTeX 学生版空白卷（无参考答案），`analysis_version` 当前为 **24 条**；详见第 10 节。

原 `analysis_version` 仅 8 条，独立审查在正文前 800 字发现另有 **17 条**明确含「答案与解析 / 解析版 / 详细解析 / 参考答案与解析」，其中既有上游原卷，也有 2024–2026 年补充/替换来源（学科网单卷分析、人人文库预览、高考直通车网页文本）。已全部补标 `analysis_version`：

- 上游/替换来源：`1037`（2010 政治广东）、`1192`（2011 物理浙江）、`1265`（2011 政治广东）、`1374`（2012 数学江西）、`2682`（2023 物理上海）。
- 2025–2026 学科网单卷分析替换卷：`2974`（2025 化学北京）、`2985`（2025 化学浙江）、`3100`（2026 化学江苏）、`3103`（2026 化学浙江）、`3111`（2026 生物新高考Ⅰ）、`3143`（2026 历史新高考Ⅱ）、`3144`（2026 历史福建）、`3157`（2026 地理新高考Ⅱ）。
- 2023–2025 补充来源：`3371`（2025 英语上海）、`3373`（2025 化学广西）、`3391`（2024 英语上海）、`3392`（2023 生物上海）。

### 4.2 回忆整理版（`recalled_version`：7 → 10）

补标 3 条明确标注或说明为「回忆版」的记录：`3177`（2023 地理上海）、`3191`（2026 地理上海）、`3246`（2026 数学上海，正文标题即含「回忆版」）。另有 2 条仅在「替换说明」中提及原文件为回忆版、现正文已替换完整（`2682`、`3271`），经核对不补标。当前 `recalled_version` 共 10 条：2024/2025 上海化学与地理 4 条、2026 上海生物/贵州政治/贵州地理 3 条，以及上述 3 条。

### 4.3 正文水印残留（新增 `ocr_watermark_residue`：363 条）

用可识别的 OCR 水印清理规则（在内存中试运行，不改正文）扫描全库，**363 条记录**的正文仍含可清除水印片段（共约 1.6 万字符），其中 145 条已有 `watermarked_source`、218 条此前未标记；354 条附有页面影像、9 条为纯文本。典型残留：

- 来源标注：`[来源:学科网]`、`[来源:学科网ZXXK]`、`[来源:Zxxk.Com]`、`[来源:学.科.网]`、`[来源:学|科|网Z|X|X|K]`、`[from:www.xk100.com]` 等（约 219 条记录）；
- 公众号印记：`众号：雪山学社`、`公众号·晚风2025`、`公众号·海豹智慧`、`公众号·启智物理`、`公众号·智慧物理学习`、`公众号·派哥历史`、`公众号：语文教与学`、`微信公众号 浙教视野`、`微信搜《高三答案公众号》获取全科` 等；
- 站点/版权印记：`高考资源网`、`21世纪教育网`、`全品高考网`、`菁优网`、`小红书号:…`、`源头学子 http://www.wxckt.cn`、`榆林教学网`、`高考直通车试题免费下载`、2009 上海政治卷的 `www.zhenti.com / www.ckones.com` 前缀等。

**第一轮处理**：补标 `ocr_watermark_residue` 并同步 382 个 MD 的 YAML `quality_flags` 行（当时正文未动）。

**第二轮处理（已完成）**：同日对全部 363 条清理正文并重建 MD/DOCX/PDF（见第 9 节）；`ocr_watermark_residue` 已清零，逐卷记录见 [`catalog/watermark_cleanup_report.csv`](../catalog/watermark_cleanup_report.csv)。页面影像上的水印仍无法通过文本清洗去除，故 `watermarked_source` 409 条保留。

### 4.4 其他标记

- `title_year_mismatch`：0（审查未发现标题年份与目录年份不一致）。
- `watermarked_source`：409 条（来源页面/OCR 首页水印；第一轮曾与 `ocr_watermark_residue` 重叠 145 条，第二轮已清除后者的 363 条标记，409 条本身保留）。
- `source_uncertain` 1 条（`19`，1958 数学安徽）、`region_unknown` 1 条（`14`，1958 数学全国）、`choice_section_note` 1 条（`128`，1978 数学全国）：与基线一致，属历史来源说明。
- 未发现 YAML 中的 year/subject/area/paper_type/source_url 与 `papers.csv` 不一致（审查开始时 0 条；补标并同步 MD 后仍为 0 条）。

## 5. 文本与产物质量发现

| 发现 | 数量 | 说明 |
| --- | ---: | --- |
| 近空白页（页面正文 < 20 字） | 868 条记录（至少 1 页） | 多为 OCR 未识别文字、仅保留原卷页面影像的页面（如 2008–2016 年多套语文/数学/文综卷）；有影像时可对照原卷，不视为缺失，但会影响纯文本检索 |
| 替换符/乱码字符偏多（`□`/`�` ≥20 个或 >2%） | 211 条记录 | 集中在数学/化学/物理公式及 1985–1990 年代广东数学等 PDF 文本层（PUA 字符被替换为 `□`），属 OCR/文本层固有限制 |
| `original_pages` 与原卷页数不一致 | 32 条记录 | 均为补充/结构化文本（`renrendoc-preview-text`、`latex-markdown`、`structured-json-latex`）：全文仅一个 `### 第 1 页` 标记，未按原卷页数分页；`original_pages` 仍保留上游原卷页数 |
| 正文极短（<250 非空白字符） | 1 条 | `14`（1958 数学全国卷，236 字，单页短卷；篇幅本身如此） |
| 无原卷页面影像的目录记录 | 914 条 | 3,391 − 2,477；包括全部 223 条补充记录中的绝大部分、被替换卷及早期历史卷；仅能依赖文本与 `source_url` |
| PDF 内嵌影像 / DOCX 影像 | 13,483 / 13,483 张 | 与 2,477 条带图卷的 MD 引用一致；审查抽样 41 套中图片数全部相符 |

> 保真度说明：当前 PDF/DOCX 是**文本重排版**（A4、宋体/黑体/楷体字集、页眉页脚、表格、图片块），不是原卷影印件；原卷页面影像仅附在对应页末（2,477 条）。因此「排版、插图、多字体与原卷一致」只在页面影像覆盖的卷别上部分成立；公式、上下标、分栏与图表位置在纯文本卷中不等同原卷，需查阅 `source_url` 或 PDF/DOCX 中内嵌的原卷页面影像。

## 6. 覆盖缺口（120 格）复核

| 分布 | 格数 | 明细 |
| --- | ---: | --- |
| 2008–2011 年地方卷 | 109 | 2008：21 格（语文/英语 辽宁、安徽、福建、江西、湖北、重庆；化学/生物/政治/历史 重庆、宁夏；地理 宁夏）；2009：36 格；2010：26 格；2011：26 格。主要为当时自主命题省份的语文、英语及综合科（辽宁/安徽/福建/江西/湖北/重庆/宁夏等） |
| 2018–2023 上海政治 | 5 | 2018、2020、2021、2022、2023 上海政治，均 `missing` |
| 2026 年 | 6 | `missing`：上海英语、上海历史；`placeholder`：安徽化学、海南生物、安徽历史、安徽地理 |

**为什么本轮未补**：① 2008–2011 年地方卷在公开开源整理中分散，本轮抽查未找到可整卷核验的可靠来源，不能用拼凑/AI 生成内容充数；② 2018–2023 上海政治未在公开来源中定位到完整原卷；③ 2026 年缺口：公开检索显示上海英语官方原卷未公开（仅见专家评析或回忆版），安徽化学/生物/地理、海南生物、安徽历史等检索结果多为第三方模拟/生成内容或旧卷误标，未达到入库可信度门槛。故保留 [`catalog/missing_or_partial.csv`](../catalog/missing_or_partial.csv) 如实列缺，不虚报 100%。

## 7. 本轮审查实际修改

1. `catalog/papers.csv`：新增 `text_fingerprint`、`same_text_as` 列；补标 17 条 `analysis_version`、3 条 `recalled_version`、363 条 `ocr_watermark_residue`；更新 382 条 MD 的 `md_bytes`。
2. 同步更新 382 个 MD 文件的 YAML `quality_flags` 行（仅元数据，正文零改动），并同步 `catalog/artifact_checksums.csv` 中对应 MD 的字节数与 SHA-256。
3. 新增 `catalog/shared_text_groups.csv`（120 组）、`catalog/audit_sample_checks.csv`（41 条抽样证据）、`catalog/audit_corpus_report.json`（语料审查机器结果）。
4. 更新 `catalog/quality_report.csv`、`catalog/supplements.csv`、`catalog/stats.json`、`catalog/README.md`、`docs/QUALITY.md`、`docs/COVERAGE.md`、`docs/AUDIT.md`、`README.md`、`SOURCES.md`、`indexes/README.md`。
5. 新增 `tools/06_audit_corpus.py`（只读独立审查脚本），`README.md` 补充口径说明与审查入口。
6. 未改动任何试卷正文、图片资源或 PDF/DOCX 二进制；基线 `docs/VERIFICATION.md` 的 3×3,391 产物校验结论仍适用，MD 哈希以更新后的 `catalog/artifact_checksums.csv` 为准。审查更新后的相对链接复核为 41,400 条、失效 0 条（`catalog/verification_report.json` 的 `post_audit` 字段）。
7. 代码/文档同步：`tools/README.md` 增补 06 审查步骤与后处理说明；`catalog/verification_report.json` 增补 `post_audit` 字段；`tools/06_audit_corpus.py` 为只读审查脚本，可复现 2,735 / 656 / 120 与 363 条水印残留等统计。

## 8. 残余风险与后续建议

- **已完成（第二轮）**：363 条正文水印残留已于 2026-12-18 第二轮全部清理并重建 MD/DOCX/PDF，`ocr_watermark_residue` 清零；详见第 9 节。
- **高优先级（剩余）**：为补充卷/替换卷补齐原卷页面影像；特别是 2024–2026 年高考直通车、学科网组卷网、人人文库来源的缺图卷，当前文本中化学式/结构式/地图缺失最明显。
- **中优先级**：用 DxAThing/Gaokao-Math-Problems-Compilation（LaTeX/TikZ）校对数学公式与插图，用 YLXDXX/gaokao-physics-archive 校对物理；为 1952–2007 年数学/物理补充矢量图或原卷影像。
- **中优先级**：逐步以可靠来源替换 24 条解析/含解析卷与 10 条回忆版（若获取到空白原卷）；至少为 2008–2011 年 109 格缺口和 2018–2023 上海政治建立逐格跟踪。不得以简单 OCR 或 AI 生成内容充当缺失原卷文本；如无可靠文本来源，须逐题人工核订编写。
- **口径**：对外引用时请同时写明「3,391 条目录记录 / 2,735 份不同文本 / 覆盖矩阵 5,181/5,301 格（97.74%）」，避免将目录记录数误解为互异试卷数或将覆盖率误解为全库完整率。

## 9. 第二轮水印清理与三格式重建（2026-12-18）

为落实“清除正文 OCR 水印残留并重建三格式”的后续要求，在第一轮审查与补标之后执行第二轮变更：

1. **范围**：第一轮标记 `ocr_watermark_residue` 的全部 **363 条**记录（145 条同时 `watermarked_source`、218 条仅水印残留；354 条附页面影像、9 条纯文本；覆盖 2,384 个原卷页面影像引用 / 363 套原卷页数合计 2,932 页）。
2. **正文清理**：以提交 `1d6334b` 的原始 MD 为输入，按保守正则清除 `[来源:学科网…]`、`[来源:Zxxk.Com]`、`雪山学社`、`公众号·晚风2025/海豹智慧/启智物理/智慧物理学习/派哥历史`、`公众号：语文教与学`、`微信公众号 浙教视野`、`微信搜《高三答案公众号》获取全科`、`首发微信公众号《高三答案》`、`高考资源网`、`21世纪教育网`、`全品高考网`、`菁优网`、`小红书号`、`源头学子`、`榆林教学网`、`www.zhenti.com/ckones.com` 等水印片段；正则仅匹配水平空白，**不跨行、不吞并段落换行**。共清理正文约 **16,443 字符**。
3. **重建产物**：使用 `tools/02_build_text_formats.py`（`textdoc.py`）对 363 条记录重新生成 MD、DOCX、PDF，共 **1,089 个文件**；原卷页面影像仍内嵌/链接，图片引用 13,483 条与 PDF/DOCX 内嵌图片数 13,483 张完全一致。
4. **标记更新**：从这 363 条记录的 `quality_flags` 中移除 `ocr_watermark_residue`（211 条因此不再有质检标记，其余保留 `watermarked_source`、`analysis_version`、`recalled_version` 或补充来源标记）；同步 `papers.csv`、`quality_report.csv`（仅保留有标记记录）、`supplements.csv`、MD 前置 YAML、`artifact_checksums.csv`、`stats.json`。
5. **逐卷复验**：用 `tools/05_verify.py` 的 `check_one` 对 363 套重建后的 PDF/DOCX/MD 逐条检查：PDF 可打开/可渲染/可选文本，DOCX 合法 OOXML/正文/页脚，MD 元数据/页码/图片引用/图片存在，**0 错误**；并核对 3,391 个 MD 的 SHA-256 与更新后的 `artifact_checksums.csv`，**3,391/3,391 一致**。`tools/06_audit_corpus.py` 复核结果：`checks {}`（水印残留 0、元数据不符 0、页码异常 0、图片引用不符 0）。
6. **更新后总量**（`catalog/artifact_checksums.csv` 合计）：文本 PDF 35,081 页 / 23,376,771 字符 / 13,483 张内嵌影像；DOCX 18,354,483 字符 / 13,483 张图片；MD 18,175,578 字符；PDF 1,667,597,097 字节 ≈ 1667.6 MB；DOCX 880,793,571 字节 ≈ 880.8 MB；MD 47,902,342 字节 ≈ 47.9 MB；合计约 2.60 GB（2,596,293,010 字节）。
7. **可追溯性**：清理前后 MD/PDF/DOCX 的 SHA-256、清理字符数、旧/新 `quality_flags` 逐卷记录于 [`catalog/watermark_cleanup_report.csv`](../catalog/watermark_cleanup_report.csv)；残留检测可用 `tools/06_audit_corpus.py` 复核，三格式重建使用 `tools/02_build_text_formats.py`（`textdoc.py`）。PDF/DOCX 仍为文本重排版（宋体/黑体/楷体子集嵌入），原卷页面影像置于对应页末，不等同于逐页影印或“完美原卷复刻”。
8. **未改变**：目录条目数（3,391）、不同文本数（2,735）、覆盖矩阵（5,181/5,301）均不变；`watermarked_source` 409 条、`recalled_version` 10 条保持不变（`analysis_version` 第三轮后为 24 条）。

## 10. 第三轮：2023 上海物理替换与页面影像补全（2026-12-18）

1. **对象**：`seq 2682`（`2023_物理_上海卷`）原为高考直通车网页解析版，标记 `replaced_source_gztcc;gztcc_text_source;supplement_partial_source;analysis_version`，仅 1 页文本、无插图、无页面影像。
2. **新来源**：[YLXDXX/gaokao-physics-archive](https://github.com/YLXDXX/gaokao-physics-archive) 的 `试卷/2023/上海/上海.tex`（LaTeX 统一排版、学生版空白卷、含矢量插图/公式），以及其配套只读阅览站 [web.crsnet.cn 2023 上海学生版 PDF](https://web.crsnet.cn/papers/2023/%E4%B8%8A%E6%B5%B7/download/student)（6 页，直接下载公开可访问，无登录要求）。
3. **正文与图片**：正文取自学生版 PDF 的 LaTeX 排版文本层（`latex-student-pdf-text`，**非 OCR**），人工整理为 20 题可读文本（去除图内轴标/页眉页码，保留题干、选项、填空与解答设问）；6 页 PDF 以 100 dpi 灰度 JPEG（品质 60，827×1170）渲染为 `archive/物理/2023/上海/上海卷/assets/2023_物理_上海卷_p01..p06.jpg`（约 0.37 MB），置于对应页末，原卷插图、矢量公式与版式可直接对照。为避免嵌入字体缺字，文本中的上下标/同位素改为 ASCII 记法（如 `L1`、`10^-34`、`238U`）。
4. **标记与元数据**：`quality_flags` 改为 `replaced_source_ylx;ylx_physics_latex`，移除 `analysis_version`；`analysis_version` 25 → **24**；`source_repo=YLXDXX/gaokao-physics-archive`、`source_path=试卷/2023/上海/上海.tex`、`md_ocr=latex-student-pdf-text`；页数 1 → 6（总原卷页数 25,159 → **25,164**）；重建 MD/DOCX/PDF 并更新 `catalog/artifact_checksums.csv`、`papers.csv`、`quality_report.csv`、`stats.json`。
5. **复验**：用 `05_verify.check_one` 复核 `seq 2682`：PDF 11 页（6 页正文 + 6 张内嵌页面影像，重排 11 页）、4,488 可提取字符、6 张内嵌影像；MD 3,047 字符 / 6 条图片引用；DOCX 3,006 字符 / 6 张图片；0 错误。图片引用（13,489 条）与 PDF/DOCX 内嵌图片数（13,489 张）重新一致。
6. **更新后总量**：文本 PDF 35,084 页 / 23,370,381 字符 / 13,489 张影像；DOCX 18,348,580 字符；MD 18,170,288 字符；含原卷页面影像记录 2,478 条（biabwish 2,477 + YLXDXX 1），页面影像 13,489 页 / 约 789.7 MB；PDF 约 1668.0 MB、DOCX 约 881.1 MB、MD 约 47.9 MB。
7. **为什么只做 1 条**：YLXDXX 目前仅覆盖物理，且 2023 上海物理是库中唯一物理 `analysis_version` 记录；其余缺口/解析/回忆卷暂无同等可直接下载的权威空白版，未用 OCR 或模拟内容填充。该来源可作为后续物理卷替换/补图的优先候选（web.crsnet.cn 覆盖 1952–2026 物理学生版/教师版）。

# 目录数据说明（catalog）

| 文件 | 说明 |
| --- | --- |
| `papers.csv` | 本仓库总目录（3391 行）：`seq,id,year,subject,area,paper_type,scope,exam_mode,comprehensive,coverage_regions,pages,quality_flags,notes,text_fingerprint,same_text_as,display_title,rel_dir,slug,pdf_path,docx_path,md_path,formats,built,text_built,pdf_mode,docx_mode,md_ocr,text_pdf_pages,pdf_chars,pdf_images,body_chars,pdf_bytes,docx_bytes,md_bytes,source_repo,source_path,source_url,ocr_source` |
| `shared_text_groups.csv` | 正文规范化后完全相同的试卷分组（120 组、776 条记录、656 条重复副本）：`text_fingerprint,group_size,representative_seq,member_seqs,year,subject,member_entries,note` |
| `watermark_cleanup_report.csv` | 2026-12-18 第二轮正文水印清理与重建明细（363 条，含清除字符数、旧/新标记、清理前后 MD/PDF/DOCX 的 SHA-256） |
| `crs_page_image_additions.csv` | 2026-12-18 第四轮 web.crsnet.cn / YLXDXX 学生版物理页面影像补入明细（29 条记录、188 页，含来源 URL、页数、体积与新 SHA-256） |
| `crs_history_page_image_additions.csv` | 2026-12-18 第五轮 web.crsnet.cn / YLXDXX 学生版历史物理重排版对照影像补入明细（118 条记录、681 页、约 46.8 MB，含来源 URL、原卷/学生版页数、体积与新 SHA-256） |
| `deekur_math_page_image_additions.csv` | 2026-12-18 第六轮 deekur/gaokaomath 历史数学源 PDF 页面影像补入明细（73 条记录、321 页、约 19.3 MB，含来源 URL、源 PDF 页数、体积与新 SHA-256） |
| `deekur_math_page_image_additions_r7.csv` | 2026-12-18 第七轮 deekur/gaokaomath 历史数学源 PDF 页面影像补入明细（51 条记录、98 页、约 8.6 MB；剩余 ≤500 KB 小档 11 套 + 500–525 KB 档 40 套） |
| `deekur_math_page_image_additions_r8.csv` | 2026-12-18 第八轮 deekur/gaokaomath 历史数学源 PDF 页面影像补入明细（120 条记录、227 页、约 21.8 MB；525–542 KB 档，git 稀疏检出） |
| `deekur_math_page_image_additions_r9.csv` | 2026-12-18 第九轮 deekur/gaokaomath 历史数学源 PDF 页面影像补入明细（60 条记录、122 页、约 12.4 MB；543–726 KB 档，git 稀疏检出） |
| `deekur_math_page_image_additions_r10.csv` | 2026-12-18 第十轮 deekur/gaokaomath 历史数学源 PDF 页面影像补入明细（27 条记录、139 页、约 8.2 MB；726 KB–4.00 MB 档，Git Blobs API；历史数学 331/351，剩余 20 套） |
| `deekur_math_page_image_additions_r11.csv` | 2026-12-18 第十一轮 deekur/gaokaomath 历史数学源 PDF 页面影像补入明细（13 条记录、97 页、约 6.5 MB；大档，Git Blobs API；历史数学 344/351，剩余 7 套） |
| `deekur_math_page_image_additions_r12.csv` | 2026-12-18 第十二轮 deekur/gaokaomath 历史数学源 PDF 页面影像补入明细（6 条记录、37 页、约 3.7 MB；4.75–7.29 MB 档，Git Blobs API；历史数学 350/351，剩 seq 94 一套） |
| `deekur_math_page_image_additions_r13.csv` | 2026-12-18 第十三轮 deekur/gaokaomath 历史数学源 PDF 页面影像补入明细（1 条记录 / seq 94、7 页、约 0.34 MB；HTTP Range 分块下载），历史数学 351/351 完成 |
| `deekur_physics_page_image_additions_r14.csv` | 2026-12-18 第十四轮 deekur/gaokaophysics 历史物理源 PDF 页面影像补入明细（40 条记录、236 页、约 12.8 MB；1977 各省 + 历史变体 + 2009 全国新课标，Git Blobs API），物理 530/530 完成 |
| `muque_geo_page_image_additions_r15.csv` | 2026-12-18 第十五轮 MuqueX/gaokao-geography 地理源 PDF 页面影像补入明细（12 条记录、90 页、约 6.7 MB；源 PDF 经 Git Blobs API 取回） |
| `r16_page_image_additions.csv` | 2026-12-18 第十六轮 biabwish 无影像记录原卷（158 条、1,804 页）与 qingshuo 数学源 PDF（35 条、73 页）页面影像补入明细（共 193 条 / 1,877 页、约 141.9 MB；含源 PDF 字节数、页数、资产字节与新 SHA-256） |
| `r17_page_image_additions.csv` | 2026-12-18 第十七轮 Jillax 历史源 PDF（12 条、135 页）与公开图版 HTML 内嵌 9 页整页 PNG（1 条、9 页）页面影像补入明细（共 13 条 / 144 页、约 18.4 MB；含 source_kind、源文件字节数、页数、资产字节与新 SHA-256） |
| `r18_page_image_additions.csv` | 2026-12-18 第十八轮 gaokzx.com 北京高考在线 45 篇文章页正文整页图版补入明细（共 45 条 / 552 页、约 45.9 MB；含 source_kind=html_pages、source_html_bytes、页数、资产字节与新 SHA-256） |
| `r19_page_image_additions.csv` | 2026-12-18 第十九轮高考直通车文章内嵌整页/题解图版补入明细（16 条 / 217 页、约 17.8 MB；含 source_kind=html_embedded_pages、source_html_bytes、orig_pages=1、资产字节与新 SHA-256） |
| `r20_page_image_additions.csv` | 2026-12-18 第二十轮 seq 3337（2024 政治江西）页数更正（15 → 14）与 gaokzx 文章 14 张整页图版补入明细（1 条 / 14 页、约 1.43 MB；源 HTML 150,054 字节） |
| `r21_replacement_page_image_changes.csv` | 2026-12-18 第二十一轮 seq 2842（2024 上海化学）由 gztcc 回忆版换源为 qingshuo 空白 PDF 记录（旧 8 页水印图版/486,808 字节 → 新 5 页/292,344 字节，`recalled_version` 10→9、`watermarked_source` 425→424） |
| `open_font_migration_r22.csv` | 2026-12-18 第二十二轮 95 条无页面影像记录的开源字体迁移明细（旧/新 PDF/DOCX/MD SHA-256、PDF 嵌入字体名、PDF 页数/字节变化；PDF 嵌入 NotoSerifSC-Regular/NotoSansSC-Bold/ZCOOLXiaoWei-Regular 子集，DOCX 使用对应开源字体名） |
| `open_font_migration_r23.csv` | 2026-12-18 第二十三轮 100 条含页面影像记录（按 PDF+DOCX 体积最小的批次 2，seq 13–3133）的开源字体迁移明细（旧/新哈希、PDF 字体、页数/字节变化；累计迁移 195 条，剩余 3,196 条含影像记录待迁移） |
| `open_font_migration_r24.csv` | 2026-12-18 第二十四轮 100 条含页面影像记录（批次 3，次小 PDF+DOCX 体积，seq 8–2601）的开源字体迁移明细（旧/新哈希、PDF 字体、页数/字节变化；累计迁移 295 条，剩余 3,096 条含影像记录待迁移） |
| `coverage_matrix.csv` | 上游 biabwish 2008–2026 年「年份 × 科目 × 地区」覆盖矩阵（5,301 行，含状态/范围/卷型/建议路径） |
| `missing_or_partial.csv` | 剩余缺失/占位格清单（120 行：missing 116、placeholder 4；原始上游 364 行，本轮补全后剩余） |
| `summary_by_year_subject.csv` | 上游按年份×科目汇总的应覆盖/已覆盖/缺失格数 |
| `region_paper_type_history.csv` | 各地区逐年高考模式与语数外/综合选考卷型变迁（589 行） |
| `upstream_biabwish_manifest.csv` | 上游 2008–2026 年 2,662 套完整试卷的原始清单 |
| `common_mappings.csv` | 共用全国卷文本映射到省级缺口格的记录（20 格） |
| `quality_report.csv` | 带质检标记的目录记录清单（含 2026-12-18 复核补标） |
| `supplements.csv` | 本轮补全的 223 条补充试卷记录（对应缺口格、来源、标记、三格式路径） |
| `artifact_checksums.csv` | 3,391 条记录的 PDF/DOCX/MD 页数、字符数、体积与 SHA-256（2026-12-18 第二轮水印清理、第三至二十四轮物理/数学/地理/补充卷/历史补图、替换与开源字体迁移后逐条重建校验并更新） |
| `verification_report.json` | `tools/05_verify.py` 的机器可读校验结果 |
| `stats.json` | 汇总统计（年份、科目、地区、来源、构建大小、质检计数、去重口径与审查摘要） |

字段取值说明：

- `quality_flags`：分号分隔。`title_year_YYYY` 表示首页标题年份与目录年份不一致（当前 0）；`analysis_version` 24 条（含答案/解析）、`recalled_version` 9 条（回忆整理，第二十一轮移除 2024 上海化学）、`watermarked_source` 424 条（来源页面/OCR 水印，第十九轮新增 16 条、第二十一轮移除 1 条）；`ocr_watermark_residue` 2026-12-18 第二轮清理 363 条并重建后当前为 0；`replaced_source_ylx`、`ylx_physics_latex` 为 2023 上海物理改用 YLXDXX 学生版 LaTeX 来源的标记（各 1 条）；其余见 [`docs/QUALITY.md`](../docs/QUALITY.md)。
- `text_fingerprint`：去掉空白、标点、图片链接、轮次补图附录说明（`> 附：…轮补入…`）与 Markdown 标记后的规范化正文 SHA-1 前 12 位；`same_text_as`：若与另一条记录正文完全相同，填写该组中序号最小记录的 `seq`，否则为空。3,391 条记录去重后为 **2,735** 份不同文本（656 条共用卷副本，120 组）。
- `pdf_mode`：`text_rewrite`（由文本 blocks 排版生成的可检索文本 PDF，当前全部记录；部分记录页末内嵌原卷页面影像）。
- `docx_mode`：`text_rewrite`（由同一文本源生成的可编辑 DOCX，当前全部记录；部分记录页末内嵌原卷页面影像）。
- `text_pdf_pages` / `pdf_chars` / `pdf_images`：构建时的文本 PDF 排版页数、可提取字符数、内嵌原卷页面影像数（无页面影像的记录为 0）；`artifact_checksums.csv` 为复核时重新打开 PDF 统计的结果，`pdf_chars` 合计 23,964,789 字符（第二十四轮开源字体批次 3 后；`pdf_images` 合计 18,533 张）。
- `md_ocr`：文本来源。`pypdf` / `rapidocr`（2008–2026 上游 OCR）、`pymupdf`（历史卷文本层）、`pymupdf+rapidocr`（含 1977 等历史纯扫描卷 OCR）、`pymupdf-textlayer`，以及补充来源的 `html-text` / `structured-yaml` / `renrendoc-preview-text` / `latex-markdown` / `structured-json-latex` / `docx-text`。
- `built` / `text_built`：三格式是否已生成并通过产物级校验。

> 2026-12-18 第一轮独立审查校验了全部 3,391 个 MD 的 SHA-256（0 不符），并抽样 41 套 PDF/DOCX/MD（0 不符）；第二轮清理 363 条正文水印并重建其 1,089 个文件，用 `05_verify.check_one` 逐条复核 0 错误，全部 MD 哈希复核 3,391/3,391 一致；第三轮将 2023 上海物理替换为 YLXDXX 学生版并新增 6 页页面影像；第四轮为 29 条物理记录新增 188 页 YLXDXX/web.crsnet.cn 学生版页面影像；第五轮为 118 条 1952–2007 历史物理记录新增 681 页学生版重排版对照影像（均用 `05_verify.check_one` 逐条复核 0 错误；含影像记录 2,625 条 / 14,358 页 / 约 850.0 MB，无影像记录 766 条）。第六轮为 73 条 1952–2007 历史数学记录新增 321 页 deekur/gaokaomath 源 PDF 页面影像（约 19.3 MB，`check_one` 逐条复核 0 错误；含影像记录 2,698 条 / 14,679 页 / 约 869.3 MB，无影像记录 693 条）。第七轮再为 51 条历史数学记录新增 98 页源 PDF 页面影像（约 8.6 MB，`check_one` 逐条复核 0 错误；含影像记录 2,749 条 / 14,777 页 / 约 877.9 MB，无影像记录 642 条）。第八轮再为 120 条历史数学记录新增 227 页源 PDF 页面影像（约 21.8 MB，`check_one` 逐条复核 0 错误；含影像记录 2,869 条 / 15,004 页 / 约 899.6 MB，无影像记录 522 条）。第九轮再为 60 条历史数学记录新增 122 页源 PDF 页面影像（约 12.4 MB，`check_one` 逐条复核 0 错误；含影像记录 2,929 条 / 15,126 页 / 约 912.0 MB，无影像记录 462 条）。第十五轮再为 12 条地理记录新增 90 页源 PDF 页面影像（约 6.7 MB，`check_one` 逐条复核 0 错误；含影像记录 3,028 条 / 15,732 页 / 约 950.1 MB，无影像记录 363 条）。第十六轮为 158 条 biabwish 无影像记录补入原卷 PDF 页面影像 1,804 页、为 35 条 qingshuo 数学记录补入源 PDF 页面影像 73 页（共 193 条 / 1,877 页 / 约 141.9 MB，`check_one` 逐条复核 0 错误；含影像记录 3,221 条 / 17,609 页 / 约 1,092.1 MB，无影像记录 170 条），并调整 `06_audit_corpus.py` 指纹口径剔除轮次补图附录说明。第十七轮从 Jillax/gaokao-history-papers 取回 12 套历史源 PDF（135 页）并解析 1 套公开图版 HTML 内嵌 9 页整页 PNG，为 13 条历史记录补入 144 页页面影像（约 18.4 MB，`check_one` 逐条复核 0 错误；含影像记录 3,234 条 / 17,753 页 / 约 1,110.5 MB，无影像记录 157 条）。第十八轮从 gaokzx.com 北京高考在线 45 篇文章页正文提取 552 张整页图版（源 HTML 6.65 MB，`check_one` 逐条复核 0 错误；含影像记录 3,279 条 / 18,305 页 / 约 1,156.3 MB，无影像记录 112 条）。第十九轮从高考直通车 16 条记录文章正文提取 217 张内嵌整页/题解图版（约 17.8 MB，含平台水印，16 条补标 `watermarked_source`；`check_one` 逐条复核 0 错误；含影像记录 3,295 条 / 18,522 页 / 约 1,174.1 MB，无影像记录 96 条）。第二十轮核对 seq 3337（2024 政治江西）原卷页脚“第14页/共14页”与文章 14 张图版，将 pages 15 → 14 更正并补入 14 页页面影像（约 1.43 MB，`check_one` 复核 0 错误；含影像记录 3,296 条 / 18,536 页 / 约 1,175.5 MB，无影像记录 95 条，原卷页数合计 25,091 页）。第二十一轮将 seq 2842（2024 上海化学）由高考直通车回忆版替换为 qingshuo 2024 上海化学 5 页空白试题 PDF（文本层提取，无参考答案），移除旧 8 页平台水印图版并补入 5 页页面影像（旧 486,808 字节 → 新 292,344 字节），`recalled_version` 10 → 9、`watermarked_source` 425 → 424，pages 1 → 5；`check_one` 复核 0 错误（含影像记录 3,296 条 / 18,533 页 / 约 1,175.3 MB，无影像记录 95 条，原卷页数合计 25,095 页）。第二十二轮将全部 95 条无页面影像纯文本记录的 PDF/DOCX 改用仓库内置开源字体重建；第二十三轮再迁移 100 条含页面影像记录（批次 2，按 PDF+DOCX 体积最小选取，seq 13–3133），100/100 `check_one` 0 错误；第二十四轮再迁移 100 条含页面影像记录（批次 3，次小 PDF+DOCX 体积，seq 8–2601），100/100 `check_one` 0 错误，累计迁移 295 条，其余 3,096 条含影像记录仍为宋体/黑体/楷体待后续分批迁移。报告见 [`docs/AUDIT.md`](../docs/AUDIT.md) 及 `catalog/r16_page_image_additions.csv`、`catalog/r17_page_image_additions.csv`、`catalog/r18_page_image_additions.csv`、`catalog/r19_page_image_additions.csv`、`catalog/r20_page_image_additions.csv`、`catalog/r21_replacement_page_image_changes.csv`、`catalog/open_font_migration_r22.csv`、`catalog/open_font_migration_r23.csv`、`catalog/open_font_migration_r24.csv`。

许可与来源：见 [`SOURCES.md`](../SOURCES.md) 与 [`NOTICE.md`](../NOTICE.md)。

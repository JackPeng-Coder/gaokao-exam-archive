# 覆盖范围与缺口报告

生成时间：2026-12-17（2026-12-18 独立审查修订）。数据口径：本仓库共 **3391 条归档目录记录**（全部具备可检索文本版 PDF/DOCX/MD，2008–2026 年部分基础卷另附原卷页面影像）；按规范化正文指纹去重后对应 **2735 份不同文本**，其余 656 条为同一文本的跨省/共用卷副本（见 [`catalog/shared_text_groups.csv`](../catalog/shared_text_groups.csv) 与 [`AUDIT.md`](AUDIT.md)）。2008–2026 覆盖矩阵来自 biabwish/gaokao-papers-index。

## 1. 总览

| 范围 | 科目 | 覆盖情况 | 目录记录数 | 不同文本数 |
| --- | --- | --- | ---: | ---: |
| 1952–2007 | 数学、物理、地理（2006–2007 补充） | 1952–1965 全国卷及 1958 分省卷、1977 恢复高考各省卷、1980s–2007 全国/分省卷、2000–2007 春季高考等；1966–1976 停招；2006–2007 四川/重庆文综地理 4 套 | 512 | 512 |
| 2008–2026 | 语文、数学、英语、物理、化学、生物、政治、历史、地理 | 覆盖矩阵 5301 格：已覆盖 5181（97.74%，其中补充 226 格、共用卷映射 20 格）、仅解析 0、缺失/占位 120（2.26%） | 2879 | 2223 |
| **合计** | 九科（历史含数理 + 2006–2007 地理） | 1952–2026（不含停招期） | **3391** | **2735** |

> 说明：覆盖矩阵的「格」是「年份 × 科目 × 省级地区」；同一份全国卷/跨省卷在上游常按省份分别保存，本库按省份目录原样保留并逐条列出，因此「目录记录数」大于「不同文本数」（2008–2026 年 2879 条记录 → 2223 份不同文本，共 656 条重复副本/120 组；另有 1952–2007 年 512 条均互异）。缺失格不代表该考试不存在，而是本仓库/上游尚未收录到可用的完整原卷。

## 2. 2008–2026 年：按年份

| 年份 | 应覆盖格 | 已覆盖 | 仅解析 | 缺失/占位 | 缺失率 | 目录记录数 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2008 | 279 | 258 | 0 | 21 | 7.53% | 205 |
| 2009 | 279 | 243 | 0 | 36 | 12.90% | 204 |
| 2010 | 279 | 253 | 0 | 26 | 9.32% | 216 |
| 2011 | 279 | 253 | 0 | 26 | 9.32% | 239 |
| 2012 | 279 | 279 | 0 | 0 | 0.00% | 279 |
| 2013 | 279 | 279 | 0 | 0 | 0.00% | 139 |
| 2014 | 279 | 279 | 0 | 0 | 0.00% | 146 |
| 2015 | 279 | 279 | 0 | 0 | 0.00% | 130 |
| 2016 | 279 | 279 | 0 | 0 | 0.00% | 85 |
| 2017 | 279 | 279 | 0 | 0 | 0.00% | 80 |
| 2018 | 279 | 278 | 0 | 1 | 0.36% | 77 |
| 2019 | 279 | 279 | 0 | 0 | 0.00% | 79 |
| 2020 | 279 | 278 | 0 | 1 | 0.36% | 91 |
| 2021 | 279 | 278 | 0 | 1 | 0.36% | 118 |
| 2022 | 279 | 278 | 0 | 1 | 0.36% | 119 |
| 2023 | 279 | 278 | 0 | 1 | 0.36% | 148 |
| 2024 | 279 | 279 | 0 | 0 | 0.00% | 179 |
| 2025 | 279 | 279 | 0 | 0 | 0.00% | 174 |
| 2026 | 279 | 273 | 0 | 6 | 2.15% | 171 |

## 3. 2008–2026 年：年份 × 科目（已覆盖格数 / 应覆盖格数）

| 年份 | 语文 | 数学 | 英语 | 物理 | 化学 | 生物 | 政治 | 历史 | 地理 | 合计 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2008 | 25/31 | 31/31 | 25/31 | 31/31 | 29/31 | 29/31 | 29/31 | 29/31 | 30/31 | 258/279 |
| 2009 | 25/31 | 31/31 | 25/31 | 31/31 | 26/31 | 26/31 | 26/31 | 26/31 | 27/31 | 243/279 |
| 2010 | 25/31 | 31/31 | 25/31 | 31/31 | 28/31 | 28/31 | 28/31 | 28/31 | 29/31 | 253/279 |
| 2011 | 25/31 | 31/31 | 25/31 | 31/31 | 28/31 | 28/31 | 28/31 | 28/31 | 29/31 | 253/279 |
| 2012 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 279/279 |
| 2013 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 279/279 |
| 2014 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 279/279 |
| 2015 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 279/279 |
| 2016 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 279/279 |
| 2017 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 279/279 |
| 2018 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 30/31 | 31/31 | 31/31 | 278/279 |
| 2019 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 279/279 |
| 2020 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 30/31 | 31/31 | 31/31 | 278/279 |
| 2021 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 30/31 | 31/31 | 31/31 | 278/279 |
| 2022 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 30/31 | 31/31 | 31/31 | 278/279 |
| 2023 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 30/31 | 31/31 | 31/31 | 278/279 |
| 2024 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 279/279 |
| 2025 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 31/31 | 279/279 |
| 2026 | 31/31 | 31/31 | 30/31 | 31/31 | 30/31 | 30/31 | 31/31 | 29/31 | 30/31 | 273/279 |

## 4. 2008–2026 年：按科目

| 科目 | 覆盖格 | 缺失/占位格 | 缺失率 | 目录记录数 |
| --- | ---: | ---: | ---: | ---: |
| 语文 | 565 | 24 | 4.07% | 224 |
| 数学 | 589 | 0 | 0.00% | 303 |
| 英语 | 564 | 25 | 4.24% | 229 |
| 物理 | 589 | 0 | 0.00% | 373 |
| 化学 | 575 | 14 | 2.38% | 362 |
| 生物 | 575 | 14 | 2.38% | 361 |
| 政治 | 571 | 18 | 3.06% | 300 |
| 历史 | 574 | 15 | 2.55% | 359 |
| 地理 | 579 | 10 | 1.70% | 368 |

## 5. 缺失/占位格明细（按年份 × 科目 汇总）

完整逐格清单见 [`catalog/missing_or_partial.csv`](../catalog/missing_or_partial.csv)（含缺失与占位来源说明）。

| 年份 | 科目 | 格数 | 状态 | 涉及地区 |
| ---: | --- | ---: | --- | --- |
| 2008 | 语文 | 6 | missing | 辽宁、安徽、福建、江西、湖北、重庆 |
| 2008 | 英语 | 6 | missing | 辽宁、安徽、福建、江西、湖北、重庆 |
| 2008 | 化学 | 2 | missing | 重庆、宁夏 |
| 2008 | 生物 | 2 | missing | 重庆、宁夏 |
| 2008 | 政治 | 2 | missing | 重庆、宁夏 |
| 2008 | 历史 | 2 | missing | 重庆、宁夏 |
| 2008 | 地理 | 1 | missing | 宁夏 |
| 2009 | 语文 | 6 | missing | 辽宁、安徽、福建、江西、湖北、重庆 |
| 2009 | 英语 | 6 | missing | 辽宁、安徽、福建、江西、湖北、重庆 |
| 2009 | 化学 | 5 | missing | 辽宁、安徽、福建、重庆、宁夏 |
| 2009 | 生物 | 5 | missing | 辽宁、安徽、福建、重庆、宁夏 |
| 2009 | 政治 | 5 | missing | 辽宁、安徽、福建、重庆、宁夏 |
| 2009 | 历史 | 5 | missing | 辽宁、安徽、福建、重庆、宁夏 |
| 2009 | 地理 | 4 | missing | 辽宁、安徽、福建、宁夏 |
| 2010 | 语文 | 6 | missing | 辽宁、安徽、福建、江西、湖北、重庆 |
| 2010 | 英语 | 6 | missing | 辽宁、安徽、福建、江西、湖北、重庆 |
| 2010 | 化学 | 3 | missing | 安徽、福建、重庆 |
| 2010 | 生物 | 3 | missing | 安徽、福建、重庆 |
| 2010 | 政治 | 3 | missing | 安徽、福建、重庆 |
| 2010 | 历史 | 3 | missing | 安徽、福建、重庆 |
| 2010 | 地理 | 2 | missing | 安徽、福建 |
| 2011 | 语文 | 6 | missing | 辽宁、安徽、福建、江西、湖北、重庆 |
| 2011 | 英语 | 6 | missing | 辽宁、安徽、福建、江西、湖北、重庆 |
| 2011 | 化学 | 3 | missing | 安徽、福建、重庆 |
| 2011 | 生物 | 3 | missing | 安徽、福建、重庆 |
| 2011 | 政治 | 3 | missing | 安徽、福建、重庆 |
| 2011 | 历史 | 3 | missing | 安徽、福建、重庆 |
| 2011 | 地理 | 2 | missing | 安徽、福建 |
| 2018 | 政治 | 1 | missing | 上海 |
| 2020 | 政治 | 1 | missing | 上海 |
| 2021 | 政治 | 1 | missing | 上海 |
| 2022 | 政治 | 1 | missing | 上海 |
| 2023 | 政治 | 1 | missing | 上海 |
| 2026 | 英语 | 1 | missing | 上海 |
| 2026 | 化学 | 1 | placeholder | 安徽 |
| 2026 | 生物 | 1 | placeholder | 海南 |
| 2026 | 历史 | 2 | missing/placeholder | 上海、安徽 |
| 2026 | 地理 | 1 | placeholder | 安徽 |

## 6. 1952–2007 年（数学、物理、地理）逐年覆盖

| 年份 | 数学 | 物理 | 地理 |
| ---: | ---: | ---: | ---: |
| 1952 | 1 | 1 | 0 |
| 1953 | 1 | 1 | 0 |
| 1954 | 1 | 1 | 0 |
| 1955 | 1 | 1 | 0 |
| 1956 | 1 | 1 | 0 |
| 1957 | 1 | 1 | 0 |
| 1958 | 12 | 3 | 0 |
| 1959 | 1 | 1 | 0 |
| 1960 | 1 | 1 | 0 |
| 1961 | 1 | 1 | 0 |
| 1962 | 1 | 1 | 0 |
| 1963 | 1 | 1 | 0 |
| 1964 | 1 | 1 | 0 |
| 1965 | 1 | 1 | 0 |
| 1977 | 56 | 30 | 0 |
| 1978 | 1 | 1 | 0 |
| 1979 | 2 | 1 | 0 |
| 1980 | 2 | 1 | 0 |
| 1981 | 2 | 1 | 0 |
| 1982 | 2 | 1 | 0 |
| 1983 | 2 | 1 | 0 |
| 1984 | 2 | 1 | 0 |
| 1985 | 6 | 2 | 0 |
| 1986 | 6 | 3 | 0 |
| 1987 | 5 | 2 | 0 |
| 1988 | 5 | 3 | 0 |
| 1989 | 5 | 2 | 0 |
| 1990 | 5 | 2 | 0 |
| 1991 | 4 | 3 | 0 |
| 1992 | 4 | 3 | 0 |
| 1993 | 5 | 3 | 0 |
| 1994 | 7 | 4 | 0 |
| 1995 | 4 | 2 | 0 |
| 1996 | 4 | 2 | 0 |
| 1997 | 4 | 2 | 0 |
| 1998 | 4 | 2 | 0 |
| 1999 | 5 | 3 | 0 |
| 2000 | 10 | 7 | 0 |
| 2001 | 10 | 7 | 0 |
| 2002 | 12 | 5 | 0 |
| 2003 | 15 | 6 | 0 |
| 2004 | 32 | 11 | 0 |
| 2005 | 32 | 9 | 0 |
| 2006 | 35 | 9 | 2 |
| 2007 | 38 | 12 | 2 |

## 7. 本轮补全明细（补充试卷 + 共用卷映射）

本轮共补入 **223** 条补充试卷记录（其中 4 条为 2006–2007 地理，219 条填补 2008–2026 缺口），填补 2008–2026 覆盖缺口 **226 格**；另将 2008 安徽/福建/辽宁综合科（全国Ⅰ卷共用）等映射到已有全国卷文本，填补 **20 格**（见 [`catalog/common_mappings.csv`](../catalog/common_mappings.csv)）。合计填补 **246 格**，覆盖率 93.13% → 97.74%；并补充 2006–2007 地理 4 条。逐卷清单见 [`catalog/supplements.csv`](../catalog/supplements.csv)。部分补充记录与既有记录/其他省份补充记录正文完全相同（共用卷副本），目录原样保留。

| 来源 | 新增套数 | 填补缺口格 | 科目分布（格） |
| --- | ---: | ---: | --- |
| `supplement-gaokzx` | 46 | 52 | 政治 23、化学 14、生物 13、语文 1、英语 1 |
| `supplement-qingshuo` | 44 | 27 | 数学 18、物理 9 |
| `supplement-muque-geography` | 36 | 31 | 地理 31 |
| `supplement-renrendoc` | 29 | 38 | 政治 11、生物 11、化学 9、语文 2、历史 2、地理 2、英语 1 |
| `supplement-jillax-history` | 27 | 27 | 历史 27 |
| `supplement-gztcc` | 19 | 24 | 政治 7、生物 4、历史 3、英语 3、地理 3、化学 2、语文 1、物理 1 |
| `supplement-deekur-physics` | 16 | 21 | 物理 21 |
| `supplement-zxxk` | 2 | 2 | 物理 1、英语 1 |
| `supplement-scsqw` | 1 | 1 | 英语 1 |
| `supplement-zujuan` | 1 | 1 | 政治 1 |
| `supplement-sohu` | 1 | 1 | 语文 1 |
| `supplement-jinchutou` | 1 | 1 | 政治 1 |

### 补充试卷逐卷清单

| 序号 | 年份 | 科目 | 地区 | 卷种 | 来源 | 标记 | 链接 |
| ---: | ---: | --- | --- | --- | --- | --- | --- |
| 3203 | 2006 | 地理 | 四川 | 四川文综（地理部分） | muque-geography | supplement;pre2008_geo_partial_source | [PDF](../archive/地理/2006/四川/四川文综（地理部分）/2006_地理_四川文综地理部分.pdf) |
| 3204 | 2006 | 地理 | 重庆 | 重庆文综（地理部分） | muque-geography | supplement;pre2008_geo_partial_source | [PDF](../archive/地理/2006/重庆/重庆文综（地理部分）/2006_地理_重庆文综地理部分.pdf) |
| 3205 | 2007 | 地理 | 四川 | 四川文综（地理部分） | muque-geography | supplement;pre2008_geo_partial_source | [PDF](../archive/地理/2007/四川/四川文综（地理部分）/2007_地理_四川文综地理部分.pdf) |
| 3206 | 2007 | 地理 | 重庆 | 重庆文综（地理部分） | muque-geography | supplement;pre2008_geo_partial_source | [PDF](../archive/地理/2007/重庆/重庆文综（地理部分）/2007_地理_重庆文综地理部分.pdf) |
| 3207 | 2008 | 数学 | 安徽 | 安徽卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2008/安徽/安徽卷·文科/2008_数学_安徽卷·文科.pdf) |
| 3208 | 2008 | 数学 | 安徽 | 安徽卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2008/安徽/安徽卷·理科/2008_数学_安徽卷·理科.pdf) |
| 3211 | 2008 | 数学 | 湖北 | 湖北卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2008/湖北/湖北卷·文科/2008_数学_湖北卷·文科.pdf) |
| 3212 | 2008 | 数学 | 湖北 | 湖北卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2008/湖北/湖北卷·理科/2008_数学_湖北卷·理科.pdf) |
| 3209 | 2008 | 数学 | 福建 | 福建卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2008/福建/福建卷·文科/2008_数学_福建卷·文科.pdf) |
| 3210 | 2008 | 数学 | 福建 | 福建卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2008/福建/福建卷·理科/2008_数学_福建卷·理科.pdf) |
| 3213 | 2008 | 数学 | 重庆 | 重庆卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2008/重庆/重庆卷·文科/2008_数学_重庆卷·文科.pdf) |
| 3214 | 2008 | 数学 | 重庆 | 重庆卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2008/重庆/重庆卷·理科/2008_数学_重庆卷·理科.pdf) |
| 3251 | 2008 | 物理 | 全国 | 全国Ⅰ卷·理综物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2008/全国/全国Ⅰ卷·理综物理/2008_物理_全国Ⅰ卷·理综物理.pdf) |
| 3252 | 2008 | 物理 | 宁夏 | 宁夏卷·理综物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2008/宁夏/宁夏卷·理综物理/2008_物理_宁夏卷·理综物理.pdf) |
| 3253 | 2008 | 物理 | 重庆 | 重庆卷·理综物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2008/重庆/重庆卷·理综物理/2008_物理_重庆卷·理综物理.pdf) |
| 3171 | 2008 | 地理 | 重庆 | 重庆文综卷 | muque-geography | supplement;supplement_partial_or_unverified_source | [PDF](../archive/地理/2008/重庆/重庆文综卷/2008_地理_重庆文综卷.pdf) |
| 3215 | 2009 | 数学 | 安徽 | 安徽卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2009/安徽/安徽卷·文科/2009_数学_安徽卷·文科.pdf) |
| 3216 | 2009 | 数学 | 安徽 | 安徽卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2009/安徽/安徽卷·理科/2009_数学_安徽卷·理科.pdf) |
| 3219 | 2009 | 数学 | 湖北 | 湖北卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2009/湖北/湖北卷·文科/2009_数学_湖北卷·文科.pdf) |
| 3220 | 2009 | 数学 | 湖北 | 湖北卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2009/湖北/湖北卷·理科/2009_数学_湖北卷·理科.pdf) |
| 3217 | 2009 | 数学 | 福建 | 福建卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2009/福建/福建卷·文科/2009_数学_福建卷·文科.pdf) |
| 3218 | 2009 | 数学 | 福建 | 福建卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2009/福建/福建卷·理科/2009_数学_福建卷·理科.pdf) |
| 3221 | 2009 | 数学 | 重庆 | 重庆卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2009/重庆/重庆卷·文科/2009_数学_重庆卷·文科.pdf) |
| 3222 | 2009 | 数学 | 重庆 | 重庆卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2009/重庆/重庆卷·理科/2009_数学_重庆卷·理科.pdf) |
| 3255 | 2009 | 物理 | 全国 | 全国新课标卷·理综物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2009/全国/全国新课标卷·理综物理/2009_物理_全国新课标卷·理综物理.pdf) |
| 3254 | 2009 | 物理 | 安徽 | 安徽卷·理综物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2009/安徽/安徽卷·理综物理/2009_物理_安徽卷·理综物理.pdf) |
| 3256 | 2009 | 物理 | 福建 | 福建卷·理综物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2009/福建/福建卷·理综物理/2009_物理_福建卷·理综物理.pdf) |
| 3257 | 2009 | 物理 | 重庆 | 重庆卷·理综物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2009/重庆/重庆卷·理综物理/2009_物理_重庆卷·理综物理.pdf) |
| 3172 | 2009 | 地理 | 重庆 | 重庆文综卷 | muque-geography | supplement;supplement_partial_or_unverified_source | [PDF](../archive/地理/2009/重庆/重庆文综卷/2009_地理_重庆文综卷.pdf) |
| 3223 | 2010 | 数学 | 安徽 | 安徽卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2010/安徽/安徽卷·文科/2010_数学_安徽卷·文科.pdf) |
| 3224 | 2010 | 数学 | 安徽 | 安徽卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2010/安徽/安徽卷·理科/2010_数学_安徽卷·理科.pdf) |
| 3227 | 2010 | 数学 | 湖北 | 湖北卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2010/湖北/湖北卷·文科/2010_数学_湖北卷·文科.pdf) |
| 3228 | 2010 | 数学 | 湖北 | 湖北卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2010/湖北/湖北卷·理科/2010_数学_湖北卷·理科.pdf) |
| 3225 | 2010 | 数学 | 福建 | 福建卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2010/福建/福建卷·文科/2010_数学_福建卷·文科.pdf) |
| 3226 | 2010 | 数学 | 福建 | 福建卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2010/福建/福建卷·理科/2010_数学_福建卷·理科.pdf) |
| 3229 | 2010 | 数学 | 重庆 | 重庆卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2010/重庆/重庆卷·文科/2010_数学_重庆卷·文科.pdf) |
| 3230 | 2010 | 数学 | 重庆 | 重庆卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2010/重庆/重庆卷·理科/2010_数学_重庆卷·理科.pdf) |
| 3258 | 2010 | 物理 | 安徽 | 安徽卷·理综物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2010/安徽/安徽卷·理综物理/2010_物理_安徽卷·理综物理.pdf) |
| 3259 | 2010 | 物理 | 福建 | 福建卷·理综物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2010/福建/福建卷·理综物理/2010_物理_福建卷·理综物理.pdf) |
| 3260 | 2010 | 物理 | 重庆 | 重庆卷·理综物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2010/重庆/重庆卷·理综物理/2010_物理_重庆卷·理综物理.pdf) |
| 3173 | 2010 | 地理 | 重庆 | 重庆文综卷 | muque-geography | supplement;supplement_partial_or_unverified_source | [PDF](../archive/地理/2010/重庆/重庆文综卷/2010_地理_重庆文综卷.pdf) |
| 3231 | 2011 | 数学 | 安徽 | 安徽卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2011/安徽/安徽卷·文科/2011_数学_安徽卷·文科.pdf) |
| 3232 | 2011 | 数学 | 安徽 | 安徽卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2011/安徽/安徽卷·理科/2011_数学_安徽卷·理科.pdf) |
| 3235 | 2011 | 数学 | 湖北 | 湖北卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2011/湖北/湖北卷·文科/2011_数学_湖北卷·文科.pdf) |
| 3236 | 2011 | 数学 | 湖北 | 湖北卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2011/湖北/湖北卷·理科/2011_数学_湖北卷·理科.pdf) |
| 3233 | 2011 | 数学 | 福建 | 福建卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2011/福建/福建卷·文科/2011_数学_福建卷·文科.pdf) |
| 3234 | 2011 | 数学 | 福建 | 福建卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2011/福建/福建卷·理科/2011_数学_福建卷·理科.pdf) |
| 3237 | 2011 | 数学 | 重庆 | 重庆卷·文科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2011/重庆/重庆卷·文科/2011_数学_重庆卷·文科.pdf) |
| 3238 | 2011 | 数学 | 重庆 | 重庆卷·理科 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2011/重庆/重庆卷·理科/2011_数学_重庆卷·理科.pdf) |
| 3261 | 2011 | 物理 | 安徽 | 安徽卷·理综物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2011/安徽/安徽卷·理综物理/2011_物理_安徽卷·理综物理.pdf) |
| 3262 | 2011 | 物理 | 福建 | 福建卷·理综物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2011/福建/福建卷·理综物理/2011_物理_福建卷·理综物理.pdf) |
| 3263 | 2011 | 物理 | 重庆 | 重庆卷·理综物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2011/重庆/重庆卷·理综物理/2011_物理_重庆卷·理综物理.pdf) |
| 3174 | 2011 | 地理 | 重庆 | 重庆文综卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2011/重庆/重庆文综卷/2011_地理_重庆文综卷.pdf) |
| 3367 | 2012 | 英语 | 四川 | 四川卷 | scsqw | supplement;scsqw_catalog;scsqw_text_source | [PDF](../archive/英语/2012/四川/四川卷/2012_英语_四川卷.pdf) |
| 3267 | 2018 | 历史 | 上海 | 上海卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2018/上海/上海卷/2018_历史_上海卷.pdf) |
| 3393 | 2019 | 政治 | 上海 | 上海卷 | jinchutou | supplement;jinchutou_catalog;jinchutou_text_source;supplement_partial_source | [PDF](../archive/政治/2019/上海/上海卷/2019_政治_上海卷.pdf) |
| 3268 | 2020 | 历史 | 上海 | 上海卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2020/上海/上海卷/2020_历史_上海卷.pdf) |
| 3389 | 2021 | 政治 | 重庆 | 重庆卷 | gztcc | supplement;gztcc_catalog;gztcc_text_source;supplement_partial_source | [PDF](../archive/政治/2021/重庆/重庆卷/2021_政治_重庆卷.pdf) |
| 3269 | 2021 | 历史 | 上海 | 上海卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2021/上海/上海卷/2021_历史_上海卷.pdf) |
| 3390 | 2022 | 政治 | 河北 | 河北卷 | gztcc | supplement;gztcc_catalog;gztcc_text_source;supplement_partial_source | [PDF](../archive/政治/2022/河北/河北卷/2022_政治_河北卷.pdf) |
| 3270 | 2022 | 历史 | 上海 | 上海卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2022/上海/上海卷/2022_历史_上海卷.pdf) |
| 3175 | 2022 | 地理 | 上海 | 上海卷 | muque-geography | supplement;supplement_partial_or_unverified_source | [PDF](../archive/地理/2022/上海/上海卷/2022_地理_上海卷.pdf) |
| 3176 | 2022 | 地理 | 北京 | 北京卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2022/北京/北京卷/2022_地理_北京卷.pdf) |
| 3392 | 2023 | 生物 | 上海 | 上海卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source;supplement_partial_source | [PDF](../archive/生物/2023/上海/上海卷/2023_生物_上海卷.pdf) |
| 3271 | 2023 | 历史 | 上海 | 上海卷 | gztcc | supplement;gztcc_catalog;gztcc_text_source;supplement_partial_source | [PDF](../archive/历史/2023/上海/上海卷/2023_历史_上海卷.pdf) |
| 3177 | 2023 | 地理 | 上海 | 上海卷 | muque-geography | supplement;supplement_partial_or_unverified_source | [PDF](../archive/地理/2023/上海/上海卷/2023_地理_上海卷.pdf) |
| 3348 | 2024 | 语文 | 上海 | 上海卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/语文/2024/上海/上海卷/2024_语文_上海卷.pdf) |
| 3347 | 2024 | 语文 | 天津 | 天津卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/语文/2024/天津/天津卷/2024_语文_天津卷.pdf) |
| 3391 | 2024 | 英语 | 上海 | 上海卷 | gztcc | supplement;gztcc_catalog;gztcc_text_source;supplement_partial_source | [PDF](../archive/英语/2024/上海/上海卷/2024_英语_上海卷.pdf) |
| 3355 | 2024 | 英语 | 天津 | 天津卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/英语/2024/天津/天津卷/2024_英语_天津卷.pdf) |
| 3239 | 2024 | 物理 | 天津 | 天津卷 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/物理/2024/天津/天津卷/2024_物理_天津卷.pdf) |
| 3240 | 2024 | 物理 | 福建 | 福建卷 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/物理/2024/福建/福建卷/2024_物理_福建卷.pdf) |
| 3242 | 2024 | 物理 | 贵州 | 贵州卷 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/物理/2024/贵州/贵州卷/2024_物理_贵州卷.pdf) |
| 3241 | 2024 | 物理 | 重庆 | 重庆卷 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/物理/2024/重庆/重庆卷/2024_物理_重庆卷.pdf) |
| 3374 | 2024 | 化学 | 天津 | 天津卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source;supplement_partial_source | [PDF](../archive/化学/2024/天津/天津卷/2024_化学_天津卷.pdf) |
| 3349 | 2024 | 化学 | 广西 | 广西卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/化学/2024/广西/广西卷/2024_化学_广西卷.pdf) |
| 3325 | 2024 | 化学 | 江西 | 江西卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2024/江西/江西卷/2024_化学_江西卷.pdf) |
| 3350 | 2024 | 化学 | 海南 | 海南卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/化学/2024/海南/海南卷/2024_化学_海南卷.pdf) |
| 3324 | 2024 | 化学 | 福建 | 福建卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2024/福建/福建卷/2024_化学_福建卷.pdf) |
| 3327 | 2024 | 化学 | 贵州 | 贵州卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2024/贵州/贵州卷/2024_化学_贵州卷.pdf) |
| 3326 | 2024 | 化学 | 重庆 | 重庆卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2024/重庆/重庆卷/2024_化学_重庆卷.pdf) |
| 3368 | 2024 | 生物 | 上海 | 上海卷 | gztcc | supplement;gztcc_catalog;gztcc_text_source;supplement_partial_source | [PDF](../archive/生物/2024/上海/上海卷/2024_生物_上海卷.pdf) |
| 3351 | 2024 | 生物 | 天津 | 天津卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/生物/2024/天津/天津卷/2024_生物_天津卷.pdf) |
| 3329 | 2024 | 生物 | 广西 | 广西卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/生物/2024/广西/广西卷/2024_生物_广西卷.pdf) |
| 3328 | 2024 | 生物 | 江苏 | 江苏卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/生物/2024/江苏/江苏卷/2024_生物_江苏卷.pdf) |
| 3330 | 2024 | 生物 | 海南 | 海南卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/生物/2024/海南/海南卷/2024_生物_海南卷.pdf) |
| 3356 | 2024 | 生物 | 福建 | 福建卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/生物/2024/福建/福建卷/2024_生物_福建卷.pdf) |
| 3332 | 2024 | 生物 | 贵州 | 贵州卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/生物/2024/贵州/贵州卷/2024_生物_贵州卷.pdf) |
| 3331 | 2024 | 生物 | 重庆 | 重庆卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/生物/2024/重庆/重庆卷/2024_生物_重庆卷.pdf) |
| 3369 | 2024 | 政治 | 上海 | 上海卷 | gztcc | supplement;gztcc_catalog;gztcc_text_source;supplement_partial_source | [PDF](../archive/政治/2024/上海/上海卷/2024_政治_上海卷.pdf) |
| 3346 | 2024 | 政治 | 全国 | 全国甲卷文综·政治 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/政治/2024/全国/全国甲卷文综·政治/2024_政治_全国甲卷文综·政治.pdf) |
| 3333 | 2024 | 政治 | 天津 | 天津卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2024/天津/天津卷/2024_政治_天津卷.pdf) |
| 3338 | 2024 | 政治 | 广西 | 广西卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2024/广西/广西卷/2024_政治_广西卷.pdf) |
| 3335 | 2024 | 政治 | 江苏 | 江苏卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2024/江苏/江苏卷/2024_政治_江苏卷.pdf) |
| 3337 | 2024 | 政治 | 江西 | 江西卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2024/江西/江西卷/2024_政治_江西卷.pdf) |
| 3334 | 2024 | 政治 | 河北 | 河北卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2024/河北/河北卷/2024_政治_河北卷.pdf) |
| 3372 | 2024 | 政治 | 海南 | 海南卷 | zujuan | supplement;zujuan_catalog;zujuan_text_source;supplement_partial_source | [PDF](../archive/政治/2024/海南/海南卷/2024_政治_海南卷.pdf) |
| 3340 | 2024 | 政治 | 甘肃 | 甘肃卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2024/甘肃/甘肃卷/2024_政治_甘肃卷.pdf) |
| 3336 | 2024 | 政治 | 福建 | 福建卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2024/福建/福建卷/2024_政治_福建卷.pdf) |
| 3352 | 2024 | 政治 | 贵州 | 贵州卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/政治/2024/贵州/贵州卷/2024_政治_贵州卷.pdf) |
| 3339 | 2024 | 政治 | 重庆 | 重庆卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2024/重庆/重庆卷/2024_政治_重庆卷.pdf) |
| 3287 | 2024 | 历史 | 天津 | 天津卷 | jillax-history | supplement;jillax_catalog;jillax_image_ocr_source | [PDF](../archive/历史/2024/天津/天津卷/2024_历史_天津卷.pdf) |
| 3273 | 2024 | 历史 | 广西 | 广西卷 | jillax-history | supplement;jillax_catalog;jillax_image_ocr_source | [PDF](../archive/历史/2024/广西/广西卷/2024_历史_广西卷.pdf) |
| 3294 | 2024 | 历史 | 江西 | 江西卷 | jillax-history | supplement;jillax_catalog;jillax_image_ocr_source | [PDF](../archive/历史/2024/江西/江西卷/2024_历史_江西卷.pdf) |
| 3272 | 2024 | 历史 | 河北 | 河北卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2024/河北/河北卷/2024_历史_河北卷.pdf) |
| 3291 | 2024 | 历史 | 海南 | 海南卷 | jillax-history | supplement;jillax_catalog;jillax_image_ocr_source | [PDF](../archive/历史/2024/海南/海南卷/2024_历史_海南卷.pdf) |
| 3288 | 2024 | 历史 | 福建 | 福建卷 | jillax-history | supplement;jillax_catalog;jillax_image_ocr_source | [PDF](../archive/历史/2024/福建/福建卷/2024_历史_福建卷.pdf) |
| 3289 | 2024 | 历史 | 贵州 | 贵州卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2024/贵州/贵州卷/2024_历史_贵州卷.pdf) |
| 3178 | 2024 | 地理 | 天津 | 天津卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2024/天津/天津卷/2024_地理_天津卷.pdf) |
| 3179 | 2024 | 地理 | 广西 | 广西卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2024/广西/广西卷/2024_地理_广西卷.pdf) |
| 3180 | 2024 | 地理 | 江苏 | 江苏卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2024/江苏/江苏卷/2024_地理_江苏卷.pdf) |
| 3181 | 2024 | 地理 | 河北 | 河北卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2024/河北/河北卷/2024_地理_河北卷.pdf) |
| 3182 | 2024 | 地理 | 海南 | 海南卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2024/海南/海南卷/2024_地理_海南卷.pdf) |
| 3183 | 2024 | 地理 | 贵州 | 贵州卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2024/贵州/贵州卷/2024_地理_贵州卷.pdf) |
| 3184 | 2024 | 地理 | 重庆 | 重庆卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2024/重庆/重庆卷/2024_地理_重庆卷.pdf) |
| 3371 | 2025 | 英语 | 上海 | 上海卷 | gztcc | supplement;gztcc_catalog;gztcc_text_source;supplement_partial_source | [PDF](../archive/英语/2025/上海/上海卷/2025_英语_上海卷.pdf) |
| 3370 | 2025 | 英语 | 天津 | 天津卷 | gztcc | supplement;gztcc_catalog;gztcc_text_source;supplement_partial_source | [PDF](../archive/英语/2025/天津/天津卷/2025_英语_天津卷.pdf) |
| 3264 | 2025 | 物理 | 全国 | 全国理综卷·物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2025/全国/全国理综卷·物理/2025_物理_全国理综卷·物理.pdf) |
| 3243 | 2025 | 物理 | 天津 | 天津卷 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/物理/2025/天津/天津卷/2025_物理_天津卷.pdf) |
| 3244 | 2025 | 物理 | 贵州 | 贵州卷 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/物理/2025/贵州/贵州卷/2025_物理_贵州卷.pdf) |
| 3341 | 2025 | 化学 | 全国 | 全国理综卷·化学 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/化学/2025/全国/全国理综卷·化学/2025_化学_全国理综卷·化学.pdf) |
| 3353 | 2025 | 化学 | 天津 | 天津卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/化学/2025/天津/天津卷/2025_化学_天津卷.pdf) |
| 3373 | 2025 | 化学 | 广西 | 广西卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source;supplement_partial_source | [PDF](../archive/化学/2025/广西/广西卷/2025_化学_广西卷.pdf) |
| 3366 | 2025 | 化学 | 海南 | 海南卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/化学/2025/海南/海南卷/2025_化学_海南卷.pdf) |
| 3354 | 2025 | 化学 | 贵州 | 贵州卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/化学/2025/贵州/贵州卷/2025_化学_贵州卷.pdf) |
| 3358 | 2025 | 生物 | 上海 | 上海卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/生物/2025/上海/上海卷/2025_生物_上海卷.pdf) |
| 3342 | 2025 | 生物 | 全国 | 全国理综卷·生物 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/生物/2025/全国/全国理综卷·生物/2025_生物_全国理综卷·生物.pdf) |
| 3357 | 2025 | 生物 | 天津 | 天津卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/生物/2025/天津/天津卷/2025_生物_天津卷.pdf) |
| 3363 | 2025 | 生物 | 广西 | 广西卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/生物/2025/广西/广西卷/2025_生物_广西卷.pdf) |
| 3362 | 2025 | 生物 | 江西 | 江西卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/生物/2025/江西/江西卷/2025_生物_江西卷.pdf) |
| 3364 | 2025 | 生物 | 海南 | 海南卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/生物/2025/海南/海南卷/2025_生物_海南卷.pdf) |
| 3323 | 2025 | 生物 | 甘肃 | 甘肃卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/生物/2025/甘肃/甘肃卷/2025_生物_甘肃卷.pdf) |
| 3365 | 2025 | 生物 | 贵州 | 贵州卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/生物/2025/贵州/贵州卷/2025_生物_贵州卷.pdf) |
| 3359 | 2025 | 政治 | 上海 | 上海卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/政治/2025/上海/上海卷/2025_政治_上海卷.pdf) |
| 3343 | 2025 | 政治 | 全国 | 全国文综卷·政治 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/政治/2025/全国/全国文综卷·政治/2025_政治_全国文综卷·政治.pdf) |
| 3360 | 2025 | 政治 | 浙江 | 浙江卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/政治/2025/浙江/浙江卷/2025_政治_浙江卷.pdf) |
| 3361 | 2025 | 政治 | 海南 | 海南卷 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/政治/2025/海南/海南卷/2025_政治_海南卷.pdf) |
| 3322 | 2025 | 政治 | 甘肃 | 甘肃卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2025/甘肃/甘肃卷/2025_政治_甘肃卷.pdf) |
| 3321 | 2025 | 政治 | 陕晋宁青 | 陕晋宁青卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2025/陕晋宁青/陕晋宁青卷/2025_政治_陕晋宁青卷.pdf) |
| 3275 | 2025 | 历史 | 上海 | 上海卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2025/上海/上海卷/2025_历史_上海卷.pdf) |
| 3344 | 2025 | 历史 | 全国 | 全国文综卷·历史 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/历史/2025/全国/全国文综卷·历史/2025_历史_全国文综卷·历史.pdf) |
| 3274 | 2025 | 历史 | 天津 | 天津卷 | jillax-history | supplement;jillax_catalog;jillax_image_ocr_source | [PDF](../archive/历史/2025/天津/天津卷/2025_历史_天津卷.pdf) |
| 3279 | 2025 | 历史 | 广西 | 广西卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2025/广西/广西卷/2025_历史_广西卷.pdf) |
| 3278 | 2025 | 历史 | 江西 | 江西卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2025/江西/江西卷/2025_历史_江西卷.pdf) |
| 3276 | 2025 | 历史 | 浙江 | 浙江卷（1月） | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2025/浙江/浙江卷（1月）/2025_历史_浙江卷1月.pdf) |
| 3290 | 2025 | 历史 | 海南 | 海南卷 | jillax-history | supplement;jillax_catalog;jillax_image_ocr_source | [PDF](../archive/历史/2025/海南/海南卷/2025_历史_海南卷.pdf) |
| 3277 | 2025 | 历史 | 福建 | 福建卷 | jillax-history | supplement;jillax_catalog;jillax_image_ocr_source | [PDF](../archive/历史/2025/福建/福建卷/2025_历史_福建卷.pdf) |
| 3292 | 2025 | 历史 | 贵州 | 贵州卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2025/贵州/贵州卷/2025_历史_贵州卷.pdf) |
| 3345 | 2025 | 地理 | 全国 | 全国文综卷·地理 | renrendoc | supplement;renrendoc_catalog;renrendoc_text_source | [PDF](../archive/地理/2025/全国/全国文综卷·地理/2025_地理_全国文综卷·地理.pdf) |
| 3185 | 2025 | 地理 | 天津 | 天津卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2025/天津/天津卷/2025_地理_天津卷.pdf) |
| 3186 | 2025 | 地理 | 广西 | 广西卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2025/广西/广西卷/2025_地理_广西卷.pdf) |
| 3187 | 2025 | 地理 | 江西 | 江西卷 | muque-geography | supplement;supplement_partial_or_unverified_source | [PDF](../archive/地理/2025/江西/江西卷/2025_地理_江西卷.pdf) |
| 3188 | 2025 | 地理 | 海南 | 海南卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2025/海南/海南卷/2025_地理_海南卷.pdf) |
| 3189 | 2025 | 地理 | 甘肃 | 甘肃卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2025/甘肃/甘肃卷/2025_地理_甘肃卷.pdf) |
| 3190 | 2025 | 地理 | 福建 | 福建卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2025/福建/福建卷/2025_地理_福建卷.pdf) |
| 3376 | 2026 | 语文 | 上海 | 上海卷 | gztcc | supplement;gztcc_catalog;gztcc_text_source;supplement_partial_source | [PDF](../archive/语文/2026/上海/上海卷/2026_语文_上海卷.pdf) |
| 3375 | 2026 | 语文 | 北京 | 北京卷 | sohu | supplement;sohu_catalog;sohu_text_source;supplement_partial_source | [PDF](../archive/语文/2026/北京/北京卷/2026_语文_北京卷.pdf) |
| 3295 | 2026 | 语文 | 天津 | 天津卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/语文/2026/天津/天津卷/2026_语文_天津卷.pdf) |
| 3246 | 2026 | 数学 | 上海 | 上海卷 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2026/上海/上海卷/2026_数学_上海卷.pdf) |
| 3245 | 2026 | 数学 | 北京 | 北京卷 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/数学/2026/北京/北京卷/2026_数学_北京卷.pdf) |
| 3384 | 2026 | 英语 | 北京 | 北京卷 | zxxk | supplement;zxxk_catalog;zxxk_text_source;supplement_partial_source | [PDF](../archive/英语/2026/北京/北京卷/2026_英语_北京卷.pdf) |
| 3296 | 2026 | 英语 | 天津 | 天津卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/英语/2026/天津/天津卷/2026_英语_天津卷.pdf) |
| 3248 | 2026 | 物理 | 上海 | 上海卷 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/物理/2026/上海/上海卷/2026_物理_上海卷.pdf) |
| 3265 | 2026 | 物理 | 全国 | 全国理综卷·物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2026/全国/全国理综卷·物理/2026_物理_全国理综卷·物理.pdf) |
| 3247 | 2026 | 物理 | 北京 | 北京卷 | qingshuo | supplement;qingshuo_curated | [PDF](../archive/物理/2026/北京/北京卷/2026_物理_北京卷.pdf) |
| 3385 | 2026 | 物理 | 广西 | 广西卷 | zxxk | supplement;zxxk_catalog;zxxk_text_source;supplement_partial_source | [PDF](../archive/物理/2026/广西/广西卷/2026_物理_广西卷.pdf) |
| 3249 | 2026 | 物理 | 浙江 | 浙江卷（1月） | qingshuo | supplement;qingshuo_curated | [PDF](../archive/物理/2026/浙江/浙江卷（1月）/2026_物理_浙江卷1月.pdf) |
| 3250 | 2026 | 物理 | 浙江 | 浙江卷（6月） | qingshuo | supplement;qingshuo_curated | [PDF](../archive/物理/2026/浙江/浙江卷（6月）/2026_物理_浙江卷6月.pdf) |
| 3377 | 2026 | 物理 | 海南 | 海南卷 | gztcc | supplement;gztcc_catalog;gztcc_text_source;supplement_partial_source | [PDF](../archive/物理/2026/海南/海南卷/2026_物理_海南卷.pdf) |
| 3266 | 2026 | 物理 | 重庆 | 重庆卷·物理 | deekur-physics | supplement;deekur_physics_textlayer | [PDF](../archive/物理/2026/重庆/重庆卷·物理/2026_物理_重庆卷·物理.pdf) |
| 3299 | 2026 | 化学 | 上海 | 上海卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2026/上海/上海卷/2026_化学_上海卷.pdf) |
| 3379 | 2026 | 化学 | 全国 | 全国理综卷·化学 | gztcc | supplement;gztcc_catalog;gztcc_image_ocr_source;supplement_partial_source | [PDF](../archive/化学/2026/全国/全国理综卷·化学/2026_化学_全国理综卷·化学.pdf) |
| 3297 | 2026 | 化学 | 北京 | 北京卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2026/北京/北京卷/2026_化学_北京卷.pdf) |
| 3298 | 2026 | 化学 | 天津 | 天津卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2026/天津/天津卷/2026_化学_天津卷.pdf) |
| 3300 | 2026 | 化学 | 山东 | 山东卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2026/山东/山东卷/2026_化学_山东卷.pdf) |
| 3303 | 2026 | 化学 | 广西 | 广西卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2026/广西/广西卷/2026_化学_广西卷.pdf) |
| 3302 | 2026 | 化学 | 江西 | 江西卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2026/江西/江西卷/2026_化学_江西卷.pdf) |
| 3304 | 2026 | 化学 | 海南 | 海南卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2026/海南/海南卷/2026_化学_海南卷.pdf) |
| 3301 | 2026 | 化学 | 湖北 | 湖北卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2026/湖北/湖北卷/2026_化学_湖北卷.pdf) |
| 3306 | 2026 | 化学 | 甘肃 | 甘肃卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2026/甘肃/甘肃卷/2026_化学_甘肃卷.pdf) |
| 3305 | 2026 | 化学 | 重庆 | 重庆卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/化学/2026/重庆/重庆卷/2026_化学_重庆卷.pdf) |
| 3386 | 2026 | 生物 | 上海 | 上海卷 | gztcc | supplement;gztcc_catalog;gztcc_image_ocr_source;recalled_version;supplement_partial_source | [PDF](../archive/生物/2026/上海/上海卷/2026_生物_上海卷.pdf) |
| 3380 | 2026 | 生物 | 全国 | 全国理综卷·生物 | gztcc | supplement;gztcc_catalog;gztcc_image_ocr_source;supplement_partial_source | [PDF](../archive/生物/2026/全国/全国理综卷·生物/2026_生物_全国理综卷·生物.pdf) |
| 3307 | 2026 | 生物 | 北京 | 北京卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/生物/2026/北京/北京卷/2026_生物_北京卷.pdf) |
| 3308 | 2026 | 生物 | 天津 | 天津卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/生物/2026/天津/天津卷/2026_生物_天津卷.pdf) |
| 3311 | 2026 | 生物 | 广西 | 广西卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/生物/2026/广西/广西卷/2026_生物_广西卷.pdf) |
| 3309 | 2026 | 生物 | 江苏 | 江苏卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/生物/2026/江苏/江苏卷/2026_生物_江苏卷.pdf) |
| 3310 | 2026 | 生物 | 浙江 | 浙江卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/生物/2026/浙江/浙江卷/2026_生物_浙江卷.pdf) |
| 3313 | 2026 | 生物 | 甘肃 | 甘肃卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/生物/2026/甘肃/甘肃卷/2026_生物_甘肃卷.pdf) |
| 3312 | 2026 | 生物 | 重庆 | 重庆卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/生物/2026/重庆/重庆卷/2026_生物_重庆卷.pdf) |
| 3315 | 2026 | 政治 | 上海 | 上海卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2026/上海/上海卷/2026_政治_上海卷.pdf) |
| 3381 | 2026 | 政治 | 全国 | 全国文综卷·政治 | gztcc | supplement;gztcc_catalog;gztcc_image_ocr_source;supplement_partial_source | [PDF](../archive/政治/2026/全国/全国文综卷·政治/2026_政治_全国文综卷·政治.pdf) |
| 3314 | 2026 | 政治 | 天津 | 天津卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2026/天津/天津卷/2026_政治_天津卷.pdf) |
| 3318 | 2026 | 政治 | 安徽 | 安徽卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2026/安徽/安徽卷/2026_政治_安徽卷.pdf) |
| 3316 | 2026 | 政治 | 江苏 | 江苏卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2026/江苏/江苏卷/2026_政治_江苏卷.pdf) |
| 3378 | 2026 | 政治 | 江西 | 江西卷 | gztcc | supplement;gztcc_catalog;gztcc_text_source;supplement_partial_source | [PDF](../archive/政治/2026/江西/江西卷/2026_政治_江西卷.pdf) |
| 3317 | 2026 | 政治 | 浙江 | 浙江卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2026/浙江/浙江卷/2026_政治_浙江卷.pdf) |
| 3319 | 2026 | 政治 | 甘肃 | 甘肃卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2026/甘肃/甘肃卷/2026_政治_甘肃卷.pdf) |
| 3387 | 2026 | 政治 | 贵州 | 贵州卷 | gztcc | supplement;gztcc_catalog;gztcc_image_ocr_source;recalled_version;supplement_partial_source | [PDF](../archive/政治/2026/贵州/贵州卷/2026_政治_贵州卷.pdf) |
| 3320 | 2026 | 政治 | 黑吉辽蒙 | 黑吉辽蒙卷 | gaokzx | supplement;gaokzx_catalog;gaokzx_image_ocr_source | [PDF](../archive/政治/2026/黑吉辽蒙/黑吉辽蒙卷/2026_政治_黑吉辽蒙卷.pdf) |
| 3382 | 2026 | 历史 | 全国 | 全国文综卷·历史 | gztcc | supplement;gztcc_catalog;gztcc_image_ocr_source;supplement_partial_source | [PDF](../archive/历史/2026/全国/全国文综卷·历史/2026_历史_全国文综卷·历史.pdf) |
| 3280 | 2026 | 历史 | 北京 | 北京卷 | jillax-history | supplement;jillax_catalog;jillax_image_ocr_source | [PDF](../archive/历史/2026/北京/北京卷/2026_历史_北京卷.pdf) |
| 3281 | 2026 | 历史 | 天津 | 天津卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2026/天津/天津卷/2026_历史_天津卷.pdf) |
| 3283 | 2026 | 历史 | 江西 | 江西卷 | jillax-history | supplement;jillax_catalog;supplement_partial_source | [PDF](../archive/历史/2026/江西/江西卷/2026_历史_江西卷.pdf) |
| 3282 | 2026 | 历史 | 河北 | 河北卷 | jillax-history | supplement;jillax_catalog;jillax_image_ocr_source | [PDF](../archive/历史/2026/河北/河北卷/2026_历史_河北卷.pdf) |
| 3285 | 2026 | 历史 | 海南 | 海南卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2026/海南/海南卷/2026_历史_海南卷.pdf) |
| 3284 | 2026 | 历史 | 湖北 | 湖北卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2026/湖北/湖北卷/2026_历史_湖北卷.pdf) |
| 3286 | 2026 | 历史 | 甘肃 | 甘肃卷 | jillax-history | supplement;jillax_catalog | [PDF](../archive/历史/2026/甘肃/甘肃卷/2026_历史_甘肃卷.pdf) |
| 3293 | 2026 | 历史 | 重庆 | 重庆卷 | jillax-history | supplement;jillax_catalog;jillax_image_ocr_source | [PDF](../archive/历史/2026/重庆/重庆卷/2026_历史_重庆卷.pdf) |
| 3191 | 2026 | 地理 | 上海 | 上海卷 | muque-geography | supplement;supplement_partial_or_unverified_source | [PDF](../archive/地理/2026/上海/上海卷/2026_地理_上海卷.pdf) |
| 3192 | 2026 | 地理 | 云南 | 云南卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2026/云南/云南卷/2026_地理_云南卷.pdf) |
| 3383 | 2026 | 地理 | 全国 | 全国文综卷·地理 | gztcc | supplement;gztcc_catalog;gztcc_image_ocr_source;supplement_partial_source | [PDF](../archive/地理/2026/全国/全国文综卷·地理/2026_地理_全国文综卷·地理.pdf) |
| 3193 | 2026 | 地理 | 北京 | 北京卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2026/北京/北京卷/2026_地理_北京卷.pdf) |
| 3194 | 2026 | 地理 | 天津 | 天津卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2026/天津/天津卷/2026_地理_天津卷.pdf) |
| 3195 | 2026 | 地理 | 江西 | 江西卷 | muque-geography | supplement;supplement_partial_or_unverified_source | [PDF](../archive/地理/2026/江西/江西卷/2026_地理_江西卷.pdf) |
| 3196 | 2026 | 地理 | 河南 | 河南卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2026/河南/河南卷/2026_地理_河南卷.pdf) |
| 3197 | 2026 | 地理 | 浙江 | 浙江卷（1月） | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2026/浙江/浙江卷（1月）/2026_地理_浙江卷1月.pdf) |
| 3198 | 2026 | 地理 | 浙江 | 浙江卷（6月） | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2026/浙江/浙江卷（6月）/2026_地理_浙江卷6月.pdf) |
| 3199 | 2026 | 地理 | 海南 | 海南卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2026/海南/海南卷/2026_地理_海南卷.pdf) |
| 3200 | 2026 | 地理 | 湖北 | 湖北卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2026/湖北/湖北卷/2026_地理_湖北卷.pdf) |
| 3201 | 2026 | 地理 | 甘肃 | 甘肃卷 | muque-geography | supplement;muque_verified_full | [PDF](../archive/地理/2026/甘肃/甘肃卷/2026_地理_甘肃卷.pdf) |
| 3388 | 2026 | 地理 | 贵州 | 贵州卷 | gztcc | supplement;gztcc_catalog;gztcc_image_ocr_source;recalled_version;supplement_partial_source | [PDF](../archive/地理/2026/贵州/贵州卷/2026_地理_贵州卷.pdf) |
| 3202 | 2026 | 地理 | 重庆 | 重庆卷 | muque-geography | supplement;supplement_partial_or_unverified_source | [PDF](../archive/地理/2026/重庆/重庆卷/2026_地理_重庆卷.pdf) |

## 8. 尚未纳入 / 下一步补全

- **2008–2026 剩余缺失/占位格（120 格）**：按科目 语文 24、英语 25、化学 14、生物 14、政治 18、历史 15、地理 10。优先补全 2008–2011 年早期地方卷（辽宁/安徽/福建/江西/湖北/重庆/宁夏等）及 2024–2026 年政治/化学/生物/英语/语文等选考科目。
- **1952–2007 年其他科目**：语文、英语、化学、生物、政治、历史等早期全国/分省卷尚未系统纳入；地理仅补充 2006–2007 四川/重庆文综地理部分。可参考 [SOURCES.md](../SOURCES.md) 第 4 节列出的开源项目继续补全。
- **答案与评分细则**：当前目录以完整试卷文本为主，未系统收录参考答案、评分细则和听力音频（英语听力音频未纳入本仓库）。
- **质量复核**：详见 [QUALITY.md](QUALITY.md) 与独立审查报告 [AUDIT.md](AUDIT.md)；`analysis_version`（25 条，含答案/解析）、`recalled_version`（10 条，回忆整理）、`source_uncertain` 等标记的试卷建议优先用其他公开来源替换。`ocr_watermark_residue`（原 363 条正文水印残留）已于 2026-12-18 第二轮清理并重建 MD/DOCX/PDF，当前 0 条，明细见 [`catalog/watermark_cleanup_report.csv`](../catalog/watermark_cleanup_report.csv)。补充来源中的 partial/未核验与图版 OCR 试卷也建议按 `source_url` 复核。
- **重复副本与口径**：656 条共用卷副本（120 组）不是额外试卷；引用数量时请区分「目录记录数 3391」与「不同文本数 2735」，详见 [`catalog/shared_text_groups.csv`](../catalog/shared_text_groups.csv)。

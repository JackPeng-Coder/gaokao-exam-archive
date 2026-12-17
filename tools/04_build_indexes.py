# -*- coding: utf-8 -*-
"""Step 4: generate README, subject/year/region/full indexes and coverage/quality docs."""
import os, sys, json, csv, time, collections, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from common import *

sys.stdout.reconfigure(encoding='utf-8')


def fmt_bytes(n):
    n = float(n or 0)
    if n >= 1e9:
        return f'{n/1e9:.2f} GB'
    if n >= 1e6:
        return f'{n/1e6:.1f} MB'
    return f'{n/1e3:.0f} KB'


def ulink(path):
    # keep CJK readable in Markdown source; only encode characters that break Markdown links
    return (path.replace('%', '%25').replace(' ', '%20').replace('(', '%28')
            .replace(')', '%29').replace('#', '%23').replace('?', '%3F'))


def plinks(r, prefix=''):
    return f"[PDF]({prefix}{ulink(r['pdf_path'])}) · [DOCX]({prefix}{ulink(r['docx_path'])}) · [MD]({prefix}{ulink(r['md_path'])})"


def plabel(r):
    if r['kind'] == 'dee':
        extra = '' if r['coverage_regions'] in ('全国', r['area']) else f"，{r['coverage_regions']}"
        return f"{r['area']} · {r['paper_type']}{extra}"
    return f"{r['area']} · {r['paper_type']}"


def mlist(r, prefix='', show_subject=False):
    subj = f"{r['subject']} · " if show_subject else ''
    flags = f" ⚠`{r['quality_flags']}`" if r['quality_flags'] else ''
    return f"- {r['year']} · {subj}{plabel(r)} — {plinks(r, prefix)}{flags}"


def main():
    records = load_records()
    stats = json.load(open(os.path.join(CATALOG, 'stats.json'), encoding='utf-8'))
    built = [r for r in records if r.get('built', True)]
    total = len(records)
    mdcounts = collections.Counter(r.get('md_ocr', '') for r in records)
    n_ocr_hist = mdcounts.get('pymupdf+rapidocr', 0)
    n_hist_text = sum(v for k, v in mdcounts.items() if k in ('pymupdf', 'pymupdf-textlayer'))
    text_pages = stats.get('text_pdf_pages', 0)
    total_pdf_chars = stats.get('total_pdf_chars', 0)
    hist_counts = collections.Counter(r['subject'] for r in records if r['year'] < 2008)
    hist_txt = '、'.join(f"{s} {hist_counts[s]} 套" for s in SUBJECTS if hist_counts.get(s))
    b = stats.get('build', {})
    ensure_dir(os.path.join(ROOT, 'indexes'))
    ensure_dir(os.path.join(ROOT, 'docs'))
    by_year = collections.defaultdict(list)
    by_subject = collections.defaultdict(list)
    by_area = collections.defaultdict(list)
    for r in records:
        by_year[r['year']].append(r)
        by_subject[r['subject']].append(r)
        by_area[r['area']].append(r)

    # ============ subject READMEs ============
    for subj in SUBJECTS:
        rs = by_subject[subj]
        ymin, ymax = min(r['year'] for r in rs), max(r['year'] for r in rs)
        lines = [f"# {subj} · 历年高考真题", '',
                 f"共 **{len(rs)}** 套，覆盖 **{ymin}–{ymax}** 年。每套试卷提供 `PDF`（文本重排 · 可检索）、`DOCX`（可编辑文本版）、`MD`（可检索 Markdown）三种格式，三者同源排版；2008–2026 年部分基础卷在对应页末附原卷页面影像（`assets/`，PDF/DOCX 内嵌、MD 相对链接）。",
                 '', '> 目录结构：`<年份>/<地区>/<卷种>/<年份_科目_卷种>.{pdf,docx,md}`。质检查询请看 [完整目录](../../indexes/full-catalog.md) 与 [质检说明](../../docs/QUALITY.md)。', '']
        cy = collections.Counter(r['year'] for r in rs)
        lines.append('## 年份速览')
        lines.append('')
        lines.append(' | '.join(f"[{y}](#y{y})（{cy[y]}）" for y in sorted(cy)))
        lines.append('')
        for y in sorted(cy):
            lines.append(f'<a id="y{y}"></a>')
            lines.append(f"## {y} 年（{cy[y]} 套）")
            lines.append('')
            for r in sorted(by_year[y], key=lambda x: (SUBJECT_ORDER.get(x['subject'], 99), x['area'], x['paper_type'], x['slug'])):
                if r['subject'] != subj:
                    continue
                rel_pdf = r['pdf_path'][len(f'archive/{subj}/'):]
                rel_md = r['md_path'][len(f'archive/{subj}/'):]
                rel_docx = r['docx_path'][len(f'archive/{subj}/'):]
                flag = f" ⚠ `{r['quality_flags']}`" if r['quality_flags'] else ''
                lines.append(f"- **{plabel(r)}** — [PDF]({ulink(rel_pdf)}) · [DOCX]({ulink(rel_docx)}) · [MD]({ulink(rel_md)}) · {r['pages']} 页{flag}")
            lines.append('')
        open(os.path.join(ARCHIVE, subj, 'README.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
        open(os.path.join(ARCHIVE, subj, 'README.md'), 'a', encoding='utf-8', newline='\n').write('\n')

    # ============ indexes/by-subject.md ============
    lines = ['# 按科目浏览', '', '共 9 个科目；每套试卷列出 PDF / DOCX / MD 三种格式。返回 [索引首页](README.md) · [仓库首页](../README.md)。', '']
    for subj in SUBJECTS:
        rs = by_subject[subj]
        lines.append(f'<a id="{subj}"></a>')
        lines.append(f"## {subj}（{len(rs)} 套）")
        lines.append('')
        lines.append('科目说明：[archive/' + subj + '/README.md](' + '../archive/' + ulink(subj) + '/README.md)')
        lines.append('')
        for y in sorted(set(r['year'] for r in rs), reverse=True):
            lines.append(f"### {y} 年")
            lines.append('')
            for r in sorted(by_year[y], key=lambda x: (x['area'], x['paper_type'], x['slug'])):
                if r['subject'] != subj:
                    continue
                flag = f" ⚠ `{r['quality_flags']}`" if r['quality_flags'] else ''
                lines.append(f"- {plabel(r)} — {plinks(r, '../')}{flag}")
            lines.append('')
    open(os.path.join(ROOT, 'indexes', 'by-subject.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))

    # ============ indexes/by-year.md ============
    lines = ['# 按年份浏览', '', '返回 [索引首页](README.md) · [仓库首页](../README.md)。', '',
             '## 年份总览', '', '| 年份 | 套数 | ' + ' | '.join(SUBJECTS) + ' |', '| ---: | ---: | ' + ' | '.join(['---:'] * 9) + ' |']
    sy = collections.Counter((r['subject'], r['year']) for r in records)
    for y in sorted(by_year, reverse=True):
        lines.append(f"| [{y}](#y{y}) | {len(by_year[y])} | " + ' | '.join(str(sy.get((s, y), 0)) for s in SUBJECTS) + ' |')
    lines.append('')
    for y in sorted(by_year, reverse=True):
        lines.append(f'<a id="y{y}"></a>')
        lines.append(f"## {y} 年（{len(by_year[y])} 套）")
        lines.append('')
        for subj in SUBJECTS:
            rs = [r for r in by_year[y] if r['subject'] == subj]
            if not rs:
                continue
            lines.append(f"### {subj}（{len(rs)}）")
            lines.append('')
            for r in sorted(rs, key=lambda x: (x['area'], x['paper_type'], x['slug'])):
                flag = f" ⚠ `{r['quality_flags']}`" if r['quality_flags'] else ''
                lines.append(f"- {plabel(r)} — {plinks(r, '../')}{flag}")
            lines.append('')
    open(os.path.join(ROOT, 'indexes', 'by-year.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))

    # ============ indexes/full-catalog.md ============
    lines = ['# 完整目录（全部试卷）', '',
             f"共 **{total}** 套试卷。列：序号、年份、科目、地区、卷种、页数、三格式链接、质检标记。机器可读版见 [`catalog/papers.csv`](../catalog/papers.csv)。", '',
             '返回 [索引首页](README.md) · [仓库首页](../README.md)。', '',
             '| # | 年份 | 科目 | 地区 | 卷种 | 页数 | PDF | DOCX | MD | 质检标记 |',
             '| ---: | ---: | --- | --- | --- | ---: | --- | --- | --- | --- |']
    for r in records:
        flags = r['quality_flags'].replace(';', ' ') if r['quality_flags'] else '—'
        lines.append(f"| {r['seq']} | {r['year']} | {r['subject']} | {r['area']} | {r['paper_type']} | {r['pages']} | "
                     f"[PDF](../{ulink(r['pdf_path'])}) | [DOCX](../{ulink(r['docx_path'])}) | [MD](../{ulink(r['md_path'])}) | {flags} |")
    open(os.path.join(ROOT, 'indexes', 'full-catalog.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')

    # ============ indexes/by-region.md ============
    cov = read_csv(os.path.join(CATALOG, 'coverage_matrix.csv'))
    cov_by_region = collections.defaultdict(lambda: collections.Counter())
    for c in cov:
        st = c['状态']
        if st in ('missing', 'placeholder'):
            cov_by_region[c['地区']]['missing'] += 1
        elif st == 'analysis_only':
            cov_by_region[c['地区']]['analysis_only'] += 1
        else:
            cov_by_region[c['地区']]['covered'] += 1
        cov_by_region[c['地区']]['total'] += 1
    miss = read_csv(os.path.join(CATALOG, 'missing_or_partial.csv'))
    miss_by_region = collections.defaultdict(list)
    for m in miss:
        miss_by_region[m['地区']].append(m)
    lines = ['# 按地区浏览', '',
             '2008–2026 年九科覆盖情况来自上游 `coverage_matrix.csv`（每省 19 年 × 9 科 = 171 格；全国卷作为公共卷映射到各省格）。「本库实收」为本仓库实际归档的独立试卷数（跨省共用卷计入 `全国`，不重复计入各省）。', '',
             '返回 [索引首页](README.md) · [仓库首页](../README.md)。', '',
             '| 地区 | 2008–2026 覆盖格 | 覆盖率 | 缺失/占位 | 本库实收套数 | 其中 1952–2007 |', '| --- | ---: | ---: | ---: | ---: | ---: |']
    provinces_sorted = sorted(PROVINCES, key=lambda p: (-cov_by_region[p]['covered'], p))
    for p in provinces_sorted:
        c = cov_by_region[p]
        rs = by_area.get(p, [])
        hist_n = sum(1 for r in rs if r['year'] < 2008)
        rate = f"{c['covered']/c['total']*100:.1f}%" if c['total'] else '—'
        lines.append(f"| [{p}](#{REGION_CODES.get(p, 'x')}) | {c['covered']}/{c['total']} | {rate} | {c['missing'] + c['analysis_only']} | {len(rs)} | {hist_n} |")
    other_areas = sorted(a for a in by_area if a not in PROVINCES and a != '全国')
    lines.append('')
    lines.append(f"另有全国卷及跨省/历史地区：`全国`（{len(by_area.get('全国', []))} 套）" + ''.join(f"、`{a}`（{len(by_area[a])} 套）" for a in other_areas) + '。')
    lines.append('')
    for p in provinces_sorted + ['全国'] + other_areas:
        c = cov_by_region.get(p, collections.Counter())
        lines.append(f'<a id="{REGION_CODES.get(p, p)}"></a>')
        lines.append(f"## {p}" + (f"（2008–2026 覆盖 {c['covered']}/{c['total']} 格，缺失/占位 {c['missing']} 格）" if c['total'] else ''))
        lines.append('')
        rs = by_area.get(p, [])
        if rs:
            yrs = sorted(set(r['year'] for r in rs))
            lines.append(f"本库实收 **{len(rs)}** 套，年份：{', '.join(map(str, yrs))}。")
            lines.append('')
            lines.append('- 查看该地区试卷：' + ' · '.join(f"[{s}](../archive/{ulink(s)}/README.md)" for s in SUBJECTS if any(r['subject'] == s for r in rs)))
            lines.append('')
        if p in miss_by_region:
            g = collections.Counter((m['年份'], m['科目']) for m in miss_by_region[p])
            lines.append('缺失/占位格（年份-科目，括号内为状态）：' + '；'.join(f"{y}-{s}（{'/'.join(sorted(set(m['状态'] for m in miss_by_region[p] if m['年份'] == y and m['科目'] == s)))}）" for (y, s) in sorted(g)))
            lines.append('')
    open(os.path.join(ROOT, 'indexes', 'by-region.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))

    # ============ indexes/README.md ============
    idx = f"""# 索引总览

- [按科目浏览](by-subject.md)：九科各自按年份列出全部试卷（PDF / DOCX / MD）。
- [按年份浏览](by-year.md)：1952–2026 年逐年列出，含年份 × 科目总览表。
- [按地区浏览](by-region.md)：31 个省级地区 + 全国 + 历史跨省卷，附 2008–2026 覆盖与缺失格。
- [完整目录](full-catalog.md)：{total} 套试卷的一张大表（序号、元数据、三格式链接、质检标记）。
- 各科入口：{' · '.join(f'[{s}](../archive/{s}/README.md)' for s in SUBJECTS)}
- 机器可读目录：[`catalog/papers.csv`](../catalog/papers.csv) · 覆盖率矩阵：[`catalog/coverage_matrix.csv`](../catalog/coverage_matrix.csv) · 缺口清单：[`catalog/missing_or_partial.csv`](../catalog/missing_or_partial.csv)

返回 [仓库首页](../README.md)。
"""
    open(os.path.join(ROOT, 'indexes', 'README.md'), 'w', encoding='utf-8', newline='\n').write(idx)

    # ============ docs/COVERAGE.md ============
    syear = read_csv(os.path.join(CATALOG, 'summary_by_year_subject.csv'))
    yr_tot = collections.defaultdict(lambda: collections.Counter())
    for r in syear:
        y = int(r['年份']); s = r['科目']
        yr_tot[y]['total'] += int(r['总格数']); yr_tot[y]['covered'] += int(r['已覆盖']); yr_tot[y]['missing'] += int(r['缺失']); yr_tot[y]['analysis'] += int(r['仅解析'])
        yr_tot[y][s] = int(r['已覆盖'])
    cov_ok = sum(collections.Counter(c['状态'] for c in cov).values()) and (sum(1 for c in cov if c['状态'] not in ('missing', 'placeholder', 'analysis_only')))
    cov_missing = sum(1 for c in cov if c['状态'] in ('missing', 'placeholder'))
    cov_analysis = sum(1 for c in cov if c['状态'] == 'analysis_only')
    lines = ['# 覆盖范围与缺口报告', '',
             f"生成时间：{time.strftime('%Y-%m-%d')}。数据口径：本仓库实收独立试卷 {total} 套（全部具备可检索文本版 PDF/DOCX/MD，2008–2026 年部分基础卷另附原卷页面影像）；2008–2026 覆盖矩阵来自 biabwish/gaokao-papers-index。", '',
             '## 1. 总览', '',
             '| 范围 | 科目 | 覆盖情况 | 实收独立试卷 |', '| --- | --- | --- | ---: |',
             f"| 1952–2007 | 数学、物理、地理（2006–2007 补充） | 1952–1965 全国卷及 1958 分省卷、1977 恢复高考各省卷、1980s–2007 全国/分省卷、2000–2007 春季高考等；1966–1976 停招；2006–2007 四川/重庆文综地理 4 套 | {sum(1 for r in records if r['year'] < 2008)} |",
             f"| 2008–2026 | 语文、数学、英语、物理、化学、生物、政治、历史、地理 | 覆盖矩阵 {cov_ok + cov_analysis + cov_missing} 格：已覆盖 {cov_ok}（{cov_ok/(cov_ok+cov_analysis+cov_missing)*100:.2f}%，其中补充 {stats.get('supplement_filled_cells', 0)} 格、共用卷映射 {stats.get('mapped_common_cells', 0)} 格）、仅解析 {cov_analysis}、缺失/占位 {cov_missing}（{cov_missing/(cov_ok+cov_analysis+cov_missing)*100:.2f}%） | {sum(1 for r in records if r['year'] >= 2008)} |",
             f"| **合计** | 九科（历史含数理 + 2006–2007 地理） | 1952–2026（不含停招期） | **{total}** |", '',
             '> 说明：覆盖矩阵的「格」是「年份 × 科目 × 省级地区」；通用全国卷只保存一份但映射到多个省份格，因此「已覆盖格数」远大于独立试卷数。缺失格不代表该考试不存在，而是本仓库/上游尚未收录到可用的完整原卷。', '',
             '## 2. 2008–2026 年：按年份', '',
             '| 年份 | 应覆盖格 | 已覆盖 | 仅解析 | 缺失/占位 | 缺失率 | 本库独立试卷 |', '| ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
    for y in sorted(yr_tot):
        t = yr_tot[y]
        lines.append(f"| {y} | {t['total']} | {t['covered']} | {t['analysis']} | {t['missing']} | {t['missing']/t['total']*100:.2f}% | {len(by_year.get(y, []))} |")
    lines += ['', '## 3. 2008–2026 年：年份 × 科目（已覆盖格数 / 应覆盖格数）', '',
              '| 年份 | ' + ' | '.join(SUBJECTS) + ' | 合计 |', '| ---: | ' + ' | '.join(['---:'] * 9) + ' | ---: |']
    for y in sorted(yr_tot):
        t = yr_tot[y]
        lines.append(f"| {y} | " + ' | '.join(f"{t.get(s, 0)}/31" for s in SUBJECTS) + f" | {t['covered']}/{t['total']} |")
    lines += ['', '## 4. 2008–2026 年：按科目', '', '| 科目 | 覆盖格 | 缺失/占位格 | 缺失率 | 独立试卷数 |', '| --- | ---: | ---: | ---: | ---: |']
    subj_cov = collections.defaultdict(lambda: [0, 0])
    for c in cov:
        if c['状态'] in ('missing', 'placeholder', 'analysis_only'):
            subj_cov[c['科目']][1] += 1
        else:
            subj_cov[c['科目']][0] += 1
    for s in SUBJECTS:
        a, m = subj_cov[s]
        lines.append(f"| {s} | {a} | {m} | {m/(a+m)*100:.2f}% | {sum(1 for r in records if r['subject'] == s and r['year'] >= 2008)} |")
    lines += ['', '## 5. 缺失/占位格明细（按年份 × 科目 汇总）', '',
              '完整逐格清单见 [`catalog/missing_or_partial.csv`](../catalog/missing_or_partial.csv)（含缺失与占位来源说明）。', '',
              '| 年份 | 科目 | 格数 | 状态 | 涉及地区 |', '| ---: | --- | ---: | --- | --- |']
    grp = collections.defaultdict(list)
    for m in miss:
        grp[(int(m['年份']), m['科目'])].append(m)
    for (y, s) in sorted(grp, key=lambda k: (k[0], SUBJECT_ORDER.get(k[1], 99))):
        ms = grp[(y, s)]
        sts = '/'.join(sorted(set(x['状态'] for x in ms)))
        regions = '、'.join(x['地区'] for x in ms)
        lines.append(f"| {y} | {s} | {len(ms)} | {sts} | {regions} |")
    lines += ['', '## 6. 1952–2007 年（数学、物理、地理）逐年覆盖', '', '| 年份 | 数学 | 物理 | 地理 |', '| ---: | ---: | ---: | ---: |']
    hist_pairs = collections.Counter((r['year'], r['subject']) for r in records if r['year'] < 2008)
    for y in sorted(set(r['year'] for r in records if r['year'] < 2008)):
        lines.append(f"| {y} | {hist_pairs.get((y, '数学'), 0)} | {hist_pairs.get((y, '物理'), 0)} | {hist_pairs.get((y, '地理'), 0)} |")
    # supplement summary
    ex = [r for r in records if r.get('kind') == 'extra']
    src_cnt = collections.Counter(r['source_group'] for r in ex)
    src_cells = collections.defaultdict(set)
    for r in ex:
        for c in r.get('missing_cells') or []: src_cells[r['source_group']].add(c)
    src_subj = collections.defaultdict(collections.Counter)
    for g, cs in src_cells.items():
        src_subj[g] = collections.Counter(c.split('|')[1] for c in cs)
    srows = read_csv(os.path.join(CATALOG, 'supplements.csv'))
    lines += ['', '## 7. 本轮补全明细（补充试卷 + 共用卷映射）', '',
              f"本轮共补入 **{len(ex)}** 套试卷，填补 2008–2026 覆盖缺口 **{stats.get('supplement_filled_cells', 0)} 格**；另将 2008 安徽/福建 综合科（全国Ⅰ卷共用）映射到已有全国Ⅰ卷文本，填补 **{stats.get('mapped_common_cells', 0)} 格**（见 [`catalog/common_mappings.csv`](../catalog/common_mappings.csv)）。合计填补 **{stats.get('supplement_filled_cells', 0) + stats.get('mapped_common_cells', 0)} 格**，覆盖率 93.13% → {cov_ok/(cov_ok+cov_analysis+cov_missing)*100:.2f}%；并补充 2006–2007 地理 4 套。逐卷清单见 [`catalog/supplements.csv`](../catalog/supplements.csv)。", '',
              '| 来源 | 新增套数 | 填补缺口格 | 科目分布（格） |', '| --- | ---: | ---: | --- |']
    for g in sorted(src_cnt, key=lambda x: -src_cnt[x]):
        dist = '、'.join(f"{k} {v}" for k, v in src_subj[g].most_common()) or '—（历史补充）'
        lines.append(f"| `{g}` | {src_cnt[g]} | {len(src_cells[g])} | {dist} |")
    lines += ['', '### 补充试卷逐卷清单', '', '| 序号 | 年份 | 科目 | 地区 | 卷种 | 来源 | 标记 | 链接 |', '| ---: | ---: | --- | --- | --- | --- | --- | --- |']
    for r in srows:
        lines.append(f"| {r['seq']} | {r['year']} | {r['subject']} | {r['area']} | {r['paper_type']} | {r['source_group'].replace('supplement-', '')} | {r['quality_flags']} | [PDF](../{ulink(r['pdf_path'])}) |")
    lines += ['', '## 8. 尚未纳入 / 下一步补全', '',
              f"- **2008–2026 剩余缺失/占位格（{len(miss)} 格）**：按科目 " + '、'.join(f"{s} {sum(1 for m in miss if m['科目'] == s)}" for s in SUBJECTS if any(m['科目'] == s for m in miss)) + '。优先补全 2008–2011 年早期地方卷（辽宁/安徽/福建/江西/湖北/重庆/宁夏等）及 2024–2026 年政治/化学/生物/英语/语文等选考科目。',
              '- **1952–2007 年其他科目**：语文、英语、化学、生物、政治、历史等早期全国/分省卷尚未系统纳入；地理仅补充 2006–2007 四川/重庆文综地理部分。可参考 [SOURCES.md](../SOURCES.md) 第 4 节列出的开源项目继续补全。',
              '- **答案与评分细则**：当前目录以完整试卷文本为主，未系统收录参考答案、评分细则和听力音频（英语听力音频未纳入本仓库）。',
              '- **质量复核**：详见 [QUALITY.md](QUALITY.md)；`title_year_*`、`analysis_version`、`recalled_version`、`source_uncertain` 等标记的试卷建议优先用其他公开来源替换。补充来源中的 partial/未核验与图版 OCR 试卷也建议按 `source_url` 复核。', '']
    open(os.path.join(ROOT, 'docs', 'COVERAGE.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))

    # ============ docs/QUALITY.md ============
    qr = read_csv(os.path.join(CATALOG, 'quality_report.csv'))
    flag_count = collections.Counter()
    flag_items = collections.defaultdict(list)
    for q in qr:
        for f in q['flags'].split(';'):
            if not f:
                continue
            key = 'title_year_mismatch' if f.startswith('title_year_') else f
            flag_count[key] += 1
            flag_items[key].append((q, f))
    lines = ['# 质量说明与质检标记', '',
             '## 1. 三种格式的定位与保真度', '',
             '| 格式 | 定位 | 保真度 | 使用建议 |', '| --- | --- | --- | --- |',
             '| `.pdf` | 可检索文本 PDF（部分附原卷页面影像） | 由文本 blocks 排版生成：A4 页面、宋体/黑体/楷体（子集嵌入）、页眉页脚与页码、标题/分隔线/表格；文字可选可搜；2008–2026 年部分基础卷在对应页末内嵌上游原卷 PDF 渲染的灰度页面影像（JPEG），用于对照插图、公式与版式 | 打印、阅读、全文检索（首选） |',
             '| `.docx` | 可编辑文本 DOCX（部分附原卷页面影像） | 与 PDF 同源的可编辑 Word：A4 页面、宋体/Times New Roman 正文、黑体标题、页眉页脚与 PAGE/NUMPAGES 域、表格；2008–2026 年部分基础卷在对应页末内嵌同源原卷页面影像，正文段落与文字仍可直接编辑 | 二次编辑、批注、教师组卷、复制粘贴 |',
             f'| `.md` | 可检索 Markdown（可链接原卷页面影像） | 与 PDF/DOCX 同源的 Markdown：YAML 元数据、`### 第 N 页` 分页标记、表格/小标题；2008–2026 来自上游 OCR/pypdf 文本，1952–2007 中 {n_hist_text} 套为 PDF 文本层、{n_ocr_hist} 套为 RapidOCR 文本；有页面影像处以 `assets/` 相对路径链接引用 | 全文检索、版本管理、AI/语料处理、快速浏览 |', '',
             f"> **文本为主、原卷影像为辅说明**：三种格式以同一份可检索文本 blocks 为主体。仓库不存放上游整份扫描 PDF；2008–2026 年 {stats.get('image_papers', 0)} 套基础卷共 {stats.get('page_image_pages', 0)} 页从上游原卷 PDF 渲染为灰度 JPEG（2021–2026 年为 100 dpi/品质 60，2008–2020 年为 90 dpi/品质 55；`assets/`，约 {stats.get('page_image_asset_bytes', 0)/1e6:.1f} MB），置于对应页末用于对照原卷插图、地图、实验装置图、化学结构式与版式。其余记录仍为纯文字重排，公式/上下标/图形题 OCR 文本可能有错漏，完整原卷请核对 `source_url`。原卷影像可能保留上游水印（见 `watermarked_source` 标记）。", '',
             '## 2. 自动质检标记汇总', '',
             '质检规则基于上游 OCR Markdown 首页文本与历史文件名启发式判断，仅为复核提示，**不是定论**。完整清单见 [`catalog/quality_report.csv`](../catalog/quality_report.csv)。', '',
             '| 标记 | 含义 | 涉及试卷数 |', '| --- | --- | ---: |',
             f"| `watermarked_source` | 上游扫描原卷/OCR 首页出现学科网、雪山学社、微信公众号等第三方水印；本仓库文本版已尽力清理 OCR 水印行，原卷水印请核对 source_url | {flag_count.get('watermarked_source', 0)} |",
             f"| `analysis_version` | 首页含「参考答案与试题解析 / 答案与解析」等，疑似解析版而非空白原卷 | {flag_count.get('analysis_version', 0)} |",
             f"| `recalled_version` | 首页标题/说明含「回忆（版）」，为考生回忆整理而非官方原卷 | {flag_count.get('recalled_version', 0)} |",
             f"| `title_year_mismatch` | 首页标题明确写出的年份与目录年份不一致（如 2019 年目录下文件实为 2016 年卷） | {flag_count.get('title_year_mismatch', 0)} |",
             f"| `source_uncertain` | 历史文件名标注「来源网络，不确定真实性」（如 1958 安徽数学） | {flag_count.get('source_uncertain', 0)} |",
             f"| `region_unknown` | 历史文件名标注「不明」（如 1958 数学一套地区不明） | {flag_count.get('region_unknown', 0)} |",
             f"| `choice_section_note` | 历史文件名含选做/文理选做说明 | {flag_count.get('choice_section_note', 0)} |", '',
             f"**本轮补充试卷标记**（共 {stats.get('supplement_papers', 0)} 套，逐卷见 [`catalog/supplements.csv`](../catalog/supplements.csv)）：" +
             '；'.join(f"`{k}` {flag_count.get(k, 0)} 套" for k in ['supplement', 'qingshuo_curated', 'muque_verified_full', 'supplement_partial_or_unverified_source', 'pre2008_geo_partial_source', 'deekur_physics_textlayer', 'jillax_catalog', 'jillax_image_ocr_source', 'gaokzx_catalog', 'gaokzx_image_ocr_source', 'renrendoc_catalog', 'renrendoc_text_source', 'scsqw_catalog', 'scsqw_text_source', 'gztcc_catalog', 'gztcc_text_source', 'gztcc_image_ocr_source', 'zujuan_catalog', 'zujuan_text_source', 'sohu_catalog', 'sohu_text_source', 'zxxk_catalog', 'zxxk_text_source', 'supplement_partial_source', 'replaced_source_qingshuo', 'source_verified_clean', 'replaced_source_structured_math', 'source_structured_latex', 'replaced_source_zxxk', 'replaced_source_gztcc', 'replaced_source_jiaoxi', 'jiaoxi_text_source', 'replaced_source_renrendoc', 'jinchutou_catalog', 'jinchutou_text_source', 'mapped_common_paper'] if flag_count.get(k)) + '。',
             '', '## 3. 需要重点复核的试卷（非水印、非补充来源类标记）', '',
             '| 序号 | 年份 | 科目 | 地区 | 卷种 | 标记 | 文件 |', '| ---: | ---: | --- | --- | --- | --- | --- |']
    SUP_FLAGS = {'supplement', 'qingshuo_curated', 'muque_verified_full', 'supplement_partial_or_unverified_source',
                 'pre2008_geo_partial_source', 'deekur_physics_textlayer', 'jillax_catalog', 'jillax_image_ocr_source', 'gaokzx_catalog', 'gaokzx_image_ocr_source', 'renrendoc_catalog', 'renrendoc_text_source', 'scsqw_catalog', 'scsqw_text_source', 'gztcc_catalog', 'gztcc_text_source', 'gztcc_image_ocr_source', 'zujuan_catalog', 'zujuan_text_source', 'sohu_catalog', 'sohu_text_source', 'zxxk_catalog', 'zxxk_text_source', 'supplement_partial_source',
                 'replaced_source_qingshuo', 'source_verified_clean', 'replaced_source_structured_math', 'source_structured_latex', 'replaced_source_zxxk', 'replaced_source_gztcc', 'replaced_source_jiaoxi', 'jiaoxi_text_source', 'replaced_source_renrendoc', 'jinchutou_catalog', 'jinchutou_text_source', 'mapped_common_paper'}
    seen = set()
    for q in qr:
        fl = [f for f in q['flags'].split(';') if f and f != 'watermarked_source' and f not in SUP_FLAGS]
        if not fl or q['seq'] in seen:
            continue
        seen.add(q['seq'])
        lines.append(f"| {q['seq']} | {q['year']} | {q['subject']} | {q['area']} | {q['paper_type']} | {'; '.join(fl)} | [PDF](../{ulink(q['pdf_path'])}) |")
    lines += ['', '## 4. 其他已知限制', '',
              '- **OCR 文字**：数学公式、上下标、分式、化学式与有机结构式在 OCR 文本中常有错漏或顺序错乱；不要以 MD 作为公式依据，请以 PDF/DOCX 为准。',
              f'- **历史扫描卷的文本来源**：1952–2007 年 508 套数学/物理中，{n_hist_text} 套有 PDF 文本层可直接提取，{n_ocr_hist} 套纯扫描卷（含 1977 年各省卷等）由 RapidOCR 逐页识别；全部 {total} 套均已生成文字版 MD/DOCX/PDF。早期扫描件印刷模糊、公式多，OCR 错漏率高于现代试卷。',
              f'- **原卷页面影像范围**：仓库不存放上游整份扫描 PDF；目前仅对 2008–2026 年 biabwish 基础卷中未被替换/映射的 {stats.get("image_papers", 0)} 套、{stats.get("page_image_pages", 0)} 页按页渲染灰度 JPEG（`archive/.../assets/`，约 {stats.get("page_image_asset_bytes", 0)/1e6:.1f} MB），置于对应页末，用于对照插图、公式与版式。补充卷、被替换文本卷与映射复用卷尚未批量附页面影像，仍为纯文字重排；如需核对原卷版式、插图与原始字体，可通过每条记录的 `source_url` 访问上游原件。页面影像可能保留上游水印，已在 `watermarked_source` 标记中提示。',
              '- **上游版本差异**：同一套全国卷在不同省份的扫描件清晰度/水印可能不同；本库按上游目录保留一份，不做多版本合并。',
              '- **历史卷来源**：1952–2007 年数学、物理来自 deekur 项目，其中 1958 年安徽卷已标注来源存疑，1958 年一套数学卷地区不明；1977 年各省卷包含部分地市初试卷/预选卷，命名中已保留说明。',
              '- **反馈**：发现错配、缺页、解析版误标为原卷等问题，请提交 GitHub Issue 并注明 `catalog/papers.csv` 中的 `seq` 或文件路径。', '']
    open(os.path.join(ROOT, 'docs', 'QUALITY.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))

    # ============ catalog/README.md ============
    catreadme = f"""# 目录数据说明（catalog）

| 文件 | 说明 |
| --- | --- |
| `papers.csv` | 本仓库总目录（{total} 行）：`seq,id,year,subject,area,paper_type,scope,exam_mode,comprehensive,coverage_regions,pages,quality_flags,notes,display_title,rel_dir,slug,pdf_path,docx_path,md_path,formats,built,text_built,pdf_mode,docx_mode,md_ocr,text_pdf_pages,pdf_chars,pdf_images,body_chars,pdf_bytes,docx_bytes,md_bytes,source_repo,source_path,source_url,ocr_source` |
| `coverage_matrix.csv` | 上游 biabwish 2008–2026 年「年份 × 科目 × 地区」覆盖矩阵（5,301 行，含状态/范围/卷型/建议路径） |
| `missing_or_partial.csv` | 剩余缺失/占位格清单（{len(miss)} 行：{ '、'.join(f'{k} {v}' for k, v in collections.Counter(m['状态'] for m in miss).items()) or '无'}；原始上游 364 行，本轮补全后剩余） |
| `summary_by_year_subject.csv` | 上游按年份×科目汇总的应覆盖/已覆盖/缺失格数 |
| `region_paper_type_history.csv` | 各地区逐年高考模式与语数外/综合选考卷型变迁（589 行） |
| `upstream_biabwish_manifest.csv` | 上游 2008–2026 年 2,662 套完整试卷的原始清单 |
| `quality_report.csv` | 带自动质检标记的试卷清单 |
| `supplements.csv` | 本轮补全的 {stats.get('supplement_papers', 0)} 套试卷清单（对应缺口格、来源、标记、三格式路径） |
| `stats.json` | 汇总统计（年份、科目、地区、来源、构建大小、质检计数） |

字段取值说明：

- `quality_flags`：分号分隔。`title_year_YYYY` 表示首页标题年份为 YYYY 且与目录年份不一致；其余见 `docs/QUALITY.md`。
- `pdf_mode`：`text_rewrite`（由文本 blocks 排版生成的可检索文本 PDF，当前全部记录；部分记录页末内嵌原卷页面影像）。
- `docx_mode`：`text_rewrite`（由同一文本源生成的可编辑 DOCX，当前全部记录；部分记录页末内嵌原卷页面影像）。
- `text_pdf_pages` / `pdf_chars` / `pdf_images`：文本 PDF 的排版页数、可提取字符数、内嵌原卷页面影像数（无页面影像的记录为 0）。
- `md_ocr`：文本来源。`pypdf` / `rapidocr`（2008–2026 上游 OCR）、`pymupdf`（历史卷文本层）、`pymupdf+rapidocr`（含 1977 等历史纯扫描卷 OCR）、`pymupdf-textlayer`。
- `built` / `text_built`：三格式是否已生成并通过校验。

许可与来源：见 [`SOURCES.md`](../SOURCES.md) 与 [`NOTICE.md`](../NOTICE.md)。
"""
    open(os.path.join(CATALOG, 'README.md'), 'w', encoding='utf-8', newline='\n').write(catreadme)

    # ============ root README.md ============
    latest = max(by_year)
    feat_years = [2026, 2025, 2024]
    feat = []
    for y in feat_years:
        for r in sorted(by_year[y], key=lambda x: (SUBJECT_ORDER.get(x['subject'], 99), x['area'], x['paper_type'])):
            if r['area'] == '全国' and r['paper_type'] in ('新高考全国Ⅰ卷', '新课标全国Ⅰ卷', '全国甲卷', '全国乙卷'):
                feat.append(r)
    feat = feat[:9]
    if len(feat) < 9:
        feat = [r for r in by_year[latest] if r['area'] == '全国'][:9]
    total_size = fmt_bytes((b.get('total_pdf_bytes', 0) + b.get('total_docx_bytes', 0) + b.get('total_md_bytes', 0)))
    root = f"""# 中国高考真题档案库 · Gaokao Exam Archive

> **1952–2026 年 · 九科 · 全国卷与各省自主命题卷 · 每套试卷均提供 Markdown / DOCX / PDF 三种格式**
>
> 按「科目 → 年份 → 地区 → 卷种」统一分类；三种格式同源排版，正文为可检索、可编辑文字；2008–2026 年部分基础卷在对应页末附原卷页面影像（`assets/`，PDF/DOCX 内嵌、MD 相对链接），用于对照插图、公式与版式。PDF 嵌入宋体/黑体/楷体，DOCX 可直接编辑，MD 为纯文本源。

[![Papers](https://img.shields.io/badge/Papers-{total}-blue)](#-数据总览)
[![Formats](https://img.shields.io/badge/Formats-PDF%20%7C%20DOCX%20%7C%20MD-green)](#-三种格式)
[![Years](https://img.shields.io/badge/Years-1952--2026-orange)](#-数据总览)
[![Subjects](https://img.shields.io/badge/Subjects-9-red)](#-数据总览)
[![Notice](https://img.shields.io/badge/Use-Educational%20%26%20Research-lightgrey)](NOTICE.md)

## 📊 数据总览

| 项目 | 数量 |
| --- | ---: |
| 完整试卷（均具备 PDF + DOCX + MD） | **{total} 套** |
| 原卷页数（目录记录） | 约 **{stats['total_pages']:,} 页** |
| 文本重排 PDF 实际页数 | **{text_pages:,} 页**（按 A4 文本流重新分页） |
| PDF 可检索字符总数 | 约 **{total_pdf_chars/1e4:.0f} 万字符**（内嵌原卷页面影像 {stats.get('pdf_embedded_images', 0)} 张） |
| 原卷页面影像（灰度 JPEG） | **{stats.get('page_image_pages', 0)} 页 / {stats.get('page_image_asset_bytes', 0)/1e6:.1f} MB**（2008–2026 年 {stats.get('image_papers', 0)} 套基础卷；补充卷与未附影像记录待扩展） |
| 年份范围 | **1952–2026**（1966–1976 年高考停招） |
| 2008–2026：九科 × 31 省 × 19 年覆盖矩阵 | **{cov_ok}/{cov_ok + cov_analysis + cov_missing} 格（{cov_ok/(cov_ok+cov_analysis+cov_missing)*100:.2f}%）** |
| 2008–2026：独立试卷 | **{sum(1 for r in records if r['year'] >= 2008)} 套**（九科：语文、数学、英语、物理、化学、生物、政治、历史、地理） |
| 1952–2007：历史试卷 | **{sum(1 for r in records if r['year'] < 2008)} 套**（{hist_txt}） |
| 本轮补录（原缺口格 + 2006–2007 地理） | **{stats.get('supplement_papers', 0)} 套**，填补 **{stats.get('supplement_filled_cells', 0)}** 个 2008–2026 覆盖缺口格；另以全国Ⅰ卷共用卷映射填补 **{stats.get('mapped_common_cells', 0)}** 格 |
| 仓库内文件体积（PDF + DOCX + MD） | 约 {total_size} |
| 最后重建 | {time.strftime('%Y-%m-%d')} |

### 各科入口

| 科目 | 套数 | 年份覆盖 | 入口 |
| --- | ---: | --- | --- |
"""
    for s in SUBJECTS:
        rs = by_subject[s]
        root += f"| **{s}** | {len(rs)} | {min(r['year'] for r in rs)}–{max(r['year'] for r in rs)} | [科目索引](archive/{s}/README.md) · [按年浏览](indexes/by-subject.md#{s}) |\n"
    root += f"""
### 年份 × 科目速览（2008–2026，独立试卷数）

| 年份 | {' | '.join(SUBJECTS)} | 合计 |
| ---: | {' | '.join(['---:'] * 9)} | ---: |
"""
    for y in range(2008, 2027):
        if y in yr_tot:
            root += f"| [{y}](indexes/by-year.md#y{y}) | " + ' | '.join(str(sy.get((s, y), 0)) for s in SUBJECTS) + f" | {len(by_year.get(y, []))} |\n"
    root += f"""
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
| [gaokzx.com 北京高考在线](https://www.gaokzx.com/gk/shitiku/141763.html) | {stats.get('gaokzx_papers', 0)} | {stats.get('gaokzx_cells', 0)} 格 | 2024–2026 全国各省市高考试题及答案汇总专题图版 OCR（含原页答案/评分参考）：2026 天津语文/英语、北京/天津/上海/山东/湖北/江西/广西/海南/重庆/甘肃化学、北京/天津/江苏/浙江/广西/重庆/甘肃生物、天津/上海/江苏/浙江/安徽/甘肃/黑吉辽蒙政治；2025 陕晋宁青与甘肃政治、甘肃生物；2024 福建/江西/重庆/贵州化学、江苏/广西/海南/重庆/贵州生物、天津/河北/江苏/福建/江西/广西/重庆/甘肃政治（2024 海南化学条目图片实为福建历史，已核对剔除） |
| [renrendoc.com 人人文库](https://www.renrendoc.com/) | {stats.get('renrendoc_papers', 0)} | {stats.get('renrendoc_cells', 0)} 格 | 另替换 2011 浙江物理误标卷（完整第14—25题试题及第14—24题答案解析）；2024 年天津/上海语文、天津英语、广西/海南化学、天津/福建生物、全国甲卷文综政治（四川/陕西/内蒙古/宁夏/青海 5 格）与贵州政治；2025 年全国卷（新疆、西藏）化学、生物、政治、历史、地理，以及天津/贵州/海南化学、天津/上海/江西/广西/海南/贵州生物、上海/浙江/海南政治网页预览文本；题目主体完整，含部分答案/解析或仅学生版题目，公式/图表与页末解析有缺失 |
| [四川省情网 scsqw.cn](https://scsqw.cn/scyx/scgkt/2000nyh/yy/content_19920) | 1 | 1 格 | 2012 四川英语；四川省地方志工作办公室公开网页文本（含答案），听力音频与图表缺失 |
| [高考直通车 app.gaokaozhitongche.com](https://app.gaokaozhitongche.com/newsexam/pc/KDVLrkVw) | {stats.get('gztcc_papers', 0)} | {stats.get('gztcc_cells', 0)} 格 | 2024 上海生物/政治，2025 天津英语（笔试第二次）/上海英语，2026 上海语文/海南物理/江西政治网页文本；2026 新疆/西藏全国理综化学/生物、全国文综政治/历史/地理图片版逐页 RapidOCR（5 套覆盖 10 格，公式/图表识别错漏较多）；截图/图表与听力部分缺失，逐卷见 `catalog/supplements.csv` |
| [学科网组卷网 zujuan.xkw.com](https://zujuan.xkw.com/thematiclist/16pt7931ct15048n634762.html) | {stats.get('zujuan_papers', 0)} | {stats.get('zujuan_cells', 0)} 格 | 2024 海南政治；Playwright 渲染提取完整试题（22 道选择题 + 5 道非选择题），仅试题无答案，图表/漫画缺失；题号与表格按原卷整理 |
| [搜狐号 sohu.com](https://www.sohu.com/a/1062842127_120886047) | {stats.get('sohu_papers', 0)} | {stats.get('sohu_cells', 0)} 格 | 2026 北京语文；网页文本提取（官方版试题及答案），含完整试题与答案要点，原卷插图/图表缺失、答案末尾不完整 |
| [学科网单卷分析 zxxk.com](https://www.zxxk.com/activity/gaokaozhentiyanjiu/shijuan/) | {stats.get('zxxk_papers', 0)} | {stats.get('zxxk_cells', 0)} 格 | 2026 北京英语（笔试 Q1–44）；试题卡片 HTML 文本提取，含完整试题与参考答案/解析；听说考试、原卷图表缺失 |
| [deekur/gaokaophysics](https://github.com/deekur/gaokaophysics) | 16 | 21 格 | 2008–2011 安徽/福建/重庆/辽宁/宁夏理综物理；2025–2026 全国理综（西藏/新疆）、2026 重庆物理 |
| [教习网 51jiaoxi.com](https://www.51jiaoxi.com/doc-13265309.html) | — | — | **替换**：2020 上海语文（原文件实为 2019 上海春季语文）；网页预览文本含完整试题、参考答案及评分说明，原卷图表缺失 |
| [金锄头文库 jinchutou.com](https://www.jinchutou.com/shtml/854b429450936095e30e46f9e04cc2d4.html) | 1 | 1 格 | 2019 上海政治；网页预览文本含完整试题及选择题/材料分析题答案要点，论述题答案示例末尾截断，原卷图表缺失 |
| 共用全国卷映射（无新文件，复用已有全国卷文本） | — | {stats.get('mapped_common_cells', 0)} 格 | 2008 安徽/福建/辽宁综合科 15 格（全国Ⅰ卷）；2015 广西文综政治（新课标全国Ⅱ卷）1 格；2018 广东文综地理（新课标全国Ⅰ卷）1 格；2011 贵州文综历史（全国大纲卷，复用内蒙古文综）1 格；2019 江西语文、2020 安徽语文（全国Ⅰ卷）2 格；逐格记录于 [`catalog/common_mappings.csv`](catalog/common_mappings.csv) |
| **合计** | **{stats.get('supplement_papers', 0)} 套 + 映射** | **{stats.get('supplement_filled_cells', 0) + stats.get('mapped_common_cells', 0)} 格** | 2008–2026 覆盖格 4,935 → **{cov_ok}**（{cov_ok/(cov_ok+cov_analysis+cov_missing)*100:.2f}%）；缺失/占位 363 → **{cov_missing}** |

> 补充试卷全部为文本版（MD / DOCX / PDF，目前未附原卷页面影像），逐卷来源、对应缺口格与质检标记见 [`catalog/supplements.csv`](catalog/supplements.csv)；共用卷映射见 [`catalog/common_mappings.csv`](catalog/common_mappings.csv)。其中 MuqueX 23 套为 `full + verified`、9 套为 partial/unverified、4 套为 2006–2007 partial；Jillax 含 2 套部分题面、11 套图版 OCR（2023 上海历史回忆版已改用高考直通车完整试题文本）；gaokzx 共 {stats.get('gaokzx_papers', 0)} 套为 2024–2026 图版 RapidOCR 文本（含原页参考答案，其中 2 套跨省共用卷分别对应 4 个省级缺口格；2024 海南化学条目因站点图片错配已剔除）；renrendoc 共 {stats.get('renrendoc_papers', 0)} 套为 2024–2025 年网页预览文本（公式/图表及页末解析有缺失）；高考直通车共 {stats.get('gztcc_papers', 0)} 套补充、另替换 3 套 2021 语文（全国乙/新高考全国Ⅱ/浙江），含 2008–2026 年网页文本 10 套补充及 3 套替换（试题/答案主体完整或部分，图表/听力缺失并逐卷标注）、2026 新疆/西藏全国理综化学/生物及全国文综政治/历史/地理图片版 OCR 5 套（覆盖 10 格，OCR 公式/图表错漏较多），以及 2026 上海生物/贵州政治/贵州地理回忆版/不完全版图片 OCR 3 套（内容有阙漏、无完整答案，已标注 `recalled_version`）；组卷网 {stats.get('zujuan_papers', 0)} 套为 2024 海南政治完整试题（无答案，图表缺失）；搜狐号 {stats.get('sohu_papers', 0)} 套为 2026 北京语文网页文本（官方版试题及答案）；学科网单卷分析 {stats.get('zxxk_papers', 0)} 套为 2026 北京英语笔试完整试题及解析；其余为 qingshuo 整理文本、四川省情网网页文本与 deekur 物理 PDF 文本层。部分/未完全核验来源已如实标记，请按 `source_url` 复核。

### 原卷页面影像增强（2008–2026 年）

- 对 2008–2026 年 biabwish 基础卷中未被替换/映射的 **{stats.get('image_papers', 0)} 套**，从其上游原卷 PDF 自动识别含扫描原页、可见插图/公式图片或矢量图表/表格的页面，按页渲染为灰度 JPEG（2021–2026 年 100 dpi/品质 60，2008–2020 年 90 dpi/品质 55），共 **{stats.get('page_image_pages', 0)} 页 / {stats.get('page_image_asset_bytes', 0)/1e6:.1f} MB**，存放在各卷同目录 `assets/` 下。
- 对应页末插入 Markdown 图片语法（替代文本为“第 N 页原卷影像（含插图/公式/版式）”，相对链接指向同目录 `assets/` 下的 JPEG），并在 DOCX/PDF 中内嵌为图片，保留同页可检索文本。目前覆盖 2008–2026 年 {stats.get('image_papers', 0)} 套 biabwish 基础卷；补充卷（gaokzx/gztcc 等）、被替换文本卷与映射复用卷尚未批量附影像。
- 存储策略：2021–2026 年采用 100 dpi / 长边不超过约 1170 px / JPEG 品质 60；2008 年起沿用瘦身档 90 dpi / JPEG 品质 55（长边仍不超过约 1170 px）。当前累计 **{stats.get('image_papers', 0)} 套、{stats.get('page_image_pages', 0)} 页、{stats.get('page_image_asset_bytes', 0)/1e6:.1f} MB**。biabwish 2008–2026 基础卷已完成一轮页面影像覆盖；后续聚焦补充卷、被替换/映射卷与插图裁剪/原位呈现方案；若仓库体积进一步接近托管平台软上限，可用脚本 `--dpi` / `--quality` 参数继续下调品质或仅保留图表页，并在本说明与校验报告中同步记录实际参数。
- 复现命令：`python work/add_original_page_images.py --years 2008,2009,2010,2011,2012,2013,2014,2015,2016,2017,2018,2019,2020 --dpi 90 --quality 55`、`python work/add_original_page_images.py --years 2021,2022,2023,2024,2025`、`python work/add_original_page_images.py --years 2026`（依赖 `upstream/biabwish` 原始 PDF，不随仓库分发），随后按构建流程重建对应 `seq` 的 MD/DOCX/PDF。

## 🧭 快速导航

| 想找什么 | 去哪里 |
| --- | --- |
| 按科目浏览全部试卷 | [`indexes/by-subject.md`](indexes/by-subject.md) |
| 按年份浏览（1952–2026） | [`indexes/by-year.md`](indexes/by-year.md) |
| 按省份/地区浏览，查看覆盖与缺口 | [`indexes/by-region.md`](indexes/by-region.md) |
| 一张表看全部 {total} 套试卷 + 三格式链接 | [`indexes/full-catalog.md`](indexes/full-catalog.md) |
| 机器可读 CSV 目录 | [`catalog/papers.csv`](catalog/papers.csv) |
| 覆盖范围、缺失格与下一步补全 | [`docs/COVERAGE.md`](docs/COVERAGE.md) |
| 格式保真度、质检标记与已知问题 | [`docs/QUALITY.md`](docs/QUALITY.md) |
| 产物校验报告（逐卷检查、SHA-256、索引链接） | [`docs/VERIFICATION.md`](docs/VERIFICATION.md) |
| 数据来源、转换规则与致谢 | [`SOURCES.md`](SOURCES.md) |
| 版权与使用声明 | [`NOTICE.md`](NOTICE.md) |

### 精选直达（2026 / 2025 / 2024 全国卷）

""" + '\n'.join(f"- **{r['year']} {r['subject']}（{r['paper_type']}）** — {plinks(r)}" for r in feat) + f"""

## 📁 目录结构

```text
gaokao-exam-archive/
├── archive/                      # 试卷正文（按科目优先分类）
│   └── <科目>/<年份>/<地区>/<卷种>/
│       ├── <年份_科目_卷种>.pdf    # 可检索文本 PDF（A4 重排、宋体/黑体/楷体子集嵌入；部分记录页末内嵌原卷页面影像）
│       ├── <年份_科目_卷种>.docx   # 可编辑文本 DOCX（A4、宋体/Times New Roman、黑体标题、PAGE 域、表格；部分记录页末内嵌原卷页面影像）
│       ├── <年份_科目_卷种>.md     # 可检索 Markdown（YAML 元数据 + 同源文本 blocks + 可选 assets/ 图片链接）
│       └── assets/                 # 可选：原卷页面灰度影像（2008–2026 年；MD 相对链接、DOCX/PDF 内嵌）
├── catalog/                      # papers.csv、覆盖矩阵、缺口清单、统计、质检报告、SHA-256
├── indexes/                      # 按科目 / 按年份 / 按地区 / 完整目录
├── docs/                         # COVERAGE.md、QUALITY.md、VERIFICATION.md
├── tools/                        # 可复现构建脚本（00 拉取 → 01 目录 → 01b 历史卷 OCR → 02 生成文字三格式 → 03 汇总 → 04 索引 → 05 校验）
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
| **PDF** | 可检索文本 PDF（部分附原卷页面影像） | 由文本 blocks 通过 ReportLab 排版：A4、宋体正文/黑体标题/楷体提示（字体子集嵌入）、页眉页脚、`第 X 页 / 共 Y 页`、Markdown 表格转真实表格；**文字可选、可搜、可复制**；2008–2026 年部分基础卷页末内嵌原卷页面灰度影像。 |
| **DOCX** | 可编辑文本 Word（部分附原卷页面影像） | 与 PDF 同源的 `python-docx` 文档：A4、宋体/Times New Roman 正文、黑体标题、页眉页脚与 PAGE/NUMPAGES 域、真实表格；**段落与文字可直接编辑**；2008–2026 年部分基础卷页末内嵌原卷页面影像。 |
| **MD** | 可检索 Markdown（可链接原卷页面影像） | 与 PDF/DOCX 同源的文本：YAML 元数据（年份/科目/地区/卷种/原卷页数/来源链接/质检标记）、`### 第 N 页` 分页标记、表格与小标题；有页面影像处以相对路径链接 `assets/`；可直接 `grep`、喂给 AI 或做版本管理。 |

> **三者同源、文本与影像互补**：每套试卷的 MD、DOCX、PDF 由同一份解析后的文本 blocks 生成；2008–2026 年部分基础卷另附从上游原卷 PDF 渲染的页面影像（位于对应页末），用于对照插图、地图、实验图、化学结构式与原卷版式。头部保留 `source_url` 可核对上游原卷。补充卷、被替换文本卷与映射复用卷目前仍以纯文字重排为主，公式、上下标、图形题的文字由 OCR/文本层产生，可能有错漏（见 [`docs/QUALITY.md`](docs/QUALITY.md)）。

## ✅ 覆盖范围与已知缺口（诚实说明）

- **2008–2026 九科**：覆盖矩阵 {cov_ok + cov_analysis + cov_missing} 格中已覆盖 **{cov_ok} 格（{cov_ok/(cov_ok+cov_analysis+cov_missing)*100:.2f}%）**（原始上游有效覆盖 4,935 格 + 本轮补充 {stats.get('supplement_filled_cells', 0)} 格 + 共用卷映射 {stats.get('mapped_common_cells', 0)} 格），另有仅解析 {cov_analysis} 格、缺失/占位 **{cov_missing} 格（{cov_missing/(cov_ok+cov_analysis+cov_missing)*100:.2f}%）**。剩余缺口按科目：{ '、'.join(f"{s} {sum(1 for m in miss if m['科目'] == s)}" for s in SUBJECTS if any(m['科目'] == s for m in miss)) }；主要集中在 2008–2011 年早期地方卷（辽宁/安徽/福建/江西/湖北/重庆/宁夏等）及 2018–2023、2026 年部分自主命题选考科目（政治、化学、生物、英语、历史、地理）。逐格清单见 [`catalog/missing_or_partial.csv`](catalog/missing_or_partial.csv)。
- **1952–2007**：收录数学 351 套、物理 157 套，以及本轮补充的 **2006–2007 四川/重庆文科综合地理部分 4 套**；其余科目早期试卷在公开开源整理中高度分散，尚未纳入本版本，欢迎按 `SOURCES.md` 第 4 节线索贡献。
- **答案/评分细则/听力**：当前以完整试卷文本为主，未系统收录答案、评分细则与英语听力音频（MuqueX 地理补充与 deekur 物理文本层中自带的部分答案/解析随文保留）。
- **原卷页面影像覆盖范围**：目前 2008–2026 年 {stats.get('image_papers', 0)} 套 biabwish 基础卷（{stats.get('page_image_pages', 0)} 页）在对应页末附原卷页面灰度影像，用于还原插图、地图、实验装置图、化学结构式与版式；补充卷、被替换文本卷与映射复用卷仍为纯文字重排，这些信息需通过 `source_url` 查看上游原卷。后续将推进补充卷影像与插图裁剪/原位呈现。
- **质量标记**：自动检测发现 {flag_count.get('analysis_version', 0)} 套疑似解析版（`analysis_version`）、{flag_count.get('recalled_version', 0)} 套回忆版/回忆整理（`recalled_version`）、{flag_count.get('title_year_mismatch', 0)} 套标题年份与目录年份不一致（`title_year_mismatch`），以及水印来源 {flag_count.get('watermarked_source', 0)} 套；全部列入 [`catalog/quality_report.csv`](catalog/quality_report.csv)，详见 [`docs/QUALITY.md`](docs/QUALITY.md)。这些标记是复核提示，不代表已替换或已核验。补充试卷的来源与 partial/未核验/图版 OCR 等标记见 [`catalog/supplements.csv`](catalog/supplements.csv)。
- **已替换修复**：已将 2 套原标记为回忆版的试卷（**2024 上海数学**、**2025 福建物理**）替换为 qingshuo 收录的完整文本；将 **8 套原标记为回忆版/误标的试卷**替换为学科网单卷分析试题卡片文本（2025 北京化学、2025 浙江化学、2026 江苏化学、2026 浙江化学，以及 2026 福建生物/新高考全国Ⅰ卷、2026 云南历史/新高考全国Ⅱ卷、2026 福建历史、2026 广西地理/新高考全国Ⅱ卷；其中 2026 江苏化学原文件实为物理回忆内容，已修正）；将 **3 套原年份误标的 2021 语文卷**（2021 全国乙卷、2021 新高考全国Ⅱ卷、2021 浙江卷，原文件分别为 2022 全国甲卷、2023 新高考Ⅱ卷、2024 新高考Ⅰ卷）替换为高考直通车正确年份文本；将 **2020 上海语文**（原文件实为 2019 上海春季语文）替换为教习网预览文本；将 **2011 浙江物理**（原文件实为 2010 浙江理综物理）替换为人人文库 2011 浙江理综物理解析预览文本（含完整第14—25题试题及第14—24题参考答案/解析，第25题答案解析在预览末尾截断）；将 **2023 上海历史**（原 Jillax 回忆整理 PDF）替换为高考直通车完整试题文本（第一至第四部分，第1—14题，页面未附参考答案）；将 **2023 上海物理**（原 biabwish 回忆版）替换为高考直通车完整试题及参考答案/解析文本；将 **2024 上海化学、2024 上海地理、2025 上海化学** 3 套水印 OCR 回忆版替换为高考直通车较清晰的回忆版文本（保留 `recalled_version`，清除 `watermarked_source`）；另将 **2019 江西语文、2020 安徽语文** 两个误配本地文件格改为复用新课标全国Ⅰ卷文本，并移除 2 套 2016 浙江/2017 江苏语文重复误标文件；将 **6 套原标记为解析版的数学卷**（2008 四川、2009 湖南、2010 四川、2011 天津、2011 浙江、2012 广东）替换为 LightYourJourney/gaokao-math-latex 与 mattochxueii/henan-gaokao-database 的 LaTeX/结构化文理试题+答案（公式为 LaTeX 文本源）。当前 `analysis_version` 16 → 8、标题年份不一致 7 → 0、`watermarked_source` 419 → 409；原有 `recalled_version` 由 16 降至 4，另新增 3 套明确标注回忆版/不完整的高考直通车补充卷（2026 上海生物、贵州政治、贵州地理），当前 `recalled_version` 合计 7；其余 8 套解析版/0 套年份不一致/4 套历史遗留回忆版仍待逐卷校订（见 `docs/QUALITY.md`）。
- **为什么不能声称「百分之百有史以来全部」？** 1966–1976 年高考停招无卷；部分早期地方卷、副题/预选卷、2024–2026 部分选考卷在公开网络中没有可靠完整原卷；1977 年前部分科目原件散佚。本仓库以**可追溯、可复现、尽可能全**为原则，明确列出覆盖矩阵与缺口，并持续补全。

## 🔍 质检标记速查

`catalog/papers.csv` 的 `quality_flags` 字段（分号分隔，空为无自动标记）：

- `title_year_YYYY`：首页标题明确写出的年份为 YYYY，与目录年份不一致（例如目录 2019 年下的文件实为 2016 年卷）。
- `analysis_version`：首页/正文开头含「参考答案与试题解析」等，疑似解析版。
- `recalled_version`：首页含「回忆（版）」，为考生回忆整理版。
- `watermarked_source`：上游原卷/OCR 首页出现学科网、雪山学社、微信公众号等水印。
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
python tools/05_verify.py                      # 校验 3×{total} 个产物、文本层、页面影像引用/内嵌计数、MD 与链接
```

上游原始数据放在 `upstream/`（已 gitignore，不随仓库分发）：`upstream/biabwish`（biabwish/gaokao-papers-index @ `6246d6d`）与 `upstream/deekur`（deekur 两个仓库 2007 年及以前 PDF），仅用于文本提取与 2008–2026 年页面影像渲染；**仓库本身不存放上游整份扫描 PDF，仅在各卷 `assets/` 中存放从原卷 PDF 渲染的页面灰度 JPEG**。

## 🙏 来源与致谢

- **2008–2026 九科原卷 OCR 文本与元数据**：[biabwish/gaokao-papers-index](https://github.com/biabwish/gaokao-papers-index)（主库 2,662 套、覆盖矩阵与缺口审计）。
- **1952–2007 数学 / 物理文本来源**：[deekur/gaokaomath](https://github.com/deekur/gaokaomath)、[deekur/gaokaophysics](https://github.com/deekur/gaokaophysics)（文本层提取 + RapidOCR）。
- **本轮补全来源**：[qingshuo/China-Gaokao-Papers-Collection](https://github.com/qingshuo/China-Gaokao-Papers-Collection)、[MuqueX/gaokao-geography](https://github.com/MuqueX/gaokao-geography)、[Jillax/gaokao-history-papers](https://github.com/Jillax/gaokao-history-papers)、[deekur/gaokaophysics](https://github.com/deekur/gaokaophysics) 2008–2026 物理卷；逐卷见 [`catalog/supplements.csv`](catalog/supplements.csv)。
- 其他可补全来源与社区项目见 [`SOURCES.md`](SOURCES.md)。

## ⚖️ 版权与免责声明

本项目为**非官方**教育研究资料归档。高考真题、答案及评分标准的著作权归各命题机构、教育考试院、出版单位等原权利人所有；本仓库仅作学习、教学研究与史料保存之用，**不得用于商业用途**。`LICENSE` 中的 MIT 许可仅覆盖本仓库原创的构建脚本、目录结构、索引与说明文字，不覆盖试卷原文及转换内容。若权利人认为内容侵权，请通过 GitHub Issues 联系删除。完整声明见 [`NOTICE.md`](NOTICE.md)。
"""
    open(os.path.join(ROOT, 'README.md'), 'w', encoding='utf-8', newline='\n').write(root)
    print('indexes written; total', total, 'coverage ok', cov_ok, 'missing', cov_missing, 'analysis', cov_analysis)


if __name__ == '__main__':
    main()

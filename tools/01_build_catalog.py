# -*- coding: utf-8 -*-
"""Step 1: merge upstream metadata + deekur historical PDFs into a single catalog.

Outputs:
  work/records.json
  catalog/papers.csv
  catalog/coverage_matrix.csv
  catalog/missing_or_partial.csv
  catalog/region_paper_type_history.csv
  catalog/quality_report.csv
  catalog/stats.json
"""
import os, re, sys, csv, json, time, shutil, collections
sys.path.insert(0, os.path.dirname(__file__))
from common import *

sys.stdout.reconfigure(encoding='utf-8')


def classify_md(md_text, year):
    """Best-effort automated quality flags from upstream OCR markdown."""
    flags = []
    if '## OCR 正文' in md_text:
        body = md_text.split('## OCR 正文', 1)[1]
    elif '## OCR 原文' in md_text:
        body = md_text.split('## OCR 原文', 1)[1]
    else:
        body = md_text
    p1 = body.split('### 第 2 页')[0]
    flat = re.sub(r'\s+', '', p1)
    head = flat[:800]
    # Explicit year in the masthead / title; only flag a mismatch with catalog year
    m = re.search(r'((?:19|20)\d{2})年(?:普通高等学校招生|普通高考|全国统一高考|高考|普通高中学业水平|普通高中招生|.*?高考)', flat[:160])
    if m:
        ty = int(m.group(1))
        if ty != int(year):
            flags.append(f'title_year_{ty}')
    if re.search(r'参考答案与试题解析|答案与解析|试题解析|答案详解|详细解析', head[:350]):
        flags.append('analysis_version')
    if '回忆' in flat[:160]:
        flags.append('recalled_version')
    if any(w in head[:250] for w in ['学科网', '雪山学社', '关注微信公众号', '电子版无水印']):
        flags.append('watermarked_source')
    return flags


VARIANT_PATTERNS = [
    ('新课程', '新课程'), ('旧课程', '旧课程'), ('新课标', '新课标'), ('大纲', '大纲'),
    ('全国甲', '全国甲卷'), ('全国乙', '全国乙卷'), ('全国丙', '全国丙卷'),
]
ROMAN = {'1': 'Ⅰ', '2': 'Ⅱ', '3': 'Ⅲ', '4': 'Ⅳ'}


def parse_hist_filename(base, year, subject, spring_path):
    """Heuristic parser for deekur filenames such as '2004全国1文(山东,山西,...)'."""
    spring = spring_path or ('春季' in base)
    notes, coverage, flags = [], [], []
    for p in re.findall(r'[（(]([^（）()]*)[)）]', base):
        if any(k in p for k in ['来源', '不确定', '含今', '选做', '文科', '理科', '说明']):
            notes.append(p)
            if '来源' in p or '不确定' in p:
                flags.append('source_uncertain')
            if '选做' in p or '文科' in p:
                flags.append('choice_section_note')
        else:
            for x in re.split(r'[,，、]', p):
                if x.strip():
                    coverage.append(x.strip())
    core = re.sub(r'[（(][^（）()]*[)）]', '', base)
    core = core.replace(str(year), '', 1)
    core = re.sub(r'^(春季|春)', '', core)
    if '春季' in base:
        spring = True
    # track suffix
    track = ''
    for t in ['文综', '理综', '文', '理']:
        if core.endswith(t):
            track = t
            core = core[:-len(t)]
            break
    ab = ''
    m = re.search(r'([AB])$', core)
    if m:
        ab = m.group(1)
        core = core[:-1]
    # region-group names
    group = ''
    for g in ['华东', '华北', '西南', '西北', '东北', '中南', '三南']:
        if g in core:
            group = g
            core = core.replace(g, '')
    # provinces in order of appearance
    found = []
    for prov in PROVINCES:
        idx = core.find(prov)
        if idx >= 0:
            found.append((idx, prov))
    found = [p for _, p in sorted(found)]
    # variant / number
    variant_tokens = []
    for k, label in VARIANT_PATTERNS:
        if k in core:
            variant_tokens.append(label)
            core = core.replace(k, '')
    # leftover like '全国1' / '1' / 'A' before track removal
    core = core.replace('全国', '').replace('统一', '').replace('卷', '')
    mnum = re.search(r'([1-4])', core)
    if mnum and not variant_tokens:
        variant_tokens.append('全国' + ROMAN[mnum.group(1)] + '卷')
        core = core.replace(mnum.group(1), '', 1)
    if '不明' in core:
        flags.append('region_unknown')
        core = core.replace('不明', '')
    # combined coverage
    cov = []
    for p in found + coverage:
        if p and p not in cov:
            cov.append(p)
    multi = len(cov) > 1
    if spring:
        if group:
            area = group
        elif len(cov) == 1 and not multi:
            area = cov[0]
        else:
            area = '全国'
        base_type = '春季高考'
    else:
        if group:
            area = group
        elif found and len(found) == 1 and not multi:
            area = found[0]
        else:
            area = '全国'
        base_type = (group + '卷') if group else (f'{found[0]}卷' if len(found) == 1 and not multi else '全国卷')
    parts = [base_type]
    if variant_tokens:
        parts.extend(variant_tokens)
    if ab:
        parts.append(ab + '卷')
    if track:
        parts.append(track if track in ('文综', '理综') else track + '科')
    paper_type = '·'.join(parts)
    if cov:
        coverage_regions = '、'.join(cov)
    else:
        coverage_regions = area if area != '全国' else '全国'
    comprehensive = '无'
    if '理综' in base:
        comprehensive = '理综'
    elif '文综' in base:
        comprehensive = '文综'
    return dict(area=area, paper_type=paper_type, coverage_regions=coverage_regions,
                exam_mode='春季高考' if spring else '老高考', comprehensive=comprehensive,
                scope='local' if area not in ('全国',) and not (len(cov) > 1) else 'common',
                flags=flags, notes='；'.join(notes))


def main():
    ensure_dir(WORK)
    ensure_dir(CATALOG)
    bia_rows = read_csv(os.path.join(UPSTREAM_BIA, 'data', 'full_paper_manifest.csv'))
    records = []
    # ---------- 1) biabwish 2008-2026, 9 subjects ----------
    for r in bia_rows:
        md_src = os.path.join(UPSTREAM_BIA, r['md_path'])
        t = open(md_src, encoding='utf-8').read()
        flags = classify_md(t, r['year'])
        # upstream variant MD (2025 四川化学) stores pages/ocr engine inside its own front matter
        pages_val = int(r['pages']) if str(r.get('pages', '')).isdigit() and int(r['pages']) > 0 else 0
        ocr_method = (r.get('ocr_method') or '').strip()
        if pages_val == 0:
            mp = re.search(r'^ocr_pages:\s*(\d+)', t, re.M)
            if mp:
                pages_val = int(mp.group(1))
        if not ocr_method:
            me = re.search(r'^ocr_engine:\s*(\S+)', t, re.M)
            if me:
                ocr_method = 'rapidocr' if 'rapid' in me.group(1).lower() else me.group(1).lower()
        h1m = re.search(r'^# (.+)$', t, re.M)
        h1 = h1m.group(1).strip() if h1m else ''
        pdf_base = os.path.basename(r['pdf_path'])
        slug = re.sub(r'_原卷\.pdf$', '', pdf_base)
        area = r['area']
        if area == '全国':
            display = f"{r['year']}年普通高等学校招生全国统一考试 {r['subject']}（{r['paper_type']}）"
        else:
            display = f"{r['year']}年{area}高考{r['subject']}试卷（{r['paper_type']}）"
        rec = dict(
            id=r['record_key'], year=int(r['year']), subject=r['subject'], area=area,
            paper_type=r['paper_type'], scope=r['scope'], exam_mode=r['exam_mode'],
            comprehensive=r['comprehensive'], coverage_regions=r['coverage_regions'] or area,
            quality_flags=';'.join(flags), notes='',
            pages=pages_val,
            ocr_source=ocr_method, source_repo=BIA_REPO, source_path=r['pdf_path'],
            source_url=BIA_BASE + r['pdf_path'], source_md_path=r['md_path'],
            source_group='biabwish-2008-2026', kind='bia', upstream_h1=h1, display_title=display,
        )
        rec['slug'] = slug
        rec['rel_dir'] = f"archive/{rec['subject']}/{rec['year']}/{rec['area']}/{rec['paper_type']}"
        records.append(rec)

    # ---------- 2) deekur pre-2008 math + physics (1952-2007) ----------
    hist_meta = json.load(open(os.path.join(ROOT, 'work_deekur_pre2008.json'), encoding='utf-8'))
    missing_hist = []
    for repo, items in hist_meta.items():
        subject = '数学' if repo == DEE_REPO_MATH else '物理'
        repo_dir = os.path.join(UPSTREAM_DEE, repo.split('/')[1])
        for it in items:
            rel = it['path']
            local = os.path.join(repo_dir, rel.replace('/', os.sep))
            if not os.path.exists(local) or os.path.getsize(local) == 0:
                missing_hist.append(rel)
                continue
            m = re.search(r'/((?:19|20)\d{2})/', rel)
            year = int(m.group(1))
            base = os.path.splitext(os.path.basename(rel))[0]
            spring_path = '春季高考' in rel
            info = parse_hist_filename(base, year, subject, spring_path)
            # title
            spring_txt = '春季' if info['exam_mode'] == '春季高考' else ''
            title = f"{year}年{spring_txt}高考 {subject}试卷（{info['paper_type']}）"
            if info['coverage_regions'] != '全国':
                title += f"（适用于：{info['coverage_regions']}）"
            rec = dict(
                id=f"hist-{subject}-{year}-{base}", year=year, subject=subject, area=info['area'],
                paper_type=info['paper_type'], scope=info['scope'], exam_mode=info['exam_mode'],
                comprehensive=info['comprehensive'], coverage_regions=info['coverage_regions'],
                quality_flags=';'.join(info['flags']), notes=info['notes'],
                pages=0, ocr_source='pymupdf+rapidocr', source_repo=repo, source_path=rel,
                source_url=DEE_BASE.format(repo=repo) + rel, source_md_path='',
                source_group='deekur-1952-2007', kind='dee', upstream_h1='', display_title=title,
            )
            rec['slug'] = sanitize_slug(f"{year}_{subject}_{info['paper_type']}")
            rec['rel_dir'] = f"archive/{subject}/{year}/{info['area']}/{info['paper_type']}"
            records.append(rec)

    # ---------- unique slugs within rel_dir ----------
    used = collections.Counter()
    for rec in records:
        key = (rec['rel_dir'], rec['slug'])
        used[key] += 1
        if used[key] > 1:
            rec['slug'] = f"{rec['slug']}_{used[key]}"
        rec['pdf_path'] = f"{rec['rel_dir']}/{rec['slug']}.pdf"
        rec['docx_path'] = f"{rec['rel_dir']}/{rec['slug']}.docx"
        rec['md_path'] = f"{rec['rel_dir']}/{rec['slug']}.md"
        rec['formats'] = 'pdf;docx;md'

    # ---------- fill pages for historical via PyMuPDF ----------
    import pymupdf as fitz
    for rec in records:
        if rec['kind'] == 'dee':
            local = os.path.join(UPSTREAM_DEE, rec['source_repo'].split('/')[1], rec['source_path'].replace('/', os.sep))
            try:
                d = fitz.open(local)
                rec['pages'] = len(d)
                tl = sum(len(pg.get_text().strip()) for pg in d)
                rec['hist_text_chars'] = tl
                d.close()
            except Exception as e:
                rec['pages'] = 0
                rec['quality_flags'] = (rec['quality_flags'] + ';pdf_open_error').strip(';')
        else:
            rec['hist_text_chars'] = None

    records.sort(key=lambda r: (r['year'], SUBJECT_ORDER.get(r['subject'], 99), r['area'], r['paper_type'], r['slug']))
    for i, rec in enumerate(records, 1):
        rec['seq'] = i
    save_records(records)

    # ---------- catalog CSV ----------
    cols = ['seq', 'id', 'year', 'subject', 'area', 'paper_type', 'scope', 'exam_mode', 'comprehensive',
            'coverage_regions', 'pages', 'quality_flags', 'notes', 'display_title', 'rel_dir', 'slug',
            'pdf_path', 'docx_path', 'md_path', 'formats', 'source_repo', 'source_path', 'source_url', 'ocr_source']
    write_csv(os.path.join(CATALOG, 'papers.csv'), records, cols)

    # quality report
    qrows = [dict(seq=r['seq'], year=r['year'], subject=r['subject'], area=r['area'], paper_type=r['paper_type'],
                  flags=r['quality_flags'], pdf_path=r['pdf_path'], source_url=r['source_url'])
             for r in records if r['quality_flags']]
    write_csv(os.path.join(CATALOG, 'quality_report.csv'), qrows,
              ['seq', 'year', 'subject', 'area', 'paper_type', 'flags', 'pdf_path', 'source_url'])

    # upstream reference files
    for src, dst in [('data/coverage_matrix.csv', 'coverage_matrix.csv'),
                     ('data/missing_or_partial.csv', 'missing_or_partial.csv'),
                     ('data/region_paper_type_history.csv', 'region_paper_type_history.csv'),
                     ('data/summary_by_year_subject.csv', 'summary_by_year_subject.csv'),
                     ('data/full_paper_manifest.csv', 'upstream_biabwish_manifest.csv')]:
        shutil.copyfile(os.path.join(UPSTREAM_BIA, src), os.path.join(CATALOG, dst))

    # ---------- stats ----------
    by_year = collections.Counter(r['year'] for r in records)
    by_subject = collections.Counter(r['subject'] for r in records)
    by_area = collections.Counter(r['area'] for r in records)
    by_group = collections.Counter(r['source_group'] for r in records)
    by_subject_year = collections.Counter((r['subject'], r['year']) for r in records)
    flag_counts = collections.Counter()
    for r in records:
        for f in filter(None, r['quality_flags'].split(';')):
            flag_counts[f.split('_')[0] if f.startswith('title_year_') else f] += 1
    stats = dict(
        generated_at=time.strftime('%Y-%m-%d %H:%M:%S'),
        total_papers=len(records),
        years=[min(by_year), max(by_year)],
        total_pages=sum(r['pages'] for r in records),
        by_year={str(k): by_year[k] for k in sorted(by_year)},
        by_subject={s: by_subject.get(s, 0) for s in SUBJECTS},
        by_area={k: by_area[k] for k in sorted(by_area, key=lambda a: (-by_area[a], a))},
        by_source_group=dict(by_group),
        by_subject_year={s: {str(y): by_subject_year.get((s, y), 0) for y in sorted(by_year)} for s in SUBJECTS},
        quality_flags=dict(flag_counts),
        missing_hist=missing_hist,
        upstream_missing_cells=363,
        upstream_coverage_cells=4937,
        upstream_total_cells=5301,
    )
    json.dump(stats, open(os.path.join(CATALOG, 'stats.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('records', len(records), 'bia', len(bia_rows), 'hist', len([r for r in records if r['kind'] == 'dee']),
          'missing_hist', len(missing_hist))
    print('by_group', dict(by_group))
    print('flags', dict(flag_counts))
    print('years', min(by_year), max(by_year), 'pages', stats['total_pages'])


if __name__ == '__main__':
    main()

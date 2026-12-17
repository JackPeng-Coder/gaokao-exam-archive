# -*- coding: utf-8 -*-
"""Step 3: merge build statuses into the final catalog and stats."""
import os, sys, json, time, collections
sys.path.insert(0, os.path.dirname(__file__))
from common import *

sys.stdout.reconfigure(encoding='utf-8')


def main():
    records = load_records()
    st_dir = os.path.join(WORK, 'status')
    ok = fail = pending = 0
    tot = collections.Counter()
    by_pdf_mode = collections.Counter()
    for r in records:
        sp = os.path.join(st_dir, f"{r['seq']:04d}.json")
        if os.path.exists(sp):
            st = json.load(open(sp, encoding='utf-8'))
        else:
            st = dict(ok=False, error='not_built')
        r['built'] = bool(st.get('ok'))
        r['build_error'] = '' if st.get('ok') else st.get('error', '')
        r.update({k: st.get(k, '') for k in ['pdf_mode', 'docx_mode', 'md_ocr', 'pdf_bytes', 'docx_bytes', 'md_bytes',
                                             'text_pdf_pages', 'pdf_chars', 'pdf_images', 'body_chars', 'text_built']})
        r['pages'] = st.get('pages', r.get('pages', 0)) or r.get('pages', 0)
        if r['built']:
            ok += 1
            by_pdf_mode[r['pdf_mode']] += 1
            for k in ['pdf_bytes', 'docx_bytes', 'md_bytes']:
                tot[k] += int(r.get(k) or 0)
        elif st.get('error') == 'not_built':
            pending += 1
        else:
            fail += 1
    cols = ['seq', 'id', 'year', 'subject', 'area', 'paper_type', 'scope', 'exam_mode', 'comprehensive',
            'coverage_regions', 'pages', 'quality_flags', 'notes', 'display_title', 'rel_dir', 'slug',
            'pdf_path', 'docx_path', 'md_path', 'formats', 'built', 'text_built', 'build_error', 'pdf_mode', 'docx_mode', 'md_ocr',
            'text_pdf_pages', 'pdf_chars', 'pdf_images', 'body_chars',
            'pdf_bytes', 'docx_bytes', 'md_bytes', 'source_repo', 'source_path', 'source_url', 'ocr_source', 'built_at']
    for r in records:
        r['built_at'] = time.strftime('%Y-%m-%d')
    write_csv(os.path.join(CATALOG, 'papers.csv'), records, cols)
    stats = json.load(open(os.path.join(CATALOG, 'stats.json'), encoding='utf-8'))
    stats['total_pages_manifest'] = stats.get('total_pages')
    stats['total_pages'] = sum(r['pages'] for r in records if r['built'])
    stats['text_pdf_pages'] = sum(int(r.get('text_pdf_pages') or 0) for r in records if r['built'])
    stats['total_pdf_chars'] = sum(int(r.get('pdf_chars') or 0) for r in records if r['built'])
    stats['total_pdf_images'] = sum(int(r.get('pdf_images') or 0) for r in records if r['built'])
    stats['build'] = dict(ok=ok, fail=fail, pending=pending, pdf_mode=dict(by_pdf_mode),
                          docx_mode=dict(collections.Counter(r.get('docx_mode', '') for r in records)),
                          md_ocr=dict(collections.Counter(r.get('md_ocr', '') for r in records)),
                          text_pdf_pages=stats['text_pdf_pages'], total_pdf_chars=stats['total_pdf_chars'], total_pdf_images=stats['total_pdf_images'],
                          total_pdf_bytes=tot['pdf_bytes'], total_docx_bytes=tot['docx_bytes'], total_md_bytes=tot['md_bytes'],
                          total_bytes=sum(tot.values()), total_pages_actual=sum(r['pages'] for r in records if r['built']))
    save_records(records)
    stats['generated_at'] = time.strftime('%Y-%m-%d %H:%M:%S')
    json.dump(stats, open(os.path.join(CATALOG, 'stats.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # quality report with final flags
    qrows = [dict(seq=r['seq'], year=r['year'], subject=r['subject'], area=r['area'], paper_type=r['paper_type'],
                  flags=r['quality_flags'], pdf_path=r['pdf_path'], source_url=r['source_url'])
             for r in records if r['quality_flags']]
    write_csv(os.path.join(CATALOG, 'quality_report.csv'), qrows,
              ['seq', 'year', 'subject', 'area', 'paper_type', 'flags', 'pdf_path', 'source_url'])
    print('built ok', ok, 'fail', fail, 'pending', pending)
    print('pdf modes', dict(by_pdf_mode))
    print('sizes MB', {k: round(v / 1e6, 1) for k, v in tot.items()}, 'total', round(sum(tot.values()) / 1e6, 1))
    if fail:
        print('FAILED:', [(r['seq'], r['pdf_path'], r['build_error']) for r in records if r['built'] is False and r['build_error']][:15])


if __name__ == '__main__':
    main()

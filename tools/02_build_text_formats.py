# -*- coding: utf-8 -*-
"""Step 7: rebuild ALL artifacts (Markdown + editable DOCX + selectable PDF).

All three formats are generated from the same parsed text blocks. Records whose
archive Markdown contains `![...](assets/....jpg)` image blocks embed those
original-page images into DOCX/PDF and keep the relative links in Markdown.
Requires Windows CJK fonts (SimSun, SimHei, KaiTi) or GAOKAO_FONTS_DIR pointing to them.
"""
import os, sys, re, json, time, argparse, traceback, collections
sys.path.insert(0, os.path.dirname(__file__))
from common import *
import textdoc as T

sys.stdout.reconfigure(encoding='utf-8')

NOTE_TEXT = ('文本版说明：本文件为可检索、可编辑的文本重排版（Markdown / DOCX / PDF 同源）。'
             '试卷正文由上游 OCR 或 PDF 文本层提取，公式、上下标、表格与图形题可能存在识别错漏；'
             '部分页面末附有从原卷 PDF 渲染的灰度页面影像（assets/ 目录，PDF/DOCX 内嵌），'
             '用于对照原卷插图、公式与版式；完整原卷请核对原始来源（source_url）。')

_WM_RE = re.compile(r'关注微信公众号|电子版无水印|学科网[（(]?北京|^更多资料|^微信搜索|^免费下载|^高清无水印|'
                    r'^请关注|^扫码|^公众号[：:]|^本文档由|^仅供学习交流|^www\.|^QQ群|^试卷第\s*\d+\s*页[，,]\s*共\s*\d+\s*页$|'
                    r'^第\s*\d+\s*页\s*[|｜/]?\s*共?\s*\d+\s*页$')


def _fm_simple(d):
    lines = ['---']
    for k, v in d.items():
        if isinstance(v, int):
            lines.append(f'{k}: {v}')
        elif isinstance(v, list):
            lines.append(f"{k}: [{', '.join(json.dumps(str(x), ensure_ascii=False) for x in v)}]")
        else:
            lines.append(f'{k}: {json.dumps(str(v), ensure_ascii=False)}')
    lines.append('---')
    return '\n'.join(lines)


def seed_missing_md(rec):
    """Create a raw archive MD from upstream OCR markdown / PDF text layer if absent.

    (Used on a fresh rebuild; in the final repository every archive MD already exists.)
    """
    md_path = os.path.join(ROOT, rec['md_path'])
    os.makedirs(os.path.dirname(md_path), exist_ok=True)
    if rec['kind'] == 'bia':
        src = os.path.join(UPSTREAM_BIA, rec.get('source_md_path') or rec['source_path'])
        t = open(src, encoding='utf-8').read()
        if '## 试卷基本信息' in t and '## OCR 原文' in t:
            body = '## 试卷基本信息' + t.split('## 试卷基本信息', 1)[1]
            c = [0]
            def _pg(m):
                c[0] += 1; return f'### 第 {c[0]} 页'
            body = re.sub(r'^### .*\.(?:jfif|jpe?g|png|webp)\s*$', _pg, body, flags=re.M | re.I)
            body = body.replace('## OCR 原文', '## 试题正文（OCR 文字版）', 1)
        elif '## OCR 正文' in t:
            body = t.split('## OCR 正文', 1)[1]
        elif '## OCR 原文' in t:
            body = t.split('## OCR 原文', 1)[1]
        else:
            body = t
        out = []
        for ln in body.splitlines():
            s = ln.strip()
            if s and len(s) < 100 and _WM_RE.search(s):
                continue
            out.append(ln.rstrip())
        body = re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip()
        title = rec['display_title']
        fm = _fm_simple({'title': title, 'year': rec['year'], 'subject': rec['subject'], 'area': rec['area'],
                         'paper_type': rec['paper_type'], 'scope': rec['scope'], 'exam_mode': rec['exam_mode'],
                         'comprehensive': rec['comprehensive'], 'coverage_regions': rec['coverage_regions'],
                         'pages': rec['pages'], 'quality_flags': rec['quality_flags'], 'source_repo': rec['source_repo'],
                         'source_url': rec['source_url'], 'ocr_source': rec['ocr_source'], 'formats': ['pdf', 'docx', 'md']})
        md = '\n'.join([fm, '', f'# {title}', '', '## 试题正文（OCR 文字版）', '', body, ''])
    else:
        import pymupdf as fitz
        src = os.path.join(UPSTREAM_DEE, rec['source_repo'].split('/')[1], rec['source_path'].replace('/', os.sep))
        d = fitz.open(src); pages = []
        for i, pg in enumerate(d):
            txt = re.sub(r'[ \t]+\n', '\n', pg.get_text('text').strip())
            txt = re.sub(r'\n{3,}', '\n\n', txt).strip()
            pages.append(f'### 第 {i+1} 页\n\n{txt if txt else "_（本页未提取到文字；纯扫描卷请先运行 tools/02_ocr_hist_scans.py）_"}')
        d.close()
        title = rec['display_title']
        fm = _fm_simple({'title': title, 'year': rec['year'], 'subject': rec['subject'], 'area': rec['area'],
                         'paper_type': rec['paper_type'], 'scope': rec['scope'], 'exam_mode': rec['exam_mode'],
                         'comprehensive': rec['comprehensive'], 'coverage_regions': rec['coverage_regions'],
                         'pages': rec['pages'], 'quality_flags': rec['quality_flags'], 'source_repo': rec['source_repo'],
                         'source_url': rec['source_url'], 'ocr_source': 'pymupdf', 'formats': ['pdf', 'docx', 'md']})
        md = '\n'.join([fm, '', f'# {title}', '', '## 试题正文（文字提取）', '', '\n\n'.join(pages), ''])
    with open(md_path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(md)


def process_one(rec, force=False):
    seq = rec['seq']
    sp = os.path.join(WORK, 'status', f'{seq:04d}.json')
    md_path = os.path.join(ROOT, rec['md_path'])
    docx_path = os.path.join(ROOT, rec['docx_path'])
    pdf_path = os.path.join(ROOT, rec['pdf_path'])
    if not force and os.path.exists(sp):
        st = json.load(open(sp, encoding='utf-8'))
        if st.get('docx_mode') == 'text_rewrite' and st.get('pdf_mode') == 'text_rewrite':
            return dict(seq=seq, ok=True, skipped=True)
    t0 = time.time()
    try:
        if not os.path.exists(md_path):
            seed_missing_md(rec)
        raw = open(md_path, encoding='utf-8').read()
        meta, title, notes, blocks = T.parse_archive_md(raw)
        if not title:
            title = rec['display_title']
        orig_pages = rec.get('pages') or meta.get('pages') or meta.get('original_pages') or 0
        st_old = json.load(open(sp, encoding='utf-8')) if os.path.exists(sp) else {}
        text_source = meta.get('ocr_source') or meta.get('text_source') or st_old.get('md_ocr') or rec.get('ocr_source') or ''
        new_meta = {
            'title': title, 'year': rec['year'], 'subject': rec['subject'], 'area': rec['area'],
            'paper_type': rec['paper_type'], 'scope': rec['scope'], 'exam_mode': rec['exam_mode'],
            'comprehensive': rec['comprehensive'], 'coverage_regions': rec['coverage_regions'],
            'original_pages': orig_pages, 'quality_flags': rec['quality_flags'],
            'source_repo': rec['source_repo'], 'source_url': rec['source_url'],
            'text_source': text_source, 'text_version': True,
            'formats': ['pdf', 'docx', 'md'],
            'layout': 'pdf=文本重排PDF（可检索，附原卷页面影像处内嵌）, docx=可编辑文本DOCX（附原卷页面影像处内嵌）, md=可检索Markdown（附原卷页面影像处链接 assets/）',
        }
        md_txt = T.md_from_blocks(new_meta, title, NOTE_TEXT, blocks)
        # count body text chars
        char_count = sum(len(b.get('text', '')) for b in blocks if b['type'] in ('p', 'h2', 'h3', 'note', 'bullet'))
        char_count += sum(len(' '.join(r)) for b in blocks if b['type'] == 'table' for r in b['rows'])
        # build to temp then replace (avoid partial files)
        tmp_docx = docx_path + '.tmp.docx'; tmp_pdf = pdf_path + '.tmp.pdf'
        T.build_docx_text(new_meta, title, NOTE_TEXT, blocks, tmp_docx)
        T.build_pdf_text(new_meta, title, NOTE_TEXT, blocks, tmp_pdf)
        os.replace(tmp_docx, docx_path); os.replace(tmp_pdf, pdf_path)
        with open(md_path + '.tmp', 'w', encoding='utf-8', newline='\n') as f:
            f.write(md_txt)
        os.replace(md_path + '.tmp', md_path)
        # verify pdf text layer quickly
        import pymupdf as fitz
        d = fitz.open(pdf_path); npg = len(d); pdf_chars = sum(len(p.get_text()) for p in d); pdf_imgs = sum(len(p.get_images()) for p in d)
        d.close(); d = fitz.open(pdf_path)
        d.close()
        with open(pdf_path, 'rb') as f: _ = f.read(5)
        new_st = dict(st_old)
        new_st.update(dict(
            seq=seq, ok=True, pages=orig_pages, text_pdf_pages=npg, pdf_chars=pdf_chars, pdf_images=pdf_imgs,
            pdf_mode='text_rewrite', docx_mode='text_rewrite', text_built=True, body_chars=char_count, md_ocr=text_source,
            pdf_bytes=os.path.getsize(pdf_path), docx_bytes=os.path.getsize(docx_path), md_bytes=os.path.getsize(md_path),
            text_time=round(time.time() - t0, 2), text_at=time.strftime('%Y-%m-%d %H:%M:%S'),
        ))
        # preserve md_ocr / ocr fields
        tmp = sp + '.tmp'
        json.dump(new_st, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False)
        os.replace(tmp, sp)
        return dict(seq=seq, ok=True, time=new_st['text_time'], pdf_pages=npg, pdf_chars=pdf_chars, pdf_imgs=pdf_imgs,
                    pdf_bytes=new_st['pdf_bytes'], docx_bytes=new_st['docx_bytes'], body_chars=char_count)
    except Exception as e:
        return dict(seq=seq, ok=False, error=f'{type(e).__name__}: {e}', trace=traceback.format_exc()[-1200:], time=round(time.time() - t0, 2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--workers', type=int, default=8)
    ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--start', type=int, default=0)
    ap.add_argument('--end', type=int, default=999999)
    ap.add_argument('--year', type=int, default=0)
    ap.add_argument('--subject', default='')
    ap.add_argument('--force', action='store_true')
    ap.add_argument('--skip-image-only', action='store_true', help='skip records whose MD is still waiting for OCR (status md_ocr == image-only)')
    args = ap.parse_args()
    records = load_records()
    todo = [r for r in records if args.start <= r['seq'] <= args.end and (not args.year or r['year'] == args.year) and (not args.subject or r['subject'] == args.subject)]
    if args.skip_image_only:
        keep = []
        for r in todo:
            sp = os.path.join(WORK, 'status', f"{r['seq']:04d}.json")
            if os.path.exists(sp) and json.load(open(sp, encoding='utf-8')).get('md_ocr') == 'image-only':
                continue
            keep.append(r)
        todo = keep
    if args.limit:
        todo = todo[:args.limit]
    print(f'text rebuild targets: {len(todo)}, workers={args.workers}', flush=True)
    from concurrent.futures import ProcessPoolExecutor, as_completed
    t0 = time.time(); done = ok = skip = fail = 0; errs = []; sizes = collections.Counter(); low_chars = []
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(process_one, r, args.force): r for r in todo}
        for fut in as_completed(futs):
            r = futs[fut]
            try:
                res = fut.result()
            except Exception as e:
                res = dict(seq=r['seq'], ok=False, error=str(e))
            done += 1
            if res.get('ok'):
                ok += 1
                if res.get('skipped'):
                    skip += 1
                else:
                    for k in ('pdf_bytes', 'docx_bytes'):
                        sizes[k] += res.get(k, 0)
                    if res.get('body_chars', 999) < 80:
                        low_chars.append((r['seq'], r.get('body_chars')))
            else:
                fail += 1; errs.append((r['seq'], res.get('error')))
                print('ERR', r['seq'], res.get('error'), res.get('trace', '')[-400:], flush=True)
            if done % 100 == 0 or done == len(todo):
                print(f'[{done}/{len(todo)}] ok={ok} skip={skip} fail={fail} elapsed={time.time()-t0:.0f}s pdfMB={sizes["pdf_bytes"]/1e6:.1f} docxMB={sizes["docx_bytes"]/1e6:.1f}', flush=True)
    print(f'TEXT BUILD DONE total={len(todo)} ok={ok} skipped={skip} fail={fail} elapsed={time.time()-t0:.0f}s', flush=True)
    if low_chars:
        print('low-char records:', low_chars[:20], 'count', len(low_chars), flush=True)
    if errs:
        print('errors:', errs[:20], flush=True)


if __name__ == '__main__':
    main()

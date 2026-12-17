# -*- coding: utf-8 -*-
"""Step 2 (OCR helper): OCR image-only historical papers (1952-2007 math/physics).

Targets deekur records with little/no PDF text layer that have not yet been OCRed
(status md_ocr absent / 'image-only' / 'pymupdf'). Writes text-body MD and updates
work/status/<seq>.json. Uses RapidOCR with one intra-op thread per worker; run
with 8-10 workers.
"""
import os, sys, re, json, time, argparse
sys.path.insert(0, os.path.dirname(__file__))
from common import *
import pymupdf as fitz
from PIL import Image
import numpy as np

sys.stdout.reconfigure(encoding='utf-8')
_OCR = None


def get_ocr():
    global _OCR
    if _OCR is None:
        from rapidocr_onnxruntime import RapidOCR
        _OCR = RapidOCR(intra_op_num_threads=1, inter_op_num_threads=1)
    return _OCR


def frontmatter(d):
    lines = ['---']
    for k, v in d.items():
        if isinstance(v, (int, float)):
            lines.append(f'{k}: {v}')
        elif isinstance(v, list):
            lines.append(f"{k}: [{', '.join(json.dumps(str(x), ensure_ascii=False) for x in v)}]")
        elif v == '':
            lines.append(f'{k}: ""')
        else:
            lines.append(f'{k}: {json.dumps(str(v), ensure_ascii=False)}')
    lines.append('---')
    return '\n'.join(lines)


def ocr_page(pg, max_side=1300, dpi=100):
    w, h = pg.rect.width, pg.rect.height
    zoom = min(dpi / 72.0, max_side / max(w, h))
    pm = pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom), colorspace=fitz.csGRAY)
    im = Image.frombytes('L', (pm.width, pm.height), pm.samples).convert('RGB')
    arr = np.asarray(im)
    try:
        res, _ = get_ocr()(arr, use_cls=False)
    except TypeError:
        res, _ = get_ocr()(arr)
    if not res:
        return ''
    return '\n'.join(str(it[1]).strip() for it in res if str(it[1]).strip())


def ocr_one(rec):
    t0 = time.time(); seq = rec['seq']
    src = os.path.join(UPSTREAM_DEE, rec['source_repo'].split('/')[1], rec['source_path'].replace('/', os.sep))
    try:
        d = fitz.open(src); pages_txt = []; n_ocr = 0
        for i, pg in enumerate(d):
            txt = pg.get_text('text').strip()
            if len(txt) < 25:
                ot = ocr_page(pg)
                if len(ot) > len(txt):
                    txt = ot; n_ocr += 1
            txt = re.sub(r'[ \t]+\n', '\n', txt)
            txt = re.sub(r'\n{3,}', '\n\n', txt).strip()
            if not txt:
                txt = '_（本页未能识别出文字，请核对原始来源）_'
            pages_txt.append(f'### 第 {i+1} 页\n\n{txt}')
        d.close()
        body = '\n\n'.join(pages_txt)
        fm = frontmatter({
            'title': rec['display_title'], 'year': rec['year'], 'subject': rec['subject'],
            'area': rec['area'], 'paper_type': rec['paper_type'], 'scope': rec['scope'],
            'exam_mode': rec['exam_mode'], 'comprehensive': rec['comprehensive'],
            'coverage_regions': rec['coverage_regions'], 'pages': rec['pages'],
            'quality_flags': rec['quality_flags'], 'source_repo': rec['source_repo'],
            'source_url': rec['source_url'], 'ocr_source': 'pymupdf+rapidocr', 'formats': ['pdf', 'docx', 'md'],
        })
        note = ('> **文本版说明**：本文件为可检索、可编辑的文本重排版。早期试卷原件多有印刷模糊，正文由扫描页 RapidOCR 识别，'
                '公式、上下标、表格与图形题可能存在错漏；原卷版式与插图请核对原始来源（见 source_url）。')
        md = '\n'.join([fm, '', f"# {rec['display_title']}", '', note, '', '## 试题正文（OCR 文字版）', '', body, ''])
        mp = os.path.join(ROOT, rec['md_path'])
        os.makedirs(os.path.dirname(mp), exist_ok=True)
        with open(mp, 'w', encoding='utf-8', newline='\n') as f:
            f.write(md)
        sp = os.path.join(WORK, 'status', f'{seq:04d}.json')
        st = json.load(open(sp, encoding='utf-8')) if os.path.exists(sp) else dict(seq=seq, ok=True, pages=len(pages_txt), md_ocr='image-only')
        st['md_ocr'] = 'pymupdf+rapidocr'; st['md_bytes'] = os.path.getsize(mp); st['ocr_pages'] = n_ocr; st['ocr_time'] = round(time.time() - t0, 1)
        os.makedirs(os.path.dirname(sp), exist_ok=True); tmp = sp + '.tmp'
        json.dump(st, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False); os.replace(tmp, sp)
        return dict(seq=seq, ok=True, n_ocr=n_ocr, pages=len(pages_txt), time=round(time.time() - t0, 1))
    except Exception as e:
        return dict(seq=seq, ok=False, error=f'{type(e).__name__}: {e}', time=round(time.time() - t0, 1))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--workers', type=int, default=8); ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--force', action='store_true')
    args = ap.parse_args()
    records = load_records(); todo = []
    for r in records:
        if r['kind'] != 'dee' or (r.get('hist_text_chars') or 0) >= 500:
            continue
        sp = os.path.join(WORK, 'status', f"{r['seq']:04d}.json")
        if os.path.exists(sp) and not args.force:
            st = json.load(open(sp, encoding='utf-8'))
            if st.get('md_ocr') in ('pymupdf+rapidocr', 'pymupdf-textlayer'):
                continue
        todo.append(r)
    if args.limit:
        todo = todo[:args.limit]
    print('OCR historical scan targets:', len(todo), 'workers', args.workers, 'pages', sum(r['pages'] for r in todo), flush=True)
    from concurrent.futures import ProcessPoolExecutor, as_completed
    t0 = time.time(); done = ok = 0; errs = []
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(ocr_one, r): r for r in todo}
        for fut in as_completed(futs):
            r = futs[fut]
            try:
                res = fut.result()
            except Exception as e:
                res = dict(seq=r['seq'], ok=False, error=str(e))
            done += 1
            if res.get('ok'): ok += 1
            else: errs.append((r['seq'], res.get('error')))
            if done % 5 == 0 or not res.get('ok') or done == len(todo):
                print(f"[{done}/{len(todo)}] ok={ok} err={len(errs)} elapsed={time.time()-t0:.0f}s seq={r['seq']} {r['year']} {r['subject']} pages={res.get('pages')} t={res.get('time')}s {res.get('error','')}", flush=True)
    print(f'OCR HIST DONE total={len(todo)} ok={ok} err={len(errs)} elapsed={time.time()-t0:.0f}s', flush=True)


if __name__ == '__main__':
    main()

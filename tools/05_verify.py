# -*- coding: utf-8 -*-
"""Step 5: verify every text artifact, compute checksums, check index links, write report."""
import os, sys, re, json, time, zipfile, hashlib, urllib.parse, collections, html
sys.path.insert(0, os.path.dirname(__file__))
from common import *

sys.stdout.reconfigure(encoding='utf-8')
WM_CHECK = re.compile(r'关注微信公众号|电子版无水印|学科网（北京）股份有限公司')


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def strip_md(body):
    t = re.sub(r'^---.*?---', '', body, flags=re.S)
    t = re.sub(r'^#{1,6} .*$', '', t, flags=re.M)
    t = re.sub(r'[|>*`_\-\[\]()]', '', t)
    return re.sub(r'\s+', '', t)


def check_one(rec):
    import pymupdf as fitz
    res = dict(seq=rec['seq'], errors=[], pdf_ok=False, docx_ok=False, md_ok=False,
               pdf_pages=0, pdf_chars=0, pdf_images=0, docx_chars=0, docx_images=0, docx_tables=0, md_chars=0,
               md_image_refs=0, md_images_missing=0,
               pdf_sha256='', docx_sha256='', md_sha256='', pdf_bytes=0, docx_bytes=0, md_bytes=0)
    try:
        paths = {k: os.path.join(ROOT, rec[f'{k}_path']) for k in ['pdf', 'docx', 'md']}
        for k, p in paths.items():
            if not os.path.exists(p):
                res['errors'].append(f'missing_{k}')
            elif os.path.getsize(p) == 0:
                res['errors'].append(f'empty_{k}')
        if res['errors']:
            return res
        # ---- PDF: valid text PDF, selectable text, zero embedded images ----
        d = fitz.open(paths['pdf'])
        n = len(d)
        res['pdf_pages'] = n
        if n <= 0:
            res['errors'].append('pdf_zero_pages')
        if getattr(d, 'needs_pass', False):
            res['errors'].append('pdf_encrypted')
        total_chars = 0; total_imgs = 0
        for i, pg in enumerate(d):
            total_chars += len(pg.get_text().strip())
            total_imgs += len(pg.get_images(full=True))
            if i in (0, n - 1):
                pix = pg.get_pixmap(dpi=20)
                if pix.width <= 0 or pix.height <= 0:
                    res['errors'].append('pdf_bad_render')
        d.close()
        res['pdf_chars'] = total_chars; res['pdf_images'] = total_imgs
        if total_chars < 30:
            res['errors'].append(f'pdf_text_too_short:{total_chars}')
        res['pdf_ok'] = not any(e.startswith('pdf_') for e in res['errors'])
        res['pdf_bytes'] = os.path.getsize(paths['pdf']); res['pdf_sha256'] = sha256_file(paths['pdf'])
        # ---- DOCX: valid OOXML, text present, no images/drawings ----
        with zipfile.ZipFile(paths['docx']) as z:
            bad = z.testzip()
            if bad:
                res['errors'].append(f'docx_bad_zip:{bad}')
            names = set(z.namelist())
            for must in ['[Content_Types].xml', 'word/document.xml', 'word/_rels/document.xml.rels', 'word/styles.xml']:
                if must not in names:
                    res['errors'].append(f'docx_missing:{must}')
            xml = z.read('word/document.xml').decode('utf-8', 'replace')
            ndraw = len(re.findall(r'<w:drawing[ >]', xml)) + len(re.findall(r'<w:pict[ >]', xml))
            media = [x for x in names if x.startswith('word/media/')]
            texts = re.findall(r'<w:t[^>]*>(.*?)</w:t>', xml, flags=re.S)
            dtext = html.unescape(''.join(texts))
            dchars = len(re.sub(r'\s+', '', dtext))
            ntables = len(re.findall(r'<w:tbl[ >]', xml))
            if dchars < 30:
                res['errors'].append(f'docx_text_too_short:{dchars}')
            foot = ''.join(html.unescape(''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>', z.read(nm).decode('utf-8', 'replace'), flags=re.S)))
                           for nm in names if nm.startswith('word/footer'))
            if 'PAGE' not in ''.join(z.read(nm).decode('utf-8', 'replace') for nm in names if nm.startswith('word/footer')) and '第' not in foot:
                res['errors'].append('docx_no_page_footer')
        res['docx_chars'] = dchars; res['docx_images'] = len(media); res['docx_tables'] = ntables
        res['docx_ok'] = not any(e.startswith('docx_') for e in res['errors'])
        res['docx_bytes'] = os.path.getsize(paths['docx']); res['docx_sha256'] = sha256_file(paths['docx'])
        # ---- MD: metadata, page markers, body text ----
        mt = open(paths['md'], encoding='utf-8').read()
        if not mt.startswith('---\n'):
            res['errors'].append('md_no_frontmatter')
        parts = mt.split('---', 2)
        if len(parts) < 3:
            res['errors'].append('md_bad_frontmatter')
        else:
            fm = parts[1]; body = parts[2].strip()
            for key in [f"year: {rec['year']}", f"subject: \"{rec['subject']}\"", 'source_url:', 'text_version: true', 'layout:']:
                if key not in fm:
                    res['errors'].append(f'md_fm_missing:{key[:20]}')
            if '### 第 1 页' not in body:
                res['errors'].append('md_no_page_heading')
            mc = len(strip_md(body))
            res['md_chars'] = mc
            if mc < 30:
                res['errors'].append(f'md_text_too_short:{mc}')
            wm = 0
            for ln in body.splitlines():
                s = ln.strip()
                if WM_CHECK.search(s):
                    wm += 1
            res['md_watermark_lines'] = wm
            img_refs = re.findall(r'!\[[^\]]*\]\(([^)]+)\)', body)
            res['md_image_refs'] = len(img_refs)
            md_dir = os.path.dirname(paths['md'])
            miss_imgs = [src for src in img_refs
                         if not os.path.exists(src if os.path.isabs(src) else os.path.join(md_dir, src))]
            res['md_images_missing'] = len(miss_imgs)
            if miss_imgs:
                res['errors'].append(f'md_images_missing:{len(miss_imgs)}')
            if img_refs and total_imgs == 0:
                res['errors'].append('pdf_page_images_missing_for_md_refs')
            if img_refs and len(media) == 0:
                res['errors'].append('docx_page_images_missing_for_md_refs')
        res['md_ok'] = not any(e.startswith('md_') for e in res['errors'])
        res['md_bytes'] = os.path.getsize(paths['md']); res['md_sha256'] = sha256_file(paths['md'])
    except Exception as e:
        res['errors'].append(f'exception:{type(e).__name__}:{e}')
    return res


def check_links():
    files = [os.path.join(ROOT, 'README.md'), os.path.join(ROOT, 'SOURCES.md'), os.path.join(ROOT, 'NOTICE.md'),
             os.path.join(ROOT, 'catalog', 'README.md'), os.path.join(ROOT, 'indexes', 'README.md'),
             os.path.join(ROOT, 'docs', 'COVERAGE.md'), os.path.join(ROOT, 'docs', 'QUALITY.md'),
             os.path.join(ROOT, 'docs', 'VERIFICATION.md'), os.path.join(ROOT, 'docs', 'AUDIT.md')]
    files += [os.path.join(dp, f) for dp, dn, fn in os.walk(os.path.join(ROOT, 'archive')) for f in fn if f == 'README.md']
    files += [os.path.join(dp, f) for dp, dn, fn in os.walk(os.path.join(ROOT, 'indexes')) for f in fn if f.endswith('.md')]
    link_re = re.compile(r'\]\(([^)\s]+)\)')
    checked = broken = 0; bad = []
    for fp in sorted(set(files)):
        if not os.path.exists(fp):
            continue
        txt = open(fp, encoding='utf-8').read()
        for m in link_re.finditer(txt):
            url = m.group(1)
            if url.startswith(('http://', 'https://', 'mailto:', '#')):
                continue
            target = urllib.parse.unquote(url.split('#')[0])
            if not target or '<' in target or '*' in target:
                continue
            full = os.path.normpath(os.path.join(os.path.dirname(fp), target))
            checked += 1
            if not os.path.exists(full):
                broken += 1
                if len(bad) < 30:
                    bad.append((os.path.relpath(fp, ROOT).replace('\\', '/'), url))
    return checked, broken, bad


def main():
    records = load_records()
    from concurrent.futures import ProcessPoolExecutor
    t0 = time.time(); results = []
    with ProcessPoolExecutor(max_workers=8) as ex:
        for i, r in enumerate(ex.map(check_one, records, chunksize=20), 1):
            results.append(r)
            if i % 250 == 0:
                print(f'verified {i}/{len(records)} elapsed={time.time()-t0:.0f}s', flush=True)
    errs = [r for r in results if r['errors']]
    print('artifact check done', len(results), 'errors', len(errs), f'{time.time()-t0:.0f}s')
    for r in errs[:15]:
        print(' ERR', r['seq'], r['errors'])
    rec_by_seq = {r['seq']: r for r in records}
    crows = []
    for r in results:
        rr = rec_by_seq[r['seq']]
        crows.append(dict(seq=r['seq'], year=rr['year'], subject=rr['subject'], area=rr['area'], paper_type=rr['paper_type'],
                          pdf_pages=r['pdf_pages'], pdf_chars=r['pdf_chars'], pdf_images=r['pdf_images'],
                          docx_chars=r['docx_chars'], docx_images=r['docx_images'], md_chars=r['md_chars'],
                          md_image_refs=r.get('md_image_refs', 0),
                          pdf_bytes=r['pdf_bytes'], pdf_sha256=r['pdf_sha256'], docx_bytes=r['docx_bytes'], docx_sha256=r['docx_sha256'],
                          md_bytes=r['md_bytes'], md_sha256=r['md_sha256']))
    write_csv(os.path.join(CATALOG, 'artifact_checksums.csv'), crows,
              ['seq', 'year', 'subject', 'area', 'paper_type', 'pdf_pages', 'pdf_chars', 'pdf_images', 'docx_chars', 'docx_images',
               'md_chars', 'md_image_refs', 'pdf_bytes', 'pdf_sha256', 'docx_bytes', 'docx_sha256', 'md_bytes', 'md_sha256'])
    checked, broken, bad = check_links()
    print('links checked', checked, 'broken', broken, bad[:5])
    ok_pdf = sum(1 for r in results if r['pdf_ok']); ok_docx = sum(1 for r in results if r['docx_ok']); ok_md = sum(1 for r in results if r['md_ok'])
    totals = {k: sum(r[k] for r in results) for k in ['pdf_bytes', 'docx_bytes', 'md_bytes', 'pdf_pages', 'pdf_chars', 'pdf_images', 'docx_chars', 'docx_images', 'docx_tables', 'md_chars']}
    wm_md = sum(r.get('md_watermark_lines', 0) for r in results)
    pdf_img_papers = sum(1 for r in results if r['pdf_images'] > 0)
    docx_img_papers = sum(1 for r in results if r['docx_images'] > 0)
    md_img_papers = sum(1 for r in results if r.get('md_image_refs', 0) > 0)
    md_img_refs = sum(r.get('md_image_refs', 0) for r in results)
    md_img_missing = sum(r.get('md_images_missing', 0) for r in results)
    report = dict(verified_at=time.strftime('%Y-%m-%d %H:%M:%S'), total=len(records), pdf_ok=ok_pdf, docx_ok=ok_docx, md_ok=ok_md,
                  artifact_errors=len(errs), error_details=[dict(seq=r['seq'], errors=r['errors']) for r in errs[:100]],
                  links_checked=checked, links_broken=broken, broken_links=bad, totals=totals,
                  md_residual_watermark_lines=wm_md,
                  pdf_image_papers=pdf_img_papers, docx_image_papers=docx_img_papers, md_image_papers=md_img_papers,
                  md_image_refs=md_img_refs, md_images_missing=md_img_missing,
                  pdf_modes=dict(collections.Counter(r.get('pdf_mode', '') for r in records)),
                  docx_modes=dict(collections.Counter(r.get('docx_mode', '') for r in records)),
                  md_ocr=dict(collections.Counter(r.get('md_ocr', '') for r in records)),
                  elapsed_sec=round(time.time() - t0, 1))
    json.dump(report, open(os.path.join(CATALOG, 'verification_report.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    samples = []
    for key in [(2025, '数学', '全国', '新高考全国Ⅰ卷'), (2024, '语文', '全国', '新高考全国Ⅰ卷'), (1952, '物理', '全国', '全国卷'),
                (2025, '英语', '全国', '新高考全国Ⅰ卷'), (1977, '数学', '云南', '云南卷')]:
        for r in records:
            if (r['year'], r['subject'], r['area'], r['paper_type']) == key:
                st = next((x for x in results if x['seq'] == r['seq']), None)
                if st:
                    samples.append((r, st))
                break
    lines = ['# 产物校验报告', '',
             f"校验时间：{report['verified_at']}；校验脚本：`tools/05_verify.py`。", '',
             '## 1. 校验结果汇总', '',
             '| 检查项 | 结果 |', '| --- | ---: |',
             f"| 目录记录 | {len(records)} |",
             f"| PDF 可打开、可渲染、含可选文本（>30 字符） | {ok_pdf}/{len(records)} |",
             f"| DOCX 为合法 OOXML、含正文文本、含页码页脚 | {ok_docx}/{len(records)} |",
             f"| MD 含 YAML 元数据（`text_version: true`/`layout`/`source_url`）、`### 第 1 页` 标记与正文 | {ok_md}/{len(records)} |",
             f"| 产物级错误总数 | {len(errs)} |",
             f"| 索引/README 相对链接检查 | {checked} 条，失效 {broken} 条 |",
             f"| PDF 总页数（文本重排后） | {totals['pdf_pages']:,} 页 |",
             f"| PDF 可提取字符总数 | {totals['pdf_chars']:,} 字符 |",
             f"| 含原卷页面影像的试卷数（PDF / DOCX / MD） | {pdf_img_papers} / {docx_img_papers} / {md_img_papers} 套 |",
             f"| PDF 内嵌原卷页面影像总数 / DOCX 内嵌图片总数 | {totals['pdf_images']} 张 / {totals['docx_images']} 张 |",
             f"| MD 原卷页面影像引用 / 缺失文件 | {md_img_refs} 条 / {md_img_missing} 条 |",
             f"| DOCX 正文文本总数 | {totals['docx_chars']:,} 字符 |",
             f"| MD 正文文本总数 | {totals['md_chars']:,} 字符 |",
             f"| PDF / DOCX / MD 总体积 | {totals['pdf_bytes']/1e6:.1f} MB / {totals['docx_bytes']/1e6:.1f} MB / {totals['md_bytes']/1e6:.1f} MB |",
             f"| 清洗后 MD 仍残留的已知水印模式行 | {wm_md} 行 |",
             f"| 校验耗时 | {report['elapsed_sec']} 秒 |", '',
             '## 2. 格式与文本来源分布', '',
             '- PDF 模式：' + '；'.join(f'`{k}` {v} 套' for k, v in report['pdf_modes'].items()),
             '- DOCX 模式：' + '；'.join(f'`{k}` {v} 套' for k, v in report['docx_modes'].items()),
             '- MD 文本来源：' + '；'.join(f'`{k}` {v} 套' for k, v in sorted(report['md_ocr'].items(), key=lambda kv: -kv[1])), '',
             '> 三种格式以可检索文本为主体：PDF 由 ReportLab 排版并嵌入宋体/黑体/楷体子集，DOCX 为 python-docx 可编辑文本，MD 为同源 Markdown；部分记录在对应页末附从上游原卷 PDF 渲染的灰度页面影像（`assets/` 目录，PDF/DOCX 内嵌、MD 相对链接），用于对照原卷插图、公式与版式。', '',
             '## 3. SHA-256 校验样例', '',
             '全部文件的 SHA-256、页数、字符数见 [`catalog/artifact_checksums.csv`](../catalog/artifact_checksums.csv)。', '',
             '| 试卷 | 原卷页数 | 文本 PDF 页数 / 字符 / 内嵌影像 | PDF 体积 / SHA-256 前 16 位 | DOCX 字符 / 体积 / SHA-256 前 16 位 | MD 字符 / 体积 / SHA-256 前 16 位 |',
             '| --- | ---: | --- | --- | --- | --- |']
    for r, st in samples:
        lines.append(f"| {r['display_title']} | {r['pages']} | {st['pdf_pages']} / {st['pdf_chars']:,} / {st['pdf_images']} | {st['pdf_bytes']/1e3:.0f} KB / `{st['pdf_sha256'][:16]}` | {st['docx_chars']:,} / {st['docx_bytes']/1e3:.0f} KB / `{st['docx_sha256'][:16]}` | {st['md_chars']:,} / {st['md_bytes']/1e3:.0f} KB / `{st['md_sha256'][:16]}` |")
    lines += ['', '## 4. 错误明细', '']
    if errs:
        lines += ['| seq | 错误 |', '| ---: | --- |'] + [f"| {r['seq']} | {'; '.join(r['errors'])} |" for r in errs[:100]]
    else:
        lines.append('无。全部记录通过产物级校验。')
    lines += ['', '## 5. 复现校验', '', '```bash', 'python tools/05_verify.py', '```', '']
    open(os.path.join(ROOT, 'docs', 'VERIFICATION.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
    print('WROTE verification report')


if __name__ == '__main__':
    main()

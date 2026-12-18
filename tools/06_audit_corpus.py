# -*- coding: utf-8 -*-
"""Step 6: independent corpus audit (no network, read-only).

Checks every catalog record against its archive Markdown:
- normalized-text duplicates (shared/common paper copies) and fingerprint counts;
- front matter vs catalog metadata (year/subject/area/paper_type/quality_flags/source_url);
- page markers, image references vs catalog pdf_images;
- residual OCR watermarks, analysis/recalled heuristics, replacement characters.

Usage:
    python tools/06_audit_corpus.py [--output catalog/audit_corpus_report.json]
"""
import os, sys, re, csv, json, html, hashlib, argparse, collections
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, CATALOG

ANALYSIS_RE = re.compile(r'参考答案与试题解析|答案与解析|试题解析|答案详解|详细解析|解析版')
WM_RESIDUE_PATTERNS = [
    re.compile(r'(?:微信)?(?:公众?号|众号)\s*[:：·，,]?\s*(?:雪山学社|晚风2025|海豹智慧|启智物理|智慧物理学习|派哥历史|语文教与学|浙教视野|高中思政教与学|京考一点通|好好向上高中政治)'),
    re.compile(r'雪山学社|zxxk|高三答案[》公众号]*|微信公众号\s*浙教视野|公众号[·•]\s*(?:晚风2025|海豹智慧|启智物理|智慧物理学习|派哥历史)|高考资源网|21世纪教育网|全品高考网|菁优网|小红书号\s*[:：]\s*\d+|高考直通车试题免费下载|源头学子|榆林教学|zhenti\.com|ckones\.com|xk100', re.I),
]
BRACKET_SRC_RE = re.compile(r'\[(?:来源|from)\s*[:：][^\]]{0,60}\]')
BRACKET_WM_RE = re.compile(r'学科网|学[._&,+|*#§。、]*科[._&,+|*#§。、]*网|zxxk|z\.?xx|xk100|from\s*:\s*www', re.I)


def has_residue(body):
    if any(p.search(body) for p in WM_RESIDUE_PATTERNS):
        return True
    return any(BRACKET_WM_RE.search(m.group(0)) for m in BRACKET_SRC_RE.finditer(body))


def norm_fingerprint(body):
    # appended page-image appendix notes (round15+) are metadata, not exam text
    body = re.sub(r'^> 附：.*轮补入.*$', '', body, flags=re.M)
    t = re.sub(r'!\[[^\]]*\]\([^)]+\)', '', body)
    t = re.sub(r'^#{1,6} .*$', '', t, flags=re.M)
    canon = re.sub(r'[\s#*>\-|`_\[\]()]', '', t)
    return hashlib.sha1(canon.encode('utf-8')).hexdigest()[:12], len(canon)


def parse_fm(text):
    m = re.match(r'^---\n(.*?)\n---\n(.*)$', text, flags=re.S)
    if not m:
        return {}, text
    fm = {}
    for ln in m.group(1).splitlines():
        if ':' not in ln:
            continue
        k, v = ln.split(':', 1)
        v = v.strip()
        try:
            fm[k.strip()] = json.loads(v)
        except Exception:
            fm[k.strip()] = v.strip('"')
    return fm, m.group(2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--output', default='')
    args = ap.parse_args()
    rows = list(csv.DictReader(open(os.path.join(CATALOG, 'papers.csv'), encoding='utf-8-sig', newline='')))
    findings = collections.defaultdict(list)
    groups = collections.defaultdict(list)
    for r in rows:
        p = os.path.join(ROOT, r['md_path'])
        if not os.path.exists(p):
            findings['missing_md'].append(r['seq']); continue
        t = open(p, encoding='utf-8').read()
        fm, body = parse_fm(t)
        for k in ('year', 'subject', 'area', 'paper_type', 'quality_flags', 'source_url'):
            fv, cv = fm.get(k), r.get(k)
            if k == 'year':
                try: fv = int(fv)
                except Exception: pass
                cv = int(cv)
            if str(fv or '') != str(cv or ''):
                findings['meta_mismatch'].append((r['seq'], k, str(fv)[:40], str(cv)[:40]))
        nums = [int(x) for x in re.findall(r'^### 第 (\d+) 页\s*$', body, flags=re.M)]
        if not nums or nums[0] != 1 or nums != list(range(1, len(nums) + 1)):
            findings['page_marker_anomaly'].append((r['seq'], r['slug'], nums[:8]))
        imgs = re.findall(r'!\[[^\]]*\]\(([^)]+)\)', body)
        if len(imgs) != int(r['pdf_images'] or 0):
            findings['image_ref_mismatch'].append((r['seq'], len(imgs), r['pdf_images']))
        if has_residue(body):
            findings['watermark_residue'].append(r['seq'])
        plain = re.sub(r'\s+', '', re.sub(r'!\[[^\]]*\]\([^)]+\)', '', body))
        if ANALYSIS_RE.search(plain[:800]) and 'analysis_version' not in r['quality_flags']:
            findings['analysis_unflagged'].append(r['seq'])
        if '回忆' in plain[:230] and 'recalled_version' not in r['quality_flags']:
            findings['recalled_unflagged'].append(r['seq'])
        fp, n = norm_fingerprint(body)
        groups[fp].append(r)
    dups = {fp: g for fp, g in groups.items() if len(g) > 1}
    diff_meta = [g for g in dups.values() if len({(x['year'], x['subject'], x['area'], x['paper_type']) for x in g}) > 1]
    report = dict(
        total_records=len(rows),
        distinct_texts=len(groups),
        duplicate_text_entries=sum(len(g) - 1 for g in dups.values()),
        shared_text_groups=len(dups),
        duplicate_groups_with_diff_meta=len(diff_meta),
        checks={k: len(v) for k, v in sorted(findings.items())},
        samples={k: v[:20] for k, v in findings.items() if v},
    )
    print(json.dumps(report, ensure_ascii=False, indent=1))
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=1)
        print('written', args.output)


if __name__ == '__main__':
    main()

# -*- coding: utf-8 -*-
"""Step 0 (optional): fetch upstream repositories into upstream/ (gitignored).

* biabwish/gaokao-papers-index: sparse partial clone, checks out data/docs/indexes/
  scripts/schema/README + papers/**/*.md + papers/**/*.pdf (no mp3).
* deekur/gaokaomath & deekur/gaokaophysics: sparse partial clone, checks out only
  pre-2008 paths (春季高考 + 普通高考/1952..2007).

Requires git and network access. Re-running is safe (skips existing clones).
"""
import os, sys, json, subprocess, shutil
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, WORK, ensure_dir

sys.stdout.reconfigure(encoding='utf-8')


def run(cmd, cwd=None):
    print('+', ' '.join(cmd), flush=True)
    r = subprocess.run(cmd, cwd=cwd)
    if r.returncode != 0:
        raise SystemExit(f'command failed: {cmd}')


def fetch_biabwish():
    dst = os.path.join(ROOT, 'upstream', 'biabwish')
    if not os.path.isdir(os.path.join(dst, '.git')):
        ensure_dir(os.path.dirname(dst))
        run(['git', 'clone', '--filter=blob:none', '--no-checkout', 'https://github.com/biabwish/gaokao-papers-index.git', dst])
        run(['git', 'sparse-checkout', 'init', '--no-cone'], cwd=dst)
        run(['git', 'sparse-checkout', 'set', '/data/', '/docs/', '/indexes/', '/scripts/', '/schema/', '/README.md', '/papers/**/*.md'], cwd=dst)
        run(['git', 'checkout', 'main'], cwd=dst)
        run(['git', 'sparse-checkout', 'add', '/papers/**/*.pdf'], cwd=dst)
        run(['git', 'checkout', 'main'], cwd=dst)


def fetch_deekur():
    out = {}
    for repo, short in [('deekur/gaokaomath', 'gaokaomath'), ('deekur/gaokaophysics', 'gaokaophysics')]:
        dst = os.path.join(ROOT, 'upstream', 'deekur', short)
        if not os.path.isdir(os.path.join(dst, '.git')) and not os.path.isdir(dst):
            ensure_dir(os.path.dirname(dst))
            run(['git', 'clone', '--filter=blob:none', '--no-checkout', f'https://github.com/{repo}.git', dst])
            run(['git', 'sparse-checkout', 'init', '--no-cone'], cwd=dst)
            pats = ['/春季高考/'] + [f'/普通高考/{y}/' for y in range(1952, 2008)]
            run(['git', 'sparse-checkout', 'set'] + pats, cwd=dst)
            run(['git', 'checkout', 'main'], cwd=dst)
        items = []
        for base in ['春季高考', os.path.join('普通高考')]:
            for dp, dn, fn in os.walk(os.path.join(dst, base)):
                for f in sorted(fn):
                    if not f.lower().endswith('.pdf'):
                        continue
                    full = os.path.join(dp, f)
                    rel = os.path.relpath(full, dst).replace(os.sep, '/')
                    if base == '普通高考':
                        ydir = rel.split('/')[1]
                        if not (ydir.isdigit() and int(ydir) <= 2007):
                            continue
                    items.append(dict(path=rel, size=os.path.getsize(full)))
        out[repo] = items
        print(repo, 'pre-2008 PDFs:', len(items), 'MB:', round(sum(x['size'] for x in items) / 1e6, 1), flush=True)
    ensure_dir(WORK)
    json.dump(out, open(os.path.join(WORK, 'deekur_pre2008.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    # compatibility filename used by 01_build_catalog.py
    json.dump(out, open(os.path.join(ROOT, 'work_deekur_pre2008.json'), 'w', encoding='utf-8'), ensure_ascii=False)


if __name__ == '__main__':
    fetch_biabwish()
    fetch_deekur()
    print('upstream ready.')

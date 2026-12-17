# -*- coding: utf-8 -*-
"""Shared constants and helpers for the Gaokao Exam Archive build pipeline."""
import os, re, json, csv, hashlib, unicodedata

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
UPSTREAM_BIA = os.path.join(ROOT, 'upstream', 'biabwish')
UPSTREAM_DEE = os.path.join(ROOT, 'upstream', 'deekur')
WORK = os.path.join(ROOT, 'work')
ARCHIVE = os.path.join(ROOT, 'archive')
CATALOG = os.path.join(ROOT, 'catalog')

SUBJECTS = ['语文', '数学', '英语', '物理', '化学', '生物', '政治', '历史', '地理']
SUBJECT_EN = {'语文': 'chinese', '数学': 'math', '英语': 'english', '物理': 'physics',
              '化学': 'chemistry', '生物': 'biology', '政治': 'politics', '历史': 'history', '地理': 'geography'}
SUBJECT_ORDER = {s: i for i, s in enumerate(SUBJECTS)}
PROVINCES = ['北京', '天津', '河北', '山西', '内蒙古', '辽宁', '吉林', '黑龙江', '上海', '江苏', '浙江',
             '安徽', '福建', '江西', '山东', '河南', '湖北', '湖南', '广东', '广西', '海南', '重庆',
             '四川', '贵州', '云南', '西藏', '陕西', '甘肃', '青海', '宁夏', '新疆']
REGION_CODES = {'全国': '全国', '北京': 'BJ', '天津': 'TJ', '河北': 'HE', '山西': 'SX', '内蒙古': 'NM',
                '辽宁': 'LN', '吉林': 'JL', '黑龙江': 'HL', '上海': 'SH', '江苏': 'JS', '浙江': 'ZJ',
                '安徽': 'AH', '福建': 'FJ', '江西': 'JX', '山东': 'SD', '河南': 'HA', '湖北': 'HB',
                '湖南': 'HN', '广东': 'GD', '广西': 'GX', '海南': 'HI', '重庆': 'CQ', '四川': 'SC',
                '贵州': 'GZ', '云南': 'YN', '西藏': 'XZ', '陕西': 'SN', '甘肃': 'GS', '青海': 'QH',
                '宁夏': 'NX', '新疆': 'XJ'}
BIA_REPO = 'biabwish/gaokao-papers-index'
BIA_BASE = 'https://github.com/biabwish/gaokao-papers-index/blob/main/'
DEE_REPO_MATH = 'deekur/gaokaomath'
DEE_REPO_PHYS = 'deekur/gaokaophysics'
DEE_BASE = 'https://github.com/{repo}/blob/main/'


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)
    return path


def sanitize_slug(s):
    """Make a filesystem/Git/URL safe short slug (keeps CJK, removes awkward punctuation)."""
    s = s.replace('（', '(').replace('）', ')').replace('，', ',').replace('：', '-').replace(':', '-')
    s = re.sub(r'[\\/:*?"<>|\s]+', '', s)
    s = re.sub(r'[()（）]', '', s)
    s = s.replace(',', '')
    s = s.strip('._- ')
    return s[:90]


def norm_space(s):
    return re.sub(r'[ \t\u3000]+', ' ', s).strip()


def read_csv(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fieldnames=None):
    ensure_dir(os.path.dirname(path))
    if fieldnames is None:
        fieldnames = list(rows[0].keys()) if rows else []
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
        w.writeheader()
        for r in rows:
            w.writerow(r)


def load_records():
    with open(os.path.join(WORK, 'records.json'), encoding='utf-8') as f:
        return json.load(f)


def save_records(records):
    ensure_dir(WORK)
    with open(os.path.join(WORK, 'records.json'), 'w', encoding='utf-8') as f:
        json.dump(records, f, ensure_ascii=False, indent=1)

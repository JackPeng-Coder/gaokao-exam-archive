# -*- coding: utf-8 -*-
"""Shared Markdown parser + text-based DOCX/PDF renderers for the archive.

All three deliverables (MD, DOCX, PDF) are generated from the same plain-text
blocks; no page images or scanned bitmaps are embedded.
"""
import os, re, io, sys, json
from xml.sax.saxutils import escape as xml_escape

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, HRFlowable, Image as RLImage)
from reportlab.pdfgen import canvas as rl_canvas
from PIL import Image as PILImage

# ----------------------------------------------------------------------------- text normalisation
PUA_RE = re.compile(r'[\uf000-\uf8ff\ufffe\uffff\ud800-\udfff\u200b-\u200f\u202a-\u202e\u2028\u2029\ufeff]')
CTRL_RE = re.compile(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]')
ASH_RE = re.compile(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]')
NBSP_RE = re.compile(r'[\u00a0\u3000]')
NEW_BLOCK_RE = re.compile(
    r'^(?:[一二三四五六七八九十]+\s*[、.．]|[（(][一二三四五六七八九十\d]+[)）]|\d{1,2}\s*[．.、)）]|'
    r'[A-HＡ-Ｈ]\s*[．.、]|【[^】]{1,24}】|材料[一二三四五六七八九十\d]+|阅读(?:下面|下列|材料|图文)|'
    r'注意事项|绝密|机密|★|第\s*[ⅠⅡⅢⅣIV]+\s*卷|(?:单项|多项)?选择题|(?:填空|解答|实验|计算|综合)题|'
    r'[（(][A-HＡ-Ｈ][)）]|[（(][ⅠⅡⅢⅣIV]+[)）])'
)


def clean_text(s):
    if s is None:
        return ''
    s = str(s).replace('\r\n', '\n').replace('\r', '\n')
    s = s.replace('\x0c', '\n')
    s = PUA_RE.sub('□', s)
    s = CTRL_RE.sub('', s)
    s = s.replace('学科网（北京）股份有限公司', '').replace('学科网(北京)股份有限公司', '')
    s = s.replace('\u00a0', ' ')
    s = re.sub(r'[ \t]+', ' ', s)
    return s


def clean_line(s):
    return clean_text(s).strip()


def join_wrapped(lines):
    out = ''
    for ln in lines:
        ln = ln.strip()
        if not ln:
            continue
        if not out:
            out = ln
            continue
        a, b = out[-1], ln[0]
        if (a.isascii() and a.isalnum()) and (b.isascii() and b.isalnum()):
            out += ' ' + ln
        elif a in ',.;:!?' and (b.isascii() and b.isalnum()):
            out += ' ' + ln
        else:
            out += ln
    return out.strip()


def parse_frontmatter(text):
    meta = {}
    lines = text.replace('\r\n', '\n').split('\n')
    if not lines or lines[0].strip() != '---':
        return meta, text
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == '---':
            end = i
            break
    if end is None:
        return meta, text
    for ln in lines[1:end]:
        if ':' not in ln:
            continue
        k, v = ln.split(':', 1)
        k = k.strip(); v = v.strip()
        try:
            if v.startswith(('"', '[', '{')) or v in ('true', 'false', 'null') or re.fullmatch(r'-?\d+', v):
                meta[k] = json.loads(v)
            else:
                meta[k] = v
        except Exception:
            meta[k] = v.strip('"')
    return meta, '\n'.join(lines[end + 1:])


def yaml_value(v):
    if isinstance(v, bool):
        return 'true' if v else 'false'
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, list):
        return '[' + ', '.join(json.dumps(str(x), ensure_ascii=False) for x in v) + ']'
    return json.dumps(str(v), ensure_ascii=False)


PAGE_HEAD_RE = re.compile(r'^###\s*第\s*(\d+)\s*页\s*$')


def parse_archive_md(text):
    """Parse archive markdown into (meta, title, notes[], blocks[])."""
    meta, rest = parse_frontmatter(text)
    lines = clean_text(rest).split('\n')
    title = ''
    notes = []
    i = 0
    # title
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith('# ') and not s.startswith('## '):
            title = s[2:].strip(); i += 1; break
        i += 1
    # blockquote note lines
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1; continue
        if s.startswith('>'):
            notes.append(s.lstrip('>').strip()); i += 1; continue
        break
    blocks = []
    para = []

    def flush():
        nonlocal para
        if para:
            txt = join_wrapped(para)
            if txt:
                blocks.append(dict(type='p', text=txt))
            para = []

    def is_table_start(idx):
        if idx + 1 >= len(lines):
            return False
        a, b = lines[idx].strip(), lines[idx + 1].strip()
        return a.startswith('|') and b.startswith('|') and re.match(r'^\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?$', b) is not None

    while i < len(lines):
        raw = lines[i]
        s = raw.strip()
        if not s:
            flush(); i += 1; continue
        # table
        if is_table_start(i):
            flush()
            def cells(row):
                row = row.strip()
                if row.startswith('|'): row = row[1:]
                if row.endswith('|'): row = row[:-1]
                return [c.strip() for c in row.split('|')]
            header = cells(lines[i]); i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append(cells(lines[i])); i += 1
            blocks.append(dict(type='table', header=header, rows=rows)); continue
        m = PAGE_HEAD_RE.match(s)
        if m:
            flush(); blocks.append(dict(type='page', num=int(m.group(1)))); i += 1; continue
        m_img = re.match(r'^!\[([^\]]*)\]\(([^)]+)\)\s*$', s)
        if m_img:
            flush(); blocks.append(dict(type='image', alt=m_img.group(1), src=m_img.group(2))); i += 1; continue
        if s.startswith('### '):
            flush(); blocks.append(dict(type='h3', text=s[4:].strip())); i += 1; continue
        if s.startswith('## '):
            flush()
            ht = s[3:].strip()
            if not ht.startswith('试题正文'):
                blocks.append(dict(type='h2', text=ht))
            i += 1; continue
        if s.startswith('>'):
            flush(); blocks.append(dict(type='note', text=s.lstrip('>').strip())); i += 1; continue
        if re.match(r'^[-*]\s+', s):
            flush(); blocks.append(dict(type='bullet', text=re.sub(r'^[-*]\s+', '', s))); i += 1; continue
        if re.match(r'^[-*_]{3,}$', s):
            flush(); i += 1; continue
        # paragraph text
        if NEW_BLOCK_RE.match(s):
            flush(); para = [s]
        else:
            para.append(s)
        i += 1
    flush()
    return meta, title, notes, blocks


def md_from_blocks(meta, title, note, blocks):
    """Serialize back to Markdown from the same blocks."""
    order = ['title', 'year', 'subject', 'area', 'paper_type', 'scope', 'exam_mode', 'comprehensive',
             'coverage_regions', 'original_pages', 'quality_flags', 'source_repo', 'source_url',
             'text_source', 'text_version', 'formats', 'layout']
    fm = ['---']
    for k in order:
        if k in meta and meta[k] is not None and meta[k] != '':
            fm.append(f'{k}: {yaml_value(meta[k])}')
    fm.append('---')
    out = ['\n'.join(fm), '', f'# {title}', '']
    if note:
        out += ['> ' + note, '']
    out += ['## 试题正文（文本版）', '']
    for b in blocks:
        t = b['type']
        if t == 'page':
            out += [f"### 第 {b['num']} 页", '']
        elif t == 'h2':
            out += [f"## {b['text']}", '']
        elif t == 'h3':
            out += [f"### {b['text']}", '']
        elif t == 'note':
            out += [f"> {b['text']}", '']
        elif t == 'bullet':
            out += [f"- {b['text']}", '']
        elif t == 'p':
            out += [b['text'], '']
        elif t == 'image':
            out += [f"![{b.get('alt', '')}]({b['src']})", '']
        elif t == 'table':
            hdr = b['header']; rows = b['rows']
            ncol = max([len(hdr)] + [len(r) for r in rows]) if rows else len(hdr)
            def normrow(r):
                r = list(r) + [''] * (ncol - len(r)); return r[:ncol]
            out.append('| ' + ' | '.join(normrow(hdr)) + ' |')
            out.append('| ' + ' | '.join(['---'] * ncol) + ' |')
            for r in rows:
                out.append('| ' + ' | '.join(normrow(r)) + ' |')
            out.append('')
    return '\n'.join(out).rstrip() + '\n'


# ----------------------------------------------------------------------------- fonts for PDF
_FONTS = {}
_HERE = os.path.dirname(os.path.abspath(__file__))
# Open-source CJK fonts (OFL) shipped under tools/fonts/ are preferred; Windows fonts remain fallback.
_FONT_PATHS = [
    ('OpenSerif', [os.path.join(_HERE, 'fonts', 'NotoSerifSC-Regular.ttf'), 'C:/Windows/Fonts/simsun.ttc', 'C:/Windows/Fonts/simsun.ttf'], 0),
    ('OpenSans', [os.path.join(_HERE, 'fonts', 'NotoSansSC-Bold.ttf'), 'C:/Windows/Fonts/simhei.ttf', 'C:/Windows/Fonts/OpenSans.ttf'], None),
    ('OpenKai', [os.path.join(_HERE, 'fonts', 'ZCOOLXiaoWei-Regular.ttf'), 'C:/Windows/Fonts/STKAITI.TTF', 'C:/Windows/Fonts/simkai.ttf'], None),
    ('MSYH', ['C:/Windows/Fonts/msyh.ttc'], 0),
]


def ensure_fonts():
    global _FONTS
    if _FONTS:
        return _FONTS
    # allow override via env for Linux/CI (directory with simsun.ttc/simhei.ttf)
    extra_dir = os.environ.get('GAOKAO_FONTS_DIR', '')
    for name, paths, idx in _FONT_PATHS:
        if extra_dir:
            paths = [os.path.join(extra_dir, os.path.basename(p)) for p in paths] + paths
        for p in paths:
            if os.path.exists(p):
                try:
                    if idx is not None:
                        pdfmetrics.registerFont(TTFont(name, p, subfontIndex=idx))
                    else:
                        pdfmetrics.registerFont(TTFont(name, p))
                    _FONTS[name] = p
                    break
                except Exception:
                    continue
    if 'OpenSerif' not in _FONTS:
        raise RuntimeError('OpenSerif font not found (tools/fonts/NotoSerifSC-Regular.ttf or Windows OpenSerif fallback required)')
    if 'OpenSans' not in _FONTS:
        _FONTS['OpenSans'] = _FONTS['OpenSerif']
    if 'OpenKai' not in _FONTS:
        _FONTS['OpenKai'] = _FONTS['OpenSerif']
    return _FONTS


# ----------------------------------------------------------------------------- DOCX (editable text)
_DOCX_FONT_MAP = {
    '宋体': 'Noto Serif SC', '黑体': 'Noto Sans SC', '楷体': 'ZCOOL XiaoWei',
    'Times New Roman': 'Noto Serif SC', 'Arial': 'Noto Sans SC',
}
def _map_docx_font(name):
    if os.environ.get('GAOKAO_LEGACY_FONTS') == '1':
        return name
    return _DOCX_FONT_MAP.get(name, name)

def _docx_run_font(run, east='宋体', ascii_font='Times New Roman', size=10.5, bold=False, color=None):
    east = _map_docx_font(east); ascii_font = _map_docx_font(ascii_font)
    run.font.name = ascii_font
    run.font.size = Pt(size)
    run.bold = bold
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts'); rpr.append(rfonts)
    rfonts.set(qn('w:ascii'), ascii_font); rfonts.set(qn('w:hAnsi'), ascii_font); rfonts.set(qn('w:eastAsia'), east)
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


def _docx_style_fonts(style, east='宋体', ascii_font='Times New Roman'):
    east = _map_docx_font(east); ascii_font = _map_docx_font(ascii_font)
    style.font.name = ascii_font
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts'); rpr.append(rfonts)
    rfonts.set(qn('w:ascii'), ascii_font); rfonts.set(qn('w:hAnsi'), ascii_font); rfonts.set(qn('w:eastAsia'), east)


def _add_field(paragraph, instr, east='宋体', size=8.5, color='666666'):
    run = paragraph.add_run()
    _docx_run_font(run, east=east, size=size, color=color)
    fld1 = OxmlElement('w:fldChar'); fld1.set(qn('w:fldCharType'), 'begin')
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = f' {instr} '
    fld2 = OxmlElement('w:fldChar'); fld2.set(qn('w:fldCharType'), 'end')
    run._r.append(fld1); run._r.append(it); run._r.append(fld2)


def _docx_bottom_border(paragraph, color='999999', sz=6):
    ppr = paragraph._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), str(sz)); bottom.set(qn('w:space'), '4'); bottom.set(qn('w:color'), color)
    pbdr.append(bottom); ppr.append(pbdr)


def build_docx_text(meta, title, note, blocks, out_path):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0); sec.page_height = Cm(29.7)
    sec.left_margin = Cm(2.0); sec.right_margin = Cm(2.0); sec.top_margin = Cm(2.2); sec.bottom_margin = Cm(2.0)
    sec.header_distance = Cm(1.0); sec.footer_distance = Cm(1.1)

    normal = doc.styles['Normal']
    _docx_style_fonts(normal, '宋体', 'Times New Roman')
    normal.font.size = Pt(10.5)
    normal.paragraph_format.line_spacing = 1.35
    normal.paragraph_format.space_after = Pt(3)
    normal.paragraph_format.space_before = Pt(0)

    # header
    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    htxt = f"{meta.get('year', '')} 年 · {meta.get('subject', '')} · {meta.get('area', '')} · {meta.get('paper_type', '')}"
    _docx_run_font(hp.add_run(htxt), east='宋体', size=8.5, color='666666')
    _docx_bottom_border(hp, 'BBBBBB', 4)

    # footer with PAGE / NUMPAGES fields
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _docx_run_font(fp.add_run('高考真题档案 · 文本版 · 第 '), size=8.5, color='666666')
    _add_field(fp, 'PAGE')
    _docx_run_font(fp.add_run(' 页 / 共 '), size=8.5, color='666666')
    _add_field(fp, 'NUMPAGES')
    _docx_run_font(fp.add_run(' 页'), size=8.5, color='666666')

    # title
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(3)
    _docx_run_font(p.add_run(title), east='黑体', ascii_font='Arial', size=16, bold=True, color='1A1A1A')
    # meta line
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4)
    mtxt = f"{meta.get('year', '')} 年 · {meta.get('subject', '')} · {meta.get('area', '')} · {meta.get('paper_type', '')}" \
           f" · 原卷 {meta.get('original_pages', meta.get('pages', ''))} 页 · 文本重排版"
    _docx_run_font(p.add_run(mtxt), size=9, color='555555')
    if note:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Cm(0.3); p.paragraph_format.space_after = Pt(6)
        _docx_run_font(p.add_run(note), east='楷体', ascii_font='Times New Roman', size=9, color='666666')

    for b in blocks:
        t = b['type']
        if t == 'page':
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(4)
            _docx_run_font(p.add_run(f"— 第 {b['num']} 页 —"), size=8.5, color='777777')
        elif t == 'h2':
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            _docx_run_font(p.add_run(b['text']), east='黑体', ascii_font='Arial', size=12, bold=True, color='1F3864')
            _docx_bottom_border(p, '9DB2C8', 4)
        elif t == 'h3':
            p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            _docx_run_font(p.add_run(b['text']), east='黑体', ascii_font='Arial', size=10.5, bold=True)
        elif t == 'note':
            p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.3); p.paragraph_format.space_after = Pt(3)
            _docx_run_font(p.add_run(b['text']), east='楷体', size=9.5, color='555555')
        elif t == 'bullet':
            p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.5); p.paragraph_format.space_after = Pt(2)
            _docx_run_font(p.add_run('· ' + b['text']), size=10.5)
        elif t == 'image':
            src = b.get('src', '')
            ipath = src if os.path.isabs(src) else os.path.join(os.path.dirname(out_path), src)
            if os.path.exists(ipath):
                try:
                    with PILImage.open(ipath) as im:
                        wpx, hpx = im.size
                    wcm = wpx / 96.0 * 2.54
                    hcm = hpx / 96.0 * 2.54
                    scale = min(1.0, 15.5 / max(wcm, 0.01), 20.0 / max(hcm, 0.01))
                    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(2)
                    p.add_run().add_picture(ipath, width=Cm(wcm * scale))
                except Exception:
                    pass
        elif t == 'table':
            hdr = b['header']; rows = b['rows']
            ncol = max([len(hdr)] + [len(r) for r in rows]) if rows else len(hdr)
            if ncol <= 0:
                continue
            tbl = doc.add_table(rows=1 + len(rows), cols=ncol)
            tbl.style = 'Table Grid'; tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            def fill(cell, txt, bold=False):
                cp = cell.paragraphs[0]; cp.paragraph_format.space_after = Pt(0); cp.paragraph_format.line_spacing = 1.15
                cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                _docx_run_font(cp.add_run(str(txt)), east='黑体' if bold else '宋体', size=9, bold=bold)
            for j in range(ncol):
                fill(tbl.rows[0].cells[j], hdr[j] if j < len(hdr) else '', True)
            trpr = tbl.rows[0]._tr.get_or_add_trPr(); th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trpr.append(th)
            for ri, r in enumerate(rows, 1):
                for j in range(ncol):
                    fill(tbl.rows[ri].cells[j], r[j] if j < len(r) else '')
            doc.add_paragraph().paragraph_format.space_after = Pt(1)
        else:  # paragraph
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            _docx_run_font(p.add_run(b['text']), size=10.5)

    cp = doc.core_properties
    cp.title = title
    cp.subject = f"{meta.get('year', '')} {meta.get('subject', '')} {meta.get('paper_type', '')}"
    cp.author = 'Gaokao Exam Archive'
    cp.keywords = f"高考;{meta.get('subject', '')};{meta.get('year', '')};{meta.get('area', '')};{meta.get('paper_type', '')};文本版"
    cp.comments = '可编辑文本版（DOCX）：与同名 PDF/MD 同源排版，不含整页图片。公式与图表为 OCR/文本提取结果，原卷请核对 source_url。'
    cp.category = '高考真题文本档案'
    cp.language = 'zh-CN'
    doc.save(out_path)


# ----------------------------------------------------------------------------- PDF (selectable text, embedded fonts)
class _NumberedCanvas(rl_canvas.Canvas):
    def __init__(self, *args, **kwargs):
        self._footer_meta = kwargs.pop('footer_meta', {})
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self._draw_footer(total)
            rl_canvas.Canvas.showPage(self)
        rl_canvas.Canvas.save(self)

    def _draw_footer(self, total):
        w, h = A4
        self.saveState()
        self.setStrokeColor(colors.HexColor('#BBBBBB')); self.setLineWidth(0.5)
        self.line(50, 40, w - 50, 40)
        self.setFont('OpenSerif', 8); self.setFillColor(colors.HexColor('#666666'))
        left = self._footer_meta.get('left', 'Gaokao Exam Archive · 文本版')
        self.drawString(50, 29, left[:60])
        self.drawRightString(w - 50, 29, f'第 {self._pageNumber} 页 / 共 {total} 页')
        self.restoreState()


def _pdf_styles():
    return {
        'title': ParagraphStyle('title', fontName='OpenSans', fontSize=16.5, leading=25, alignment=TA_CENTER, wordWrap='CJK', spaceAfter=4, textColor=colors.HexColor('#1A1A1A')),
        'meta': ParagraphStyle('meta', fontName='OpenSerif', fontSize=8.8, leading=14, alignment=TA_CENTER, wordWrap='CJK', spaceAfter=4, textColor=colors.HexColor('#555555')),
        'note': ParagraphStyle('note', fontName='OpenKai', fontSize=9, leading=14.5, alignment=TA_JUSTIFY, wordWrap='CJK', leftIndent=8, rightIndent=8, spaceBefore=2, spaceAfter=6, textColor=colors.HexColor('#555555'), backColor=colors.HexColor('#F5F7FA'), borderPadding=(4, 5, 4, 5)),
        'h2': ParagraphStyle('h2', fontName='OpenSans', fontSize=12.2, leading=19, alignment=TA_LEFT, wordWrap='CJK', spaceBefore=9, spaceAfter=3, keepWithNext=1, textColor=colors.HexColor('#1F3864')),
        'h3': ParagraphStyle('h3', fontName='OpenSans', fontSize=10.8, leading=17, alignment=TA_LEFT, wordWrap='CJK', spaceBefore=6, spaceAfter=2, keepWithNext=1, textColor=colors.HexColor('#222222')),
        'p': ParagraphStyle('p', fontName='OpenSerif', fontSize=10.4, leading=17.4, alignment=TA_JUSTIFY, wordWrap='CJK', spaceBefore=0, spaceAfter=2.6, splitLongWords=1, allowWidows=0, allowOrphans=0),
        'page': ParagraphStyle('page', fontName='OpenSerif', fontSize=8.6, leading=14, alignment=TA_CENTER, wordWrap='CJK', spaceBefore=8, spaceAfter=3, textColor=colors.HexColor('#777777')),
        'bullet': ParagraphStyle('bullet', fontName='OpenSerif', fontSize=10.4, leading=17.2, alignment=TA_JUSTIFY, wordWrap='CJK', leftIndent=12, spaceAfter=2, bulletIndent=2, splitLongWords=1),
        'cell': ParagraphStyle('cell', fontName='OpenSerif', fontSize=8.8, leading=13.2, alignment=TA_CENTER, wordWrap='CJK'),
        'cellh': ParagraphStyle('cellh', fontName='OpenSans', fontSize=8.8, leading=13.2, alignment=TA_CENTER, wordWrap='CJK'),
    }


def _esc(s):
    return xml_escape(clean_text(s), {'"': '&quot;'})


def _pdf_on_page(canv, doc):
    w, h = A4
    meta = getattr(doc, '_gaokao_meta', {})
    canv.saveState()
    canv.setFont('OpenSerif', 8); canv.setFillColor(colors.HexColor('#666666'))
    left = f"{meta.get('year', '')} 年 · {meta.get('subject', '')} · {meta.get('area', '')} · {meta.get('paper_type', '')}"
    canv.drawString(50, h - 30, left[:70])
    canv.drawRightString(w - 50, h - 30, '高考真题档案 · 文本版')
    canv.setStrokeColor(colors.HexColor('#BBBBBB')); canv.setLineWidth(0.5)
    canv.line(50, h - 35, w - 50, h - 35)
    canv.restoreState()


def build_pdf_text(meta, title, note, blocks, out_path):
    ensure_fonts()
    st = _pdf_styles()
    W, H = A4
    lm = rm = 50; tm = 54; bm = 54
    doc = BaseDocTemplate(out_path, pagesize=A4, leftMargin=lm, rightMargin=rm, topMargin=tm, bottomMargin=bm,
                          title=title, author='Gaokao Exam Archive',
                          subject=f"{meta.get('year', '')} {meta.get('subject', '')} {meta.get('area', '')} {meta.get('paper_type', '')} 文本版",
                          creator='Gaokao Exam Archive text pipeline')
    doc._gaokao_meta = meta
    frame = Frame(lm, bm, W - lm - rm, H - tm - bm, id='main', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id='page', frames=[frame], onPage=_pdf_on_page)])
    story = []
    story.append(Paragraph(_esc(title), st['title']))
    mtxt = f"{meta.get('year', '')} 年 · {meta.get('subject', '')} · {meta.get('area', '')} · {meta.get('paper_type', '')} · 原卷 {meta.get('original_pages', meta.get('pages', ''))} 页 · 文本重排版"
    story.append(Paragraph(_esc(mtxt), st['meta']))
    if note:
        story.append(Paragraph(_esc(note), st['note']))
    story.append(Spacer(1, 2))
    flow_w = W - lm - rm
    for b in blocks:
        t = b['type']
        if t == 'page':
            story.append(Spacer(1, 2))
            story.append(HRFlowable(width='100%', thickness=0.4, color=colors.HexColor('#D5DCE5'), spaceBefore=3, spaceAfter=1))
            story.append(Paragraph(f"— 第 {b['num']} 页 —", st['page']))
        elif t == 'h2':
            story.append(Paragraph(_esc(b['text']), st['h2']))
            story.append(HRFlowable(width='100%', thickness=0.7, color=colors.HexColor('#9DB2C8'), spaceBefore=0, spaceAfter=4))
        elif t == 'h3':
            story.append(Paragraph(_esc(b['text']), st['h3']))
        elif t == 'note':
            story.append(Paragraph(_esc(b['text']), st['note']))
        elif t == 'bullet':
            story.append(Paragraph(_esc(b['text']), st['bullet'], bulletText='·'))
        elif t == 'image':
            src = b.get('src', '')
            ipath = src if os.path.isabs(src) else os.path.join(os.path.dirname(out_path), src)
            if os.path.exists(ipath):
                try:
                    with PILImage.open(ipath) as im:
                        wpx, hpx = im.size
                    max_w = flow_w
                    max_h = (H - tm - bm) * 0.92
                    scale = min(1.0, max_w / max(wpx, 1), max_h / max(hpx, 1))
                    story.append(RLImage(ipath, width=wpx * scale, height=hpx * scale))
                    story.append(Spacer(1, 2))
                except Exception:
                    pass
        elif t == 'table':
            hdr = b['header']; rows = b['rows']
            ncol = max([len(hdr)] + [len(r) for r in rows]) if rows else len(hdr)
            if ncol <= 0:
                continue
            data = []
            hdr2 = [str(hdr[j]) if j < len(hdr) else '' for j in range(ncol)]
            data.append([Paragraph(_esc(x), st['cellh']) for x in hdr2])
            for r in rows:
                data.append([Paragraph(_esc(r[j] if j < len(r) else ''), st['cell']) for j in range(ncol)])
            # crude column width by max character count
            maxlens = [max(len(str(hdr2[j])), max([len(str(r[j])) if j < len(r) else 0 for r in rows] or [0])) for j in range(ncol)]
            weights = [max(4, min(28, m)) for m in maxlens]
            tot = sum(weights); widths = [flow_w * w / tot for w in weights]
            tbl = Table(data, colWidths=widths, repeatRows=1)
            tbl.setStyle(TableStyle([
                ('GRID', (0, 0), (-1, -1), 0.45, colors.HexColor('#8C9BAE')),
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#EAF0F6')),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                ('LEFTPADDING', (0, 0), (-1, -1), 3), ('RIGHTPADDING', (0, 0), (-1, -1), 3),
                ('TOPPADDING', (0, 0), (-1, -1), 2.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
            ]))
            story.append(tbl)
            story.append(Spacer(1, 3))
        else:
            txt = clean_text(b['text']).strip()
            if txt:
                story.append(Paragraph(_esc(txt), st['p']))
    if not story:
        story.append(Paragraph('（无正文）', st['p']))
    foot_meta = {'left': f"来源：{meta.get('source_repo', '')} · 文本版"}
    doc.build(story, canvasmaker=lambda *a, **k: _NumberedCanvas(*a, footer_meta=foot_meta, **k))

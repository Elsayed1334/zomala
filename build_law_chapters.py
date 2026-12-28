#!/usr/bin/env python3
"""Render explain/law/chNN.html from explain/law/data/chNN.json.

The JSON under explain/law/data/ is the source of truth for every chapter of the
الأنظمة subject. This script turns it into the chapter body: شجرة الفهم، الهدف،
التعريفات، المفاهيم، طريقة الحساب، التقارير، مقارنة، أمثلة، ملخص، معادلات،
نقاط حفظ، أخطاء شائعة.

Run:  python3 build_law_chapters.py [N ...]      (no args = all chapters found)

It only rewrites the region between `<div class="card chaptercard"` and `</main>`
of an existing chapter page, so the page shell (nav, head, footer, quiz script)
is preserved exactly.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
LAW = os.path.join(ROOT, 'explain', 'law')

H3A = 'margin:16px 0 8px;color:#0e7c7b;font-size:18px'
H3B = 'margin:20px 0 8px;color:#0e7c7b;font-size:18px'
TREE_BOX = ('border:1px solid rgba(14,124,123,.45);border-radius:14px;padding:12px 14px;'
            'background:rgba(14,124,123,.05);margin:0 0 16px')
NODE = ('display:inline-block;background:#0e7c7b;color:#fff;border-radius:9px;'
        'padding:4px 10px;font-weight:700;font-size:15px')
SUBUL = ('list-style:none;margin:6px 14px 0 0;padding-inline-start:12px;'
         'border-inline-start:2px solid rgba(14,124,123,.35)')
LI = 'margin:4px 0;line-height:1.7;font-size:14.5px'
P = 'line-height:2;margin:0 0 10px;font-size:16px'
DEFT = 'font-weight:700;margin:6px 0 4px'
DEFD = 'margin:0 0 12px'
BOX = ('background:rgba(14,124,123,.06);border:1px solid rgba(14,124,123,.22);'
       'border-radius:12px;padding:10px 14px;margin:0 0 10px;line-height:1.95')
CMP = 'margin:0 0 12px;line-height:2;font-size:16px'
SUMB = ('border:2px solid #0e7c7b;border-radius:14px;padding:12px 16px;'
        'background:rgba(14,124,123,.06);margin:0 0 14px')
SUMI = 'line-height:1.95;margin:0 0 6px'
FORMB = ('border:2px dashed #b8860b;border-radius:14px;padding:12px 16px;'
         'background:rgba(184,134,11,.07);margin:0 0 14px')
FORMN = 'font-weight:800;color:#8a6a2f'
FORMEQ = 'font-family:monospace;direction:rtl;font-size:15px;margin:2px 0'
FORMM = 'font-size:14px;opacity:.9;line-height:1.8'
REMB = ('border:2px solid #8a6a2f;border-radius:14px;padding:12px 16px;'
        'background:rgba(138,106,47,.07);margin:0 0 14px')
MISB = ('border:2px solid #c0392b;border-radius:14px;padding:12px 16px;'
        'background:rgba(192,57,43,.06);margin:0 0 14px')

ARABIC_DIGITS = '٠١٢٣٤٥٦٧٨٩'


def ar_num(n):
    return ''.join(ARABIC_DIGITS[int(c)] for c in str(n))


def esc(t):
    return html.escape(str(t), quote=False)


def as_list(v):
    """Normalise any JSON section into a list of items."""
    if v is None:
        return []
    if isinstance(v, list):
        return v
    if isinstance(v, dict):
        return list(v.values())
    return [v]


def item_text(it):
    """Text of a list item that may be a plain string or a {t,d} / {ta,te,a} dict."""
    if isinstance(it, str):
        return esc(it)
    if isinstance(it, dict):
        title = it.get('t') or it.get('ta') or it.get('n') or ''
        body = it.get('d') or it.get('te') or it.get('a') or it.get('x') or ''
        if title and body:
            return '<b>%s:</b> %s' % (esc(title), esc(body))
        return esc(title or body)
    return esc(str(it))


def tree_html(nodes, depth=0):
    if not nodes:
        return ''
    out = ['<ul style="%s">' % SUBUL] if depth else []
    if depth == 0:
        out.append('<div style="%s">' % TREE_BOX)
    for n in nodes:
        if isinstance(n, str):
            label, kids = n, []
        else:
            label, kids = n.get('t', ''), n.get('kids') or []
        out.append('<li style="%s">' % LI)
        out.append('<span style="%s">%s</span>' % (NODE, esc(label)))
        if kids:
            out.append('<ul style="%s">' % SUBUL)
            for k in kids:
                if isinstance(k, str):
                    out.append('<li style="%s">— %s</li>' % (LI, esc(k)))
                else:
                    out.append('<li style="%s"><span style="%s">%s</span>'
                               % (LI, NODE, esc(k.get('t', ''))))
                    if k.get('kids'):
                        out.append('<ul style="%s">' % SUBUL)
                        for g in k['kids']:
                            out.append('<li style="%s">— %s</li>'
                                       % (LI, esc(g if isinstance(g, str) else g.get('t', ''))))
                        out.append('</ul>')
                    out.append('</li>')
            out.append('</ul>')
        out.append('</li>')
    out.append('</ul>')
    if depth == 0:
        out.append('</div>')
    return ''.join(out)


def section(h3_style, title, body):
    if not body:
        return ''
    return '<h3 style="%s">%s</h3>%s' % (h3_style, title, body)


def build(data, n):
    ar = data.get('ar') or data
    parts = []
    parts.append('<div class="card chaptercard" id="t%d">' % n)
    parts.append('<h2 style="font-size:22px;margin:0 0 4px">%d. %s</h2>'
                 % (n, esc(ar.get('title', ''))))
    if ar.get('sub'):
        parts.append('<p class="muted" style="margin:0 0 14px;font-size:14px">%s</p>'
                     % esc(ar['sub']))

    # شجرة الفهم
    if ar.get('tree'):
        parts.append(section(H3A, 'شجرة الفهم', tree_html(ar['tree'])))

    # ١) الهدف
    goal = as_list(ar.get('goal'))
    if goal:
        parts.append(section(H3B, '١) الهدف من الموضوع وأهميته',
                             ''.join('<p style="%s">%s</p>' % (P, item_text(g)) for g in goal)))

    # ٢) التعريفات
    defs = as_list(ar.get('definitions'))
    if defs:
        b = []
        for d in defs:
            if isinstance(d, dict):
                b.append('<div style="%s">%s</div><div style="%s">%s</div>'
                         % (DEFT, esc(d.get('t', '')), DEFD, esc(d.get('d', ''))))
            else:
                b.append('<p style="%s">%s</p>' % (P, esc(d)))
        parts.append(section(H3B, '٢) التعريفات', ''.join(b)))

    # ٣) المفاهيم
    rec = as_list(ar.get('recognition'))
    if rec:
        parts.append(section(H3B, '٣) المفاهيم والأسس النظرية',
                             ''.join('<p style="%s">%s</p>' % (P, item_text(r)) for r in rec)))

    # ٤) طريقة الحساب
    meas = ar.get('measurement')
    if meas:
        b = []
        items = meas.items() if isinstance(meas, dict) else [('', meas)]
        for key, val in items:
            label = {'initial': 'أ) القواعد الأساسية للحساب',
                     'subsequent': 'ب) الحالات والظروف الخاصة'}.get(key, key)
            inner = ''.join('<p style="%s">%s</p>' % ('line-height:1.95;margin:0 0 8px', item_text(v))
                            for v in as_list(val))
            b.append('<div style="%s">%s%s</div>'
                     % (BOX, ('<div style="%s">%s</div>' % (DEFT, esc(label)) if label else ''), inner))
        parts.append(section(H3B, '٤) طريقة الحساب والخطوات العملية', ''.join(b)))

    # ٥) التقارير والتوثيق
    dis = as_list(ar.get('disclosure'))
    if dis:
        parts.append(section(H3B, '٥) التقارير والتوثيق',
                             ''.join('<p style="%s">%s</p>' % (P, item_text(d)) for d in dis)))

    # ٦) مقارنة
    cmp_ = as_list(ar.get('comparison'))
    if cmp_:
        parts.append(section(H3B, '٦) مقارنة مع أنظمة ومداخل أخرى',
                             ''.join('<div style="%s">%s</div>' % (CMP, item_text(c)) for c in cmp_)))

    # ٧) أمثلة
    ex = as_list(ar.get('examples'))
    if ex:
        b = []
        for e in ex:
            if isinstance(e, dict):
                title = e.get('ta') or e.get('t') or ''
                body = e.get('a') or e.get('d') or e.get('te') or ''
                b.append('<div style="%s">%s%s</div>'
                         % (BOX, ('<div style="%s">%s</div>' % (DEFT, esc(title)) if title else ''), esc(body)))
            else:
                b.append('<div style="%s">%s</div>' % (BOX, esc(e)))
        parts.append(section(H3B, '٧) أمثلة عملية وحالات', ''.join(b)))

    # ٨) ملخص
    summ = as_list(ar.get('summary'))
    if summ:
        parts.append(section(H3B, '٨) ملخص الفصل',
                             '<div style="%s">%s</div>'
                             % (SUMB, ''.join('<div style="%s">• %s</div>' % (SUMI, item_text(s)) for s in summ))))

    # ٩) معادلات
    forms = as_list(ar.get('formulas'))
    if forms:
        b = []
        for f in forms:
            if isinstance(f, dict):
                b.append('<div style="%s"><div style="%s">%s</div>'
                         '<div style="%s">%s</div>'
                         '<div style="%s">%s</div></div>'
                         % (FORMB, FORMN, esc(f.get('n', '')), FORMEQ, esc(f.get('eq', '')),
                            FORMM, esc(f.get('m', ''))))
            else:
                b.append('<div style="%s">%s</div>' % (FORMB, esc(f)))
        parts.append(section(H3B, '٩) المعادلات والقوانين', ''.join(b)))

    # ١٠) نقاط حفظ
    rem = as_list(ar.get('remember'))
    if rem:
        parts.append(section(H3B, '١٠) نقاط حفظ سريعة',
                             '<div style="%s">%s</div>'
                             % (REMB, ''.join('<div style="%s">★ %s</div>' % (SUMI, item_text(r)) for r in rem))))

    # ١١) أخطاء شائعة
    mis = as_list(ar.get('mistakes'))
    if mis:
        parts.append(section(H3B, '١١) أخطاء شائعة في الامتحان',
                             '<div style="%s">%s</div>'
                             % (MISB, ''.join('<div style="%s">✗ %s</div>' % (SUMI, item_text(m)) for m in mis))))

    parts.append('</div>')
    # print-only credit line that every chapter page carries inside <main>
    parts.append('<div class="printfoot" style="margin-top:18px;padding-top:10px;'
                 'border-top:1px solid rgba(128,128,128,.35);font-size:13px;opacity:.85">'
                 '<span class="ar">من إعداد شبكة إتقان — المحاسب: السيد إبراهيم</span>'
                 '<span class="en">Prepared by Itqan Network — Accountant: Elsayed Ibrahim</span></div>')
    return ''.join(parts)


def ensure_pdf_link(page, n):
    """Put the chapter's PDF download button in the nav row above the chapter card."""
    link = '../../pdfs/law/ch%02d.pdf' % n
    if link in page:
        return page
    btn = ('<a class="btn" href="%s" download style="margin-inline-start:auto">'
           '⬇️ تحميل PDF</a>' % link)
    # the nav row is the last `card noprint` block before the chapter card
    idx = page.find('<div class="card chaptercard"')
    head = page[:idx]
    row = head.rfind('<div class="card noprint"')
    if row < 0:
        return page
    close = head.find('</div>', row)
    if close < 0:
        return page
    return head[:close] + btn + head[close:] + page[idx:]


def rebuild(n):
    data_path = os.path.join(LAW, 'data', 'ch%02d.json' % n)
    page_path = os.path.join(LAW, 'ch%02d.html' % n)
    if not (os.path.exists(data_path) and os.path.exists(page_path)):
        return None
    data = json.load(open(data_path, encoding='utf-8'))
    page = open(page_path, encoding='utf-8').read()
    start = page.find('<div class="card chaptercard"')
    end = page.find('</main>')
    if start < 0 or end < 0 or end < start:
        raise SystemExit('cannot locate the chapter region in ch%02d.html' % n)
    new = build(data, n)
    out = page[:start] + new + page[end:]
    out = ensure_pdf_link(out, n)
    open(page_path, 'w', encoding='utf-8').write(out)
    return len(out)


def main():
    args = [int(a) for a in sys.argv[1:]] or list(range(1, 11))
    for n in args:
        size = rebuild(n)
        print('ch%02d: %s' % (n, ('%d bytes' % size) if size else 'skipped'))


if __name__ == '__main__':
    main()

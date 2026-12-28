#!/usr/bin/env python3
"""Rewrite the chapter nav row of every explain/<subject>/chNN.html page.

Each chapter gets exactly one row above its content:
  ← شرح المادة   |   ← الفصل السابق   |   الفصل التالي →   |   ⬇️ تحميل PDF   |   الفصل N من M

First chapters get no «السابق» link (there is no ch00), last chapters get no
«التالي», and the PDF button only appears when the file exists. Idempotent:
running it twice produces the same page.

Run:  python3 fix_chapter_nav.py
"""
import glob
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))

SUBJECTS = {
    'aud':   'شرح المراجعة',
    'fin':   'شرح المحاسبة المالية',
    'mgr':   'شرح المحاسبة الإدارية والحكومية',
    'zakat': 'شرح الزكاة والضريبة',
    'law':   'شرح الأنظمة',
    'bus':   'شرح بيئة الأعمال',
}

ROW_OPEN = ('<div class="card noprint" '
            'style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">')
CHIP = '<a class="chip" href="%s">%s</a>'
PDF_BTN = ('<a class="btn" href="../../pdfs/%s/ch%02d.pdf" download '
           'style="margin-inline-start:auto">⬇️ تحميل PDF</a>')
NOTE = '<span class="muted" style="font-size:13px">الفصل %d من %d</span>'


def build_row(subj, n, total):
    parts = [ROW_OPEN,
             CHIP % ('../../explain-%s.html' % subj, '← ' + SUBJECTS[subj])]
    if n > 1:
        parts.append(CHIP % ('ch%02d.html' % (n - 1), '← الفصل السابق'))
    if n < total:
        parts.append(CHIP % ('ch%02d.html' % (n + 1), 'الفصل التالي →'))
    pdf = os.path.join(ROOT, 'pdfs', subj, 'ch%02d.pdf' % n)
    if os.path.exists(pdf):
        parts.append(PDF_BTN % (subj, n))
    parts.append(NOTE % (n, total))
    parts.append('</div>')
    return ''.join(parts)


def fix_page(path, subj, n, total):
    page = open(path, encoding='utf-8').read()
    row = build_row(subj, n, total)
    blocks = [m for m in re.finditer(r'<div class="card noprint"[^>]*>.*?</div>', page, re.S)]
    target = None
    for b in blocks:
        if 'class="chip"' in b.group(0) or 'ch00.html' in b.group(0):
            target = b
            break
    if target is None:
        # no nav row yet: put one immediately before the chapter card
        idx = page.find('<div class="card chaptercard"')
        if idx < 0:
            return False
        page = page[:idx] + row + page[idx:]
    else:
        page = page[:target.start()] + row + page[target.end():]
    open(path, 'w', encoding='utf-8').write(page)
    return True


def main():
    changed = 0
    for subj in SUBJECTS:
        files = sorted(glob.glob(os.path.join(ROOT, 'explain', subj, 'ch*.html')))
        files = [f for f in files if re.match(r'ch\d\d\.html$', os.path.basename(f))]
        total = len(files)
        for f in files:
            n = int(os.path.basename(f)[2:4])
            if fix_page(f, subj, n, total):
                changed += 1
        print('%s: %d chapters' % (subj, total))
    print('pages updated:', changed)


if __name__ == '__main__':
    main()

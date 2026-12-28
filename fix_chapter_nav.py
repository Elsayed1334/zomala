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


def _block_end(page, start):
    """Index just past the </div> that closes the div starting at `start`."""
    depth = 0
    for m in re.finditer(r'<div\b|</div>', page[start:]):
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0:
            return start + m.end()
    return -1


def chapter_title(path):
    s = open(path, encoding='utf-8').read()
    m = re.search(r'<h2[^>]*>(.*?)</h2>', s, re.S)
    if not m:
        return ''
    t = re.sub(r'<[^>]+>', '', m.group(1)).strip()
    return re.sub(r'^\d+\s*[.\-]\s*', '', t)


def rebuild_list(page, subj, titles, total):
    """Rewrite the 'فصول المادة' card from the chapter files that exist."""
    idx = page.find('<b>فصول المادة')
    if idx < 0:
        return page
    start = page.rfind('<div class="card noprint"', 0, idx)
    if start < 0:
        return page
    end = _block_end(page, start)
    if end < 0:
        return page
    old = page[start:end]
    # keep titles of chapters that are still to be written
    soon = {}
    for m in re.finditer(r'<div class="muted"[^>]*>\s*(\d+)\.\s*(.*?)<span[^>]*>—\s*قريبًا', old, re.S):
        soon[int(m.group(1))] = re.sub(r'<[^>]+>', '', m.group(2)).strip()
    parts = ['<div class="card noprint" style="margin-bottom:14px">',
             '<b>فصول المادة (كل فصل في صفحة):</b>']
    built = []
    for n in range(1, total + 1):
        if n in titles:
            parts.append('<a href="ch%02d.html" style="display:block;padding:4px 0">%d. %s</a>'
                         % (n, n, titles[n]))
            built.append(n)
        elif n in soon:
            parts.append('<div class="muted" style="padding:4px 0">%d. %s '
                         '<span style="font-size:12px">— قريبًا</span></div>' % (n, soon[n]))
    parts.append('<script>window.ZCH={built:[%s],total:%d};</script>'
                 % (', '.join(str(b) for b in built), total))
    parts.append('</div>')
    return page[:start] + ''.join(parts) + page[end:]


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


def ensure_overview_links(subj, titles):
    """Make the subject overview page link every chapter of that subject."""
    path = os.path.join(ROOT, 'explain-%s.html' % subj)
    if not os.path.exists(path) or not titles:
        return False
    page = open(path, encoding='utf-8').read()
    missing = [n for n in titles if 'explain/%s/ch%02d.html' % (subj, n) not in page]
    if not missing:
        return False
    rows = ''.join('<a href="explain/%s/ch%02d.html" style="display:block;padding:4px 0">%d. %s</a>'
                   % (subj, n, n, titles[n]) for n in sorted(titles))
    card = ('<div class="card noprint" style="margin:18px 0 6px">'
            '<b>فصول المادة (كل فصل في صفحة):</b>%s</div>' % rows)
    anchor = '<article'
    i = page.find(anchor)
    if i < 0:
        i = page.find('<main>')
        i = page.find('>', i) + 1
    return_page = page[:i] + card + page[i:]
    open(path, 'w', encoding='utf-8').write(return_page)
    return True


def sync_ztopics(counts):
    """Rewrite window.ZTOPICS from the number of chapters that actually exist."""
    pattern = re.compile(r'window\.ZTOPICS=\{[^}]*\};')
    body = 'window.ZTOPICS={' + ','.join('%s:%d' % (k, counts.get(k, 0))
                                         for k in ('fin', 'mgr', 'aud', 'zakat', 'law', 'bus')) + '};'
    changed = 0
    for path in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
        if '/.git/' in path:
            continue
        page = open(path, encoding='utf-8').read()
        if 'window.ZTOPICS=' not in page:
            continue
        new = pattern.sub(body, page)
        if new != page:
            open(path, 'w', encoding='utf-8').write(new)
            changed += 1
    return changed, body


def main():
    changed = 0
    counts = {}
    for subj in SUBJECTS:
        files = sorted(glob.glob(os.path.join(ROOT, 'explain', subj, 'ch*.html')))
        files = [f for f in files if re.match(r'ch\d\d\.html$', os.path.basename(f))]
        total = len(files)
        counts[subj] = total
        titles = {int(os.path.basename(f)[2:4]): chapter_title(f) for f in files}
        outline = total
        for f in files:
            n = int(os.path.basename(f)[2:4])
            if fix_page(f, subj, n, total):
                changed += 1
            page = open(f, encoding='utf-8').read()
            new_page = rebuild_list(page, subj, titles, outline)
            if new_page != page:
                open(f, 'w', encoding='utf-8').write(new_page)
                changed += 1
        if ensure_overview_links(subj, titles):
            print('%s: overview page linked to %d chapters' % (subj, len(titles)))
        print('%s: %d chapters' % (subj, total))
    zpages, zbody = sync_ztopics(counts)
    print('ZTOPICS rewritten on %d pages: %s' % (zpages, zbody))
    print('pages updated:', changed)


if __name__ == '__main__':
    main()

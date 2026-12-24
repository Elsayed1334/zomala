#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يقسّم صفحة شرح مادة (explain-<subj>.html) إلى صفحة مستقلة لكل فصل.
كل صفحة: نفس الهيدر/التنسيق + الفصل وحده + زر طباعة/PDF + سطر الإعداد في الآخر.
usage: python3 explain/split_chapters.py fin
"""
import os, re, sys, html, json

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SUBJ = {
 'fin':'المحاسبة المالية','mgr':'المحاسبة الإدارية والحكومية','aud':'المراجعة',
 'zakat':'الزكاة والضريبة','law':'الأنظمة','bus':'بيئة الأعمال'
}
CREDIT_AR = 'من إعداد شبكة إتقان — المحاسب: السيد إبراهيم'
CREDIT_EN = 'Prepared by Itqan Network — Accountant: Elsayed Ibrahim'

def match_div_end(s, start):
    """يرجع فهرس نهاية عنصر div بدأ عند start."""
    depth = 0
    i = start
    while i < len(s):
        m = re.search(r'<div\b|</div>', s[i:])
        if not m: break
        j = i + m.start()
        if s.startswith('</div>', j):
            depth -= 1
            i = j + 6
            if depth == 0: return i
        else:
            depth += 1
            i = j + 4
    return -1


def chapter_titles(card):
    """يرجع (عربي, إنجليزي) من h2 الفصل."""
    m = re.search(r'<h2[^>]*>(.*?)</h2>', card, re.S)
    raw = m.group(1) if m else ''
    ar = re.search(r'<span class="ar">(.*?)</span>', raw, re.S)
    en = re.search(r'<span class="en">(.*?)</span>', raw, re.S)
    def clean(x):
        return re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', x or '')).strip()
    return clean(ar.group(1) if ar else raw), clean(en.group(1) if en else '')

def split(subj):
    src = os.path.join(ROOT, 'explain-%s.html' % subj)
    h = open(src, encoding='utf-8').read()
    pos = [m.start() for m in re.finditer(r'<div class="card" id="t\d+"', h)]
    if not pos: raise SystemExit('مفيش فصول في ' + src)
    head = h[:pos[0]]
    cards = []
    for i, p in enumerate(pos):
        end = pos[i+1] if i+1 < len(pos) else match_div_end(h, p)
        cards.append(h[p:end])
    suffix = h[end:] if pos else ''
    outdir = os.path.join(HERE, subj)
    os.makedirs(outdir, exist_ok=True)

    # فهرس فصول في الهيدر بدل روابط #tN
    toc_links = ''.join(
        '<a href="%s/ch%02d.html" style="display:block;padding:4px 0">%d. %s</a>' % (
            subj, i+1, i+1, chapter_titles(c)[0][:80])
        for i, c in enumerate(cards))
    # فهرس الصفحة الأم كان روابط داخلية #tN — نستبدله بفهرس الفصول الجديدة
    head = re.sub(r'<div class="card" style="margin-bottom:14px"><b><span class="ar">فهرس', '<div class="card noprint" style="margin-bottom:14px"><b><span class="ar">فهرس', head, count=1)
    head = re.sub(r'<div class="card" style="margin-bottom:14px">(?!<b><span class="ar">فهرس)', '<div class="card noprint" style="margin-bottom:14px">', head, count=1)
    m_toc = re.search(r'<div class="card noprint" style="margin-bottom:14px"><b><span class="ar">فهرس', head)
    if m_toc:
        toc_end = match_div_end(head, m_toc.start())
        head = head[:m_toc.start()] + '<div class="card noprint" style="margin-bottom:14px"><b>فصول المادة (كل فصل في صفحة):</b>' + toc_links + '</div>' + head[toc_end:]
    head = head.replace('href="pdfs/', 'href="../pdfs/').replace('src="pdfs/', 'src="../pdfs/')

    made = []
    for i, c in enumerate(cards):
        num = i + 1
        title, title_en = chapter_titles(c)
        nav = ('<div class="card noprint" style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">'
               '<a class="chip" href="../explain-%s.html">← شرح %s</a>' % (subj, SUBJ.get(subj, subj)))
        if num > 1:
            nav += '<a class="chip" href="ch%02d.html">← الفصل السابق</a>' % (num-1)
        if num < len(cards):
            nav += '<a class="chip" href="ch%02d.html">الفصل التالي →</a>' % (num+1)
        nav += ('<a class="btn" href="../../pdfs/%s/ch%02d.pdf" download style="margin-inline-start:auto">⬇️ تحميل PDF</a>' % (subj, num))
        nav += '<span class="muted" style="font-size:13px">الفصل %d من %d</span></div>' % (num, len(cards))
        credit = ('<div class="printfoot" style="margin-top:18px;padding-top:10px;border-top:1px solid rgba(128,128,128,.35);'
                  'font-size:13px;opacity:.85"><span class="ar">%s</span><span class="en">%s</span></div>' % (CREDIT_AR, CREDIT_EN))
        card = c.rstrip()
        card = card.replace('<div class="card" id="t', '<div class="card chaptercard" id="t', 1)
        # شيل لينك «صفحة الفصل» اللي جوه الفصل نفسه (بيبقى لينك لنفس الصفحة)
        card = re.sub(r'<div style="margin:6px 0 10px"><a class="chip" href="[^"]*ch\d+\.html">📄 صفحة الفصل \+ PDF</a></div>', '', card)
        assert card.endswith('</div>')
        card = card[:-6] + credit + '</div>'
        page = head + nav + card + suffix
        # تصحيح المسارات النسبية: الصفحات بقت جوه explain/<subj>/ فكل رابط للموقع لازم يطلع مستويين
        def fixrel(m):
            u = m.group(2)
            if (not u) or u.startswith(('http', '#', '/', 'mailto:', 'data:', '../')) or re.match(r'ch\d\d\.html$', u) or u.startswith('index.html'):
                return m.group(0)
            return m.group(1) + '../../' + u + m.group(3)
        page = re.sub(r'(href=")([^"]*)(")', fixrel, page)
        page = re.sub(r'(src=")([^"]*)(")', fixrel, page)
        # تثبيت اللغة العربية في صفحة الفصل (الموقع بيبدّل اللغة حسب المتصفح، والـPDF بيتولد إنجليزي)
        force = ('<script>(function(){function f(){document.documentElement.lang=\'ar\';document.documentElement.dir=\'rtl\';}'
                 'f();document.addEventListener("DOMContentLoaded",f);window.addEventListener("load",f);'
                 'setTimeout(f,200);setTimeout(f,900);})();</script>')
        page = page.replace('</body>', force + '</body>', 1)
        page = re.sub(r'<title[^>]*>.*?</title>', '<title>%s — %s | إتقان SOCPA</title>' % (html.escape(title[:90]), SUBJ.get(subj, subj)), page, count=1, flags=re.S)
        page = page.replace('</head>', '<style>@media print{body>*:not(main){display:none!important}main>*:not(.chaptercard){display:none!important}.chaptercard{box-shadow:none;border:none;margin:0}.noprint,.chip,.btn{display:none!important}.printfoot{display:block!important}}</style></head>', 1)
        fn = os.path.join(outdir, 'ch%02d.html' % num)
        open(fn, 'w', encoding='utf-8').write(page)
        made.append({'n': num, 'title': title, 'file': '%s/ch%02d.html' % (subj, num)})
    # صفحة فهرس المادة
    idx = head + '<div class="card"><h2 style="margin:0 0 10px">%s — فصول المادة</h2><p class="muted">كل فصل في صفحة مستقلة، ومعاه تحميل PDF.</p>%s</div>' % (
        SUBJ.get(subj, subj),
        ''.join('<a href="ch%02d.html" style="display:block;padding:8px 0;border-bottom:1px solid rgba(128,128,128,.2)">%d. %s</a>' % (m['n'], m['n'], html.escape(m['title'][:110])) for m in made)) + suffix
    open(os.path.join(outdir, 'index.html'), 'w', encoding='utf-8').write(idx)
    json.dump(made, open(os.path.join(outdir, 'chapters.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('built %d chapter pages in explain/%s' % (len(made), subj))
    return made

if __name__ == '__main__':
    for s in (sys.argv[1:] or ['fin']):
        split(s)

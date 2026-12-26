#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ينشئ صفحات فصول مادة جديدة (هيكل صفحة زي فصول المحاسبة المالية) + فهرس المادة.
usage: python3 explain/mk_subject.py aud
بيقرأ explain/<subj>/chapters.json  [{n,title,sub}]  ويكتب explain/<subj>/chNN.html
وبيعيد بناء كارت الهيدر (فهرس الفصول + السابق/التالي) في كل صفحة.
"""
import json, os, re, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SUBJNAME = {'aud':'المراجعة','mgr':'المحاسبة الإدارية والحكومية','zakat':'الزكاة والضريبة',
            'law':'الأنظمة','bus':'بيئة الأعمال','fin':'المحاسبة المالية'}
SUBJNAME_EN = {'aud':'Auditing','mgr':'Managerial & governmental accounting','zakat':'Zakat & tax',
               'law':'Business law','bus':'Business environment','fin':'Financial accounting'}
INTRO = {
 'law': ('شرح مبسط من تأليفنا لكل موضوعات مادة الأنظمة في زمالة الهيئة، بترتيب الدراسة: الأنظمة ذات العلاقة بالمهنة '
         '(مكافحة غسل الأموال، التحكيم، العمل، التأمينات، مكافحة الإرهاب، مكافحة التستر، التركات والوصية، التبرعات، الوقف)، '
         'ثم نظام مهنة المحاسبة والمراجعة والوضع النظامي للمحاسب القانوني. مع مثال عملي وأسئلة في آخر كل فصل.'),
 'bus': ('شرح مبسط من تأليفنا لكل موضوعات مادة بيئة الأعمال في زمالة الهيئة: تقنية المعلومات، التحليل والمفاهيم الاقتصادية، '
         'الإدارة المالية، وأخلاقيات وسلوكيات المهنة. مع مثال عملي وأسئلة في آخر كل فصل.'),
 'aud': ('شرح مبسط من تأليفنا لكل موضوعات منهج المراجعة في زمالة الهيئة، بترتيب الدراسة: الإطار المهني، '
         'تقييم المخاطر، جمع الدليل، ثم تكوين الرأي والتقرير. مع مثال بالأرقام وأسئلة في آخر كل فصل.'),
}
INTRO_EN = {
 'law': ('Our own simplified coverage of the SOCPA business-law syllabus: the laws relevant to the profession, then the '
         'accountancy profession law and the statutory position of the statutory auditor.'),
 'bus': ('Our own simplified coverage of the SOCPA business-environment syllabus: information technology, economics, '
         'financial management and professional ethics.'),
'aud': ('Our own simplified coverage of the SOCPA auditing syllabus: the professional framework, '
                    'risk assessment, gathering evidence, then forming the opinion and the report.')}

def esc(t): return html.escape(str(t), quote=False)

def card_shell():
    return ('<div class="card chaptercard" id="t%d"><h2 style="font-size:20px;margin:0 0 4px">%d. %s</h2>'
            '<p class="muted" style="margin:0 0 14px;font-size:14px">%s</p></div>')

def build_page(subj, ch, chapters):
    n = ch['n']
    built_n = sorted(c['n'] for c in chapters if os.path.exists(os.path.join(HERE, subj, 'data', 'ch%02d.json' % c['n'])))
    head = ['<main>',
            '<h1><span class="ar">شرح مادة %s — كل الموضوعات الرسمية</span><span class="en">%s — full official-topic coverage</span></h1>'
            % (SUBJNAME[subj], SUBJNAME_EN[subj]),
            '<p class="ar">%s</p>' % esc(INTRO.get(subj, INTRO['aud'])),
            '<p class="en">%s</p>' % esc(INTRO_EN.get(subj, INTRO_EN['aud'])),
            '<div class="card noprint" style="margin-bottom:14px"><b>فصول المادة (كل فصل في صفحة):</b>']
    built = set(c['n'] for c in chapters if os.path.exists(os.path.join(HERE, subj, 'data', 'ch%02d.json' % c['n'])))
    for c in chapters:
        if c['n'] in built:
            head.append('<a href="ch%02d.html" style="display:block;padding:4px 0">%d. %s</a>' % (c['n'], c['n'], esc(c['title'])))
        else:
            head.append('<div class="muted" style="padding:4px 0">%d. %s <span style="font-size:12px">— قريبًا</span></div>' % (c['n'], esc(c['title'])))
    head.append('<script>window.ZCH={built:%s,total:%d};</script>' % (sorted(built), len(chapters)))
    head.append('</div>')
    nav = ['<div class="card noprint" style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">',
           '<a class="chip" href="../../explain-%s.html">← شرح %s</a>' % (subj, SUBJNAME[subj])]
    if n > 1 and (n-1) in built_n:
        nav.append('<a class="chip" href="ch%02d.html">← الفصل السابق</a>' % (n-1))
    if n+1 in built_n:
        nav.append('<a class="chip" href="ch%02d.html">الفصل التالي →</a>' % (n+1))
    nav.append('<a class="btn" href="../../pdfs/%s/ch%02d.pdf" download style="margin-inline-start:auto">⬇️ تحميل PDF</a>' % (subj, n)) if os.path.exists(os.path.join(ROOT, 'pdfs', subj, 'ch%02d.pdf' % n)) else None
    nav.append('<span class="muted" style="font-size:13px">الفصل %d — المادة %d فصلًا (المنشور حتى الآن %d)</span></div>' % (n, len(chapters), len(built_n)))
    return ''.join(head) + ''.join(nav)

def main():
    subj = sys.argv[1]
    chapters = json.load(open(os.path.join(HERE, subj, 'chapters.json'), encoding='utf-8'))
    tpl = open(os.path.join(HERE, 'fin', 'ch01.html'), encoding='utf-8').read()
    mi, cj = tpl.index('<main>'), tpl.index('<div class="card chaptercard"')
    me = tpl.index('</main>')
    tail = tpl[me:]                      # </main> + DQ + footer scripts
    built_n = sorted(c['n'] for c in chapters if os.path.exists(os.path.join(HERE, subj, 'data', 'ch%02d.json' % c['n'])))
    for ch in chapters:
        n = ch['n']
        if n not in built_n: continue
        page = tpl[:mi] + build_page(subj, ch, chapters) + (card_shell() % (n, n, esc(ch['title']), esc(ch.get('sub','')))) + tail
        page = re.sub(r'<title[^>]*>.*?</title>', '<title>%s — شرح مبسط | إتقان SOCPA</title>' % esc(ch['title'][:90]), page, count=1, flags=re.S)
        page = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://zomala.itqan-ifrs.com/explain/%s/ch%02d.html">' % (subj, n), page, count=1)
        page = re.sub(r'<meta name="description" content="[^"]*">',
                      '<meta name="description" content="%s — شرح مبسط لزمالة الهيئة السعودية للمراجعين والمحاسبين">' % esc(ch['title']), page, count=1)
        page = page.replace('<a class="brand" href="index.html">', '<a class="brand" href="../../index.html">')
        open(os.path.join(HERE, subj, 'ch%02d.html' % n), 'w', encoding='utf-8').write(page)
    print('pages:', len(chapters))

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""مولّد صفحات «الشرح المفصل» لموقع إتقان SOCPA.
يقرأ ملفات JSON من explain/data ويطلع صفحات HTML ثنائية اللغة (عربي/إنجليزي).
كل المحتوى أصلي مكتوب للمشروع — لا نسخ من أوراق الهيئة أو مواد محمية.

usage: python3 explain/gen.py            # يبني كل الملفات
       python3 explain/gen.py fin-revenue # يبني ملف واحد
"""
import json, os, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
CANON = 'https://elsayed1334.github.io/zomala/explain/'

SUBJ = [
    ('fin',   'المحاسبة المالية',              'Financial Accounting'),
    ('mgr',   'المحاسبة الإدارية والحكومية',    'Managerial and Governmental Accounting'),
    ('aud',   'المراجعة',                      'Auditing'),
    ('zakat', 'الزكاة والضريبة',               'Zakat and Tax'),
    ('law',   'الأنظمة',                       'Business Laws'),
    ('bus',   'بيئة الأعمال',                  'Business Environment'),
]
SUBJ_D = dict((k, (a, e)) for k, a, e in SUBJ)

def esc(t):
    return html.escape(t, quote=False)

def render_blocks(blocks):
    out = []
    for b in blocks:
        t = b.get('t')
        if t == 'p':
            out.append('<p>%s</p>' % esc(b['x']))
        elif t == 'ul':
            out.append('<ul>%s</ul>' % ''.join('<li>%s</li>' % esc(i) for i in b['x']))
        elif t == 'ol':
            out.append('<ol>%s</ol>' % ''.join('<li>%s</li>' % esc(i) for i in b['x']))
        elif t == 'note':
            out.append('<div class="note">%s</div>' % esc(b['x']))
        elif t == 'tree':
            out.append(render_tree(b['x']))
        elif t == 'table':
            head = ''.join('<th>%s</th>' % esc(h) for h in b['head'])
            rows = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % esc(c) for c in r) for r in b['rows'])
            out.append('<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (head, rows))
        elif t == 'calc':
            out.append('<div class="calc">%s</div>' % ''.join('<div class="cl"><span>%s</span><b>%s</b></div>' % (esc(a), esc(v)) for a, v in b['x']))
        elif t == 'je':
            rows = ''.join('<tr><td>%s</td><td class="dr">%s</td><td class="cr">%s</td></tr>' % (esc(d), esc(a), esc(c)) for d, a, c in b['x'])
            out.append('<div class="tw"><table class="je"><thead><tr><th></th><th>Dr</th><th>Cr</th></tr></thead><tbody>%s</tbody></table></div>' % rows)
        else:
            raise SystemExit('unknown block: %r' % t)
    return '\n'.join(out)

def render_tree(nodes):
    lis = []
    for n in nodes:
        kids = render_tree(n['c']) if n.get('c') else ''
        lis.append('<li><span class="tn">%s</span>%s</li>' % (esc(n['t']), kids))
    return '<ul class="tree">%s</ul>' % ''.join(lis)

SECTIONS = [
    ('idea',     'الفكرة من الأساس',        'The idea from first principles'),
    ('tree',     'شجرة المفاهيم',            'Concept map'),
    ('steps',    'المعالجة خطوة بخطوة',      'Working through it, step by step'),
    ('examples', 'أمثلة محلولة بالأرقام',    'Worked examples with numbers'),
    ('mistakes', 'أخطاء الامتحان المتكررة',  'Exam mistakes that repeat'),
]

def _norm(key, blocks):
    """قسم الشجرة قد يُكتب كعقدة واحدة أو كبلوك tree — نوحّد الشكل"""
    if key == 'tree' and blocks and blocks[0].get('t') != 'tree':
        return [{'t': 'tree', 'x': blocks}]
    return blocks

def section_html(key, d):
    ar_blocks = _norm(key, d['ar'].get(key, []))
    en_blocks = _norm(key, d['en'].get(key, []))
    if not ar_blocks and not en_blocks:
        return ''
    i = [s[0] for s in SECTIONS].index(key)
    return """
<section class="sec" id="%(key)s">
  <h2><span class="ar">%(art)s</span><span class="en">%(ent)s</span></h2>
  <div class="ar">%(arb)s</div>
  <div class="en">%(enb)s</div>
</section>""" % dict(key=key, art=SECTIONS[i][1], ent=SECTIONS[i][2],
                     arb=render_blocks(ar_blocks), enb=render_blocks(en_blocks))

LANGJS = """<script>
document.getElementById('pb').onclick=function(){window.print();};
(function(){var K='socpa_explain_lang';
function set(l){document.documentElement.lang=l;document.documentElement.dir=(l==='ar'?'rtl':'ltr');
 var b=document.getElementById('lg');if(b)b.textContent=(l==='ar'?'English':'العربية');
 var t=document.querySelector('title');if(t&&t.dataset&&t.dataset[l])t.textContent=t.dataset[l];
 try{localStorage.setItem(K,l);}catch(e){}}
document.getElementById('lg').onclick=function(){set(document.documentElement.lang==='ar'?'en':'ar');};
var s='ar';try{s=localStorage.getItem(K)||'ar';}catch(e){}set(s);})();
</script>"""

def page(d):
    chips = ''.join('<a class="chip" href="#%s"><span class="ar">%s</span><span class="en">%s</span></a>' % (k, a, e) for k, a, e in SECTIONS)
    body = ''.join(section_html(k, d) for k, _, _ in SECTIONS)
    sar, sen = SUBJ_D[d['subj']]
    return """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title data-ar="%(ar_full)s — شرح مفصل | إتقان SOCPA" data-en="%(en_full)s — Deep explanation | Itqan SOCPA">%(ar_full)s — شرح مفصل | إتقان SOCPA</title>
<meta name="description" content="%(ar_desc)s">
<link rel="canonical" href="%(canon)s%(slug)s.html">
<link rel="stylesheet" href="explain.css">
</head><body>
<header class="top"><div class="nav">
 <a class="brand" href="index.html"><span class="ico">🎓</span><span class="ar">إتقان SOCPA</span><span class="en">Itqan SOCPA</span></a>
 <span class="sp"></span>
 <a class="l" href="index.html"><span class="ar">كل الشروح</span><span class="en">All deep dives</span></a>
 <a class="l" href="../index.html"><span class="ar">الموقع</span><span class="en">Site</span></a>
 <button class="lang" id="lg">English</button>
 <button class="lang pb" id="pb" type="button"><span class="ar">تحميل PDF</span><span class="en">Save as PDF</span></button>
</div></header>
<main>
 <div class="crumb"><span class="ar">شرح مفصل</span><span class="en">Deep dive</span> · <span class="ar">%(sar)s</span><span class="en">%(sen)s</span></div>
 <h1><span class="ar">%(ar_title)s</span><span class="en">%(en_title)s</span></h1>
 <p class="sub"><b>%(id)s</b> — <span class="ar">%(ar_sub)s</span><span class="en">%(en_sub)s</span></p>
 <p class="pdfhint"><span class="ar">للطباعة أو الحفظ PDF: اضغط «تحميل PDF» واختار «حفظ كـ PDF» — التنسيق مضبوط على ورق A4 بدون قوائم وأزرار.</span><span class="en">To print or save as PDF: press "Save as PDF" and choose "Save as PDF" — the layout is set for A4 with no menus or buttons.</span></p>
 <nav class="chips">%(chips)s</nav>
 %(body)s
 <div class="cta"><span class="ar">عايز تختبر نفسك في الموضوع ده؟ افتح أسئلة %(sar)s وابدأ.</span><span class="en">Want to test yourself on this topic? Open the %(sen)s questions and start.</span> <a class="btn" href="../quiz.html?s=%(subj)s"><span class="ar">اختبر نفسك</span><span class="en">Take the quiz</span></a></div>
<div class="printfoot"><span class="ar">من إعداد شبكة إتقان — المحاسب: السيد إبراهيم</span><span class="en">Prepared by Itqan Network — Accountant: Elsayed Ibrahim</span></div>
 <p class="fine"><span class="ar">محتوى أصلي مكتوب لـ إتقان SOCPA — مش منقول من أوراق اختبارات الهيئة ولا من كتب أو مواد محمية. المرجع النهائي دائمًا الموقع الرسمي socpa.org.sa ودليل الاختبارات المهنية.</span><span class="en">Original content written for Itqan SOCPA — not copied from SOCPA exam papers or any copyrighted book or study material. The official socpa.org.sa site and the Professional Examinations Guide are always the final reference.</span></p>
</main>
<footer><div class="in"><span class="ar">إتقان SOCPA — مجاني دائمًا. زمالتك أقرب.</span><span class="en">Itqan SOCPA — free, always.</span></div></footer>
%(js)s
</body></html>
""" % dict(ar_full=d['ar_full'], en_full=d['en_full'], ar_desc=d['ar_desc'], slug=d['slug'], canon=CANON,
           id=d['id'], subj=d['subj'], sar=sar, sen=sen,
           ar_title=d['ar_title'], en_title=d['en_title'], ar_sub=d['ar_sub'], en_sub=d['en_sub'],
           chips=chips, body=body, js=LANGJS)

def all_page(items):
    parts = []
    for n, d in enumerate(items):
        body = ''.join(section_html(k, d) for k, _, _ in SECTIONS)
        parts.append('<section class="std%s"><h1><b>%s</b> — <span class="ar">%s</span><span class="en">%s</span></h1>%s</section>' % (
            '' if n == 0 else ' brk', d['id'], d['ar_title'], d['en_title'], body))
    return """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>كل الشروح المفصلة — ملف واحد | إتقان SOCPA</title>
<link rel="stylesheet" href="explain.css"></head><body class="allpage">
<header class="top"><div class="nav"><a class="brand" href="index.html"><span class="ico">🎓</span><span class="ar">إتقان SOCPA</span><span class="en">Itqan SOCPA</span></a><span class="sp"></span><a class="l" href="index.html"><span class="ar">كل الشروح</span><span class="en">All deep dives</span></a><button class="lang" id="lg">English</button><button class="lang pb" id="pb" type="button"><span class="ar">تحميل PDF</span><span class="en">Save as PDF</span></button></div></header>
<main>
 <p class="pdfhint"><span class="ar">ده ملف واحد فيه كل الشروح (%d موضوع). اضغط «تحميل PDF» واختار «حفظ كـ PDF» — كل موضوع يبدأ في صفحة جديدة على ورق A4.</span><span class="en">One file with every deep dive (%d topics). Press "Save as PDF" and choose "Save as PDF" — each topic starts on a new A4 page.</span></p>
 %s
<div class="printfoot"><span class="ar">من إعداد شبكة إتقان — المحاسب: السيد إبراهيم</span><span class="en">Prepared by Itqan Network — Accountant: Elsayed Ibrahim</span></div>
</main>
<footer><div class="in"><span class="ar">إتقان SOCPA — مجاني دائمًا. زمالتك أقرب.</span><span class="en">Itqan SOCPA — free, always.</span></div></footer>
<script>document.getElementById('pb').onclick=function(){window.print();};(function(){var K='socpa_explain_lang';function set(l){document.documentElement.lang=l;document.documentElement.dir=(l==='ar'?'rtl':'ltr');var b=document.getElementById('lg');if(b)b.textContent=(l==='ar'?'English':'العربية');try{localStorage.setItem(K,l);}catch(e){}}document.getElementById('lg').onclick=function(){set(document.documentElement.lang==='ar'?'en':'ar');};var s='ar';try{s=localStorage.getItem(K)||'ar';}catch(e){}set(s);})();</script>
</body></html>""" % (len(items), len(items), ''.join(parts))

def index_page(items):
    bys = {}
    for i in items:
        bys.setdefault(i['subj'], []).append(i)
    blocks = []
    for key, ar, en in SUBJ:
        lst = bys.get(key, [])
        if not lst:
            continue
        cards = ''.join("""<a class="card" href="%(slug)s.html"><b>%(id)s</b><span class="ar">%(ar)s</span><span class="en">%(en)s</span><em class="ar">%(arn)d أقسام</em><em class="en">%(enn)d sections</em></a>""" % dict(
            slug=i['slug'], id=i['id'], ar=i['ar_title'], en=i['en_title'],
            arn=sum(1 for k, _, _ in SECTIONS if i['ar'].get(k)), enn=sum(1 for k, _, _ in SECTIONS if i['en'].get(k))) for i in lst)
        blocks.append('<h2 class="sh"><span class="ar">%s</span><span class="en">%s</span></h2><div class="grid">%s</div>' % (ar, en, cards))
    return """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title data-ar="الشرح المفصل لمواد الزمالة | إتقان SOCPA" data-en="Deep dives on the fellowship subjects | Itqan SOCPA">الشرح المفصل لمواد الزمالة | إتقان SOCPA</title>
<meta name="description" content="شرح مفصل لكل موضوع من مواضيع زمالة الهيئة السعودية للمراجعين والمحاسبين: الفكرة من الأساس، شجرة مفاهيم، خطوة بخطوة، أمثلة بالأرقام، وأخطاء الامتحان — مع تحميل PDF.">
<link rel="canonical" href="%(canon)sindex.html">
<link rel="stylesheet" href="explain.css"></head><body>
<header class="top"><div class="nav"><a class="brand" href="index.html"><span class="ico">🎓</span><span class="ar">إتقان SOCPA</span><span class="en">Itqan SOCPA</span></a><span class="sp"></span><a class="l" href="../index.html"><span class="ar">الموقع</span><span class="en">Site</span></a><button class="lang" id="lg">English</button></div></header>
<main>
 <h1><span class="ar">الشرح المفصل لمواد الزمالة</span><span class="en">Deep dives on the fellowship subjects</span></h1>
 <p class="sub"><span class="ar">لكل موضوع: الفكرة من الأساس، شجرة مفاهيم، المعالجة خطوة بخطوة، أمثلة محلولة بالأرقام، وأخطاء الامتحان المتكررة — بترتيب المواد الست.</span><span class="en">For every topic: the idea from first principles, a concept map, step-by-step treatment, worked examples with numbers, and the exam mistakes that repeat — grouped by the six subjects.</span></p>
 <p class="pdfall"><a class="btnpdf" href="all.html"><span class="ar">تحميل كل الشروح في ملف PDF واحد (%(n)d موضوع)</span><span class="en">Download every deep dive as one PDF (%(n)d topics)</span></a></p>
 %(blocks)s
</main>
<footer><div class="in"><span class="ar">إتقان SOCPA — مجاني دائمًا. زمالتك أقرب.</span><span class="en">Itqan SOCPA — free, always.</span></div></footer>
%(js)s
</body></html>""" % dict(canon=CANON, n=len(items), blocks=''.join(blocks), js=LANGJS)

def validate_all():
    bad = []
    for f in sorted(os.listdir(DATA)):
        if not f.endswith('.json'):
            continue
        try:
            d = json.load(open(os.path.join(DATA, f), encoding='utf-8'))
            for k in ('slug', 'id', 'subj', 'ar_title', 'en_title', 'ar_sub', 'en_sub', 'ar_full', 'en_full', 'ar_desc', 'ar', 'en'):
                if k not in d:
                    bad.append('%s: missing %s' % (f, k))
            if d.get('subj') not in SUBJ_D:
                bad.append('%s: bad subj %r' % (f, d.get('subj')))
        except Exception as e:
            bad.append('%s: %s' % (f, e))
    if bad:
        raise SystemExit('JSON غير سليم — التوليد اتوقف:\n' + '\n'.join(bad))

def main():
    want = sys.argv[1:] or None
    validate_all()
    items = []
    for f in sorted(os.listdir(DATA)):
        if not f.endswith('.json'):
            continue
        if want and f[:-5] not in want:
            continue
        d = json.load(open(os.path.join(DATA, f), encoding='utf-8'))
        out = os.path.join(HERE, d['slug'] + '.html')
        open(out, 'w', encoding='utf-8').write(page(d))
        items.append(d)
        print('built', out)
    if not want:
        order = dict((k, n) for n, (k, _, _) in enumerate(SUBJ))
        items.sort(key=lambda i: (order[i['subj']], i['slug']))
        open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(index_page(items))
        open(os.path.join(HERE, 'all.html'), 'w', encoding='utf-8').write(all_page(items))
        print('built index.html + all.html with', len(items), 'topics')

if __name__ == '__main__':
    main()

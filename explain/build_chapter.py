#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني صفحة فصل من محتوى JSON بالهيكل الجديد (فكرة ببساطة / تفاصيل / مثال / حفظ وأخطاء / أسئلة).
بيستخدم هيكل الصفحة المولّد من split_chapters.py (نفس الهيدر والتنسيق واللغة العربية).
usage: python3 explain/build_chapter.py fin 03
"""
import json, os, re, sys, html, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def match_div_end(s, start):
    depth = 0; i = start
    while i < len(s):
        m = re.search(r'<div\b|</div>', s[i:])
        if not m: break
        j = i + m.start()
        if s.startswith('</div>', j):
            depth -= 1; i = j + 6
            if depth == 0: return i
        else:
            depth += 1; i = j + 4
    return -1

def esc(t): return html.escape(str(t), quote=False)

def build_card(d, num):
    ar = d['ar']
    out = ['<div class="card chaptercard" id="t%d">' % num]
    out.append('<h2 style="font-size:20px;margin:0 0 4px">%d. %s</h2>' % (num, esc(ar['title'])))
    if ar.get('sub'):
        out.append('<p class="muted" style="margin:0 0 14px;font-size:14px">%s</p>' % esc(ar['sub']))
    # 1
    out.append('<h3 style="margin:16px 0 8px;color:#0e7c7b">١) الفكرة ببساطة</h3>')
    for p in ar['idea']:
        out.append('<p style="line-height:1.9;margin:0 0 10px">%s</p>' % esc(p))
    # 2
    out.append('<h3 style="margin:18px 0 8px;color:#0e7c7b">٢) التفاصيل بند بند</h3>')
    for it in ar['details']:
        out.append('<div style="margin:0 0 12px"><b>%s</b><div style="line-height:1.85;margin-top:4px">%s</div></div>' % (esc(it['h']), esc(it['p'])))
    # 3
    out.append('<h3 style="margin:18px 0 8px;color:#0e7c7b">٣) مثال عملي بالأرقام</h3>')
    out.append('<div style="background:rgba(14,124,123,.07);border:1px solid rgba(14,124,123,.25);border-radius:12px;padding:12px 14px">')
    for line in ar['example']:
        out.append('<div style="line-height:1.9;margin:0 0 6px">%s</div>' % esc(line))
    out.append('</div>')
    # 4
    out.append('<h3 style="margin:18px 0 8px;color:#0e7c7b">٤) نقاط مهمة للحفظ وأخطاء شائعة</h3>')
    out.append('<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">')
    out.append('<div><b>نقاط للحفظ</b><ul style="margin:8px 0 0;padding-inline-start:18px;line-height:1.85">%s</ul></div>' %
               ''.join('<li>%s</li>' % esc(x) for x in ar['remember']))
    out.append('<div><b>أخطاء شائعة</b><ul style="margin:8px 0 0;padding-inline-start:18px;line-height:1.85">%s</ul></div>' %
               ''.join('<li>%s</li>' % esc(x) for x in ar['mistakes']))
    out.append('</div>')
    # 5
    out.append('<h3 style="margin:20px 0 8px;color:#0e7c7b">٥) أسئلة سريعة في آخر الفصل</h3>')
    for i, q in enumerate(ar['quiz'], 1):
        out.append('<details style="margin:0 0 8px;background:rgba(0,0,0,.03);border-radius:10px;padding:10px 12px">'
                   '<summary style="cursor:pointer;font-weight:700">س%d: %s</summary>'
                   '<div style="margin-top:8px;line-height:1.85">%s</div></details>' % (i, esc(q['q']), esc(q['a'])))
    out.append('<div class="printfoot" style="margin-top:18px;padding-top:10px;border-top:1px solid rgba(128,128,128,.35);font-size:13px;opacity:.85">'
               '<span class="ar">من إعداد شبكة إتقان — المحاسب: السيد إبراهيم</span>'
               '<span class="en">Prepared by Itqan Network — Accountant: Elsayed Ibrahim</span></div>')
    out.append('</div>')
    return ''.join(out)

def main():
    subj, num = sys.argv[1], int(sys.argv[2])
    page_path = os.path.join(HERE, subj, 'ch%02d.html' % num)
    data_path = os.path.join(HERE, subj, 'data', 'ch%02d.json' % num)
    page = open(page_path, encoding='utf-8').read()
    d = json.load(open(data_path, encoding='utf-8'))
    start = page.index('<div class="card chaptercard"')
    end = match_div_end(page, start)
    new = page[:start] + build_card(d, num) + page[end:]
    title = d['ar']['title']
    new = re.sub(r'<title[^>]*>.*?</title>', '<title>%s — شرح مبسط | إتقان SOCPA</title>' % html.escape(title[:90]), new, count=1, flags=re.S)
    open(page_path, 'w', encoding='utf-8').write(new)
    # PDF
    pdf = os.path.join(ROOT, 'pdfs', subj, 'ch%02d.pdf' % num)
    os.makedirs(os.path.dirname(pdf), exist_ok=True)
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-sandbox', '--no-pdf-header-footer',
                    '--print-to-pdf=' + pdf, 'file://' + page_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print('built', page_path, 'and', pdf)

if __name__ == '__main__':
    main()

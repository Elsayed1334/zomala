#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني PDF مجمّع لمادة: غلاف + فهرس بأرقام الصفحات + كل الفصول المنشورة.
usage: python3 explain/build_book.py fin
"""
import json, os, re, sys, subprocess, datetime, html

HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
NAME={'fin':'المحاسبة المالية','aud':'المراجعة','zakat':'الزكاة والضريبة','law':'الأنظمة','bus':'بيئة الأعمال','mgr':'المحاسبة الإدارية والحكومية'}
def esc(t): return html.escape(str(t),quote=False)

def chapter_card(page):
    s=page.index('<div class="card chaptercard"')
    depth=0; i=s
    while i<len(page):
        m=re.search(r'<div\b|</div>',page[i:])
        if not m: break
        j=i+m.start()
        if page.startswith('</div>',j):
            depth-=1; i=j+6
            if depth==0: return page[s:i]
        else:
            depth+=1; i=j+4
    return page[s:]

def build_html(subj, chapters, pages_map, out):
    today=datetime.date.today().strftime('%Y-%m-%d')
    h=['<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>',
       '@page{size:A4;margin:18mm 16mm}body{font-family:"Segoe UI",Tahoma,Arial,sans-serif;color:#16211f;line-height:1.9}',
       '.cover{height:250mm;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;page-break-after:always}',
       '.cover h1{font-size:34px;margin:0 0 10px}.cover .sub{font-size:18px;color:#0e7c7b;margin:0 0 26px}',
       '.cover .meta{font-size:15px;color:#444}.toc{page-break-after:always}.toc h2{color:#0e7c7b}',
       '.toc ol{padding-inline-start:20px;column-count:2;column-gap:26px}.toc li{margin:3px 0;font-size:14px;line-height:1.7;break-inside:avoid}.toc .pg{float:left;color:#0e7c7b;font-weight:700}',
       '.chaptercard{page-break-before:always;border:0;box-shadow:none;padding:0}',
       'h2{font-size:22px;color:#0e7c7b}h3{color:#0e7c7b;font-size:18px}table{width:100%;border-collapse:collapse}',
       '.printfoot{display:none}','</style></head><body>']
    h.append('<div class="cover"><h1>%s</h1><div class="sub">شرح مبسط لكل الموضوعات الرسمية — زمالة الهيئة السعودية للمراجعين والمحاسبين</div>'
             '<div class="meta">عدد الفصول: %d<br>تاريخ الإصدار: %s<br><br>من إعداد شبكة إتقان — المحاسب: السيد إبراهيم</div></div>'%(NAME[subj],len(chapters),today))
    h.append('<div class="toc"><h2>الفهرس</h2><ol>')
    for c in chapters:
        pg=pages_map.get(str(c['n']),'—')
        h.append('<li>%s <span class="pg">%s</span></li>'%(esc(c['title']),pg))
    h.append('</ol></div>')
    for c in chapters:
        page=open(os.path.join(HERE,subj,'ch%02d.html'%c['n']),encoding='utf-8').read()
        card=chapter_card(page)
        mark='<div style="font-size:1px;line-height:1px;color:#fff">CHMARK%02d</div>'%c['n']
        if card.startswith('<div'):
            i=card.find('>')+1; card=card[:i]+mark+card[i:]
        else:
            card=mark+card
        h.append(card)
    h.append('</body></html>')
    open(out,'w',encoding='utf-8').write(''.join(h))

def page_of_titles(pdf, chapters):
    n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout).group(1))
    texts=[]
    for i in range(1,n+1):
        t=subprocess.run(['pdftotext','-f',str(i),'-l',str(i),pdf,'-'],capture_output=True,text=True).stdout
        texts.append(re.sub(r'\s+',' ',t))
    m={}
    for c in chapters:
        mark='CHMARK%02d'%c['n']
        for i,t in enumerate(texts,1):
            if mark in t: m[str(c['n'])]=i; break
    return m,n

def main():
    subj=sys.argv[1]
    chapters=json.load(open(os.path.join(HERE,subj,'chapters.json'),encoding='utf-8'))
    built=[c for c in chapters if os.path.exists(os.path.join(HERE,subj,'data','ch%02d.json'%c['n']))]
    tmp='/tmp/book_%s.html'%subj
    build_html(subj,built,{},tmp)
    pdf=os.path.join(ROOT,'pdfs','%s-explain.pdf'%subj)
    os.makedirs(os.path.dirname(pdf),exist_ok=True)
    subprocess.run(['google-chrome','--headless','--disable-gpu','--no-sandbox','--no-pdf-header-footer','--print-to-pdf='+pdf,'file://'+tmp],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=240)
    m,n=page_of_titles(pdf,built)
    build_html(subj,built,m,tmp)
    subprocess.run(['google-chrome','--headless','--disable-gpu','--no-sandbox','--no-pdf-header-footer','--print-to-pdf='+pdf,'file://'+tmp],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=240)
    m2,n2=page_of_titles(pdf,built)
    print('chapters',len(built),'pages',n2,'toc_map',m2)
    json.dump(m2,open(os.path.join(HERE,subj,'book-pages.json'),'w'),indent=1)
    print('pdf',pdf,os.path.getsize(pdf),'bytes')
if __name__=='__main__': main()

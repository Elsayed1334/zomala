#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني فصلًا بالهيكل السبعة الثابت: الهدف/التعريفات/الاعتراف/القياس/الإفصاح/المقارنة/أمثلة وقيود.
usage: python3 explain/build_deep.py fin 01
"""
import json, os, re, sys, html, subprocess

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)

def match_div_end(s, start):
    depth=0; i=start
    while i < len(s):
        m=re.search(r'<div\b|</div>', s[i:])
        if not m: break
        j=i+m.start()
        if s.startswith('</div>', j):
            depth-=1; i=j+6
            if depth==0: return i
        else:
            depth+=1; i=j+4
    return -1

def esc(t): return html.escape(str(t), quote=False)
H3='<h3 style="margin:20px 0 8px;color:#0e7c7b;font-size:18px">%s</h3>'
P='<p style="line-height:2;margin:0 0 10px;font-size:16px">%s</p>'

def _tree_kids(kids):
    out=['<ul style="list-style:none;margin:6px 14px 0 0;padding-inline-start:12px;border-inline-start:2px solid rgba(14,124,123,.35)">']
    for k in kids:
        if isinstance(k, dict):
            label=k.get('t') or k.get('title') or ''
            out.append('<li style="margin:4px 0;line-height:1.7;font-size:14.5px"><b>— %s</b></li>'%esc(label))
            if k.get('kids'):
                out.append(_tree_kids(k['kids']))
        else:
            out.append('<li style="margin:4px 0;line-height:1.7;font-size:14.5px">— %s</li>'%esc(k))
    out.append('</ul>')
    return ''.join(out)

def _para(x, style=''):
    if isinstance(x, dict):
        t=x.get('t') or x.get('ta') or x.get('title') or ''
        d=x.get('d') or x.get('a') or x.get('e') or x.get('body') or ''
        return ('<div style="margin:0 0 12px;line-height:2;font-size:16px%s"><b style="color:#0e7c7b">%s:</b> %s</div>'%(style,esc(t),esc(d)))
    return '<p style="line-height:2;margin:0 0 10px;font-size:16px%s">%s</p>'%(style,esc(x))

def build_card(d, num):
    a=d['ar']; o=['<div class="card chaptercard" id="t%d">'%num]
    o.append('<h2 style="font-size:22px;margin:0 0 4px">%d. %s</h2>'%(num, esc(a['title'])))
    if a.get('sub'): o.append('<p class="muted" style="margin:0 0 14px;font-size:14px">%s</p>'%esc(a['sub']))
    if a.get('tree'):
        o.append('<h3 style="margin:16px 0 8px;color:#0e7c7b;font-size:18px">شجرة الفهم</h3>')
        o.append('<div style="border:1px solid rgba(14,124,123,.45);border-radius:14px;padding:12px 14px;background:rgba(14,124,123,.05);margin:0 0 16px">')
        for node in a['tree']:
            o.append('<div style="margin:0 0 8px"><span style="display:inline-block;background:#0e7c7b;color:#fff;border-radius:9px;padding:4px 10px;font-weight:700;font-size:15px">%s</span>'%esc(node['t']))
            if node.get('kids'):
                o.append(_tree_kids(node['kids']))
            o.append('</div>')
        o.append('</div>')
    o.append(H3%'١) الهدف من الموضوع وأهميته')
    for p in a.get('goal',[]): o.append(P%esc(p))
    o.append(H3%'٢) التعريفات')
    for it in a.get('definitions',[]):
        o.append('<div style="margin:0 0 12px"><b style="color:#0e7c7b">%s:</b> <span style="line-height:1.95">%s</span></div>'%(esc(it['t']),esc(it['d'])))
    o.append(H3%'٣) المفاهيم والأسس النظرية')
    for p in a.get('recognition',[]): o.append(P%esc(p))
    o.append(H3%'٤) طريقة الحساب والخطوات العملية')
    m=a.get('measurement',{})
    if m.get('initial'):
        o.append('<div style="font-weight:700;margin:6px 0 4px">أ) القواعد الأساسية للحساب</div>')
        for p in m['initial']: o.append(P%esc(p))
    if m.get('subsequent'):
        o.append('<div style="font-weight:700;margin:10px 0 4px">ب) الحالات والظروف الخاصة</div>')
        for p in m['subsequent']: o.append(P%esc(p))
    o.append(H3%'٥) التقارير والتوثيق')
    for p in a.get('disclosure',[]): o.append(P%esc(p))
    o.append(H3%'٦) مقارنة مع أنظمة ومداخل أخرى')
    for p in a.get('comparison',[]): o.append(_para(p))
    o.append(H3%'٧) أمثلة عملية وحالات')
    for p in a.get('examples',[]): o.append('<div style="background:rgba(14,124,123,.06);border:1px solid rgba(14,124,123,.22);border-radius:12px;padding:10px 14px;margin:0 0 10px;line-height:1.95">%s</div>'%(_para(p).replace('<p style="line-height:2;margin:0 0 10px;font-size:16px">','').replace('</p>','')))
    for e in a.get('entries',[]):
        o.append('<div style="margin:10px 0 4px;font-weight:700">نموذج: %s</div>'%esc(e['t']))
        o.append('<table style="width:100%;border-collapse:collapse;font-size:15px;margin:0 0 12px">')
        for ln in e['lines']:
            o.append('<tr><td style="padding:6px 8px;border-bottom:1px solid rgba(128,128,128,.25)">%s</td>'
                     '<td style="padding:6px 8px;border-bottom:1px solid rgba(128,128,128,.25);text-align:left;white-space:nowrap">%s</td></tr>'%(esc(ln[0]),esc(ln[1])))
        o.append('</table>')
    if a.get('summary'):
        o.append('<h3 style="margin:22px 0 8px;color:#0e7c7b;font-size:18px">٨) ملخص الفصل</h3>')
        o.append('<div style="border:2px solid #0e7c7b;border-radius:14px;padding:12px 16px;background:rgba(14,124,123,.06);margin:0 0 14px">')
        for ln in a['summary']:
            o.append('<div style="line-height:1.95;margin:0 0 6px">• %s</div>'%esc(ln))
        o.append('</div>')
    if a.get('formulas'):
        o.append('<h3 style="margin:22px 0 8px;color:#0e7c7b;font-size:18px">٩) المعادلات والقوانين</h3>')
        o.append('<div style="border:2px dashed #b8860b;border-radius:14px;padding:12px 16px;background:rgba(184,134,11,.07);margin:0 0 14px">')
        for f in a['formulas']:
            o.append('<div style="margin:0 0 10px"><div style="font-weight:800;color:#8a6a2f">%s</div>'
                     '<div style="font-family:monospace;direction:rtl;font-size:15px;margin:2px 0">%s</div>'
                     '<div style="font-size:14px;opacity:.9;line-height:1.8">%s</div></div>'%(esc(f['n']),esc(f['eq']),esc(f.get('m',''))))
        o.append('</div>')
    if a.get('remember'):
        o.append('<h3 style="margin:22px 0 8px;color:#0e7c7b;font-size:18px">١٠) نقاط حفظ سريعة</h3>')
        o.append('<div style="border:2px solid #8a6a2f;border-radius:14px;padding:12px 16px;background:rgba(138,106,47,.07);margin:0 0 14px">')
        for ln in a['remember']:
            o.append('<div style="line-height:1.95;margin:0 0 6px">★ %s</div>'%esc(ln))
        o.append('</div>')
    if a.get('mistakes'):
        o.append('<h3 style="margin:22px 0 8px;color:#0e7c7b;font-size:18px">١١) أخطاء شائعة في الامتحان</h3>')
        o.append('<div style="border:2px solid #c0392b;border-radius:14px;padding:12px 16px;background:rgba(192,57,43,.06);margin:0 0 14px">')
        for ln in a['mistakes']:
            o.append('<div style="line-height:1.95;margin:0 0 6px">✗ %s</div>'%esc(ln))
        o.append('</div>')
    o.append('<div class="printfoot" style="margin-top:18px;padding-top:10px;border-top:1px solid rgba(128,128,128,.35);font-size:13px;opacity:.85">'
             '<span class="ar">من إعداد شبكة إتقان — المحاسب: السيد إبراهيم</span>'
             '<span class="en">Prepared by Itqan Network — Accountant: Elsayed Ibrahim</span></div>')
    o.append('</div>')
    return ''.join(o)

def main():
    subj, num = sys.argv[1], int(sys.argv[2])
    page_path=os.path.join(HERE,subj,'ch%02d.html'%num)
    data_path=os.path.join(HERE,subj,'data','ch%02d.json'%num)
    page=open(page_path,encoding='utf-8').read(); d=json.load(open(data_path,encoding='utf-8'))
    start=page.index('<div class="card chaptercard"'); end=match_div_end(page,start)
    new=page[:start]+build_card(d,num)+page[end:]
    new=re.sub(r'<title[^>]*>.*?</title>','<title>%s — شرح مبسط | إتقان SOCPA</title>'%html.escape(d['ar']['title'][:90]),new,count=1,flags=re.S)
    open(page_path,'w',encoding='utf-8').write(new)
    pdf=os.path.join(ROOT,'pdfs',subj,'ch%02d.pdf'%num); os.makedirs(os.path.dirname(pdf),exist_ok=True)
    subprocess.run(['google-chrome','--headless','--disable-gpu','--no-sandbox','--no-pdf-header-footer',
                    '--print-to-pdf='+pdf,'file://'+page_path],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=120)
    print('built',page_path,'and',pdf)

if __name__=='__main__': main()

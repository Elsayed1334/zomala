#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني صفحة مقارنة أفقية لكل فصول مادة: الاعتراف / القياس / الإفصاح.
usage: python3 explain/build_compare.py fin
يقرأ explain/<subj>/compare.json : [{n,title,rec,mea,dis}]
"""
import json, os, sys, html
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
NAME={'fin':'المحاسبة المالية','aud':'المراجعة','zakat':'الزكاة والضريبة','law':'الأنظمة','bus':'بيئة الأعمال','mgr':'المحاسبة الإدارية'}
def esc(t): return html.escape(str(t),quote=False)
def main():
    subj=sys.argv[1]
    rows=json.load(open(os.path.join(HERE,subj,'compare.json'),encoding='utf-8'))
    tpl=open(os.path.join(HERE,'fin','ch01.html'),encoding='utf-8').read()
    head=tpl[:tpl.index('<main>')]
    tail=tpl[tpl.index('</main>'):]
    body=['<main>',
      '<h1><span class="ar">مقارنة فصول %s — الاعتراف والقياس والإفصاح</span><span class="en">%s — recognition / measurement / disclosure at a glance</span></h1>'%(NAME[subj],NAME[subj]),
      '<p class="ar">صفحة واحدة تجمع كل الفصول على نفس المحاور للمراجعة السريعة قبل الامتحان. كل خلية ملخص مركز، والتفصيل الكامل في صفحة الفصل.</p>',
      '<div class="card noprint" style="margin-bottom:12px;display:flex;gap:8px;flex-wrap:wrap"><a class="chip" href="../../explain-%s.html">← شرح %s</a><a class="chip" href="ch01.html">الفصل الأول</a></div>'%(subj,NAME[subj]),
      '<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:14px;min-width:680px">',
      '<thead><tr style="background:#0e7c7b;color:#fff"><th style="padding:10px;text-align:right;position:sticky;top:0">الفصل</th>'
      '<th style="padding:10px;text-align:right">الاعتراف</th><th style="padding:10px;text-align:right">القياس</th><th style="padding:10px;text-align:right">الإفصاح</th></tr></thead><tbody>']
    for r in rows:
        done = bool(r.get('rec') or r.get('mea') or r.get('dis'))
        body.append('<tr style="border-bottom:1px solid rgba(128,128,128,.25);%s">'%('' if done else 'opacity:.5'))
        if done:
            body.append('<td style="padding:9px;font-weight:700"><a href="ch%02d.html" style="color:#0e7c7b;text-decoration:none">%d. %s</a></td>'%(r['n'],r['n'],esc(r['title'])))
        else:
            body.append('<td style="padding:9px;font-weight:700">%d. %s <span style="font-size:12px">(قريبًا)</span></td>'%(r['n'],esc(r['title'])))
        for k in ('rec','mea','dis'):
            body.append('<td style="padding:9px;line-height:1.8;vertical-align:top">%s</td>'%esc(r.get(k,'—')))
        body.append('</tr>')
    body.append('</tbody></table></div>')
    body.append('<p class="muted" style="margin-top:14px;font-size:13px">من إعداد شبكة إتقان — المحاسب: السيد إبراهيم</p>')
    body.append('</main>')
    page=head+''.join(body)+tail
    page=page.replace('<link rel="canonical" href="https://zomala.itqan-ifrs.com/explain-fin.html">','<link rel="canonical" href="https://zomala.itqan-ifrs.com/explain/%s/compare.html">'%subj)
    out=os.path.join(HERE,subj,'compare.html'); open(out,'w',encoding='utf-8').write(page)
    print('built',out,len(rows),'rows')
if __name__=='__main__': main()

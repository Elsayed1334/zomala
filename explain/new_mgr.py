# -*- coding: utf-8 -*-
"""ينشئ صفحة فصل محاسبة إدارية وحكومية جديد من قالب ch11 ثم يبنيها. usage: python3 explain/new_mgr.py 12"""
import json,os,re,sys,subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
n=int(sys.argv[1])
ch=json.load(open(os.path.join(HERE,'mgr','chapters.json'),encoding='utf-8'))
titles={c['n']:c['title'] for c in ch}; subs={c['n']:c.get('sub','') for c in ch}
tpl=open(os.path.join(HERE,'mgr','ch11.html'),encoding='utf-8').read()
page=tpl
# nav chips
page=re.sub(r'<a class="chip" href="ch\d+\.html">← الفصل السابق</a>',
            '<a class="chip" href="ch%02d.html">← الفصل السابق</a>'%(n-1), page, count=1)
page=re.sub(r'<a class="chip" href="ch\d+\.html">الفصل التالي →</a>',
            '<a class="chip" href="ch%02d.html">الفصل التالي →</a>'%(n+1), page, count=1)
page=re.sub(r'الفصل \d+ — المادة 27 فصلًا \(المنشور حتى الآن \d+\)',
            'الفصل %d — المادة 27 فصلًا (المنشور حتى الآن %d)'%(n,n), page)
# chapter list
items=[]
for i in range(1,28):
    if i<=n:
        items.append('<a href="ch%02d.html" style="display:block;padding:4px 0">%d. %s</a>'%(i,i,titles.get(i,'')))
    else:
        items.append('<div class="muted" style="padding:4px 0">%d. %s <span style="font-size:12px">— قريبًا</span></div>'%(i,titles.get(i,'')))
newlist='<b>فصول المادة (كل فصل في صفحة):</b>'+''.join(items)+'<script>window.ZCH={built:[%s],total:27};</script>'%(','.join(str(i) for i in range(1,n+1)))
page=re.sub(r'<b>فصول المادة \(كل فصل في صفحة\):</b>.*?<script>window\.ZCH=\{[^}]*\};</script>', newlist, page, count=1, flags=re.S)
page=re.sub(r'<link rel="canonical" href="[^"]*">','<link rel="canonical" href="https://zomala.itqan-ifrs.com/explain/mgr/ch%02d.html">'%n,page,count=1)
open(os.path.join(HERE,'mgr','ch%02d.html'%n),'w',encoding='utf-8').write(page)
print('created page ch%02d.html'%n)

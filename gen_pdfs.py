# -*- coding: utf-8 -*-
import os,subprocess,re
from shared import OUT
from explain import EX
os.makedirs('pdfs',exist_ok=True)
CSS='''<style>
@page{size:A4;margin:16mm 14mm}
body{font-family:"Noto Sans Arabic",sans-serif;direction:rtl;color:#1b2b3a;line-height:1.75;font-size:11.5pt}
.hdr{display:flex;align-items:center;gap:10px;border-bottom:3px solid #0b3b5b;padding-bottom:8px;margin-bottom:14px}
.hdr .logo{width:44px;height:44px;background:#0b3b5b;color:#fff;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:22px}
.hdr h1{margin:0;font-size:19pt;color:#0b3b5b}
.hdr small{color:#14b8a6;font-weight:700}
h2{background:#0b3b5b;color:#fff;padding:5px 12px;border-radius:8px;font-size:12.5pt;margin:16px 0 6px}
h2 .w{color:#f6b73c;font-size:10pt}
h3{color:#0b3b5b;font-size:11.5pt;margin:12px 0 4px}
ul{margin:4px 0;padding-inline-start:20px}
li{margin:2px 0;font-size:10.5pt}
.note{background:#fff3cd;border-radius:8px;padding:8px 12px;font-size:9.5pt;margin-top:14px}
.ft{margin-top:16px;border-top:2px solid #0b3b5b;padding-top:6px;font-size:9pt;color:#5b7186;display:flex;justify-content:space-between}
table{width:100%;border-collapse:collapse;font-size:10.5pt;margin:6px 0}
td,th{border:1px solid #0b3b5b33;padding:4px 8px}th{background:#eaf3fa;color:#0b3b5b}
</style>'''
for sid,(ar,en,topics) in OUT.items():
    rows=''.join('<tr><td>'+t[0]+'</td><td style="text-align:center;font-weight:700;color:#0e7c7b">'+t[2]+'</td></tr>' for t in topics)
    secs=''
    if sid=='fin':
        from deep_fin_p1 import P1
        from deep_fin_p2 import P2
        from deep_fin_p3 import P3
        from deep_fin_x1 import X1
        from deep_fin_x2 import X2
        from deep_fin_x3 import X3
        from deep_fin_p4 import P4,X4
        DT=P1+P2+P3+P4; DX=X1+X2+X3+X4
        for i,dt in enumerate(DT):
            secs+='<h2>'+str(i+1)+'. '+dt['t'][0]+'</h2>'
            secs+='<ul>'+''.join('<li>'+k+'</li>' for k in dt['k'])+'</ul>'
            secs+='<p style="font-size:10pt;background:#fff8e6;border-radius:6px;padding:6px 10px">'+DX[i]['ex']+'</p>'
        secs='<h2>دليل المراجعة الشامل — 35 موضوعًا بأهم النقاط وأمثلة تطبيقية</h2>'+secs
    elif sid=='mgr':
        from deep_mgr_p1 import P1 as M1
        from deep_mgr_p2 import P2 as M2
        from deep_mgr_p3 import P3 as M3
        from deep_mgr_x import X as MX
        DT=M1+M2+M3
        for i,dt in enumerate(DT):
            secs+='<h2>'+str(i+1)+'. '+dt['t'][0]+'</h2>'
            secs+='<ul>'+''.join('<li>'+k+'</li>' for k in dt['k'])+'</ul>'
            secs+='<p style="font-size:10pt;background:#fff8e6;border-radius:6px;padding:6px 10px">'+MX[i]['ex']+'</p>'
        secs='<h2>دليل المراجعة الشامل — 27 موضوعًا بأهم النقاط وأمثلة تطبيقية</h2>'+secs
    else:
     for i,t in enumerate(topics):
        body=re.sub(r'<[^>]+>','',EX[sid][i][0]).strip()
        paras=''.join('<p style="font-size:10.5pt;margin:4px 0">'+p+'</p>' for p in body.split('\n') if p.strip())
        secs+='<h2>'+t[0]+' <span class="w">'+t[2]+'</span></h2>'+paras+'<h3>الموضوعات الفرعية في المنهج الرسمي:</h3><ul>'+''.join('<li>'+x[0]+'</li>' for x in t[3])+'</ul>'
    html='''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'''+CSS+'''</head><body>
<div class="hdr"><div class="logo">🎓</div><div><h1>ملخص مادة '''+ar+'''</h1><small>زمالة الهيئة السعودية للمراجعين والمحاسبين — SOCPA Fellowship</small></div></div>
<h2>الموضوعات الرئيسية وأوزانها في الامتحان</h2><table><tr><th>الموضوع الرئيسي</th><th>الوزن التقريبي</th></tr>'''+rows+'''</table>'''+secs+'''
<div class="note">📌 هذا الملخص من تأليف موقع «إتقان SOCPA» مبني على المنهج الرسمي المعلن من الهيئة (ملف «موضوعات اختبار الزمالة»)، وهو للمراجعة السريعة ولا يغني عن كتب الهيئة المعتمدة والموقع الرسمي socpa.org.sa.</div>
<div class="ft"><span>elsayed1334.github.io/zomala</span><span>ملخص مادة '''+ar+''' — 2026</span></div></body></html>'''
    open('/tmp/pdf-'+sid+'.html','w',encoding='utf-8').write(html)
    subprocess.run(['google-chrome','--headless','--disable-gpu','--no-sandbox','--no-pdf-header-footer','--print-to-pdf=pdfs/'+sid+'-summary.pdf','/tmp/pdf-'+sid+'.html'],check=True,capture_output=True)
    print(sid, os.path.getsize('pdfs/'+sid+'-summary.pdf'))

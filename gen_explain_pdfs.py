# -*- coding: utf-8 -*-
import os,subprocess
os.makedirs('pdfs',exist_ok=True)
CSS=open('/tmp/pdcss.txt',encoding='utf-8').read()
JOBS=[('fin','المحاسبة المالية','Financial Accounting'),('mgr','المحاسبة الإدارية والحكومية','Managerial and Governmental Accounting')]
for sid,ar,en in JOBS:
    if sid=='fin':
        from deep_fin_p1 import P1
        from deep_fin_p2 import P2
        from deep_fin_p3 import P3
        from deep_fin_x1 import X1
        from deep_fin_x2 import X2
        from deep_fin_x3 import X3
        from deep_fin_p4 import P4,X4
        DT=P1+P2+P3+P4; DX=X1+X2+X3+X4
    else:
        from deep_mgr_p1 import P1
        from deep_mgr_p2 import P2
        from deep_mgr_p3 import P3
        from deep_mgr_x import X as MX
        DT=P1+P2+P3; DX=MX
    secs=''
    for i,dt in enumerate(DT):
        secs+='<h2>'+str(i+1)+'. '+dt['t'][0]+'</h2>'
        for p in dt['p']: secs+='<p style="font-size:11pt;margin:5px 0">'+p+'</p>'
        secs+='<p style="font-size:10.5pt;margin:5px 0;color:#33475b">'+DX[i]['x']+'</p>'
        secs+='<p style="font-size:10pt;background:#fff8e6;border-radius:6px;padding:6px 10px">'+DX[i]['ex']+'</p>'
        secs+='<h3>أهم النقاط:</h3><ul>'+''.join('<li>'+k+'</li>' for k in dt['k'])+'</ul>'
    html='''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'''+CSS+'''</head><body>
<div class="hdr"><div class="logo">🎓</div><div><h1>الشرح الكامل — مادة '''+ar+'''</h1><small>زمالة الهيئة السعودية للمراجعين والمحاسبين — SOCPA Fellowship</small></div></div>'''+secs+'''
<div class="note">📌 هذا الشرح من تأليف موقع «إتقان SOCPA» مبني على المنهج الرسمي المعلن من الهيئة، ولا يغني عن كتب الهيئة المعتمدة والموقع الرسمي socpa.org.sa.</div>
<div class="ft"><span>elsayed1334.github.io/zomala</span><span>الشرح الكامل — مادة '''+ar+''' — 2026</span></div></body></html>'''
    open('/tmp/explain-'+sid+'.html','w',encoding='utf-8').write(html)
    subprocess.run(['google-chrome','--headless','--disable-gpu','--no-sandbox','--no-pdf-header-footer','--print-to-pdf=pdfs/'+sid+'-explain.pdf','/tmp/explain-'+sid+'.html'],check=True,capture_output=True)
    print(sid, os.path.getsize('pdfs/'+sid+'-explain.pdf'))

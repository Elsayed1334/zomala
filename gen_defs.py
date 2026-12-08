# -*- coding: utf-8 -*-
import subprocess,os
from shared import HEAD,FOOT,OUT
from defs_data import DEFS,FORMS
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
secs=''
for sid,(ar,en,_t) in OUT.items():
    drows=''.join('<tr><td style="font-weight:700;color:#0b3b5b;white-space:nowrap">%s</td><td>%s</td></tr>'%(esc(t),esc(d)) for t,d in DEFS[sid])
    frows=''.join('<tr><td style="font-weight:700;color:#0b3b5b">%s</td><td style="direction:rtl;text-align:center;font-weight:700">%s</td><td style="font-size:13px;color:#5b7186">%s</td></tr>'%(esc(n),esc(f),esc(note)) for n,f,note in FORMS[sid])
    secs+='''<div class="card" id="%s" style="margin-bottom:16px"><h2><span class="ar">%s</span><span class="en">%s</span></h2>
<h3><span class="ar">📖 أهم التعريفات</span><span class="en">Key definitions</span></h3>
<table><tbody>%s</tbody></table>
<h3 style="margin-top:12px"><span class="ar">🧮 المعادلات</span><span class="en">Formulas</span></h3>
<table><thead><tr><th><span class="ar">المعادلة</span><span class="en">Formula</span></th><th><span class="ar">الصيغة</span><span class="en">Expression</span></th><th><span class="ar">ملاحظة</span><span class="en">Note</span></th></tr></thead><tbody>%s</tbody></table></div>'''%(sid,ar,en,drows,frows)
body=('<main><h1><span class="ar">التعريفات والمعادلات</span><span class="en">Definitions and formulas</span></h1>'
'<p class="ar">أهم التعريفات والمعادلات لكل مادة من مواد الزمالة الست — للمراجعة السريعة قبل الامتحان. حمّل نسخة PDF للطباعة من الأزرار تحت.</p>'
'<p class="en">Key definitions and formulas for all six fellowship subjects, for quick revision. Printable PDF versions below.</p>'
'<p><a class="btn2" href="pdfs/definitions.pdf" download><span class="ar">⬇️ تحميل التعريفات PDF</span><span class="en">⬇️ Definitions PDF</span></a> '
'<a class="btn2" href="pdfs/formulas.pdf" download><span class="ar">⬇️ تحميل المعادلات PDF</span><span class="en">⬇️ Formulas PDF</span></a></p>'
'<div class="card" style="margin-bottom:14px"><input id="dq" placeholder="ابحث في التعريفات والمعادلات…" onkeyup="var v=this.value.trim();document.querySelectorAll(\'tr\').forEach(function(r){if(r.parentElement.tagName===\'THEAD\')return;r.style.display=!v||r.innerText.indexOf(v)>=0?\'\':\'none\'})" style="width:100%;padding:10px 14px;border:1px solid #0b3b5b33;border-radius:10px;font:inherit"></div>'
'@@SECS@@</main>').replace('@@SECS@@',secs)
open('defs.html','w',encoding='utf-8').write(HEAD('defs.html','التعريفات والمعادلات | إتقان SOCPA','Definitions and formulas | Itqan SOCPA','أهم التعريفات والمعادلات لكل مواد زمالة الهيئة الست مع نسخ PDF للطباعة','Key definitions and formulas for all six SOCPA subjects with printable PDFs')+body+FOOT)
print('defs.html done')
# PDFs
CSS=open('/tmp/pdf-css.txt',encoding='utf-8').read() if os.path.exists('/tmp/pdf-css.txt') else None
if CSS is None:
    import re
    g=open('gen_pdfs.py',encoding='utf-8').read()
    CSS=re.search(r"CSS='''(.+?)'''",g,re.S).group(1)
def pdf(fname,title,subtitle,inner):
    html='<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>'+CSS+'</style></head><body><div class="hdr"><div class="logo">🎓</div><div><h1>'+title+'</h1><small>'+subtitle+'</small></div></div>'+inner+'<div class="note">📌 من تأليف موقع «إتقان SOCPA» على المنهج الرسمي المعلن — للمراجعة ولا يغني عن كتب الهيئة المعتمدة وموقعها socpa.org.sa.</div><div class="ft"><span>elsayed1334.github.io/zomala</span><span>'+title+' — 2026</span></div></body></html>'
    open('/tmp/'+fname+'.html','w',encoding='utf-8').write(html)
    subprocess.run(['google-chrome','--headless','--disable-gpu','--no-sandbox','--no-pdf-header-footer','--print-to-pdf=pdfs/'+fname+'.pdf','/tmp/'+fname+'.html'],check=True,capture_output=True)
    print(fname,os.path.getsize('pdfs/'+fname+'.pdf'))
d_in=''
f_in=''
for sid,(ar,en,_t) in OUT.items():
    d_in+='<h2>'+ar+'</h2><table><tr><th>المصطلح</th><th>التعريف</th></tr>'+''.join('<tr><td style="font-weight:700;white-space:nowrap">%s</td><td>%s</td></tr>'%(t,d) for t,d in DEFS[sid])+'</table>'
    f_in+='<h2>'+ar+'</h2><table><tr><th>المعادلة</th><th>الصيغة</th><th>ملاحظة</th></tr>'+''.join('<tr><td style="font-weight:700">%s</td><td style="font-weight:700">%s</td><td>%s</td></tr>'%(n,f,note) for n,f,note in FORMS[sid])+'</table>'
pdf('definitions','تعريفات مواد الزمالة الست','زمالة الهيئة السعودية للمراجعين والمحاسبين — SOCPA Fellowship',d_in)
pdf('formulas','معادلات مواد الزمالة الست','زمالة الهيئة السعودية للمراجعين والمحاسبين — SOCPA Fellowship',f_in)

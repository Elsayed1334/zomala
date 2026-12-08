# -*- coding: utf-8 -*-
import sys,json; sys.path.insert(0,'/downloads/zomala')
sys.path.insert(0,'/tmp')
from shared import HEAD,FOOT
from outline import OUT
from deep_mgr_p1 import P1
from deep_mgr_p2 import P2
from deep_mgr_p3 import P3
from deep_mgr_x import X
TOPICS=P1+P2+P3
assert len(X)==27
assert len(TOPICS)==27, len(TOPICS)
sid,ar,en='mgr','المحاسبة الإدارية والحكومية','Managerial and Governmental Accounting'
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
toc=''.join('<a href="#t%d" style="display:block;padding:4px 0">%d. %s</a>'%(i+1,i+1,esc(t['t'][0])) for i,t in enumerate(TOPICS))
cards=''
alldata=[]
for i,t in enumerate(TOPICS):
    tid='t%d'%(i+1)
    paras=''.join('<p class="ar">%s</p>'%esc(p) for p in t['p'])
    xi=X[i]
    paras+='<p class="ar">%s</p>'%esc(xi['x'])
    paras+='<div class="ar" style="background:#fff8e6;border:1px solid #f6b73c55;border-radius:10px;padding:10px 14px;margin:8px 0;font-size:14.5px">%s</div>'%xi['ex']
    pts=''.join('<li>%s</li>'%esc(k) for k in t['k'])
    qs=''
    for j,q in enumerate(t['q']):
        qid='%s-q%d'%(tid,j)
        opts=''.join('<button class="dopt" data-q="%s" data-i="%d" style="display:block;width:100%%;text-align:start;margin:6px 0;padding:10px 12px;border:1px solid #0b3b5b33;border-radius:10px;background:#fff;cursor:pointer;font:inherit">%s</button>'%(qid,k,esc(o[0])) for k,o in enumerate(q['o']))
        qs+='<div class="dq" id="%s" data-c="%d" style="border-top:1px dashed #0b3b5b22;padding-top:8px;margin-top:8px"><p style="font-weight:700">❓ %s</p>%s<p class="dexp" style="display:none;background:#e8f6f3;border-radius:8px;padding:8px 10px;font-size:14px"></p></div>'%(qid,q['c'],esc(q['a']),opts)
        alldata.append({'id':qid,'c':q['c'],'x':q['x'][0],'ok':esc(q['o'][q['c']][0])})
    cards+='<div class="card" id="%s" style="margin-bottom:16px"><h2 style="font-size:19px">%d. <span class="ar">%s</span><span class="en">%s</span></h2>%s<div style="background:#f4f8fb;border-radius:10px;padding:10px 14px;margin:8px 0"><b>📌 أهم النقاط:</b><ul style="margin:6px 0 0">%s</ul></div><h4 style="margin:10px 0 4px">✍️ اختبر نفسك في هذا الموضوع:</h4>%s</div>'%(tid,i+1,esc(t['t'][0]),esc(t['t'][1]),paras,pts,qs)
DLBTN='<a class="btn w" href="mgr-practice.html" style="font-size:14px">🧮 <span class="ar">تطبيقات محلولة بالأرقام (تكاليف المراحل، التعادل، الانحرافات، الحكومي)</span><span class="en">Worked numeric examples</span></a> <a class="btn w" href="pdfs/mgr-explain.pdf" download style="font-size:14px">⬇️ <span class="ar">تحميل الشرح كاملًا PDF</span><span class="en">Download the full explainer PDF</span></a>'
body=('<main><h1><span class="ar">شرح مادة %s — كل الموضوعات الرسمية</span><span class="en">%s — full official-topic coverage</span></h1>'
'<p class="ar">شرح مبسط من تأليفنا لكل موضوعات المنهج الرسمي للمادة (٢٧ موضوعًا في ٤ أبواب) مع أهم النقاط وسؤالين تفاعليين لكل موضوع. المرجع النهائي دائمًا كتب الهيئة المعتمدة.</p>'
'<p class="en">Our own simplified coverage of every official syllabus topic (27 topics in 4 parts) with key points and two interactive questions per topic. Official SOCPA books remain the final reference.</p>'
'<div style="margin:6px 0 12px">'+DLBTN+'</div><div class="card" style="margin-bottom:14px"><b><span class="ar">فهرس الموضوعات:</span><span class="en">Topic index:</span></b>%s</div>%s</main>'
'<script>window.DQ=%s;'
'document.querySelectorAll(".dopt").forEach(function(b){b.onclick=function(){var q=document.getElementById(b.dataset.q);if(q.dataset.done)return;q.dataset.done=1;var d=window.DQ.find(function(x){return x.id===b.dataset.q});var ok=+b.dataset.i===d.c;b.style.background=ok?"#e8f6f3":"#fdecea";b.style.borderColor=ok?"#0e7c7b":"#c0392b";q.querySelectorAll(".dopt").forEach(function(x){if(+x.dataset.i===d.c)x.style.borderColor="#0e7c7b"});var e=q.querySelector(".dexp");e.style.display="block";e.innerHTML=(ok?"✅ صح! ":"❌ الصحيح: "+d.ok+" — ")+d.x}});</script>')%(ar,en,toc,cards,json.dumps(alldata,ensure_ascii=False))
open('explain-mgr.html','w',encoding='utf-8').write(HEAD('explain-mgr.html','شرح المحاسبة الإدارية والحكومية — كل الموضوعات | إتقان SOCPA','Managerial & Governmental Accounting full coverage | Itqan SOCPA','شرح مبسط لكل موضوعات المحاسبة الإدارية والحكومية في زمالة الهيئة: 27 موضوعًا بأهم النقاط وأسئلة تفاعلية','Simplified coverage of all 27 SOCPA managerial and governmental accounting topics with key points and interactive questions')+body+FOOT)
# deep question bank for quiz/mock pools
sizes=[(c[0],len(c[3])) for c in OUT['mgr'][2]]
def chap(i):
    acc=0
    for t,n in sizes:
        if i<acc+n: return t
        acc+=n
    return sizes[-1][0]
qs=[]
for ti,t in enumerate(TOPICS):
    for q in t['q']:
        q=dict(q); q['ch']=chap(ti); qs.append(q)
from bank3 import DEEPBANK as _OLD
_OLD['mgr']=qs
open('bank3.py','w',encoding='utf-8').write('# -*- coding: utf-8 -*-\n# deep per-topic questions (fin by gen_deep_fin.py, mgr by gen_deep_mgr.py)\nDEEPBANK='+repr(_OLD)+'\n')
print('explain-mgr.html + bank3.py done,',len(qs),'questions, total bank:',sum(len(v) for v in _OLD.values()))

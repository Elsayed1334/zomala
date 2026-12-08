# -*- coding: utf-8 -*-
# يولد essays.html — أسئلة مقالية بإجابات نموذجية (fin/zakat/aud/mgr فقط: مواد الورقة المقالية)
import sys, json
sys.path.insert(0,'/downloads/zomala')
from shared import HEAD, FOOT
from essays_data import ESSAYS_A
from essays_data2 import ESSAYS_B

ESSAYS = dict(ESSAYS_A); ESSAYS.update(ESSAYS_B)
SUBJ_META = {
 "fin":("المحاسبة المالية","Financial Accounting","4 أسئلة مقالية في الورقة الثانية"),
 "aud":("المراجعة","Auditing","4 أسئلة مقالية في الورقة الثانية"),
 "zakat":("الزكاة والضريبة","Zakat and Tax","3 أسئلة مقالية في الورقة"),
 "mgr":("المحاسبة الإدارية والحكومية","Managerial Accounting","سؤالان مقاليان في الورقة"),
}
data = json.dumps(ESSAYS, ensure_ascii=False)

CSS = """
<style>
.subtabs{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 20px}
.subtabs button{border:1.5px solid var(--bd,#d5dbe3);background:var(--card,#fff);color:var(--tx,#123);border-radius:999px;padding:8px 16px;font-size:14px;cursor:pointer;font-family:inherit}
.subtabs button.on{background:#0e7c7b;color:#fff;border-color:#0e7c7b}
.ecard{background:var(--card,#fff);border:1px solid var(--bd,#d5dbe3);border-radius:14px;padding:16px 18px;margin:0 0 16px}
.ecard .eq{font-weight:700;font-size:16px;line-height:1.9;margin:0 0 10px}
.ecard .enum{display:inline-block;background:#0e7c7b;color:#fff;border-radius:8px;padding:1px 10px;font-size:13px;margin-left:8px}
.ecard textarea{width:100%;min-height:110px;border:1.5px solid var(--bd,#d5dbe3);border-radius:10px;padding:10px;font-family:inherit;font-size:14px;line-height:1.8;resize:vertical;box-sizing:border-box;background:var(--bg,#fff);color:var(--tx,#123)}
.ecard .ebtns{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}
.ecard .ebtns button{border:0;border-radius:10px;padding:9px 16px;font-size:14px;cursor:pointer;font-family:inherit}
.eshow{background:#0e7c7b;color:#fff}
.eans{display:none;margin-top:12px;border-top:1.5px dashed var(--bd,#d5dbe3);padding-top:12px}
.eans.open{display:block}
.eans .amodel{background:var(--soft,#f0f7f6);border-radius:10px;padding:12px 14px;font-size:14.5px;line-height:2;white-space:pre-wrap}
.eans h4{margin:12px 0 6px;font-size:14px;color:#0e7c7b}
.eans ul{margin:0;padding-inline-start:20px;font-size:14px;line-height:1.9}
.eans .badge{display:inline-block;background:#d4a017;color:#fff;border-radius:8px;padding:1px 10px;font-size:12.5px;margin-bottom:6px}
html[data-theme=dark]{--card:#13293a;--bd:#2a4257;--tx:#e4edf5;--soft:#16262b}
html[data-theme=dark] .ecard .amodel{background:#16262b}
</style>
"""

JS = """
<script>
var ESSAYS = """ + data + """;
var META = """ + json.dumps({k:[v[0],v[1],v[2]] for k,v in SUBJ_META.items()}, ensure_ascii=False) + """;
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function cur(){return localStorage.getItem('zomala-lang')==='en'?'en':'ar'}
function render(k){
  var L=cur(), m=META[k], qs=ESSAYS[k], h='';
  h+='<div class="subtabs">'+Object.keys(META).map(function(x){
    return '<button class="'+(x===k?'on':'')+'" onclick="render(\\''+x+'\\')">'+(L==='en'?META[x][1]:META[x][0])+'</button>';
  }).join('')+'</div>';
  h+='<p style="color:var(--mut,#5b6b7b);font-size:14px">'+(L==='en'
     ? META[k][1]+' — '+qs.length+' essay questions. Write your answer first, then reveal the model answer and grade yourself on the key points.'
     : META[k][0]+' — '+qs.length+' أسئلة مقالية ('+META[k][2]+'). اكتب إجابتك الأول، ثم اعرض الإجابة النموذجية وقيّم نفسك على النقاط.')+'</p>';
  qs.forEach(function(e,i){
    var id=k+'-'+i;
    h+='<div class="ecard"><div class="eq"><span class="enum">'+(i+1)+'</span>'+esc(L==='en'?e.qe:e.q)+'</div>'
     +'<textarea id="t-'+id+'" placeholder="'+(L==='en'?'Write your answer here...':'اكتب إجابتك هنا بأسلوبك...')+'"></textarea>'
     +'<div class="ebtns"><button class="eshow" onclick="tog(\\''+id+'\\',this)">'+(L==='en'?'Show model answer':'اعرض الإجابة النموذجية')+'</button></div>'
     +'<div class="eans" id="a-'+id+'"><span class="badge">'+(L==='en'?'Model answer':'إجابة نموذجية')+'</span>'
     +'<div class="amodel">'+esc(L==='en'?e.ae:e.a)+'</div>'
     +'<h4>'+(L==='en'?'Key points the examiner looks for:':'نقاط التقييم — لو غطيتها تاخد الدرجة:')+'</h4><ul>'
     +e.pts.map(function(p){return '<li>'+esc(p)+'</li>'}).join('')+'</ul></div></div>';
  });
  document.getElementById('elist').innerHTML=h;
  qs.forEach(function(e,i){var id=k+'-'+i,t=document.getElementById('t-'+id);
    try{var v=localStorage.getItem('zomala-essay-'+id); if(v) t.value=v;}catch(x){}
    t.addEventListener('input',function(){try{localStorage.setItem('zomala-essay-'+id,t.value)}catch(x){}});
  });
  try{localStorage.setItem('zomala-essay-subj',k)}catch(x){}
}
function tog(id,b){var a=document.getElementById('a-'+id);a.classList.toggle('open');
  b.textContent=a.classList.contains('open')?(cur()==='en'?'Hide model answer':'إخفاء الإجابة'):(cur()==='en'?'Show model answer':'اعرض الإجابة النموذجية');}
document.addEventListener('DOMContentLoaded',function(){var b=document.getElementById('lg');if(b)b.addEventListener('click',function(){setTimeout(function(){render(localStorage.getItem('zomala-essay-subj')||'fin')},50)});});
render((function(){try{return localStorage.getItem('zomala-essay-subj')||'fin'}catch(e){return 'fin'}})());
</script>
"""

html = HEAD('essays.html','أسئلة مقالية بإجابات نموذجية','Essay Questions with Model Answers',
 'تدريب على أسئلة الورقة المقالية لزمالة SOCPA بإجابات نموذجية ونقاط تقييم','SOCPA essay-paper practice with model answers and marking points',
 CSS) + '''
<main class="wrap"><h1><span class="ar">أسئلة مقالية بإجابات نموذجية ✍️</span><span class="en">Essay Questions with Model Answers ✍️</span></h1>
<p class="sub"><span class="ar">أصعب جزء في الزمالة هو الورقة المقالية: مطلوب صياغة محاسبية سليمة مش مجرد اختيار. هنا تتدرب على نمط الأسئلة المقالية الرسمي لكل مادة، تكتب إجابتك، ثم تقارنها بإجابة نموذجية من تأليفنا وتقيّم نفسك على نقاط الدرجة. إجابتك تُحفظ على جهازك فقط.</span><span class="en">The essay paper is the hardest part of the Fellowship: you must write proper accounting answers, not just pick an option. Practice official-style essay questions per subject, write your answer, then compare with our model answer and grade yourself on the marking points. Your drafts stay on your device.</span></p>
<div id="elist"></div></main>
''' + JS + FOOT

open('/downloads/zomala/essays.html','w',encoding='utf-8').write(html)
print('essays.html', len(html))

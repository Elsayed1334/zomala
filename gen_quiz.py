# -*- coding: utf-8 -*-
from shared import *
ld='<script src="zomala-data.js?v='+str(V)+'"></script>'
body='''<main><h1><span class="ar">🎯 اختبر نفسك</span><span class="en">🎯 Test yourself</span></h1>
<p class="ar">اختر مادة أو مزيج من الكل، وعدد الأسئلة. تصحيح فوري مع تفسير لكل إجابة.</p><p class="en">Pick a subject or a full mix and a question count. Instant marking with explanations.</p>
<div class="card" id="setup"><h3><span class="ar">إعداد الاختبار</span><span class="en">Quiz setup</span></h3>
<div class="amtlbl"><span class="ar">المادة:</span><span class="en">Subject:</span></div><div class="amts" id="subj"></div>
<div class="amtlbl"><span class="ar">عدد الأسئلة:</span><span class="en">Questions:</span></div><div class="amts" id="cnt"></div>
<button class="btn g" id="start" style="margin-top:10px"><span class="ar">ابدأ الاختبار</span><span class="en">Start</span></button></div>
<div id="quiz" style="display:none"><div class="card"><div style="display:flex;justify-content:space-between;font-weight:800;color:var(--navy)"><span id="prog"></span><span id="score"></span></div>
<h3 id="q" style="margin:12px 0"></h3><div id="opts"></div><div class="note" id="exp" style="display:none;margin-top:10px"></div>
<button class="btn g" id="next" style="display:none;margin-top:10px"><span class="ar">التالي</span><span class="en">Next</span></button></div></div>
<div id="done" style="display:none" class="card"><h2 id="res"></h2><p id="resmsg"></p><div id="review"></div>
<div class="toolsrow" style="margin-top:12px"><a class="btn2" href="quiz.html"><span class="ar">🔁 اختبار جديد</span><span class="en">🔁 New quiz</span></a><a class="btn2" href="mock.html"><span class="ar">📝 جرّب الاختبار التجريبي بوقت</span><span class="en">📝 Try the timed mock</span></a></div></div></main>
<script>
var D=window.ZDATA,L=function(){return document.documentElement.lang};
var pool=D.qs,cur=[],idx=0,ok=0,ans=false;
var sp=new URLSearchParams(location.search).get('s')||'all';
var sc=document.getElementById('subj');
[['all',L()==='ar'?'مزيج من الكل':'All mixed']].concat(Object.keys(D.subjects).map(function(k){return[k,D.subjects[k].ar+' | '+D.subjects[k].en]})).forEach(function(p){var b=document.createElement('button');b.className='amt'+(p[0]===sp?' on':'');b.textContent=p[1];b.onclick=function(){sp=p[0];document.querySelectorAll('#subj .amt').forEach(function(x){x.classList.remove('on')});b.classList.add('on')};sc.appendChild(b)});
var n=10,cc=document.getElementById('cnt');
[5,10,15,20].forEach(function(v){var b=document.createElement('button');b.className='amt'+(v===10?' on':'');b.textContent=v;b.onclick=function(){n=v;document.querySelectorAll('#cnt .amt').forEach(function(x){x.classList.remove('on')});b.classList.add('on')};cc.appendChild(b)});
function shuf(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t}return a}
document.getElementById('start').onclick=function(){
 pool=sp==='all'?D.qs.slice():D.qs.filter(function(q){return q.s===sp});
 cur=shuf(pool).slice(0,Math.min(n,pool.length));idx=0;ok=0;
 document.getElementById('setup').style.display='none';document.getElementById('quiz').style.display='block';show()};
function show(){ans=false;var q=cur[idx];var l=L();
 document.getElementById('prog').textContent=(l==='ar'?'سؤال ':'Q ')+(idx+1)+' / '+cur.length+(q.s?' — '+D.subjects[q.s][l]:'');
 document.getElementById('score').textContent=(l==='ar'?'صح: ':'Score: ')+ok;
 document.getElementById('q').textContent=q[l];
 var o=document.getElementById('opts');o.innerHTML='';function OT(op,l){return op[l]!==undefined?op[l]:op[l==='ar'?0:1]}
 document.getElementById('exp').style.display='none';document.getElementById('next').style.display='none';
 q.o.forEach(function(op,i){var b=document.createElement('button');b.className='optb';b.textContent=OT(op,l);b.onclick=function(){pick(b,i,q)};o.appendChild(b)})}
function pick(b,i,q){if(ans)return;ans=true;var l=L();
 var btns=document.querySelectorAll('.optb');
 btns.forEach(function(x,j){x.disabled=true;if(j===q.c)x.classList.add('ok')});
 if(i===q.c){ok++;b.classList.add('ok')}else{b.classList.add('bad');
  try{var wk=JSON.parse(localStorage.getItem('zomala-weak-v1')||'[]');var ix=D.qs.indexOf(q);if(ix>=0&&wk.indexOf(ix)<0){wk.push(ix);localStorage.setItem('zomala-weak-v1',JSON.stringify(wk))}}catch(e){}}
 var e=document.getElementById('exp');e.style.display='block';
 e.innerHTML=(i===q.c?(l==='ar'?'✅ صح! ':'✅ Correct! '):(l==='ar'?'❌ الصحيح: ':'❌ Correct answer: ')+OT(q.o[q.c],l)+' — ')+(q.x[l]!==undefined?q.x[l]:q.x[l==='ar'?0:1]);
 document.getElementById('score').textContent=(l==='ar'?'صح: ':'Score: ')+ok;
 var nb=document.getElementById('next');nb.style.display='inline-block';
 nb.innerHTML=idx+1<cur.length?(l==='ar'?'التالي':'Next'):(l==='ar'?'النتيجة':'Result')}
document.getElementById('next').onclick=function(){idx++;if(idx<cur.length){show()}else{finish()}};
function finish(){var l=L();document.getElementById('quiz').style.display='none';var d=document.getElementById('done');d.style.display='block';
 var p=Math.round(ok/cur.length*100);
 document.getElementById('res').textContent=(l==='ar'?'نتيجتك: ':'Your score: ')+ok+' / '+cur.length+' ('+p+'%)';
 document.getElementById('resmsg').textContent=p>=60?(l==='ar'?'🎉 فوق درجة الاجتياز (60%) — استمر!':'🎉 Above the 60% pass mark — keep going!'):(l==='ar'?'تحتاج مراجعة أكتر — ارجع لشرح المادة وشجرة الفهم وجرب تاني.':'Below the pass mark — review the explainer and concept tree, then retry.');
 if(window.ZP)window.ZP.award(ok*2,'quiz');
 var r=document.getElementById('review');
 r.innerHTML=cur.map(function(q,i){return '<div style="border-top:1px solid #0b3b5b18;padding:10px 0"><b>'+(i+1)+'. '+q[l]+'</b><div style="color:#0e7c7b;font-weight:700;margin-top:4px">✅ '+OT(q.o[q.c],l)+'</div><div style="font-size:14px;color:#5b7186">'+(q.x[l]!==undefined?q.x[l]:q.x[l==='ar'?0:1])+'</div></div>'}).join('')}
</script>'''
open('quiz.html','w',encoding='utf-8').write(HEAD('quiz.html','اختبر نفسك في مواد الزمالة | إتقان SOCPA','Fellowship practice quiz | Itqan SOCPA','أسئلة اختيار من متعدد لمواد زمالة الهيئة الست بتصحيح فوري وتفسير','Multiple-choice practice for the six SOCPA fellowship subjects with instant marking',ld)+body+FOOT)
print('quiz done')

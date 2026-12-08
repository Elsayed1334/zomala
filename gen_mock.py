# -*- coding: utf-8 -*-
from shared import *
ld='<script src="zomala-data.js?v='+str(V)+'"></script>'
body='''<main><h1><span class="ar">📝 اختبار تجريبي محاكي</span><span class="en">📝 Mock exam simulation</span></h1>
<p class="ar">محاكاة امتحان بوقت محدد ودرجة اجتياز 60%. في الامتحان الحقيقي الأسئلة المقالية بتتصح يدوي — هنا بنحاكي جزء الاختيار من متعدد بس. أسئلة المحاكاة من تأليفنا للتدريب.</p>
<p class="en">A timed simulation with a 60% pass mark. Real essay papers are hand-marked; here we simulate the MCQ part only with our own practice questions.</p>
<div class="card" id="setup"><h3><span class="ar">اختر المحاكاة</span><span class="en">Choose your simulation</span></h3>
<div class="amtlbl"><span class="ar">النموذج:</span><span class="en">Mode:</span></div><div class="amts" id="subj"></div>
<div class="card" id="paperinfo" style="background:#f4f8fb;margin-top:10px"></div>
<button class="btn g" id="start" style="margin-top:10px"><span class="ar">ابدأ الاختبار التجريبي</span><span class="en">Start the mock</span></button></div>
<div id="quiz" style="display:none"><div class="card"><div style="display:flex;justify-content:space-between;font-weight:800;color:var(--navy);flex-wrap:wrap;gap:6px"><span id="prog"></span><span id="timer" style="color:#c0392b"></span></div>
<h3 id="q" style="margin:12px 0"></h3><div id="opts"></div>
<button class="btn g" id="next" style="margin-top:10px"><span class="ar">التالي</span><span class="en">Next</span></button></div></div>
<div id="done" style="display:none" class="card"><h2 id="res"></h2><p id="resmsg"></p>
<div class="card" style="background:#f4f8fb"><b><span class="ar">📌 تذكير:</span><span class="en">📌 Reminder:</span></b> <span class="ar">في الامتحان الحقيقي في أوراق مقالية لنفس المادة، فدرجتك هنا تقريب استعدادك لجزء الاختيارات بس.</span><span class="en">The real exam also has essay papers for some subjects; this score reflects MCQ readiness only.</span></div>
<div id="review"></div>
<div class="toolsrow" style="margin-top:12px"><a class="btn2" href="mock.html"><span class="ar">🔁 محاكاة جديدة</span><span class="en">🔁 New mock</span></a><a class="btn2" href="guide.html"><span class="ar">📋 خطوات حجز الامتحان الحقيقي</span><span class="en">📋 Book the real exam</span></a></div></div></main>
<script>
var D=window.ZDATA,L=function(){return document.documentElement.lang};
var sp=new URLSearchParams(location.search).get('s')||'all';
var META={all:{n:30,min:40},fin:{n:15,min:23},zakat:{n:15,min:23},law:{n:15,min:15},aud:{n:15,min:18},mgr:{n:15,min:18},bus:{n:15,min:15}};
var PAPER={all:['محاكاة شاملة من كل المواد الست','Full mix across all six subjects'],fin:['الورقة الأولى: 60 اختيار في 3 ساعات (هنا نموذج مختصر)','Paper 1: 60 MCQs in 3 hours (short model here)'],zakat:['ورقة واحدة: 70 اختيار + 3 مقالية في 4 ساعات (هنا الاختيارات فقط)','One paper: 70 MCQs + 3 essays in 4h (MCQs only here)'],law:['ورقة واحدة: 50 اختيار في ساعتين','One paper: 50 MCQs in 2h'],aud:['الورقة الأولى: 90 اختيار في 3 ساعات (هنا نموذج مختصر)','Paper 1: 90 MCQs in 3 hours (short model here)'],mgr:['ورقة واحدة: 36 اختيار + 2 مقالية في 3 ساعات (هنا الاختيارات فقط)','One paper: 36 MCQs + 2 essays in 3h (MCQs only here)'],bus:['ورقة واحدة: 50 اختيار في ساعتين','One paper: 50 MCQs in 2h']};
var sc=document.getElementById('subj');
[['all',null]].concat(Object.keys(D.subjects).map(function(k){return[k,D.subjects[k].ar+' | '+D.subjects[k].en]})).forEach(function(p){
 var b=document.createElement('button');b.className='amt'+(p[0]===sp?' on':'');
 b.textContent=p[0]==='all'?(L()==='ar'?'محاكاة شاملة (30 سؤال / 40 دقيقة)':'Full mock (30Q / 40min)'):p[1];
 b.onclick=function(){sp=p[0];document.querySelectorAll('#subj .amt').forEach(function(x){x.classList.remove('on')});b.classList.add('on');pinfo()};
 sc.appendChild(b)});
function pinfo(){var l=L();var m=META[sp];
 document.getElementById('paperinfo').innerHTML='<b>'+(l==='ar'?'شكل الورقة الحقيقية: ':'Real paper format: ')+'</b>'+PAPER[sp][l==='ar'?0:1]+'<br><b>'+(l==='ar'?'هنا: ':'Here: ')+'</b>'+m.n+(l==='ar'?' سؤال في ':' questions in ')+m.min+(l==='ar'?' دقيقة':' minutes')}
pinfo();
var cur=[],idx=0,picks=[],timerInt=null,left=0;
function shuf(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t}return a}
document.getElementById('start').onclick=function(){
 var m=META[sp];var pool=sp==='all'?D.qs.slice():D.qs.filter(function(q){return q.s===sp});
 cur=shuf(pool).slice(0,Math.min(m.n,pool.length));picks=new Array(cur.length).fill(-1);idx=0;left=m.min*60;
 document.getElementById('setup').style.display='none';document.getElementById('quiz').style.display='block';
 timerInt=setInterval(tick,1000);tick();show()};
function tick(){var m=Math.floor(left/60),s=left%60;
 document.getElementById('timer').textContent='⏱ '+m+':'+(s<10?'0':'')+s;
 if(left<=0){clearInterval(timerInt);finish()}left--}
function show(){function OT(op,l){return op[l]!==undefined?op[l]:op[l==='ar'?0:1]}var q=cur[idx];var l=L();
 document.getElementById('prog').textContent=(l==='ar'?'سؤال ':'Q ')+(idx+1)+' / '+cur.length;
 document.getElementById('q').textContent=q[l];
 var o=document.getElementById('opts');o.innerHTML='';
 q.o.forEach(function(op,i){var b=document.createElement('button');b.className='optb';if(picks[idx]===i)b.classList.add('sel');
  b.textContent=OT(op,l);b.onclick=function(){picks[idx]=i;document.querySelectorAll('.optb').forEach(function(x){x.classList.remove('sel')});b.classList.add('sel')};o.appendChild(b)});
 var nb=document.getElementById('next');
 nb.innerHTML=idx+1<cur.length?(l==='ar'?'التالي':'Next'):(l==='ar'?'إنهاء وتصحيح':'Finish & mark')}
document.getElementById('next').onclick=function(){if(idx+1<cur.length){idx++;show()}else{clearInterval(timerInt);finish()}};
function finish(){var l=L();document.getElementById('quiz').style.display='none';
 var ok=0;cur.forEach(function(q,i){if(picks[i]===q.c)ok++});
 try{var wk=JSON.parse(localStorage.getItem('zomala-weak-v1')||'[]');cur.forEach(function(q,i){var ix=D.qs.indexOf(q);if(ix>=0&&picks[i]!==q.c&&wk.indexOf(ix)<0)wk.push(ix)});localStorage.setItem('zomala-weak-v1',JSON.stringify(wk))}catch(e){}
 if(window.ZP)window.ZP.award(ok*2,'mock');
 var p=Math.round(ok/cur.length*100);
 document.getElementById('done').style.display='block';
 document.getElementById('res').textContent=(l==='ar'?'نتيجتك: ':'Your score: ')+ok+' / '+cur.length+' ('+p+'%)';
 var chs={},order=[];
 cur.forEach(function(q,i){var c=q.ch&&q.ch.length?q.ch:(D.subjects[q.s]?D.subjects[q.s][l]:q.s);if(!chs[c]){chs[c]={ok:0,n:0};order.push(c)}chs[c].n++;if(picks[i]===q.c)chs[c].ok++});
 var rows=order.map(function(c){return{c:c,r:chs[c].ok/chs[c].n}}).sort(function(a,b){return a.r-b.r});
 var weakest=rows.length&&rows[0].r<1?rows[0]:null;
 var link=(sp!=='all')?('explain-'+sp+'.html'):'subjects.html';
 var chhtml='<div class="card" style="background:#f4f8fb;margin:10px 0"><b>'+(l==='ar'?'📊 تحليل نتيجتك حسب الباب:':'📊 Your score by chapter:')+'</b><table style="width:100%;border-collapse:collapse;font-size:13.5px;margin-top:6px">'
  +rows.map(function(r){var pc=Math.round(r.r*100);var col=r.r>=0.6?'#0e7c7b':'#c0392b';
    return '<tr style="border-top:1px solid #0b3b5b15"><td style="padding:6px">'+r.c+'</td><td style="padding:6px;text-align:center;font-weight:700;color:'+col+'">'+chs[r.c].ok+'/'+chs[r.c].n+' ('+pc+'%)</td><td style="padding:6px;width:34%"><div style="background:#e5eef5;border-radius:6px;height:8px"><div style="background:'+col+';height:8px;border-radius:6px;width:'+pc+'%"></div></div></td></tr>'}).join('')
  +'</table>'+(weakest?'<p style="font-size:13.5px;margin:8px 0 0">'+(l==='ar'?'🎯 أضعف باب عندك: «'+weakest.c+'» — راجعه من ':'🎯 Your weakest chapter: "'+weakest.c+'" — revisit it from ')+'<a href="'+link+'">'+(l==='ar'?'صفحة الشرح':'the explainer')+'</a></p>':'')+'</div>';
 document.getElementById('resmsg').insertAdjacentHTML('afterend',chhtml);
 document.getElementById('resmsg').textContent=p>=60?(l==='ar'?'🎉 اجتزت المحاكاة (60%)! راجع أخطاءك بالأسفل وحافظ على المستوى.':'🎉 You passed the 60% mark! Review your mistakes below and keep it up.'):(l==='ar'?'تحت الاجتياز — راجع الشرح وشجرة الفهم للمواضيع اللي غلطت فيها وجرب تاني.':'Below the pass mark — review the explainer and tree for your weak topics and retry.');
 document.getElementById('review').innerHTML=cur.map(function(q,i){var good=picks[i]===q.c;
  return '<div style="border-top:1px solid #0b3b5b18;padding:10px 0"><b>'+(i+1)+'. '+q[l]+'</b><div style="margin-top:4px;font-weight:700;color:'+(good?'#0e7c7b':'#c0392b')+'">'+(good?'✅':'❌')+' '+(picks[i]>=0?OT(q.o[picks[i]],l):(l==='ar'?'بدون إجابة':'No answer'))+'</div>'+(good?'':'<div style="color:#0e7c7b;font-weight:700">✅ '+OT(q.o[q.c],l)+'</div>')+'<div style="font-size:14px;color:#5b7186">'+(q.x[l]!==undefined?q.x[l]:q.x[l==='ar'?0:1])+'</div></div>'}).join('')}
</script>'''
open('mock.html','w',encoding='utf-8').write(HEAD('mock.html','اختبار تجريبي محاكي للزمالة | إتقان SOCPA','SOCPA fellowship mock exam | Itqan SOCPA','محاكاة امتحان زمالة الهيئة بوقت ودرجة اجتياز 60% لكل مادة أو مزيج شامل','Timed SOCPA fellowship mock exam with a 60% pass mark per subject or mixed',ld)+body+FOOT)
print('mock done')

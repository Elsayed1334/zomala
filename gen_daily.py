# -*- coding: utf-8 -*-
import sys; sys.path.insert(0,'/downloads/zomala')
from shared import HEAD,FOOT
body='''<main><article class="p">
<h1><span class="ar">📅 سؤال اليوم</span><span class="en">📅 Question of the day</span></h1>
<p><span class="ar">سؤال جديد كل يوم من بنك الزمالة، بالتصحيح والتفسير فورًا. السؤال بيتغير منتصف الليل بتوقيت السعودية.</span><span class="en">A new question every day from the fellowship bank, marked and explained instantly. It changes at midnight Saudi time.</span> <b id="ddate"></b></p>
<div class="card" style="margin:14px 0">
<p style="font-size:12px;color:#5b7186" id="dsub"></p>
<p class="q" id="dq" style="font-weight:700;font-size:17px;line-height:1.8"></p>
<div id="dopts"></div>
<div id="dwhy" class="why" style="display:none"></div>
</div>
<div class="card" style="text-align:center">
<h3 style="margin-top:0"><span class="ar">✈️ يوصلك كل صباح على تلجرام</span><span class="en">✈️ Get it every morning on Telegram</span></h3>
<p><span class="ar">اشترك في قناة «اتقان SOCPA» على تلجرام وهيوصلك سؤال الزمالة اليومي بالإجابة والتفسير كل صباح.</span><span class="en">Subscribe to the Itqan SOCPA Telegram channel and get the daily SOCPA fellowship question with answer and explanation every morning.</span></p>
<a class="btn g" style="display:inline-block;background:#0e7c7b;color:#fff;font-weight:700;padding:10px 22px;border-radius:10px;text-decoration:none" href="https://t.me/ItqanSOCPA" target="_blank" rel="noopener"><span class="ar">✈️ اشترك في القناة: t.me/ItqanSOCPA</span><span class="en">✈️ Join the channel: t.me/ItqanSOCPA</span></a>
</div>
<p style="font-size:13px;color:#5b7186"><span class="ar">عايز تدريب أكتر؟</span><span class="en">Want more practice?</span> <a href="quiz.html"><span class="ar">اختبر نفسك</span><span class="en">Test yourself</span></a> · <a href="mock.html"><span class="ar">اختبار تجريبي</span><span class="en">Mock exam</span></a></p>
</article></main>
<script src="zomala-data.js?v=5"></script><script src="daily.js?v=1"></script>
<script>
(function(){
function OT(op){var l=(document.documentElement.lang==='en')?'en':'ar';return op[l]!==undefined?op[l]:op[l==='ar'?0:1]}
var D=window.ZDAILY,q=D.q,S=window.ZDATA.subjects[q.s];
var l=document.documentElement.lang||'ar';
document.getElementById('ddate').textContent='🗓 '+D.date;
document.getElementById('dsub').textContent=(l==='ar'?S.ar:S.en)+' · '+(l==='ar'?S.en:S.ar);
document.getElementById('dq').textContent=OT([q.ar,q.en]);
var box=document.getElementById('dopts'),done=false;
q.o.forEach(function(op,i){
 var b=document.createElement('button');b.className='optb';b.textContent=OT(op);
 b.onclick=function(){
  if(done)return;done=true;
  var bs=box.children;for(var j=0;j<bs.length;j++){bs[j].style.pointerEvents='none';if(j===q.c)bs[j].classList.add('ok')}
  if(i!==q.c)b.classList.add('bad');else b.classList.add('sel');
  var w=document.getElementById('dwhy');w.style.display='block';w.textContent='💡 '+OT(q.x);
 };
 box.appendChild(b);
});
})();
</script>'''
open('daily.html','w',encoding='utf-8').write(
 HEAD('daily.html','سؤال اليوم | إتقان SOCPA','Question of the day | Itqan SOCPA','سؤال زمالة جديد كل يوم بالتصحيح والتفسير، واشترك يوصلك على تلجرام','A new SOCPA fellowship question every day with marking and explanation, plus a Telegram subscription')+body+FOOT)
print('daily.html written')

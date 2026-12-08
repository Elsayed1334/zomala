# -*- coding: utf-8 -*-
import sys,json; sys.path.insert(0,'/downloads/zomala')
from shared import HEAD,FOOT
from outline import OUT
ORDER=['fin','mgr','aud','zakat','law','bus']
plan_data={}
for sid in ORDER:
    ar,en,chs=OUT[sid]
    plan_data[sid]={'ar':ar,'en':en,'chs':[{'t':ch[0],'topics':[s[0] for s in ch[3]]} for ch in chs]}
data=json.dumps(plan_data,ensure_ascii=False)
body='''<main><h1><span class="ar">مولد خطة المذاكرة</span><span class="en">Study plan generator</span></h1>
<p class="ar">أدخل تاريخ اختبارك واختار المواد، والخطة توزع موضوعات المنهج الرسمي يوم بيوم حتى الاختبار — مع آخر ٤ أيام للمراجعة العامة والاختبارات التجريبية. الخطة تنحفظ على جهازك وتقدر تطبعها.</p>
<p class="en">Enter your exam date and pick your subjects; the plan spreads official syllabus topics day by day until the exam, reserving the last 4 days for review and mock exams. Saved on your device and printable.</p>
<div class="card" id="plcfg" style="margin-bottom:14px">
<div style="display:flex;flex-wrap:wrap;gap:14px;align-items:end">
<label><b><span class="ar">تاريخ الاختبار:</span><span class="en">Exam date:</span></b><br><input type="date" id="pdate" style="font:inherit;padding:8px 10px;border:1px solid #0b3b5b33;border-radius:8px;margin-top:4px"></label>
<div><b><span class="ar">المواد:</span><span class="en">Subjects:</span></b><div id="psubjs" style="display:flex;flex-wrap:wrap;gap:8px;margin-top:4px"></div></div>
<button id="pgen" class="btn g" style="font-size:15px;padding:9px 22px">⚙️ <span class="ar">ولّد الخطة</span><span class="en">Generate</span></button>
<button id="pprint" class="btn w" style="font-size:14px;padding:8px 16px">🖨 <span class="ar">طباعة</span><span class="en">Print</span></button>
</div></div>
<div id="pout"></div></main>
<script>window.PLAN='''+data+''';</script>
<script>
(function(){
var KEY='zomala-plan-v1';
var DAYS_AR=['الأحد','الاثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت'];
var d=document.getElementById('pdate');
var saved={}; try{saved=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
d.value=saved.date||((window.ZOMALA_EXAM&&window.ZOMALA_EXAM.date)||'2026-12-20');
var sel=saved.subjects||['fin','mgr','aud','zakat','law','bus'];
var box=document.getElementById('psubjs');
Object.keys(window.PLAN).forEach(function(k){
  var lb=document.createElement('label');lb.style.cssText='font-size:13.5px;display:flex;align-items:center;gap:4px;background:#f4f8fb;border-radius:8px;padding:4px 10px';
  var cb=document.createElement('input');cb.type='checkbox';cb.value=k;cb.checked=sel.indexOf(k)>=0;
  lb.appendChild(cb);lb.appendChild(document.createTextNode(window.PLAN[k].ar));
  box.appendChild(lb);
});
function save(){var s=[];box.querySelectorAll('input:checked').forEach(function(c){s.push(c.value)});try{localStorage.setItem(KEY,JSON.stringify({date:d.value,subjects:s}))}catch(e){} return s}
function gen(){
  var L=document.documentElement.lang||'ar';
  var subjects=save();
  var out=document.getElementById('pout');
  var exam=new Date(d.value+'T00:00:00'); var today=new Date(); today.setHours(0,0,0,0);
  var totalDays=Math.round((exam-today)/86400000);
  if(!d.value||isNaN(totalDays)||totalDays<1){out.innerHTML='<div class="card" style="background:#fdecea"><b>'+(L==='ar'?'اختار تاريخ اختبار في المستقبل':'Pick a future exam date')+'</b></div>';return}
  if(!subjects.length){out.innerHTML='<div class="card" style="background:#fdecea"><b>'+(L==='ar'?'اختار مادة واحدة على الأقل':'Pick at least one subject')+'</b></div>';return}
  var topics=[];
  subjects.forEach(function(s){window.PLAN[s].chs.forEach(function(ch){ch.topics.forEach(function(t){topics.push({s:window.PLAN[s].ar,c:ch.t,t:t})})})});
  var reserve=totalDays>10?4:0;
  var studyDays=totalDays-reserve;
  var per=Math.ceil(topics.length/studyDays);
  var h='<div class="card" style="background:#f4fbfa;margin-bottom:12px"><b>'+(L==='ar'?'خطتك: ':'Your plan: ')+topics.length+(L==='ar'?' موضوعًا على ':' topics over ')+studyDays+(L==='ar'?' يوم مذاكرة':' study days')+' ('+per+(L==='ar'?' موضوع/يوم':' per day')+')'+(reserve?(L==='ar'?' + آخر ٤ أيام مراجعة واختبارات تجريبية':' + last 4 days for review and mocks'):'')+'</b></div>';
  h+='<div class="card" style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:13.5px"><tr style="background:#0b3b5b;color:#fff"><th style="padding:7px">'+(L==='ar'?'اليوم':'Day')+'</th><th style="padding:7px">'+(L==='ar'?'التاريخ':'Date')+'</th><th style="padding:7px">'+(L==='ar'?'الموضوعات':'Topics')+'</th></tr>';
  var idx=0,day=0;
  while(idx<topics.length&&day<studyDays){
    var dt=new Date(today.getTime()+day*86400000);
    var slice=topics.slice(idx,idx+per); idx+=per; day++;
    var items=slice.map(function(x){return '<b style="color:#0e7c7b">'+x.s+'</b> — '+x.t}).join('<br>');
    h+='<tr style="border-bottom:1px solid #0b3b5b15"><td style="padding:7px;text-align:center;font-weight:700">'+day+'</td><td style="padding:7px;white-space:nowrap">'+DAYS_AR[dt.getDay()]+' '+dt.getDate()+'/'+(dt.getMonth()+1)+'</td><td style="padding:7px">'+items+'</td></tr>';
  }
  for(var r=0;r<reserve;r++){
    var dt2=new Date(today.getTime()+(day+r)*86400000);
    var txt=['مراجعة الملخصات PDF للمواد','فلاش كارد: التعريفات والمعادلات','اختبار تجريبي كامل (mock) + تحليل النتيجة','مراجعة أخطاء الاختبار التجريبي + راحة مبكرة'][r];
    h+='<tr style="border-bottom:1px solid #0b3b5b15;background:#fff8e6"><td style="padding:7px;text-align:center;font-weight:700">'+(day+r+1)+'</td><td style="padding:7px;white-space:nowrap">'+DAYS_AR[dt2.getDay()]+' '+dt2.getDate()+'/'+(dt2.getMonth()+1)+'</td><td style="padding:7px"><b>📌 '+(L==='ar'?txt:['Review the PDF summaries','Flashcards: definitions and formulas','Full mock exam + result analysis','Review mock mistakes + early rest'][r])+'</b></td></tr>';
  }
  h+='</table></div><p style="font-size:13px;color:#5b7186"><span class="ar">💡 الخطة مرنة: لو فاتك يوم أكمّل من حيث توقفت — المهم تخلص كل الموضوعات قبل أيام المراجعة الأربعة.</span><span class="en">💡 The plan is flexible: if you miss a day, resume where you stopped — the goal is finishing all topics before the 4 review days.</span></p>';
  out.innerHTML=h;
}
document.getElementById('pgen').onclick=gen;
document.getElementById('pprint').onclick=function(){window.print()};
if(saved.date)gen();
})();
</script>'''
open('plan.html','w',encoding='utf-8').write(HEAD('plan.html','مولد خطة المذاكرة | إتقان SOCPA','Study plan generator | Itqan SOCPA','خطة مذاكرة يوم بيوم لموضوعات زمالة الهيئة الرسمية حتى تاريخ اختبارك، قابلة للطباعة','Day-by-day study plan for the official SOCPA syllabus topics up to your exam date, printable')+body+FOOT)
print('plan.html done')

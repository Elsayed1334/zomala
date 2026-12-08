# -*- coding: utf-8 -*-
from gen_pages import HEAD,FOOT
body='''<main><h1><span class="ar">اختبر نفسك في مواد الزمالة</span><span class="en">Test yourself on the fellowship subjects</span></h1>
<p class="ar">١٠ أسئلة اختيار من متعدد عشوائية من بنك أسئلة «زمالة» بتغطي المواد الست، بتصحيح فوري وتفسير. الأسئلة الحالية نماذج من تأليفنا وبنك الأسئلة بيتوسع باستمرار.</p>
<p class="en">10 random multiple-choice questions across the six subjects, with instant marking and explanations. Current questions are our own samples; the bank keeps growing.</p>
<div id="qz" style="margin-top:14px"></div>
<div id="qstart"><a class="btn g" href="#" id="qb" style="margin:0"><span class="ar">ابدأ الاختبار (10 أسئلة)</span><span class="en">Start the quiz (10 questions)</span></a></div>
</main>
<script src="zomala-data.js"></script>
<script>
(function(){
var L=function(){return document.documentElement.lang==='en'?'en':'ar'};
var T={ar:{q:'سؤال',of:'من',subj:'المادة',next:'التالي',finish:'النتيجة',score:'نتيجتك',again:'اختبار جديد',why:'التفسير:',review:'راجع إجاباتك:',right:'صح ✓',wrong:'غلط ✗',great:'ممتاز!','good':'كويس، راجع أخطاءك وجرّب تاني.',low:'محتاج مذاكرة أكتر — ابدأ بصفحة المواد الست.',subs:'صفحة المواد الست'},
en:{q:'Question',of:'of',subj:'Subject',next:'Next',finish:'Result',score:'Your score',again:'New quiz',why:'Explanation:',review:'Review your answers:',right:'Correct',wrong:'Wrong',great:'Excellent!','good':'Good — review your mistakes and retry.',low:'Needs more study — start with the six subjects page.',subs:'Six subjects page'}};
var NAMES={};window.ZSUBJ.forEach(function(s){NAMES[s.id]=s});
var ALL=[];Object.keys(window.ZBANK).forEach(function(k){window.ZBANK[k].forEach(function(q){ALL.push({s:k,a:q.a,e:q.e,o:q.o,c:q.c,x:q.x})})});
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var qs=[],i=0,score=0,picks=[];
function shuffle(a){for(var j=a.length-1;j>0;j--){var k=Math.floor(Math.random()*(j+1)),t=a[j];a[j]=a[k];a[k]=t}return a}
function start(){qs=shuffle(ALL.slice()).slice(0,10);i=0;score=0;picks=[];document.getElementById('qstart').style.display='none';show()}
function show(){
 var t=T[L()],q=qs[i],n=NAMES[q.s],h='<div class="card"><div style="display:flex;justify-content:space-between;font-size:13px;color:#5b7186"><span>'+t.q+' '+(i+1)+' '+t.of+' 10</span><span>'+t.subj+': '+esc(L()==='ar'?n.a:n.e)+'</span></div>'
 +'<h3 style="margin:10px 0">'+esc(L()==='ar'?q.a:q.e)+'</h3><div id="opts">'
 +q.o.map(function(o,oi){return '<button data-i="'+oi+'" style="display:block;width:100%;text-align:start;margin:6px 0;padding:12px;border:1.5px solid #0b3b5b33;border-radius:12px;background:#fff;font:inherit;cursor:pointer">'+esc(L()==='ar'?o[0]:o[1])+'</button>'}).join('')
 +'</div><div id="why" style="margin-top:8px"></div><div id="nxt"></div></div>';
 document.getElementById('qz').innerHTML=h;
 document.querySelectorAll('#opts button').forEach(function(b){b.onclick=function(){answer(+b.getAttribute('data-i'),b)}});
}
function answer(oi){
 var t=T[L()],q=qs[i],ok=oi===q.c;picks.push({q:q,oi:oi,ok:ok});if(ok)score++;
 document.querySelectorAll('#opts button').forEach(function(b,j){b.disabled=true;
  if(j===q.c){b.style.borderColor='#14b8a6';b.style.background='#e6fffb'}
  else if(j===oi){b.style.borderColor='#d33';b.style.background='#fff0f0'}});
 var x=L()==='ar'?q.x[0]:q.x[1];
 document.getElementById('why').innerHTML='<div class="note"><b>'+(ok?t.right:t.wrong)+'</b>'+(x?' · '+t.why+' '+esc(x):'')+'</div>';
 document.getElementById('nxt').innerHTML='<a class="btn g" href="#" id="nb" style="margin:12px 0 0">'+(i<9?t.next:t.finish)+'</a>';
 document.getElementById('nb').onclick=function(ev){ev.preventDefault();i<9?(i++,show()):result()};
}
function result(){
 var t=T[L()],msg=score>=8?t.great:score>=5?t.good:t.low;
 var h='<div class="card" style="text-align:center"><h2>'+t.score+': '+score+' / 10</h2><p>'+msg+'</p>'
 +'<a class="btn g" href="subjects.html">'+t.subs+'</a>'
 +'<a class="btn w" style="color:#0b3b5b;border-color:#0b3b5b" href="#" id="ra">'+t.again+'</a></div>'
 +'<h2>'+t.review+'</h2>'
 +picks.map(function(p,n){return '<div class="card" style="margin-bottom:10px"><h3 style="margin:0 0 4px">'+(n+1)+'. '+esc(L()==='ar'?p.q.a:p.q.e)+' <small style="color:'+(p.ok?'#14b8a6':'#d33')+'">'+(p.ok?t.right:t.wrong)+'</small></h3>'
 +'<div style="font-size:14px"><b>'+esc(L()==='ar'?p.q.o[p.q.c][0]:p.q.o[p.q.c][1])+'</b></div>'
 +(p.q.x[0]||p.q.x[1]?'<div style="font-size:14px;color:#5b7186">'+esc(L()==='ar'?p.q.x[0]:p.q.x[1])+'</div>':'')+'</div>'}).join('');
 document.getElementById('qz').innerHTML=h;
 document.getElementById('ra').onclick=function(ev){ev.preventDefault();start()};
}
document.getElementById('qb').onclick=function(ev){ev.preventDefault();start()};
})();
</script>'''
open('quiz.html','w',encoding='utf-8').write(HEAD('quiz.html','اختبر نفسك في زمالة SOCPA | زمالة','SOCPA fellowship quiz | Zomala','اختبار سريع أونلاين: 10 أسئلة اختيار من متعدد تغطي مواد الزمالة الست بتصحيح فوري وتفسير','A quick online quiz: 10 MCQs across the six fellowship subjects with instant marking and explanations')+body+FOOT)
# sitemap + robots
urls=['index.html','subjects.html','guide.html','quiz.html']
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>https://elsayed1334.github.io/zomala/'+u+'</loc><changefreq>weekly</changefreq></url>\n' for u in urls)+'</urlset>\n')
open('robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: https://elsayed1334.github.io/zomala/sitemap.xml\n')
print('quiz + sitemap done')

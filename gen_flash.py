# -*- coding: utf-8 -*-
import sys,json; sys.path.insert(0,'/downloads/zomala')
from shared import HEAD,FOOT
from outline import OUT
import defs_data as dd
cards=[]
for sid,(ar,en,_) in OUT.items():
    for term,defn in dd.DEFS.get(sid,[]):
        cards.append({'s':sid,'k':'d','f':term,'b':defn,'n':''})
    for name,formula,note in dd.FORMS.get(sid,[]):
        cards.append({'s':sid,'k':'f','f':name,'b':formula,'n':note})
data=json.dumps(cards,ensure_ascii=False)
subjs=json.dumps({k:[v[0],v[1]] for k,v in OUT.items()},ensure_ascii=False)
body='''<main><h1><span class="ar">فلاش كارد — التعريفات والمعادلات</span><span class="en">Flashcards — definitions and formulas</span></h1>
<p class="ar">اقلب الكارت لتشوف الإجابة، وقيّم نفسك: «أعرفه» أو «أرجعه». اختار مادة أو نوع كروت معين، وخلط الكروت بضغطة. '''+str(len(cards))+''' كارت (تعريفات + معادلات) للمواد الست.</p>
<p class="en">Flip the card for the answer and self-grade: know it or review it. Filter by subject or card type, shuffle with one tap. '''+str(len(cards))+''' cards across the six subjects.</p>
<div class="card" style="margin-bottom:14px">
<div id="fchips" style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px"></div>
<div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px" id="fkinds"></div>
<div style="display:flex;flex-wrap:wrap;gap:8px;font-size:13.5px;color:#5b7186"><span id="fstat"></span><span style="flex:1"></span><button id="freset" style="font:inherit;font-size:12.5px;padding:3px 10px;border-radius:8px;border:1px solid #0b3b5b33;background:#fff;cursor:pointer">↺ <span class="ar">تصفير التقييم</span><span class="en">Reset grading</span></button></div>
</div>
<div class="card" style="text-align:center">
<div id="fcard" style="min-height:170px;display:flex;flex-direction:column;align-items:center;justify-content:center;border:2px solid #0e7c7b44;border-radius:14px;padding:22px 16px;cursor:pointer;background:linear-gradient(180deg,#fff,#f4fbfa);user-select:none">
<div id="ftag" style="font-size:12px;color:#0e7c7b;font-weight:700;margin-bottom:8px"></div>
<div id="ffront" style="font-size:20px;font-weight:700;color:#0b3b5b"></div>
<div id="fback" style="display:none;font-size:17px;line-height:1.9;margin-top:10px"></div>
<div id="fnote" style="display:none;font-size:13.5px;color:#5b7186;margin-top:8px"></div>
<div id="fhint" style="font-size:12px;color:#8aa4b8;margin-top:12px">👆 <span class="ar">اضغط الكارت لقلبه</span><span class="en">Tap the card to flip</span></div>
</div>
<div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:12px">
<button id="fprev" class="btn w" style="font-size:14px;padding:8px 16px">→ <span class="ar">السابق</span><span class="en">Prev</span></button>
<button id="fknow" class="btn g" style="font-size:14px;padding:8px 16px">✅ <span class="ar">أعرفه</span><span class="en">Know it</span></button>
<button id="freview" class="btn w" style="font-size:14px;padding:8px 16px">🔁 <span class="ar">أرجعه</span><span class="en">Review</span></button>
<button id="fnext" class="btn w" style="font-size:14px;padding:8px 16px"><span class="ar">التالي</span><span class="en">Next</span> ←</button>
<button id="fshuffle" class="btn w" style="font-size:14px;padding:8px 16px">🔀 <span class="ar">خلط</span><span class="en">Shuffle</span></button>
</div></div></main>
<script>window.FC='''+data+''';window.FS='''+subjs+''';</script>
<script>
(function(){
var KEY='zomala-flash-v1';
var all=window.FC, deck=[], i=0, side=0;
var subj='all', kind='all';
var grades={}; try{grades=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
function saveG(){try{localStorage.setItem(KEY,JSON.stringify(grades))}catch(e){}}
function id(c){return c.s+'|'+c.k+'|'+c.f}
function build(){
  deck=all.filter(function(c){return (subj==='all'||c.s===subj)&&(kind==='all'||c.k===kind)});
  i=0; side=0; show();
}
function show(){
  var L=document.documentElement.lang||'ar';
  var ftag=document.getElementById('ftag'),ff=document.getElementById('ffront'),fb=document.getElementById('fback'),fn=document.getElementById('fnote');
  if(!deck.length){ff.textContent=(L==='ar'?'لا كروت مطابقة':'No matching cards');ftag.textContent='';fb.style.display='none';fn.style.display='none';stat();return}
  var c=deck[i];
  ftag.textContent=window.FS[c.s][0]+' — '+(c.k==='d'?(L==='ar'?'تعريف':'Definition'):(L==='ar'?'معادلة':'Formula'))+' ('+(i+1)+'/'+deck.length+')';
  ff.textContent=c.f;
  fb.textContent=c.b; fn.textContent=c.n||'';
  fb.style.display=side?'block':'none';
  fn.style.display=(side&&c.n)?'block':'none';
  document.getElementById('fhint').style.display=side?'none':'block';
  stat();
}
function stat(){
  var know=0,rev=0; deck.forEach(function(c){var g=grades[id(c)];if(g==='k')know++;else if(g==='r')rev++});
  var L=document.documentElement.lang||'ar';
  document.getElementById('fstat').innerHTML='✅ '+know+' · 🔁 '+rev+' · '+(L==='ar'?'المتبقي':'Left')+' '+(deck.length-know-rev)+' / '+deck.length;
}
function flip(){side=1-side;show()}
function next(d){i=(i+d+deck.length)%deck.length;side=0;show()}
function mark(g){if(!deck.length)return;grades[id(deck[i])]=g;saveG();next(1)}
document.getElementById('fcard').onclick=flip;
document.getElementById('fprev').onclick=function(){next(-1)};
document.getElementById('fnext').onclick=function(){next(1)};
document.getElementById('fknow').onclick=function(){mark('k')};
document.getElementById('freview').onclick=function(){mark('r')};
document.getElementById('freset').onclick=function(){grades={};saveG();stat()};
document.getElementById('fshuffle').onclick=function(){for(var j=deck.length-1;j>0;j--){var k=Math.floor(Math.random()*(j+1));var t=deck[j];deck[j]=deck[k];deck[k]=t}i=0;side=0;show()};
var chips=document.getElementById('fchips');
function chip(el,label,fn,active){el.style.cssText='font:inherit;font-size:13px;padding:5px 12px;border-radius:20px;border:1px solid #0b3b5b33;cursor:pointer;background:'+(active?'#0e7c7b':'#fff')+';color:'+(active?'#fff':'#0b3b5b')}
function drawChips(){
  chips.innerHTML='';
  var mk=function(val,label){var b=document.createElement('button');b.textContent=label;chip(b,label,null,subj===val);b.onclick=function(){subj=val;drawChips();build()};chips.appendChild(b)};
  mk('all','كل المواد');
  Object.keys(window.FS).forEach(function(k){mk(k,window.FS[k][0])});
  var kk=document.getElementById('fkinds');kk.innerHTML='';
  [['all','تعريفات + معادلات'],['d','تعريفات فقط'],['f','معادلات فقط']].forEach(function(p){
    var b=document.createElement('button');b.textContent=p[1];chip(b,p[1],null,kind===p[0]);b.onclick=function(){kind=p[0];drawChips();build()};kk.appendChild(b);
  });
}
drawChips(); build();
})();
</script>'''
open('flashcards.html','w',encoding='utf-8').write(HEAD('flashcards.html','فلاش كارد التعريفات والمعادلات | إتقان SOCPA','Definitions and formulas flashcards | Itqan SOCPA','فلاش كارد تفاعلي لكل تعريفات ومعادلات مواد الزمالة الست مع تقييم ذاتي وخلط','Interactive flashcards for all SOCPA fellowship definitions and formulas with self-grading and shuffle')+body+FOOT)
print('flashcards.html done,',len(cards),'cards')

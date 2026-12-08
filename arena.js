/* ساحة التحدي — المحرك */
(function(){
var D=window.ZDATA, qs=D.qs;
function L(){return document.documentElement.lang==='en'?'en':'ar'}
function seedRand(seed){var s=seed%2147483647;if(s<=0)s+=2147483646;return function(){s=s*16807%2147483647;return(s-1)/2147483646}}
function seededPick(arr,n,seed){var r=seedRand(seed),a=arr.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(r()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a.slice(0,Math.min(n,a.length))}
function todaySeed(){var d=new Date();return d.getFullYear()*10000+(d.getMonth()+1)*100+d.getDate()}
var cur=[],idx=0,score=0,mode='',timerInt=null,left=0,fc=null;
/* friend challenge from URL */
var sp=new URLSearchParams(location.search).get('fc');
if(sp){var parts=sp.split(':');if(parts.length>=3)fc={seed:+parts[0],name:decodeURIComponent(parts[1]),score:+parts[2]}}
var WK='zomala-weak-v1';
function weakGet(){try{return JSON.parse(localStorage.getItem(WK)||'[]')}catch(e){return[]}}
function weakSet(a){try{localStorage.setItem(WK,JSON.stringify(a))}catch(e){}}
function weakAdd(ix){var w=weakGet();if(w.indexOf(ix)<0){w.push(ix);weakSet(w)}}
function weakDel(ix){weakSet(weakGet().filter(function(x){return x!==ix}))}
window.zWeakAdd=weakAdd;
var DK='zomala-daily-done';
/* account box */
function paintAcc(){
 var p=window.ZP?window.ZP.local():{pts:0,streak:0,name:''};
 var ar=L()==='ar';
 document.getElementById('accstat').innerHTML=(p.name?('👋 <b>'+p.name+'</b> · '):(ar?'👋 <b>ضيف</b> · ':'👋 <b>Guest</b> · '))+'⭐ '+Number(p.pts||0).toLocaleString('ar-EG')+' · 🔥 '+(p.streak||0);
 document.getElementById('accname').value=p.name||'';
 var w=weakGet();
 document.getElementById('weakstat').textContent=w.length?((ar?'عليك ':'')+w.length+(ar?' سؤال ضعف':' weak questions')):'';
 document.getElementById('dailystat').textContent=localStorage.getItem(DK)===''+todaySeed()?(ar?'✅ خلصت تحدي اليوم':'✅ Daily done'):'';
}
if(window.ZP){paintAcc();}
document.getElementById('accnamesave').onclick=function(){if(window.ZP){window.ZP.setName(document.getElementById('accname').value);paintAcc()}};
document.getElementById('accemailbtn').onclick=function(){var f=document.getElementById('accemailform');f.style.display=f.style.display==='none'?'block':'none'};
function doAuth(mode){
 var e=document.getElementById('accemail').value.trim(),p=document.getElementById('accpass').value;
 if(!e||p.length<6){alert(L()==='ar'?'إيميل + كلمة سر 6 أحرف على الأقل':'Email + 6-char password');return}
 window.ZP.emailAuth(mode,e,p).then(function(){alert(L()==='ar'?'تم ✅':'Done ✅');paintAcc()}).catch(function(err){alert((L()==='ar'?'فشل الدخول: ':'Failed: ')+err.message)});
}
document.getElementById('accup').onclick=function(){doAuth('up')};
document.getElementById('accin').onclick=function(){doAuth('in')};
/* engine */
function start(m){
 mode=m;idx=0;score=0;
 if(m==='daily')cur=seededPick(qs.map(function(q,i){return i}),10,todaySeed());
 else if(m==='mixed')cur=seededPick(qs.map(function(q,i){return i}),20,Date.now()%1000000);
 else if(m==='timed'){cur=seededPick(qs.map(function(q,i){return i}),20,Date.now()%1000000);left=20*60;timerInt=setInterval(tick,1000)}
 else if(m==='weak')cur=weakGet().slice(0,20);
 else if(m==='friend')cur=seededPick(qs.map(function(q,i){return i}),10,fc?fc.seed:(Date.now()%1000000));
 if(!cur.length){alert(L()==='ar'?'لا أسئلة — اختبر نفسك أولًا لتجمع نقاط ضعف':'No questions yet');return}
 document.getElementById('modes').style.display='none';
 document.getElementById('lb').style.display='none';
 document.getElementById('quiz').style.display='block';
 show();
}
function tick(){var m=Math.floor(left/60),s=left%60;
 document.getElementById('qtimer').textContent='⏱ '+m+':'+(s<10?'0':'')+s;
 if(left<=0){clearInterval(timerInt);finish()}left--}
function show(){function OT(op,l){return op[l]!==undefined?op[l]:op[l==='ar'?0:1]}
 var q=qs[cur[idx]],l=L();
 document.getElementById('qprog').textContent=(l==='ar'?'سؤال ':'Q ')+(idx+1)+' / '+cur.length+(mode==='daily'?' · 🎯 2x':'');
 document.getElementById('qq').textContent=q[l];
 document.getElementById('qexp').style.display='none';
 document.getElementById('qnext').style.display='none';
 var o=document.getElementById('qopts');o.innerHTML='';
 q.o.forEach(function(op,i){var b=document.createElement('button');
  b.style.cssText='display:block;width:100%;text-align:start;margin:6px 0;padding:10px 12px;border:1px solid #0b3b5b33;border-radius:10px;background:#fff;cursor:pointer;font:inherit';
  b.textContent=OT(op,l);
  b.onclick=function(){answer(i,b)};o.appendChild(b)});
}
function answer(i,b){
 var q=qs[cur[idx]],l=L();
 var ok=i===q.c;
 var btns=document.querySelectorAll('#qopts button');
 btns.forEach(function(x,k){x.style.pointerEvents='none';if(k===q.c){x.style.background='#e8f6f3';x.style.borderColor='#0e7c7b'}});
 if(!ok){b.style.background='#fdecea';b.style.borderColor='#c0392b';weakAdd(cur[idx])}
 else{score++;if(mode==='weak')weakDel(cur[idx])}
 var e=document.getElementById('qexp');e.style.display='block';e.textContent=(ok?'✅ ':'❌ ')+(q.x[l]!==undefined?q.x[l]:q.x[l==='ar'?0:1]);
 document.getElementById('qnext').style.display='inline-block';
}
document.getElementById('qnext').onclick=function(){if(idx+1<cur.length){idx++;show()}else{if(timerInt)clearInterval(timerInt);finish()}};
function finish(){
 var l=L(),ar=l==='ar';
 document.getElementById('quiz').style.display='none';
 var per=mode==='daily'?4:2;
 var pts=score*per;
 var pct=Math.round(score/cur.length*100);
 var h='<h2>'+(ar?'النتيجة: ':'Score: ')+score+' / '+cur.length+' ('+pct+'%)</h2>';
 h+='<p style="font-size:16px;font-weight:700;color:#b8860b">⭐ +'+(pts*1).toLocaleString('ar-EG')+(ar?' نقطة':' points')+'</p>';
 if(mode==='daily'){localStorage.setItem(DK,''+todaySeed());h+='<p class="ar" style="color:#0e7c7b;font-weight:700">🎯 نقاط مضاعفة للتحدي اليومي — تعال بكرة لتحدي جديد</p>'}
 if(fc){var fmsg=score>fc.score?(ar?'🎉 كسبت!':'🎉 You won!'):(score===fc.score?(ar?'تعادل':'Draw'):(ar?'حظ أوفر المرة الجاية':'Better luck next time'));
 h+='<div class="card" style="background:#f4f8fb"><b>🤝 '+(ar?'مقارنة التحدي:':'Challenge:')+'</b> '+fc.name+': '+fc.score+'/10 · '+(ar?'أنت:':'You:')+' '+score+'/10 — '+fmsg+'</div>'}
 h+='<div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:10px"><button class="btn g" id="qagain">'+(ar?'🔁 تحدي جديد':'🔁 New challenge')+'</button> <button class="btn w" id="qshare">'+(ar?'🤝 تحدي صديق بنفس الأسئلة':'🤝 Challenge a friend with these questions')+'</button> <a class="btn w" href="arena.html">'+(ar?'🏆 الساحة':'🏆 Arena')+'</a></div>';
 document.getElementById('qdone').innerHTML=h;
 document.getElementById('qdone').style.display='block';
 if(window.ZP)window.ZP.award(pts,mode).then(paintAcc);
 document.getElementById('qagain').onclick=function(){document.getElementById('qdone').style.display='none';start(mode==='daily'?'mixed':mode)};
 document.getElementById('qshare').onclick=function(){
  var seed=fc?fc.seed:(Date.now()%1000000);
  var name=(window.ZP&&window.ZP.local().name)||(ar?'صديق':'Friend');
  var url='https://elsayed1334.github.io/zomala/arena.html?fc='+seed+':'+encodeURIComponent(name)+':'+score;
  var txt=(ar?'أتحداك في إتقان SOCPA: جبت '+score+'/10 — تقدر تعدّيني؟ ':'I challenge you on Itqan SOCPA: I scored '+score+'/10 — beat me! ')+url;
  if(navigator.clipboard)navigator.clipboard.writeText(txt);
  window.open('https://wa.me/?text='+encodeURIComponent(txt),'_blank');
 };
}
document.querySelectorAll('#modes [data-m]').forEach(function(b){b.onclick=function(){
 var m=b.dataset.m;
 if(m==='daily'&&localStorage.getItem(DK)===''+todaySeed()){if(!confirm(L()==='ar'?'خلصت تحدي اليوم (نقاطه مرة واحدة يوميًا) — تتمرن تاني بدون نقاط؟':'Daily challenge done (points once a day) — practice again without points?'))return}
 if(m==='friend'){var seed=Date.now()%1000000;var name=(window.ZP&&window.ZP.local().name)||'صديق';
  var url='https://elsayed1334.github.io/zomala/arena.html?fc='+seed+':'+encodeURIComponent(name)+':0';
  var txt=(L()==='ar'?'أتحداك في إتقان SOCPA — 10 أسئلة، مين يجيب أعلى؟ ':'I challenge you on Itqan SOCPA — 10 questions, who scores higher? ')+url;
  if(navigator.clipboard)navigator.clipboard.writeText(txt);
  window.open('https://wa.me/?text='+encodeURIComponent(txt),'_blank');
  alert(L()==='ar'?'اتنسخ رابط التحدي واتفتح واتساب — ابعته لصاحبك. أجب أنت الأول من «التحدي اليومي» أو المختلط':'Challenge link copied and WhatsApp opened — send it. You answer first via daily or mixed');
  return}
 if(m==='weak'&&!weakGet().length){alert(L()==='ar'?'لا نقاط ضعف 🎉 — كل إجاباتك الأخيرة صحيحة':'No weak points 🎉 — all recent answers correct');return}
 start(m);
}});
/* leaderboard */
document.getElementById('lbbtn').onclick=function(){
 var box=document.getElementById('lb');
 box.style.display='block';box.innerHTML='<b>🏅 ...</b>';
 window.ZP.leaderboard(20).then(function(rows){
  var ar=L()==='ar';
  if(!rows.length){box.innerHTML='<p>'+(ar?'لا نتائج بعد — كن أول المتصدرين!':'No scores yet — be the first!')+'</p>';return}
  var h='<h3>🏅 '+(ar?'لوحة المتصدرين':'Leaderboard')+'</h3><table style="width:100%;border-collapse:collapse;font-size:14px">';
  rows.forEach(function(r,i){
   h+='<tr style="border-top:1px solid #0b3b5b15;'+(r.me?'background:#fff8e6;font-weight:700':'')+'"><td style="padding:6px">'+(i+1)+'</td><td style="padding:6px">'+r.name+(r.me?' (أنت)':'')+'</td><td style="padding:6px;text-align:center">⭐ '+Number(r.points).toLocaleString('ar-EG')+'</td><td style="padding:6px;text-align:center">🔥 '+r.streak+'</td></tr>';
  });
  box.innerHTML=h+'</table>';
 }).catch(function(){box.innerHTML='<p>'+(L()==='ar'?'تعذر تحميل اللوحة الآن':'Leaderboard unavailable now')+'</p>'});
};
/* wall */
var PRJ='itqan-ifrs';
function wallFs(path,body){return window.ZP.token().then(function(t){return fetch('https://firestore.googleapis.com/v1/projects/'+PRJ+'/databases/(default)/documents'+path,{method:'POST',headers:{'Content-Type':'application/json','Authorization':'Bearer '+t},body:JSON.stringify(body)}).then(function(r){return r.json()})})}
function wallLoad(){
 var q={structuredQuery:{from:[{collectionId:'zomala_wall'}],orderBy:[{field:{fieldPath:'ts'},direction:'DESCENDING'}],limit:30}};
 wallFs(':runQuery',q).then(function(rs){
  var ar=L()==='ar';
  var rows=(rs||[]).filter(function(r){return r.document});
  if(!rows.length){document.getElementById('wlist').innerHTML='<p style="font-size:13.5px;color:#5b7186">'+(ar?'لا مشاركات بعد — ابدأ النقاش!':'No posts yet — start the discussion!')+'</p>';return}
  document.getElementById('wlist').innerHTML=rows.map(function(r){
   var f=r.document.fields||{};var id=r.document.name.split('/').pop();
   var t=f.ts&&f.ts.timestampValue?new Date(f.ts.timestampValue).toLocaleDateString('ar-EG'):'';
   return '<div style="border-top:1px solid #0b3b5b15;padding:8px 0"><b style="color:#0e7c7b">'+(f.name?f.name.stringValue:'ضيف')+'</b> <small style="color:#8aa4b8">'+t+'</small><div style="margin-top:3px;font-size:14.5px">'+(f.text?f.text.stringValue:'').replace(/</g,'&lt;')+'</div><button data-wr="'+id+'" style="font:inherit;font-size:11.5px;border:none;background:none;color:#c0392b;cursor:pointer;margin-top:2px">🚩 '+(ar?'إبلاغ':'Report')+'</button></div>';
  }).join('');
  document.querySelectorAll('[data-wr]').forEach(function(b){b.onclick=function(){
   wallFs(':commit',{writes:[{update:{name:'projects/'+PRJ+'/databases/(default)/documents/zomala_reports/'+b.dataset.wr,fields:{post:{stringValue:b.dataset.wr}}},updateTransforms:[{fieldPath:'ts',setToServerValue:'REQUEST_TIME'}]}]}).then(function(){b.textContent='✅ '+(L()==='ar'?'تم الإبلاغ':'Reported');b.disabled=true});
  }});
 }).catch(function(){document.getElementById('wlist').innerHTML=''});
}
document.getElementById('wpost').onclick=function(){
 var t=document.getElementById('wtext').value.trim();if(!t)return;
 var name=(window.ZP&&window.ZP.local().name)||'ضيف';
 wallFs('/zomala_wall',{fields:{name:{stringValue:name},text:{stringValue:t.slice(0,500)}}}).then(function(r){
  document.getElementById('wtext').value='';wallLoad();
 });
};
if(window.ZP)wallLoad();
if(fc)start('friend');
})();

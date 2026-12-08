/* الدردشة المباشرة — إتقان SOCPA (Firestore REST، مجموعة zomala_chat) */
(function(){
var PRJ='itqan-ifrs',COL='zomala_chat';
function L(){return document.documentElement.lang==='en'?'en':'ar'}
function fs(path,body,t){return fetch('https://firestore.googleapis.com/v1/projects/'+PRJ+'/databases/(default)/documents'+path,{method:'POST',headers:{'Content-Type':'application/json','Authorization':'Bearer '+t},body:JSON.stringify(body)}).then(function(r){return r.json()})}
function esc(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML}
var lastSend=0,pollInt=null,seen={};
function name(){
 var n=(window.ZP&&window.ZP.local().name)||'';
 if(n)return n;
 n=localStorage.getItem('zomala-chat-name')||'';
 return n;
}
function ensureName(){
 var n=name();
 if(n)return Promise.resolve(n);
 n=prompt(L()==='ar'?'اسمك في الدردشة:':'Your chat name:','');
 n=(n||'').trim().slice(0,30);
 if(!n)return Promise.reject('no-name');
 localStorage.setItem('zomala-chat-name',n);
 if(window.ZP&&window.ZP.setName)window.ZP.setName(n);
 return Promise.resolve(n);
}
function load(){
 if(!window.ZP)return;
 window.ZP.token().then(function(t){
  var q={structuredQuery:{from:[{collectionId:COL}],orderBy:[{field:{fieldPath:'ts'},direction:'DESCENDING'}],limit:40}};
  return fs(':runQuery',q,t).then(function(rs){paint((rs||[]).filter(function(r){return r.document}).reverse())});
 }).catch(function(){});
}
function paint(rows){
 var box=document.getElementById('chatlist');if(!box)return;
 if(!rows.length){box.innerHTML='<p style="font-size:13.5px;color:#5b7186">'+(L()==='ar'?'لا رسائل بعد — ابدأ الحديث!':'No messages yet — start the chat!')+'</p>';return}
 box.innerHTML=rows.map(function(r){
  var f=r.document.fields,id=r.document.name.split('/').pop();
  seen[id]=1;
  var mine=window.ZP&&window.ZP.uid()&&f.uid&&f.uid.stringValue===window.ZP.uid();
  var ts=f.ts&&f.ts.timestampValue?new Date(f.ts.timestampValue):null;
  var tm=ts?ts.toLocaleTimeString(L()==='ar'?'ar-EG':'en-GB',{hour:'2-digit',minute:'2-digit'}):'';
  return '<div style="padding:7px 2px;border-bottom:1px solid #0b3b5b12">'+
   '<b style="color:'+(mine?'#b8860b':'#0e7c7b')+';font-size:13.5px">'+esc(f.name?f.name.stringValue:'')+'</b> '+
   '<span style="font-size:11px;color:#8fa8bd">'+tm+'</span>'+
   '<div style="font-size:14.5px;line-height:1.7">'+esc(f.text?f.text.stringValue:'')+'</div>'+
   '<button data-rid="'+id+'" style="background:none;border:0;color:#c0392b;font-size:11px;cursor:pointer;padding:2px 0">'+(L()==='ar'?'إبلاغ':'Report')+'</button></div>';
 }).join('');
 box.scrollTop=box.scrollHeight;
 box.querySelectorAll('[data-rid]').forEach(function(b){b.onclick=function(){report(b.dataset.rid,b)}});
}
function report(id,btn){
 if(localStorage.getItem('zomala-rep-'+id))return;
 window.ZP.token().then(function(t){
  return fs('/zomala_reports',{fields:{kind:{stringValue:'chat'},msg:{stringValue:id},ts:{timestampValue:new Date().toISOString()}}},t);
 }).then(function(){localStorage.setItem('zomala-rep-'+id,'1');btn.textContent=L()==='ar'?'تم ✅':'Done ✅'}).catch(function(){});
}
function send(){
 var inp=document.getElementById('chattext');if(!inp)return;
 var txt=inp.value.trim();
 if(!txt)return;
 if(txt.length>200){alert(L()==='ar'?'الرسالة طويلة (الحد 200 حرف)':'Message too long (200 chars max)');return}
 var now=Date.now();
 if(now-lastSend<5000){alert(L()==='ar'?'مهلة بسيطة بين الرسائل 🙏':'Small delay between messages 🙏');return}
 ensureName().then(function(n){
  lastSend=now;
  return window.ZP.token().then(function(t){
   return fs('/zomala_chat',{fields:{name:{stringValue:n},text:{stringValue:txt},uid:{stringValue:window.ZP.uid()||''},ts:{timestampValue:new Date().toISOString()}}},t);
  });
 }).then(function(){inp.value='';load()}).catch(function(e){if(e!=='no-name')alert(L()==='ar'?'تعذر الإرسال — حاول تاني':'Could not send — try again')});
}
document.addEventListener('DOMContentLoaded',function(){
 var btn=document.getElementById('chatsend');
 if(!btn)return;
 btn.onclick=send;
 document.getElementById('chattext').addEventListener('keydown',function(e){if(e.key==='Enter')send()});
 load();
 pollInt=setInterval(load,10000);
});
})();

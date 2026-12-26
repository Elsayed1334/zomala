/* إتقان SOCPA — نظام النقاط والدخول (Firebase REST, مشروع itqan-ifrs) */
(function(){
 if(location.hostname!=='elsayed1334.github.io'&&location.hostname.indexOf('itqan-ifrs')<0&&location.hostname!=='localhost')return;
 var K='AIzaSyCWFxI-jWaO6XjdHCC8AAb780wjeWThg8U',PRJ='itqan-ifrs',AK='zomala-vc-auth',LK='zomala-zp-local';
 var A=null;try{A=JSON.parse(localStorage.getItem(AK)||'null')}catch(e){A=null}
 var Ld={pts:0,streak:0,lastDay:'',name:''};try{var x=JSON.parse(localStorage.getItem(LK)||'null');if(x)Ld=x}catch(e){}
 function saveA(){try{if(A)localStorage.setItem(AK,JSON.stringify(A))}catch(e){}}
 function saveL(){try{localStorage.setItem(LK,JSON.stringify(Ld))}catch(e){}}
 function tok(){
  if(A&&Date.now()<A.exp)return Promise.resolve(A.tok);
  if(A&&A.rt)return fetch('https://securetoken.googleapis.com/v1/token?key='+K,{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:'grant_type=refresh_token&refresh_token='+encodeURIComponent(A.rt)}).then(function(r){return r.json()}).then(function(j){if(!j.id_token)throw 0;A.tok=j.id_token;A.rt=j.refresh_token;A.exp=Date.now()+(+j.expires_in||3600)*1000-60000;saveA();return A.tok});
  return fetch('https://identitytoolkit.googleapis.com/v1/accounts:signUp?key='+K,{method:'POST',headers:{'Content-Type':'application/json'},body:'{"returnSecureToken":true}'}).then(function(r){return r.json()}).then(function(j){if(!j.idToken)throw 0;A={uid:j.localId,tok:j.idToken,rt:j.refreshToken,exp:Date.now()+(+j.expiresIn||3600)*1000-60000};saveA();return A.tok});
 }
 function fsCall(path,body,t){return fetch('https://firestore.googleapis.com/v1/projects/'+PRJ+'/databases/(default)/documents'+path,{method:'POST',headers:{'Content-Type':'application/json','Authorization':'Bearer '+t},body:JSON.stringify(body)}).then(function(r){return r.json()})}
 function todayStr(){var d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()}
 function yesterdayStr(){var d=new Date(Date.now()-86400000);return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()}
 function dayChanged(){
  var t=todayStr();
  if(Ld.lastDay===t)return;
  Ld.streak=(Ld.lastDay===yesterdayStr())?(Ld.streak||0)+1:1;
  Ld.lastDay=t;saveL();
 }
 function award(pts,why){
  pts=Math.max(0,Math.round(pts||0)); if(!pts)return Promise.resolve(Ld);
  dayChanged();
  Ld.pts=(Ld.pts||0)+pts; saveL(); paint();
  tok().then(function(t){
   var doc='projects/'+PRJ+'/databases/(default)/documents/zomala_users/'+A.uid;
   return fsCall(':commit',{writes:[
    {transform:{document:doc,fieldTransforms:[{fieldPath:'points',increment:{integerValue:String(pts)}}]}},
    {update:{name:doc,fields:{name:{stringValue:Ld.name||'ضيف'},streak:{integerValue:String(Ld.streak)},lastDay:{stringValue:Ld.lastDay},email:{stringValue:A.email||''}}},updateTransforms:[{fieldPath:'seen',setToServerValue:'REQUEST_TIME'}]}
   ]},t);
  }).catch(function(){});
  return Promise.resolve(Ld);
 }
 function paint(){
  var el=document.getElementById('zpW');if(!el)return;
  var ar=document.documentElement.lang!=='en';
  var _p=Number(Ld.pts||0),_s=Number(Ld.streak||0);
  if(!_p&&!_s){el.style.display='none';el.innerHTML='';return;}
  el.style.display='';
  el.innerHTML='<a href="arena.html" style="color:#fff;text-decoration:none">⭐ <b>'+Number(Ld.pts||0).toLocaleString('ar-EG')+'</b>'+(ar?' نقطة':' pts')+' · 🔥 '+(Ld.streak||0)+(ar?' يوم':'d')+'</a>';
 }
 document.addEventListener('DOMContentLoaded',function(){
  var el=document.createElement('div');el.id='zpW';
  el.style.cssText='position:fixed;bottom:10px;inset-inline-end:10px;z-index:9999;background:linear-gradient(90deg,#b8860b,#d4a017);color:#fff;border-radius:999px;padding:3px 9px;font-size:10.5px;line-height:1.4;font-family:inherit;box-shadow:0 2px 8px rgba(0,0,0,.22);direction:rtl;opacity:.92';
  document.body.appendChild(el);paint();
 });
 window.ZP={
  award:award,
  local:function(){return Ld},
  uid:function(){return A&&A.uid},
  token:tok,
  setName:function(n){Ld.name=(n||'').slice(0,30);saveL();paint();tok().then(function(t){var doc='projects/'+PRJ+'/databases/(default)/documents/zomala_users/'+A.uid;return fsCall(':commit',{writes:[{update:{name:doc,fields:{name:{stringValue:Ld.name||'ضيف'},points:{integerValue:String(Ld.pts||0)},streak:{integerValue:String(Ld.streak)},lastDay:{stringValue:Ld.lastDay}}},updateTransforms:[{fieldPath:'seen',setToServerValue:'REQUEST_TIME'}]}]},t)}).catch(function(){})},
  leaderboard:function(limit){
   return tok().then(function(t){
    var q={structuredQuery:{from:[{collectionId:'zomala_users'}],orderBy:[{field:{fieldPath:'points'},direction:'DESCENDING'}],limit:limit||20}};
    return fsCall(':runQuery',q,t).then(function(rs){
     return (rs||[]).filter(function(r){return r.document}).map(function(r){
      var f=r.document.fields||{};
      return {name:f.name?f.name.stringValue:'ضيف',points:f.points?+f.points.integerValue:0,streak:f.streak?+f.streak.integerValue:0,me:r.document.name.indexOf(A.uid)>=0};
     });
    });
   });
  },
  emailAuth:function(mode,email,pass){
   var path=mode==='up'?'accounts:signUp':'accounts:signInWithPassword';
   return fetch('https://identitytoolkit.googleapis.com/v1/'+path+'?key='+K,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({returnSecureToken:true,email:email,password:pass})}).then(function(r){return r.json()}).then(function(j){
    if(!j.idToken)throw new Error((j.error&&j.error.message)||'ERR');
    A={uid:j.localId,tok:j.idToken,rt:j.refreshToken,exp:Date.now()+(+j.expiresIn||3600)*1000-60000,email:email};saveA();return A;
   });
  }
 };
})();

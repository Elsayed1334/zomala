/* عداد الزيارات — إتقان SOCPA (Firestore REST، مشروع itqan-ifrs) */
(function(){
  if(location.hostname!=='elsayed1334.github.io')return;
  var K='AIzaSyCWFxI-jWaO6XjdHCC8AAb780wjeWThg8U',PRJ='itqan-ifrs',AK='zomala-vc-auth';
  var A=null;try{A=JSON.parse(localStorage.getItem(AK)||'null')}catch(e){A=null}
  function save(){try{if(A)localStorage.setItem(AK,JSON.stringify(A))}catch(e){}}
  function tok(){
    if(A&&Date.now()<A.exp)return Promise.resolve(A.tok);
    if(A&&A.rt){return fetch('https://securetoken.googleapis.com/v1/token?key='+K,{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:'grant_type=refresh_token&refresh_token='+encodeURIComponent(A.rt)}).then(function(r){return r.json()}).then(function(j){if(!j.id_token)throw 0;A.tok=j.id_token;A.rt=j.refresh_token;A.exp=Date.now()+(+j.expires_in||3600)*1000-60000;save();return A.tok})}
    return fetch('https://identitytoolkit.googleapis.com/v1/accounts:signUp?key='+K,{method:'POST',headers:{'Content-Type':'application/json'},body:'{"returnSecureToken":true}'}).then(function(r){return r.json()}).then(function(j){if(!j.idToken)throw 0;A={uid:j.localId,tok:j.idToken,rt:j.refreshToken,exp:Date.now()+(+j.expiresIn||3600)*1000-60000};save();return A.tok});
  }
  function fs(path,body,t){return fetch('https://firestore.googleapis.com/v1/projects/'+PRJ+'/databases/(default)/documents'+path,{method:'POST',headers:{'Content-Type':'application/json','Authorization':'Bearer '+t},body:JSON.stringify(body)}).then(function(r){return r.json()})}
  var el=document.createElement('div');
  el.style.cssText='position:fixed;bottom:14px;inset-inline-start:14px;z-index:9999;background:rgba(11,59,91,.92);color:#fff;border:1px solid rgba(255,255,255,.18);border-radius:999px;padding:7px 14px;font-size:12.5px;line-height:1.5;font-family:inherit;box-shadow:0 4px 14px rgba(0,0,0,.25);direction:rtl;display:none;backdrop-filter:blur(4px)';
  el.innerHTML='<span style="opacity:.85">👁️ إجمالي الزيارات: <b id="vcT">—</b></span><span style="margin:0 8px;opacity:.35">|</span><span style="opacity:.85">🟢 النشطون الآن: <b id="vcA">—</b></span>';
  function fmt(n){return Number(n||0).toLocaleString('ar-EG')}
  function beat(){
    tok().then(function(t){
      var writes=[
        {transform:{document:'projects/'+PRJ+'/databases/(default)/documents/zomala_stats/counter',fieldTransforms:[{fieldPath:'total',increment:{integerValue:'1'}}]}},
        {update:{name:'projects/'+PRJ+'/databases/(default)/documents/zomala_sessions/'+A.uid,fields:{u:{stringValue:A.uid}}},updateTransforms:[{fieldPath:'seen',setToServerValue:'REQUEST_TIME'}],currentDocument:{exists:false}},
        {update:{name:'projects/'+PRJ+'/databases/(default)/documents/zomala_sessions/'+A.uid,fields:{}},updateTransforms:[{fieldPath:'seen',setToServerValue:'REQUEST_TIME'}]}
      ];
      return fs(':commit',{writes:[writes[0],{update:writes[1].update,updateTransforms:writes[1].updateTransforms}]},t);
    }).catch(function(){});
  }
  function read(){
    tok().then(function(t){
      var since=new Date(Date.now()-180000).toISOString();
      var q={structuredQuery:{from:[{collectionId:'zomala_sessions'}],where:{fieldFilter:{field:{fieldPath:'seen'},op:'GREATER_THAN',value:{timestampValue:since}}},select:{fields:[{fieldPath:'u'}]}}};
      var p1=fetch('https://firestore.googleapis.com/v1/projects/'+PRJ+'/databases/(default)/documents/zomala_stats/counter',{headers:{'Authorization':'Bearer '+t}}).then(function(r){return r.json()});
      var p2=fs(':runQuery',q,t);
      return Promise.all([p1,p2]).then(function(rs){
        var tot=rs[0]&&rs[0].fields&&rs[0].fields.total?rs[0].fields.total.integerValue:0;
        var act=(rs[1]||[]).filter(function(x){return x.document}).length;
        document.getElementById('vcT').textContent=fmt(tot);
        document.getElementById('vcA').textContent=fmt(act);
        el.style.display='block';
      });
    }).catch(function(){el.style.display='none'});
  }
  function start(){document.body.appendChild(el);beat();read();setInterval(beat,60000);setInterval(read,30000)}
  if(document.body)start();else document.addEventListener('DOMContentLoaded',start);
})();

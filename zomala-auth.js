/* إتقان SOCPA — حسابات: تسجيل بالإيميل + Google، ومزامنة التقدم (Firebase REST، مشروع itqan-ifrs) */
(function(){
 if(location.hostname!=='elsayed1334.github.io'&&location.hostname!=='localhost')return;
 var K='AIzaSyCWFxI-jWaO6XjdHCC8AAb780wjeWThg8U',PRJ='itqan-ifrs';
 var AK='zomala-vc-auth',LK='zomala-zp-local',PK='zomala-progress-v1';
 var CID='270743202291-s9aovkdugp269eb92dg2fdu6j9pg4rki.apps.googleusercontent.com';
 var A=null;try{A=JSON.parse(localStorage.getItem(AK)||'null')}catch(e){A=null}
 // جلسة شبكة إتقان المشتركة (كويز + SOCPA على نفس الأصل، وأي حساب داخل من إتقان IFRS)
 if(!A&&window.NET){var n0=NET.get();if(n0&&n0.rt){A={uid:n0.uid,email:n0.email,tok:n0.tok,rt:n0.rt,exp:n0.exp,ver:n0.ver}}}
 function saveA(){try{if(A)localStorage.setItem(AK,JSON.stringify(A));else localStorage.removeItem(AK)}catch(e){}
  try{if(window.NET){if(A&&A.rt)NET.set({uid:A.uid,email:A.email,tok:A.tok,rt:A.rt,exp:A.exp,ver:A.ver,src:'socpa'});else NET.clear()}}catch(e){}}
 function ar(){return document.documentElement.lang!=='en'}
 function pick(a,e){return ar()?a:e}
 function toast(msg){try{var d=document.createElement('div');d.style.cssText='position:fixed;bottom:64px;inset-inline-start:50%;transform:translateX(-50%);background:#0b3b5b;color:#fff;padding:10px 18px;border-radius:12px;z-index:10001;font-size:14px;box-shadow:0 4px 14px rgba(0,0,0,.3);max-width:90vw';d.textContent=msg;document.body.appendChild(d);setTimeout(function(){d.remove()},5000)}catch(e){}}
 var MSG={EMAIL_EXISTS:['الإيميل مسجل قبل كده، سجّل دخول','Email already registered, sign in'],INVALID_LOGIN_CREDENTIALS:['الإيميل أو كلمة السر غلط','Wrong email or password'],WEAK_PASSWORD:['كلمة السر ضعيفة (6 حروف على الأقل)','Weak password (min 6 characters)'],INVALID_EMAIL:['الإيميل غير صحيح','Invalid email'],TOO_MANY_ATTEMPTS_TRY_LATER:['محاولات كتير، جرب بعد شوية','Too many attempts, try later'],MISSING_PASSWORD:['اكتب كلمة السر','Enter a password']};
 function emsg(m){var k=String(m||'').split(' ')[0],v=MSG[k];return v?pick(v[0],v[1]):pick('حصل خطأ، جرب تاني','Something went wrong, try again')+' ('+k+')'}
 function idt(path,body){return fetch('https://identitytoolkit.googleapis.com/v1/'+path+'?key='+K,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}).then(function(r){return r.json().then(function(j){if(!r.ok)throw new Error((j.error&&j.error.message)||'ERR');return j})})}
 function setAuth(j){A=Object.assign(A||{},{email:j.email||(A&&A.email),uid:j.localId||(A&&A.uid),tok:j.idToken,rt:j.refreshToken,exp:Date.now()+(+j.expiresIn||3600)*1000-60000,ver:A&&A.ver});saveA()}
 function tok(f){
  if(!A)return Promise.resolve(null);
  if(!f&&Date.now()<A.exp)return Promise.resolve(A.tok);
  return fetch('https://securetoken.googleapis.com/v1/token?key='+K,{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:'grant_type=refresh_token&refresh_token='+encodeURIComponent(A.rt)}).then(function(r){return r.json()}).then(function(j){if(!j.id_token)throw new Error('REFRESH');A.tok=j.id_token;A.rt=j.refresh_token;A.exp=Date.now()+(+j.expires_in||3600)*1000-60000;saveA();return A.tok});
 }
 function checkVer(){return tok(true).then(function(t){return idt('accounts:lookup',{idToken:t})}).then(function(j){var u=j.users&&j.users[0];A.ver=!!(u&&(u.emailVerified||u.providerUserInfo&&u.providerUserInfo.some(function(p){return p.providerId==='google.com'})));saveA();return A.ver}).catch(function(){return A&&A.ver})}
 function DOC(){return 'https://firestore.googleapis.com/v1/projects/'+PRJ+'/databases/(default)/documents/zomala_users/'+A.uid}
 function ldGet(){try{return JSON.parse(localStorage.getItem(LK)||'null')||{}}catch(e){return{}}}
 function ldSet(d){try{localStorage.setItem(LK,JSON.stringify(d))}catch(e){}}
 function pgGet(){try{return JSON.parse(localStorage.getItem(PK)||'{}')}catch(e){return{}}}
 function pgSet(d){try{localStorage.setItem(PK,JSON.stringify(d))}catch(e){}}
 function pull(){
  if(!A||!A.email)return Promise.resolve();
  return tok().then(function(t){return fetch(DOC(),{headers:{Authorization:'Bearer '+t}})}).then(function(r){
   if(r.status===404)return null;return r.json();
  }).then(function(j){
   if(!j||!j.fields)return;
   var f=j.fields;
   var rp=f.points?+f.points.integerValue:0, rs=f.streak?+f.streak.integerValue:0;
   var Ld=ldGet(),changed=false;
   if(rp>(Ld.pts||0)){Ld.pts=rp;changed=true}
   if(rs>(Ld.streak||0)){Ld.streak=rs;changed=true}
   if(f.name&&f.name.stringValue&&f.name.stringValue!==Ld.name){Ld.name=f.name.stringValue;changed=true}
   if(changed)ldSet(Ld);
   if(f.data&&f.data.stringValue){
    var rem={};try{rem=JSON.parse(f.data.stringValue)}catch(e){}
    var loc=pgGet(),m=false;
    Object.keys(rem).forEach(function(sid){loc[sid]=loc[sid]||{};Object.keys(rem[sid]||{}).forEach(function(k){if(rem[sid][k]&&!loc[sid][k]){loc[sid][k]=true;m=true}})});
    if(m)pgSet(loc);
   }
   // لو المحلي أكتر من البعيد (نقاط اتكسبت قبل تسجيل الدخول) ارفعه
   if((Ld.pts||0)>rp)push(true);
  }).catch(function(){});
 }
 var pt=null;
 function pushNow(withPts){
  if(!A||!A.email)return Promise.resolve();
  return tok().then(function(t){
   var Ld=ldGet();
   var fields={email:{stringValue:A.email},name:{stringValue:Ld.name||'ضيف'},data:{stringValue:JSON.stringify(pgGet())},updated:{integerValue:String(Date.now())}};
   if(withPts){fields.points={integerValue:String(Ld.pts||0)};fields.streak={integerValue:String(Ld.streak||0)};fields.lastDay={stringValue:Ld.lastDay||''}}
   return fetch(DOC(),{method:'PATCH',headers:{Authorization:'Bearer '+t,'Content-Type':'application/json'},body:JSON.stringify({fields:fields})});
  }).catch(function(){});
 }
 function push(withPts){
  if(!A||!A.email)return;
  clearTimeout(pt);
  pt=setTimeout(function(){pushNow(withPts)},1200);
 }
 // Google OAuth redirect مباشر (من غير firebaseapp handler)
 function gsign(){
  var nc=Math.random().toString(36).slice(2)+Date.now().toString(36);
  try{sessionStorage.setItem('zomala-gnonce',nc)}catch(e){}
  location.href='https://accounts.google.com/o/oauth2/v2/auth?client_id='+CID+'&redirect_uri='+encodeURIComponent('https://elsayed1334.github.io/zomala/')+'&response_type=id_token&scope=openid%20email%20profile&nonce='+nc+'&prompt=select_account';
 }
 // استقبال الرجوع من Google
 (function(){
  try{
   var h=new URLSearchParams(location.hash.slice(1)),idtok=h.get('id_token');
   if(!idtok)return;
   history.replaceState(null,'',location.pathname+location.search);
   var pl=JSON.parse(atob(idtok.split('.')[1].replace(/-/g,'+').replace(/_/g,'/')));
   var stt=new URLSearchParams(location.search).get('state')||'';
   if(!pl.nonce||(pl.nonce!==sessionStorage.getItem('zomala-gnonce')&&pl.nonce!==stt)){toast(pick('تعذر تسجيل الدخول بـ Google','Google sign-in failed'));return}
   sessionStorage.removeItem('zomala-gnonce');
   idt('accounts:signInWithIdp',{postBody:'id_token='+encodeURIComponent(idtok)+'&providerId=google.com',requestUri:'https://elsayed1334.github.io/zomala/',returnSecureToken:true}).then(function(j){
    A=null;setAuth(j);A.ver=true;saveA();
    var isPop=!!window.opener&&!!stt;
    pull().then(function(){return pushNow(true)}).then(function(){
      if(isPop){try{window.opener.postMessage({type:'itqan-net',email:A.email},location.origin)}catch(e){};try{window.close()}catch(e){};return}
      toast(pick('تم تسجيل الدخول بـ Google ✅','Signed in with Google ✅'));location.reload()
    });
   }).catch(function(x){toast(emsg(x.message))});
  }catch(e){}
 })();
 // واجهة الحساب (مودال)
 function modal(html){
  close();
  var ov=document.createElement('div');ov.id='zauthOv';
  ov.style.cssText='position:fixed;inset:0;background:rgba(0,0,0,.5);z-index:10000;display:flex;align-items:center;justify-content:center;padding:16px';
  var card=document.createElement('div');
  card.style.cssText='background:var(--card,#fff);color:inherit;border-radius:16px;padding:20px;max-width:380px;width:100%;box-shadow:0 8px 30px rgba(0,0,0,.35);max-height:88vh;overflow:auto';
  card.innerHTML=html;
  ov.appendChild(card);
  ov.addEventListener('click',function(e){if(e.target===ov)close()});
  document.body.appendChild(ov);
  return card;
 }
 function close(){var o=document.getElementById('zauthOv');if(o)o.remove()}
 function inp(id,type,ph,ac){return '<input id="'+id+'" type="'+type+'" dir="ltr" placeholder="'+ph+'" autocomplete="'+ac+'" style="width:100%;box-sizing:border-box;padding:12px;margin:6px 0;border-radius:10px;border:1px solid #ccc;font-size:16px;background:var(--bg,#fff);color:inherit">'}
 function btn(id,txt,style){return '<button id="'+id+'" style="width:100%;padding:12px;margin:6px 0;border-radius:10px;border:0;font-size:15px;font-weight:700;cursor:pointer;'+style+'">'+txt+'</button>'}
 function accView(msg){
  var b;
  if(A&&A.email){
   b='<p style="margin:2px 0 10px;font-weight:700;font-size:16px">'+pick('حساب واحد لكل شبكة إتقان','One account for the whole Itqan network')+'</p>'
    +'<label style="font-size:13.5px;opacity:.8">'+pick('الاسم (يظهر للمنافسين)','Name (visible to others)')+'</label>'
    +inp('zaname','text',pick('اسمك','Your name'),'name')
    +btn('zasvname',pick('حفظ الاسم','Save name'),'background:#eef3f7;color:#0b3b5b')
    +'<p style="margin:4px 0">'+pick('مسجّل بـ','Signed in as')+': <b dir="ltr">'+String(A.email).replace(/[&<>"]/g,'')+'</b>'+(A.ver?' ✅':'')+'</p><p style="opacity:.8;font-size:13.5px">'+pick('تقدمك (النقاط + المواضيع المنجزة) بيتزامن على أي جهاز بنفس الحساب.','Your progress (points + done topics) syncs across devices on this account.')+'</p>'
    +(A.ver?'':'<p style="font-size:13.5px;color:#b8860b">'+pick('بعتنا لينك تفعيل على إيميلك — فعّله في أي وقت.','We sent a verification link to your email — verify anytime.')+'</p>'+btn('zare','✉️ '+pick('ابعت اللينك تاني','Resend link'),'background:#eef3f7;color:#0b3b5b')+btn('zach','✅ '+pick('أنا فعّلت','I verified'),'background:#0e7c7b;color:#fff'))
    +btn('zasy','🔄 '+pick('زامن دلوقتي','Sync now'),'background:#b8860b;color:#fff')
    +btn('zaout',pick('تسجيل الخروج','Sign out'),'background:transparent;color:inherit;border:1px solid #999');
  }else{
   b='<p style="margin:2px 0 8px;font-weight:700;font-size:16px">'+pick('حساب واحد لكل شبكة إتقان','One account for the whole Itqan network')+'</p><p style="margin:4px 0 10px">'+pick('سجّل بإيميلك أو Google علشان تحفظ نقاطك وتقدمك وتفتحه من أي جهاز.','Register with your email or Google to keep your points and progress on any device.')+'</p>'
    +inp('zae','email','Email','email')+inp('zap','password',pick('كلمة السر (6+ حروف)','Password (6+ chars)'),'current-password')
    +btn('zars','📝 '+pick('إنشاء حساب','Register'),'background:#b8860b;color:#fff')
    +btn('zali','🔑 '+pick('تسجيل دخول','Sign in'),'background:#0b3b5b;color:#fff')
    +(location.hostname==='elsayed1334.github.io'?btn('zagg','🔵 '+pick('المتابعة بـ Google','Continue with Google'),'background:#fff;color:#1f1f1f;border:1px solid #dadce0'):'')
    +(window.NET?btn('zagf','🔗 '+pick('الدخول بحساب إتقان IFRS','Sign in with your Itqan IFRS account'),'background:#eef3f7;color:#0b3b5b'):'')
    +btn('zaguest','👤 '+pick('المتابعة كضيف — من غير تسجيل','Continue as guest — no sign-up'),'background:transparent;color:inherit;border:1px solid #999')
    +btn('zafp',pick('نسيت كلمة السر؟','Forgot password?'),'background:transparent;color:inherit;font-weight:400;font-size:13.5px');
  }
  b+='<p style="margin:14px 0 0;font-size:13px;opacity:.75;text-align:center">'+pick('مواقع شبكة إتقان','Itqan network')+': <a href="https://itqan-ifrs.com/">IFRS</a> · <a href="https://elsayed1334.github.io/zomala/">SOCPA</a> · <a href="https://elsayed1334.github.io/itqan-quiz/">Quiz</a></p>';
  b+='<p id="zam" style="opacity:.8;font-size:13.5px;min-height:1em">'+(msg||'')+'</p>';
  var card=modal('<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px"><b style="font-size:17px">👤 '+pick('الحساب','Account')+'</b><button id="zax" style="background:none;border:0;font-size:20px;cursor:pointer;color:inherit">✕</button></div>'+b);
  var m=function(t){var e=card.querySelector('#zam');if(e)e.textContent=t};
  var wrap=function(sel,fn){var e=card.querySelector(sel);if(e)e.onclick=function(){e.disabled=true;Promise.resolve().then(fn).catch(function(x){m(emsg(x.message))}).then(function(){e.disabled=false})}};
  var x=card.querySelector('#zax');x.onclick=close;
  var cred=function(){return {email:card.querySelector('#zae').value.trim(),password:card.querySelector('#zap').value}};
  wrap('#zars',function(){var c=cred();return idt('accounts:signUp',Object.assign({returnSecureToken:true},c)).then(function(j){A=null;setAuth(j);A.ver=false;saveA();return idt('accounts:sendOobCode',{requestType:'VERIFY_EMAIL',idToken:j.idToken}).catch(function(){})}).then(function(){close();toast(pick('تم إنشاء حسابك ✅ بعتنا لينك التفعيل على إيميلك','Account created ✅ Verification link sent'));pushNow(true).then(function(){location.reload()})})});
  wrap('#zali',function(){var c=cred();return idt('accounts:signInWithPassword',Object.assign({returnSecureToken:true},c)).then(function(j){A=null;setAuth(j);saveA();return checkVer().then(function(){return pull()}).then(function(){return pushNow(true)}).then(function(){close();toast(pick('تم تسجيل الدخول ✅','Signed in ✅'));location.reload()})})});
  wrap('#zagg',function(){gsign()});
  wrap('#zagf',function(){return NET.goIfrs('')});
  var nEl=card.querySelector('#zaname');if(nEl)nEl.value=(ldGet().name||'');
  wrap('#zasvname',function(){var v=(card.querySelector('#zaname').value||'').trim().slice(0,20);var d=ldGet();d.name=v;ldSet(d);push(true);m(pick('تم حفظ الاسم ✅','Name saved ✅'))});
  wrap('#zaguest',function(){close();toast(pick('تمام، أنت داخل كضيف — تقدّمك محفوظ على الجهاز ده','You are in as a guest — progress is saved on this device'));return Promise.resolve()});
  wrap('#zafp',function(){var e=card.querySelector('#zae').value.trim();return idt('accounts:sendOobCode',{requestType:'PASSWORD_RESET',email:e}).then(function(){m(pick('بعتنا لينك تغيير كلمة السر','Password reset link sent'))})});
  wrap('#zare',function(){return tok().then(function(t){return idt('accounts:sendOobCode',{requestType:'VERIFY_EMAIL',idToken:t})}).then(function(){m(pick('اتبعت تاني','Sent again'))})});
  wrap('#zach',function(){return checkVer().then(function(v){if(v){return pull().then(function(){accView(pick('تم التفعيل ✅','Verified ✅'))})}m(pick('لسه ما اتفعلش، اضغط اللينك في الإيميل','Not verified yet, tap the link in the email'))})});
  wrap('#zasy',function(){return pull().then(function(){push(true);m(pick('اتزامن ✅','Synced ✅'))})});
  var o=card.querySelector('#zaout');if(o)o.onclick=function(){A=null;saveA();close();toast(pick('تم تسجيل الخروج','Signed out'));setTimeout(function(){location.reload()},600)};
 }
 document.addEventListener('DOMContentLoaded',function(){
  if(!A&&window.NET&&!sessionStorage.getItem('netadopt')){
   NET.boot().then(function(s){
    if(!s||!s.rt||A)return;
    A={uid:s.uid,email:s.email,tok:s.tok,rt:s.rt,exp:s.exp,ver:s.ver};saveA();
    try{sessionStorage.setItem('netadopt','1')}catch(e){}
    toast(pick('دخلت بحساب شبكة إتقان: '+(s.email||''),'Signed in with your Itqan account: '+(s.email||'')));
    setTimeout(function(){location.reload()},900);
   }).catch(function(){});
  }
  var b=document.getElementById('zacc');
  if(b){
   b.onclick=accView.bind(null,'');
   if(A&&A.email)b.textContent='✅';
  }
  // مزامنة في الخلفية عند فتح الصفحة
  if(A&&A.email){
   if(!A.ver)checkVer();
   pull();
  }
 });
 window.ZAUTH={push:push,pull:pull,signed:function(){return !!(A&&A.email)}};
})();

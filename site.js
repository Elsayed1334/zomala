(function(){var q='';try{q=new URLSearchParams(location.search).get('lang')||''}catch(e){}
var L=(q==='en'||q==='ar')?q:(localStorage.getItem('zomala-lang')||((navigator.language||'ar').slice(0,2)==='en'?'en':'ar'));
function set(l){L=l;document.documentElement.lang=l;document.documentElement.dir=l==='ar'?'rtl':'ltr';localStorage.setItem('zomala-lang',l);var b=document.getElementById('lg');if(b)b.textContent=l==='ar'?'English':'عربي';var t=document.querySelector('title[data-ar]');if(t)document.title=t.getAttribute('data-'+l)}
set(L);document.addEventListener('DOMContentLoaded',function(){set(L);var b=document.getElementById('lg');if(b)b.onclick=function(){set(L==='ar'?'en':'ar');if(window.zcdRender)window.zcdRender()}})})();
/* SOCPA fellowship countdown. Sources: SOCPA applying page + official 2026-27 calendar. */
window.ZOMALA_EXAM={
  date:'2026-12-20',
  session:{ar:'الدورة الرابعة 2026 (20 – 23 ديسمبر)',en:'Session 4 of 2026 (Dec 20-23)'},
  regClosed:{ar:'التسجيل لهذه الدورة أُغلق',en:'registration closed'},
  next:{date:'2027-02-04',ar:'التسجيل القادم: 4 – 13 فبراير 2027 لاختبار 21 – 24 مارس 2027',en:'Next registration: Feb 4-13, 2027 for the Mar 21-24, 2027 exam'},
  src:'https://socpa.org.sa/Socpa/Technical-Resources/Professional-Tests/Applying.aspx'
};
window.zcdRender=function(){
  var el=document.getElementById('zcd');if(!el)return;
  var L=document.documentElement.lang||'ar';
  var X=window.ZOMALA_EXAM;
  var days=Math.max(0,Math.ceil((new Date(X.date+'T08:00:00')-new Date())/86400000));
  var line1=days===0
    ?(L==='ar'?'🎓 الاختبار اليوم — بالتوفيق!':'🎓 Exam day — good luck!')
    :(L==='ar'?('⏳ فاضل '+days+' يوم على اختبار الزمالة — '+X.session.ar+' ('+X.regClosed.ar+')'):('⏳ '+days+' days to the fellowship exam — '+X.session.en+' ('+X.regClosed.en+')'));
  var ndays=Math.max(0,Math.ceil((new Date(X.next.date+'T08:00:00')-new Date())/86400000));
  var line2=(L==='ar'?('📝 '+X.next.ar+' — فاضل '+ndays+' يوم على فتح التسجيل'):('📝 '+X.next.en+' — '+ndays+' days until registration opens'))+' ↗';
  el.querySelector('b').textContent=line1;
  var s=el.querySelector('small');if(!s){s=document.createElement('small');s.style.cssText='display:block;font-size:12px;margin-top:3px;font-weight:normal';el.appendChild(s)}
  s.textContent=line2;
  el.href=X.src;el.target='_blank';el.rel='noopener';
  el.dir=L==='ar'?'rtl':'ltr';
};
document.addEventListener('DOMContentLoaded',window.zcdRender);

/* dark mode toggle */
document.addEventListener('DOMContentLoaded',function(){
 var b=document.getElementById('dmt');if(!b)return;
 var sync=function(){b.textContent=document.documentElement.dataset.theme==='dark'?'☀️':'🌙'};
 sync();
 b.onclick=function(){
  var d=document.documentElement.dataset.theme==='dark';
  if(d){delete document.documentElement.dataset.theme}else{document.documentElement.dataset.theme='dark'}
  try{localStorage.setItem('zomala-theme',d?'light':'dark')}catch(e){}
  sync();
 };
});

/* grouped nav menu toggle */
document.addEventListener('DOMContentLoaded',function(){
 var b=document.getElementById('navbtn'),m=document.getElementById('navmenu');if(!b||!m)return;
 b.onclick=function(e){e.stopPropagation();m.classList.toggle('open')};
 document.addEventListener('click',function(e){if(m.classList.contains('open')&&!m.contains(e.target))m.classList.remove('open')});
 document.addEventListener('keydown',function(e){if(e.key==='Escape')m.classList.remove('open')});
});

(function(){var q='';try{q=new URLSearchParams(location.search).get('lang')||''}catch(e){}
var L=(q==='en'||q==='ar')?q:(localStorage.getItem('zomala-lang')||((navigator.language||'ar').slice(0,2)==='en'?'en':'ar'));
function set(l){L=l;document.documentElement.lang=l;document.documentElement.dir=l==='ar'?'rtl':'ltr';localStorage.setItem('zomala-lang',l);var b=document.getElementById('lg');if(b)b.textContent=l==='ar'?'English':'عربي';var t=document.querySelector('title[data-ar]');if(t)document.title=t.getAttribute('data-'+l)}
set(L);document.addEventListener('DOMContentLoaded',function(){set(L);var b=document.getElementById('lg');if(b)b.onclick=function(){set(L==='ar'?'en':'ar');if(window.zcdRender)window.zcdRender()}})})();
/* SOCPA fellowship exam countdown. Update ZOMALA_EXAM when SOCPA announces the next session (2027 sessions not yet announced). */
window.ZOMALA_EXAM={date:'2026-12-20',session:{ar:'الدورة الرابعة 2026',en:'Session 4 of 2026'},approx:false};
window.zcdRender=function(){
  var el=document.getElementById('zcd');if(!el)return;
  var L=document.documentElement.lang||'ar';
  var days=Math.max(0,Math.ceil((new Date(window.ZOMALA_EXAM.date+'T08:00:00')-new Date())/86400000));
  var txt=days===0
    ?(L==='ar'?'🎓 الاختبار اليوم — بالتوفيق!':'🎓 Exam day — good luck!')
    :(L==='ar'?('⏳ فاضل '+days+' يوم على اختبار الزمالة — '+window.ZOMALA_EXAM.session.ar):('⏳ '+days+' days to the fellowship exam — '+window.ZOMALA_EXAM.session.en));
  el.querySelector('b').textContent=txt;
  el.dir=L==='ar'?'rtl':'ltr';
};
document.addEventListener('DOMContentLoaded',window.zcdRender);

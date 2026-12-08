/* تتبع تقدم المذاكرة — يحفظ محليًا على جهاز المستخدم */
(function(){
 var KEY='zomala-progress-v1';
 function load(){try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return{}}}
 function save(d){try{localStorage.setItem(KEY,JSON.stringify(d))}catch(e){}try{if(window.ZAUTH)window.ZAUTH.push()}catch(e){}}
 document.addEventListener('DOMContentLoaded',function(){
  var L=(document.documentElement.lang==='en')?'en':'ar';
  var m=location.pathname.match(/explain-([a-z]+)\.html/);
  if(m){
    var sid=m[1],cards=document.querySelectorAll('.card[id^="t"]');
    if(cards.length){
      var d=load(); d[sid]=d[sid]||{};
      var main=document.querySelector('main');
      var bar=document.createElement('div');bar.className='card';bar.style.background='#f4fbfa';
      main.insertBefore(bar,main.children[2]||null);
      function render(){
        var done=Object.keys(d[sid]).filter(function(k){return d[sid][k]}).length;
        var pct=Math.round(done/cards.length*100);
        bar.innerHTML='<b>'+(L==='ar'?'📊 تقدمك في هذه المادة:':'📊 Your progress in this subject:')+'</b> '+done+' / '+cards.length+' ('+pct+'%)<div style="background:#e5eef5;border-radius:8px;height:10px;margin-top:6px"><div style="background:#0e7c7b;height:10px;border-radius:8px;width:'+pct+'%"></div></div>';
      }
      cards.forEach(function(c){
        var h=c.querySelector('h2'); if(!h)return;
        var btn=document.createElement('button');
        btn.style.cssText='font:inherit;font-size:12.5px;padding:4px 10px;border-radius:8px;border:1px solid #0e7c7b55;background:#fff;cursor:pointer;margin-inline-start:10px';
        function paint(){var ok=!!d[sid][c.id];btn.textContent=ok?(L==='ar'?'✅ تمت مذاكرته':'✅ Done'):(L==='ar'?'☐ علّم كمُنجز':'☐ Mark done');btn.style.background=ok?'#e8f6f3':'#fff'}
        btn.onclick=function(){d[sid][c.id]=!d[sid][c.id];save(d);paint();render()};
        paint(); h.appendChild(btn);
      });
      render();
    }
  }
  if(location.pathname.indexOf('subjects.html')>=0){
    var d=load();
    document.querySelectorAll('a[href^="subj-"]').forEach(function(a){
      var mm=(a.getAttribute('href')||'').match(/subj-([a-z]+)\.html/); if(!mm)return;
      var sid=mm[1],card=a.closest('.card'); if(!card||card.querySelector('.zp'))return;
      var tot=(window.ZTOPICS&&window.ZTOPICS[sid])||0; if(!tot)return;
      var done=d[sid]?Object.keys(d[sid]).filter(function(k){return d[sid][k]}).length:0;
      var pct=Math.round(done/tot*100);
      var p=document.createElement('p');p.className='zp';p.style.cssText='font-size:12.5px;margin:4px 0';
      p.innerHTML=(L==='ar'?'تقدمك في الشرح: ':'Explainer progress: ')+done+'/'+tot+' ('+pct+'%)<div style="background:#e5eef5;border-radius:6px;height:7px;margin-top:3px"><div style="background:#0e7c7b;height:7px;border-radius:6px;width:'+pct+'%"></div></div>';
      card.appendChild(p);
    });
  }
 });
})();

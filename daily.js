/* سؤال اليوم — deterministic per Riyadh date. MUST match the Telegram worker's algorithm. */
window.ZDAILY=(function(){
  function ds(){var n=new Date();var r=new Date(n.getTime()+(n.getTimezoneOffset()+180)*60000);
    return r.getFullYear()+'-'+(r.getMonth()+1)+'-'+r.getDate()}
  var d=ds(),h=7;for(var i=0;i<d.length;i++)h=(h*31+d.charCodeAt(i))|0;
  var qs=window.ZDATA.qs,q=qs[(h>>>0)%qs.length];
  return {date:d,q:q};
})();

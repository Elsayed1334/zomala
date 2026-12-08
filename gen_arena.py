# -*- coding: utf-8 -*-
import sys; sys.path.insert(0,'/downloads/zomala')
from shared import HEAD,FOOT
ld='<script src="zomala-data.js?v=5"></script><script src="points.js?v=1"></script>'
body='''<main><h1><span class="ar">🏆 ساحة التحدي</span><span class="en">🏆 Challenge arena</span></h1>
<p class="ar">تحديات ونقاط وتحفيز يومي: تحدي يومي بنقاط مضاعفة، امتحان مختلط من كل المواد، امتحان بالوقت، مراجعة نقاط ضعفك، تحدي أصحابك، ولوحة المتصدرين. النقاط تنحفظ على جهازك وتتزامن مع حسابك.</p>
<p class="en">Daily challenge with double points, mixed and timed exams, weak-point review, friend challenges and a leaderboard. Points save locally and sync to your account.</p>
<div class="card" id="accbox" style="background:#f4fbfa">
 <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center">
  <span style="font-size:20px">👤</span>
  <span id="accstat" style="font-size:14px"></span>
  <input id="accname" placeholder="اسمك للمتصدرين" style="font:inherit;font-size:13.5px;padding:6px 10px;border:1px solid #0b3b5b33;border-radius:8px;max-width:150px">
  <button id="accnamesave" class="btn w" style="font-size:13px;padding:6px 12px"><span class="ar">حفظ الاسم</span><span class="en">Save name</span></button>
  <span style="flex:1"></span>
  <button id="accemailbtn" class="btn w" style="font-size:13px;padding:6px 12px">✉️ <span class="ar">دخول بالإيميل (اختياري)</span><span class="en">Email sign-in (optional)</span></button>
 </div>
 <div id="accemailform" style="display:none;margin-top:10px;border-top:1px dashed #0b3b5b22;padding-top:10px">
  <div style="display:flex;flex-wrap:wrap;gap:8px">
   <input id="accemail" type="email" placeholder="email@example.com" style="font:inherit;font-size:13.5px;padding:6px 10px;border:1px solid #0b3b5b33;border-radius:8px">
   <input id="accpass" type="password" placeholder="كلمة سر 6+ أحرف" style="font:inherit;font-size:13.5px;padding:6px 10px;border:1px solid #0b3b5b33;border-radius:8px">
   <button id="accup" class="btn g" style="font-size:13px;padding:6px 14px"><span class="ar">حساب جديد</span><span class="en">Sign up</span></button>
   <button id="accin" class="btn w" style="font-size:13px;padding:6px 14px"><span class="ar">دخول</span><span class="en">Sign in</span></button>
  </div>
  <p style="font-size:12.5px;color:#5b7186;margin:6px 0 0"><span class="ar">الحساب يحفظ نقاطك عبر أجهزتك. بدونه تلعب كضيف وتنحفظ نقاطك على هذا الجهاز.</span><span class="en">An account syncs points across devices; as a guest points stay on this device.</span></p>
 </div>
</div>
<div class="grid" id="modes" style="margin-top:14px">
 <div class="card" style="text-align:center"><div style="font-size:34px">🎯</div><h3><span class="ar">التحدي اليومي</span><span class="en">Daily challenge</span></h3><p class="ar" style="font-size:13.5px">10 أسئلة جديدة كل يوم — نقاط مضاعفة 2x</p><button class="btn g" data-m="daily"><span class="ar">ابدأ</span><span class="en">Start</span></button><p id="dailystat" style="font-size:12.5px;color:#0e7c7b;font-weight:700"></p></div>
 <div class="card" style="text-align:center"><div style="font-size:34px">🎲</div><h3><span class="ar">امتحان مختلط</span><span class="en">Mixed exam</span></h3><p class="ar" style="font-size:13.5px">20 سؤالًا من كل المواد الست</p><button class="btn g" data-m="mixed"><span class="ar">ابدأ</span><span class="en">Start</span></button></div>
 <div class="card" style="text-align:center"><div style="font-size:34px">⏱️</div><h3><span class="ar">امتحان بالوقت</span><span class="en">Timed exam</span></h3><p class="ar" style="font-size:13.5px">20 سؤالًا في 20 دقيقة</p><button class="btn g" data-m="timed"><span class="ar">ابدأ</span><span class="en">Start</span></button></div>
 <div class="card" style="text-align:center"><div style="font-size:34px">🩹</div><h3><span class="ar">نقاط الضعف</span><span class="en">Weak points</span></h3><p class="ar" style="font-size:13.5px">أسئلة غلطت فيها قبل كده — أجبها صح لترفعها</p><button class="btn g" data-m="weak"><span class="ar">راجع</span><span class="en">Review</span></button><p id="weakstat" style="font-size:12.5px;color:#c0392b;font-weight:700"></p></div>
 <div class="card" style="text-align:center"><div style="font-size:34px">🤝</div><h3><span class="ar">تحدي صديق</span><span class="en">Friend challenge</span></h3><p class="ar" style="font-size:13.5px">نفس الـ10 أسئلة — ابعت الرابط وشوف مين يجيب أعلى</p><button class="btn g" data-m="friend"><span class="ar">أنشئ تحديًا</span><span class="en">Create challenge</span></button></div>
 <div class="card" style="text-align:center"><div style="font-size:34px">🏅</div><h3><span class="ar">لوحة المتصدرين</span><span class="en">Leaderboard</span></h3><p class="ar" style="font-size:13.5px">أعلى 20 محاسبًا نقاطًا</p><button class="btn w" id="lbbtn"><span class="ar">عرض</span><span class="en">View</span></button></div>
</div>
<div id="lb" style="display:none" class="card"></div>
<div id="quiz" style="display:none" class="card">
 <div style="display:flex;justify-content:space-between;font-weight:800;color:#0b3b5b;flex-wrap:wrap;gap:6px"><span id="qprog"></span><span id="qtimer" style="color:#c0392b"></span></div>
 <h3 id="qq" style="margin:12px 0"></h3><div id="qopts"></div>
 <p id="qexp" style="display:none;background:#e8f6f3;border-radius:8px;padding:8px 12px;font-size:14px"></p>
 <button class="btn g" id="qnext" style="margin-top:10px;display:none"><span class="ar">التالي</span><span class="en">Next</span></button>
</div>
<div id="qdone" style="display:none" class="card"></div>
<div class="card" style="margin-top:16px"><h3>🗨️ <span class="ar">الشات المباشر — مجتمع الزمالة</span><span class="en">Live chat — fellowship community</span></h3>
 <p class="ar" style="font-size:13px;color:#5b7186">دردشة مفتوحة لكل المذاكرين — باسمك المستعار فقط. مساحة محترمة: أي إساءة اضغط «إبلاغ». التحديث كل 10 ثوانٍ.</p>
 <div id="chatlist" style="max-height:320px;overflow-y:auto;border:1px solid #0b3b5b18;border-radius:10px;padding:4px 12px;margin-bottom:10px;background:#fff"></div>
 <div style="display:flex;gap:8px"><input id="chattext" maxlength="200" placeholder="اكتب رسالتك..." style="flex:1;font:inherit;font-size:14px;padding:8px 12px;border:1px solid #0b3b5b33;border-radius:8px"><button id="chatsend" class="btn g" style="font-size:14px;padding:8px 16px"><span class="ar">أرسل</span><span class="en">Send</span></button></div>
</div>
<div class="card" style="margin-top:16px"><h3>💬 <span class="ar">مجتمع المحاسبين — أسئلة ونقاش</span><span class="en">Accountants community — Q&amp;A wall</span></h3>
 <p class="ar" style="font-size:13px;color:#5b7186">اسأل سؤالًا محاسبيًا أو شارك معلومة. مساحة محترمة: أي محتوى مسيء اضغط «إبلاغ» بجواره.</p>
 <div style="display:flex;gap:8px;margin-bottom:10px"><input id="wtext" placeholder="اكتب سؤالك أو مشاركتك..." style="flex:1;font:inherit;font-size:14px;padding:8px 12px;border:1px solid #0b3b5b33;border-radius:8px"><button id="wpost" class="btn g" style="font-size:14px;padding:8px 16px"><span class="ar">انشر</span><span class="en">Post</span></button></div>
 <div id="wlist"></div>
</div></main>
<script src="arena.js?v=2"></script><script src="chat.js?v=1"></script>'''
open('arena.html','w',encoding='utf-8').write(HEAD('arena.html','ساحة التحدي — نقاط وتحديات ومتصدرون | إتقان SOCPA','Challenge arena — points, challenges, leaderboard | Itqan SOCPA','تحديات يومية وامتحانات مختلطة وبالوقت ونقاط ومتصدرون لزمالة الهيئة','Daily challenges, mixed and timed exams, points and leaderboard for SOCPA fellowship',ld)+body+FOOT)
print('arena.html done')

# -*- coding: utf-8 -*-
import json
from data import SUBJ,BANK
CANON='https://elsayed1334.github.io/zomala/'
def HEAD(path,ta,te,da,de,ld=''):
    return '''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title data-ar="'''+ta+'" data-en="'+te+'">'+ta+'''</title>
<meta name="description" content="'''+da+' | '+de+'''">
<link rel="canonical" href="'''+CANON+path+'''"><link rel="stylesheet" href="site.css?v=1"><script src="site.js?v=1"></script>
'''+ld+'''</head><body>
<header class="top"><div class="nav"><a class="brand" href="index.html"><span class="ar">🎓 زمالة SOCPA</span><span class="en">🎓 SOCPA Fellowship</span><small class="brandtag"><span class="ar">دليلك للمذاكرة بالعربي</span><span class="en">Your Arabic study companion</span></small></a><span class="sp"></span>
<a class="l" href="subjects.html"><span class="ar">المواد الست</span><span class="en">Subjects</span></a><a class="l" href="quiz.html"><span class="ar">اختبر نفسك</span><span class="en">Quiz</span></a><a class="l" href="guide.html"><span class="ar">دليل التسجيل والحجز</span><span class="en">Registration guide</span></a><button class="lang" id="lg">English</button></div></header>
<a id="zcd" href="guide.html" style="display:block;background:linear-gradient(90deg,#123,#0e7c7b);color:#fff;text-align:center;padding:10px 14px;font-size:14px;text-decoration:none"><b>⏳</b></a>
'''
FOOT='''<footer><div class="in"><p><span class="ar">«زمالة» موقع مذاكرة مستقل من إعداد محاسبين، مش تابع للهيئة السعودية للمراجعين والمحاسبين (SOCPA). المحتوى ملخصات وتبسيط من تأليفنا، والمرجع النهائي دائمًا الموقع الرسمي socpa.org.sa ودليل الاختبارات المهنية.</span><span class="en">Zomala is an independent study site, not affiliated with SOCPA. Content is our own simplified explanation; the official socpa.org.sa and the Professional Examinations Guide are always the final reference.</span></p>
<p><a href="https://socpa.org.sa"><span class="ar">الموقع الرسمي للهيئة</span><span class="en">Official SOCPA site</span></a> · <a href="https://github.com/Elsayed1334/zomala/issues"><span class="ar">تواصل</span><span class="en">Contact</span></a></p></div></footer></body></html>'''

def subj_card(s):
    sid,a,e,pa,pe,topics=s
    tp=''.join('<li>'+t+'</li>' for t in topics)
    n=len(BANK.get(sid,[]))
    return '''<div class="card" id="s-'''+sid+'''"><h3><span class="ar">'''+a+'</span><span class="en">'+e+'''</span></h3>
<p class="ar">'''+pa+'''</p><p class="en">'''+pe+'''</p>
<details class="ar"><summary>أبرز الموضوعات</summary><ul>'''+tp+'''</ul></details>
<p style="margin-top:8px;font-size:14px"><span class="ar">'''+str(n)+''' أسئلة تدريب في الاختبار السريع</span><span class="en">'''+str(n)+''' practice questions in the quick quiz</span></p></div>'''

cards=''.join(subj_card(s) for s in SUBJ)

# ---------- index.html ----------
idx_body='''<section class="hero"><div class="in"><div class="t"><div class="herotag"><span class="ar">زمالة الهيئة السعودية للمراجعين والمحاسبين</span><span class="en">SOCPA Fellowship</span></div><h1><span class="ar">زمالة SOCPA بالعربي وببساطة</span><span class="en">SOCPA Fellowship in simple Arabic</span></h1>
<p class="ar">كل اللي تحتاجه لاختبار الزمالة في مكان واحد: شرح المواد الست، شكل الأوراق الثماني، الرسوم، مواعيد الدورات، وأسئلة تدريب — من مصادر رسمية محدثة.</p>
<p class="en">Everything for the SOCPA fellowship exam in one place: the six subjects, the eight papers, fees, session dates and practice questions, from verified official sources.</p>
<a class="btn g" href="subjects.html"><span class="ar">ابدأ المذاكرة</span><span class="en">Start studying</span></a><a class="btn w" href="guide.html"><span class="ar">دليل التسجيل والحجز</span><span class="en">Registration guide</span></a></div></div></section>
<main><div class="num"><div><b>6</b><span class="ar">مواد</span><span class="en">subjects</span></div><div><b>8</b><span class="ar">أوراق اختبار</span><span class="en">exam papers</span></div><div><b>4</b><span class="ar">دورات في السنة</span><span class="en">sessions a year</span></div><div><b>60%</b><span class="ar">درجة الاجتياز</span><span class="en">pass mark</span></div></div>
<h2><span class="ar">مواد الاختبار الست</span><span class="en">The six exam subjects</span></h2><div class="grid">'''+cards+'''</div>
<h2><span class="ar">أدوات المذاكرة</span><span class="en">Study tools</span></h2><div class="grid">
<div class="card"><h3><span class="ar">🎯 اختبر نفسك</span><span class="en">🎯 Test yourself</span></h3><p class="ar">اختبار سريع: 10 أسئلة عشوائية من بنك الأسئلة بتصحيح فوري وتفسير.</p><p class="en">A quick quiz: 10 random questions with instant marking and explanations.</p><a class="btn w" href="quiz.html"><span class="ar">ابدأ الاختبار</span><span class="en">Start the quiz</span></a></div>
<div class="card"><h3><span class="ar">📋 دليل التسجيل والحجز</span><span class="en">📋 Registration guide</span></h3><p class="ar">الشروط والرسوم ومواعيد الدورات والإعفاءات وخطوات التسجيل — متحقق منها من موقع الهيئة.</p><p class="en">Requirements, fees, session dates, exemptions and registration steps, verified from the official site.</p><a class="btn w" href="guide.html"><span class="ar">افتح الدليل</span><span class="en">Open the guide</span></a></div></div>
<div class="note" style="margin-top:18px"><span class="ar">📌 الموقع لسه جديد وبنضيف له ملخصات وأسئلة أكتر كل أسبوع. الأسئلة الحالية أسئلة تدريب من تأليفنا للتجربة، وهيتم توسيع بنك الأسئلة باستمرار.</span><span class="en">📌 This site is new and we are adding summaries and more questions every week. Current questions are our own practice samples; the bank keeps growing.</span></div></main>'''
open('index.html','w',encoding='utf-8').write(HEAD('index.html','زمالة SOCPA | دليلك لاختبار الزمالة بالعربي','SOCPA Fellowship | Your Arabic exam companion','موقع عربي مستقل لاختبار زمالة الهيئة السعودية للمراجعين والمحاسبين: المواد الست، شكل الأوراق، الرسوم، مواعيد 2026، وأسئلة تدريب','An independent Arabic companion for the SOCPA fellowship exam: the six subjects, paper format, fees, 2026 sessions and practice questions')+idx_body+FOOT)

# ---------- subjects.html ----------
secs=[]
for s in SUBJ:
    sid,a,e,pa,pe,topics=s
    tp=''.join('<li>'+t+'</li>' for t in topics)
    qs=BANK.get(sid,[])
    qhtml=''.join('<div style="border-top:1px solid #0b3b5b18;padding:10px 0"><b><span class="ar">'+q["a"]+'</span><span class="en">'+q["e"]+'</span></b><ol type="أ" class="ar" style="margin:6px 0">'+''.join('<li>'+o[0]+'</li>' for o in q["o"])+'</ol><ol type="A" class="en" style="margin:6px 0">'+''.join('<li>'+o[1]+'</li>' for o in q["o"])+'</ol><div class="note"><span class="ar">✅ الإجابة: '+q["o"][q["c"]][0]+' — '+q["x"][0]+'</span><span class="en">✅ Answer: '+q["o"][q["c"]][1]+' — '+q["x"][1]+'</span></div></div>' for q in qs)
    secs.append('''<h2 id="'''+sid+'''"><span class="ar">'''+a+'</span><span class="en">'+e+'''</span></h2>
<div class="card"><p class="ar">'''+pa+'''</p><p class="en">'''+pe+'''</p>
<h3 style="margin-top:8px"><span class="ar">أبرز الموضوعات</span><span class="en">Key topics</span></h3><ul class="ar">'''+tp+'''</ul><ul class="en">'''+''.join('<li>'+t+'</li>' for t in topics)+'''</ul></div>
<h3><span class="ar">أسئلة تدريب (نماذج من تأليفنا)</span><span class="en">Practice questions (our own samples)</span></h3><div class="card">'''+qhtml+'''</div>''')
subj_body='''<main><h1><span class="ar">مواد اختبار الزمالة الست</span><span class="en">The six fellowship exam subjects</span></h1>
<p class="ar">حسب الهيكلة الرسمية المحدثة من الهيئة، الاختبار 6 مواد تُعقد في 8 أوراق على 4 أيام متتالية: المحاسبة المالية أول يوم، الزكاة والضريبة والأنظمة ثاني يوم، المراجعة ثالث يوم، والمحاسبة الإدارية والحكومية وبيئة الأعمال رابع يوم. درجة الاجتياز في كل مادة 60 من 100.</p>
<p class="en">Per SOCPA's official restructured format, the exam has 6 subjects examined in 8 papers over 4 consecutive days: Financial Accounting on day 1, Zakat & Tax and Laws on day 2, Auditing on day 3, and Managerial & Governmental Accounting and Business Environment on day 4. The pass mark is 60 out of 100 per subject.</p>
'''+''.join(secs)+'''<p style="margin-top:16px"><a href="quiz.html"><span class="ar">🎯 اختبر نفسك في 10 أسئلة عشوائية</span><span class="en">🎯 Take a 10-question random quiz</span></a></p></main>'''
open('subjects.html','w',encoding='utf-8').write(HEAD('subjects.html','مواد اختبار زمالة SOCPA الست | زمالة','The six SOCPA fellowship subjects | Zomala','شرح مواد اختبار الزمالة الست: المحاسبة المالية، الزكاة والضريبة، الأنظمة، المراجعة، المحاسبة الإدارية والحكومية، بيئة الأعمال — مع شكل الأوراق وأسئلة تدريب','The six SOCPA fellowship subjects explained with paper formats and practice questions')+subj_body+FOOT)
print('index + subjects done')

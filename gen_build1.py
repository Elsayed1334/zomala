# -*- coding: utf-8 -*-
from shared import *
from explain import EX
PAPERS={
"fin":("ورقتان: الأولى 60 سؤال اختيار (3 ساعات)، الثانية 4 أسئلة مقالية (ساعتان) — اليوم الأول","Two papers: 60 MCQs (3h) then 4 essays (2h) — day 1"),
"zakat":("ورقة واحدة: 70 اختيار + 3 مقالية (4 ساعات) — اليوم الثاني","One paper: 70 MCQs + 3 essays (4h) — day 2"),
"law":("ورقة واحدة: 50 اختيار (ساعتان) — اليوم الثاني","One paper: 50 MCQs (2h) — day 2"),
"aud":("ورقتان: الأولى 90 اختيار (3 ساعات)، الثانية 4 مقالية (ساعتان) — اليوم الثالث","Two papers: 90 MCQs (3h) then 4 essays (2h) — day 3"),
"mgr":("ورقة واحدة: 36 اختيار + سؤالان مقاليان (3 ساعات) — اليوم الرابع","One paper: 36 MCQs + 2 essays (3h) — day 4"),
"bus":("ورقة واحدة: 50 اختيار (ساعتان) — اليوم الرابع","One paper: 50 MCQs (2h) — day 4")}
def weights_table(sid):
    rows=''.join('<tr><td><span class="ar">'+t[0]+'</span><span class="en">'+t[1]+'</span></td><td style="text-align:center;font-weight:800;color:var(--teal)">'+t[2]+'</td></tr>' for t in OUT[sid][2])
    return '<table><thead><tr><th><span class="ar">الموضوع الرئيسي</span><span class="en">Main topic</span></th><th><span class="ar">الوزن في الامتحان</span><span class="en">Exam weight</span></th></tr></thead><tbody>'+rows+'</tbody></table>'
def tool_links(sid):
    return ('<div class="toolsrow">'
      '<a class="btn2" href="explain-'+sid+'.html"><span class="ar">📖 شرح المادة</span><span class="en">📖 Explainer</span></a>'
      '<a class="btn2" href="tree-'+sid+'.html"><span class="ar">🌳 شجرة الفهم</span><span class="en">🌳 Concept tree</span></a>'
      '<a class="btn2" href="quiz.html?s='+sid+'"><span class="ar">🎯 أسئلة المادة</span><span class="en">🎯 Subject quiz</span></a>'
      '<a class="btn2" href="mock.html?s='+sid+'"><span class="ar">📝 اختبار تجريبي</span><span class="en">📝 Mock exam</span></a>'
      '<a class="btn2" href="pdfs/'+sid+'-summary.pdf"><span class="ar">📄 ملخص PDF</span><span class="en">📄 PDF summary</span></a></div>')
# ---------- subject hubs ----------
for sid,(ar,en,topics) in OUT.items():
    body='<main><p><a href="subjects.html">← <span class="ar">كل المواد</span><span class="en">All subjects</span></a></p><h1><span class="ar">'+ar+'</span><span class="en">'+en+'</span></h1><p class="ar">'+PAPERS[sid][0]+'. درجة الاجتياز 60 من 100.</p><p class="en">'+PAPERS[sid][1]+'. Pass mark 60/100.</p>'
    body+=tool_links(sid)
    body+='<h2><span class="ar">الموضوعات الرسمية وأوزانها</span><span class="en">Official topics and weights</span></h2><div class="card">'+weights_table(sid)+'</div>'
    body+='<h2><span class="ar">ماذا ستدرس هنا؟</span><span class="en">What you will study here</span></h2>'
    for i,t in enumerate(topics):
        body+='<div class="card"><h3><span class="ar">'+t[0]+'</span><span class="en">'+t[1]+'</span></h3><p class="ar" style="font-size:14px;color:#5b7186">'+(' · '.join(x[0] for x in t[3]))+'</p><p class="en" style="font-size:14px;color:#5b7186">'+(' · '.join(x[1] for x in t[3]))+'</p><a href="explain-'+sid+'.html#t'+str(i)+'"><span class="ar">اقرأ الشرح المبسط ←</span><span class="en">Read the explainer →</span></a></div>'
    body+='<p style="margin-top:14px" class="ar">أسئلة التدريب والاختبار التجريبي من تأليفنا للمذاكرة، مش أسئلة رسمية من الهيئة.</p><p class="en">Practice and mock questions are our own study questions, not official SOCPA questions.</p></main>'
    open('subj-'+sid+'.html','w',encoding='utf-8').write(HEAD('subj-'+sid+'.html',ar+' | إتقان SOCPA',en+' | Itqan SOCPA','شرح مادة '+ar+' في زمالة الهيئة: الموضوعات الرسمية وأوزانها وشرح مبسط وأسئلة تدريب وملخص PDF',en+' for the SOCPA fellowship: official topics and weights, simple explainer, practice questions and a PDF summary')+body+FOOT)
# ---------- subjects.html ----------
secs=[]
for sid,(ar,en,topics) in OUT.items():
    secs.append('<div class="card"><h3><a href="subj-'+sid+'.html"><span class="ar">'+ar+'</span><span class="en">'+en+'</span></a></h3><p class="ar" style="font-size:14px">'+PAPERS[sid][0]+'</p><p class="en" style="font-size:14px">'+PAPERS[sid][1]+'</p><p style="font-size:14px;font-weight:700;color:var(--teal)">'+str(len(bank(sid)))+' <span class="ar">سؤال تدريب</span><span class="en">practice questions</span></p><a href="subj-'+sid+'.html"><span class="ar">افتح صفحة المادة ←</span><span class="en">Open the subject →</span></a></div>')
body='''<main><h1><span class="ar">مواد اختبار الزمالة الست</span><span class="en">The six fellowship exam subjects</span></h1>
<p class="ar">حسب الهيكلة الرسمية المحدثة: 6 مواد في 8 أوراق على 4 أيام. المحاسبة المالية أول يوم، الزكاة والضريبة والأنظمة ثاني يوم، المراجعة ثالث يوم، والمحاسبة الإدارية والحكومية وبيئة الأعمال رابع يوم. درجة الاجتياز 60 من 100 لكل مادة. لكل مادة صفحة خاصة فيها الشرح المبسط وشجرة الفهم والأسئلة والملخص.</p>
<p class="en">Per the official restructure: 6 subjects in 8 papers over 4 days. Financial Accounting day 1, Zakat & Tax and Laws day 2, Auditing day 3, Managerial & Governmental Accounting and Business Environment day 4. Pass mark 60/100 per subject. Each subject has its own page with a simple explainer, concept tree, questions and a PDF summary.</p>
<div class="grid">'''+''.join(secs)+'''</div></main>'''
open('subjects.html','w',encoding='utf-8').write(HEAD('subjects.html','مواد اختبار زمالة SOCPA الست | إتقان SOCPA','The six SOCPA fellowship subjects | Itqan SOCPA','مواد اختبار الزمالة الست بالموضوعات الرسمية والأوزان وروابط الشرح والملخصات والأسئلة','The six SOCPA fellowship subjects with official topics, weights, explainers, summaries and questions')+body+FOOT)
# ---------- index.html ----------
cards=''.join('<div class="card"><h3><a href="subj-'+sid+'.html"><span class="ar">'+v[0]+'</span><span class="en">'+v[1]+'</span></a></h3><p class="ar" style="font-size:14px">'+PAPERS[sid][0]+'</p><p class="en" style="font-size:14px">'+PAPERS[sid][1]+'</p></div>' for sid,v in OUT.items())
idx='''<section class="hero"><div class="in"><div class="t"><div class="herotag"><span class="ar">زمالة الهيئة السعودية للمراجعين والمحاسبين</span><span class="en">SOCPA Fellowship</span></div><h1><span class="ar">إتقان SOCPA: الزمالة بالعربي وببساطة</span><span class="en">SOCPA Fellowship in simple Arabic</span></h1>
<p class="ar">شرح مبسط للمواد الست على المنهج الرسمي، شجرة فهم لكل مادة، 90 سؤال تدريب، اختبارات تجريبية محاكية، ملخصات PDF، ودليل التسجيل والحجز كامل.</p>
<p class="en">Simple explainers for the six subjects on the official syllabus, a concept tree per subject, 90 practice questions, mock exams, PDF summaries and a full registration guide.</p>
<a class="btn g" href="subjects.html"><span class="ar">ابدأ المذاكرة</span><span class="en">Start studying</span></a><a class="btn w" href="guide.html"><span class="ar">دليل التسجيل والحجز</span><span class="en">Registration guide</span></a></div></div></section>
<div class="supstrip"><a href="support.html"><span class="ar">💛 الموقع مجاني بالكامل — ادعمنا لنكمل</span><span class="en">💛 Fully free — support us to keep going</span></a></div>
<main><div class="num"><div><b>6</b><span class="ar">مواد</span><span class="en">subjects</span></div><div><b>8</b><span class="ar">أوراق اختبار</span><span class="en">exam papers</span></div><div><b>90</b><span class="ar">سؤال تدريب</span><span class="en">practice questions</span></div><div><b>60%</b><span class="ar">درجة الاجتياز</span><span class="en">pass mark</span></div></div>
<h2><span class="ar">مواد الاختبار الست</span><span class="en">The six exam subjects</span></h2><div class="grid">'''+cards+'''</div>
<h2><span class="ar">أدوات المذاكرة</span><span class="en">Study tools</span></h2><div class="grid">
<div class="card"><h3><span class="ar">🎯 اختبر نفسك</span><span class="en">🎯 Test yourself</span></h3><p class="ar">أسئلة اختيار من متعدد بتصحيح فوري وتفسير، لكل مادة على حدة أو مزيج من الكل.</p><p class="en">Multiple-choice questions with instant marking and explanations, per subject or mixed.</p><a class="btn w" href="quiz.html"><span class="ar">ابدأ</span><span class="en">Start</span></a></div>
<div class="card"><h3><span class="ar">📝 اختبار تجريبي</span><span class="en">📝 Mock exam</span></h3><p class="ar">محاكاة امتحان بوقت ودرجة اجتياز 60%، لكل مادة أو مزيج شامل.</p><p class="en">A timed exam simulation with a 60% pass mark, per subject or mixed.</p><a class="btn w" href="mock.html"><span class="ar">ابدأ</span><span class="en">Start</span></a></div>
<div class="card"><h3><span class="ar">🌳 شجرة الفهم</span><span class="en">🌳 Concept tree</span></h3><p class="ar">خريطة موضوعات كل مادة من المنهج الرسمي، عشان تشوف الصورة الكاملة قبل التفاصيل.</p><p class="en">A map of each subject's official topics, to see the full picture before the details.</p><a class="btn w" href="subjects.html"><span class="ar">اختر مادة</span><span class="en">Pick a subject</span></a></div>
<div class="card"><h3><span class="ar">📄 ملخصات PDF</span><span class="en">📄 PDF summaries</span></h3><p class="ar">ملخص لكل مادة للتحميل والطباعة والمراجعة السريعة قبل الامتحان.</p><p class="en">A downloadable, printable summary per subject for quick revision.</p><a class="btn w" href="pdfs.html"><span class="ar">حمّل الملخصات</span><span class="en">Download</span></a></div></div>
<div class="note" style="margin-top:18px"><span class="ar">📌 الشرح والملخصات من تأليفنا مبنية على المنهج الرسمي المعلن من الهيئة (ملف «موضوعات اختبار الزمالة»)، والأسئلة نماذج تدريب من إعدادنا — مش أسئلة امتحانات رسمية.</span><span class="en">📌 Explainers and summaries are our own work built on SOCPA's published syllabus ("Fellowship exam topics"); questions are our practice models, not official exam questions.</span></div></main>'''
open('index.html','w',encoding='utf-8').write(HEAD('index.html','إتقان SOCPA | دليلك لاختبار الزمالة بالعربي','SOCPA Fellowship | Your Arabic exam companion','شرح مواد زمالة الهيئة الست بالعربي: ملخصات وشجرة فهم وأسئلة تدريب واختبارات تجريبية ودليل تسجيل وحجز','SOCPA fellowship in Arabic: explainers, concept trees, practice questions, mock exams and a registration guide')+idx+FOOT)
print('build1 done')

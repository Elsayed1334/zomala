from bank3 import DEEPBANK
# -*- coding: utf-8 -*-
import sys; sys.path.insert(0,'/downloads/zomala')
from data import SUBJ,BANK
from outline import OUT
from bank2 import EXTRA,BUS_NEW
CANON='https://elsayed1334.github.io/zomala/'
V=5
def bank(k):
    return (BUS_NEW if k=="bus" else BANK[k]+EXTRA[k]+DEEPBANK.get(k,[]))
def allq():
    out=[]
    for k in OUT: out+=[(k,q) for q in bank(k)]
    return out
NAV='''<header class="top"><div class="nav"><a class="brand" href="index.html"><span class="ar">🎓 إتقان SOCPA</span><span class="en">🎓 Itqan SOCPA</span><small class="brandtag"><span class="ar">زمالة الهيئة بالعربي وببساطة</span><span class="en">SOCPA Fellowship in Arabic</span></small></a><span class="sp"></span>
<a class="l" href="subjects.html"><span class="ar">المواد</span><span class="en">Subjects</span></a><a class="l" href="quiz.html"><span class="ar">اختبر نفسك</span><span class="en">Quiz</span></a><a class="l" href="daily.html"><span class="ar">سؤال اليوم</span><span class="en">Daily question</span></a><a class="l" href="essays.html"><span class="ar">أسئلة مقالية</span><span class="en">Essays</span></a><a class="l" href="mock.html"><span class="ar">اختبار تجريبي</span><span class="en">Mock exam</span></a><a class="l" href="arena.html"><span class="ar">ساحة التحدي</span><span class="en">Arena</span></a><a class="l" href="defs.html"><span class="ar">التعريفات والمعادلات</span><span class="en">Definitions</span></a><a class="l" href="flashcards.html"><span class="ar">فلاش كارد</span><span class="en">Flashcards</span></a><a class="l" href="plan.html"><span class="ar">خطة المذاكرة</span><span class="en">Study plan</span></a><a class="l" href="pdfs.html"><span class="ar">ملخصات PDF</span><span class="en">PDF notes</span></a><a class="l" href="guide.html"><span class="ar">التسجيل والحجز</span><span class="en">Registration</span></a><a class="l" href="support.html"><span class="ar">ادعمنا</span><span class="en">Support us</span></a><a class="l" href="https://itqan-ifrs.com/"><span class="ar">إتقان IFRS</span><span class="en">Itqan IFRS</span></a><button class="lang" id="lg">English</button><button class="lang" id="dmt" title="Dark mode">🌙</button></div></header>
<a id="zcd" href="guide.html" style="display:block;background:linear-gradient(90deg,#123,#0e7c7b);color:#fff;text-align:center;padding:10px 14px;font-size:14px;text-decoration:none"><b>⏳</b></a>
'''
def HEAD(path,ta,te,da,de,ld=''):
    return '''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title data-ar="'''+ta+'" data-en="'+te+'">'+ta+'''</title>
<meta name="description" content="'''+da+' | '+de+'''">
<link rel="canonical" href="'''+CANON+path+'''"><script>try{if(localStorage.getItem('zomala-theme')==='dark')document.documentElement.dataset.theme='dark'}catch(e){}</script><link rel="stylesheet" href="site.css?v='''+str(V)+'''"><script src="site.js?v='''+str(V)+'''"></script><script>window.ZTOPICS={fin:35,mgr:27,aud:27,zakat:26,law:16,bus:16};</script><script src="progress.js?v=1"></script><script src="points.js?v=2"></script>
'''+ld+'''</head><body>
'''+NAV
FOOT='''<footer><div class="in"><p><span class="ar">«إتقان SOCPA» موقع مذاكرة مستقل من إعداد محاسبين، مش تابع للهيئة السعودية للمراجعين والمحاسبين (SOCPA). المحتوى ملخصات وشرح مبسط من تأليفنا مبني على المنهج الرسمي المعلن، والمرجع النهائي دائمًا موقع الهيئة socpa.org.sa وكتبها المعتمدة.</span><span class="en">Itqan SOCPA is an independent study site, not affiliated with SOCPA. Content is our own simplified explanation built on the published official syllabus; the official socpa.org.sa site and books are always the final reference.</span></p>
<p><a href="https://itqan-ifrs.com/"><span class="ar">إتقان IFRS (معايير دولية)</span><span class="en">Itqan IFRS</span></a> · <a href="https://socpa.org.sa"><span class="ar">الموقع الرسمي للهيئة</span><span class="en">Official SOCPA site</span></a> · <a href="support.html"><span class="ar">ادعم الموقع</span><span class="en">Support the site</span></a> · <a href="https://github.com/Elsayed1334/zomala/issues"><span class="ar">تواصل</span><span class="en">Contact</span></a></p></div></footer><script src="counter.js?v=3"></script></body></html>'''

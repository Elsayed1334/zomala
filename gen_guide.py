# -*- coding: utf-8 -*-
from shared import HEAD,FOOT

def sec(h_ar,h_en,body_ar,body_en):
    return '<h2><span class="ar">'+h_ar+'</span><span class="en">'+h_en+'</span></h2>\n<p class="ar">'+body_ar+'</p>\n<p class="en">'+body_en+'</p>\n'

body='<main><h1><span class="ar">دليل التسجيل وحجز اختبار زمالة SOCPA</span><span class="en">SOCPA fellowship registration and booking guide</span></h1>\n'
body+='<p style="font-size:13px;color:#5b7186"><span class="ar">آخر تحديث: 1 يناير 2027 — المعلومات من الموقع الرسمي للهيئة socpa.org.sa ودليل الاختبارات المهنية 2027. الرسوم والمواعيد تتغير من دورة لأخرى؛ قبل أي دفع أكّد من الموقع الرسمي، فهو المرجع النهائي.</span><span class="en">Last updated: 1 January 2027, from socpa.org.sa and the 2027 Professional Examinations Guide. Fees and dates change; confirm on the official site before any payment.</span></p>\n'

body+=sec('ما هي زمالة SOCPA؟','What is the SOCPA fellowship?',
'شهادة مهنية تمنحها الهيئة السعودية للمراجعين والمحاسبين لمن يجتاز <b>ست مواد</b>: المحاسبة المالية، المحاسبة الإدارية والحكومية، المراجعة، الزكاة والضريبة، الأنظمة، وبيئة الأعمال. الهدف قياس المعرفة النظرية والقدرة على تطبيقها بمهارة وإدراك المسؤولية المهنية. الاختبار متاح بالعربية والإنجليزية، ويُعقد <b>4 دورات في السنة</b>، ودرجة الاجتياز <b>60 من 100</b> لكل مادة.',
'A professional designation from SOCPA for passing six subjects: Financial Accounting, Managerial & Governmental Accounting, Auditing, Zakat & Tax, Laws, and Business Environment. Available in Arabic and English, 4 sessions a year, pass mark 60/100 per subject.')

body+=sec('شروط التقدم','Entry requirements',
'الشرط مؤهل علمي (لا سنوات خبرة): بكالوريوس أو أعلى في أحد تخصصات <b>المحاسبة</b>، أو بكالوريوس أو أعلى في تخصصات <b>العلوم الاقتصادية أو المالية أو الإدارية</b> بشرط استكمال <b>15 ساعة محاسبية</b> أو ما تعتبره الهيئة معادلًا لها، ومن جامعة أو كلية معترف بها. لجنة الاختبارات تملك اعتماد وتحديث قائمة التخصصات المقبولة.',
'A bachelor degree or higher in Accounting, or in Economics/Finance/Administration with at least 15 accounting credit hours, from a recognised university. The examinations committee approves and updates the accepted majors list.')

body+='<h2><span class="ar">المواد والأوراق: 6 مواد في 8 جلسات على 4 أيام</span><span class="en">Subjects and papers: 6 subjects, 8 papers, 4 days</span></h2>\n'
body+='''<div class="card" style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:14px">
<tr style="text-align:right;border-bottom:2px solid #0b3b5b33"><th style="padding:6px">المادة | Subject</th><th>الورقة | Paper</th><th>الأسئلة | Questions</th><th>الزمن | Time</th></tr>
<tr><td style="padding:6px">المحاسبة المالية (يوم 1)</td><td>الأولى</td><td>60 اختيار من متعدد</td><td>3 ساعات</td></tr>
<tr><td style="padding:6px">المحاسبة المالية (يوم 1)</td><td>الثانية</td><td>4 مقالية</td><td>ساعتان</td></tr>
<tr><td style="padding:6px">الزكاة والضريبة (يوم 2)</td><td>واحدة</td><td>70 اختيار من متعدد + 3 مقالية</td><td>4 ساعات</td></tr>
<tr><td style="padding:6px">الأنظمة (يوم 2)</td><td>واحدة</td><td>50 اختيار من متعدد</td><td>ساعتان</td></tr>
<tr><td style="padding:6px">المراجعة (يوم 3)</td><td>الأولى</td><td>90 اختيار من متعدد</td><td>3 ساعات</td></tr>
<tr><td style="padding:6px">المراجعة (يوم 3)</td><td>الثانية</td><td>4 مقالية</td><td>ساعتان</td></tr>
<tr><td style="padding:6px">المحاسبة الإدارية والحكومية (يوم 4)</td><td>واحدة</td><td>36 اختيار من متعدد + 2 مقالية</td><td>3 ساعات</td></tr>
<tr><td style="padding:6px">بيئة الأعمال (يوم 4)</td><td>واحدة</td><td>50 اختيار من متعدد</td><td>ساعتان</td></tr>
</table><p class="ar" style="font-size:14px;margin:8px 0 0">المجموع: 356 سؤال اختيار من متعدد و13 سؤالًا مقاليًا في 21 ساعة اختبار. أثقل ورقة: ورقة المراجعة الأولى (90 سؤالًا في 3 ساعات).</p><p class="en" style="font-size:14px;margin:8px 0 0">Total: 356 MCQs and 13 essay questions in 21 exam hours. Heaviest paper: Auditing Paper 1 (90 MCQs in 3 hours).</p></div>
'''

body+=sec('الرسوم','Fees',
'رسم التقدم <b>لأول مرة 1,000 ريال</b> + <b>300 ريال عن كل مادة</b> (المواد الست دفعة واحدة = 2,800 ريال). في الفترات التالية ينخفض رسم الدخول إلى <b>500 ريال</b> ويبقى رسم المادة 300 ريال. لا يُسدد شيء قبل أن تدرس الهيئة الطلب وتتأكد من استيفاء الشروط، والدفع بمدى أو ببطاقة ائتمانية.',
'First-time entry fee 1,000 SAR + 300 SAR per subject (all six at once = 2,800 SAR). Later sittings: 500 SAR entry + 300 per subject. Nothing is paid until SOCPA approves your application; payment by mada or credit card.')

body+='<h2><span class="ar">دورات 2027 ومواعيد التسجيل والنتائج</span><span class="en">2027 sessions, registration windows and results</span></h2>\n'
body+='''<div class="card" style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:14px">
<tr style="text-align:right;border-bottom:2px solid #0b3b5b33"><th style="padding:6px">الدورة | Session</th><th>أيام الاختبار | Exam days</th><th>التسجيل | Registration</th><th>النتائج | Results</th></tr>
<tr><td style="padding:6px">الأولى</td><td>21 – 24 مارس 2027</td><td>4 – 13 فبراير 2027</td><td>22 أبريل 2027</td></tr>
<tr><td style="padding:6px">الثانية</td><td>20 – 23 يونيو 2027</td><td>5 – 15 مايو 2027</td><td>22 يوليو 2027</td></tr>
<tr><td style="padding:6px">الثالثة</td><td>12 – 15 سبتمبر 2027</td><td>7 – 29 يوليو 2027</td><td>14 أكتوبر 2027</td></tr>
<tr><td style="padding:6px">الرابعة</td><td>5 – 8 ديسمبر 2027</td><td>21 – 30 أكتوبر 2027</td><td>6 يناير 2028</td></tr>
</table><p class="ar" style="font-size:14px;margin:8px 0 0">✅ الجدول من <a href="https://socpa.org.sa/SOCPA/files/63/638ad7b0-f557-4912-a198-00d0befd9200.pdf" target="_blank" rel="noopener">دليل الاختبارات المهنية لعام 2027</a> الصادر عن الهيئة في 28 ديسمبر 2026 (جدول الاختبارات ومواعيد التسجيل وإعلان النتائج، ص 11–13). المواعيد قابلة للتعديل من الهيئة — راجعها قبل التسجيل.</p><p class="en" style="font-size:14px;margin:8px 0 0">✅ From SOCPA's <a href="https://socpa.org.sa/SOCPA/files/63/638ad7b0-f557-4912-a198-00d0befd9200.pdf" target="_blank" rel="noopener">2027 Professional Examinations Guide</a> (published 28 December 2026, session tables pp. 11-13). SOCPA may amend dates; confirm before registering.</p></div>
'''

body+=sec('أين يُعقد الاختبار؟','Exam locations',
'يُعقد حاليًا في عشر مدن: <b>الرياض، جدة، الدمام، مكة المكرمة، المدينة المنورة، القصيم، الأحساء، تبوك، أبها، والمجمعة</b> (مقر المجمعة للرجال فقط).',
'Currently held in ten cities: Riyadh, Jeddah, Dammam, Makkah, Madinah, Qassim, Al-Ahsa, Tabuk, Abha and Majmaah (Majmaah centre is men-only).')

body+=sec('الإعفاء من 3 مواد','Exemption from 3 subjects',
'حاملو زمالات أربعة معاهد دولية يُعفَون من المحاسبة المالية والمحاسبة الإدارية والحكومية والمراجعة: <b>AICPA</b> (أمريكا)، <b>ICAEW</b> (إنجلترا وويلز)، <b>CPA Canada</b>، و<b>CPA Australia</b> — بشرط الحصول على الزمالة باجتياز اختباراتها المهنية. تنبيه مهم: الشهادة الدولية تُسقط مواد لكنها <b>لا تغني عن المؤهل الجامعي</b> كشرط دخول، وACCA ليست ضمن المعاهد الأربعة المعفية.',
'Fellows of AICPA, ICAEW, CPA Canada and CPA Australia (earned by passing their professional exams) are exempt from Financial Accounting, Managerial & Governmental Accounting and Auditing. Note: the international designation does not replace the university degree requirement, and ACCA is not among the four exempting institutes.')

body+=sec('صلاحية المواد المجتازة: 4 سنوات و30 يومًا','Validity of passed subjects: 4 years and 30 days',
'تُلغى نتيجة أي مادة مضى على اجتيازها <b>أربع سنوات ميلادية وثلاثون يومًا</b> دون إكمال بقية المواد، وتُعاد. المدة تُحسب من <b>تاريخ الجلوس للاختبار</b> لا من إعلان النتيجة. وبتعديلات 2025 (بدأت من الدورة الثالثة 2025) مُددت صلاحية المواد المجتازة ثلاثين يومًا إضافية. نفس المدة تحكم الإعفاءات: أكمل كل المتطلبات خلال 4 سنوات و30 يومًا وإلا أُلغي الإعفاء.',
'A passed subject expires four calendar years and thirty days after sitting it if the remaining subjects are not completed; the clock starts at the exam date, not the results date. The 2025 amendments (from session 3 of 2025) added thirty days to the validity. The same period governs exemptions.')

body+=sec('التأجيل وإعادة الاختبار','Deferral and retakes',
'يجوز تأجيل الاختبار كله أو أي مادة لمدة <b>دورتين متتاليتين</b> بشرط إبلاغ الهيئة قبل <b>25 يومًا على الأقل</b> من بداية الدورة. إعادة المادة الراسب فيها متاحة وبلا حد أقصى للمحاولات، لكن ساعة الأربع سنوات تظل تجري على المواد المجتازة.',
'You may defer the whole exam or any subject for up to two consecutive sessions by notifying SOCPA at least 25 days before the session starts. Retakes are unlimited, but the four-year clock keeps running on passed subjects.')

body+='<h2><span class="ar">خطوات التسجيل</span><span class="en">Registration steps</span></h2>\n'
body+='''<div class="card"><ol class="steps ar"><li>أنشئ حسابًا في بوابة الخدمات الإلكترونية للهيئة خلال نافذة التسجيل المعلنة.</li><li>عبّئ بياناتك وارفع المستندات: نسخة المؤهل العلمي (ومعه قرار معادلة من وزارة التعليم للمؤهلات من خارج المملكة)، نموذج إقرار وتفويض للتحقق من المؤهل، صورة الجواز لغير السعوديين، وصورة شخصية.</li><li>انتظر دراسة الهيئة للطلب والتأكد من استيفاء الشروط.</li><li>بعد الاعتماد، ادفع الرسوم (مدى أو بطاقة ائتمانية) واحجز مقعدك في المدينة المناسبة.</li></ol>
<ol class="steps en"><li>Create an account on SOCPA's e-services portal during the announced registration window.</li><li>Fill your details and upload: degree copy (plus Ministry of Education equivalency for foreign degrees), the declaration/authorisation form, passport copy for non-Saudis, and a photo.</li><li>Wait for SOCPA to review and approve eligibility.</li><li>After approval, pay (mada or credit card) and book your seat in your city.</li></ol>
<p style="margin-top:8px"><a href="https://www.socpa.org.sa/Sites/E-Services/Ex/9.aspx" target="_blank" rel="noopener"><span class="ar">🔗 بوابة التقدم للاختبار (رسمي)</span><span class="en">🔗 Official exam application portal</span></a> · <a href="https://socpa.org.sa/Socpa/Technical-Resources/Professional-Tests/Applying.aspx" target="_blank" rel="noopener"><span class="ar">صفحة زمالة الهيئة الرسمية</span><span class="en">Official fellowship page</span></a></p></div>
'''

body+='<h2><span class="ar">أسئلة شائعة</span><span class="en">FAQ</span></h2>\n'
faqs=[('هل الاختبار بالعربي أم الإنجليزي؟','Is the exam in Arabic or English?','متاح باللغتين، وتختار لغتك عند التسجيل.','Available in both; you choose at registration.'),
('هل أقدر أسجل مادة أو مادتين فقط؟','Can I register for one or two subjects only?','نعم، التسجيل بالمادة (300 ريال للمادة) وتقدر توزعها على الدورات — بس انتبه لقاعدة الأربع سنوات.','Yes, per-subject registration (300 SAR each); spread them across sessions but mind the four-year rule.'),
('كم محاولة مسموحة؟','How many attempts are allowed?','بلا حد أقصى لإعادة المادة.','Unlimited retakes per subject.'),
('متى تُعلن النتائج؟','When are results announced?','بعد حوالي شهر من الدورة (مثال: الدورة الرابعة 2026 → النتائج 21 يناير 2027).','About a month after the session (e.g. session 4 of 2026 results on 21 January 2027).')]
for q,e,a,aen in faqs:
    body+='<div class="card"><h3><span class="ar">'+q+'</span><span class="en">'+e+'</span></h3><p class="ar">'+a+'</p><p class="en">'+aen+'</p></div>\n'
body+='<p style="margin-top:16px"><span class="ar">جاهز تبدأ؟</span><span class="en">Ready?</span> <a href="subjects.html"><span class="ar">اذهب للمواد الست</span><span class="en">Go to the six subjects</span></a> · <a href="quiz.html"><span class="ar">اختبر نفسك</span><span class="en">Take the quiz</span></a></p></main>'

ld='<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":['+','.join('{"@type":"Question","name":"'+q+'","acceptedAnswer":{"@type":"Answer","text":"'+a+'"}}' for q,e,a,aen in faqs)+']}</script>'
open('guide.html','w',encoding='utf-8').write(HEAD('guide.html','دليل التسجيل وحجز اختبار زمالة SOCPA 2026 | إتقان SOCPA','SOCPA fellowship registration guide 2026 | Itqan SOCPA','دليل شامل لاختبار زمالة الهيئة: الشروط، الرسوم (1000 + 300 للمادة)، دورات 2026 الأربع، المدن، الإعفاءات، صلاحية المواد، وخطوات التسجيل','Complete SOCPA fellowship guide: requirements, fees, 2026 sessions, cities, exemptions, validity rules and registration steps',ld)+body+FOOT)
print('guide done')

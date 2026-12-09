# -*- coding: utf-8 -*-
# Auditing worked-examples page (original wording; numbers computed here; concepts per ISAs as adopted by SOCPA)
import sys,json; sys.path.insert(0,'/downloads/zomala')
from shared import HEAD,FOOT
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def n(x,d=0): return format(round(x,d),',.%df'%d)
def Q(a,e,opts,c,x,xe):
    return {"a":a,"e":e,"o":[[o,o2] for o,o2 in opts],"c":c,"x":[x,xe]}
T=[]

# 1 assurance
T.append({"t":["هدف المراجعة والتأكيد المعقول (ISA 200)","Audit objective and reasonable assurance (ISA 200)"],
"p":["هدف المراجع إنه يوصّل لرأي: هل القوائم المالية معدّة، من كل الجوانب الجوهرية، وفق إطار التقرير المالي المطبق (IFRS المعتمد في السعودية مثلًا). ده تأكيد معقول، يعني مستوى عالي من الثقة لكنه مش مطلق.",
"السبب إن المراجعة بتعتمد على الاختبار بالعينات، وفي حدود ملازمة للرقابة الداخلية، والأدلة غالبًا مقنعة أكتر منها قاطعة، وفيه حكم مهني. والمراجع لازم يلتزم بمتطلبات أخلاقيات المهنة (الاستقلال والنزاهة والموضوعية) ويحافظ على الشك المهني طول المهمة.",
"مسؤولية الإدارة إعداد القوائم والرقابة الداخلية، ومسؤولية المراجع إبداء الرأي. المراجعة ما بتخليش القوائم دقيقة 100%، وما بتحلش محل مسؤولية الإدارة."],
"ex":"<b>للتفرقة:</b> الإدارة تعد القوائم وتحتفظ بنظام الرقابة. المراجع يختبر ويجمع أدلة ويبدي رأيًا. لو القوائم فيها خطأ جوهري ما اكتشفش رغم التخطيط والتنفيذ وفق المعايير، فده لا يعني بالضرورة إن المراجعة فشلت، بس لازم نتأكد إن العمل اتنفذ وفق المعايير.",
"k":["تأكيد معقول وليس مطلق","الإدارة تعد القوائم والمراجع يبدي رأيًا","الشك المهني والحكم المهني ملازمين لكل مهمة","الأخلاقيات والاستقلال شرط أساسي"],
"q":[Q("التأكيد الذي تعطيه المراجعة هو:","The assurance an audit gives is:",[("تأكيد معقول","Reasonable assurance"),("تأكيد مطلق","Absolute assurance"),("لا يوجد تأكيد","No assurance"),("ضمان خلو القوائم من الغش","A guarantee of no fraud")],0,"المراجعة تعطي تأكيدًا معقولًا (مرتفع لكنه ليس مطلقًا) لأسباب منها العينات وحدود الرقابة والحكم المهني.","An audit provides reasonable, not absolute, assurance because of sampling, control limits and judgment."),
 Q("المسؤول عن إعداد القوائم المالية:","Responsibility for preparing the financial statements lies with:",[("الإدارة","Management"),("المراجع","The auditor"),("لجنة المراجعة فقط","The audit committee only"),("المساهمين","The shareholders")],0,"الإدارة تعد القوائم، والمراجع يبدي رأيًا فيها.","Management prepares the statements; the auditor expresses an opinion.")]})

# 2 audit risk
ar_=0.05; rmm=0.5; dr=ar_/rmm
assert abs(dr-0.10)<1e-12
T.append({"t":["نموذج خطر المراجعة وتقييم المخاطر (ISA 315 و330)","The audit risk model and risk assessment (ISA 315 and 330)"],
"p":["خطر المراجعة هو احتمال إبداء رأي غير مناسب لما تكون القوائم فيها تحريف جوهري. النموذج: خطر المراجعة = خطر التحريف الجوهري × خطر الاكتشاف. وخطر التحريف الجوهري = الخطر الملازم × خطر الرقابة.",
"المراجع بيقيّم خطر التحريف الجوهري (من فهم المنشأة وبيئتها ورقابتها)، وبعدها يحدد خطر الاكتشاف المقبول، وبيصمم إجراءات إضافية على قدره. كل ما كان خطر التحريف أعلى، لازم خطر الاكتشاف المقبول يقل، يعني أدلة أكتر وأقوى.",
"المخاطر الهامة (زي مخاطر الغش، والمعاملات غير المعتادة) بتحتاج استجابة خاصة وإجراءات تفصيلية، وبتتسجل في خطة المراجعة."],
"ex":"<b>مثال:</b> خطر المراجعة المقبول %s%%، وتقييم خطر التحريف الجوهري %s%%.<br>خطر الاكتشاف المقبول = %s ÷ %s = <b>%s%%</b>.<br>لو زاد خطر التحريف لـ 100%% يبقى خطر الاكتشاف المقبول 5%% فقط، فنكبّر الاختبارات."%(n(ar_*100),n(rmm*100),n(ar_*100)+'%',n(rmm*100)+'%',n(dr*100)),
"k":["خطر المراجعة = خطر التحريف الجوهري × خطر الاكتشاف","خطر التحريف الجوهري = ملازم × رقابة","خطر اكتشاف مقبول أقل = أدلة أكثر","المخاطر الهامة تحتاج إجراءات خاصة"],
"q":[Q("خطر الاكتشاف المقبول في المثال:","Acceptable detection risk in the example:",[("10%","10%"),("2.5%","2.5%"),("25%","25%"),("50%","50%")],0,"5% ÷ 50% = 10%.","5% / 50% = 10%."),
 Q("لو ارتفع خطر التحريف الجوهري مع ثبات خطر المراجعة المقبول، فخطر الاكتشاف المقبول:","If material misstatement risk rises while audit risk stays fixed, acceptable detection risk:",[("ينخفض","Falls"),("يرتفع","Rises"),("لا يتغير","Does not change"),("يصير صفرًا","Becomes zero")],0,"العلاقة عكسية: نقلل خطر الاكتشاف المقبول ونجمع أدلة أكتر.","The relation is inverse: lower acceptable detection risk, more evidence.")]})

# 3 materiality
pbt=2000000; mat=pbt*0.05; pm=mat*0.75; ct=mat*0.05
assert (mat,pm,ct)==(100000,75000,5000)
T.append({"t":["الأهمية النسبية (ISA 320)","Materiality (ISA 320)"],
"p":["التحريف جوهري لو توقع بشكل معقول إنه يأثر في قرارات المستخدمين الاقتصادية المبنية على القوائم. المراجع بيحدد أهمية نسبية للقوائم ككل، وغالبًا بنسبة من معيار مناسب (ربح قبل الضريبة، الإيرادات، الأصول، حسب طبيعة المنشأة). النسب الشائعة قواعد استرشادية والقرار حكم مهني.",
"بعدها يحدد أهمية نسبية للتنفيذ (أقل من الأهمية الكلية) عشان يقلل احتمال إن مجموع التحريفات غير المصححة وغير المكتشفة يتخطى الأهمية الكلية. وحد التحريفات التافهة بيتحدد (التحريفات الأقل منه لا تُجمّع).",
"الأهمية النسبية بتتراجع لو ظهرت معلومات جديدة وقت المراجعة، وبتتأثر بالعوامل النوعية (التحريف اللي بيحول خسارة لربح، أو بيخالف التعاقدات، أو بيخص أطراف ذات علاقة)."],
"ex":"<b>مثال (نسب استرشادية):</b> ربح قبل الضريبة %s ريال. الأهمية الكلية = %s × 5%% = <b>%s</b>. أهمية التنفيذ بنسبة 75%% = <b>%s</b>. حد التحريفات التافهة بنسبة 5%% من الكلية = <b>%s</b>."%(n(pbt),n(pbt),n(mat),n(pm),n(ct)),
"k":["الأهمية النسبية حكم مهني على معيار مناسب","أهمية التنفيذ أقل من الكلية","التحريفات التافهة لا تُجمّع","العوامل النوعية قد تجعل مبلغًا صغيرًا جوهريًا"],
"q":[Q("أهمية التنفيذ في المثال:","Performance materiality in the example:",[("75,000","75,000"),("100,000","100,000"),("5,000","5,000"),("150,000","150,000")],0,"100,000 × 75% = 75,000.","100,000 x 75% = 75,000."),
 Q("أهمية التنفيذ تكون عادة:","Performance materiality is normally set:",[("أقل من الأهمية الكلية","Below overall materiality"),("أكبر من الأهمية الكلية","Above overall materiality"),("مساوية لحد التافه","Equal to the trivial threshold"),("غير مرتبطة بها","Unrelated to it")],0,"تُحدد أقل من الكلية لتقليل خطر تراكم التحريفات.","Set below overall materiality to reduce the risk of aggregated misstatements.")]})

# 4 evidence
T.append({"t":["أدلة المراجعة وموثوقيتها (ISA 500)","Audit evidence and its reliability (ISA 500)"],
"p":["الدليل لازم يكون كافيًا (كمية) ومناسبًا (جودة: صلة وموثوقية). موثوقية الدليل بتزيد في الحالات دي: لو جاي من مصدر خارجي مستقل، ولو بيتولد في ظل رقابة داخلية فعالة، ولو حصل عليه المراجع مباشرة (مش بالاستنتاج)، ولو موثّق كتابيًا، ولو أصلي مش صورة.",
"طرق الحصول على الدليل: الفحص (المستندات والأصول)، الملاحظة، المصادقات الخارجية، إعادة الحساب، إعادة الأداء، الإجراءات التحليلية، والاستفسار. والاستفسار وحده عادة ما يكفي.",
"لو في تعارض بين أدلة أو شك في موثوقية معلومة، لازم المراجع يتوسع في الإجراءات ويحدد أثر ده."],
"ex":"<b>مثال:</b> رصيد العميل: مصادقة مباشرة من العميل لمكتب المراجعة أقوى من كشف حساب داخلي أو من إفادة شفهية من محاسب الشركة. وفحص مستند شحن أصلي أقوى من صورته.",
"k":["كفاية وملاءمة","خارجي ومباشر وكتابي وأصلي = أوثق","الاستفسار وحده لا يكفي","تعارض الأدلة يوجب التوسع"],
"q":[Q("أي دليل هو الأكثر موثوقية؟","Which evidence is most reliable?",[("مصادقة خارجية مباشرة من طرف مستقل","A direct confirmation from an independent third party"),("إفادة شفهية من الإدارة","An oral representation from management"),("نسخة مصورة من مستند داخلي","A photocopy of an internal document"),("كشف حساب أعدته الشركة","A statement prepared by the entity")],0,"المصدر الخارجي المباشر المكتوب أقوى من الداخلي أو الشفهي.","Direct, written, external evidence beats internal or oral evidence."),
 Q("الاستفسار من الإدارة وحده:","Inquiry of management alone:",[("لا يكفي عادة كدليل","Is not normally sufficient evidence"),("يكفي دائمًا","Is always sufficient"),("أقوى من المصادقة","Is stronger than confirmation"),("بديل عن الفحص","Replaces inspection")],0,"يُستخدم مع إجراءات أخرى ولا يكفي منفردًا عادة.","Used with other procedures; usually not sufficient alone.")]})

# 5 sampling MUS
pop=4000000; tm=100000; rf=3.0
interval=tm/rf; ss=pop/interval
item=20000; err=4000; frac=err/item; proj=frac*interval
assert round(ss)==120
T.append({"t":["العينات في المراجعة: عينة الوحدة النقدية (ISA 530)","Audit sampling: monetary unit sampling (ISA 530)"],
"p":["العينة الإحصائية أو غير الإحصائية لازم تكون ممثلة للمجتمع، والمراجع بيحدد التحريف المسموح به، وخطر العينة. في عينة الوحدة النقدية (MUS) كل ريال في الرصيد وحدة معاينة، فالبنود الكبيرة احتمال اختيارها أعلى.",
"الفاصل = التحريف المسموح به ÷ معامل الثقة (3.0 تقريبًا لخطر 5% وبدون أخطاء متوقعة). حجم العينة = قيمة المجتمع ÷ الفاصل. لو وُجد خطأ في بند أقل من الفاصل، نسقط نسبة الخطأ على الفاصل لتقدير التحريف المتوقع في المجتمع.",
"خطر العينة معناه إن الاستنتاج من العينة قد يختلف عن استنتاج فحص المجتمع كله. وخطر غير العينة (فهم خاطئ للدليل مثلًا) ليس له علاقة بحجم العينة."],
"ex":"<b>مثال:</b> رصيد الذمم %s، التحريف المسموح به %s، معامل الثقة %s.<br>الفاصل = %s ÷ %s = <b>%s</b>. حجم العينة = %s ÷ %s = <b>%s</b> بند.<br>خطأ: بند دفتري %s وجد فيه تحريف %s (نسبة %s%%). التحريف المتوقع = %s%% × %s = <b>%s</b>."%(n(pop),n(tm),n(rf,1),n(tm),n(rf,1),n(interval),n(pop),n(interval),n(ss),n(item),n(err),n(frac*100),n(frac*100),n(interval),n(proj)),
"k":["الفاصل = المسموح ÷ معامل الثقة","حجم العينة = المجتمع ÷ الفاصل","البنود الأكبر من الفاصل تُفحص كلها","خطأ في بند أصغر من الفاصل: نسبة الخطأ × الفاصل"],
"q":[Q("حجم العينة في المثال:","Sample size in the example:",[("120","120"),("40","40"),("300","300"),("33","33")],0,"4,000,000 ÷ 33,333 تقريبًا = 120.","4,000,000 / 33,333 = about 120."),
 Q("التحريف المتوقع للخطأ المذكور في المثال تقريبًا:","The projected misstatement for the error is about:",[("6,667","6,667"),("4,000","4,000"),("20,000","20,000"),("33,333","33,333")],0,"20% × 33,333 = 6,667 تقريبًا.","20% x 33,333 = about 6,667.")]})

# 6 misstatements
fa=30000; jd=15000; pj=20000; tot=fa+jd+pj
assert tot==65000
T.append({"t":["تقييم التحريفات المكتشفة (ISA 450)","Evaluating identified misstatements (ISA 450)"],
"p":["بنجمع التحريفات غير المصححة بأنواعها: واقعية (مؤكدة)، وحكمية (من فروق تقديرات الإدارة)، ومتوقعة (من العينات). بعدها نقارن المجموع بالأهمية النسبية (الكلية وكل بند حسب الحاجة) ونسأل: هل التحريفات الفردية والمجمعة جوهرية؟",
"المراجع يطلب من الإدارة تصحيح التحريفات المكتشفة (غير التافهة). ولو رفضت، نفهم أسبابها ونقيّم أثر عدم التصحيح، وبنحصل على إفادة مكتوبة بإن أثر التحريفات غير المصححة غير جوهري.",
"لو المجموع قريب من الأهمية النسبية، خطر وجود تحريفات غير مكتشفة بيجعل المراجع يفكر في توسيع الإجراءات."],
"ex":"<b>مثال:</b> تحريف واقعي %s، حكمي %s، متوقع من العينات %s. المجموع = <b>%s</b>. مقارنة بأهمية كلية %s: المجموع أقل لكنه يعادل %s%% منها، فنراجع هل الإجراءات كافية ونطلب التصحيح.<br>لو أضيف تحريف %s، يصير المجموع %s وهو يتجاوز الأهمية الكلية."%(n(fa),n(jd),n(pj),n(tot),n(mat),n(tot/mat*100),n(40000),n(tot+40000)),
"k":["واقعي + حكمي + متوقع","المقارنة بالأهمية الكلية","نطلب التصحيح من الإدارة","إفادة مكتوبة عن غير المصحح"],
"q":[Q("إجمالي التحريفات غير المصححة في المثال:","Total uncorrected misstatements in the example:",[("65,000","65,000"),("45,000","45,000"),("50,000","50,000"),("35,000","35,000")],0,"30,000 + 15,000 + 20,000 = 65,000.","30,000 + 15,000 + 20,000 = 65,000."),
 Q("التحريف المتوقع ينتج عن:","A projected misstatement arises from:",[("استقراء أخطاء العينة على المجتمع","Extrapolating sample errors to the population"),("خطأ مؤكد في بند واحد","A confirmed error in one item"),("فرق تقدير محاسبي","A difference in an accounting estimate"),("بند تافه","A clearly trivial item")],0,"المتوقع هو تقدير لخطأ المجتمع من العينة.","Projected means an estimate of the population error from the sample.")]})

# 7 opinions
T.append({"t":["أنواع رأي المراجع وتقريره (ISA 700 و705 و706)","Types of audit opinion and the report (ISA 700, 705, 706)"],
"p":["الرأي غير المعدل: القوائم معروضة بعدالة من كل الجوانب الجوهرية. التقرير بيبدأ بالرأي، بعده أساس الرأي، ثم الأمور الرئيسية للمراجعة (ISA 701 للمنشآت المدرجة)، ثم مسؤوليات الإدارة والمراجع.",
"الرأي المعدل: متحفظ لما التحريف جوهري لكنه غير منتشر، أو لما لا نستطيع الحصول على دليل لكن الأثر المحتمل جوهري غير منتشر. عكسي لما التحريف جوهري ومنتشر. وامتناع عن إبداء الرأي لما لا نستطيع الحصول على دليل والأثر المحتمل جوهري ومنتشر.",
"فقرة لفت الانتباه (706) لأمر معروض بالقوائم وهو أساسي لفهمها، وفقرة أمور أخرى لأمر غير معروض. وعدم اليقين الجوهري المرتبط بالاستمرارية (ISA 570) يتم الإفصاح عنه في قسم مستقل، والرأي لا يتعدل بسببه لو الإفصاح كافي."],
"ex":"<b>جدول سريع:</b><br>تحريف جوهري غير منتشر ← رأي متحفظ.<br>تحريف جوهري ومنتشر ← رأي عكسي.<br>تقييد في النطاق جوهري غير منتشر ← متحفظ.<br>تقييد في النطاق جوهري ومنتشر ← امتناع عن إبداء الرأي.",
"k":["تحريف: متحفظ أو عكسي","تقييد نطاق: متحفظ أو امتناع","الانتشار هو الفاصل بين الدرجتين","فقرات 706 لا تعدل الرأي"],
"q":[Q("تحريف جوهري ومنتشر في القوائم يؤدي إلى:","A material and pervasive misstatement leads to:",[("رأي عكسي","An adverse opinion"),("رأي متحفظ","A qualified opinion"),("رأي غير معدل","An unmodified opinion"),("امتناع عن إبداء الرأي","A disclaimer of opinion")],0,"التحريف الجوهري المنتشر يعطي رأيًا عكسيًا.","Material and pervasive misstatement gives an adverse opinion."),
 Q("عدم القدرة على الحصول على دليل مع أثر محتمل جوهري ومنتشر يؤدي إلى:","Inability to obtain evidence with a material and pervasive possible effect leads to:",[("امتناع عن إبداء الرأي","A disclaimer of opinion"),("رأي عكسي","An adverse opinion"),("رأي متحفظ","A qualified opinion"),("فقرة لفت انتباه فقط","An emphasis paragraph only")],0,"تقييد النطاق الجوهري المنتشر يؤدي للامتناع عن إبداء الرأي.","A material, pervasive scope limitation leads to a disclaimer.")]})

# 8 control and fraud
T.append({"t":["الرقابة الداخلية والغش (ISA 265 و240)","Internal control and fraud (ISA 265 and 240)"],
"p":["القصور في الرقابة الداخلية لازم يتبلغ للمكلفين بالحوكمة كتابيًا لو كان جوهريًا (قصور جوهري)، وللإدارة في باقي الحالات. القصور الجوهري هو اللي بالحكم المهني يستحق انتباه المسؤولين.",
"الغش ليس مسؤولية المراجع منع وقوعه، لكنه مسؤول عن الحصول على تأكيد معقول بخلو القوائم من تحريف جوهري ناتج عن غش أو خطأ. المراجع يفترض إن فيه مخاطر غش في الاعتراف بالإيراد، ويتحقق من تجاوز الإدارة للرقابة (قيود يومية غير معتادة).",
"مثلث الغش: الدافع/الضغط، والفرصة، والتبرير. والشك المهني يعني ملاحظة الظروف اللي قد تدل على غش وعدم الاعتماد على نزاهة الإدارة من تجارب سابقة."],
"ex":"<b>مثال عملي:</b> المراجع لقى إن نفس الموظف يسجل المبيعات وينشئ العملاء الجدد ويستلم المقبوضات. ده قصور في الفصل بين المهام، يتبلغ للإدارة، ولو جوهري يتبلغ للمكلفين بالحوكمة كتابيًا، ونوسع الاختبارات على الإيرادات والنقدية.",
"k":["القصور الجوهري يُبلّغ كتابيًا للمكلفين بالحوكمة","افتراض خطر غش في الإيراد","اختبار تجاوز الإدارة للرقابة","مثلث الغش: دافع وفرصة وتبرير"],
"q":[Q("خطر الغش المفترض دائمًا في:","A presumed fraud risk exists in:",[("الاعتراف بالإيراد","Revenue recognition"),("المصروفات الإدارية فقط","Administrative expenses only"),("الاحتياطيات النظامية","Statutory reserves"),("حقوق الملكية فقط","Equity only")],0,"المعيار يفترض وجود مخاطر غش في الاعتراف بالإيراد.","The standard presumes fraud risks in revenue recognition."),
 Q("أي من التالي ليس من أضلاع مثلث الغش؟","Which is not a side of the fraud triangle?",[("حجم المراجعة","Audit size"),("الدافع أو الضغط","Incentive or pressure"),("الفرصة","Opportunity"),("التبرير","Rationalization")],0,"الأضلاع: دافع، فرصة، تبرير.","The sides are incentive, opportunity and rationalization.")]})

alld=[]; toc=''; cards=''
for i,t in enumerate(T):
    tid='m%d'%(i+1)
    toc+='<a href="#%s" style="display:block;padding:4px 0">%d. %s</a>'%(tid,i+1,esc(t['t'][0]))
    paras=''.join('<p class="ar">%s</p>'%esc(p_) for p_ in t['p'])
    paras+='<div class="ar" style="background:#fff8e6;border:1px solid #f6b73c55;border-radius:10px;padding:10px 14px;margin:8px 0;font-size:14.5px;line-height:1.9">%s</div>'%t['ex']
    pts=''.join('<li>%s</li>'%esc(k) for k in t['k'])
    qs=''
    for j,q in enumerate(t['q']):
        qid='%s-q%d'%(tid,j)
        opts=''.join('<button class="dopt" data-q="%s" data-i="%d" style="display:block;width:100%%;text-align:start;margin:6px 0;padding:10px 12px;border:1px solid #0b3b5b33;border-radius:10px;background:#fff;cursor:pointer;font:inherit"><span class="ar">%s</span><span class="en">%s</span></button>'%(qid,k,esc(o[0]),esc(o[1])) for k,o in enumerate(q['o']))
        qs+='<div class="dq" id="%s" data-c="%d" style="border-top:1px dashed #0b3b5b22;padding-top:8px;margin-top:8px"><p style="font-weight:700">❓ <span class="ar">%s</span><span class="en">%s</span></p>%s<p class="dexp" style="display:none;background:#e8f6f3;color:#0b2a3b;border-radius:8px;padding:8px 10px;font-size:14px"></p></div>'%(qid,q['c'],esc(q['a']),esc(q['e']),opts)
        alld.append({'id':qid,'c':q['c'],'x':q['x'][0],'ok':esc(q['o'][q['c']][0])})
    cards+='<div class="card" id="%s" style="margin-bottom:16px"><h2 style="font-size:19px">%d. <span class="ar">%s</span><span class="en">%s</span></h2>%s<div style="background:#f4f8fb;border-radius:10px;padding:10px 14px;margin:8px 0"><b>📌 أهم النقاط:</b><ul style="margin:6px 0 0">%s</ul></div><h4 style="margin:10px 0 4px">✍️ اختبر نفسك:</h4>%s</div>'%(tid,i+1,esc(t['t'][0]),esc(t['t'][1]),paras,pts,qs)
body=('<main><p><a href="explain-aud.html">← <span class="ar">شرح المراجعة</span><span class="en">Auditing explainer</span></a></p><h1><span class="ar">تطبيقات محلولة: المراجعة</span><span class="en">Worked examples: auditing</span></h1>'
'<p class="ar">أمثلة محلولة بالخطوات من تأليفنا على أهداف المراجعة وخطر المراجعة والأهمية النسبية والأدلة والعينات وتقييم التحريفات وأنواع الرأي والرقابة والغش، مع سؤالين لكل موضوع. الأرقام اتراجعت حسابيًا، والمفاهيم مبنية على معايير المراجعة الدولية (ISA) المطبقة في المملكة عبر الهيئة السعودية للمراجعين والمحاسبين. النسب المستخدمة في الأهمية النسبية استرشادية والقرار حكم مهني، فراجع دايمًا نصوص المعايير وإصدارات الهيئة.</p>'
'<div class="card" style="margin-bottom:14px"><b>فهرس:</b>%s</div>%s'+'<div class="card" style="margin-top:14px"><b>مصادر للمراجعة:</b><ul><li><a href="https://socpa.org.sa" rel="noopener">الهيئة السعودية للمراجعين والمحاسبين (SOCPA)</a></li><li><a href="https://www.iaasb.org" rel="noopener">IAASB: International Standards on Auditing</a></li></ul></div>'+'</main>'
'<script>window.DQ=%s;document.querySelectorAll(".dopt").forEach(function(b){b.onclick=function(){var q=document.getElementById(b.dataset.q);if(q.dataset.done)return;q.dataset.done=1;var d=window.DQ.find(function(x){return x.id===b.dataset.q});var ok=+b.dataset.i===d.c;b.style.background=ok?"#e8f6f3":"#fdecea";b.style.color="#0b2a3b";b.style.borderColor=ok?"#0e7c7b":"#c0392b";q.querySelectorAll(".dopt").forEach(function(x){if(+x.dataset.i===d.c)x.style.borderColor="#0e7c7b"});var e=q.querySelector(".dexp");e.style.display="block";e.innerHTML=(ok?"✅ صح! ":"❌ الصحيح: "+d.ok+" — ")+d.x}});</script>')%(toc,cards,json.dumps(alld,ensure_ascii=False))
open('aud-practice.html','w',encoding='utf-8').write(HEAD('aud-practice.html','تطبيقات محلولة: المراجعة | إتقان SOCPA','Worked examples: auditing | Itqan SOCPA','أمثلة محلولة بأرقام على خطر المراجعة والأهمية النسبية والعينات وتقييم التحريفات وأنواع الرأي','Worked numeric examples on audit risk, materiality, sampling, misstatements and opinion types')+body+FOOT)
print(len(T),'topics',len(alld),'qs')

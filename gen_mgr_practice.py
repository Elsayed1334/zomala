# -*- coding: utf-8 -*-
# Management + governmental accounting worked-examples page (original wording; numbers computed here)
import sys,json; sys.path.insert(0,'/downloads/zomala')
from shared import HEAD,FOOT
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def n(x,d=0): return format(round(x,d),',.%df'%d)
def Q(a,e,opts,c,x,xe):
    return {"a":a,"e":e,"o":[[o,o2] for o,o2 in opts],"c":c,"x":[x,xe]}
T=[]
# ---- 1 process costing weighted average
bw_units,start,done,ew_units=2000,10000,9000,3000
bw_m,bw_c,cur_m,cur_c=8000,3000,40000,29100
ew_c_pct=.5; bw_c_pct=.4
eup_m=done+ew_units; eup_c=done+ew_units*ew_c_pct
rm=(bw_m+cur_m)/eup_m; rc=(bw_c+cur_c)/eup_c
comp=done*(rm+rc); ewip=ew_units*rm+ew_units*ew_c_pct*rc
tot=bw_m+bw_c+cur_m+cur_c
assert abs(comp+ewip-tot)<0.01
T.append({"t":["تكاليف المراحل: طريقة المتوسط المرجح","Process costing: weighted average"],
"p":["في تكاليف المراحل بنحسب تكلفة الوحدة المتوسطة للمرحلة كلها. خطوات الحل أربعة دايمًا: (1) خريطة الوحدات: كام وحدة اتحولت وكام فاضلت تحت التشغيل. (2) الوحدات المعادلة لكل عنصر (مواد وتحويل) . (3) تكلفة الوحدة المعادلة = (تكلفة أول المدة + تكلفة الفترة) ÷ الوحدات المعادلة. (4) توزيع التكلفة على المحوّل والباقي تحت التشغيل.",
"سر طريقة المتوسط المرجح: بتعامل شغل أول المدة كأنه اتبدأ وخلص في الفترة دي، فبتضيف وحداته كاملة للوحدات المعادلة المحوّلة وبتجمع تكلفته مع تكلفة الفترة. عشان كده الوحدات المعادلة = المحوّل + (تحت التشغيل آخر المدة × نسبة الإتمام). ومحدش بيفرق بين أول المدة والفترة."],
"ex":"<b>مثال محلول:</b> أول المدة 2,000 وحدة (مواد 100%% وتحويل 40%%): تكلفة مواد %s وتكلفة تحويل %s. بدأ في الفترة 10,000 وحدة، المحوّل للمرحلة اللي بعدها 9,000، وآخر المدة 3,000 وحدة (مواد 100%% وتحويل 50%%). تكاليف الفترة: مواد %s وتحويل %s.<br>الوحدات المعادلة: مواد = 9,000 + 3,000 = <b>12,000</b>، تحويل = 9,000 + (3,000 × 50%%) = <b>10,500</b>.<br>تكلفة الوحدة: مواد = (%s + %s) ÷ 12,000 = <b>%s</b>، تحويل = (%s + %s) ÷ 10,500 = <b>%s</b> (تقريب لـ4 أرقام عشرية).<br>المحوّل = 9,000 × (%s + %s) = <b>%s</b>. تحت التشغيل آخر المدة = 3,000×%s + 1,500×%s = <b>%s</b>. المجموع %s = إجمالي التكاليف المطلوب تحميلها (%s). ✔"%(n(bw_m),n(bw_c),n(cur_m),n(cur_c),n(bw_m),n(cur_m),n(rm,4),n(bw_c),n(cur_c),n(rc,4),n(rm,4),n(rc,4),n(comp,2),n(rm,4),n(rc,4),n(ewip,2),n(comp+ewip,2),n(tot)),
"k":["خريطة الوحدات ثم الوحدات المعادلة ثم التكلفة ثم التوزيع","الوحدات المعادلة (م.م) = المحوّل + تحت التشغيل آخر × نسبة الإتمام","تكلفة الوحدة = (أول المدة + الفترة) ÷ الوحدات المعادلة","مجموع المحوّل + آخر المدة لازم يساوي إجمالي التكاليف"],
"q":[Q("في المتوسط المرجح، الوحدات المعادلة للتحويل في المثال أعلاه تساوي:","Weighted average: equivalent units for conversion in the example are:",[("10,500","10,500"),("9,700","9,700"),("12,000","12,000"),("9,000","9,000")],0,"9,000 محوّلة + 3,000 × 50% = 10,500. شغل أول المدة بيتعامل كأنه اتبدأ في الفترة.","9,000 transferred + 3,000 x 50% = 10,500."),
 Q("أي مما يلي صحيح عن المتوسط المرجح؟","Which is true of weighted average?",[("تكلفة أول المدة بتتجمع مع تكلفة الفترة في حساب تكلفة الوحدة","Opening cost is pooled with current-period cost"),("تكلفة أول المدة بتتفصل عن تكلفة الفترة","Opening cost is kept separate"),("بتتجاهل وحدات تحت التشغيل آخر المدة","Ignores ending WIP"),("بتستخدم تكلفة معيارية بس","Uses standard costs only")],0,"المتوسط المرجح بيجمّع تكلفة أول المدة والفترة ويقسمهم على الوحدات المعادلة الكلية.","Weighted average pools opening and current costs over total equivalent units.")]})
# ---- 2 FIFO
eupm=ew_units+(start-ew_units); # started&completed = done - bw_units
sc=done-bw_units
eup_m_f=sc+ew_units; eup_c_f=bw_units*(1-bw_c_pct)+sc+ew_units*ew_c_pct
rmf=cur_m/eup_m_f; rcf=cur_c/eup_c_f
comp_f=(bw_m+bw_c)+bw_units*(1-bw_c_pct)*rcf+sc*(rmf+rcf)
ewip_f=ew_units*rmf+ew_units*ew_c_pct*rcf
assert abs(comp_f+ewip_f-tot)<0.01
T.append({"t":["تكاليف المراحل: طريقة الوارد أولًا (FIFO) ومقارنتها","Process costing: FIFO and comparison"],
"p":["في FIFO بنفصل شغل أول المدة عن شغل الفترة: تكلفة أول المدة بتروح للمحوّل زي ما هي، والوحدات المعادلة بتحسب الشغل اللي اتعمل في الفترة بس، وتكلفة الوحدة بتحسب من تكلفة الفترة وحدها.",
"الوحدات المعادلة (FIFO) = إتمام أول المدة (الجزء اللي فاضل من الشغل) + وحدات بدأت واكتملت في الفترة + تحت التشغيل آخر المدة × نسبة الإتمام. الفرق العملي: FIFO أدق في قياس كفاءة الفترة الحالية، والمتوسط المرجح أسهل."],
"ex":"<b>نفس بيانات المثال السابق:</b> الوحدات اللي بدأت واكتملت = 9,000 − 2,000 = <b>%s</b>.<br>وحدات معادلة: مواد = 7,000 + 3,000 = <b>%s</b> (أول المدة مواده اكتملت قبل كده)، تحويل = (2,000 × 60%%) + 7,000 + (3,000 × 50%%) = 1,200 + 7,000 + 1,500 = <b>%s</b>.<br>تكلفة الوحدة: مواد = %s ÷ %s = <b>%s</b>، تحويل = %s ÷ %s = <b>%s</b>.<br>المحوّل = تكلفة أول المدة %s + إتمامها (1,200 × %s = %s) + (7,000 × %s = %s) = <b>%s</b>. تحت التشغيل آخر المدة = <b>%s</b>. المجموع = <b>%s</b> ✔ (نفس الإجمالي، توزيع مختلف عن المتوسط المرجح)."%(n(sc),n(eup_m_f),n(eup_c_f),n(cur_m),n(eup_m_f),n(rmf,2),n(cur_c),n(eup_c_f),n(rcf,2),n(bw_m+bw_c),n(rcf,2),n(bw_units*.6*rcf),n(rmf+rcf,2),n(sc*(rmf+rcf)),n(comp_f),n(ewip_f),n(comp_f+ewip_f)),
"k":["FIFO: تكلفة أول المدة بتتفصل ومحمّلة على المحوّل","وحدات معادلة FIFO = إتمام أول المدة + بدأ واكتمل + آخر المدة × نسبة الإتمام","تكلفة الوحدة من تكلفة الفترة فقط","الإجمالي واحد في الطريقتين والتوزيع بيختلف"],
"q":[Q("وحدات «بدأت واكتملت» في المثال تساوي:","Units started and completed in the example:",[("7,000","7,000"),("9,000","9,000"),("10,000","10,000"),("3,000","3,000")],0,"المحوّل 9,000 منه 2,000 من أول المدة، يبقى اللي بدأ واكتمل 7,000.","9,000 transferred less 2,000 from opening = 7,000."),
 Q("تكلفة وحدة التحويل في FIFO بالمثال تساوي:","FIFO conversion cost per equivalent unit is:",[("3.00","3.00"),("3.06","3.06"),("4.00","4.00"),("2.50","2.50")],0,"تكلفة تحويل الفترة 29,100 ÷ 9,700 وحدة معادلة = 3.00.","29,100 / 9,700 = 3.00.")]})
# ---- 3 CVP
p,v,f=50,30,100000
cm=p-v; bep=f/cm; tp=40000; tu=(f+tp)/cm; ratio=cm/p; salesbep=f/ratio
T.append({"t":["تحليل التعادل (التكلفة والحجم والربح CVP)","Cost-volume-profit (breakeven) analysis"],
"p":["هامش المساهمة للوحدة = سعر البيع − التكلفة المتغيرة للوحدة. نقطة التعادل بالوحدات = التكاليف الثابتة ÷ هامش المساهمة للوحدة. ولتحقيق ربح مستهدف: (الثابتة + الربح المستهدف) ÷ هامش المساهمة للوحدة. ونسبة هامش المساهمة = الهامش ÷ سعر البيع، وبنستخدمها لحساب نقطة التعادل بالريال.",
"هامش الأمان = المبيعات الفعلية أو المتوقعة − مبيعات التعادل، وبيقول لك المبيعات تقدر تنزل قد إيه قبل ما تخسر. درجة الرافعة التشغيلية = هامش المساهمة الكلي ÷ الربح التشغيلي."],
"ex":"<b>مثال:</b> سعر البيع %d ريال، التكلفة المتغيرة %d، ثابتة %s.<br>هامش المساهمة = %d − %d = <b>%d</b>، النسبة = %d ÷ %d = <b>%d%%</b>.<br>التعادل بالوحدات = %s ÷ %d = <b>%s وحدة</b>، وبالريال = %s × %d = <b>%s</b> (أو %s ÷ %.1f).<br>لربح %s: (%s + %s) ÷ %d = <b>%s وحدة</b>.<br>لو المبيعات المتوقعة 7,000 وحدة: هامش الأمان = (7,000 − 5,000) × 50 = <b>100,000 ريال</b> أي %d%% من المبيعات."%(p,v,n(f),p,v,cm,cm,p,ratio*100,n(f),cm,n(bep),n(bep),p,n(bep*p),n(f),ratio,n(tp),n(f),n(tp),cm,n(tu),(7000-5000)/7000*100),
"k":["هامش المساهمة = السعر − المتغيرة","التعادل (وحدات) = الثابتة ÷ هامش الوحدة","الربح المستهدف يتضاف للثابتة في البسط","هامش الأمان = المبيعات − مبيعات التعادل"],
"q":[Q("نقطة التعادل بالوحدات في المثال:","Breakeven units in the example:",[("5,000","5,000"),("3,333","3,333"),("2,000","2,000"),("7,000","7,000")],0,"100,000 ÷ 20 = 5,000 وحدة.","100,000 / 20 = 5,000 units."),
 Q("عدد الوحدات اللازمة لربح 40,000 ريال:","Units needed for a 40,000 profit:",[("7,000","7,000"),("5,000","5,000"),("8,000","8,000"),("6,000","6,000")],0,"(100,000 + 40,000) ÷ 20 = 7,000 وحدة.","(100,000 + 40,000) / 20 = 7,000.")]})
# ---- 4 variances
sq,sp=3,5; units=1000; aq=3200; ap=4.8
pv=(ap-sp)*aq; qv=(aq-sq*units)*sp
T.append({"t":["انحرافات المواد المباشرة (السعر والكمية)","Direct materials variances (price and quantity)"],
"p":["انحراف سعر المواد = (السعر الفعلي − السعر المعياري) × الكمية الفعلية المشتراة. انحراف كمية المواد = (الكمية الفعلية المستخدمة − الكمية المعيارية المسموحة للإنتاج الفعلي) × السعر المعياري. لو النتيجة تكلفة أعلى من المعيار يبقى الانحراف غير مواتي (U)، ولو أقل يبقى مواتي (F).",
"الكمية المعيارية المسموحة بتتحسب على الإنتاج الفعلي مش على الموازنة. ومجموع الانحرافين = الفرق الكلي بين التكلفة الفعلية والمعيارية للمواد."],
"ex":"<b>مثال:</b> المعيار للوحدة 3 كجم بسعر 5 ريال. الإنتاج الفعلي 1,000 وحدة، واشترينا واستخدمنا 3,200 كجم بسعر فعلي 4.8 ريال.<br>انحراف السعر = (4.8 − 5) × 3,200 = <b>%s مواتي</b>.<br>الكمية المسموحة = 1,000 × 3 = 3,000 كجم. انحراف الكمية = (3,200 − 3,000) × 5 = <b>%s غير مواتي</b>.<br>الصافي = %s − %s = <b>%s غير مواتي</b>. وتأكيد: الفعلي 3,200×4.8 = %s، المعياري 3,000×5 = 15,000، الفرق %s ✔."%(n(abs(pv)),n(qv),n(qv),n(abs(pv)),n(qv-abs(pv)),n(aq*ap),n(aq*ap-15000)),
"k":["سعر = (فعلي − معياري) × كمية فعلية مشتراة","كمية = (فعلي − مسموح) × سعر معياري","المسموح على الإنتاج الفعلي","أعلى من المعيار = غير مواتي"],
"q":[Q("انحراف كمية المواد في المثال:","Materials quantity variance in the example:",[("1,000 غير مواتي","1,000 unfavourable"),("1,000 مواتي","1,000 favourable"),("640 غير مواتي","640 unfavourable"),("360 مواتي","360 favourable")],0,"(3,200 − 3,000) × 5 = 1,000 والاستخدام أعلى من المسموح فهو غير مواتي.","(3,200 - 3,000) x 5 = 1,000, usage above allowed = unfavourable."),
 Q("انحراف سعر المواد في المثال:","Materials price variance in the example:",[("640 مواتي","640 favourable"),("640 غير مواتي","640 unfavourable"),("160 مواتي","160 favourable"),("1,000 غير مواتي","1,000 unfavourable")],0,"(4.8 − 5) × 3,200 = −640، أي دفعنا أقل من المعيار فهو مواتي.","(4.8 - 5) x 3,200 = -640, paid less than standard = favourable.")]})
# ---- 5 production & purchases budget
sales,endinv,begininv=10000,1500,1000
prod=sales+endinv-begininv
kg=2; endm,begm=3000,2000
need=prod*kg; purch=need+endm-begm
T.append({"t":["موازنة الإنتاج وموازنة مشتريات المواد","Production and direct-materials purchases budgets"],
"p":["الموازنة الشاملة بتبدأ من المبيعات. الإنتاج المطلوب = المبيعات + مخزون آخر المدة المستهدف − مخزون أول المدة. بعدين موازنة المواد: المواد اللازمة للإنتاج = الإنتاج × معدل الاستخدام للوحدة، والمشتريات = المواد اللازمة + مخزون المواد آخر المدة − مخزون المواد أول المدة.",
"نفس الفكرة بتتكرر في كل مستوى: «احتياج + مخزون آخر المدة − مخزون أول المدة». لو فهمتها مرة هتحل موازنة الإنتاج والمشتريات بنفس القالب."],
"ex":"<b>مثال:</b> مبيعات %s وحدة، مخزون آخر المدة المستهدف %s وأول المدة %s.<br>الإنتاج = %s + %s − %s = <b>%s وحدة</b>.<br>لو كل وحدة تحتاج %d كجم مواد، ومخزون المواد أول المدة %s وآخر المدة المستهدف %s كجم: المواد اللازمة = %s × %d = %s كجم.<br>المشتريات = %s + %s − %s = <b>%s كجم</b>. ولو سعر الكيلو 4 ريال تبقى المشتريات %s ريال."%(n(sales),n(endinv),n(begininv),n(sales),n(endinv),n(begininv),n(prod),kg,n(begm),n(endm),n(prod),kg,n(need),n(need),n(endm),n(begm),n(purch),n(purch*4)),
"k":["الإنتاج = مبيعات + آخر − أول","المشتريات = احتياج + آخر − أول","الموازنة بتبدأ من المبيعات"],
"q":[Q("الإنتاج المطلوب في المثال:","Required production in the example:",[("10,500 وحدة","10,500 units"),("11,000 وحدة","11,000 units"),("9,500 وحدة","9,500 units"),("10,000 وحدة","10,000 units")],0,"10,000 + 1,500 − 1,000 = 10,500.","10,000 + 1,500 - 1,000 = 10,500."),
 Q("مشتريات المواد بالكيلو في المثال:","Materials purchases in kg:",[("22,000","22,000"),("21,000","21,000"),("20,000","20,000"),("24,000","24,000")],0,"10,500 × 2 = 21,000 لازمة + 3,000 − 2,000 = 22,000 كجم.","21,000 required + 3,000 - 2,000 = 22,000 kg.")]})
# ---- 6 gov cash vs accrual
cash_exp=800; unpaid=50; dep=120; prepaid=30
acc_exp=cash_exp+unpaid+dep-prepaid
cash_rev=1000; rec_end=150; rec_beg=100
acc_rev=cash_rev+rec_end-rec_beg
T.append({"t":["الحكومية: التحول من الأساس النقدي إلى الاستحقاق (مثال رقمي)","Government: moving from cash basis to accrual (worked example)"],
"p":["على الأساس النقدي الوحدة الحكومية بتثبت المقبوضات والمدفوعات وقت حدوث النقد بس، فمفيش أصول ثابتة ولا مستحقات في القوائم. وعلى أساس الاستحقاق (اللي بتتحول له السعودية وفق معايير IPSAS) بتثبت الإيراد والمصروف وقت حدوث العملية بغض النظر عن النقد، وبتظهر الأصول والالتزامات والإهلاك والمستحقات.",
"خطوات التحويل من نقدي لاستحقاق: للمصروفات أضف المستحق وأضف الإهلاك واطرح المدفوع مقدمًا. وللإيرادات أضف أرصدة المستحق التحصيل آخر الفترة واطرح أرصدة أول الفترة (اللي اتحصلت في الفترة وكانت إيراد فترة سابقة)."],
"ex":"<b>مثال:</b> على الأساس النقدي: مقبوضات ضرائب %s ومدفوعات مصروفات %s، فالفائض النقدي = %s.<br>معلومات إضافية: مصروفات مستحقة غير مدفوعة %s، إهلاك %s، مصروف مدفوع مقدمًا يخص الفترة القادمة %s، ضرائب مستحقة آخر الفترة %s وأول الفترة %s.<br>المصروف بالاستحقاق = %s + %s + %s − %s = <b>%s</b>.<br>الإيراد بالاستحقاق = %s + %s − %s = <b>%s</b>.<br>الفائض بالاستحقاق = %s − %s = <b>%s</b> (بدل %s على الأساس النقدي)."%(n(cash_rev),n(cash_exp),n(cash_rev-cash_exp),n(unpaid),n(dep),n(prepaid),n(rec_end),n(rec_beg),n(cash_exp),n(unpaid),n(dep),n(prepaid),n(acc_exp),n(cash_rev),n(rec_end),n(rec_beg),n(acc_rev),n(acc_rev),n(acc_exp),n(acc_rev-acc_exp),n(cash_rev-cash_exp)),
"k":["نقدي: النقد فقط. استحقاق: وقت حدوث العملية","مصروف استحقاق = نقدي + مستحق + إهلاك − مدفوع مقدمًا","إيراد استحقاق = نقدي + مستحق آخر − مستحق أول","IPSAS هو الإطار المرجعي للتحول"],
"q":[Q("المصروف بالاستحقاق في المثال:","Accrual-basis expense in the example:",[("940","940"),("800","800"),("970","970"),("1,000","1,000")],0,"800 + 50 + 120 − 30 = 940.","800 + 50 + 120 - 30 = 940."),
 Q("الإيراد الضريبي بالاستحقاق في المثال:","Accrual-basis tax revenue in the example:",[("1,050","1,050"),("1,000","1,000"),("1,150","1,150"),("950","950")],0,"1,000 + 150 − 100 = 1,050.","1,000 + 150 - 100 = 1,050.")]})
# ---- 7 gov statements
T.append({"t":["الحكومية: القوائم المالية والموازنة الفعلية وإيرادات الضرائب","Government: statements, budget comparison and tax revenue"],
"p":["القوائم الأساسية بمعايير القطاع العام (IPSAS 1): قائمة المركز المالي، وقائمة الأداء المالي، وقائمة التغيرات في صافي الأصول/حقوق الملكية، وقائمة التدفقات النقدية، والإيضاحات. وبتضاف مقارنة المبالغ الموازنية بالفعلية (IPSAS 24) لأن الموازنة هي أداة المساءلة الأساسية.",
"إيرادات الضرائب والتحويلات من معاملات غير تبادلية (IPSAS 23): الحكومة بتاخد المورد من غير ما تدي مقابل مباشر. بتثبت الأصل لما تسيطر على المورد وتتحقق شروط الإثبات، والحدث الضريبي هو اللي بيحدد توقيت إثبات الإيراد. أما الإيراد التبادلي (رسوم خدمة مقابل خدمة) فبيتبع IPSAS 9 وبيتشابه مع منطق IFRS 15."],
"ex":"<b>تنبيه للامتحان:</b> أسئلة الحكومي غالبًا مفاهيمية: مين المعيار؟ إيه القائمة الناقصة؟ الإيراد تبادلي ولا غير تبادلي؟ فاحفظ رقم المعيار مع فكرته: 1 العرض، 23 الإيراد غير التبادلي، 9 التبادلي، 24 الموازنة والفعلي، 12 المخزون، 17 العقارات والآلات، 33 تبني الاستحقاق لأول مرة.",
"k":["IPSAS 1 عرض القوائم، 24 مقارنة الموازنة بالفعلي","IPSAS 23 إيراد غير تبادلي (ضرائب وتحويلات)","IPSAS 9 إيراد تبادلي","IPSAS 33 تبني أساس الاستحقاق لأول مرة"],
"q":[Q("المعيار الخاص بإيرادات الضرائب والتحويلات (غير التبادلية):","Standard for taxes and transfers (non-exchange revenue):",[("IPSAS 23","IPSAS 23"),("IPSAS 9","IPSAS 9"),("IPSAS 12","IPSAS 12"),("IPSAS 24","IPSAS 24")],0,"IPSAS 23 للإيراد من معاملات غير تبادلية، و9 للتبادلية.","IPSAS 23 covers non-exchange revenue; 9 covers exchange."),
 Q("قائمة مقارنة المبالغ الموازنية بالفعلية يغطيها:","The budget-versus-actual comparison is covered by:",[("IPSAS 24","IPSAS 24"),("IPSAS 1","IPSAS 1"),("IPSAS 17","IPSAS 17"),("IPSAS 33","IPSAS 33")],0,"IPSAS 24 بيطلب عرض المقارنة لأن الموازنة أداة مساءلة.","IPSAS 24 requires the comparison as budgets drive accountability.")]})
# ---- 8 assets + NFP
T.append({"t":["الحكومية: الأصول المولدة وغير المولدة للنقد والمخزون والمنشآت غير الهادفة للربح","Government: cash vs non-cash generating assets, inventory, and not-for-profit entities"],
"p":["الأصل المولد للنقد بيتحتفظ به أساسًا لتحقيق عائد تجاري، فبيقاس هبوطه بمنطق قريب من IFRS (IPSAS 26). والأصل غير المولد للنقد بيتحتفظ به لتقديم خدمة عامة (مدرسة، طريق، مستشفى)، وهبوطه بيقاس بقدرته على تقديم الخدمة (IPSAS 21)، مش بالتدفقات النقدية.",
"المخزون الحكومي (IPSAS 12): بيتقاس بالأقل من التكلفة وصافي القيمة البيعية. وللمخزون اللي هيتوزع مجانًا أو بسعر رمزي بيتقاس بالأقل من التكلفة وتكلفة الاستبدال الحالية. المنشآت غير الهادفة للربح بتحاسب بالأموال: غير مقيدة (تستخدم بحرية في أنشطتها) ومقيدة (قيدها المتبرع بغرض معين)، وبتعرض نشاطها وقيودها بشكل منفصل حسب الإطار المطبق."],
"ex":"<b>قاعدة سريعة:</b> مستشفى حكومي مجاني = أصل غير مولد للنقد (IPSAS 21). عقار حكومي مؤجر تجاريًا = أصل مولد للنقد (IPSAS 26). والمخزون بيتقاس دايمًا بالأقل، بس المعيار بيحدد «الأقل من إيه» حسب نية الاستخدام.",
"k":["مولد للنقد: IPSAS 26. غير مولد: IPSAS 21","غير المولد يقاس بقدرته على الخدمة","مخزون حكومي: الأقل من التكلفة والقيمة المناسبة","NFP: أموال مقيدة وغير مقيدة"],
"q":[Q("هبوط قيمة أصل غير مولد للنقد (مدرسة حكومية مثلًا) يعالجه:","Impairment of a non-cash-generating asset (e.g. a public school) is covered by:",[("IPSAS 21","IPSAS 21"),("IPSAS 26","IPSAS 26"),("IPSAS 23","IPSAS 23"),("IPSAS 9","IPSAS 9")],0,"IPSAS 21 لغير المولد للنقد، و26 للمولد.","IPSAS 21 for non-cash-generating, 26 for cash-generating."),
 Q("أموال المنشأة غير الهادفة للربح اللي قيّد المتبرع استخدامها بغرض معين تسمى:","In a not-for-profit entity, funds whose use the donor restricted are called:",[("أموال مقيدة","Restricted funds"),("أموال غير مقيدة","Unrestricted funds"),("أرباح محتجزة","Retained earnings"),("رأس مال مدفوع","Paid-in capital")],0,"الأموال المقيدة قيّد المتبرع استخدامها.","Restricted funds are those the donor limited to a purpose.")]})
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
body=('<main><p><a href="explain-mgr.html">← <span class="ar">شرح الإدارية والحكومية</span><span class="en">Managerial and governmental explainer</span></a></p><h1><span class="ar">تطبيقات محلولة: الإدارية والحكومية</span><span class="en">Worked examples: managerial and governmental</span></h1>'
'<p class="ar">أمثلة رقمية محلولة بالخطوات من تأليفنا على أكتر الموضوعات تكرارًا في الامتحان (تكاليف المراحل، التعادل، الانحرافات، الموازنات) وتعميق الجزء الحكومي، مع سؤالين لكل موضوع. كل الأرقام اتراجعت حسابيًا. المرجع النهائي دائمًا كتب الهيئة.</p>'
'<div class="card" style="margin-bottom:14px"><b>فهرس:</b>%s</div>%s</main>'
'<script>window.DQ=%s;document.querySelectorAll(".dopt").forEach(function(b){b.onclick=function(){var q=document.getElementById(b.dataset.q);if(q.dataset.done)return;q.dataset.done=1;var d=window.DQ.find(function(x){return x.id===b.dataset.q});var ok=+b.dataset.i===d.c;b.style.background=ok?"#e8f6f3":"#fdecea";b.style.color="#0b2a3b";b.style.borderColor=ok?"#0e7c7b":"#c0392b";q.querySelectorAll(".dopt").forEach(function(x){if(+x.dataset.i===d.c)x.style.borderColor="#0e7c7b"});var e=q.querySelector(".dexp");e.style.display="block";e.innerHTML=(ok?"✅ صح! ":"❌ الصحيح: "+d.ok+" — ")+d.x}});</script>')%(toc,cards,json.dumps(alld,ensure_ascii=False))
open('mgr-practice.html','w',encoding='utf-8').write(HEAD('mgr-practice.html','تطبيقات محلولة: الإدارية والحكومية | إتقان SOCPA','Worked examples: managerial and governmental | Itqan SOCPA','أمثلة محلولة بأرقام لتكاليف المراحل والتعادل والانحرافات والموازنات وتعميق المحاسبة الحكومية','Worked numeric examples for process costing, CVP, variances, budgets and deeper governmental accounting')+body+FOOT)
print(len(T),'topics',len(alld),'qs')

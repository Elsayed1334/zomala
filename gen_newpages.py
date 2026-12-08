# -*- coding: utf-8 -*-
# Generates compare.html (standards comparisons), similar.html (common threads),
# past.html (past-years style exam models). All content is original authoring.
from shared import HEAD, FOOT

def ae(ar,en):
    return '<span class="ar">'+ar+'</span><span class="en">'+en+'</span>'

def cmptable(rows):
    # rows: list of (aspect_ar, a_ar, b_ar, aspect_en, a_en, b_en)
    out='<table><thead><tr><th>'+ae('وجه المقارنة','Aspect')+'</th><th id="ca">A</th><th id="cb">B</th></tr></thead><tbody>'
    for r in rows:
        out+='<tr><td style="font-weight:700;color:#0b3b5b">'+ae(r[0],r[3])+'</td><td>'+ae(r[1],r[4])+'</td><td>'+ae(r[2],r[5])+'</td></tr>'
    return out+'</tbody></table>'

CMPS=[
 ('⚖️ الإيراد: IFRS 15 مقابل IAS 18 / IAS 11','⚖️ Revenue: IFRS 15 vs IAS 18 / IAS 11',
  'IFRS 15','IAS 18 / IAS 11',[
  ('الفكرة الأساسية','نموذج واحد من 5 خطوات مبني على نقل السيطرة على السلعة أو الخدمة للعميل','معياران منفصلان: البضائع والخدمات على أساس نقل المخاطر والمنافع، وعقود الإنشاء بنسبة الإتمام','Core idea','One 5-step model based on transfer of control of goods/services to the customer','Two separate standards: goods/services on risks-and-rewards transfer, construction contracts on percentage of completion'),
  ('التعرف على العقد','تحليل الالتزامات التعاقدية (performance obligations) وفصل المتمايز منها','لا يوجد تحليل إلزامي للالتزامات المنفصلة','Contract analysis','Identify performance obligations and separate the distinct ones','No mandatory disaggregation into separate obligations'),
  ('التوقيت','إثبات الإيراد عند نقل السيطرة (نقطة زمنية أو على مدى فترة بشروط محددة)','إثبات عند نقل المخاطر والمنافع للبضائع، ونسبة الإتمام للإنشاءات','Timing','Recognize when control transfers (point in time or over time under set criteria)','Recognize on risks/rewards transfer for goods, percentage of completion for construction'),
  ('القياس','سعر المعاملة موزعًا على الالتزامات بنسب أسعار البيع المستقلة، مع تقدير المقابل المتغير بقيد الاحتمال الراجح','القيمة العادلة للمقابل المستلم أو المستحق','Measurement','Transaction price allocated by relative stand-alone selling prices, variable consideration constrained','Fair value of consideration received or receivable'),
  ('التكاليف','رسملة تكاليف الحصول على العقد وتكاليف الوفاء بشروط وإهلاكها','لا يوجد إطار موحد لرسملة تكاليف العقود','Costs','Capitalize costs to obtain and fulfil a contract when criteria met, then amortize','No unified framework for contract costs'),
  ('الأثر العملي','إفصاحات موسعة عن الأحكام والأرصدة التعاقدية (أصول والتزامات العقد)','إفصاحات أقل تفصيلًا','Practical effect','Extensive disclosures on judgments and contract balances (contract assets/liabilities)','Less detailed disclosures')]),
 ('🏢 الإيجار: IFRS 16 مقابل IAS 17','🏢 Leases: IFRS 16 vs IAS 17',
  'IFRS 16','IAS 17',[
  ('محاسبة المستأجر','نموذج واحد: إثبات أصل حق استخدام والتزام إيجار لكل عقد تقريبًا','نموذجان: تمويلي يظهر في الميزانية وتشغيلي خارجها (مصروف إيجار فقط)','Lessee accounting','Single model: right-of-use asset and lease liability for nearly every lease','Two models: finance lease on balance sheet, operating lease off balance sheet (rent expense only)'),
  ('اختبار التصنيف','لا يوجد تصنيف تمويلي/تشغيلي للمستأجر','اختبارات تصنيف (نقل ملكية، خيار شراء، مدة الإيجار، القيمة الحالية)','Classification test','No finance/operating split for the lessee','Classification tests (ownership transfer, purchase option, lease term, present value)'),
  ('عرض المصروف','إهلاك أصل حق الاستخدام + فائدة على الالتزام (تحميل أكبر في السنوات الأولى)','التمويلي: إهلاك + فائدة؛ التشغيلي: مصروف إيجار ثابت','Expense pattern','Depreciation of the ROU asset + interest on the liability (front-loaded)','Finance: depreciation + interest; operating: straight rent expense'),
  ('الإعفاءات','إيجار قصير الأجل (≤ 12 شهرًا) وأصول قليلة القيمة','الإيجار التشغيلي كله خارج الميزانية','Exemptions','Short-term leases (≤ 12 months) and low-value assets','All operating leases stayed off balance sheet'),
  ('محاسبة المؤجر','لم تتغير جوهريًا (تمويلي/تشغيلي كما كان)','تمويلي/تشغيلي','Lessor accounting','Largely unchanged (finance/operating as before)','Finance/operating'),
  ('إعادة القياس','إعادة قياس الالتزام عند تغير الدفعات المستقبلية أو المدة أو خيارات التمديد المرجحة','معالجات أقل منهجية للتعديلات','Remeasurement','Remeasure the liability when future payments, term, or likely extension options change','Less systematic treatment of modifications')]),
 ('💳 الأدوات المالية: IFRS 9 مقابل IAS 39','💳 Financial instruments: IFRS 9 vs IAS 39',
  'IFRS 9','IAS 39',[
  ('التصنيف والقياس','حسب نموذج العمل وخصائص التدفقات: تكلفة مستهلكة أو قيمة عادلة (دخل شامل/أرباح وخسائر)','أربع فئات بقواعد معقدة ومتشابكة','Classification','Driven by business model and cash-flow characteristics: amortized cost or fair value (OCI or P&L)','Four categories with complex, overlapping rules'),
  ('انخفاض القيمة','نموذج الخسائر الائتمانية المتوقعة (ECL) بثلاث مراحل من يوم الإثبات','الخسائر المتكبدة فقط — لا إثبات قبل وجود دليل خسارة','Impairment','Expected credit loss (ECL) three-stage model from day one','Incurred loss only — no booking before loss evidence'),
  ('الأثر على الذمم','مخصص مبسط مدى الحياة للذمم التجارية دون عنصر تمويلي جوهري','لا يوجد نهج مبسط إلزامي','Trade receivables','Simplified lifetime-loss allowance for receivables without significant financing','No mandatory simplified approach'),
  ('محاسبة التحوط','أكثر توافقًا مع إدارة المخاطر الفعلية (اختبارات أقل جفاءً)','اختبارات فعالية كمية صارمة (80–125%)','Hedge accounting','Closer to real risk management (less rigid testing)','Strict quantitative effectiveness tests (80–125%)'),
  ('النتيجة','إثبات خسائر أبكر ومخصصات أعلى عادة','تأخر الاعتراف بالخسائر (انتقاد بعد الأزمة المالية)','Outcome','Earlier loss recognition and usually higher allowances','Delayed loss recognition (criticized after the financial crisis)')]),
 ('🔗 التوحيد والاستثمارات: IFRS 10 / 11 / 12 مقابل IAS 27 / 28 / 31','🔗 Consolidation: IFRS 10 / 11 / 12 vs IAS 27 / 28 / 31',
  'IFRS 10 / 11 / 12','IAS 27 / 28 / 31',[
  ('تعريف السيطرة','تعريف واحد موحد: قدرة على التوجيه + تعرض لعوائد متغيرة + قدرة على استخدام القوة للتأثير فيها','السيطرة غالبًا ملكية أغلبية، مع معيار منفصل للكيانات ذات الغرض الخاص','Control definition','One definition: power to direct + exposure to variable returns + ability to use power to affect them','Control mostly majority ownership, with a separate standard for special-purpose entities'),
  ('الترتيبات المشتركة','عملية مشتركة (حصة في الأصول والالتزامات) أو مشروع مشترك (حقوق ملكية)','تصنيف بثلاثة أشكال وخيار التوحيد التناسبي','Joint arrangements','Joint operation (share of assets/liabilities) or joint venture (equity method)','Three forms and a proportionate-consolidation option'),
  ('الإفصاحات','IFRS 12 يجمع إفصاحات التوحيد والزميلة والمشتركة وغير الموحدة في معيار واحد','إفصاحات متفرقة بين المعايير','Disclosures','IFRS 12 gathers all disclosures for subsidiaries, associates, joint and unconsolidated entities in one place','Disclosures scattered across standards')]),
 ('🏭 عقارات: IAS 16 مقابل IAS 40 مقابل IFRS 5','🏭 Property: IAS 16 vs IAS 40 vs IFRS 5',
  'IAS 16','IAS 40 / IFRS 5',[
  ('نطاق IAS 16','عقارات وآلات ومعدات مشغلة في الإنتاج أو الإدارة','IAS 40: عقارات محتفظ بها للزيادة أو الإيجار؛ IFRS 5: أصول قررنا بيعها خلال سنة','IAS 16 scope','Property, plant and equipment used in production or administration','IAS 40: property held for appreciation or rental; IFRS 5: assets decided to be sold within a year'),
  ('القياس اللاحق','نموذج التكلفة أو إعادة التقييم مع إهلاك مستمر','IAS 40: قيمة عادلة أو تكلفة؛ IFRS 5: إيقاف الإهلاك والقياس بالأدنى من الدفترية أو (عادلة − بيع)','Subsequent measurement','Cost or revaluation model with continuing depreciation','IAS 40: fair value or cost; IFRS 5: stop depreciation, measure at lower of carrying or (fair value − costs to sell)'),
  ('الأرباح الرأسمالية','إعادة التقييم تذهب لدخل شامل (فائض إعادة تقييم)','IAS 40 بالقيمة العادلة: الفروق لأرباح وخسائر؛ IFRS 5: خسارة الهبوط لأرباح وخسائر','Gains','Revaluation surplus goes to OCI','IAS 40 FV: changes to P&L; IFRS 5: impairment loss to P&L'),
  ('شروط IFRS 5','—','توفر فوري للبيع بحالته الحالية + بيع مرجح جدًا (خطة والتزام إدارة وسعر معقول)','IFRS 5 criteria','—','Immediately available for sale as-is + highly probable sale (plan, committed management, reasonable price)')]),
 ('📉 انخفاض القيمة والقياس: IAS 36 مقابل IFRS 13','📉 Impairment and measurement: IAS 36 vs IFRS 13',
  'IAS 36','IFRS 13',[
  ('الوظيفة','اختبار هبوط الأصول غير المالية بمقارنة الدفترية بالمبلغ القابل للاسترداد','إطار موحد لقياس القيمة العادلة عندما يطلبه معيار آخر','Role','Impairment test for non-financial assets: carrying vs recoverable amount','Unified framework for fair value measurement when another standard requires it'),
  ('مفهوم القيمة','القابل للاسترداد = الأعلى من (عادلة − بيع) وقيمة الاستخدام (تدفقات مخصومة)','القيمة العادلة = سعر خروج بين أطراف سوق في تاريخ القياس','Value notion','Recoverable = higher of (fair value − costs of disposal) and value in use (discounted flows)','Fair value = exit price between market participants at measurement date'),
  ('الوحدة','الأصل منفردًا أو وحدة توليد النقدية','الأصل أو الالتزام محل القياس','Unit','Individual asset or cash-generating unit','The asset or liability being measured'),
  ('عكس الخسارة','يسمح بعكس هبوط الأصول (عدا الشهرة) بحدود','لا يعالج الهبوط إطلاقًا','Reversal','Allows reversing impairment (except goodwill) within limits','Does not deal with impairment at all')]),
 ('🧾 المخصصات والضرائب: IAS 37 مقابل IAS 12','🧾 Provisions and taxes: IAS 37 vs IAS 12',
  'IAS 37','IAS 12',[
  ('المحل','التزامات غير مؤكدة التوقيت أو المبلغ (ضمان، قضايا، إعادة هيكلة)','فروق مؤقتة بين القيم الدفترية والأسس الضريبية/الزكوية','Subject','Liabilities of uncertain timing or amount (warranties, lawsuits, restructuring)','Temporary differences between carrying amounts and tax bases'),
  ('شرط الإثبات','التزام حالي + احتمال راجح لتسرب منفعة + تقدير موثوق','إثبات التزام مؤجل عن كل فرق خاضع (ومبدئيًا أصل عن الفروق القابلة للخصم والخسائر المرحلة)','Recognition','Present obligation + probable outflow + reliable estimate','Deferred liability for all taxable differences (and broadly an asset for deductible ones and carried losses)'),
  ('القياس','أفضل تقدير، مع الخصم عند جوهرية أثر القيمة الزمنية','بمعدلات الضريبة المشرعة فعليًا، دون خصم','Measurement','Best estimate, discounted when time value is material','At enacted tax rates, no discounting'),
  ('عدم الإثبات','الالتزام المحتمل يفصح فقط ولا يثبت','لا أصل مؤجل إن لم ترجح أرباح مستقبلية خاضعة','Non-recognition','Contingent liability disclosed only','No deferred asset unless future taxable profit is probable')]),
 ('🧮 داخل المعيار الواحد: تغيير سياسة مقابل تقدير مقابل خطأ (IAS 8)','🧮 Within one standard: policy vs estimate vs error (IAS 8)',
  'تغيير السياسة / تقدير','تصحيح الخطأ',[
  ('تغيير سياسة محاسبية','اختيار أساس أفضل أو مطلوب بمعيار جديد — يطبق بأثر رجعي (تعديل أرصدة افتتاحية)','—','Policy change','A better or newly required basis — applied retrospectively (adjust opening balances)','—'),
  ('تغيير تقدير','تعديل ناتج عن معلومات جديدة (عمر إنتاجي، مخصص ذمم) — أثر مستقبلي فقط','—','Estimate change','Adjustment from new information (useful life, allowance) — prospective only','—'),
  ('تصحيح خطأ فترة سابقة','—','إغفال أو سوء استخدام معلومات كانت متاحة — أثر رجعي مع إعادة عرض المقارنات','Prior-period error','—','Omission or misuse of available information — retrospective with restated comparatives'),
  ('الامتحان','التمييز بين الثلاثة سؤال ثابت تقريبًا في ورقة المحاسبة المالية','—','Exam angle','Distinguishing the three is a near-permanent financial-accounting question','—')]),
]

def gen_compare():
    body='<main><h1>'+ae('⚖️ مقارنات بين المعايير','⚖️ Standards side-by-side')+'</h1>\n'
    body+='<p class="ar">أشهر المقارنات اللي بتتكرر في امتحان الزمالة بين المعايير الدولية المعتمدة في السعودية، في جداول مختصرة من تأليفنا. احفظ وجوه الاختلاف مش النصوص.</p>\n'
    body+='<p class="en">The most repeated SOCPA exam comparisons between the IFRS standards adopted in Saudi Arabia, in compact original tables. Learn the differences, not the texts.</p>\n'
    body+='<div class="card" style="background:#f4f8fb;margin-bottom:16px"><b>'+ae('🔗 صفحة تكملها: ','🔗 Companion page: ')+'</b><a href="similar.html">'+ae('أوجه التشابه والخيوط المشتركة بين المعايير','Common threads across the standards')+'</a> · <a href="tree-fin.html">'+ae('شجرة فهم المحاسبة المالية','Financial accounting concept tree')+'</a></div>\n'
    for t in CMPS:
        body+='<div class="card" style="margin-bottom:16px"><h2>'+ae(t[0],t[1])+'</h2>\n'
        rows=[]
        for r in t[4]: rows.append(r)
        tbl=cmptable(rows).replace('id="ca">A<','id="ca">'+t[2]+'<').replace('id="cb">B<','id="cb">'+t[3]+'<')
        body+=tbl+'</div>\n'
    body+='<div class="toolsrow" style="margin-top:8px"><a class="btn2" href="similar.html">'+ae('🧵 أوجه التشابه بين المعايير','🧵 Common threads across standards')+'</a><a class="btn2" href="past.html">'+ae('🗂️ اختبارات بنمط الأعوام السابقة','🗂️ Past-years style exams')+'</a><a class="btn2" href="mock.html">'+ae('📝 اختبار تجريبي','📝 Mock exam')+'</a></div></main>'
    open('compare.html','w',encoding='utf-8').write(
        HEAD('compare.html','مقارنات بين المعايير الدولية | إتقان SOCPA','IFRS standards comparisons | Itqan SOCPA',
             'جداول مقارنة أصلية بين المعايير الدولية المعتمدة في امتحان زمالة الهيئة: IFRS 15 و16 و9 و10 وIAS 16 و40 و36 و37 وغيرها',
             'Original side-by-side tables comparing the IFRS standards in the SOCPA fellowship exam')
        +body+FOOT)

SIMS=[
 ('🎛️ مفهوم السيطرة هو البطل','🎛️ Control is the star',
  'أهم خيط مشترك في المعايير الحديثة: التحكم في المنفعة مش الملكية القانونية.',
  'The single most important thread in modern standards: control over benefits, not legal ownership.',
  [('IFRS 10','توحيد التابعة عند السيطرة (قدرة + عوائد متغيرة)','Consolidate a subsidiary when control exists (power + variable returns)'),
   ('IFRS 15','الإيراد يثبت عند نقل السيطرة على السلعة أو الخدمة','Revenue books when control of the good or service transfers'),
   ('IFRS 16','أصل حق الاستخدام قائم على سيطرة المستأجر على استخدام الأصل','The right-of-use asset rests on the lessee controlling the asset’s use'),
   ('IAS 38','الأصل غير الملموس يثبت لو سيطرت المنشأة على منفعته','An intangible books when the entity controls its benefits')],
  'سؤال «متى نثبت؟» في أي معيار حديث إجابته الأولى: ابحث عن نقل أو وجود السيطرة.',
  'For “when do we recognize?” in any modern standard, the first answer is: look for control transferring or existing.'),
 ('💰 القيمة العادلة أساس قياس متكرر','💰 Fair value as a recurring basis',
  'IFRS 13 وحّد التعريف، وباقي المعايير بتستدعيه.',
  'IFRS 13 unified the definition and other standards keep invoking it.',
  [('IFRS 9','الأدوات المالية بالقيمة العادلة في فئتين من ثلاث','Financial instruments at fair value in two of three categories'),
   ('IFRS 3','صافي أصول المقتنى يقاس بالقيمة العادلة يوم الاستحواذ','Acquiree net assets measured at fair value on acquisition day'),
   ('IAS 40','نموذج القيمة العادلة للعقارات الاستثمارية','Fair value model for investment property'),
   ('IFRS 5','القياس بالأدنى من الدفترية أو (عادلة − تكاليف بيع)','Lower of carrying amount or fair value less costs to sell'),
   ('IFRS 16','إعادة تقييم أصل حق الاستخدام تتبع منطق إعادة التقييم','ROU revaluation follows revaluation logic')],
  'احفظ تسلسل المستويات الثلاثة للقيمة العادلة (مدخلات سوق نشط ثم ملاحظة ثم غير ملاحظة) — يجي سؤال مباشر.',
  'Memorize the three-level fair value hierarchy (active market, observable, unobservable) — it comes as a direct question.'),
 ('🧾 الاستحقاق وجوهر المعاملة قبل شكلها','🧾 Accrual and substance over form',
  'كل المعايير بتبني على أساس الاستحقاق وتغليب المضمون الاقتصادي.',
  'Every standard builds on accruals and economic substance over legal form.',
  [('IFRS 15','إثبات الإيراد بالأداء لا بالتحصيل النقدي','Revenue on performance, not cash collection'),
   ('IFRS 16','الإيجار التمويلي قديمًا وحق الاستخدام حاليًا: الاقتصاد قبل العقد','Old finance leases and today’s ROU: economics before the contract'),
   ('IAS 23','رسملة تكاليف الاقتراض للأصل المؤهل رغم أنها مصروف شكليًا','Capitalize borrowing costs for a qualifying asset though formally an expense'),
   ('IAS 10','أحداث لاحقة تعدل الأرقام لو كشفت ظروف قائمة يوم الميزانية','Subsequent events adjust when they reveal conditions existing at the balance date')],
  'لو السؤال فيه عقد شكله بسيط وأثره المحاسبي كبير، فكر في المضمون أولًا.',
  'If a question shows a simple-looking contract with a big accounting effect, think substance first.'),
 ('⏳ القيمة الزمنية للنقود والخصم','⏳ Time value of money and discounting',
  'الخصم بالقيمة الحالية فكرة عابرة لمعايير كتير.',
  'Present-value discounting runs across many standards.',
  [('IFRS 16','التزام الإيجار = القيمة الحالية لدفعات الإيجار','Lease liability = present value of lease payments'),
   ('IAS 37','خصم المخصصات طويلة الأجل عند جوهرية الأثر الزمني','Discount long-term provisions when the time effect is material'),
   ('IAS 36','قيمة الاستخدام مبنية على تدفقات مستقبلية مخصومة','Value in use builds on discounted future cash flows'),
   ('IFRS 9','الخسائر الائتمانية المتوقعة تخصم بمعدل الفائدة الفعلي','Expected credit losses are discounted at the effective rate'),
   ('IFRS 15','عنصر التمويلي الجوهري في العقود طويلة الأجل يظهر بشكل منفصل','Significant financing components in long contracts are split out')],
  'أي التزام طويل الأجل في السؤال غالبًا محتاج خصم — دور على معدل الخصم المعطى.',
  'Any long-term obligation in a question usually needs discounting — look for the given discount rate.'),
 ('📉 انخفاض القيمة بثلاث لغات','📉 Impairment in three dialects',
  'نفس الفكرة (لا نحتفظ بأصل فوق منفعته) بتنفذ بشكل مختلف حسب نوع الأصل.',
  'The same idea (never carry an asset above its benefit) is executed differently per asset type.',
  [('IAS 36','الأصول غير المالية: دفترية مقابل القابل للاسترداد (أعلى قيمتين)','Non-financial assets: carrying vs recoverable (higher of two values)'),
   ('IFRS 9','الأصول المالية: خسائر ائتمانية متوقعة من أول يوم','Financial assets: expected credit losses from day one'),
   ('IAS 2','المخزون: الأدنى من التكلفة أو صافي القيمة البيعية','Inventory: lower of cost or net realizable value'),
   ('IFRS 5','أصول البيع: الأدنى من الدفترية أو (عادلة − بيع)','Held-for-sale: lower of carrying or fair value less costs to sell')],
  'سؤال «أي اختبار هبوط ينطبق؟» يتحدد بنوع الأصل أولًا، بعدها طبق قاعدته.',
  '“Which impairment test applies?” is decided by the asset type first, then apply its rule.'),
 ('🏗️ التكلفة أولًا ثم نموذج قياس لاحق','🏗️ Cost first, then a subsequent model',
  'معايير الأصول طويلة الأجل بتشترك في البنية: إثبات بالتكلفة، ثم اختيار نموذج لاحق، ثم إهلاك أو اختبار دوري.',
  'Long-lived asset standards share one structure: book at cost, pick a subsequent model, then depreciate or test periodically.',
  [('IAS 16','تكلفة أو إعادة تقييم مع إهلاك','Cost or revaluation with depreciation'),
   ('IAS 38','تكلفة مع إهلاك للأعمار المحددة واختبار هبوط لغير المحددة','Cost with amortization for finite lives, impairment testing for indefinite'),
   ('IAS 40','تكلفة أو قيمة عادلة','Cost or fair value'),
   ('IFRS 16','أصل حق الاستخدام: تكلفة (ومنها الالتزام المبدئي) ثم إهلاك','ROU asset at cost (including the initial liability) then depreciation')],
  'مكونات التكلفة المبدئية (سعر شراء + تكاليف مباشرة + إزالة مستقبلية) سؤال مضمون في كل مادة مالية.',
  'Initial cost components (price + direct costs + future removal) are a guaranteed question in every financial paper.'),
 ('🧩 شروط الاعتراف الثلاثة','🧩 The three recognition tests',
  'تعريف + احتمال منفعة + قياس موثوق — معادلة الاعتراف في كل المعايير تقريبًا.',
  'Definition + probable benefit + reliable measurement — the recognition equation across almost all standards.',
  [('IAS 16 / IAS 38','الأصل: منفعة مرجحة + تكلفة تقاس بموثوقية','Asset: probable benefit + reliably measurable cost'),
   ('IAS 37','المخصص: التزام حالي + تسرب مرجح + تقدير موثوق','Provision: present obligation + probable outflow + reliable estimate'),
   ('IFRS 15','الإيراد: التزام تعاقد + تحصيل مرجح (ضمن شروط العقد) + سعر يوزع بموثوقية','Revenue: contract obligation + probable collection (within contract criteria) + reliably allocable price'),
   ('IAS 12','أصل الضريبة المؤجلة: أرباح خاضعة مرجحة في المستقبل','Deferred tax asset: probable future taxable profit')],
  'لو شرط ناقص، فالإجابة الصحيحة غالبًا «لا يثبت ويفصح فقط» أو «يؤجل الاعتراف».',
  'If one test fails, the right answer is usually “do not recognize, disclose only” or “defer recognition”.'),
 ('📢 الإفصاح عنصر الحسم','📢 Disclosure is the decider',
  'المعايير الحديثة وسعت الإفصاحات بشكل ضخم، والامتحان بيسأل عنها بنصوص دقيقة.',
  'Modern standards expanded disclosures massively, and the exam asks precise points about them.',
  [('IFRS 7','مخاطر الأدوات المالية (ائتمان، سيولة، سوق)','Financial instrument risks (credit, liquidity, market)'),
   ('IFRS 12','الحصص في التابعة والزميلة والمشتركة وغير الموحدة','Interests in subsidiaries, associates, joint and unconsolidated entities'),
   ('IFRS 13','مستويات القيمة العادلة والمدخلات','Fair value levels and inputs'),
   ('IFRS 15','أرصدة العقود والأحكام الجوهرية','Contract balances and significant judgments')],
  'راجع قوائم الإفصاحات المطلوبة في آخر كل معيار — مصدر أسئلة مباشرة سريعة.',
  'Review the required disclosure lists at the end of each standard — a source of quick direct questions.'),
]

def gen_similar():
    body='<main><h1>'+ae('🧵 أوجه التشابه والخيوط المشتركة بين المعايير','🧵 Common threads across the standards')+'</h1>\n'
    body+='<p class="ar">المعايير الدولية مش جزر منفصلة. في أفكار بتتكرر في معايير كتير، وفهمها بيختصر نص المنهج. دي أهم الخيوط المشتركة من تأليفنا، ومع كل خيط وين يظهر وإزاي يجي في الامتحان.</p>\n'
    body+='<p class="en">The IFRS standards are not separate islands. A few ideas repeat across many of them, and learning them halves the syllabus. These are the main common threads, originally written, with where each shows up and how it is examined.</p>\n'
    body+='<div class="card" style="background:#f4f8fb;margin-bottom:16px"><b>'+ae('🔗 صفحة تكملها: ','🔗 Companion page: ')+'</b><a href="compare.html">'+ae('مقارنات مباشرة بين المعايير','Direct standards comparisons')+'</a></div>\n'
    for t in SIMS:
        body+='<div class="card" style="margin-bottom:16px"><h2>'+ae(t[0],t[1])+'</h2>\n<p>'+ae(t[2],t[3])+'</p>\n<table><thead><tr><th>'+ae('المعيار','Standard')+'</th><th>'+ae('كيف يظهر الخيط فيه','How the thread shows up')+'</th></tr></thead><tbody>'
        for r in t[4]:
            body+='<tr><td style="font-weight:700;color:#0b3b5b;white-space:nowrap">'+r[0]+'</td><td>'+ae(r[1],r[2])+'</td></tr>'
        body+='</tbody></table><p style="margin-top:8px;font-size:14.5px;background:#0e7c7b12;border-radius:8px;padding:8px 10px"><b>🎯 </b>'+ae(t[5],t[6])+'</p></div>\n'
    body+='<div class="toolsrow" style="margin-top:8px"><a class="btn2" href="compare.html">'+ae('⚖️ مقارنات المعايير','⚖️ Standards comparisons')+'</a><a class="btn2" href="past.html">'+ae('🗂️ اختبارات بنمط الأعوام السابقة','🗂️ Past-years style exams')+'</a><a class="btn2" href="quiz.html">'+ae('🧠 اختبر نفسك','🧠 Quiz yourself')+'</a></div></main>'
    open('similar.html','w',encoding='utf-8').write(
        HEAD('similar.html','أوجه التشابه بين المعايير الدولية | إتقان SOCPA','Common threads across IFRS standards | Itqan SOCPA',
             'الخيوط المشتركة بين المعايير الدولية المعتمدة في امتحان زمالة الهيئة: السيطرة، القيمة العادلة، الاستحقاق، الخصم، الهبوط',
             'The common threads across IFRS standards in the SOCPA exam: control, fair value, accruals, discounting, impairment')
        +body+FOOT)

PAST_JS='''
var D=window.ZDATA,L=function(){return document.documentElement.lang};
var mid=new URLSearchParams(location.search).get('m')||'m1';
var MODELS={m1:{seed:1443,ar:'نموذج ١',en:'Model 1'},m2:{seed:1444,ar:'نموذج ٢',en:'Model 2'},m3:{seed:1445,ar:'نموذج ٣',en:'Model 3'}};
var META={n:30,min:40};
function mulberry32(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function sshuf(a,seed){var r=mulberry32(seed);for(var i=a.length-1;i>0;i--){var j=Math.floor(r()*(i+1));var t=a[i];a[i]=a[j];a[j]=t}return a}
var sc=document.getElementById('models');
Object.keys(MODELS).forEach(function(k){
 var b=document.createElement('button');b.className='amt'+(k===mid?' on':'');
 b.textContent=(L()==='ar'?MODELS[k].ar+' — ٣٠ سؤال / ٤٠ دقيقة':MODELS[k].en+' — 30 questions / 40 min');
 b.onclick=function(){mid=k;document.querySelectorAll('#models .amt').forEach(function(x){x.classList.remove('on')});b.classList.add('on')};
 sc.appendChild(b)});
var cur=[],idx=0,picks=[],timerInt=null,left=0;
document.getElementById('start').onclick=function(){
 cur=[];Object.keys(D.subjects).forEach(function(s,si){var pool=D.qs.filter(function(q){return q.s===s});cur=cur.concat(sshuf(pool,MODELS[mid].seed+si*97).slice(0,5))});
 cur=sshuf(cur,MODELS[mid].seed+7919);picks=new Array(cur.length).fill(-1);idx=0;left=META.min*60;
 document.getElementById('setup').style.display='none';document.getElementById('quiz').style.display='block';
 timerInt=setInterval(tick,1000);tick();show()};
function tick(){var m=Math.floor(left/60),s=left%60;
 document.getElementById('timer').textContent='⏱ '+m+':'+(s<10?'0':'')+s;
 if(left<=0){clearInterval(timerInt);finish()}left--}
function show(){function OT(op,l){return op[l]!==undefined?op[l]:op[l==='ar'?0:1]}var q=cur[idx];var l=L();
 document.getElementById('prog').textContent=(l==='ar'?MODELS[mid].ar+' — سؤال ':' '+MODELS[mid].en+' — Q ')+(idx+1)+' / '+cur.length;
 document.getElementById('q').textContent=q[l];
 var o=document.getElementById('opts');o.innerHTML='';
 q.o.forEach(function(op,i){var b=document.createElement('button');b.className='optb';if(picks[idx]===i)b.classList.add('sel');
  b.textContent=OT(op,l);b.onclick=function(){picks[idx]=i;document.querySelectorAll('.optb').forEach(function(x){x.classList.remove('sel')});b.classList.add('sel')};o.appendChild(b)});
 var nb=document.getElementById('next');
 nb.innerHTML=idx+1<cur.length?(l==='ar'?'التالي':'Next'):(l==='ar'?'إنهاء وتصحيح':'Finish & mark')}
document.getElementById('next').onclick=function(){if(idx+1<cur.length){idx++;show()}else{clearInterval(timerInt);finish()}};
function finish(){var l=L();document.getElementById('quiz').style.display='none';
 var ok=0;cur.forEach(function(q,i){if(picks[i]===q.c)ok++});
 try{var wk=JSON.parse(localStorage.getItem('zomala-weak-v1')||'[]');cur.forEach(function(q,i){var ix=D.qs.indexOf(q);if(ix>=0&&picks[i]!==q.c&&wk.indexOf(ix)<0)wk.push(ix)});localStorage.setItem('zomala-weak-v1',JSON.stringify(wk))}catch(e){}
 if(window.ZP)window.ZP.award(ok*2,'past');
 var p=Math.round(ok/cur.length*100);
 document.getElementById('done').style.display='block';
 document.getElementById('res').textContent=(l==='ar'?MODELS[mid].ar+' — نتيجتك: ':' '+MODELS[mid].en+' — your score: ')+ok+' / '+cur.length+' ('+p+'%)';
 var chs={},order=[];
 cur.forEach(function(q,i){var c=q.ch&&q.ch.length?q.ch:(D.subjects[q.s]?D.subjects[q.s][l]:q.s);if(!chs[c]){chs[c]={ok:0,n:0};order.push(c)}chs[c].n++;if(picks[i]===q.c)chs[c].ok++});
 var rows=order.map(function(c){return{c:c,r:chs[c].ok/chs[c].n}}).sort(function(a,b){return a.r-b.r});
 var weakest=rows.length&&rows[0].r<1?rows[0]:null;
 var chhtml='<div class="card" style="background:#f4f8fb;margin:10px 0"><b>'+(l==='ar'?'📊 تحليل نتيجتك حسب المادة:':'📊 Your score by subject:')+'</b><table style="width:100%;border-collapse:collapse;font-size:13.5px;margin-top:6px">'
  +rows.map(function(r){var pc=Math.round(r.r*100);var col=r.r>=0.6?'#0e7c7b':'#c0392b';
    return '<tr style="border-top:1px solid #0b3b5b15"><td style="padding:6px">'+r.c+'</td><td style="padding:6px;text-align:center;font-weight:700;color:'+col+'">'+chs[r.c].ok+'/'+chs[r.c].n+' ('+pc+'%)</td><td style="padding:6px;width:34%"><div style="background:#e5eef5;border-radius:6px;height:8px"><div style="background:'+col+';height:8px;border-radius:6px;width:'+pc+'%"></div></div></td></tr>'}).join('')
  +'</table>'+(weakest?'<p style="font-size:13.5px;margin:8px 0 0">'+(l==='ar'?'🎯 أضعف جزء عندك: «'+weakest.c+'» — راجعه من ':'🎯 Your weakest area: "'+weakest.c+'" — revisit it from ')+'<a href="subjects.html">'+(l==='ar'?'صفحات الشرح':'the explainers')+'</a></p>':'')+'</div>';
 document.getElementById('resmsg').insertAdjacentHTML('afterend',chhtml);
 document.getElementById('resmsg').textContent=p>=60?(l==='ar'?'🎉 اجتزت المحاكاة (60%)! راجع أخطاءك بالأسفل وجرب النموذج التاني.':'🎉 You passed the 60% mark! Review your mistakes below and try the next model.'):(l==='ar'?'تحت الاجتياز — راجع الشرح وشجرة الفهم للمواضيع اللي غلطت فيها وجرب تاني.':'Below the pass mark — review the explainer and tree for your weak topics and retry.');
 document.getElementById('review').innerHTML=cur.map(function(q,i){var good=picks[i]===q.c;
  return '<div style="border-top:1px solid #0b3b5b18;padding:10px 0"><b>'+(i+1)+'. '+q[l]+'</b><div style="margin-top:4px;font-weight:700;color:'+(good?'#0e7c7b':'#c0392b')+'">'+(good?'✅':'❌')+' '+(picks[i]>=0?OT(q.o[picks[i]],l):(l==='ar'?'بدون إجابة':'No answer'))+'</div>'+(good?'':'<div style="color:#0e7c7b;font-weight:700">✅ '+OT(q.o[q.c],l)+'</div>')+'<div style="font-size:14px;color:#5b7186">'+(q.x[l]!==undefined?q.x[l]:q.x[l==='ar'?0:1])+'</div></div>'}).join('')}
'''

def gen_past():
    ld='<script src="zomala-data.js?v=5"></script>'
    body='<main><h1>'+ae('🗂️ اختبارات بنمط الأعوام السابقة','🗂️ Past-years style exam models')+'</h1>\n'
    body+='<p class="ar">نماذج امتحانات ثابتة مبنية على شكل امتحانات الزمالة في الأعوام السابقة (عدد الأسئلة والوقت وتوزيع المواد)، بأسئلة من تأليفنا بنفس النمط والمستوى. النماذج ثابتة — كل مرة تفتح نفس النموذج تلاقي نفس الأسئلة، عشان تقيس تقدمك بصدق. النماذج دي مش نسخة من أسئلة امتحانات حقيقية (دي ملك للهيئة)، لكنها محاكاة أصلية لنفس الشكل والتغطية.</p>\n'
    body+='<p class="en">Fixed exam models built on the shape of past fellowship exams (question counts, timing, subject mix) with original questions in the same style and level. Models are fixed — reopening the same model gives the same questions, so progress is measurable. These are NOT copies of real exam papers (those belong to SOCPA); they are an original simulation of the same shape and coverage.</p>\n'
    REC=[('المحاسبة المالية','Financial accounting','IFRS 15 خطوات الإيراد · IFRS 16 أصل حق الاستخدام · IFRS 9 التصنيف والخسائر المتوقعة · IAS 36 الهبوط · IAS 12 الضرائب المؤجلة · الشهرة والتوحيد · IAS 2 صافي القيمة البيعية','IFRS 15 five steps · IFRS 16 right-of-use · IFRS 9 classification and ECL · IAS 36 impairment · IAS 12 deferred tax · goodwill and consolidation · IAS 2 NRV'),
     ('المراجعة','Auditing','أنواع الرأي الأربعة · الأهمية النسبية · قوة أدلة المراجعة · الرقابة الداخلية · تقرير المراجع ISA 700 · خطر المراجعة ومكوناته','Four opinion types · materiality · evidence strength · internal control · ISA 700 report · audit risk components'),
     ('الزكاة والضريبة','Zakat and tax','مكونات الوعاء الزكوي (المضاف والمحسوم) · الضريبة المستقطعة · أساسيات ضريبة القيمة المضافة · ضريبة الدخل على غير السعوديين','Zakat base components (added/deducted) · withholding tax · VAT basics · income tax on non-Saudis'),
     ('الأنظمة','Laws','نظام الشركات: الأنواع والاحتياطي النظامي (10% حتى 30%) · الأوراق التجارية · الإفلاس · نظام العمل الأساسيات','Companies law: types and statutory reserve (10% up to 30%) · commercial papers · bankruptcy · labor law basics'),
     ('المحاسبة الإدارية والحكومية','Managerial and governmental','نقطة التعادل وهامش المساهمة وهامش الأمان · الموازنات التقديرية · التكاليف المستهدفة · المحاسبة الحكومية والصناديق','Break-even, contribution and safety margins · budgets · target costing · governmental accounting and funds'),
     ('بيئة الأعمال','Business environment','قوى بورتر الخمس · تحليل PESTEL · الناتج المحلي والتضخم · السياسة النقدية والمالية','Porter five forces · PESTEL · GDP and inflation · monetary and fiscal policy')]
    body+='<div class="card" style="margin-bottom:14px"><h3>'+ae('📌 أكثر الموضوعات تكرارًا في امتحانات السنين اللي فاتت','📌 The most recurring past-exam topics')+'</h3>\n'
    body+='<p class="ar" style="font-size:14.5px">دي الموضوعات اللي بتتكرر في امتحانات الأعوام السابقة حسب المتداول بين المتقدمين — أسئلة النماذج وبنك الموقع مغطيها كلها بصياغتنا الأصلية. ركّز عليها في مراجعتك الأخيرة.</p><p class="en" style="font-size:14.5px">The topics that recur in past exams as they circulate among candidates — the models and the site bank cover them all in our own wording. Focus on these in your final review.</p>\n'
    body+='<table><tbody>'
    for r in REC:
        body+='<tr><td style="font-weight:700;color:#0b3b5b;white-space:nowrap">'+ae(r[0],r[1])+'</td><td>'+ae(r[2],r[3])+'</td></tr>'
    body+='</tbody></table></div>\n'
    body+='<div class="card" style="background:#f4f8fb;margin-bottom:14px"><h3>'+ae('📋 شكل الأوراق الحقيقية (للمرجعية)','📋 Real paper formats (for reference)')+'</h3><table><thead><tr><th>'+ae('المادة','Subject')+'</th><th>'+ae('شكل الورقة في الامتحان الحقيقي','Real paper format')+'</th></tr></thead><tbody>'
    rows=[('المحاسبة المالية','Financial accounting','الورقة الأولى: 60 اختيار من متعدد في 3 ساعات','Paper 1: 60 MCQs in 3 hours'),
          ('الزكاة والضريبة','Zakat and tax','ورقة واحدة: 70 اختيار + 3 مقالية في 4 ساعات','One paper: 70 MCQs + 3 essays in 4h'),
          ('الأنظمة','Business law','ورقة واحدة: 50 اختيار في ساعتين','One paper: 50 MCQs in 2h'),
          ('المراجعة','Auditing','الورقة الأولى: 90 اختيار في 3 ساعات','Paper 1: 90 MCQs in 3 hours'),
          ('المحاسبة الإدارية والحكومية','Managerial and governmental','ورقة واحدة: 36 اختيار + 2 مقالية في 3 ساعات','One paper: 36 MCQs + 2 essays in 3h'),
          ('الاقتصاد والأعمال','Economics and business','ورقة واحدة: 50 اختيار في ساعتين','One paper: 50 MCQs in 2h')]
    for r in rows:
        body+='<tr><td style="font-weight:700;color:#0b3b5b">'+ae(r[0],r[1])+'</td><td>'+ae(r[2],r[3])+'</td></tr>'
    body+='</tbody></table><p style="font-size:13.5px;color:#5b7186;margin-top:6px">'+ae('درجة الاجتياز 60% لكل مادة. الأسئلة المقالية تُصحح يدويًا في الحقيقي — هنا نحاكي الاختيارات فقط.','Pass mark is 60% per subject. Real essay questions are hand-marked — we simulate MCQs only here.')+'</p></div>\n'
    body+='<div class="card" id="setup"><h3>'+ae('اختر النموذج','Choose a model')+'</h3>\n<div class="amtlbl">'+ae('النماذج الثابتة:','Fixed models:')+'</div><div class="amts" id="models"></div>\n<button class="btn g" id="start" style="margin-top:10px">'+ae('ابدأ النموذج','Start the model')+'</button></div>\n'
    body+='<div id="quiz" style="display:none"><div class="card"><div style="display:flex;justify-content:space-between;font-weight:800;color:var(--navy);flex-wrap:wrap;gap:6px"><span id="prog"></span><span id="timer" style="color:#c0392b"></span></div>\n<h3 id="q" style="margin:12px 0"></h3><div id="opts"></div>\n<button class="btn g" id="next" style="margin-top:10px">'+ae('التالي','Next')+'</button></div></div>\n'
    body+='<div id="done" style="display:none" class="card"><h2 id="res"></h2><p id="resmsg"></p>\n<div id="review"></div>\n<div class="toolsrow" style="margin-top:12px"><a class="btn2" href="past.html">'+ae('🔁 نموذج تاني','🔁 Another model')+'</a><a class="btn2" href="mock.html">'+ae('📝 محاكاة عشوائية','📝 Random mock')+'</a><a class="btn2" href="guide.html">'+ae('📋 خطوات حجز الامتحان الحقيقي','📋 Book the real exam')+'</a></div></div></main>\n'
    body+='<script>'+PAST_JS+'</script>'
    open('past.html','w',encoding='utf-8').write(
        HEAD('past.html','اختبارات بنمط الأعوام السابقة | إتقان SOCPA','Past-years style exams | Itqan SOCPA',
             'نماذج امتحانات زمالة ثابتة بنمط الأعوام السابقة بأسئلة أصلية: ٣ نماذج بـ ٣٠ سؤال و٤٠ دقيقة مع تصحيح وتحليل',
             'Fixed SOCPA fellowship exam models in past-years style with original questions: 3 models, 30 questions, 40 minutes, marked and analyzed')
        .replace('</head>',ld+'</head>')+body+FOOT)

gen_compare()
gen_similar()
gen_past()
print('written compare.html similar.html past.html')

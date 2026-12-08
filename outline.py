# -*- coding: utf-8 -*-
# Official SOCPA fellowship syllabus outline, from the SOCPA "موضوعات اختبار الزمالة" PDF (2025).
# Structure per subject: (id, ar name, en name, [ (main topic ar, main topic en, weight, [ (leaf ar, leaf en), ... ]) ])
OUT={}
OUT["fin"]=("المحاسبة المالية","Financial Accounting",[
("إطار مفاهيم التقرير المالي والدورة المحاسبية","Financial reporting framework and the accounting cycle","5% - 15%",[
 ("هدف التقرير المالي والمستفيدون من القوائم","Objective of financial reporting and its users"),
 ("الخصائص النوعية للمعلومات المالية المفيدة","Qualitative characteristics of useful financial information"),
 ("مبدأ الاستمرارية وتعريف وإثبات وقياس عناصر القوائم","Going concern; definition, recognition and measurement of elements"),
 ("مفاهيم رأس المال والمحافظة عليه","Capital concepts and capital maintenance"),
 ("تطبيق المعايير الدولية لأول مرة وعرض القوائم المالية","First-time adoption of IFRS and presentation of statements"),
 ("القيد المزدوج والدفاتر والسجلات","Double entry, books and records"),
 ("تحليل وتسجيل وترحيل العمليات المالية","Analysing, recording and posting transactions"),
 ("ميزان المراجعة والتسويات وإعداد القوائم وإقفال الحسابات","Trial balance, adjustments, statements preparation and closing")]),
("القياس والعرض والإفصاح لعناصر القوائم المالية الأساسية","Measurement, presentation and disclosure of the main statement elements","45% - 65%",[
 ("النقدية وقائمة التدفقات النقدية","Cash and the cash flow statement"),
 ("الأدوات المالية","Financial instruments"),
 ("المدينون وأوراق القبض","Receivables and notes receivable"),
 ("المخزون","Inventory"),
 ("العقارات والآلات والمعدات","Property, plant and equipment"),
 ("العقارات الاستثمارية","Investment property"),
 ("الأصول غير الملموسة","Intangible assets"),
 ("الأصول غير المتداولة المحتفظ بها للبيع والعمليات غير المستمرة","Non-current assets held for sale and discontinued operations"),
 ("عقود الإيجار","Leases"),
 ("الالتزامات المتداولة وغير المتداولة والحسابات المؤجلة","Current and non-current liabilities and deferred accounts"),
 ("المخصصات والالتزامات والأصول المحتملة","Provisions, contingent liabilities and contingent assets"),
 ("حقوق أصحاب رأس المال","Owners' equity"),
 ("الإيرادات من العقود مع العملاء","Revenue from contracts with customers"),
 ("الزكاة وضرائب الدخل","Zakat and income taxes")]),
("القياس والعرض والإفصاح لأحداث وظروف وعمليات مؤثرة","Measurement, presentation and disclosure of events and transactions affecting position and results","25% - 45%",[
 ("السياسات المحاسبية والتغيرات في التقديرات والأخطاء","Accounting policies, changes in estimates and errors"),
 ("الأحداث بعد فترة التقرير والأطراف ذات العلاقة","Events after the reporting period and related parties"),
 ("ربحية السهم والدفع على أساس السهم","Earnings per share and share-based payment"),
 ("منافع الموظفين وخطط منافع التقاعد","Employee benefits and retirement benefit plans"),
 ("التقرير في اقتصادات التضخم الجامح","Reporting in hyperinflationary economies"),
 ("التغيرات في أسعار صرف العملات الأجنبية","Foreign currency translation"),
 ("القوائم المالية الموحدة وتجميع الأعمال والترتيبات المشتركة","Consolidation, business combinations and joint arrangements"),
 ("الاستثمارات في المنشآت الزميلة والمشروعات المشتركة والقوائم المنفصلة","Associates, joint ventures and separate statements"),
 ("التقرير المالي الأولي والقطاعات التشغيلية","Interim reporting and operating segments"),
 ("الهبوط في قيمة الأصول وتكاليف الاقتراض","Impairment of assets and borrowing costs"),
 ("قياس القيمة العادلة","Fair value measurement"),
 ("المحاسبة عن الزراعة وعقود التأمين والمنح الحكومية","Agriculture, insurance contracts and government grants"),
 ("المحاسبة في المنشآت الصغيرة والمتوسطة وتفسيرات الهيئة","SMEs accounting and SOCPA-endorsed interpretations")]),
])
OUT["mgr"]=("المحاسبة الإدارية والحكومية","Managerial and Governmental Accounting",[
("محاسبة التكاليف","Cost accounting","25% - 45%",[
 ("أهداف ومجالات محاسبة التكاليف والمحاسبة الإدارية","Objectives and scope of cost and management accounting"),
 ("مفاهيم التكلفة وأسس تبويب عناصرها","Cost concepts and classification bases"),
 ("قياس تكاليف الإنتاج ونظريات التكاليف","Measuring production costs; costing theories"),
 ("نظام تكاليف الأوامر الإنتاجية","Job order costing"),
 ("نظام تكاليف المراحل","Process costing"),
 ("نظام تكاليف العقود والعمليات","Contract and operations costing"),
 ("التكاليف المشتركة","Joint costs"),
 ("التشغيل الفوري والإنتاج بدون مخزون JIT","Just-in-time production")]),
("المحاسبة الإدارية","Managerial accounting","26% - 45%",[
 ("التكاليف المعيارية وتحليل الانحرافات","Standard costing and variance analysis"),
 ("الرقابة على المخزون والحجم الاقتصادي للطلبية","Inventory control and EOQ"),
 ("التكاليف المستهدفة وإجراءات خفض التكاليف","Target costing and cost reduction"),
 ("تخصيص التكاليف ونظام ABC","Cost allocation and activity-based costing"),
 ("تحليل التكلفة والحجم والربح CVP","Cost-volume-profit analysis"),
 ("التحليل التفاضلي واتخاذ القرارات","Differential analysis and decision making"),
 ("قرارات التسعير الخارجي والداخلي","External and transfer pricing decisions"),
 ("الموازنات التخطيطية والموازنة الرأسمالية","Planning budgets and capital budgeting"),
 ("القياس المتوازن للأداء وتحليل ربحية العملاء","Balanced scorecard and customer profitability"),
 ("فلسفة الجودة الشاملة ونظرية القيود","TQM and theory of constraints")]),
("المحاسبة في الوحدات الحكومية","Governmental accounting","20% - 25%",[
 ("مفهوم المحاسبة الحكومية وخصائصها وفق معايير القطاع العام","Concept and features of public sector accounting standards"),
 ("أثر التحول من الأساس النقدي إلى أساس الاستحقاق","Impact of moving from cash to accrual basis"),
 ("عرض القوائم المالية وفق معايير القطاع العام","Statement presentation under IPSAS"),
 ("المحاسبة عن المصروفات والإيرادات وفق معايير القطاع العام","Expenses and revenue under IPSAS"),
 ("الأصول المولدة وغير المولدة للنقد في القطاع العام","Cash-generating and non-cash-generating assets"),
 ("المحاسبة عن المخزون وفق معايير القطاع العام","Inventory under IPSAS")]),
("المنشآت غير الهادفة للربح","Not-for-profit entities","4% - 10%",[
 ("المعايير المحاسبية وأنواع الأموال","NFP accounting standards and fund types"),
 ("القوائم المالية للمنشآت غير الهادفة للربح","NFP financial statements"),
 ("المحاسبة في الجامعات والكليات والوحدات الصحية والمستشفيات","Accounting in universities, health units and hospitals"),
])])
OUT["aud"]=("المراجعة","Auditing",[
("الإطار الدولي لارتباطات التأكيد","International framework for assurance engagements","3% - 5%",[
 ("طبيعة وأنواع وأهداف الارتباطات التأكيدية","Nature, types and objectives of assurance engagements"),
 ("أطراف الارتباط والمستفيدون ونطاقه وعناصره","Parties, users, scope and elements of engagements"),
 ("الشروط المسبقة وافتراضات تقديم الارتباطات","Preconditions and assumptions of assurance work")]),
("الأهداف والمبادئ والواجبات العامة عند المراجعة","Objectives, principles and general duties in an audit","10% - 15%",[
 ("الاتفاق على شروط الارتباط","Agreeing engagement terms"),
 ("إدارة الجودة وتوثيق أعمال المراجعة","Quality management and audit documentation"),
 ("مسؤوليات المراجع عن الغش ومراعاة الأنظمة","Fraud responsibilities and laws and regulations"),
 ("الاتصال بالمكلفين بالحوكمة والإبلاغ عن قصور الرقابة الداخلية","Communication with those charged with governance")]),
("التخطيط لأعمال المراجعة","Planning the audit","10% - 15%",[
 ("التعرف على مخاطر التحريف الجوهري وتقييمها","Identifying and assessing risks of material misstatement"),
 ("الأهمية النسبية والاستجابات للمخاطر","Materiality and risk responses"),
 ("اعتبارات المنشآت التي تستخدم منشأة خدمية","Service organisation considerations"),
 ("استخدام عمل مراجعي المكونات والمراجعة الداخلية والخبراء","Using component auditors, internal audit and experts")]),
("الحصول على أدلة المراجعة","Obtaining audit evidence","16% - 22%",[
 ("أدلة المراجعة وأدلة البنود المختارة والمصادقات الخارجية","Audit evidence, selected items and external confirmations"),
 ("الأرصدة الافتتاحية والإجراءات التحليلية والعينات","Opening balances, analytical procedures and sampling"),
 ("مراجعة التقديرات المحاسبية والأطراف ذات العلاقة","Auditing estimates and related parties"),
 ("الأحداث اللاحقة والاستمرارية والإفادات المكتوبة","Subsequent events, going concern and written representations")]),
("تكوين الرأي وتقرير المراجع المستقل","Forming the opinion and the auditor's report","10% - 17%",[
 ("تكوين الرأي والأمور الرئيسية في المراجعة","Forming the opinion and key audit matters"),
 ("تعديلات الرأي وفقرات لفت الانتباه والأمر الآخر","Modified opinions, emphasis of matter and other matter"),
 ("المعلومات المقارنة والمعلومات الأخرى","Comparatives and other information"),
 ("تقويم التحريفات ومراجعة قوائم الغرض الخاص والملخصة","Evaluating misstatements; special purpose and summary statements")]),
("ارتباطات الفحص والتأكيد الأخرى والخدمات ذات العلاقة","Review, other assurance and related services engagements","13% - 27%",[
 ("فحص المعلومات المالية التاريخية والأولية","Review of historical and interim financial information"),
 ("اختبار المعلومات المالية المستقبلية وتقارير الرقابة في المنشآت الخدمية","Prospective information and service-organisation control reports"),
 ("ارتباطات الإجراءات المتفق عليها والتجميع والمحاسبة القضائية","Agreed-upon procedures, compilation and forensic accounting")]),
("إدارة جودة مكاتب المراجعة","Quality management for firms","6% - 12%",[
 ("معيار إدارة الجودة 1 للمكاتب","ISQM 1 firm-level quality management"),
 ("معيار إدارة الجودة 2: فحوصات جودة الارتباطات","ISQM 2 engagement quality reviews")]),
("الميثاق الدولي لسلوك وآداب المهنة","International code of ethics","7% - 12%",[
 ("المبادئ الأساسية وإطار المفاهيم","Fundamental principles and the conceptual framework"),
 ("المحاسبون في قطاعات الأعمال وفي الممارسة العامة","Professional accountants in business and in public practice"),
 ("الاستقلال في ارتباطات المراجعة والفحص والتأكيد الأخرى","Independence for audit, review and other assurance engagements")]),
])
OUT["zakat"]=("الزكاة والضريبة","Zakat and Tax",[
("الإطار الفكري للزكاة والضريبة","Conceptual framework of zakat and tax","3% - 7%",[
 ("تعريف الزكاة وخصائصها وشروطها ومصارفها وسعرها","Zakat definition, features, conditions, channels and rate"),
 ("تعريف الضريبة وقواعد فرضها وأنواعها ونظريات الدخل الخاضع","Tax definition, imposition rules, types and taxable income theories"),
 ("التجنب والتهرب الضريبي والازدواج الضريبي","Tax avoidance, evasion and double taxation"),
 ("أوجه التشابه والاختلاف بين الزكاة والضريبة","Similarities and differences between zakat and tax")]),
("الزكاة","Zakat","20% - 30%",[
 ("الأشخاص الخاضعون ونسبة الزكاة والتزاماتهم","Liable persons, rate and obligations"),
 ("تحديد وعاء الزكاة لحاملي الدفاتر النظامية","Zakat base for regular books holders"),
 ("المصاريف جائزة وغير جائزة الحسم","Deductible and non-deductible expenses"),
 ("حالات خاصة: قابضة وأوقاف وجمعيات وتمويل وتأمين وأساس تقديري","Special cases: holding companies, awqaf, charities, finance, insurance"),
 ("إجراءات التحصيل والتقسيط والحجز وقواعد المحاسبة الزكوية","Collection, instalments, seizure and zakat accounting rules"),
 ("الربط والاعتراض والاستئناف","Assessment, objection and appeal")]),
("ضريبة الدخل","Income tax","20% - 30%",[
 ("المكلفون: الخاضعون والإقامة والمنشأة الدائمة","Taxpayers: residence and permanent establishment"),
 ("الأنشطة الخاضعة ومصدر الدخل والدخل المعفى","Taxable activities, source of income and exempt income"),
 ("المصاريف جائزة الحسم والخسائر المرحلة","Deductible expenses and carried-forward losses"),
 ("الوعاء والأسعار والتقسيط والاسترداد","Tax base, rates, instalments and refunds"),
 ("حالات خاصة: عقود طويلة الأجل وتأمين وغاز واستقطاع وتقديرية","Special cases: long-term contracts, insurance, gas, withholding"),
 ("تعديل صافي الدخل المحاسبي للإقرار وقواعد شركات الأشخاص","Adjusting accounting profit for returns; partnerships")]),
("الضريبة الانتقائية","Excise tax","5% - 15%",[
 ("تعريفها والتزامات المكلفين والبيانات الجمركية","Definition, obligations and customs declarations"),
 ("المستودع الضريبي ونقل السلع تحت التعليق الضريبي","Tax warehouse and movement under suspension"),
 ("العقوبات وحالات الإعفاء والخصم والاسترداد","Penalties, exemptions, deductions and refunds")]),
("ضريبة القيمة المضافة","Value added tax","20% - 30%",[
 ("تعريفها وخصائصها والتزامات المكلفين","Definition, features and obligations"),
 ("العقوبات والإعفاء والخصم والاسترداد","Penalties, exemption, deduction and refunds"),
 ("حالات خاصة: التوريد المفترض والاحتساب العكسي والأساس النقدي والأصول الرأسمالية","Deemed supplies, reverse charge, cash basis, capital assets"),
 ("الإقرار الضريبي لضريبة القيمة المضافة","VAT return")]),
("ضريبة التصرفات العقارية وتنظيم الهيئة ولجان الفصل","Real estate transaction tax, ZATCA regulation and dispute committees","7% - 13%",[
 ("المعاملات الخاضعة والحالات المستثناة وإجراءات الدفع","Taxable transactions, exemptions and payment procedures"),
 ("المعالجة الضريبية للبيع على الخارطة","Off-plan sales treatment"),
 ("تنظيم هيئة الزكاة والضريبة والجمارك وقواعد عمل لجان الفصل","ZATCA regulation and dispute committee rules")]),
])
OUT["law"]=("الأنظمة","Business Laws and Regulations",[
("المدخل لدراسة الأنظمة والمعاملات المالية","Introduction to law and civil transactions","11% - 18%",[
 ("مفهوم القانون وخصائص وتقسيم ومصادر ونطاق القاعدة القانونية","Concept, features, sources and scope of legal rules"),
 ("الملكية والأهلية والبيوع والإيجار والكفالة والشراكات وفق نظام المعاملات المدنية","Ownership, capacity, sales, leases, guarantee and partnerships under the Civil Transactions Law")]),
("مبادئ القانون التجاري","Principles of commercial law","5% - 7%",[
 ("الأعمال التجارية والتاجر والتزاماته والنظرية العامة للعقود التجارية","Commercial acts, the merchant and commercial contracts"),
 ("المحاكم التجارية والدفاتر التجارية والسجل التجاري","Commercial courts, commercial books and registration")]),
("الأنظمة التجارية","Commercial regulations","32% - 45%",[
 ("نظاما الإفلاس والشركات","Bankruptcy and Companies Laws"),
 ("الأوراق التجارية والعقود التجارية: الوكالة بالعمولة والوكالات والرهن التجاري والسمسرة","Commercial papers and contracts: agency, mortgage, brokerage"),
 ("مراقبة شركات التمويل والتأمين التعاوني والبنوك","Finance, cooperative insurance and banking control laws"),
 ("ضمان الحقوق بالأموال المنقولة والإيجار التمويلي","Securing rights over movables; finance lease"),
 ("الاستثمار الأجنبي والسوق المالية ولوائحها","Foreign investment and the Capital Market Law"),
 ("المنافسة والتجارة الإلكترونية والامتياز التجاري","Competition, e-commerce and franchise laws")]),
("الأنظمة ذات العلاقة بالمهنة","Profession-related regulations","14% - 32%",[
 ("مكافحة غسل الأموال ومكافحة الإرهاب وتمويله ومكافحة التستر","Anti-money laundering, counter-terrorism financing, anti-concealment"),
 ("التحكيم ونظام العمل والتأمينات الاجتماعية","Arbitration, Labor Law and social insurance"),
 ("التركة والإرث والوصية وفق نظام الأحوال الشخصية","Estate, inheritance and wills under Personal Status Law"),
 ("لائحة جمع التبرعات والوقف وفق لائحة أعمال النظارة","Donation collection regulation and waqf rules")]),
("نظام مهنة المحاسبة والمراجعة","Accounting and auditing profession law","13% - 23%",[
 ("نظام المهنة وتنظيم الهيئة السعودية للمراجعين والمحاسبين","Profession law and SOCPA organisation"),
 ("الوضع النظامي للمحاسب القانوني في نظام الشركات ومراقبة البنوك والتزاماته والعقوبات","Statutory auditor status, obligations and penalties")]),
])
OUT["bus"]=("بيئة الأعمال","Business Environment",[
("تقنية المعلومات","Information technology","15% - 29%",[
 ("علم البيانات والبيانات الضخمة والذكاء الاصطناعي","Data science, big data and AI"),
 ("الأمن السيبراني وسلسلة الكتل والخدمات السحابية","Cybersecurity, blockchain and cloud services"),
 ("التحول الرقمي وأثره على الأعمال وحوكمة تقنية المعلومات","Digital transformation and IT governance"),
 ("المراجعة المستمرة ونظم تخطيط الموارد ERP","Continuous auditing and ERP systems")]),
("التحليل والمفاهيم الاقتصادية","Economic analysis and concepts","30% - 48%",[
 ("الاقتصاد الجزئي والكلي والمرونة وتكلفة الفرصة البديلة","Micro/macroeconomics, elasticity and opportunity cost"),
 ("أنواع الأسواق: منافسة كاملة واحتكار واحتكار قلة ومنافسة احتكارية","Market structures: perfect competition, monopoly, oligopoly"),
 ("الناتج المحلي: قياسه والاسمي والحقيقي والناتج القومي","GDP measurement, nominal vs real, GNP"),
 ("التذبذب الاقتصادي والدورات والبطالة والتضخم","Business cycles, unemployment and inflation"),
 ("السياسات المالية والنظام النقدي والمصرفي","Fiscal policy and the monetary and banking system"),
 ("سوق العملات وأنظمة أسعار الصرف وميزان المدفوعات","FX markets, exchange rate regimes and balance of payments")]),
("الإدارة المالية","Financial management","30% - 48%",[
 ("هيكل رأس المال وتكلفته والرافعة المالية والمخاطر","Capital structure, cost of capital, leverage and risk"),
 ("تحليل الوضع المالي بالنسب والاتجاهات والتدفق النقدي","Ratio, trend and cash flow analysis"),
 ("طرق التقييم المالي وافتراضاتها","Valuation methods and assumptions"),
 ("مصادر التمويل: مصرفي وسندات وأسهم وخزينة","Financing sources: bank, bonds, equity, treasury"),
 ("إدارة التدفق النقدي ودورة حياة التمويل","Cash flow management and the funding lifecycle"),
 ("تقييم الشركات التي لم تصل للربحية","Valuing pre-profit companies")]),
])

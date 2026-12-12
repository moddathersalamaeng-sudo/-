"""Phase 25: stronger wrong options for the audit course bank (CRS-Q-AUDIT), same shape as supplier_fix."""
PREFIX = "Q-Q-AUDIT-"
def o(ar, en, war, wen): return (ar, en, war, wen)
FIX = {
"L01": dict(o={
  "a": o("تدقيق طرف أول لأن العميل يدقق لمصلحته", "A first-party audit, since the customer audits for itself", "الطرف الأول تدقيق المنظمة على نفسها.", "First-party is an organisation auditing itself."),
  "c": o("تدقيق طرف ثالث لأن المورد جهة خارجية", "A third-party audit, since the supplier is external", "الطرف الثالث جهة مستقلة كجهة منح الشهادة.", "Third-party is an independent body such as a certifier."),
  "d": o("تقييم مورد وليس تدقيقًا", "A supplier evaluation, not an audit", "هو تدقيق فعلي على ضوابط المورد.", "It is a real audit of the supplier's controls.")}),
"L02": dict(o={
  "a": o("بماذا: الموارد والمعدات", "With what: resources and equipment", "هذا للمعدات والموارد المادية.", "That leg is for equipment and material resources."),
  "b": o("كيف: الإجراءات وتعليمات العمل", "How: procedures and work instructions", "هذا لطريقة العمل.", "That leg is for methods."),
  "d": o("المدخلات: ما تحتاجه العملية لتبدأ", "Inputs: what the process needs to start", "المؤهلات ليست مدخلات.", "Qualifications are not inputs.")}),
"L03": dict(r=("تطابق الملاحظة وعينة السجلات وشرح المشغلين", "Observation, a record sample and operator explanations agree"), o={
  "a": o("تأكيد المشرف أن الضابط يُطبق دائمًا", "The supervisor confirming it is always done", "قول واحد بلا تحقق.", "One claim, unchecked."),
  "b": o("إجراء معتمد يصف الضابط بالتفصيل", "An approved procedure describing it in detail", "الوثيقة لا تثبت التطبيق.", "A document does not prove practice."),
  "d": o("شهادة العام الماضي ونتيجة آخر تدقيق خارجي", "Last year's certificate and the last external audit", "دليل قديم وغير مباشر.", "Old and indirect.")}),
"L04": dict(r=("المتطلب والدليل المحدد", "The requirement and the specific evidence"), o={
  "b": o("رأي المدقق في أداء مدير القسم", "The auditor's view of the manager", "ليس جزءًا من الملاحظة.", "Not part of a finding."),
  "c": o("الإجراء التصحيحي المقترح", "The proposed corrective action", "مسؤولية الجهة المدققة.", "The auditee's job."),
  "d": o("درجة خطورة الملاحظة فقط", "Only the finding's grade", "الدرجة لا تعوض المتطلب والدليل.", "A grade does not replace requirement and evidence.")}),
"SCN": dict(r=("تسجيل الملاحظة بتفاصيلها، والتحقق من سماح الطريقة بإعادة الاختبار، ورفعها ملاحظة على نظام ضبط الاختبار", "Record the specifics, check if the method allows retests, and raise a finding on test control"), o={
  "a": o("قبول السجلات لأن نسبة النجاح 100% والمواصفة مستوفاة", "Accept the records: 100% pass and the spec is met", "النسبة الكاملة نفسها مثار شك.", "A perfect rate is itself suspicious."),
  "b": o("إيقاف الخط بنفسك وإبلاغ المدير بمساءلة المشغل", "Stop the line yourself and have the operator disciplined", "ليس دور المدقق.", "Not the auditor's role."),
  "d": o("تجاهلها حفاظًا على العلاقة وذكرها شفهيًا للمدير", "Leave it out to keep relations, and mention it verbally", "يخل بالأمانة.", "It breaches honesty.")}),
"L05": dict(o={
  "a": o("يوم عطلة عندما يكون الخط هادئًا", "A holiday, when the line is quiet", "لا يُرى التشغيل الفعلي.", "Actual operation is not visible."),
  "b": o("بعد توقف الخط لمراجعة السجلات", "After the line stops, to review records", "يفوت ملاحظة التسخين.", "Misses the preheat."),
  "d": o("نهاية الوردية لمراجعة إنتاج اليوم", "End of shift, to review the day's output", "يفوت ملاحظة التسخين.", "Misses the preheat.")}),
"L06": dict(r=("الحكم على فعالية الضوابط من منظور العميل", "Judging control effectiveness from the customer's view"), o={
  "a": o("فرز الدفعة قبل الشحن", "Sorting the lot before shipping", "هذا فحص.", "That is inspection."),
  "b": o("الاستغناء عن الفحص النهائي", "Replacing final inspection", "لا يحل محله.", "It does not replace it."),
  "c": o("تقييم أداء المفتشين", "Rating the inspectors' performance", "ليس الغرض.", "Not the purpose.")}),
"L07": dict(r=("خارج نطاق التدقيق ويخل بسرية المورد", "Outside audit scope and breaches supplier confidentiality"), o={
  "b": o("مقبول إذا وقع المدقق اتفاقية سرية", "Acceptable if the auditor signs an NDA", "ما زال خارج النطاق.", "Still out of scope."),
  "c": o("ضروري لتقييم استقرار المورد المالي", "Needed to judge financial stability", "ليس من تدقيق الجودة.", "Not part of a quality audit."),
  "d": o("ممارسة جيدة إذا كان المورد استراتيجيًا", "Good practice for a strategic supplier", "خارج النطاق.", "Out of scope.")}),
"L08": dict(r=("قصير ومتكرر، بمستويات إدارية مختلفة، على النقاط الحرجة", "Short, frequent, by different management levels, on critical points"), o={
  "a": o("شامل وسنوي يغطي كل بنود النظام", "Thorough and yearly, covering every clause", "عكس طبيعته.", "The opposite."),
  "b": o("ينفذه مدققون خارجيون معتمدون", "Done by accredited external auditors", "ينفذه المديرون.", "Managers do it."),
  "c": o("يركز على مراجعة الوثائق والسجلات", "Focused on documents and records", "يركز على الميدان.", "It is in the field.")}),
"L09": dict(r=("ملخص تنفيذي بالخلاصة وأهم الملاحظات وأثرها", "An executive summary with conclusion, top findings and impact"), o={
  "a": o("قائمة الحضور وجدول الاجتماعات", "Attendance and the meeting schedule", "لا يوجه القرار.", "Does not guide decisions."),
  "c": o("قائمة البنود المدققة بترتيب المواصفة", "Clauses audited in standard order", "لا يوجه القرار.", "Does not guide decisions."),
  "d": o("أسماء المدققين ومؤهلاتهم", "Auditors' names and credentials", "ليس الأهم.", "Not what matters.")}),
"L10": dict(r=("تضارب مصالح غير مُفصح عنه يهدد الحياد", "An undisclosed conflict of interest that threatens impartiality"), o={
  "a": o("لا مشكلة إذا كانت الملاحظات موثقة", "No problem if findings are documented", "التضارب يبقى.", "The conflict remains."),
  "c": o("مقبول إذا كان المدقق محايدًا بطبعه", "Acceptable if the auditor is impartial by nature", "الطبع لا يغني عن الإفصاح.", "Character does not replace disclosure."),
  "d": o("ميزة لأن الصداقة تسهل التعاون", "A plus, as friendship eases cooperation", "يهدد الحياد.", "It threatens impartiality.")}),
"B01": dict(o={
  "a": o("طرف أول", "First-party", "تدقيق ذاتي.", "Self-audit."),
  "b": o("طرف ثالث", "Third-party", "جهة مستقلة.", "Independent body."),
  "c": o("تدقيق مشترك", "Joint audit", "مصطلح آخر.", "A different term.")}),
"B02": dict(o={
  "a": o("تدقيق نظام", "A system audit", "يغطي النظام كله.", "Covers the whole system."),
  "c": o("تدقيق منتج", "A product audit", "يركز على المنتج.", "Focuses on product."),
  "d": o("تدقيق امتثال", "A compliance audit", "يركز على المتطلبات القانونية.", "Focuses on legal requirements.")}),
"B03": dict(r=("المدقق يجمع الأدلة ويحكم عليها، ولا يصلح", "The auditor gathers and judges evidence; he does not fix"), o={
  "a": o("لا خطأ لأنه منع منتجًا معيبًا", "No error; he prevented a defect", "خرج عن دوره وأضاع الدليل.", "He left his role and lost the evidence."),
  "c": o("صحيح لأنه وفر وقت الجهة المدققة", "Right, it saved the auditee time", "ليس دوره.", "Not his role."),
  "d": o("مبادرة جيدة إذا سجلها في التقرير", "Good initiative if noted in the report", "ما زال خارج دوره.", "Still outside his role.")}),
"B04": dict(r=("المدخلات والمخرجات وبماذا وبمن وكيف والمقاييس", "Inputs, outputs, with what, with whom, how and measures"), o={
  "a": o("الأرباح والتكاليف والموارد", "Profit, cost and resources", "ليست عناصره.", "Not its elements."),
  "b": o("الأقسام والمسؤوليات والصلاحيات", "Departments, duties and authorities", "ليست عناصره.", "Not its elements."),
  "c": o("بنود المواصفة ومتطلباتها", "Standard clauses and their requirements", "ليست عناصره.", "Not its elements.")}),
"B05": dict(o={
  "b": o("بماذا", "With what", "للمعدات.", "For equipment."),
  "c": o("كيف", "How", "للأساليب.", "For methods."),
  "d": o("المقاييس", "Measures", "للمؤشرات.", "For indicators.")}),
"B06": dict(r=("تتبع الفجوة بين العناصر بأدلة من الموقع والسجلات", "Trace the gap between elements with site and record evidence"), o={
  "a": o("تسجيل ملاحظتين منفصلتين دون ربط", "Log two separate findings unlinked", "يفوت الصلة.", "Misses the link."),
  "b": o("كتابة رأيك في ضعف إدارة العملية", "Write your view of weak management", "رأي لا دليل.", "Opinion, not evidence."),
  "c": o("تصحيح التعليمات بنفسك", "Fix the instructions yourself", "ليس دورك.", "Not your role.")}),
"B07": dict(r=("البحث عما يثبت رأيه المسبق", "Looking for what proves his prior view"), o={
  "a": o("الاعتماد على قائمة تحقق ثابتة", "Relying on a fixed checklist", "ليس التعريف.", "Not the definition."),
  "c": o("الحكم على أول انطباع", "Judging on first impression", "أقرب لأثر الهالة.", "Closer to halo."),
  "d": o("التركيز على السلبيات فقط", "Focusing on negatives only", "انتقائية سلبية.", "Negative selectivity.")}),
"B08": dict(o={
  "a": o("تحيز التأكيد", "Confirmation bias", "ليس هو.", "Not this."),
  "b": o("تحيز الحداثة", "Recency bias", "ليس هو.", "Not this."),
  "c": o("الانتقائية السلبية", "Negative selectivity", "عكسه.", "The opposite.")}),
"B09": dict(r=("أين ومتى ومن وماذا بالضبط", "Where, when, who and exactly what"), o={
  "a": o("ملخص لاحق من الذاكرة", "A later summary from memory", "غير دقيق.", "Imprecise."),
  "c": o("الانطباع العام مع رقم البند", "General impression with clause number", "غير دقيق.", "Imprecise."),
  "d": o("صور فقط دون وصف", "Photos only, no description", "ناقص.", "Incomplete.")}),
"B10": dict(r=("نتائجه تغير القرارات وتكشف المخاطر قبل العملاء", "Its results change decisions and reveal risks before customers do"), o={
  "a": o("رضا المدققين والجهات المدققة عن العملية", "Auditor and auditee satisfaction with it", "ليس دليل قيمة.", "Not proof of value."),
  "c": o("تنفيذ كل التدقيقات المخطط لها في موعدها", "All planned audits done on time", "نشاط لا أثر.", "Activity, not impact."),
  "d": o("عدد الملاحظات المسجلة في كل تدقيق", "Findings logged per audit", "كمية لا قيمة.", "Quantity, not value.")}),
"B11": dict(r=("مقارنته بنتائج التدقيق الخارجي والشكاوى", "Against external-audit results and complaints"), o={
  "b": o("مقارنة عدد الملاحظات بالعام الماضي", "Findings count against last year", "لا يقيس الفعالية.", "Not effectiveness."),
  "c": o("مقارنة التكلفة بالميزانية المعتمدة", "Cost against approved budget", "لا يقيس الفعالية.", "Not effectiveness."),
  "d": o("مقارنة عدد المدققين بحجم المنظمة", "Auditor count against company size", "لا يقيس الفعالية.", "Not effectiveness.")}),
"B12": dict(r=("المؤشرات والشكاوى والتدقيقات السابقة والتغييرات وتحليل المخاطر", "Indicators, complaints, past audits, changes and risk analysis"), o={
  "a": o("الهيكل التنظيمي والوصف الوظيفي للعاملين", "The org chart and job descriptions", "ناقص.", "Incomplete."),
  "b": o("الهيكل التنظيمي وأسماء العاملين فقط", "Only the org chart and staff names", "ناقص.", "Incomplete."),
  "d": o("الإجراء وتعليمات العمل ونموذج السجلات", "The procedure, instructions and record forms", "ناقص.", "Incomplete.")}),
"B13": dict(r=("لا تعكس مخاطر كل عملية ولا تغيراتها", "It reflects neither each process's risks nor changes"), o={
  "b": o("اتساق جيد يسهل مقارنة النتائج", "Good consistency that eases comparison", "على حساب الملاءمة.", "At the cost of relevance."),
  "c": o("كفاءة لأنها توفر وقت التحضير", "Efficient, saving preparation time", "تفوت المخاطر.", "Misses risks."),
  "d": o("مقبول إذا كانت القائمة شاملة", "Acceptable if the list is complete", "الشمول لا يعني الملاءمة.", "Complete is not relevant.")}),
"B14": dict(r=("الأعلى خطرًا حسب البيانات وتحليل المخاطر", "The highest-risk ones per data and risk analysis"), o={
  "a": o("النقاط التي يقترحها صاحب العملية", "Points the process owner suggests", "قد تكون انتقائية.", "May be selective."),
  "b": o("النقاط التي ظهرت فيها ملاحظات العام الماضي", "Points with findings last year", "تاريخ جزئي.", "Partial history."),
  "d": o("النقاط الأسهل في جمع الأدلة", "Easiest for evidence", "السهولة ليست معيارًا.", "Ease is no criterion.")}),
"B15": dict(r=("في نظام الفحص الذي لا يتحقق من لغة الملصق حسب السوق", "In the inspection system, which does not check label language by market"), o={
  "b": o("في العبوتين فقط، ويكفي فرز الدفعة", "Only the two packs; sorting the lot is enough", "يتجاهل النظام.", "Ignores the system."),
  "c": o("في حجم عينة التدقيق الصغير", "In the small audit sample", "ليس السبب.", "Not the cause."),
  "d": o("في المفتش الذي أجازهما فقط", "Only the inspector who passed them", "لوم الحلقة الأخيرة.", "Blames the last link.")}),
"B16": dict(r=("الخلط بين الفحص الروتيني والتحقق المستقل من الضوابط", "Confusing routine inspection with an independent check of controls"), o={
  "b": o("التسمية صحيحة لأنه فحص كامل", "The name is right; it is a full check", "الشمول لا يجعله تدقيقًا.", "Being full does not make it an audit."),
  "c": o("لا خطأ إذا نفذه قسم الجودة", "No error if quality does it", "ليس الفارق.", "Not the difference."),
  "d": o("أفضل من التدقيق لأنه يغطي كل الوحدات", "Better than an audit, covering every unit", "غرض مختلف.", "A different purpose.")}),
"B17": dict(r=("الوظيفة والمظهر والتغليف والملصقات والوثائق", "Function, appearance, packaging, labels and documents"), o={
  "b": o("السعر ومقارنته بالمنافسين", "Price against competitors", "ليس جزءًا.", "Not part of it."),
  "c": o("تكلفة الإنتاج والهالك", "Production cost and scrap", "ليس جزءًا.", "Not part of it."),
  "d": o("الوزن والأبعاد الثانوية فقط", "Weight and minor dimensions only", "ناقص.", "Incomplete.")}),
"B18": dict(r=("ترجيح العيوب بخطورتها من منظور العميل", "Weighting defects by severity from the customer's view"), o={
  "a": o("حساب تكلفة العيوب على المنظمة", "Costing defects to the company", "ليس التعريف.", "Not the definition."),
  "c": o("عد العيوب بالتساوي بغض النظر عن نوعها", "Counting all defects equally", "عكس الفكرة.", "The opposite."),
  "d": o("تقييم المفتشين بعدد ما يكتشفونه", "Rating inspectors by defects found", "ليس التعريف.", "Not the definition.")}),
"B19": dict(r=("حسب الخطر: منتج حرج أو أداء ضعيف أو مورد جديد", "By risk: critical product, weak performance or new supplier"), o={
  "a": o("الأقرب جغرافيًا لتقليل التكلفة", "The nearest, to cut cost", "ليس معيار خطر.", "Not risk-based."),
  "b": o("الأكبر حجمًا في الإنفاق", "The largest by spend", "جزء فقط.", "Only part."),
  "d": o("بالتناوب حسب جدول ثابت", "By rotation on a fixed schedule", "يتجاهل الخطر.", "Ignores risk.")}),
"B20": dict(r=("إدارة التغيير لدى المورد لا تشمل إبلاغ العميل", "His change management leaves out customer notice"), o={
  "a": o("جودة الرمل الجديد غير المطابقة", "The new sand's nonconforming quality", "عرض لا خلل نظامي.", "A symptom."),
  "b": o("خطأ العاملين في ضبط الخلطة", "Workers mis-setting the mix", "ليس الأساس.", "Not the root."),
  "d": o("ضعف فحص الاستلام لدى المورد", "The supplier's weak receiving inspection", "ليس الأساس.", "Not the root.")}),
"B21": dict(r=("العمليات المؤثرة على المنتج المشترى", "Processes affecting the purchased product"), o={
  "a": o("ربحيته واستقراره المالي", "His profit and financial health", "خارج النطاق.", "Out of scope."),
  "b": o("سياسات الموارد البشرية لديه", "His HR policies", "خارج النطاق.", "Out of scope."),
  "d": o("نظامه الإداري كله بالتساوي", "His whole system equally", "غير مركز.", "Unfocused.")}),
"B22": dict(r=("إجراء تصحيحي وفحص مشدد للدفعات حتى الإغلاق", "Corrective action and tightened lot inspection until closure"), o={
  "a": o("إنهاء العقد عند أي ملاحظة كبرى", "End the contract on any major finding", "متسرع.", "Hasty."),
  "b": o("قبول خطة المورد دون متابعة", "Accept his plan without follow-up", "بلا تحقق.", "Unverified."),
  "c": o("تدقيق كامل آخر بعد عام", "Another full audit in a year", "بطيء.", "Too slow.")}),
"B23": dict(o={
  "b": o("يوم كامل", "A full day", "طويل.", "Too long."),
  "c": o("ساعتان", "Two hours", "طويل.", "Too long."),
  "d": o("ساعة يوميًا لكل خط", "An hour daily per line", "طويل.", "Too long.")}),
"B24": dict(r=("يفقد التدقيق غرضه: الحضور الميداني والتصحيح الفوري", "It loses its purpose: field presence and on-the-spot correction"), o={
  "a": o("ممتاز لأنه يدل على التزام الإدارة العليا", "Excellent, showing top management commitment", "توقيع بلا حضور.", "A signature without presence."),
  "c": o("مقبول إذا راجع النتائج بدقة", "Acceptable if he reviews results closely", "يفقد الغرض.", "Loses the purpose."),
  "d": o("كفاءة في استخدام وقت الإدارة", "An efficient use of his time", "يفقد الغرض.", "Loses the purpose.")}),
"B25": dict(r=("تحليل السبب ومعالجته بتدريب أو تغيير الطريقة", "Analyse and fix the cause: training or a method change"), o={
  "b": o("حذف السؤال لأنه غير واضح للعاملين", "Delete the question as unclear", "يخفي المشكلة.", "Hides the problem."),
  "c": o("تكرار التدقيق على السؤال مرتين أسبوعيًا", "Audit that question twice weekly", "لا يعالج السبب.", "Does not fix the cause."),
  "d": o("مساءلة المشغلين في الخطوط المعنية", "Hold the operators accountable", "لوم.", "Blame.")}),
"B26": dict(r=("أسئلة قصيرة بإجابة واضحة على نقاط ضبط حرجة", "Short questions with clear answers on critical control points"), o={
  "a": o("أسئلة مفتوحة تحتاج شرحًا مفصلًا", "Open questions needing detail", "طويلة.", "Too long."),
  "b": o("أسئلة عن الالتزام بالسياسات العامة", "Questions on general policy", "غير مركزة.", "Unfocused."),
  "d": o("أسئلة عن رضا العاملين", "Questions on staff satisfaction", "ليست غرضه.", "Not its purpose.")}),
"B27": dict(r=("نتائج الإفراج عن المنتج قد لا تكون موثوقة", "Product-release results may be unreliable"), o={
  "a": o("المختبر غير منظم ويحتاج ترتيبًا", "The lab is untidy", "ليس أثرًا.", "Not impact."),
  "b": o("تكلفة إعادة المعايرة العاجلة", "The cost of urgent recalibration", "ليس الأهم.", "Not the key."),
  "d": o("الأجهزة قديمة وتحتاج استبدالًا", "The instruments are old", "ليس أثرًا.", "Not impact.")}),
"B28": dict(r=("لا يقود الإدارة إلى قرار", "It does not lead management to a decision"), o={
  "b": o("لا عيب إذا كان دقيقًا", "No flaw if accurate", "الدقة لا تكفي.", "Accuracy is not enough."),
  "c": o("طويل فقط ويحتاج اختصارًا", "Just long, needs trimming", "الطول ليس الجوهر.", "Length is not the core."),
  "d": o("ينقصه جدول الحضور", "It lacks the attendance list", "ليس الخلل.", "Not the flaw.")}),
"B29": dict(r=("الهدف والخلاصة وأهم الملاحظات ونقاط القوة والدعم المطلوب", "Objective, conclusion, top findings, strengths and support needed"), o={
  "b": o("كل الملاحظات مرتبة حسب البنود", "Every finding by clause", "مكانه التفاصيل.", "Belongs in the detail."),
  "c": o("الحضور والجدول الزمني", "Attendees and schedule", "ليس الأهم.", "Not key."),
  "d": o("المنهجية وأدوات التدقيق", "Method and audit tools", "ليس الأهم.", "Not key.")}),
"B30": dict(r=("بعد التدقيق بوقت قصير، في موعد متفق عليه", "Soon after the audit, on an agreed date"), o={
  "a": o("بعد اكتمال الإجراءات التصحيحية", "After corrective actions are done", "متأخر.", "Too late."),
  "b": o("في نهاية الربع مع باقي التقارير", "At quarter end with other reports", "متأخر.", "Too late."),
  "c": o("عند طلب الإدارة فقط", "Only on management request", "غير منضبط.", "Undisciplined.")}),
"B31": dict(r=("الاعتذار بلباقة وإبلاغ مديره وإكمال التدقيق بنفس المعيار", "Decline politely, tell his manager, finish the audit to the same standard"), o={
  "a": o("إلغاء التدقيق وإبلاغ الإدارة", "Cancel the audit and tell management", "مبالغة.", "Overreaction."),
  "c": o("قبولها إذا كانت قيمتها رمزية", "Accept if it is token value", "الهدية قيمة.", "It is valuable."),
  "d": o("قبولها وتسجيلها في التقرير", "Accept and note it in the report", "تهدد الحياد.", "Threatens impartiality.")}),
"B32": dict(r=("التركيز وأسئلة التوضيح وتأكيد الفهم", "Focus, clarifying questions and confirming understanding"), o={
  "a": o("تدوين كل ما يقال حرفيًا", "Writing down every word", "ليس التعريف.", "Not the definition."),
  "c": o("الصمت التام حتى ينتهي المتحدث", "Total silence until they finish", "ناقص.", "Incomplete."),
  "d": o("مقاطعة لتوجيه الحديث للنقاط المهمة", "Interrupting to steer to key points", "عكس الفكرة.", "The opposite.")}),
"B33": dict(r=("فهم أفضل لمشكلاته، لا خوف", "A better grasp of its problems, not fear"), o={
  "b": o("قائمة طويلة بالملاحظات", "A long list of findings", "ليس الغرض.", "Not the aim."),
  "c": o("شعور بأنه اجتاز التدقيق", "A sense of having passed", "ليس الغرض.", "Not the aim."),
  "d": o("حذر أكبر في التدقيق القادم", "More caution next time", "ليس الغرض.", "Not the aim.")}),
"B34": dict(r=("عند تضارب مصالح أو نقص كفاءة لا يمكن تغطيته", "With a conflict of interest or competence gap that can't be covered"), o={
  "b": o("عند ضغط العمل في قسمه", "When his own department is busy", "ليس سببًا مقبولًا.", "Not a valid reason."),
  "c": o("عند عدم وجود وقت كافٍ للتحضير", "When there is too little prep time", "يُعالج بالتخطيط.", "Solved by planning."),
  "d": o("عند خلاف سابق مع الجهة المدققة", "After an earlier disagreement", "قد يكون تضاربًا، لكن ليس هذا المعيار.", "Possibly a conflict, but not the test.")}),
"B35": dict(r=("أدلة أقل صدقًا وتدقيق أقل قيمة", "Less honest evidence and a less valuable audit"), o={
  "a": o("أدلة أوضح لأن الضغط يكشف الحقيقة", "Clearer evidence, since pressure exposes truth", "العكس.", "The opposite."),
  "b": o("احترام أكبر للمدقق ولنتائجه", "More respect for the auditor", "العكس.", "The opposite."),
  "d": o("تدقيق أقوى وملاحظات أكثر", "A stronger audit with more findings", "العكس.", "The opposite.")}),
"B36": dict(o={
  "b": o("طرف أول", "First-party", "تدقيق ذاتي.", "Self-audit."),
  "c": o("طرف ثانٍ", "Second-party", "عميل على مورد.", "Customer on supplier."),
  "d": o("تدقيق امتثال", "Compliance audit", "مصطلح آخر.", "Another term.")}),
"B37": dict(o={
  "b": o("تدقيق نظام", "System audit", "يعتمد على الأدلة الإدارية.", "Relies on management evidence."),
  "c": o("تدقيق عملية", "Process audit", "يعتمد على الملاحظة.", "Relies on observation."),
  "d": o("تدقيق وثائق", "Document audit", "مراجعة مستندية.", "Desk review.")}),
"B38": dict(o={
  "a": o("كيف", "How", "للأساليب.", "Methods."),
  "b": o("المقاييس", "Measures", "للمؤشرات.", "Indicators."),
  "d": o("بمن", "With whom", "للأفراد.", "People.")}),
"B39": dict(r=("الاستقلالية والتحضير وفصل الحقيقة عن الرأي والوعي بالتحيز", "Independence, preparation, fact versus opinion, awareness of bias"), o={
  "a": o("قوائم تحقق ثابتة لكل التدقيقات", "Fixed checklists for every audit", "لا يحمي من التحيز.", "Does not stop bias."),
  "c": o("الصرامة الدائمة مع كل الجهات", "Constant strictness with everyone", "ليس موضوعية.", "Not objectivity."),
  "d": o("التعاطف الكامل مع الجهة المدققة", "Full sympathy with the auditee", "ليس موضوعية.", "Not objectivity.")}),
"B40": dict(r=("مراجعة تصميم البرنامج وأسلوب المدققين وتحسينهما", "Review the programme design and auditor approach, and improve them"), o={
  "a": o("توضيح أن التدقيق ليس للمساعدة بل للتحقق", "Explain audits are for checking, not helping", "يتجاهل الملاحظة.", "Ignores the feedback."),
  "c": o("تجاهلها لأن الجهات لا تحب التدقيق", "Ignore it; auditees dislike audits", "يتجاهل فرصة.", "Misses a chance."),
  "d": o("تقليل عدد التدقيقات على هذه الجهة", "Audit that unit less", "لا يحسن القيمة.", "No added value.")}),
"B41": dict(r=("التغيير مصدر لمخاطر جديدة", "Change is a source of new risks"), o={
  "a": o("لتجنب تدقيق المناطق التي تغيرت", "To skip areas that changed", "العكس.", "The opposite."),
  "b": o("لتحديث قائمة الوثائق المعتمدة", "To update the document list", "ليس الغرض.", "Not the purpose."),
  "d": o("لمجاملة صاحب العملية", "As a courtesy to the owner", "ليس الغرض.", "Not the purpose.")}),
"B42": dict(r=("من منتج جاهز للشحن أو في السوق", "From product ready to ship or in the market"), o={
  "a": o("من النماذج الأولية قبل الإنتاج", "From pre-production prototypes", "لا يمثل ما يصل للعميل.", "Not what customers get."),
  "c": o("من المواد الخام عند الاستلام", "From raw material at receipt", "مرحلة أخرى.", "Another stage."),
  "d": o("من المرتجعات فقط", "From returns only", "منحاز.", "Biased.")}),
"B43": dict(r=("سريته، فلا يسأل عما لا يتعلق بالتوريد", "His confidentiality: nothing unrelated to supply"), o={
  "b": o("حقه في رفض أي سؤال عن العمليات", "His right to refuse any process question", "العمليات في النطاق.", "Processes are in scope."),
  "c": o("أسعاره وشروط التعاقد", "His prices and terms", "ليس المقصود.", "Not the point."),
  "d": o("رأي مدققه الداخلي", "His internal auditor's view", "ليس المقصود.", "Not the point.")}),
"B44": dict(r=("الحضور الميداني ورؤية الواقع مباشرة", "Being in the field and seeing reality first-hand"), o={
  "b": o("اعتماد النتائج وتوقيعها", "Approving and signing the results", "لا يكفي.", "Not enough."),
  "c": o("مراجعة عمل المدققين الآخرين", "Checking other auditors' work", "ليس الغرض.", "Not the purpose."),
  "d": o("مراقبة أداء العاملين", "Monitoring staff", "ليس الغرض.", "Not the purpose.")}),
"B45": dict(r=("لغة الأعمال: العملاء والتكلفة والمخاطر", "Business language: customers, cost and risk"), o={
  "a": o("اللغة الفنية الدقيقة للعملية", "The process's precise technical language", "لا تصل للإدارة.", "Misses management."),
  "b": o("لغة مؤثرة تبرز خطورة الموقف", "Strong wording that stresses gravity", "غير موضوعي.", "Not objective."),
  "c": o("أرقام البنود ونصوص المتطلبات", "Clause numbers and requirement text", "لا تشرح الأثر.", "Explains no impact.")}),
"B46": dict(r=("الأمانة والحياد والسرية والكفاءة والاحترام", "Honesty, impartiality, confidentiality, competence, respect"), o={
  "b": o("الولاء للجهة المدققة وحماية سمعتها", "Loyalty to the auditee and its reputation", "يخل بالحياد.", "Breaks impartiality."),
  "c": o("الصرامة والدقة في كشف المخالفات", "Strictness in exposing breaches", "ناقص.", "Incomplete."),
  "d": o("السرعة والالتزام بالجدول", "Speed and keeping to schedule", "ناقص.", "Incomplete.")}),
"B47": dict(o={
  "a": o("أثر الهالة", "Halo effect", "عكسه.", "The opposite."),
  "b": o("تحيز الحداثة", "Recency bias", "ليس هو.", "Not this."),
  "c": o("تحيز التأكيد", "Confirmation bias", "قريب لكن ليس الأدق.", "Close, not exact.")}),
"B48": dict(r=("تحديد النقاط الحرجة التي يركز عليها التدقيق", "Finding the critical points the audit focuses on"), o={
  "a": o("تقليل مدة التدقيق إلى النصف", "Halving audit time", "ليس الغرض.", "Not the purpose."),
  "b": o("تسمية أصحاب المخاطر لمساءلتهم", "Naming risk owners to hold them to account", "ليس الغرض.", "Not the purpose."),
  "d": o("استبدال قائمة التحقق", "Replacing the checklist", "ليس الغرض.", "Not the purpose.")}),
"B49": dict(r=("تحليل سبب عدم اكتشافه وإصلاح نظام الفحص", "Analyse why inspection missed it and fix the system"), o={
  "a": o("تنبيه المفتش الذي فاته العيب", "Warn the inspector who missed it", "لوم.", "Blame."),
  "c": o("إصلاح القطعة وإكمال التدقيق", "Fix the part and carry on", "يتجاهل النظام.", "Ignores the system."),
  "d": o("زيادة حجم عينة الفحص النهائي", "Enlarge the final inspection sample", "قبل التحليل.", "Before analysis.")}),
"B50": dict(r=("منع استخدام نسخ التصميم القديمة", "Blocking old artwork versions"), o={
  "a": o("عدد العاملين في قسم الطباعة", "Print-room headcount", "ليس حرجًا.", "Not critical."),
  "b": o("جودة الورق المستخدم", "Paper quality", "أقل خطرًا.", "Lower risk."),
  "d": o("سرعة ماكينات الطباعة", "Press speed", "ليس حرجًا.", "Not critical.")}),
"B51": dict(r=("هل اختُبر كاشف المعادن بعينات مرجعية؟", "Was the metal detector tested with reference samples?"), o={
  "a": o("هل تعليمات العمل معلقة في مكانها؟", "Are work instructions posted?", "أقل أهمية.", "Less critical."),
  "b": o("هل حضر العاملون اجتماع الصباح؟", "Did staff attend the morning meeting?", "ليس حرجًا.", "Not critical."),
  "d": o("هل منطقة العمل نظيفة ومرتبة؟", "Is the area clean and tidy?", "مهم لكن أقل حرجًا.", "Less critical.")}),
"B52": dict(r=("قرارات اتخذتها الإدارة بسببه", "Decisions management took because of it"), o={
  "a": o("عدد الملاحظات الموثقة فيه", "Findings documented", "كمية.", "Quantity."),
  "b": o("اعتماد الإدارة له دون تعديل", "Approved without edits", "ليس أثرًا.", "Not impact."),
  "c": o("صدوره في الموعد المحدد", "Issued on time", "نشاط.", "Activity.")}),
"B53": dict(r=("بسياق ودليل محدد وأثر، دون حكم شخصي", "With context, specific evidence and impact, no personal judgement"), o={
  "a": o("بالبريد فقط لتجنب التوتر", "By email only to avoid tension", "يتجنب الحوار.", "Avoids dialogue."),
  "c": o("بحزم لإظهار جدية الملاحظة", "Firmly, to show it is serious", "يزيد التوتر.", "Raises tension."),
  "d": o("بتخفيفها حتى يقبلها", "Softening it until accepted", "يضيع الملاحظة.", "Loses the finding.")}),
"B54": dict(o={
  "a": o("الهيكل التنظيمي", "The org chart", "ليس المعتاد.", "Not usual."),
  "c": o("التكاليف", "Costs", "ليس المعتاد.", "Not usual."),
  "d": o("الأهداف السنوية", "Annual goals", "ليس المعتاد.", "Not usual.")}),
"B55": dict(r=("تحسن مؤشرات العمليات المدققة", "Indicators improving in audited processes"), o={
  "a": o("انخفاض عدد الملاحظات كل عام", "Fewer findings each year", "قد يعني تدقيقًا أضعف.", "May mean weaker audits."),
  "b": o("زيادة عدد المدققين المؤهلين", "More qualified auditors", "مدخل.", "An input."),
  "d": o("تنفيذ الخطة بنسبة 100%", "100% of the plan done", "نشاط.", "Activity.")}),
"B56": dict(r=("زمن الانتظار والحل من أول اتصال والشكاوى المصعدة", "Waiting time, first-contact resolution and escalations"), o={
  "b": o("عدد المكالمات اليومية لكل موظف", "Calls per agent per day", "كمية.", "Volume."),
  "c": o("نص الترحيب المعتمد للموظفين", "The approved greeting script", "تفصيل ثانوي.", "A minor detail."),
  "d": o("عدد العاملين في المركز فقط", "Only the centre's headcount", "مدخل.", "An input.")}),
"B57": dict(r=("لا؛ هو تحقق مستقل من فعالية الضوابط", "No; it independently checks that controls work"), o={
  "a": o("أحيانًا، عند قلة المفتشين", "Sometimes, when inspectors are short", "غرض مختلف.", "A different purpose."),
  "b": o("في الخدمات فقط", "In services only", "غير صحيح.", "Not true."),
  "d": o("نعم، إذا كانت العينة كبيرة", "Yes, if the sample is large", "غرض مختلف.", "A different purpose.")}),
"B58": dict(r=("تحسين المورد يحسن جودة المشتريات", "A better supplier means better purchased quality"), o={
  "a": o("لأنه يقوي العلاقة الشخصية", "It builds the personal relationship", "ليس الغرض.", "Not the aim."),
  "b": o("لأن العقد يحدد عدد التدقيقات", "Because the contract sets audit numbers", "شكلي.", "Formal only."),
  "c": o("لخفض السعر فقط", "Only to cut price", "ليس الغرض.", "Not the aim.")}),
"B59": dict(r=("إضافة سطر أثر بلغة الأعمال", "Add an impact line in business language"), o={
  "a": o("تبسيط اللغة الفنية فقط", "Just simplify the technical wording", "يفقد الدقة.", "Loses precision."),
  "b": o("إضافة صور للملاحظة", "Add photos to the finding", "لا يشرح الأثر.", "Does not explain impact."),
  "c": o("نقلها إلى ملحق التقرير", "Move it to an appendix", "يخفيها.", "Hides it.")}),
"B60": dict(r=("أسئلة مفتوحة ونبرة هادئة وشرح الغرض", "Open questions, a calm tone and explaining the purpose"), o={
  "a": o("أسئلة سريعة متتالية لكسب الوقت", "Quick-fire questions to save time", "يشبه الاستجواب.", "Feels like interrogation."),
  "b": o("التذكير بعواقب عدم التعاون", "Reminding them of consequences", "تهديد.", "A threat."),
  "c": o("أسئلة مغلقة بنعم أو لا", "Closed yes-or-no questions", "تحد من المعلومات.", "Limits information.")}),
}

# Second pass: one wrong option gets a fuller, equally plausible wording where the key was still the longest.
LONGER = {
"L03": ("b", "إجراء معتمد يصف الضابط بالتفصيل مع نموذج السجل الذي يملؤه المشغل", "An approved procedure describing the control in detail, with its record form"),
"L04": ("d", "درجة خطورة الملاحظة وموعد إغلاقها المقترح", "The finding's grade and its proposed closure date"),
"SCN": ("a", "قبول السجلات لأن نسبة النجاح 100% والمواصفة مستوفاة، مع التوصية بمراجعة دورية لطريقة الاختبار", "Accept the records, since pass is 100% and the spec is met, and recommend a periodic method review"),
"L06": ("b", "الاستغناء عن الفحص النهائي بعينة تمثل الدفعة كلها", "Replacing final inspection with a sample that represents the lot"),
"L07": ("c", "ضروري لتقييم استقرار المورد المالي وقدرته على الاستمرار", "Needed to judge the supplier's financial stability and staying power"),
"L08": ("a", "شامل وسنوي يغطي كل بنود النظام في كل الأقسام بالتساوي", "Thorough and yearly, covering every clause in every department equally"),
"L09": ("c", "قائمة البنود المدققة بترتيب المواصفة مع حالة كل بند", "Clauses audited in standard order with the status of each"),
"L10": ("c", "مقبول إذا كان المدقق محايدًا بطبعه ولم تظهر ملاحظات منحازة", "Acceptable if the auditor is impartial by nature and no findings look biased"),
"B03": ("d", "مبادرة جيدة إذا سجلها في التقرير وأبلغ صاحب العملية بها", "Good initiative if he records it and tells the process owner"),
"B04": ("b", "الأقسام والمسؤوليات والصلاحيات والعلاقات بين الإدارات", "Departments, duties, authorities and links between them"),
"B06": ("a", "تسجيل ملاحظتين منفصلتين، واحدة للمؤشر وأخرى للتعليمات", "Log two separate findings, one for the indicator, one for the instructions"),
"B07": ("c", "الحكم على الجهة كلها من أول انطباع عنها", "Judging the whole unit from the first impression"),
"B10": ("c", "تنفيذ كل التدقيقات المخطط لها في موعدها مع إغلاق كل الملاحظات", "All planned audits done on time and every finding closed"),
"B11": ("b", "مقارنة عدد الملاحظات بالعام الماضي لكل قسم", "Findings count against last year for each department"),
"B12": ("d", "الإجراء وتعليمات العمل ونموذج السجلات وقائمة التحقق المعتمدة", "The procedure, work instructions, record forms and approved checklist"),
"B13": ("d", "مقبول إذا كانت القائمة شاملة لكل بنود المواصفة", "Acceptable if the list covers every clause of the standard"),
"B14": ("b", "النقاط التي ظهرت فيها ملاحظات في التدقيق الداخلي الماضي", "Points that had findings in the last internal audit"),
"B15": ("b", "في العبوتين فقط، ويكفي فرز الدفعة وإعادة تغليف المعيب منها", "Only in the two packs; sorting the lot and repacking is enough"),
"B16": ("d", "أفضل من التدقيق لأنه يغطي كل الوحدات بدل عينة صغيرة", "Better than an audit, since it covers every unit instead of a small sample"),
"B17": ("d", "الوزن والأبعاد الثانوية وشهادة المادة الخام", "Weight, minor dimensions and the raw-material certificate"),
"B18": ("d", "تقييم المفتشين حسب عدد العيوب التي يكتشفونها", "Rating inspectors by the number of defects they find"),
"B19": ("d", "بالتناوب حسب جدول ثابت يغطي كل الموردين خلال ثلاث سنوات", "By rotation on a fixed schedule covering all suppliers in three years"),
"B20": ("d", "ضعف فحص الاستلام لدى المورد للمواد الخام", "The supplier's weak receiving inspection of raw materials"),
"B21": ("d", "نظامه الإداري كله بالتساوي وفق بنود المواصفة", "His whole management system equally, clause by clause"),
"B22": ("b", "قبول خطة المورد وانتظار التدقيق الدوري التالي للتحقق", "Accept his plan and wait for the next routine audit to check"),
"B24": ("a", "ممتاز لأنه يدل على التزام الإدارة العليا بمتابعة النتائج", "Excellent, since it shows top management follows up the results"),
"B25": ("c", "تكرار التدقيق على هذا السؤال مرتين أسبوعيًا حتى يتحسن", "Audit that question twice weekly until it improves"),
"B26": ("a", "أسئلة مفتوحة تحتاج شرحًا مفصلًا من العامل عن طريقة عمله", "Open questions asking workers to explain their methods in detail"),
"B29": ("b", "كل الملاحظات مرتبة حسب البنود مع الأدلة الكاملة لكل منها", "Every finding by clause, with the full evidence for each"),
"B31": ("c", "قبولها إذا كانت قيمتها رمزية وتسجيلها في سجل الهدايا", "Accept it if of token value and record it in the gifts log"),
"B32": ("a", "تدوين كل ما يقوله المتحدث حرفيًا حتى لا يضيع أي دليل", "Writing down every word so no evidence is lost"),
"B34": ("c", "عند عدم وجود وقت كافٍ للتحضير ودراسة وثائق العملية", "When there is too little time to prepare and study the documents"),
"B39": ("a", "قوائم تحقق ثابتة لكل التدقيقات حتى تتساوى معاملة كل الجهات", "Fixed checklists for every audit so all units are treated alike"),
"B40": ("a", "توضيح أن التدقيق ليس للمساعدة بل للتحقق من الالتزام بالمتطلبات", "Explain audits are for checking compliance, not for helping"),
"B43": ("b", "حقه في رفض أي سؤال عن العمليات التي يعتبرها سرًا صناعيًا", "His right to refuse any question on processes he calls trade secrets"),
"B44": ("c", "مراجعة عمل المدققين الآخرين والتأكد من دقة نتائجهم", "Checking other auditors' work and the accuracy of their results"),
"B46": ("b", "الولاء للجهة المدققة وحماية سمعتها أمام الإدارة", "Loyalty to the auditee and protecting its standing with management"),
"B48": ("b", "تسمية أصحاب المخاطر لمساءلتهم عن النتائج", "Naming risk owners to hold them to account"),
"B49": ("d", "زيادة حجم عينة الفحص النهائي لهذا المنتج", "Enlarge the final inspection sample for this product"),
"B51": ("a", "هل تعليمات العمل معلقة في مكانها ومحدثة؟", "Are work instructions posted where needed and up to date?"),
"B53": ("c", "بحزم ووضوح لإظهار جدية الملاحظة وعدم قابليتها للنقاش", "Firmly and plainly, to show the finding is serious and not up for debate"),
"B56": ("b", "عدد المكالمات اليومية لكل موظف ومدة كل مكالمة", "Calls per agent per day and the length of each"),
"B57": ("d", "نعم، إذا كانت العينة كبيرة بما يكفي", "Yes, if the sample is large enough"),
"B58": ("b", "لأن العقد يحدد عدد التدقيقات المطلوبة سنويًا", "Because the contract sets a number of audits per year"),
"B60": ("a", "أسئلة سريعة متتالية لكسب الوقت وتغطية كل البنود", "Quick-fire questions to save time and cover every clause"),
"B30": ("a", "بعد اكتمال الإجراءات التصحيحية لكل الملاحظات", "After corrective actions on every finding are done"),
"B42": ("a", "من النماذج الأولية قبل بدء الإنتاج", "From prototypes before production starts"),
"B52": ("b", "اعتماد الإدارة له دون أي تعديل", "Management approving it with no edits"),
"B27": ("b", "تكلفة إعادة المعايرة العاجلة وتوقف المختبر عن العمل", "The cost of urgent recalibration and lab downtime"),
"B28": ("c", "طويل فقط ويحتاج اختصارًا إلى عشر صفحات", "It is just long and needs cutting to ten pages"),
"B33": ("c", "شعور بأنه اجتاز التدقيق بأقل الملاحظات", "A sense of passing with the fewest findings"),
"B45": ("b", "لغة مؤثرة تبرز خطورة الموقف أمام الإدارة", "Strong wording that stresses the gravity to management"),
"B55": ("a", "انخفاض عدد الملاحظات المسجلة كل عام", "Fewer findings logged each year"),
"B59": ("b", "إضافة صور وأمثلة توضيحية للملاحظة", "Add photos and worked examples to the finding"),
}
for _sfx, (_id, _ar, _en) in LONGER.items():
    _spec = FIX[_sfx]["o"]; _a, _e, _war, _wen = _spec[_id]; _spec[_id] = (_ar, _en, _war, _wen)

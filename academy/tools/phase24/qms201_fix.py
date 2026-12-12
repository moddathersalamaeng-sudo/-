"""Phase 25: stronger wrong options for the quality-management foundations bank (CRS-QMS-201)."""
PREFIX = "Q-QMS-201-"
def o(ar, en, war, wen): return (ar, en, war, wen)
FIX = {
"L01": dict(o={
  "a": o("قياس قطر كل عمود عاشر على خط الإنتاج وتسجيل النتيجة", "Measuring the diameter of every tenth shaft on the line and logging it", "قياس المنتج ضبط جودة.", "Measuring product is control."),
  "b": o("رفض دفعة لم تجتز اختبار الشد", "Rejecting a batch that fails the tensile test", "قرار على المنتج: ضبط جودة.", "A product decision: control."),
  "d": o("فرز القطع السليمة من المعيبة قبل الشحن", "Sorting good parts from bad before shipping", "ضبط جودة.", "Control.")}),
"L02": dict(o={
  "b": o("بالموردين الرئيسيين ثم المدخلات التي يقدمونها", "With the main suppliers, then the inputs they provide", "البداية من العميل.", "Start from the customer."),
  "c": o("بالهيكل التنظيمي لتحديد من يملك كل خطوة", "With the org chart, to see who owns each step", "ليس نقطة البداية.", "Not the starting point."),
  "d": o("بكل نشاط تفصيلي بترتيب حدوثه", "With every detailed activity in order", "مستوى تفصيل خاطئ.", "Wrong level of detail.")}),
"L03": dict(o={
  "a": o("حاجة أساسية", "A basic need", "غيابها يسبب استياء، ولم يطلبها أحد هنا.", "Absence angers; nobody asked here."),
  "b": o("حاجة أداء", "A performance need", "الرضا يزيد خطيًا معها.", "Satisfaction rises linearly."),
  "c": o("خاصية عكسية", "A reverse feature", "تزعج بعض العملاء.", "Annoys some customers.")}),
"L04": dict(r=("خفض مطالبات الضمان من 2.1% إلى 1.0% بحلول يونيو 2027، بمسؤولية مدير الخدمة", "Cut warranty claims from 2.1% to 1.0% by June 2027, owned by the Service Manager"), o={
  "a": o("عقد اجتماع جودة شهري بحضور كل مديري الأقسام ومتابعة القرارات", "Monthly quality meetings with all managers and action follow-up", "نشاط لا هدف.", "An activity, not an objective."),
  "c": o("الوصول إلى جودة عالمية المستوى خلال ثلاث سنوات", "World-class quality within three years", "غير قابل للقياس.", "Not measurable."),
  "d": o("خفض العيوب في كل خطوط الإنتاج", "Reduce defects on every line", "بلا رقم أو موعد.", "No number or date.")}),
"SCN": dict(r=("الاتفاق مع العميل على المتطلب وقياس التسليم كما يعيشه هو", "Agree the requirement with the client and measure delivery as they experience it"), o={
  "a": o("إرسال رقم 97% للعميل مع شرح طريقة حسابه بالتفصيل", "Send the client the 97% figure with a detailed note on how it is calculated", "يدافع عن مقياس لا يعكس تجربته.", "Defends a measure that misses his experience."),
  "b": o("إضافة فحص نهائي قبل الإرسال", "Add a final inspection before dispatch", "لا يعالج الفجوة في التعريف.", "Misses the definition gap."),
  "d": o("استبدال مقاول النقل", "Replace the transport contractor", "قبل فهم المشكلة.", "Before understanding the problem.")}),
"L05": dict(r=("الفحص يكتشف ولا يمنع، والوقاية في العملية هي المطلوبة", "Inspection detects but does not prevent; prevention in the process is needed"), o={
  "a": o("عدد المفتشين ما زال أقل من المطلوب لحجم الإنتاج", "There are still too few inspectors for the output", "يعالج بالمزيد من نفس الحل.", "More of the same fix."),
  "b": o("الفحص لا يغطي الوردية الليلية", "Inspection does not cover nights", "ليس الجوهر.", "Not the core."),
  "d": o("المشكلة في تدريب المفتشين الجدد فقط", "Only the new inspectors' training", "ليس الجوهر.", "Not the core.")}),
"L06": dict(r=("معظمها من النظام لا من الأفراد", "Most come from the system, not individuals"), o={
  "b": o("معظمها من ضعف التزام العاملين بالتعليمات", "Most come from workers ignoring instructions", "عكس فكرته.", "The opposite."),
  "c": o("معظمها من تغير متطلبات العملاء", "Most from changing customer needs", "ليس فكرته.", "Not his idea."),
  "d": o("معظمها من الموردين", "Most from suppliers", "ليس فكرته.", "Not his idea.")}),
"L07": dict(r=("يمررون الشكوك ويخفون المشكلات", "People pass on doubts and hide problems"), o={
  "b": o("جودة أعلى لأن الجميع يعمل بحذر أكبر", "Higher quality, as everyone works more carefully", "العكس.", "The opposite."),
  "c": o("انضباط أفضل في الجدول", "Better schedule discipline", "على حساب الجودة.", "At quality's cost."),
  "d": o("لا أثر لأن الرسالة الرسمية واضحة", "No effect; the official message is clear", "السلوك أقوى من الشعار.", "Behaviour beats slogans.")}),
"L08": dict(o={
  "b": o("الملموسية", "Tangibles", "للمظهر والمرافق.", "Appearance and facilities."),
  "c": o("التعاطف", "Empathy", "للاهتمام الفردي.", "Individual care."),
  "d": o("الاستجابة", "Responsiveness", "للسرعة في الخدمة.", "Speed of service.")}),
"L09": dict(r=("مؤشرات نشاط لا نتائج، أو أهداف سهلة", "Activity indicators, not results, or easy targets"), o={
  "a": o("ألوان اللوحة لا تعكس الحدود الصحيحة", "The board's colours use the wrong limits", "سطحي.", "Superficial."),
  "c": o("العملاء يقارنون بمنافسين أعلى سعرًا", "Customers compare with pricier rivals", "تبرير.", "An excuse."),
  "d": o("البيانات لا تُحدث بسرعة كافية", "Data are not updated fast enough", "ليس الأرجح.", "Less likely.")}),
"L10": dict(r=("رفض مهذب مع بدائل مشروعة، والتصعيد إن استمر الضغط", "Polite refusal with legitimate alternatives, escalating if pressure continues"), o={
  "a": o("التوقيع مع ملاحظة مكتوبة في السجل الداخلي بأن الدفعة لم تُختبر", "Sign, with a note in the internal log that the lot was untested", "شهادة كاذبة.", "A false certificate."),
  "b": o("الاستقالة فورًا", "Resign at once", "ليست الخطوة الأولى.", "Not the first step."),
  "d": o("التوقيع إذا تعهد المدير كتابيًا بالمسؤولية", "Sign if the manager takes responsibility in writing", "ما زالت كاذبة.", "Still false.")}),
"B01": dict(r=("مدى وفاء الخصائص بالمتطلبات", "How far characteristics meet requirements"), o={
  "a": o("الفخامة وجودة الخامات المستخدمة", "Luxury and premium materials", "ليس التعريف.", "Not the definition."),
  "b": o("السعر الأعلى مقابل قيمة أكبر", "A higher price for more value", "ليس التعريف.", "Not the definition."),
  "c": o("غياب الشكاوى عن المنتج", "No complaints about the product", "ناقص.", "Incomplete.")}),
"B02": dict(r=("العملية والنظام لمنع العيوب وبناء الثقة", "Process and system, to prevent defects and build confidence"), o={
  "a": o("وعود التسويق المتعلقة بالجودة", "Marketing's quality promises", "ليس المقصود.", "Not it."),
  "c": o("فحص المنتج النهائي وفرز المعيب منه قبل الشحن", "Final product inspection and sorting before shipping", "هذا ضبط.", "That is control."),
  "d": o("مؤشرات المبيعات والرضا", "Sales and satisfaction figures", "ليس المقصود.", "Not it.")}),
"B03": dict(o={
  "a": o("المتطلبات القانونية فقط", "Legal ones only", "ناقص.", "Incomplete."),
  "b": o("ما يكتبه العميل في أمر الشراء", "What the customer writes in the order", "صريحة.", "Stated."),
  "d": o("ما يرد في ملحق العقد الفني", "What the technical annex states", "صريحة.", "Stated.")}),
"B04": dict(o={
  "a": o("ضمان جودة", "Quality assurance", "يركز على النظام.", "System-focused."),
  "b": o("تخطيط جودة", "Quality planning", "يسبق الإنتاج.", "Precedes production."),
  "c": o("تحسين جودة", "Quality improvement", "ليس هذا.", "Not this.")}),
"B05": dict(r=("تحديد حدود العملية وموردي المدخلات ومستلمي المخرجات", "Setting process boundaries, input suppliers and output receivers"), o={
  "a": o("قياس زمن دورة كل خطوة بدقة لحساب الطاقة", "Timing each step precisely to calculate capacity", "ليس غرضه.", "Not its aim."),
  "c": o("حساب تكلفة العملية", "Costing the process", "ليس غرضه.", "Not its aim."),
  "d": o("تقييم الوظائف", "Job evaluation", "ليس غرضه.", "Not its aim.")}),
"B06": dict(r=("المشتريات عميل لمن يرسل الطلب", "Purchasing is the customer of whoever sends the request"), o={
  "a": o("المدير المالي لأنه يعتمد الإنفاق", "The CFO, who approves spend", "ليس العميل الداخلي هنا.", "Not the internal customer here."),
  "c": o("المورد الخارجي الذي سيتسلم أمر الشراء", "The external supplier who gets the PO", "ليس داخليًا.", "Not internal."),
  "d": o("الإدارة التي ستستخدم المشتريات لاحقًا فقط", "Only the department that later uses the goods", "يغفل اتجاه العلاقة.", "Misses the direction.")}),
"B07": dict(r=("من إدارة العمليات المترابطة كنظام", "From managing linked processes as a system"), o={
  "a": o("من جهد فردي متميز في كل قسم", "From outstanding individual effort in each department", "غير مستدام.", "Not sustainable."),
  "b": o("من التوفيق", "Luck", "لا.", "No."),
  "c": o("من فحص نهائي محكم", "A tight final inspection", "لا يصنع الاتساق.", "Builds no consistency.")}),
"B08": dict(o={
  "a": o("خاصية مبهجة", "A delighter", "متوقعة.", "Expected."),
  "b": o("خاصية أداء", "Performance", "ليست خطية.", "Not linear."),
  "c": o("خاصية محايدة", "Indifferent", "يلاحظ غيابها.", "Absence is noticed.")}),
"B09": dict(o={
  "a": o("خاصية مبهجة دائمًا", "Always a delighter", "تغيرت مع الزمن.", "Changed over time."),
  "c": o("خاصية أساسية فقط", "Basic only", "كلما زادت زاد الرضا.", "More gives more satisfaction."),
  "d": o("خاصية محايدة", "Indifferent", "ليست كذلك.", "Not so.")}),
"B10": dict(r=("محاولة الإبهار قبل تأمين الأساسيات", "Trying to delight before securing basics"), o={
  "a": o("استراتيجية ذكية لتمييز الفندق عن المنافسين", "A smart way to stand out from competitors", "الأساس مفقود.", "Basics are missing."),
  "b": o("الهدايا قليلة", "Too few gifts", "ليس الخطأ.", "Not the error."),
  "d": o("الهدايا تعوض الغرف", "Gifts make up for rooms", "لا تعوض.", "They do not.")}),
"B11": dict(o={
  "a": o("تصبح مزعجة للعملاء", "Become annoying", "لا.", "No."),
  "c": o("تختفي من المنتج", "Vanish from the product", "لا.", "No."),
  "d": o("تبقى مبهجة إذا حافظت على جودتها", "Stay delighters if quality holds", "تصبح متوقعة.", "They become expected.")}),
"B12": dict(r=("يحول متطلبات العميل إلى خصائص ثم عمليات وضوابط", "Turns customer needs into characteristics, then processes and controls"), o={
  "a": o("يحدد الميزانية والرواتب لفريق الجودة", "Sets the quality team's budget and pay", "ليس دوره.", "Not its role."),
  "b": o("يحدد نقاط الفحص فقط", "Only sets inspection points", "ناقص.", "Incomplete."),
  "d": o("يكتب رسائل التسويق", "Writes marketing copy", "ليس دوره.", "Not its role.")}),
"B13": dict(r=("من السياسة واحتياجات العملاء", "From policy and customer needs"), o={
  "b": o("من رغبات الأقسام", "Department wishes", "غير مترابط.", "Unlinked."),
  "c": o("من أهداف الأقسام كما اقترحتها", "From departmental goals as proposed", "غير مترابط.", "Unlinked."),
  "d": o("من مقارنة المنافسين فقط", "Competitors only", "ناقص.", "Incomplete.")}),
"B14": dict(r=("ماذا يُضبط وكيف يُقاس ومن المسؤول وخطة الاستجابة", "What is controlled, how measured, who owns it, and the reaction plan"), o={
  "a": o("تكلفة الضبط ومقارنتها بتكلفة العيوب المحتملة", "Cost of control against likely defect cost", "ليس الأساس.", "Not the basis."),
  "b": o("المورد الذي يقدم أداة القياس", "Who supplies the gauge", "ثانوي.", "Secondary."),
  "c": o("لا أسئلة إذا كانت العملية مستقرة", "None if the process is stable", "خطأ.", "Wrong.")}),
"B15": dict(r=("التعب وتشابه العيوب والتكرار", "Fatigue, look-alike defects and repetition"), o={
  "a": o("لأنه سريع جدًا", "It is too fast", "ليس السبب.", "Not the reason."),
  "b": o("لأن المفتشين غير مدربين عادة على العيوب النادرة", "Inspectors are usually not trained on rare defects", "جزئي.", "Partial."),
  "c": o("بل يكتشف كل العيوب", "It does catch all", "غير صحيح.", "Not true.")}),
"B16": dict(r=("ضابط وقائي مدمج في العملية", "A preventive control built into the process"), o={
  "a": o("فحص نهائي يدوي بعد التعبئة", "Manual final inspection after packing", "ليس هذا.", "Not this."),
  "b": o("تدقيق سنوي على العملية", "A yearly process audit", "ليس هذا.", "Not this."),
  "c": o("فحص استلام لدى العميل", "Receiving inspection at the customer", "ليس هذا.", "Not this.")}),
"B17": dict(r=("تدريجيًا مع إثبات قدرة العملية", "Gradually as process capability is proven"), o={
  "a": o("بمجرد استقرار النتائج لمدة شهر واحد", "As soon as results are steady for one month", "مبكر.", "Too early."),
  "b": o("عند ضغط الميزانية", "When budget is tight", "ليس معيارًا.", "Not a criterion."),
  "d": o("فورًا بعد التدقيق الخارجي", "Right after the external audit", "ليس معيارًا.", "Not a criterion.")}),
"B18": dict(o={
  "b": o("التخطيط والتنفيذ والفحص", "Plan, do and inspect", "ليست ثلاثيته.", "Not his trilogy."),
  "c": o("الوقاية والكشف والتصحيح", "Prevent, detect and correct", "ليست ثلاثيته.", "Not his trilogy."),
  "d": o("القياس والتحليل والتصحيح", "Measure, analyse and correct", "ليست ثلاثيته.", "Not his trilogy.")}),
"B19": dict(r=("المطابقة للمتطلبات والوقاية وتكلفة عدم المطابقة", "Conformance, prevention and the cost of nonconformance"), o={
  "a": o("حلقات الجودة ومشاركة العاملين في حل المشكلات", "Quality circles and worker problem-solving", "إيشيكاوا.", "Ishikawa."),
  "c": o("خرائط الضبط", "Control charts", "شيوهارت.", "Shewhart."),
  "d": o("نموذج كانو", "The Kano model", "كانو.", "Kano.")}),
"B20": dict(r=("الأدوات البسيطة والسبب والنتيجة ومشاركة الجميع", "Simple tools, cause-and-effect and everyone taking part"), o={
  "a": o("الثلاثية: تخطيط وضبط وتحسين", "The trilogy: plan, control, improve", "جوران.", "Juran."),
  "b": o("صفر عيوب وتكلفة عدم المطابقة", "Zero defects and cost of nonconformance", "كروسبي.", "Crosby."),
  "d": o("تكلفة الجودة", "Cost of quality", "فيجنباوم وجوران.", "Feigenbaum and Juran.")}),
"B21": dict(r=("الشعارات والعقاب يولدان الخوف والإخفاء؛ أصلح النظام", "Slogans and punishment breed fear and hiding; fix the system"), o={
  "a": o("ممتازة لأنها تربط الجودة بالمسؤولية الفردية بوضوح", "Excellent, as it clearly ties quality to individual accountability", "عكس رأيه.", "The opposite."),
  "b": o("ضرورية في البداية فقط", "Needed only at the start", "عكس رأيه.", "The opposite."),
  "c": o("محايدة الأثر", "Neutral", "عكس رأيه.", "The opposite.")}),
"B22": dict(r=("الجودة مسؤولية الإدارة ونظام، لا حملة", "Quality is management's job and a system, not a campaign"), o={
  "a": o("الجودة مكلفة دائمًا لكنها تستحق الاستثمار على المدى الطويل", "Quality always costs more but pays off over time", "ليس فكرهم.", "Not their view."),
  "b": o("للمصانع فقط", "For factories only", "لا.", "No."),
  "d": o("وظيفة المفتش أساسًا", "Mainly the inspector's job", "لا.", "No.")}),
"B23": dict(o={
  "a": o("الفحص الشامل", "Full inspection", "ليس مبدأ.", "Not a principle."),
  "b": o("المركزية في القرار", "Centralised decisions", "ليس مبدأ.", "Not a principle."),
  "d": o("تحقيق الربح أولًا", "Profit first", "ليس مبدأ.", "Not a principle.")}),
"B24": dict(r=("تزايد إيقاف الخط مبكرًا عند الشك", "More early line stops on doubt"), o={
  "a": o("طول دليل الجودة وعدد إجراءاته المعتمدة", "Manual length and number of approved procedures", "ورق.", "Paper."),
  "c": o("عدد الملصقات التوعوية", "Number of awareness posters", "شكلي.", "Cosmetic."),
  "d": o("رضا المديرين", "Managers' satisfaction", "ليس مؤشرًا.", "Not an indicator.")}),
"B25": dict(r=("مناقشة القرارات بأثرها على العميل", "Discussing decisions by their effect on the customer"), o={
  "a": o("الرد على الشكاوى خلال أسبوع بخطاب موحد", "Answering complaints within a week with a standard letter", "شكلي.", "Formal only."),
  "c": o("رفع الأسعار مع تحسين التغليف", "Raising prices with nicer packaging", "ليس سلوكًا.", "Not a behaviour."),
  "d": o("تقليل التواصل المباشر", "Less direct contact", "عكس.", "Opposite.")}),
"B26": dict(r=("ما يفعله الناس حين لا يراقبهم أحد", "What people do when nobody is watching"), o={
  "b": o("الشعارات المعلقة في المصنع والمكاتب", "Slogans displayed in the plant and offices", "شكل.", "Form."),
  "c": o("الشهادات الحاصل عليها", "Certificates held", "شكل.", "Form."),
  "d": o("الإجراءات الموثقة", "Documented procedures", "ورق.", "Paper.")}),
"B27": dict(r=("تُنتج وتُستهلك غالبًا في اللحظة نفسها", "It is usually produced and consumed at once"), o={
  "a": o("بل يمكن فحصها دائمًا بعينة من العملاء", "It always can be, with a sample of customers", "بعد التقديم.", "After delivery."),
  "c": o("لأنها رخيصة", "It is cheap", "ليس السبب.", "Not the reason."),
  "d": o("لأنها آلية", "It is automated", "ليس السبب.", "Not the reason.")}),
"B28": dict(r=("الضمان (اللباقة والكفاءة)", "Assurance (courtesy and competence)"), o={
  "a": o("الاستجابة وسرعة الخدمة", "Responsiveness and speed of service", "ليس هذا.", "Not this."),
  "c": o("الملموسية", "Tangibles", "ليس هذا.", "Not this."),
  "d": o("الاعتمادية", "Reliability", "ليس هذا.", "Not this.")}),
"B29": dict(o={
  "a": o("الضمان", "Assurance", "العلاج دقيق.", "Treatment is accurate."),
  "b": o("التعاطف", "Empathy", "ليس المشكلة.", "Not the issue."),
  "d": o("الاعتمادية", "Reliability", "العلاج دقيق.", "Treatment is accurate.")}),
"B30": dict(r=("الفجوة بين التوقع والإدراك", "The gap between expectation and perception"), o={
  "a": o("عدد الموظفين في نقاط الخدمة", "Staff at service points", "مدخل.", "An input."),
  "c": o("السعر وحده مقارنة بالمنافسين", "Price alone against rivals", "ناقص.", "Incomplete."),
  "d": o("الديكور والمظهر وحدهما", "Décor and look alone", "ناقص.", "Incomplete.")}),
"B31": dict(r=("الاستثمار في الملموسية بدل الاستجابة", "Investing in tangibles instead of responsiveness"), o={
  "a": o("قرار ذكي لأن الانطباع الأول يحدد رأي النزيل", "Smart, since first impressions shape the guest's view", "يتجاهل الشكوى.", "Ignores the complaint."),
  "b": o("الديكور غير كافٍ", "Not enough décor", "لا.", "No."),
  "d": o("لا خطأ إذا ارتفع التقييم", "No error if ratings rose", "يتجاهل الشكوى.", "Ignores the complaint.")}),
"B32": dict(r=("عدد قليل نسبيًا، مثل 6 إلى 10", "Relatively few, say 6 to 10"), o={
  "a": o("مؤشر واحد شامل", "One overall indicator", "ناقص.", "Too few."),
  "b": o("مؤشر لكل عملية وكل قسم في المنظمة", "One for every process and department", "كثير.", "Too many."),
  "d": o("أكبر عدد ممكن", "As many as possible", "كثير.", "Too many.")}),
"B33": dict(r=("نسبة فحوص حرارة التخزين المنفذة", "Share of storage-temperature checks done"), o={
  "b": o("عدد الشكاوى الشهرية المسجلة", "Monthly complaints logged", "مؤشر لاحق.", "Lagging."),
  "c": o("عدد الأطباق المرتجعة يوميًا", "Dishes returned daily", "مؤشر لاحق.", "Lagging."),
  "d": o("التقييمات السلبية على الإنترنت", "Negative online reviews", "مؤشر لاحق.", "Lagging.")}),
"B34": dict(r=("يُحذف", "It is dropped"), o={
  "a": o("يُبقى للأرشيف", "Kept for the record", "عبء.", "Clutter."),
  "c": o("يُراقب أكثر", "Watched more", "لا.", "No."),
  "d": o("يُلون بالأحمر", "Marked red", "لا.", "No.")}),
"B35": dict(r=("مؤشرات قليلة متوازنة باتجاهاتها، تُناقش بانتظام بقرارات", "A few balanced indicators with trends, discussed regularly with decisions"), o={
  "a": o("إلغاء اللوحة والاكتفاء بتقرير شهري مكتوب", "Drop the board and use a monthly written report", "يفقد المتابعة.", "Loses follow-up."),
  "c": o("إضافة مؤشرات لتغطية كل الأقسام", "Add indicators for every department", "يزيد المشكلة.", "Worse."),
  "d": o("ألوان أوضح", "Clearer colours", "سطحي.", "Superficial.")}),
"B36": dict(r=("الاتجاهات تكشف التغير الحقيقي لا الضجيج", "Trends show real change, not noise"), o={
  "a": o("لأنها أجمل في العرض أمام الإدارة", "They look better in front of management", "شكلي.", "Cosmetic."),
  "b": o("لا فرق", "No difference", "خطأ.", "Wrong."),
  "c": o("لأنها تأخذ مساحة أقل", "They take less space", "ليس السبب.", "Not the reason.")}),
"B37": dict(r=("مستشار ومحفز ومحلل وحارس للنزاهة", "Adviser, catalyst, analyst and guardian of integrity"), o={
  "a": o("كاتب الإجراءات ومراجع الوثائق في المنظمة", "The organisation's procedure writer and document reviewer", "ناقص.", "Incomplete."),
  "c": o("شرطي الجودة", "A quality police officer", "خطأ.", "Wrong."),
  "d": o("المالك الوحيد للجودة", "Sole owner of quality", "خطأ.", "Wrong.")}),
"B38": dict(r=("أصحاب العمليات لا يملكون الجودة", "Process owners do not own quality"), o={
  "a": o("لا عيب إذا كان قسم الجودة كبيرًا ومؤهلًا", "No flaw if quality is large and skilled", "يغفل الملكية.", "Misses ownership."),
  "b": o("ميزانية منخفضة", "Low budget", "ليس الجوهر.", "Not the core."),
  "d": o("القسم صغير", "Small department", "ليس الجوهر.", "Not the core.")}),
"B39": dict(r=("رفض واضح مع بدائل مشروعة، مسجل", "A clear refusal with legitimate alternatives, recorded"), o={
  "a": o("الموافقة مرة واحدة مع تسجيل التعديل في ملاحظة داخلية", "Agree once and note the change internally", "تلاعب.", "Falsification."),
  "b": o("التجاهل", "Ignore it", "لا يكفي.", "Not enough."),
  "c": o("التعديل في الحدود المسموحة فقط", "Tweak only within tolerance", "ما زال تلاعبًا.", "Still falsification.")}),
"B40": dict(r=("الأمانة في البيانات والإفصاح عن المخاطر", "Honesty in data and disclosing risks"), o={
  "a": o("الولاء للمدير المباشر وحماية قرارات القسم", "Loyalty to the boss and protecting department decisions", "ليس أخلاقيات.", "Not ethics."),
  "b": o("إخفاء الأخطاء الصغيرة", "Hiding small errors", "لا.", "No."),
  "c": o("تجنب الخلاف", "Avoiding conflict", "ليس أخلاقيات.", "Not ethics.")}),
"B41": dict(r=("مد الجودة إلى القيادة والثقافة والتحسين في المنظمة كلها", "Extending quality to leadership, culture and improvement company-wide"), o={
  "a": o("شهادة نظام إدارة الجودة مع برنامج تدقيق داخلي سنوي", "A QMS certificate with a yearly internal audit programme", "ناقص.", "Incomplete."),
  "c": o("فحص كل شيء", "Inspecting everything", "لا.", "No."),
  "d": o("قسم جودة كبير", "A big quality department", "لا.", "No.")}),
"B42": dict(o={
  "a": o("خطوة واحدة", "One step", "قليل.", "Too few."),
  "b": o("كل التفاصيل", "All details", "كثير.", "Too many."),
  "d": o("20 إلى 30 خطوة", "20 to 30 steps", "كثير.", "Too many.")}),
"B43": dict(o={
  "a": o("خاصية أداء", "Performance", "غير متوقعة.", "Unexpected."),
  "b": o("خاصية عكسية", "Reverse", "لا.", "No."),
  "d": o("خاصية أساسية", "Basic", "لا.", "No.")}),
"B44": dict(r=("حرارة التقديم بين حدود محددة", "Serving temperature within set limits"), o={
  "a": o("اسم المقهى وشعاره على الكوب", "The café's name and logo on the cup", "ليس خاصية للحاجة.", "Unrelated."),
  "b": o("ابتسامة الموظف", "A smile", "ليس هذا.", "Not this."),
  "d": o("لون الكوب", "Cup colour", "ليس هذا.", "Not this.")}),
"B45": dict(r=("إلى ضبط العمليات والتحسين", "To process control and improvement"), o={
  "a": o("يُستغنى عنهم دائمًا", "Always let go", "ليس المعتاد.", "Not usual."),
  "b": o("يبقون في الفحص النهائي بنفس العدد", "Stay in final inspection, same numbers", "لا.", "No."),
  "c": o("إلى المبيعات", "To sales", "لا.", "No.")}),
"B46": dict(r=("أن يخدم المنتج حاجة المستخدم الفعلية", "The product serves what the user actually needs"), o={
  "a": o("سعر عادل يناسب القيمة التي يحصل عليها المستخدم", "A fair price for the value the user gets", "ليس المفهوم.", "Not the concept."),
  "b": o("مظهر جيد", "Good looks", "لا.", "No."),
  "d": o("المطابقة للرسم فقط", "Drawing conformity only", "ناقص.", "Incomplete.")}),
"B47": dict(r=("يشجع الإبلاغ المبكر والتعلم", "It encourages early reporting and learning"), o={
  "b": o("يشجع الإهمال لغياب العواقب", "It breeds carelessness, with no consequences", "العكس.", "The opposite."),
  "c": o("يضعف هيبة الإدارة", "Weakens management authority", "لا.", "No."),
  "d": o("يضعف الانضباط", "Weakens discipline", "لا.", "No.")}),
"B48": dict(o={
  "a": o("الاعتمادية", "Reliability", "لا.", "No."),
  "b": o("الضمان", "Assurance", "لا.", "No."),
  "d": o("التعاطف", "Empathy", "لا.", "No.")}),
"B49": dict(r=("التعريف والمالك والهدف ومصدر البيانات", "Definition, owner, target and data source"), o={
  "b": o("اللون وحده", "Colour only", "ناقص.", "Incomplete."),
  "c": o("الرقم الحالي ومقارنته بالشهر الماضي ورسم بياني", "Current figure, last month and a chart", "ناقص.", "Incomplete."),
  "d": o("الرقم الحالي ولونه فقط", "Only the figure and its colour", "ناقص.", "Incomplete.")}),
"B50": dict(r=("أن يقودوا التحسين ويعرضوا مؤشراتهم بدعم الجودة", "Have them lead improvement and present their indicators, backed by quality"), o={
  "a": o("كتابة إجراءاتهم عنهم بجودة عالية حتى يلتزموا بها", "Write their procedures for them, well, so they follow them", "لا يبني الملكية.", "Builds no ownership."),
  "c": o("كتابة إجراءاتهم عنهم", "Write their procedures", "لا.", "No."),
  "d": o("تحميلهم المسؤولية", "Blame them", "لا.", "No.")}),
"B51": dict(r=("نضج في إدارة الجودة", "Quality-management maturity"), o={
  "b": o("تراخيًا في الرقابة", "Laxity", "لا.", "No."),
  "c": o("توفيرًا في التكاليف فقط", "Only savings", "ناقص.", "Incomplete."),
  "d": o("رغبة في خفض عدد المفتشين", "A wish to cut inspectors", "ناقص.", "Incomplete.")}),
"B52": dict(r=("رفع الحل من أول اتصال من 70% إلى 85% خلال عام", "Raise first-contact resolution from 70% to 85% in a year"), o={
  "b": o("تقديم خدمة ممتازة لكل عميل في كل مكالمة دون استثناء", "Excellent service to every customer on every call", "غير قابل للقياس.", "Not measurable."),
  "c": o("عملاء سعداء", "Happy customers", "لا.", "No."),
  "d": o("مكالمات أكثر", "More calls", "لا.", "No.")}),
"B53": dict(r=("فهم التباين وأسبابه أساس الإدارة الجيدة", "Understanding variation and its causes underpins good management"), o={
  "a": o("يجب إزالة التباين كليًا من كل العمليات قبل أي تحسين", "Variation must be removed entirely before any improvement", "غير واقعي.", "Unrealistic."),
  "b": o("لا علاقة", "No link", "خطأ.", "Wrong."),
  "d": o("التباين لا يهم", "It does not matter", "خطأ.", "Wrong.")}),
"B54": dict(r=("إدارة العلاقة مع الأطراف كالموردين لأداء مستدام", "Managing ties with parties like suppliers for lasting performance"), o={
  "a": o("تفضيل الموردين الأرخص دائمًا لخفض تكلفة المنتج النهائي", "Always favouring the cheapest suppliers to cut cost", "ليس المبدأ.", "Not the principle."),
  "c": o("علاقات المدير الشخصية", "The manager's personal ties", "لا.", "No."),
  "d": o("التسويق", "Marketing", "لا.", "No.")}),
"B55": dict(r=("بتصميم العملية والتدريب والمعايير", "Through process design, training and standards"), o={
  "a": o("بفحص نهائي", "Final inspection", "غير ممكن غالبًا.", "Often impossible."),
  "b": o("بمراجعة الشكاوى بعد التقديم فقط", "Only by reviewing complaints afterwards", "متأخر.", "Too late."),
  "d": o("بفحص نهائي لعينة من الخدمات المقدمة", "Final inspection of a sample of services", "بعد التقديم.", "After delivery.")}),
"B56": dict(r=("ارتفاعًا محتملًا في الأعطال والعيوب", "A likely rise in breakdowns and defects"), o={
  "b": o("توفيرًا في تكلفة الصيانة هذا العام", "Savings in maintenance cost this year", "مؤقت ومكلف لاحقًا.", "Short-lived."),
  "c": o("تحسنًا", "Improvement", "لا.", "No."),
  "d": o("لا أثر قريب", "No near effect", "خطأ.", "Wrong.")}),
"B57": dict(r=("عند استمرار الضغط في السلامة أو النزاهة", "When pressure continues on safety or integrity"), o={
  "a": o("عند أي خلاف مع الإنتاج على الأولويات", "On any disagreement with production over priorities", "مبالغة.", "Overuse."),
  "b": o("للانتقام", "For revenge", "لا.", "No."),
  "d": o("عند كل خلاف صغير", "Every small disagreement", "مبالغة.", "Overuse.")}),
"B58": dict(r=("تأمين الأساسيات، ثم تحسين الأداء، ثم الإبهار", "Secure basics, then performance, then delight"), o={
  "a": o("البدء بالأرخص تنفيذًا ثم الأغلى حسب الميزانية المتاحة", "Cheapest first, then costlier as budget allows", "ليس توجيهه.", "Not its guidance."),
  "c": o("الإبهار أولًا", "Delight first", "خطأ.", "Wrong."),
  "d": o("لا يوجه", "It doesn't", "خطأ.", "Wrong.")}),
"B59": dict(r=("تصميم مانع للخطأ وإعدادات ثابتة وضبط إحصائي وكفاءة مثبتة", "Error-proof design, fixed settings, SPC and proven competence"), o={
  "a": o("لافتات تحذيرية", "Warning signs", "ضعيف.", "Weak."),
  "b": o("جزاءات على الأخطاء المتكررة للعاملين في الخط", "Penalties for repeat errors by line workers", "لا يمنع.", "Does not prevent."),
  "d": o("فحص أكثر", "More inspection", "كشف.", "Detection.")}),
"B60": dict(r=("اعتماد على بطولات فردية لا نظام مُدار", "Reliance on individual heroics, not a managed system"), o={
  "b": o("نظام ممتاز يكافئ الخبرة", "An excellent system rewarding expertise", "لا.", "No."),
  "c": o("أن الموظف يستحق الترقية ويجب الحفاظ عليه بأي ثمن", "The employee deserves promotion and must be kept at any cost", "يغفل الخطر النظامي.", "Misses the system risk."),
  "d": o("موظف كسول", "A lazy employee", "لا.", "No.")}),
}

# Second pass: one wrong option gets a fuller, equally plausible wording where the key was still the longest.
LONGER = {
"L09": ("d", "البيانات لا تُحدث بسرعة كافية لتعكس ما يعيشه العملاء", "Data are not updated fast enough to reflect what customers see"),
"B01": ("c", "غياب الشكاوى والمرتجعات عن المنتج", "No complaints or returns about the product"),
"B03": ("b", "ما يكتبه العميل في أمر الشراء من مواصفات", "The specifications the customer writes in the order"),
"B06": ("d", "الإدارة التي ستستخدم المشتريات لاحقًا فقط، لأنها المستفيد النهائي", "Only the department that later uses the goods, as the end user"),
"B16": ("c", "فحص استلام لدى العميل على عينة من كل دفعة", "Receiving inspection at the customer on a sample of each lot"),
"B18": ("d", "القياس والتحليل والتصحيح ثم التوحيد", "Measure, analyse, correct, then standardise"),
"B20": ("b", "صفر عيوب وتكلفة عدم المطابقة والوقاية", "Zero defects, cost of nonconformance and prevention"),
"B23": ("b", "مركزية القرار في يد الإدارة العليا", "Decisions centralised in top management"),
"B30": ("c", "السعر وحده مقارنة بأسعار المنافسين في السوق", "Price alone against competitors in the market"),
"B33": ("b", "عدد الشكاوى الشهرية المسجلة في السجل", "Monthly complaints logged in the register"),
"B44": ("a", "اسم المقهى وشعاره المطبوع على الكوب", "The café's name and logo printed on the cup"),
"B46": ("a", "سعر عادل يناسب القيمة التي يحصل عليها المستخدم", "A fair price that matches the value the user gets from it"),
"B49": ("c", "الرقم الحالي ومقارنته بالشهر الماضي مع رسم بياني", "Current figure, last month's and a chart"),
"B55": ("d", "بفحص نهائي لعينة من الخدمات المقدمة خلال اليوم", "Final inspection of a sample of the day's services"),
"B56": ("b", "توفيرًا في تكلفة الصيانة خلال هذا العام", "Savings in maintenance cost during this year"),
"B12": ("b", "يحدد نقاط الفحص وحجم العينات في كل مرحلة من الإنتاج", "Sets inspection points and sample sizes at each production stage"),
"B14": ("a", "تكلفة الضبط ومقارنتها بتكلفة العيوب المحتملة إذا لم يُضبط", "The cost of control against the likely cost of defects without it"),
"B02": ("c", "فحص المنتج النهائي وفرز المعيب منه قبل الشحن للعميل", "Final product inspection and sorting before shipping to the customer"),
}
for _sfx, (_id, _ar, _en) in LONGER.items():
    _spec = FIX[_sfx]["o"]; _a, _e, _war, _wen = _spec[_id]; _spec[_id] = (_ar, _en, _war, _wen)

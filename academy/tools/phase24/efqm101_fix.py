"""Phase 25: stronger wrong options for the EFQM model introduction bank (CRS-EFQM-101).
Long right answers are said more briefly, and one weak wrong option becomes a fuller, plausible one
with its own short reason."""
PREFIX = "Q-EFQM-101-"
_E = {
"L01": (("إطار غير إلزامي للحكم على النضج وتحسينه", "A non-prescriptive framework for judging and improving maturity"), ("a", "معيار منح شهادات بمتطلبات إلزامية يدققها مقيمون معتمدون كل ثلاث سنوات", "A certification standard with mandatory requirements audited every three years", "النموذج ليس معيار شهادة.", "The model is not a certification standard.")),
"L02": (("وعود لكل فئة رئيسية بمقاييس يراجعها القادة", "Promises to each key group, with measures leaders review"), ("b", "بيان أطول وأكثر إلهامًا يشرح قيم المنظمة ورسالتها بلغة مؤثرة للجميع", "A longer, more inspiring statement setting out the values and mission for everyone", "الطول لا يجعل الغرض قابلًا للقياس.", "Length does not make purpose measurable.")),
"L03": (("إلى التنفيذ: هل الأساليب التي تحقق الاستراتيجية مطبقة وتعمل", "At execution: are the approaches behind the strategy deployed and working?"), ("a", "إلى صياغة الرؤية والرسالة ومدى وضوحهما وتأثيرهما في الوثيقة الاستراتيجية المعتمدة", "At the vision and mission wording, and how clear and stirring they are in the approved strategy", "المشكلة في التنفيذ لا الصياغة.", "The problem is execution, not wording.")),
"SCN": (("التميز يشمل كل أصحاب المصلحة؛ ابنِ وعودًا ومقاييس للفئات غير الظاهرة", "Excellence covers all stakeholders; build promises and measures for the unseen groups"), ("d", "التعاقد مع مستشار خارجي متخصص لكتابة النتائج الناقصة وصياغتها بطريقة تقنع المقيمين في الدورة القادمة", "Hire an outside consultant to write up the missing results in a way that will convince assessors next cycle", "كتابة النتائج لا تصنعها.", "Writing results up does not create them.")),
"L05": (("الشهادة تثبت وجود نظام لا تفوق النتائج", "A certificate proves a system, not outstanding results"), ("c", "الشهادة تثبت التميز لأنها صادرة من جهة معتمدة دوليًا", "The certificate proves excellence, as an accredited body issued it", "الشهادة للامتثال.", "A certificate shows compliance.")),
"L06": (None, ("c", "صياغة ضعيفة للأهداف الاستراتيجية في الوثيقة", "Poorly worded strategic objectives in the document", "الاتجاه واضح والانتشار ضعيف.", "Direction is clear; deployment is weak.")),
"L07": (None, ("d", "عدد كبير من الاجتماعات مع أصحاب المصلحة", "A large number of meetings held with stakeholders each year", "الأثر في القرارات.", "The effect shows in decisions.")),
"L08": (("ضعف «بناء الغد» رغم قوة «تشغيل اليوم»", "Weak “building tomorrow” despite strong “running today”"), ("b", "ضعف الانضباط التشغيلي اليومي في الإدارات", "Weak day-to-day operational discipline in the departments", "التشغيل قوي.", "Operations are strong.")),
"L09": (None, ("c", "من أجرى الاستبيان ومتى وكم كان عدد المشاركين فيه", "Who ran the survey, when it was done, and how many took part", "المطلوب تحليل النتيجة.", "The need is analysing the result.")),
"L10": (("تقييم ذاتي وتحسين مركز ثم التقدم", "Self-assess and improve first, then apply"), ("c", "التعاقد مع استشاري ليكتب وثيقة الطلب الآن", "Have a consultant write the application now", "التقدم المبكر يحبط.", "Applying early deflates.")),
"B02": (("أداء متفوق مستدام يتجاوز التوقعات", "Sustained performance beyond expectations"), ("c", "شهادة جودة معتمدة ونظام إدارة موثق ومدقق", "A quality certificate and an audited, documented system", "الشهادة ليست التميز.", "A certificate is not excellence.")),
"B03": (None, ("b", "متميزة لأنها ممتثلة لكل المتطلبات", "Excellent, since it meets every requirement", "الامتثال ليس التميز.", "Compliance is not excellence.")),
"B05": (None, ("d", "تعظيم الأرباح الفصلية للمساهمين قبل أي اعتبار آخر", "Maximising quarterly profit for the shareholders above all", "التميز يوازن على المدى الطويل.", "Excellence balances long term.")),
"B10": (None, ("d", "بظروف السوق وحدها التي لا تتحكم فيها المنظمة", "By market conditions alone, outside the organization's control", "النتائج تأتي من التنفيذ.", "Results come from execution.")),
"B11": (("التميز من اتساق الاتجاه والتنفيذ والنتائج", "Excellence comes from aligned direction, execution, results"), ("c", "لأن كل عنصر لا قيمة له على الإطلاق بمفرده", "Because each element has no value at all on its own", "السبب الاتساق.", "The reason is consistency.")),
"B16": (None, ("c", "نعم، هو متطلب قانوني في معظم الدول اليوم", "Yes, it's a legal requirement in most countries today", "النموذج اختياري.", "The model is optional.")),
"B17": (("تكاملية: الأنظمة أساس والنموذج أعلى", "Complementary: systems are a base, the model goes higher"), ("a", "بديلة: النموذج يحل محل أنظمة الإدارة", "Substitutes: the model replaces the management systems entirely", "العلاقة تكاملية.", "They complement each other.")),
"B18": (None, ("b", "الشهادات تغني عن المقارنات المرجعية", "Certificates replace the need for any benchmarking", "الأنظمة أساس فقط.", "Systems are only a base.")),
"B20": (None, ("c", "قرارات أدق ومخاطر أقل على المنظمة", "More accurate decisions and less risk for the organization", "التناقض يضعف القيم.", "Contradiction weakens values.")),
"B21": (("فهم أصحاب المصلحة والبيئة والقدرات", "Understanding stakeholders, environment, capabilities"), ("b", "نسخ استراتيجية منافس ناجح وتكييفها قليلًا", "Copying a successful rival's strategy with small tweaks", "الاستراتيجية من الفهم الذاتي.", "Strategy comes from understanding.")),
"B22": (("أهداف إدارية مشتقة وحوارات دورية", "Derived unit goals and regular team talks"), ("a", "طباعة الاستراتيجية بشكل أجمل وتوزيعها", "Print the strategy more attractively and hand it out", "الطباعة لا تنشر.", "Printing does not deploy.")),
"B23": (None, ("a", "كل خمس سنوات فقط عند تجديد الخطة", "Every five years only, when the plan is renewed", "المراجعة عند التغير ودوريًا.", "Review on change and periodically.")),
"B26": (None, ("a", "آراء الإدارة العليا وحدها في ورشة عمل", "Top management's views alone, gathered in a workshop", "يحتاج مصادر متعددة.", "It needs several sources.")),
"B27": (("التركيز على العملاء وإهمال الموظفين والشركاء", "Focusing on customers, neglecting staff and partners"), ("c", "كثرة الاستبيانات الموجهة للعملاء مما يسبب إرهاقهم", "Too many surveys sent to customers, causing fatigue", "المشكلة الإهمال.", "The issue is neglect.")),
"B28": (("تصميم وتقديم ما يلبي الاحتياجات المكتشفة", "Designing and delivering to discovered needs"), ("a", "حجم مبيعات أعلى من الخدمات الحالية التي نقدمها", "Higher sales volume of the current services we offer", "القيمة من تلبية الحاجة.", "Value comes from meeting needs.")),
"B29": (None, ("d", "قلة الابتكار مقارنة بالمنافسين في القطاع", "Too little innovation compared with rivals in the sector", "العكس هو المشكلة.", "The reverse is the issue.")),
"B30": (("إدارة الأداء الحالي والاستعداد للمستقبل", "Running today and preparing for the future"), ("a", "متابعة الميزانية فقط بندًا بندًا كل شهر", "Tracking the budget only, line by line, each month", "الأداء أشمل.", "Performance is wider.")),
"B31": (None, ("c", "تقارير شهرية مفصلة لكل إدارة", "Detailed monthly reports for every single unit", "المهم القرارات.", "What matters is decisions.")),
"B34": (("لا يمكن تكرارها أو المحافظة عليها بثقة", "It can't be repeated or sustained with confidence"), ("c", "ضربة حظ جيدة تستحق الاحتفال مع الموظفين", "A stroke of good luck worth celebrating with staff", "بلا سبب لا ثقة.", "No cause, no confidence.")),
"B35": (None, ("b", "مع المستهدف الداخلي فقط الذي حددته الإدارة", "With the internal target only, set by management", "المقارنة خارجية.", "Comparison is external.")),
"B36": (("اتجاه إيجابي وهدف محقق ومقارنة جيدة", "Positive trend, target met, good comparison"), ("b", "غير كافٍ إطلاقًا لأي حكم إيجابي", "Totally insufficient for any positive judgement", "النتائج قوية.", "The results are strong.")),
"B37": (None, ("a", "شراء نظام إلكتروني لإدارة التميز", "Buying a software system to manage excellence", "البداية التزام القيادة.", "It starts with leadership.")),
"B38": (None, ("d", "بداية مختصرة جيدة توفر الوقت في الرحلة", "A good shortcut start that saves time on the journey", "السعي للجائزة أولًا خطأ.", "Chasing the award first is wrong.")),
"B41": (("الجودة تلبية العملاء والتميز أشمل لكل أصحاب المصلحة", "Quality meets customers; excellence covers all stakeholders"), ("c", "الجودة أشمل من التميز لأنها تغطي كل المنتجات والخدمات", "Quality is broader than excellence, as it covers every product and service", "العكس صحيح.", "The reverse is true.")),
"B45": (("كيف يسهم عملك في أهداف المنظمة؟", "How does your work serve the goals?"), ("a", "هل تحب عملك وتشعر بالرضا عن بيئته وزملائك؟", "Do you like your job, and are you happy with your team and setting?", "الرضا لا يكشف فهم الأهداف.", "Satisfaction does not show understanding of goals.")),
"B48": (None, ("c", "أكبر عدد ممكن من المؤشرات في البطاقة", "As many indicators as possible on the scorecard", "الملاءمة لا الكثرة.", "Relevance, not volume.")),
"B50": (("التكيف والتحسين وتجاوز التوقعات", "Adapting, improving, exceeding expectations"), ("a", "مزيد من الإجراءات الموثقة في كل الإدارات", "More documented procedures across every department", "التميز أوسع.", "Excellence is wider.")),
"B52": (None, ("c", "محايد، فلا هو قوة ولا ضعف", "Neutral, neither a strength nor a weakness", "يكشف ضعفًا.", "It shows weakness.")),
"B55": (("بالمشاركة في التحسين وقياس إدراكهم", "Through improvement work and measured perception"), ("d", "بالأوامر الصادرة من الإدارة العليا", "By orders from senior management", "الإشراك ليس أوامر.", "Engagement is not orders.")),
"B57": (None, ("d", "لأن برنامج الاستبيان يطلب ذلك", "Because the survey software asks for it", "الغرض كشف الفروق.", "The aim is revealing differences.")),
"B60": (("بناء أسس العمليات مع التقييم", "Building process foundations with assessment"), ("d", "الانتظار عشر سنوات قبل أي تقييم", "Wait ten years before starting any assessment", "يمكن البدء بالتوازي.", "You can start in parallel.")),
}
FIX = {}
for _s, (_r, (_i, _ar, _en, _war, _wen)) in _E.items():
    FIX[_s] = dict(o={_i: (_ar, _en, _war, _wen)})
    if _r: FIX[_s]["r"] = _r

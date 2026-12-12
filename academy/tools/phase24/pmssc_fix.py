"""Phase 25: stronger wrong options for the scope, schedule and cost bank (CRS-PM-SSC).
One weak wrong option per question becomes a fuller, plausible one with its own short reason."""
PREFIX = "Q-PM-SSC-"
_E = {
"L02": (None, ("d", "يصبح النشاط حرجًا فورًا ويتأخر موعد انتهاء المشروع", "The activity becomes critical immediately and the end date slips", "الفائض يمتص التأخير.", "The float absorbs the delay.")),
"L03": (None, ("c", "ضمن احتياطي الطوارئ المخصص للمخاطر المحددة مسبقًا", "Inside the contingency reserve held for the identified risks", "احتياطي الإدارة للمجهول خارج خط الأساس.", "Management reserve sits outside the baseline.")),
"SCN": (None, ("d", "لا يمكن استنتاج أي شيء قبل الشهر العاشر حين تتوفر بيانات أداء أكثر بكثير عن المشروع", "Nothing can be concluded before month 10, when far more performance data is available", "المؤشرات المبكرة تكفي للتحرك الآن.", "Early indicators are enough to act now.")),
"L05": (None, ("c", "النظام سريع ويستجيب فورًا لجميع المستخدمين في كل أوقات اليوم دائمًا", "The system is fast and responsive for every user at all times of the day", "العبارة غير قابلة للقياس.", "The wording can't be measured.")),
"L09": (None, ("d", "الوثوق بتقدير مالك الحزمة لأنه الأعلم بتفاصيل العمل", "Trust the package owner's estimate, since they know the work best", "التقدير الذاتي متفائل عادة.", "Self-estimates tend to be optimistic.")),
"L10": (None, ("b", "ضرورية لحماية الفريق من الضغط إلى أن يتعافى أداء المشروع لاحقًا", "Necessary, to protect the team from pressure until the project recovers", "الإخفاء يمنع القرار في وقته.", "Hiding it blocks a timely decision.")),
"B01": (None, ("c", "إدارات المنظمة والمديرون الذين يقودونها", "The organization's departments and the managers who lead them", "الهيكل يفكك المخرجات لا التنظيم.", "A WBS breaks down deliverables, not the org.")),
"B02": (None, ("c", "كل حزمة عمل تستهلك كامل وقت مالكها إلى أن تكتمل بالكامل وتُسلَّم", "Each work package takes 100% of its owner's time until it is complete", "القاعدة عن تغطية العمل لا الوقت.", "The rule is about work coverage, not time.")),
"B03": (None, ("b", "لأن العملاء يرفضون أي إضافة تُطلب لاحقًا في المشروع", "Because customers reject any addition requested later in the project", "الغرض منع التوقعات غير المتفق عليها.", "The aim is preventing unagreed expectations.")),
"B08": (None, ("d", "تأخير المشروع 3 أيام لأن النشاط ب بدأ متأخرًا", "A 3-day delay to the project, since B started late", "فائض 4 أيام يمتص التأخير.", "Four days of float absorb it.")),
"B09": (None, ("b", "إضافة موارد إلى أنشطة المسار الحرج لتقصير مدتها بتكلفة", "Adding resources to the activities on the critical path to shorten them", "هذا ضغط بالموارد لا تتابع سريع.", "That is crashing, not fast-tracking.")),
"B13": (None, ("d", "لتمويل تغييرات النطاق المعتمدة التي يطلبها العميل لاحقًا", "To fund approved scope changes the customer requests later on", "احتياطي الإدارة للمجهول.", "Management reserve is for unknowns.")),
"B19": (None, ("d", "متأخر عن الجدول وأقل من الميزانية فلا يلزم أي إجراء بعد", "Behind schedule and under budget, so no action is needed yet", "المؤشرات تقول متقدم ومكلف.", "The indices say ahead and costly.")),
"B20": (None, ("c", "جدول زمني يبين موعد تسليم كل متطلب واختباره", "A schedule showing the date each requirement will be delivered and tested", "التتبع يربط المصدر بالمخرج والاختبار.", "Traceability links source, deliverable and test.")),
"B21": (None, ("a", "متطلبات كثيرة تحتاج فقط فريقًا أكبر لتنفيذها جميعًا", "Many requirements, which simply need a bigger team to deliver them all", "المشكلة غياب الأولويات.", "The issue is missing priorities.")),
"B22": (None, ("d", "نسخ متطلبات مشروع سابق فقط لتوفير وقت الفريق في الجمع", "Copying a past project's requirements only, to save the team time", "لكل مشروع احتياجاته.", "Each project has its own needs.")),
"B23": (None, ("c", "تقليص عشوائي في كل الميزات حتى تناسب القائمة الميزانية", "Random cuts across all features until the list fits the budget", "التقليص يحتاج أولويات واضحة.", "Cuts need clear priorities.")),
"B24": (None, ("b", "إضافة موارد إضافية للأسابيع الأكثر ازدحامًا لتغطية كل ذروة في الحمل", "Adding extra resources to the busiest weeks so that every peak load can be met", "التسوية تحرك الأنشطة ضمن فائضها.", "Smoothing moves activities within float.")),
"B25": (None, ("c", "تسليم أسرع بفضل خبرة الشخص ومهارته العالية", "Faster delivery thanks to the experienced person's skill", "التحميل الزائد يسبب التأخير.", "Overloading causes delay.")),
"B27": (None, ("c", "لا أهمية لها بعد رسم الاعتماديات المنطقية بالكامل في الجدول", "They don't matter once the logical dependencies are fully mapped", "الموارد قد تحدد المسار الفعلي.", "Resources can set the real path.")),
"B30": (None, ("b", "بعد تقصير يوم واحد فقط لأن كل يوم إضافي من الضغط يكلف مالًا أكثر", "After cutting a single day, since every further day of crashing costs more money", "التوقف حين تتجاوز التكلفة قيمة الوقت.", "Stop when cost exceeds the value of time.")),
"B31": (None, ("a", "إضافة هامش أمان سخي لتقدير كل نشاط على حدة حتى ينتهي كل عمل في موعده", "Pad every single activity estimate generously so that each task can finish on time", "الهوامش الموزعة تُستهلك ولا تحمي.", "Spread-out padding gets used up.")),
"B36": (None, ("c", "معقول لأن الأشهر الأخيرة من أي مشروع عادة ما تكون أسهل بكثير", "Reasonable, since the last months of a project are usually much easier", "الأداء المستقر لا يتحسن وحده.", "Stable performance rarely self-corrects.")),
"B38": (None, ("b", "لأنها أقل تكلفة في الإدارة من نسب الإنجاز", "They cost less to administer than percentage-complete reporting", "الفائدة دقة القياس.", "The benefit is accuracy.")),
"B39": (None, ("d", "نسبة شخصية يقدرها كل عضو من جهده الذاتي", "A personal percentage each member estimates from their own effort", "التقدير الذاتي غير موضوعي.", "Self-estimates aren't objective.")),
"B40": (None, ("d", "دقيق لأن أعضاء الفريق يعرفون عملهم أكثر من غيرهم", "Accurate, since team members know their own work better than anyone", "الثقة لا تمنع التفاؤل.", "Trust doesn't stop optimism.")),
"B43": (None, ("a", "يبدو المشروع متقدمًا وأقل من الميزانية بينما هو ليس كذلك", "The project looks ahead of schedule and under budget when it is not", "الخط القديم يُظهر تأخرًا زائفًا لا تقدمًا.", "An old baseline shows false lateness, not progress.")),
"B44": (None, ("d", "كلما تجاوز المشروع التكلفة حتى تبقى الانحرافات صغيرة ويمكن إدارتها", "Whenever the project overspends, so variances stay small and manageable", "تغيير الخط لإخفاء التجاوز مضلل.", "Rebaselining to hide overspend misleads.")),
"B45": (None, ("a", "للعودة إليه إذا تبين أن خط الأساس الجديد غير قابل للتطبيق", "To revert to it if the new baseline turns out to be unworkable", "الغرض الشفافية والمراجعة.", "The aim is transparency.")),
"B49": (None, ("c", "لأنها معقدة بما يكفي لإبهار أصحاب المصلحة من الإدارة العليا", "Because it is complex enough to impress senior stakeholders", "قيمتها دمج ثلاثة أبعاد.", "Its value is combining three dimensions.")),
"B51": (None, ("a", "مجرد تفصيل زائد يجعل هيكل تجزئة العمل أطول وأثقل مما يلزم", "Just excessive detail that makes the WBS longer than it needs to be", "المشكلة فقد التركيز على المخرجات.", "The issue is losing deliverable focus.")),
"B52": (None, ("a", "تنفيذ أنشطة متتابعة بالتوازي بدل انتظار انتهاء كل منها", "Overlapping activities that would normally run strictly one after another", "هذا تتابع سريع لا ضغط بالموارد.", "That is fast-tracking, not crashing.")),
"B53": (None, ("a", "دقة مطلقة في الرقم النهائي للتكلفة والمدة", "Absolute precision in the final cost and duration figures", "المحاكاة تبين التوزيع.", "Simulation shows the spread.")),
"B54": (None, ("d", "واجهة بسيطة ونظيفة سيجدها المستخدمون الجدد سهلة الاستخدام", "A simple, clean interface that new users will find easy to use", "العبارة غير قابلة للاختبار.", "It can't be tested.")),
"B56": (None, ("c", "في بداية المشروع فقط وقبل أن يبدأ أول نشاط فيه", "Only at the very start of the project, before the first activity", "مخازن التغذية عند نقاط الالتقاء.", "Feeding buffers sit where paths join.")),
"B59": (None, ("a", "طلبات تغيير أقل لأن الصغيرة لم تعد تُسجل", "Fewer change requests, since small ones are no longer recorded", "الغرض سرعة مع ضبط.", "The aim is speed with control.")),
"B60": (None, ("a", "تقني جدًا حتى يتمكن المطورون من بنائه دون أي أسئلة إضافية", "Very technical, so developers can build it without asking questions", "المتطلب الجيد قابل للاختبار وله أولوية.", "A good requirement is testable and prioritized.")),
}
FIX = {}
for _s, (_r, (_i, _ar, _en, _war, _wen)) in _E.items():
    FIX[_s] = dict(o={_i: (_ar, _en, _war, _wen)})
    if _r: FIX[_s]["r"] = _r

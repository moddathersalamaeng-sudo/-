"""Phase 25: stronger wrong options for the agile and hybrid bank (CRS-PM-AGILE).
Long right answers are said more briefly, and one weak wrong option becomes a fuller, plausible one
with its own short reason."""
PREFIX = "Q-PM-AGILE-"
_E = {
"L02": (("تحسين التدفق بإنهاء العمل قبل بدء الجديد", "To improve flow by finishing before starting"), ("a", "إبقاء كل أعضاء الفريق مشغولين بالكامل طوال اليوم لرفع الإنتاجية", "To keep every team member fully busy all day and raise productivity", "الانشغال الكامل يبطئ التدفق.", "Full utilisation slows flow.")),
"L03": (("معالم واجهة واضحة ورؤية واحدة للمخاطر والتقارير", "Clear interface milestones; one view of risk and reporting"), ("c", "تحويل الجزء الرشيق إلى مخطط جانت تفصيلي للمهام لتوحيد المتابعة", "Converting the agile part into a detailed Gantt chart so tracking is uniform", "يُفقد الجزء الرشيق مرونته.", "It strips the agile part of its flexibility.")),
"L04": (None, ("c", "لأن الفرق الرشيقة لا تقيس أي شيء يمكن مقارنته بين الفرق", "Because agile teams measure nothing that can be compared", "تقيس، لكن بمقياس نسبي خاص.", "They measure, on their own relative scale.")),
"SCN": (("الاتفاق مع الراعي والمورد على زيادات قصيرة بمراجعات المستخدمين عبر تعديل تعاقدي", "Agree with sponsor and supplier on short increments with user reviews, via a contract variation"), ("c", "مطالبة المستخدمين بقبول الوحدة كما هي وطرح احتياجاتهم في مشروع العام القادم بعد إغلاق العقد الحالي", "Ask users to accept the module as it is and raise their needs in next year's project, once this contract closes", "يُسلم ما لا يخدم المستخدمين.", "It delivers what doesn't serve users.")),
"L05": (("ممارسات بلا قيم: لا قيمة ولا تعلم", "Practice without values: no value, no learning"), ("a", "سبرنتات أطول من اللازم فقط تحتاج تقصيرًا إلى أسبوعين", "Just overly long sprints that need cutting to two weeks", "المشكلة غياب القيمة لا الطول.", "The problem is no value, not length.")),
"L06": (("بصفتي عميلًا أريد تتبع طلبي لأعرف موعد وصوله", "As a customer I want to track my order to know when it comes"), ("d", "بناء قاعدة بيانات لحفظ الطلبات وحالاتها وتواريخ الشحن", "Build the database that stores orders, their status and shipping dates", "مهمة تقنية لا قصة مستخدم.", "A technical task, not a user story.")),
"L08": (None, ("d", "مناسب دائمًا لفريق جديد لا يعرف أعضاؤه بعضهم", "Always right for a new team whose members don't know each other", "التحكم التفصيلي يلغي التنظيم الذاتي.", "Micromanagement kills self-organisation.")),
"L09": (None, ("a", "تعيين مدير لكل طبقة تقنية لتنسيق التسليمات بينها", "A manager per technical layer to coordinate the handoffs", "يضيف تنسيقًا ولا يزيل الاعتماديات.", "It adds coordination, not fewer dependencies.")),
"L10": (("حوكمة وميزانية لم تتغيرا", "Governance and budgeting unchanged"), ("b", "الفرق لم تتقن السبرنتات بعد", "Teams simply haven't mastered sprints yet", "المشكلة في الحوكمة.", "The issue is governance.")),
"B05": (None, ("a", "توزيع المهام على الأعضاء ومتابعة تنفيذها يوميًا", "Assigning tasks to members and following them up daily", "الفريق يوزع عمله بنفسه.", "The team assigns its own work.")),
"B07": (None, ("c", "عدد المهام التي ينجزها كل فرد في اليوم الواحد", "The number of tasks each person finishes a day", "الحد يقيد العمل الجاري لا الإنجاز.", "The limit caps work in progress, not output.")),
"B08": (None, ("a", "عرض المنتج على العميل وجمع ملاحظاته", "Demo the product to the customer and gather feedback", "هذه المراجعة لا الاستعادة.", "That is the review, not the retrospective.")),
"B09": (None, ("b", "اجتماعات يومية مشتركة دائمًا بين كل الفرق", "Joint daily meetings among all teams, always", "عبء بلا ضرورة.", "A burden with no need.")),
"B11": (None, ("b", "فريق التطبيق لأنه لم يلتزم بموعده", "The app team, for missing its agreed delivery date", "المشكلة في التنسيق لا في فريق.", "The issue is coordination, not one team.")),
"B12": (None, ("c", "مقارنة أداء الفرق ببعضها في التقرير", "Comparing teams' performance in the monthly report", "السرعة نسبية لكل فريق.", "Velocity is relative per team.")),
"B14": (("الأهداف والميزانية والمدة مع مراجعة دورية", "Goals, budget, duration with regular value review"), ("d", "النطاق التفصيلي الكامل مع تثبيت كل المتطلبات", "The full detailed scope with every requirement fixed", "الرشيق لا يثبت النطاق مسبقًا.", "Agile does not fix scope up front.")),
"B15": (("التوثيق المفيد يبقى والأولوية للمنتج", "Useful documentation stays; the product comes first"), ("a", "إلغاء التوثيق بالكامل لأن المنتج العامل يكفي", "Dropping documentation entirely, since working product is enough", "البيان لا يلغي التوثيق.", "The manifesto does not drop documentation.")),
"B16": (None, ("b", "تحول ناجح يستحق التوسع لبقية الإدارات", "A successful shift worth scaling to other departments", "الطقوس بلا تفكير ليست تحولًا.", "Rituals without mindset are not a shift.")),
"B18": (None, ("a", "نعم؛ يخطط للسبرنت الحالي فقط دون رؤية أبعد", "Yes; only the current sprint, with no further view", "التخطيط مستمر ومتدرج.", "Planning is continuous and progressive.")),
"B19": (None, ("b", "مهمة تقنية مكتوبة بلغة المطورين ومصطلحاتهم", "A technical task written in developers' language", "القصة من منظور المستخدم.", "A story is from the user's view.")),
"B21": (None, ("d", "رأي المطور الذي نفذ القصة واختبرها بنفسه", "The view of the developer who built and tested it", "التعريف معايير مشتركة.", "The definition is shared criteria.")),
"B22": (("بلا مستخدم ولا فائدة ولا معايير", "No user, no benefit, no criteria"), ("b", "كبيرة جدًا فقط وتحتاج تقسيمًا إلى مهام", "It's just too big, so split it into tasks", "المشكلة غياب العناصر.", "The issue is missing elements.")),
"B24": (None, ("c", "لأنها تتحول بسهولة إلى ساعات عمل دقيقة لاحقًا", "Because it converts easily into precise work hours later", "النقاط ليست ساعات.", "Points are not hours.")),
"B26": (None, ("a", "تصويت نهائي يحسم التقدير بالأغلبية", "A final vote that settles the estimate by majority", "الغرض كشف اختلاف الفهم.", "The aim is surfacing different understanding.")),
"B27": (None, ("a", "إنتاجية أعلى فعلًا من الفريق كله", "Genuinely higher productivity from the team", "ربط السرعة بالمكافأة يضخمها.", "Tying velocity to bonuses inflates it.")),
"B28": (None, ("a", "كتاريخ واحد ثابت يُبلغ للراعي", "As one fixed, committed date given to the sponsor", "التنبؤ نطاق.", "A forecast is a range.")),
"B29": (("يوضح الهدف ويزيل العوائق ويمكّن الفريق", "Clarifies the goal, clears blockers, enables"), ("c", "يأمر الفريق ويراقب تنفيذ كل مهمة عن قرب", "Commands the team and closely monitors every task", "هذه قيادة تحكمية.", "That is command-and-control.")),
"B31": (("جعل الفريق متعدد الوظائف بالمهارة أو التدريب", "Make it cross-functional: add the skill or train"), ("c", "الضغط أكثر على الفريق الآخر حتى يسلم في موعده", "Push the other team harder so it delivers on time", "يعالج العرض لا السبب.", "It treats the symptom.")),
"B33": (("ضياع؛ التنظيم الذاتي ليس غياب القيادة", "Drift; self-organising isn't no leadership"), ("b", "أداء أعلى بفضل الحرية الكاملة للفريق", "Higher performance thanks to the team's total freedom", "الحرية بلا إطار تُضيع.", "Freedom with no frame drifts.")),
"B35": (("قائمة موحدة ودمج مستمر", "A shared backlog and continuous integration"), ("c", "منسق دمج يجمع العمل في النهاية", "An integrator who assembles all the work at the end", "الدمج المتأخر يخفي المشكلات.", "Late integration hides problems.")),
"B36": (None, ("c", "مساواة سرعة الفرق ببعضها", "Equalizing velocity across the teams", "الغرض كشف الاعتماديات.", "The aim is surfacing dependencies.")),
"B38": (("تمويل الفرق والمنتجات لا المشاريع", "Funding teams and products, not projects"), ("c", "ميزانية أكبر لكل فريق تُعتمد سنويًا", "A bigger budget for each team, approved yearly", "الفرق في طريقة التمويل.", "The difference is how funding works.")),
"B39": (("فرق تجريبية وتوسع تدريجي والتنبؤي حيث يناسب", "Pilots, gradual scaling, predictive where it fits"), ("b", "الرشيق لا يناسب البنوك أصلًا بسبب القيود التنظيمية", "Agile doesn't suit banks at all, because of regulation", "يمكن تطبيقه بحذر.", "It can be applied with care.")),
"B47": (("عند التقديم يُشعر المدير ويظهر الرصيد", "On submit the manager is notified; balance shows"), ("a", "النموذج سريع وبسيط وسهل على الموظفين استخدامه", "The form is fast, simple and easy for staff to use", "غير قابل للاختبار.", "Not testable.")),
"B48": (("الأولى أكبر نحو أربع مرات", "The first is about four times bigger"), ("b", "الأولى تستغرق 8 ساعات عمل بالضبط", "The first takes exactly 8 hours of work", "النقاط نسبية لا ساعات.", "Points are relative, not hours.")),
"B49": (("يملك مهارات التسليم دون انتظار غيره", "Has the skills to deliver without waiting"), ("b", "فريق يعمل دون أي مدير يشرف عليه", "A team that works without any manager", "متعدد الوظائف يعني المهارات.", "Cross-functional is about skills.")),
"B51": (None, ("c", "تقييم كل فرد بالنقاط التي أنجزها", "Rating each person by the story points they finished", "يدفع للتنافس داخل الفريق.", "It drives competition within the team.")),
"B53": (None, ("b", "قراءة الخطة والتأكد من الالتزام بها", "Read the plan and check it was followed exactly", "المراجعة عرض المنتج.", "The review shows the product.")),
"B56": (("يعيد مشكلات التقدير المطلق", "It brings back absolute-estimate problems"), ("b", "لأن أدوات العمل الرشيق لا تدعم ذلك", "Because the agile tools don't support it", "السبب يتعلق بالغرض.", "The reason is the purpose.")),
"B57": (None, ("d", "دمج عمل كل الفرق في نهاية الإصدار", "Merging all the teams' work at the end of the release", "الدمج المتأخر خطر.", "Late merging is risky.")),
"B58": (None, ("b", "تحويل كل الفرق دفعة واحدة في الموعد نفسه", "Convert all teams at once, on the same date", "التوسع التدريجي أسلم.", "Gradual scaling is safer.")),
"B60": (None, ("c", "أن العمل نفسه أصبح أبسط من قبل", "That the work itself got simpler than before", "الفرق في تكوين الفريق.", "The difference is team make-up.")),
}
FIX = {}
for _s, (_r, (_i, _ar, _en, _war, _wen)) in _E.items():
    FIX[_s] = dict(o={_i: (_ar, _en, _war, _wen)})
    if _r: FIX[_s]["r"] = _r

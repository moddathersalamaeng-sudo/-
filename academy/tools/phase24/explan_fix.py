"""Phase 25: stronger wrong options for the improvement planning bank (CRS-EX-PLAN).
Long right answers are said more briefly, and one weak wrong option becomes a fuller, plausible one
with its own short reason."""
PREFIX = "Q-EX-PLAN-"
_E = {
"L01": (("كثير من المجالات أعراض لفجوات قليلة يعالجها مشروع مملوك", "Many AFIs are symptoms of a few gaps one owned project can fix"), ("c", "لأن النموذج يشترط سبعة محاور بالضبط في كل خطة تحسين حتى يقبلها المقيمون", "Because the model requires exactly seven themes in every plan for assessors to accept it", "النموذج لا يحدد عددًا.", "The model sets no number.")),
"L04": (("في مراجعات الإدارة والاستراتيجية القائمة", "In the existing management and strategy reviews"), ("c", "لا مكان محدد؛ فالمالكون يعرفون مشاريعهم ويتابعونها بأنفسهم دون حاجة لاجتماع", "Nowhere set; owners know their projects and follow them up without a meeting", "المتابعة تحتاج موضعًا في الإدارة.", "Follow-up needs a place in management.")),
"SCN": (("المحوران الداعمان للهدف المتأخر، وتأجيل البقية بتاريخ مراجعة", "The two themes behind the off-track goal; park the rest with a date"), ("d", "المحوران الأرخص تكلفة أيًا كان ما يدعمانه، لأن الميزانية محدودة هذا العام ولا تسمح بأكثر", "The two cheapest themes, whatever they support, as this year's budget allows no more", "التكلفة وحدها لا تحدد الأولوية.", "Cost alone does not set priority.")),
"L05": (None, ("b", "تمويل ذاتي من ميزانيات الإدارات المشاركة في المشاريع", "Self-funding from the budgets of the units taking part", "الحل في التوقيت.", "The fix is timing.")),
"L06": (None, ("c", "شراء الحل الجاهز الآن قبل ارتفاع سعره العام القادم", "Buy the ready-made solution now before its price rises", "التحليل يسبق الحل.", "Analysis comes before the fix.")),
"L07": (("لكشف المشكلات مبكرًا بتكلفة قليلة وإقناع المتشككين", "To find problems early and cheaply, and win over sceptics"), ("c", "لتأجيل التعميم حتى تتوفر الميزانية الكاملة في العام القادم", "To defer the full rollout until next year's full budget is available", "التجربة لها غرض آخر.", "The pilot serves another aim.")),
"L08": (None, ("b", "الضغط على المحلل لإنجاز الثلاثة في الوقت نفسه", "Push the analyst to finish all three at the same time", "الضغط لا يزيد القدرة.", "Pressure adds no capacity.")),
"L09": (None, ("a", "نجاح لأن كل الأنشطة نُفذت في موعدها", "Success, since every activity was done on time", "النشاط ليس أثرًا.", "Activity is not impact.")),
"L10": (("توحيد الممارسة في الأنظمة والإجراءات", "Standardize the practice in systems and procedures"), ("b", "مزيد من التدريب فقط للموظفين الجدد والقدامى", "Only more training for both new and existing staff on it", "التدريب وحده لا يثبت التغيير.", "Training alone does not lock in change.")),
"B06": (None, ("b", "لتسريع القرارات وتقليل النقاش في المجلس", "To speed up decisions and cut board discussion", "الغرض الشفافية والقبول.", "The aim is transparency and buy-in.")),
"B07": (("أولويات غير مقبولة تفوت الأهم", "Unaccepted priorities that miss what matters"), ("b", "قرارات أسرع ومدعومة جيدًا من القيادة", "Faster decisions that are well backed by leadership", "القرار الفردي يفقد القبول.", "A solo decision loses buy-in.")),
"B09": (("مالك وهدف قابل للقياس ونطاق وفريق وموارد ومعالم", "Owner, measurable goal, scope, team, resources, milestones"), ("b", "اسم المشروع وراعيه وتاريخ الانتهاء المتوقع فقط", "Just the project name, its sponsor and the expected end date", "الميثاق يحتاج أكثر.", "A charter needs more.")),
"B12": (("رفع الشكاوى المغلقة خلال 5 أيام من 45% إلى 80%", "Complaints closed in 5 days: 45% → 80%"), ("b", "تحسين معالجة الشكاوى بشكل ملحوظ خلال العام القادم", "Improve complaint handling noticeably over the coming year", "غير قابل للقياس.", "Not measurable.")),
"B14": (None, ("a", "اللوحات أولًا لأنها أسرع في إظهار النتائج للإدارة", "Dashboards first, as they show results to management faster", "اللوحات تعتمد على البيانات.", "Dashboards depend on the data.")),
"B15": (("بقرارات: تسريع أو دعم أو توجيه أو إغلاق", "With decisions: speed up, support, redirect, close"), ("d", "عروض تقديمية لكل مشروع عن إنجازاته وأنشطته", "Presentations from each project on what it achieved", "المراجعة تنتج قرارات.", "A review produces decisions.")),
"B17": (None, ("c", "لأنه سهل التنفيذ ولا يحتاج موارد", "Because it's easy to do and needs no resources", "المنافسة على الموارد هي السبب.", "Competition for resources is why.")),
"B20": (None, ("c", "أُلغي التقييم الذاتي في الدورة التالية", "The self-assessment was cancelled next cycle", "النتيجة دخول المشاريع للخطة.", "The result was projects in the plan.")),
"B21": (None, ("c", "العصف الذهني وحده لجمع أكبر عدد من الأفكار", "Brainstorming alone, to gather as many ideas as possible", "يحتاج أدوات السبب.", "It needs cause tools.")),
"B22": (None, ("d", "إصلاح آمن ومفيد دائمًا لأنه مجرب في أماكن أخرى", "Always a safe, useful fix, as it's been tried elsewhere", "قد لا يناسب السبب.", "It may not fit the cause.")),
"B23": (("في النظام: الأدوار والعمليات والحوافز", "In the system: roles, processes, incentives"), ("b", "عادة في أخطاء الأفراد وقلة انتباههم أثناء العمل", "Usually in individuals' errors and lack of care", "الأسباب نظامية غالبًا.", "Causes are mostly systemic.")),
"B25": (None, ("b", "لأن المنهجية تشترط ثلاثة خيارات دائمًا", "Because the method always needs three options", "الغرض الاختيار بمعايير.", "The aim is choosing by criteria.")),
"B26": (("لفصل أثر الحل عن العوامل العامة", "To separate the fix's effect from general factors"), ("b", "لإثبات أن الموقع الأول أفضل من الثاني", "To show that the first site is better run than the second", "الغرض قياس الأثر.", "The aim is measuring effect.")),
"B29": (("كمحفظة بلوحة ومراجعة فصلية واعتماديات", "As a portfolio: board, quarterly review, dependencies"), ("b", "كل مشروع على حدة بمتابعة مالكه فقط دون غيره", "Each project on its own, followed up only by its owner", "يفقد الرؤية الشاملة.", "It loses the whole view.")),
"B30": (None, ("d", "منهجية فعالة ومتسقة مستخدمة في كل المشاريع", "An efficient, consistent method used across all projects", "غياب الملكية يمنع الاستمرار.", "No ownership, no lasting change.")),
"B33": (None, ("c", "تنفيذ كل الأنشطة المخططة في موعدها وضمن ميزانيتها", "Carrying out every planned activity on time and on budget", "النجاح بالأثر.", "Success is the effect.")),
"B37": (("توحيد الممارسة وتدريب الجدد ومالك ومؤشر ومراجعة", "Standard practice, new-hire training, owner, KPI, review"), ("a", "تقرير نهائي مفصل يوثق المشروع وما حققه من نتائج للأرشيف", "A detailed final report recording the project and its results", "التقرير لا يثبت التغيير.", "A report does not lock in change.")),
"B40": (None, ("b", "كم كلف المشروع حتى الآن مقارنة بالميزانية؟", "What has the project cost so far, against budget?", "السؤال عن الاستمرارية.", "The question is sustainability.")),
"B43": (None, ("d", "منسق من مكتب الجودة يتابع المشروع", "A quality-office coordinator who tracks it", "الملكية للأعمال.", "Ownership belongs to the business.")),
"B45": (None, ("d", "حماس أكبر ونتائج أسرع", "More enthusiasm and faster results all round", "الكثرة تسبب التعثر.", "Too many stall.")),
"B46": (("بيانات في 7 أنظمة بلا مالك ولا إلزام بالبيانات", "Data in 7 systems, no owner, no data-based decisions"), ("a", "ضعف المهارات التحليلية ومهارات إعداد التقارير لدى المديرين فقط", "Only the managers' weak analytical and reporting skills", "الأسباب نظامية.", "The causes are systemic.")),
"B48": (None, ("a", "أسماء أعضاء الفريق وأدوارهم في كل مشروع", "The team members' names and roles on each project", "اللوحة للتقدم.", "The board shows progress.")),
"B51": (("بطاقة لكل فرصة وتجميع صامت ثم تسمية", "A card each, silent grouping, then naming"), ("a", "نقاش مفتوح فقط بين كل المشاركين في الورشة", "Open discussion only, among all the participants", "الطريقة محددة.", "The method is specific.")),
"B53": (None, ("c", "وصف عام للتحسين الذي يأمله الفريق", "A general description of the improvement the team hopes for", "يحتاج أرقامًا وموعدًا.", "It needs numbers and a date.")),
"B55": (("حوكمة بيانات وقالب قرار ثم الأداة", "Data governance and a decision template, tool later"), ("c", "أداة التحليل الجديدة فقط لأنها الحل الأسرع المتاح", "The new analytics tool only, as it's the fastest fix available", "الأداة لا تحل السبب.", "A tool does not fix the cause.")),
"B59": (None, ("a", "لتقييم أداء الموظفين الجدد في وقت مبكر", "To appraise the new staff's performance early on", "الغرض منع عودة القديم.", "The aim is stopping old ways.")),
}
FIX = {}
for _s, (_r, (_i, _ar, _en, _war, _wen)) in _E.items():
    FIX[_s] = dict(o={_i: (_ar, _en, _war, _wen)})
    if _r: FIX[_s]["r"] = _r

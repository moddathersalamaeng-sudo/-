"""Phase 25: stronger wrong options for the self-assessment bank (CRS-EX-SA).
Long right answers are said more briefly, and one weak wrong option becomes a fuller, plausible one
with its own short reason. A few options also lose a guessed 'he' or 'him'."""
PREFIX = "Q-EX-SA-"
_E = {
"L01": (("محاكاة على نمط الجوائز بوثيقة وزيارة ميدانية", "An award-style simulation with a document and site visit"), ("a", "استبيان إدراك يوزع على كل الموظفين وتُحلل نتائجه إحصائيًا بالتفصيل", "A perception questionnaire sent to all staff, with results analysed statistically", "الاستبيان أخف الطرق لا أعمقها.", "A questionnaire is the lightest method, not the deepest.")),
"L02": (("جعل كل الفرق تجمع الأدلة نفسها في سجل واحد", "So every team gathers the same evidence in one register"), ("a", "جمع أكبر عدد ممكن من الوثائق والسجلات من كل إدارة قبل الورشة", "To collect as many documents and records as possible from each unit before the workshop", "الكثرة لا تعني الاتساق.", "Volume is not consistency.")),
"L04": (None, ("c", "تقرير أطول وأكثر تفصيلًا في العام القادم يغطي كل المعايير", "A longer, more detailed report next year covering every criterion", "التقييم ينتهي بقرار.", "Assessment ends in a decision.")),
"SCN": (("الإقرار بالقلق، ومراجعة أي تقدير يقدم المعترض دليلًا فات الفريق، والإبقاء على البقية؛ والتقديرات الصادقة تحمي قرارات المجلس", "Acknowledge the concern, revisit any rating the objector can evidence, keep the rest; honest ratings protect the board"), ("a", "رفع كل التقديرات حفاظًا على الهدوء في الاجتماع وتجنبًا لأي خلاف مع الإدارة العليا قبل عرض التقرير النهائي على مجلس الإدارة في اجتماعه القادم", "Raise all the ratings to keep the peace in the meeting and avoid any clash with senior management before the board sees the report", "التضخيم يدمر قيمة التقييم.", "Inflation destroys the assessment's value.")),
"L05": (None, ("b", "معايير خارجية أشد صرامة من النموذج الداخلي المطبق", "Harsher external criteria than the internal model applies", "السبب في التجميل الداخلي.", "The cause is internal whitewashing.")),
"L06": (None, ("c", "لأن منهجية التقييم الذاتي تشترط ذلك دائمًا", "Because the self-assessment method always demands it", "الغرض الممارسة والمعايرة.", "The aim is practice and calibration.")),
"L07": (None, ("c", "فقط لتوفير الوقت في بداية اليوم الأول من الورشة", "Just to save time at the start of the workshop's first day", "الغرض الآراء المستقلة.", "The aim is independent views.")),
"L08": (("إعادة التأطير للنظام وعرض الدليل وطلب المزيد", "Reframe to the system, show evidence, invite more"), ("d", "حذف الملاحظة من التقرير حفاظًا على العلاقة مع المدير", "Delete the finding to keep the relationship with the manager", "الحذف دون دليل يفقد الصدق.", "Deleting without evidence loses honesty.")),
"L09": (("ما نفخر به وما سنحسنه ولماذا وكيف يساهمون", "What we're proud of, what we'll fix, how they can help"), ("c", "الدرجات فقط لكل معيار مقارنة بالعام الماضي", "Scores only for each criterion, compared with last year", "الموظفون يحتاجون المعنى.", "Staff need the meaning.")),
"B05": (None, ("c", "طول التقرير وعدد صفحاته وملاحقه المرفقة به", "The report's length, number of pages and annexes", "المطلوب التزام القيادة.", "What's needed is leadership commitment.")),
"B06": (("مستويات وأقسام مختلفة ومدرب", "Mixed levels and units, trained"), ("c", "المديرون فقط لأنهم الأعرف بالأداء", "Managers only, as they know performance best", "التنوع يقلل التحيز.", "Diversity reduces bias.")),
"B07": (None, ("c", "تقرير مفصل يُحفظ في ملف التميز", "A detailed report filed in the excellence folder", "بلا قرار لا أثر.", "No decision, no effect.")),
"B08": (("التحضير والأدلة والتقييم الفردي والإجماع والتقرير والقرار", "Prepare, evidence, solo scoring, consensus, report, decide"), ("c", "كتابة التقرير أولًا ثم جمع الأدلة التي تدعم ما ورد فيه من تقديرات", "Write the report first, then gather the evidence to back it up", "التسلسل معكوس.", "The order is reversed.")),
"B10": (None, ("a", "يحسم الأمر بنفسه ويحدد الدرجة النهائية", "Settles it alone and sets the final score", "الميسر لا يقرر المحتوى.", "A facilitator does not decide content.")),
"B11": (None, ("c", "رأي رئيس الجلسة لأنه الأعلى رتبة في القاعة", "The chair's view, as the most senior person", "الإجماع بالأدلة.", "Consensus rests on evidence.")),
"B12": (("نتائج تعكس رأي الأعلى رتبة لا الأدلة", "Findings mirror the senior's view, not evidence"), ("c", "قرارات أسرع ونقاش أقصر لكل المشاركين في الورشة", "Faster decisions and a shorter debate for everyone", "السرعة لا تعوض فقد الدقة.", "Speed does not make up for lost accuracy.")),
"B13": (None, ("c", "شكر المشاركين على جهدهم وتوزيع الشهادات على الجميع", "Thanking participants and handing out certificates to all", "الورشة تنتهي بقرار.", "The workshop ends in a decision.")),
"B14": (None, ("a", "لتقييم أداء المشاركين فرديًا", "To rate the participants individually", "الغرض الثقة.", "The aim is trust.")),
"B15": (None, ("d", "الفوز بالجائزة في الدورة الحالية مباشرة", "Winning the award in the current cycle straight away", "الغرض أولويات التحسين.", "The aim is improvement priorities.")),
"B18": (None, ("c", "غرض محايد لا يؤثر على قيمة التقييم", "A neutral aim with no effect on the assessment", "الغرض الخاطئ يضيع القيمة.", "A wrong aim wastes the value.")),
"B19": (("النموذج وRADAR والأدلة والكتابة والمعايرة", "Model, RADAR, evidence, writing, calibration"), ("a", "المحاسبة وإعداد الميزانيات والتقارير المالية", "Accounting, budgeting and financial reporting", "ليست مهارات التقييم.", "Not assessment skills.")),
"B21": (None, ("a", "أسرع بفضل الخبرة المتراكمة", "Faster, thanks to the expertise built up over cycles", "يزيد التجميل.", "It increases whitewashing.")),
"B23": (None, ("c", "فرض وجهات النظر الشخصية على المجموعة كلها", "Imposing personal views on the whole group", "الميسر محايد.", "A facilitator stays neutral.")),
"B26": (("أدوات تيسير منظمة توفر الوقت وتوازن المشاركة", "Structured tools save time and balance input"), ("d", "يجب أن تكون الورش أطول بكثير لتغطية كل شيء بالتفصيل", "Workshops should be longer to cover everything", "المشكلة في التيسير.", "The issue is facilitation.")),
"B27": (("الأدلة قبل الآراء والاحترام والسرية", "Evidence first, respect, confidentiality"), ("b", "يتحدث الأعلى رتبة أولًا لتوجيه النقاش", "Seniors speak first to guide the discussion", "يؤثر على الآخرين.", "It sways the others.")),
"B28": (("شكر المتحدث وطلب رأي الآخرين أو استخدام البطاقات", "Thank the speaker, ask others, or use cards"), ("a", "ترك المشارك يتحدث كما يشاء طوال الجلسة دون أي تدخل", "Let the participant keep talking as much as they like", "يسيطر على النقاش.", "They dominate the discussion.")),
"B30": (None, ("b", "التصويت برفع الأيدي لحسم الخلاف بسرعة", "A show-of-hands vote to settle it quickly", "الحسم بالأدلة.", "Evidence settles it.")),
"B31": (None, ("d", "استبعاد المدير المدافع من الورشة فورًا", "Exclude the defensive manager from the workshop", "التدخل المبكر أفضل.", "Early intervention is better.")),
"B32": (("ملخص للجميع وتفاصيل للمالكين وحوار", "A summary for all, details for owners, dialogue"), ("d", "رسالة واحدة موحدة لكل المنظمة عبر البريد", "One single message for the whole organization, sent by email", "الجماهير مختلفة.", "Audiences differ.")),
"B33": (None, ("a", "انخفاض شكاوى الموظفين من عملية التقييم فقط", "Fewer complaints from staff about the assessment only", "المؤشرات المذكورة أوسع.", "The indicators are wider.")),
"B34": (None, ("d", "حماية السرية والخصوصية للأشخاص المعنيين بالنتائج", "Protected confidentiality for the people involved", "الإخفاء يفقد الثقة.", "Hiding loses trust.")),
"B36": (("عملية التقييم نفسها: الغرض والجهد والآراء", "The process itself: aim, effort, views"), ("c", "الدرجات فقط مقارنة بدورة التقييم في العام الماضي", "Scores only, compared with last year's cycle", "المراجعة للعملية.", "The review is of the process.")),
"B37": (None, ("c", "لوم المالك وتسجيل ذلك في محضر الاجتماع", "Blame the owner and record it in the minutes", "الحل مالك بديل.", "The fix is a backup owner.")),
"B38": (("بربطه بأدلة جديدة مع ثبات المنهج", "By linking to new evidence, same method"), ("c", "بمقارنة درجات الدورتين مباشرة دون تحليل", "By comparing the two cycles' scores directly", "الدرجات وحدها مضللة.", "Scores alone mislead.")),
"B40": (("تقليص الورش من 5 أيام إلى 3", "Workshops cut from 5 days to 3"), ("c", "زيادة عدد المقيمين في فريق كل ورشة", "More assessors on each workshop team", "التحسين في الكفاءة.", "The gain is efficiency.")),
"B41": (None, ("a", "نقاش مفتوح دون أي أدوات أو أدلة", "Open discussion without any tools or evidence", "يحتاج الأدلة.", "It needs evidence.")),
"B44": (("الصورة العامة والقوة والموضوعات والدرجات", "Overall picture, strengths, themes, scores"), ("a", "أسماء الأشخاص المقصرين في كل إدارة وأقسامها", "Names of the people found negligent in each unit", "التقرير عن النظام.", "The report is on the system.")),
"B45": (None, ("b", "طلب درجات مرتفعة من الفريق", "Asking the team for high scores", "يدمر الصدق.", "It destroys honesty.")),
"B47": (("ليصلوا مستعدين للنقاش", "So they come ready to discuss"), ("d", "لأن الجدول الزمني يتطلب ذلك", "Because the schedule requires it", "الغرض الاستعداد.", "The aim is readiness.")),
"B49": (None, ("b", "شكر عام فقط لكل من شارك", "Only general thanks to everyone involved", "يحتاج مشاريع ودعوة.", "It needs projects and an invitation.")),
"B51": (None, ("c", "أدلة كاملة ومتحقق منها دائمًا لكل بند", "Always full, verified evidence for every item", "الجهد متوسط.", "The effort is medium.")),
"B52": (None, ("b", "لتسجيل الحضور في الجلسة", "To take attendance at the session", "الغرض الموارد.", "The aim is resources.")),
"B56": (("يكشف اختلاف الفهم ويبني المهارة", "It surfaces gaps in understanding and builds skill"), ("c", "أسرع فقط في التنفيذ من الطريقة القديمة", "It's just faster to run than the old way", "الفائدة أعمق.", "The gain is deeper.")),
"B58": (("عُدلت النتيجة جزئيًا وقُبل الباقي", "The finding was partly adjusted; the rest stood"), ("b", "رُفض السجل وبقيت النتيجة كما هي دون تعديل", "The log was rejected and the finding kept as written", "الدليل الجديد يُقبل.", "New evidence is accepted.")),
"B59": (("ارتفاع «أعرف أولويات التحسين» في الاستبيان", "A rise in “I know the priorities” in surveys"), ("a", "عدد الشرائح المعروضة على الموظفين", "The number of slides shown to staff", "النشاط ليس أثرًا.", "Activity is not effect.")),
"B60": (None, ("a", "لخفض تكلفة تدريب المقيمين الجدد", "To cut training cost for new assessors", "الغرض المقارنة.", "The aim is comparability.")),
}
# options that only needed a guessed 'him' taken out
_X = {
"SCN": {"d": ("إبلاغ الرئيس التنفيذي عن المعترض", "Report the objector to the CEO", "التصعيد قبل الحوار متعجل.", "Escalation before dialogue is premature.")},
"B28": {"b": ("طرد المشارك", "Remove the participant", "غير صحيح.", "Not correct."),
        "d": ("إسكات المشارك بحدة", "Silence the participant harshly", "غير صحيح.", "Not correct.")},
}
FIX = {}
for _s, (_r, (_i, _ar, _en, _war, _wen)) in _E.items():
    FIX[_s] = dict(o={_i: (_ar, _en, _war, _wen)})
    if _r: FIX[_s]["r"] = _r
for _s, _o in _X.items():
    FIX.setdefault(_s, dict(o={}))["o"].update(_o)

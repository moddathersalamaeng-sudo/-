"""Phase 25: stronger wrong options for the cost-of-quality bank (CRS-Q-COQ). Category and arithmetic items stay as they are."""
PREFIX = "Q-Q-COQ-"
def o(ar, en, war, wen): return (ar, en, war, wen)
FIX = {
"L02": dict(r=("تعريف كل بند من بنود التكلفة والمعدلات المطبقة", "Definitions of each cost element and the rates to apply"), o={
  "a": o("الرقم الإجمالي المتوقع قبل البدء حتى لا تفاجأ الإدارة", "The expected total up front, so management is not surprised", "يحدد النتيجة قبل البيانات.", "Sets the answer before the data."),
  "c": o("الأقسام التي ستُحمّل عليها التكاليف", "Which departments the costs are charged to", "ليس الأساس.", "Not the basis."),
  "d": o("لا شيء؛ الجودة تملك الأرقام", "Nothing; quality owns the numbers", "يفقد المصداقية.", "Loses credibility.")}),
"L03": dict(r=("ليعرف متخذ القرار أي الأرقام حقائق وأيها تقديرات بافتراضات", "So decision-makers see which figures are facts and which are estimates"), o={
  "a": o("لأن دمجها يضخم الإجمالي ويجعل التقرير أكثر إقناعًا للإدارة العليا", "Because merging them inflates the total and makes the report more persuasive", "يضر المصداقية.", "Harms credibility."),
  "b": o("لأن التكاليف الخفية ليست حقيقية", "Because hidden costs are not real", "هي حقيقية لكن مقدرة.", "Real but estimated."),
  "c": o("لأن المدققين يمنعون الجمع بينها", "Because auditors forbid combining them", "ليس السبب.", "Not the reason.")}),
"L04": dict(r=("ارتفاع طفيف في الوقاية، وانخفاض التقييم والفشل والإجمالي", "Prevention up slightly; appraisal, failure and total down"), o={
  "a": o("ارتفاع كل الفئات الأربع مع زيادة حجم الإنتاج", "All four categories rise as output grows", "ليس نضجًا.", "Not maturity."),
  "b": o("انخفاض الوقاية وارتفاع الفشل", "Prevention falls, failure rises", "تراجع.", "Decline."),
  "d": o("ارتفاع حاد في التقييم لاكتشاف عيوب أكثر قبل وصولها للعميل", "Appraisal rises sharply to catch more defects before customers do", "ليس النمط الناضج.", "Not the mature pattern.")}),
"SCN": dict(r=("نقل الاستثمار إلى الوقاية عند مصادر أكبر تكاليف الفشل", "Shift investment to prevention at the sources of the main failure costs"), o={
  "a": o("إضافة محطة الفحص لأن مزيدًا من الفحص أكثر أمانًا للعميل على المدى القصير", "Add the inspection station, since more checking protects customers short term", "يعالج العرض.", "Treats the symptom."),
  "c": o("إيقاف كل الفحوص", "Stop all inspection", "متطرف.", "Extreme."),
  "d": o("تقليل تكرار تقارير الفشل", "Report failure costs less often", "يخفي المشكلة.", "Hides it.")}),
"L07": dict(r=("تتبع عينة من الحالات وتسجيل كل إعادة وتصحيح ووقته", "Trace a sample of cases, logging each redo, correction and its time"), o={
  "a": o("انطباع الموظفين عن حجم الأخطاء", "Staff impressions of error volume", "غير دقيق.", "Imprecise."),
  "b": o("بنود الميزانية المعتمدة للقسم ومقارنتها بالمصروف الفعلي خلال السنة", "The department's approved budget lines against actual spend for the year", "لا يظهر الفشل.", "Shows no failure."),
  "d": o("سؤال المدير عن تقديره", "Ask the manager's estimate", "غير دقيق.", "Imprecise.")}),
"L08": dict(r=("مقارنة التكلفة الكلية لا السعر وحده", "Compare total cost, not price alone"), o={
  "a": o("اختياره لأن السعر أقل، ومطالبته بتعويض تكاليف الفرز", "Choose him for the lower price and claim sorting costs back", "يتجاهل التكلفة الكلية.", "Ignores total cost."),
  "b": o("تجاهل التكاليف لأنها خارج بند الشراء", "Ignore the costs as outside purchasing", "خطأ.", "Wrong."),
  "c": o("رفض كل الموردين", "Reject all suppliers", "متطرف.", "Extreme.")}),
"L09": dict(r=("التكلفة ونسبتها واتجاهها، وأكبر بنود الفشل، وتوصية استثمار", "Cost, ratio and trend, top failure items, and an investment recommendation"), o={
  "a": o("عشرون جدولًا تغطي كل بنود التكلفة بالتفصيل لكل قسم وكل شهر", "Twenty tables covering every cost item by department and month", "لا يوجه القرار.", "Guides no decision."),
  "b": o("الأرقام فقط", "Numbers only", "ناقص.", "Incomplete."),
  "c": o("أسماء المتسببين", "Names of those to blame", "لوم.", "Blame.")}),
"L10": dict(r=("القياس للتحسين لا للوم، وإلا اختفت البيانات", "Measurement is for improvement, not blame, or data vanish"), o={
  "a": o("تقليل التسجيل حتى لا تُستخدم الأرقام ضد أحد", "Record less so numbers are not used against anyone", "يفقد البيانات.", "Loses the data."),
  "c": o("العقاب يعمل إذا كان عادلًا", "Punishment works if fair", "البيانات اختفت.", "Data vanished."),
  "d": o("عقوبات أشد على من يخفي الهالك حتى يعود التسجيل", "Harsher penalties for hiding scrap until recording returns", "يزيد الخوف.", "More fear.")}),
"B01": dict(r=("تأهيل مورد جديد قبل الشراء", "Qualifying a new supplier before buying"), o={
  "a": o("تكلفة الضمان", "Warranty cost", "فشل خارجي.", "External failure."),
  "c": o("فحص الاستلام لأول دفعة من المورد الجديد", "Receiving inspection of the new supplier's first lot", "تقييم.", "Appraisal."),
  "d": o("الهالك", "Scrap", "فشل داخلي.", "Internal failure.")}),
"B02": dict(o={
  "a": o("تدريب المفتشين على طرق القياس", "Training inspectors on measurement", "وقاية.", "Prevention."),
  "b": o("المرتجعات", "Returns", "فشل خارجي.", "External failure."),
  "c": o("إعادة التشغيل", "Rework", "فشل داخلي.", "Internal failure.")}),
"B03": dict(r=("الاستثمار في الوقاية يخفض الفشل بأضعاف تكلفته", "Prevention cuts failure by many times its cost"), o={
  "a": o("الفشل حتمي ويجب تخصيص ميزانية ثابتة له كل عام", "Failure is unavoidable and needs a fixed yearly budget", "عكس الفكرة.", "The opposite."),
  "b": o("التكاليف ثابتة", "Costs are fixed", "خطأ.", "Wrong."),
  "d": o("الفحص أفضل استثمار", "Inspection is the best investment", "خطأ.", "Wrong.")}),
"B05": dict(r=("أكبر 5 إلى 8 بنود، معرفة بوضوح ومتفق عليها مع المالية", "The biggest 5 to 8 items, clearly defined and agreed with finance"), o={
  "a": o("تقدير إجمالي واحد من المدير", "One overall guess from the manager", "غير موثوق.", "Unreliable."),
  "c": o("كل البنود الممكنة من اليوم الأول لضمان صورة كاملة ودقيقة للإدارة", "Every possible item from day one, for a complete picture", "يغرق البرنامج.", "Swamps the programme."),
  "d": o("انتظار دقة كاملة", "Wait for full precision", "يؤخر.", "Delays.")}),
"B06": dict(r=("للمقارنة العادلة عبر الزمن مع تغير الحجم", "To compare fairly over time as volume changes"), o={
  "a": o("لأن النسبة أصغر من الرقم المطلق", "Because it looks smaller", "شكلي.", "Cosmetic."),
  "c": o("للشكل", "Cosmetic", "لا.", "No."),
  "d": o("لأن المالية تشترط ذلك في كل التقارير الشهرية المرفوعة للإدارة", "Because finance requires it in every monthly report", "ليس السبب.", "Not the reason.")}),
"B07": dict(r=("البدء بتقديرات معقولة أفضل من الانتظار", "Starting with reasonable estimates beats waiting"), o={
  "a": o("قرار صحيح", "Right decision", "خطأ.", "Wrong."),
  "b": o("الانتظار أكثر", "Wait longer", "خطأ.", "Wrong."),
  "c": o("قرار صحيح لأن الأرقام غير الدقيقة تضلل الإدارة وتضر بمصداقية الجودة", "Right, since inaccurate figures mislead and hurt quality's credibility", "يؤخر بلا داعٍ.", "Needless delay.")}),
"B08": dict(r=("وقت المديرين في حل مشكلات الجودة", "Managers' time solving quality problems"), o={
  "b": o("الهالك المسجل في نظام الإنتاج بالوزن والقيمة", "Scrap recorded in the production system by weight and value", "مسجل.", "Recorded."),
  "c": o("الضمان المسجل", "Booked warranty", "مسجل.", "Recorded."),
  "d": o("فواتير المعايرة", "Calibration invoices", "مسجل.", "Recorded.")}),
"B09": dict(r=("منفصلة، موسومة كتقديرات", "Separately, labelled as estimates"), o={
  "a": o("لا تُعرض", "Not shown", "يخفيها.", "Hides them."),
  "b": o("كأرقام دقيقة بجوار الأرقام المحاسبية", "As precise figures beside the accounts", "مضلل.", "Misleading."),
  "d": o("مدمجة مع المحاسبية", "Mixed with accounting", "مضلل.", "Misleading.")}),
"B10": dict(r=("مخفية في تكاليف الشحن، لا في تكلفة الجودة", "Hidden in freight, not in cost of quality"), o={
  "a": o("في بند التقييم لأنها مرتبطة بفحص الدفعات المتأخرة", "Under appraisal, as it relates to checking late lots", "خطأ.", "Wrong."),
  "b": o("لا تظهر أبدًا", "Never anywhere", "تظهر كشحن.", "Shows as freight."),
  "d": o("في الوقاية", "Prevention", "خطأ.", "Wrong.")}),
"B11": dict(r=("باريتو لبنود الفشل والعائد المتوقع لكل مشروع", "A Pareto of failure items and each project's expected return"), o={
  "a": o("الأسهل تنفيذًا أولًا لتحقيق نتائج سريعة يراها الجميع", "Easiest first, for quick wins everyone can see", "ليس الأولوية.", "Not the priority."),
  "c": o("حسب ترتيب الأقسام", "By department", "لا.", "No."),
  "d": o("حسب تاريخ الاقتراح", "By date proposed", "لا.", "No.")}),
"B12": dict(r=("انتقال الإنفاق نحو الوقاية مع انخفاض الإجمالي", "Spending shifts toward prevention as the total falls"), o={
  "b": o("زيادة الفحص", "More inspection", "لا.", "No."),
  "c": o("زيادة عدد التقارير الصادرة وانتظامها كل شهر", "More reports, issued regularly every month", "نشاط.", "Activity."),
  "d": o("ثبات التكلفة", "Flat cost", "لا.", "No.")}),
"B13": dict(r=("يخفي تكلفة الفشل ويحسن الصورة زيفًا", "It hides failure cost and flatters the picture"), o={
  "a": o("أدق لأن الفرز نوع من الفحص في النهاية", "More accurate, since sorting is a kind of inspection after all", "تصنيف خاطئ.", "Misclassified."),
  "c": o("صحيح", "Correct", "خطأ.", "Wrong."),
  "d": o("لا فرق", "No difference", "يوجد.", "There is.")}),
"B16": dict(r=("الثبات عبر الزمن", "Consistency over time"), o={
  "a": o("تغييرها كل فترة حسب احتياجات التقرير", "Changing them each period as reports need", "يكسر المقارنة.", "Breaks comparison."),
  "b": o("السرية", "Secrecy", "لا.", "No."),
  "d": o("التعقيد", "Complexity", "لا.", "No.")}),
"B17": dict(r=("تنطبق: إعادة المعالجة والتصحيحات والشكاوى والعملاء المفقودون", "It does: reprocessing, corrections, complaints and lost customers"), o={
  "a": o("صحيح، لأن البنوك لا تنتج منتجات مادية يمكن فحصها", "Right, since banks make no physical product to inspect", "خطأ.", "Wrong."),
  "b": o("للمصانع فقط", "Factories only", "خطأ.", "Wrong."),
  "c": o("لا رد", "No reply", "لا.", "No.")}),
"B20": dict(r=("الوقت المستغرق × تكلفة الساعة", "Time spent × hourly cost"), o={
  "a": o("سعر المنتج", "Product price", "لا.", "No."),
  "b": o("عدد العملاء مضروبًا في متوسط قيمة المعاملة", "Customer count times average transaction value", "لا.", "No."),
  "c": o("الإيجار", "Rent", "لا.", "No.")}),
"B22": dict(r=("تتبع عينة وتقدير التكلفة السنوية وعرضها", "Trace a sample, estimate yearly cost and present it"), o={
  "a": o("تقديم شكوى رسمية للإدارة العليا", "A formal complaint to top management", "لا يقنع.", "Not persuasive."),
  "b": o("التجاهل", "Ignore", "لا.", "No."),
  "c": o("فرض جزاءات على الأخطاء المتكررة في المالية والموارد البشرية", "Penalties for repeat errors in finance and HR", "لوم.", "Blame.")}),
"B23": dict(r=("إعادة كتابة تقرير بسبب أخطاء البيانات", "Rewriting a report due to data errors"), o={
  "a": o("تدريب جديد", "New training", "وقاية.", "Prevention."),
  "b": o("التدقيق الداخلي السنوي على إجراءات الإدارة المالية", "The yearly internal audit of finance procedures", "تقييم.", "Appraisal."),
  "c": o("تصميم نموذج", "Designing a form", "وقاية.", "Prevention.")}),
"B24": dict(r=("الساعات × الحضور × تكلفة الساعة، موسومة كتقدير", "Hours × attendees × hourly cost, marked as an estimate"), o={
  "b": o("نسبة ثابتة 10% من رواتب المديرين", "A flat 10% of managers' salaries", "تقدير عشوائي.", "Arbitrary."),
  "c": o("الانطباع", "Impression", "لا.", "No."),
  "d": o("بند الاجتماعات في الميزانية", "The meetings budget line", "لا.", "No.")}),
"B26": dict(r=("الحوافز تتجاهل التكلفة الكلية", "Incentives ignore total cost"), o={
  "a": o("كل الموردين سيئون", "All suppliers are bad", "تعميم.", "Overgeneral."),
  "c": o("لا عيب", "None", "خطأ.", "Wrong."),
  "d": o("الإنتاج متساهل في فحص الاستلام", "Production is lax on receiving checks", "ليس الجذر.", "Not the root.")}),
"B27": dict(r=("الفحص والفرز والرفض والتوقف وإعادة التشغيل والشكاوى والمتابعة", "Inspection, sorting, rejection, downtime, rework, complaints, follow-up"), o={
  "b": o("الضرائب فقط", "Taxes only", "ناقص.", "Incomplete."),
  "c": o("الشحن والجمارك والتأمين وتكلفة التخزين حتى الاستخدام فقط", "Only freight, customs, insurance and storage until use", "ناقص.", "Incomplete."),
  "d": o("الإيجار", "Rent", "لا.", "No.")}),
"B28": dict(r=("كمبرر لاستثمار مشترك في تحسين جودة المورد", "As a case for joint investment in the supplier's quality"), o={
  "a": o("للعقاب فقط", "Only to punish", "لا.", "No."),
  "b": o("لا استخدام", "No use", "لا.", "No."),
  "c": o("للتفاوض على خصم سنوي يعوض تكاليف الجودة التي تتحملها المنظمة", "To negotiate an annual discount covering the quality costs borne", "تعويض لا تطوير.", "Compensation, not development.")}),
"B29": dict(r=("خلاصة وتوصية استثمار مع عائدها", "A conclusion and an investment recommendation with its return"), o={
  "a": o("الألوان", "Colours", "سطحي.", "Superficial."),
  "b": o("رسوم بيانية بدل الجداول لتسهيل القراءة على الإدارة", "Charts instead of tables to ease reading for management", "سطحي.", "Superficial."),
  "d": o("جداول أكثر", "More tables", "لا.", "No.")}),
"B31": dict(r=("في المراجعة الإدارية بانتظام، مع متابعة القرارات", "At management review, regularly, with decisions followed up"), o={
  "a": o("مرة واحدة", "Once", "لا.", "No."),
  "c": o("على لوحة الإعلانات في الممرات ليطلع عليها كل العاملين في المصنع", "On the corridor notice board for all plant staff", "لا يقود قرارًا.", "No decision."),
  "d": o("الأرشيف", "Archive", "لا.", "No.")}),
"B32": dict(r=("أي الفئات تحركت ولماذا، وهل هو مستدام", "Which categories moved and why, and is it lasting"), o={
  "a": o("كيف نخفيه", "How to hide it", "لا.", "No."),
  "c": o("كيف نحتفل به ونعلنه لكل العاملين في المنظمة", "How to celebrate and announce it to all staff", "سابق لأوانه.", "Premature."),
  "d": o("من نكافئ", "Whom to reward", "سابق لأوانه.", "Premature.")}),
"B34": dict(r=("دمج البنود في أنظمة البيانات القائمة مع تقرير آلي", "Build items into existing data systems with an automatic report"), o={
  "a": o("تعيين موظفين إضافيين لجمع البيانات يدويًا من كل الأقسام", "Hire extra staff to gather data by hand from every department", "غير مستدام.", "Not sustainable."),
  "b": o("التخلي عنه", "Drop it", "لا.", "No."),
  "c": o("جداول أكبر", "Bigger spreadsheets", "لا.", "No.")}),
"B35": dict(r=("مطاردة الدقة المحاسبية بدل الاستخدام", "Chasing accounting precision instead of use"), o={
  "a": o("البدء مبكرًا", "Starting early", "ليس فخًا.", "Not a trap."),
  "b": o("التقارير القصيرة التي لا تشرح طريقة الحساب بالتفصيل", "Short reports that skip the calculation detail", "ليس الفخ الشائع.", "Not the common trap."),
  "c": o("الشراكة مع المالية", "Partnering finance", "ليس فخًا.", "Not a trap.")}),
"B36": dict(r=("رموز أسباب في نظام الإنتاج", "Reason codes in the production system"), o={
  "b": o("تقرير شهري مكتوب من المشرفين", "A written monthly report from supervisors", "مرهق.", "Tiring."),
  "c": o("ذاكرة المشرف", "Supervisor memory", "لا.", "No."),
  "d": o("لا تسجيل", "No recording", "لا.", "No.")}),
"B38": dict(r=("اتجاهها ونسبتها", "Its trend and ratio"), o={
  "a": o("دقة الكسور العشرية", "Decimal precision", "لا.", "No."),
  "b": o("لون التقرير", "Report colour", "لا.", "No."),
  "c": o("مقارنتها بأرقام المنافسين المنشورة", "Comparing with rivals' published figures", "غير قابلة للمقارنة غالبًا.", "Rarely comparable.")}),
"B39": dict(r=("عينات زمنية أو سجل أنشطة لفترة محددة", "Time sampling or an activity log for a set period"), o={
  "a": o("سؤال المديرين عن تقدير سنوي لما يقضونه من وقت", "Ask managers for a yearly estimate of their time", "غير دقيق.", "Imprecise."),
  "b": o("من سجلات الحضور والانصراف", "From attendance records", "لا تظهر النشاط.", "Shows no activity."),
  "c": o("الراتب كاملًا", "Whole salary", "مبالغة.", "Overstated.")}),
"B40": dict(r=("مشروع تحسين على الدهان مع تقدير العائد", "An improvement project on painting with a return estimate"), o={
  "a": o("معالجة كل البنود بالتساوي حتى لا يُهمل أي قسم", "Tackle all items equally so no area is neglected", "يشتت الجهد.", "Spreads effort."),
  "b": o("خفض الإنتاج", "Cut output", "لا.", "No."),
  "d": o("فحص أكثر", "More inspection", "لا.", "No.")}),
"B42": dict(r=("عملاء يتصلون مرارًا بشأن المشكلة نفسها", "Customers calling repeatedly about the same issue"), o={
  "b": o("تدريب الموظفين", "Staff training", "وقاية.", "Prevention."),
  "c": o("تقييم جودة المكالمات المسجلة أسبوعيًا من المشرفين", "Weekly supervisor scoring of recorded calls", "تقييم.", "Appraisal."),
  "d": o("تصميم النص", "Script design", "وقاية.", "Prevention.")}),
"B43": dict(r=("لا تظهر في أي حساب", "They appear in no account"), o={
  "a": o("لا تفاجئهم", "They don't", "بل تفاجئ.", "They do."),
  "c": o("لأنها صغيرة مقارنة بتكاليف الإنتاج", "They are small next to production costs", "عكس الواقع.", "Not so."),
  "d": o("لأنها غير صحيحة", "They are false", "لا.", "No.")}),
"B45": dict(r=("في أسباب التأخير كالطاقة والموردين", "In causes of delay like capacity and suppliers"), o={
  "b": o("خطابات اعتذار أسرع", "Faster apology letters", "لا يعالج السبب.", "Misses the cause."),
  "c": o("الإعلان", "Ads", "لا.", "No."),
  "d": o("مزيد من الفحص النهائي قبل الشحن لتجنب المرتجعات", "More final inspection before shipping to avoid returns", "لا يعالج التأخير.", "Misses delay.")}),
"B46": dict(r=("قراءة الاتجاهات وربطها بقرارات الاستثمار", "Reading trends and linking them to investment decisions"), o={
  "a": o("حفظ الأرقام الرئيسية لكل بند وفئة", "Memorising the key figures for each item", "لا يفيد.", "Useless."),
  "b": o("لا تدريب", "None", "لا.", "No."),
  "c": o("على تحديد المسؤول", "On assigning blame", "لوم.", "Blame.")}),
"B47": dict(r=("يضيف فقدان العملاء والسمعة إلى التكلفة المباشرة", "It adds lost customers and reputation to direct cost"), o={
  "b": o("لأنه أرخص", "It's cheaper", "لا.", "No."),
  "c": o("لا فرق", "No difference", "لا.", "No."),
  "d": o("لأنه نادر ولا تتوفر عنه بيانات كافية للتخطيط", "It is rare and poorly recorded for planning", "ليس السبب.", "Not the reason.")}),
"B49": dict(r=("فقدان مصداقية التقرير لدى المالية", "The report losing credibility with finance"), o={
  "a": o("أرقام أكبر تقنع الإدارة أكثر بالاستثمار في الجودة", "Bigger figures that persuade management to invest", "على حساب المصداقية.", "At credibility's cost."),
  "b": o("دقة أكبر", "More accuracy", "لا.", "No."),
  "c": o("تقرير أقصر", "Shorter report", "لا.", "No.")}),
"B50": dict(r=("تكلفة الفشل التي سيخفضها مقابل تكلفة الوقاية الإضافية", "The failure cost it cuts against the added prevention cost"), o={
  "a": o("عدد المشاركين", "Participants", "لا.", "No."),
  "b": o("مدة المشروع ومدى التزام الفريق بالجدول المعتمد", "Duration and keeping to the approved schedule", "ليس الأساس.", "Not the basis."),
  "c": o("الحماس", "Enthusiasm", "لا.", "No.")}),
"B53": dict(r=("هدر إداري يُحسب ضمن تكلفة الجودة الرديئة", "Admin waste counted as poor-quality cost"), o={
  "a": o("تكلفة وقاية لأنها تمنع الإنفاق غير المصرح به في المنظمة", "Prevention, since it stops unauthorised spending", "مبالغ فيها.", "Excessive."),
  "b": o("لا تكلفة", "No cost", "لا.", "No."),
  "c": o("استثمار", "Investment", "لا.", "No.")}),
"B54": dict(r=("سجلات الاستلام والرفض والتوقف والشكاوى المرتبطة بالمورد", "Receiving, rejection, downtime and complaint records tied to the supplier"), o={
  "a": o("الفاتورة فقط", "Invoice only", "ناقص.", "Incomplete."),
  "b": o("لا مصدر", "None", "لا.", "No."),
  "d": o("رأي المشتري وتقييمه السنوي للمورد في نظام المشتريات", "The buyer's view and yearly supplier rating in the purchasing system", "غير موضوعي.", "Subjective.")}),
"B56": dict(r=("مالك محدد في الجودة بشريك من المالية", "A named owner in quality with a finance partner"), o={
  "a": o("المدقق", "The auditor", "لا.", "No."),
  "b": o("العميل", "The customer", "لا.", "No."),
  "d": o("الإدارة المالية وحدها لأنها تملك الحسابات والأرقام", "Finance alone, since it owns the accounts and figures", "ناقص.", "Incomplete.")}),
"B59": dict(r=("هل انتقل الإنفاق للوقاية وانخفض الإجمالي", "Whether spending moved to prevention and total fell"), o={
  "a": o("أسماء العاملين", "Staff names", "لا.", "No."),
  "b": o("الربح فقط", "Profit only", "لا.", "No."),
  "c": o("أداء فريق الجودة في جمع البيانات والالتزام بمواعيد التقارير", "The quality team's data collection and report timeliness", "ليس الغرض.", "Not the aim.")}),
"B60": dict(r=("بموعد لمراجعة النتائج", "With a review date for results"), o={
  "a": o("لا شيء", "Nothing", "لا.", "No."),
  "b": o("بتوقيع معد التقرير", "With the author's signature", "لا.", "No."),
  "d": o("بشكر الفريق على جهوده", "Thanking the team", "لا.", "No.")}),
}

# Second pass: a slightly fuller wording where the key was still the longest.
LONGER = {
"B34": ("a", "تعيين موظفين إضافيين لجمع البيانات يدويًا من كل الأقسام كل شهر", "Hire extra staff to gather the data by hand from every department each month"),
"B39": ("a", "سؤال المديرين عن تقدير سنوي لما يقضونه من وقت على المشكلات", "Ask managers for a yearly estimate of their time on problems"),
"B54": ("d", "رأي المشتري وتقييمه السنوي للمورد في نظام المشتريات المعتمد لدى المنظمة", "The buyer's view and the yearly supplier rating held in the company's purchasing system"),
"B60": ("d", "بشكر الفريق على جهوده في إعداده", "By thanking the team for preparing it"),
"B32": ("c", "كيف نحتفل به ونعلنه لكل العاملين في المنظمة هذا الشهر", "How to celebrate and announce it to all staff this month"),
"B22": ("c", "فرض جزاءات على الأخطاء المتكررة في المالية والموارد البشرية فورًا", "Penalties for repeat errors in finance and HR, starting now"),
"B40": ("a", "معالجة كل البنود بالتساوي حتى لا يُهمل أي قسم من الأقسام", "Tackle all items equally so no area of the plant is neglected"),
}
for _sfx, (_id, _ar, _en) in LONGER.items():
    _spec = FIX[_sfx]["o"]; _a, _e, _war, _wen = _spec[_id]; _spec[_id] = (_ar, _en, _war, _wen)

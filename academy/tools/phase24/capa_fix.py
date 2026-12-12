"""Phase 25: stronger wrong options for the CAPA course bank (CRS-Q-CAPA), same shape as supplier_fix."""
PREFIX = "Q-Q-CAPA-"
def o(ar, en, war, wen): return (ar, en, war, wen)
FIX = {
"L01": dict(r=("46 من 1,200 كرتونة من المنتج X بملصقات خاطئة من مركز التوزيع 2 بين 3 و17 مايو، ولا شيء من المركز 1", "46 of 1,200 cartons of X mislabelled from DC-2, 3 to 17 May; none from DC-1"), o={
  "a": o("المشغلون في مركز التوزيع 2 لا يراجعون الملصقات قبل الشحن", "DC-2 operators do not check labels before shipping", "تفترض سببًا وتلوم قبل جمع الحقائق.", "It assumes a cause and blames before the facts."),
  "c": o("ارتفاع ملحوظ في أخطاء الملصقات خلال شهر مايو", "A noticeable rise in labelling errors during May", "تنقصها الأماكن والأرقام والمقارنة.", "It lacks places, numbers and a contrast."),
  "d": o("طابعة الملصقات في مركز التوزيع 2 تحتاج استبدالًا", "The DC-2 label printer needs replacing", "هذا حل مقترح لا وصف مشكلة.", "That is a proposed solution, not a problem statement.")}),
"L02": dict(r=("عندما تُظهر البيانات أو تجربة أن المشكلة تتبع وجود السبب", "When data or a trial show the problem follows the cause"), o={
  "a": o("عندما يتفق الفريق كله على أنه السبب الأرجح", "When the whole team agrees it is the most likely cause", "الاتفاق رأي لا دليل.", "Agreement is opinion, not proof."),
  "b": o("عندما يظهر في أكثر من فرع في مخطط عظمة السمكة", "When it shows on more than one branch of the fishbone", "المخطط يولد احتمالات ولا يثبتها.", "The diagram generates options; it does not prove them."),
  "c": o("عندما يعتمد المدير تقرير التحليل ويوقعه", "When the manager approves and signs the analysis report", "الاعتماد الإداري لا يثبت السبب.", "Management sign-off does not prove a cause.")}),
"L03": dict(o={
  "b": o("تصحيح ممتد لباقي الخطوط", "Correction extended to the other lines", "التصحيح يعالج منتجًا معيبًا قائمًا.", "Correction deals with existing defective product."),
  "c": o("احتواء احتياطي للخطوط المجاورة", "Precautionary containment of nearby lines", "الاحتواء يعزل منتجًا مشتبهًا به لا يمنع الحدوث.", "Containment isolates suspect product; it does not prevent occurrence."),
  "d": o("إجراء تصحيحي على مستوى المصنع", "Plant-wide corrective action", "التصحيحي يعالج سبب مشكلة وقعت في المكان نفسه.", "Corrective action addresses a cause where the problem occurred.")}),
"L04": dict(o={
  "a": o("بعد اكتمال تنفيذ الإجراء مباشرة", "Right after the action is completed", "يفتح باب تفصيل المعيار على النتيجة.", "It invites fitting the criterion to the result."),
  "c": o("عند الإغلاق، بالاتفاق مع صاحب الإجراء", "At closure, agreed with the action owner", "متأخر ويُضعف الموضوعية.", "Too late and weakens objectivity."),
  "d": o("في أول مراجعة إدارية بعد التنفيذ", "At the first management review after implementation", "متأخر جدًا عن التخطيط.", "Far too late for planning.")}),
"SCN": dict(r=("اعتبار الإجراءات السابقة غير فعالة وإعادة التحليل: لماذا يبقى العزم الخاطئ ممكنًا؟", "Treat earlier CAPAs as ineffective and reanalyse why wrong torque stays possible"), o={
  "a": o("إعادة تدريب الفني تدريبًا أعمق مع اختبار عملي", "Retrain the fitter in more depth with a practical test", "تكرار نوع إجراء فشل مرتين.", "Repeats a kind of action that already failed twice."),
  "b": o("نقل الفني إلى عمل آخر وتعيين فني أكثر خبرة", "Move the fitter and assign a more experienced one", "لا يزيل إمكانية الخطأ.", "It does not remove the chance of the error."),
  "c": o("ضم البلاغ الجديد إلى الإجراء السابق المفتوح", "Merge the new report into the earlier open CAPA", "يخفي أن الإجراءات السابقة لم تنجح.", "It hides that the earlier actions failed.")}),
"L05": dict(r=("من يعرفون العملية والمنتج والبيانات، مع راعٍ من الإدارة", "People who know the process, product and data, plus a management sponsor"), o={
  "a": o("ممثل من كل قسم في المصنع لضمان التمثيل", "One person from every department for representation", "فريق كبير لا يملك معرفة العملية.", "A large team without process knowledge."),
  "b": o("مدير الجودة ومراجع خارجي مستقل", "The quality manager and an independent external auditor", "يفتقد معرفة العملية والملكية.", "It lacks process knowledge and ownership."),
  "d": o("مدير الجودة وحده ثم يوزع الإجراءات", "The quality manager alone, who then assigns actions", "يضعف التحليل والتبني.", "It weakens analysis and adoption.")}),
"L06": dict(r=("منع التكرار على مستوى النظام: العمليات والوثائق والمخاطر والدروس", "System-wide recurrence prevention: processes, documents, risks, lessons"), o={
  "a": o("تنفيذ الإجراءات التصحيحية الدائمة والتحقق منها", "Implementing and validating permanent corrective actions", "هذه الخطوة السادسة.", "That is step 6."),
  "b": o("تحديد السبب الجذري وسبب عدم الاكتشاف", "Identifying the root cause and the escape cause", "هذه الخطوة الرابعة.", "That is step 4."),
  "d": o("تقدير الفريق وإغلاق المشكلة رسميًا", "Recognising the team and formally closing", "هذه الخطوة الثامنة.", "That is step 8.")}),
"L07": dict(r=("تحليل الحواجز الأخرى التي فشلت ولماذا", "Analysis of the other barriers that failed, and why"), o={
  "a": o("سؤال المشغل لماذا أدخل التاريخ الخاطئ", "Asking the operator why they entered the wrong date", "يبقى عند الحلقة الأخيرة.", "It stays at the last link."),
  "b": o("إضافة توقيع مراجعة ثانٍ على كل إدخال", "Adding a second review signature on every entry", "حل قبل التحليل، وحاجز ضعيف.", "A fix before analysis, and a weak barrier."),
  "c": o("تدريب عام لكل المشغلين على إدخال البيانات", "General data-entry training for all operators", "إجراء ضعيف لا يحلل الحواجز.", "A weak action that skips the barriers.")}),
"L08": dict(o={
  "b": o("نعم، إذا اجتازت الأنابيب اختبار الضغط", "Yes, if the pipes pass a pressure test", "الاختبار لا يجيز انحرافًا يمس السلامة داخليًا.", "A test does not allow an internal safety deviation."),
  "c": o("نعم، بموافقة مدير الإنتاج والجودة معًا", "Yes, with both production and quality managers' approval", "السلامة لا تُقبل بتنازل داخلي.", "Safety is not accepted by internal concession."),
  "d": o("نعم، إذا وُثق الانحراف في سجل التنازلات", "Yes, if recorded in the concession log", "التوثيق لا يجيز الانحراف.", "Recording does not make it acceptable.")}),
"L09": dict(r=("رفضه وطلب تحليل نظامي لسبب الحدوث وسبب التسرب", "Reject it and ask for system analysis of occurrence and escape"), o={
  "a": o("تغيير المورد فورًا لأن الرد يدل على ضعف نظامه", "Switch supplier at once, as the reply shows a weak system", "متسرع قبل منحه فرصة تحليل حقيقي.", "Hasty before a real analysis is asked for."),
  "c": o("قبوله مع طلب سجل تدريب المشغل", "Accept it and ask for the operator's training record", "يقبل تحليلًا ضعيفًا.", "It accepts a weak analysis."),
  "d": o("قبوله ومتابعة الدفعات القادمة فقط", "Accept it and only watch the next lots", "لا يعالج السبب.", "It does not address the cause.")}),
"L10": dict(o={
  "a": o("عدد الطلبات المغلقة شهريًا", "Requests closed per month", "كمية لا جودة.", "Quantity, not quality."),
  "b": o("متوسط عمر الطلبات المفتوحة", "Average age of open requests", "سرعة لا جودة.", "Speed, not quality."),
  "c": o("نسبة الطلبات المغلقة في موعدها", "Share closed on time", "سرعة لا جودة.", "Speed, not quality.")}),
"B01": dict(o={
  "b": o("من، ولماذا، وكيف", "Who, why and how", "ليست أبعاد الجدول.", "Not the table's dimensions."),
  "c": o("التكلفة، والوقت، والمسؤول", "Cost, time and owner", "ليست أبعاد الجدول.", "Not the table's dimensions."),
  "d": o("السبب، والحل، والموعد", "Cause, fix and deadline", "ليست أبعاد الجدول.", "Not the table's dimensions.")}),
"B02": dict(o={
  "a": o("هل يجب تغيير مادة العبوة؟", "Should the bottle material change?", "قفز إلى حل.", "Jumps to a fix."),
  "c": o("من المشغلون في الخط 3؟", "Who operates line 3?", "يبحث عن شخص لا اختلاف.", "Looks for a person, not a difference."),
  "d": o("هل نوقف الخط 3 مؤقتًا؟", "Should line 3 stop for now?", "احتواء محتمل، لا سؤال التحليل التالي.", "Possible containment, not the next analysis question.")}),
"B03": dict(r=("التغييرات قرب بداية المشكلة تقترح أسبابًا قابلة للاختبار", "Changes near the start suggest testable causes"), o={
  "a": o("معرفة من أجرى التغيير لمحاسبته", "Finding who made the change to hold them accountable", "اللوم ليس الغرض.", "Blame is not the aim."),
  "b": o("التأكد أن كل تغيير موثق في سجل التغييرات", "Making sure every change is logged", "فائدة توثيقية فقط.", "A record-keeping benefit only."),
  "c": o("إثبات أن المشكلة ليست من التصميم", "Proving the problem is not from design", "ليس الغرض.", "Not the purpose.")}),
"B04": dict(o={
  "b": o("اتساق السبب مع كل الحقائق المعروفة", "Consistency with all known facts", "مستوى أضعف.", "A weaker level."),
  "c": o("ارتباط إحصائي قوي في البيانات", "A strong statistical correlation in the data", "أقوى من الرأي لكن أضعف من التكرار والإيقاف.", "Stronger than opinion, weaker than reproduce-and-stop."),
  "d": o("إجماع خبراء العملية على السبب", "Process experts agreeing on the cause", "رأي لا دليل.", "Opinion, not proof.")}),
"B05": dict(r=("العمل على سبب ضعيف الإثبات يحتاج متابعة أدق", "A weakly proven cause needs closer follow-up"), o={
  "b": o("لأن المدقق يطلب نسبة تحقق ثابتة", "Because auditors want a fixed verification ratio", "لا توجد نسبة ثابتة.", "There is no fixed ratio."),
  "c": o("لا حاجة إذا اتفق الفريق على السبب", "No need if the team agrees on the cause", "الاتفاق لا يغني.", "Agreement is not enough."),
  "d": o("لإكمال نموذج التقرير فقط", "Only to complete the report form", "ليس الغرض.", "Not the purpose.")}),
"B06": dict(r=("مقارنتها بالحقائق والبيانات لاختيار الأرجح للاختبار", "Check them against facts and data to pick likely ones to test"), o={
  "a": o("تصويت الفريق لاختيار أهم ثلاثة أسباب", "Team vote to pick the top three", "التصويت رأي لا دليل.", "Voting is opinion."),
  "c": o("وضع إجراء لكل سبب من الأسباب العشرين", "An action for each of the twenty causes", "هدر وإجراءات بلا أساس.", "Wasteful and unfounded."),
  "d": o("البدء بالأسباب الأسهل في المعالجة", "Start with the easiest causes to fix", "السهولة ليست دليلًا.", "Ease is not evidence.")}),
"B07": dict(o={
  "b": o("تصحيح فوري للمنتج المعيب", "Immediate correction of defective product", "هذا تصحيح.", "That is correction."),
  "c": o("إزالة سبب مشكلة وقعت لمنع تكرارها", "Removing the cause of a problem that happened", "هذا إجراء تصحيحي.", "That is corrective action."),
  "d": o("عزل المنتج المشتبه به حتى الفحص", "Isolating suspect product until inspection", "هذا احتواء.", "That is containment.")}),
"B08": dict(r=("معايير مكتوبة: الخطورة والتكرار وأثر العميل والامتثال", "Written criteria: severity, recurrence, customer and compliance impact"), o={
  "a": o("عند ورود ملاحظة من التدقيق فقط", "Only when an audit raises a finding", "يترك مشكلات مهمة بلا معالجة.", "It leaves important problems untreated."),
  "c": o("بقرار مدير القسم حسب تقديره", "At the department manager's discretion", "غير متسق.", "Inconsistent."),
  "d": o("لكل مشكلة مهما كانت بسيطة", "For every problem however minor", "يُغرق النظام.", "It floods the system.")}),
"B09": dict(r=("معايير فتح واضحة، والحالات البسيطة تُصحح وتُسجل للاتجاهات", "Clear opening criteria; simple cases corrected and logged for trends"), o={
  "a": o("إغلاق الطلبات القديمة جماعيًا", "Bulk-close the old requests", "إغلاق شكلي.", "A cosmetic closure."),
  "b": o("توسيع فريق الإجراءات لمعالجة كل طلب", "Grow the CAPA team to handle every request", "يعالج العرض لا السبب.", "Treats the symptom."),
  "d": o("أولوية حسب تاريخ الفتح، الأقدم أولًا", "Prioritise by opening date, oldest first", "يتجاهل الخطورة.", "It ignores severity.")}),
"B10": dict(o={
  "a": o("عند إغلاق الإجراء", "At closure", "متأخر.", "Too late."),
  "b": o("بعد أول تدقيق داخلي", "After the first internal audit", "متأخر.", "Too late."),
  "c": o("بعد شهر من التنفيذ", "A month after implementation", "متأخر.", "Too late.")}),
"B11": dict(r=("إغلاق إداري لا فني، ويجب تسميته كذلك", "An administrative, not technical, closure; label it so"), o={
  "b": o("إغلاق صحيح لأن الإجراءات نُفذت كلها", "A valid closure since all actions were done", "التنفيذ لا يثبت الفعالية.", "Doing is not proving."),
  "c": o("إغلاق فعال إذا لم تتكرر المشكلة بعد", "Effective if the problem has not recurred yet", "غياب التكرار القصير ليس دليلًا.", "A short gap is not evidence."),
  "d": o("إغلاق مقبول بشرط متابعة في التدقيق التالي", "Acceptable with follow-up at the next audit", "ما زال بلا دليل فعالية.", "Still no effectiveness evidence.")}),
"B12": dict(o={
  "a": o("اسم المسؤول وتاريخ الإغلاق", "Owner name and closure date", "ناقص.", "Incomplete."),
  "c": o("قائمة الإجراءات وتوقيع المدير", "Action list and manager signature", "لا يقيس الأثر.", "It does not measure impact."),
  "d": o("عدد العاملين الذين تدربوا", "Number of people trained", "نشاط لا نتيجة.", "Activity, not result.")}),
"B13": dict(o={
  "b": o("كل شكاوى العملاء عن العبوات", "All customer complaints about packaging", "واسع جدًا.", "Too broad."),
  "c": o("جودة خطوط التعبئة في المصنع", "Quality of the plant's filling lines", "واسع جدًا.", "Too broad."),
  "d": o("تسريب العبوات بكل أحجامها", "Leakage across all bottle sizes", "واسع دون حقائق تجمعه.", "Broad without facts linking it.")}),
"B14": dict(o={
  "a": o("كتابة تقرير التحليل النهائي", "Writing the final analysis report", "دور الفريق.", "The team's role."),
  "b": o("تحليل البيانات واختيار السبب", "Analysing data and choosing the cause", "دور الفريق.", "The team's role."),
  "c": o("متابعة الجداول الزمنية يوميًا", "Tracking the timeline daily", "دور قائد الفريق.", "The team leader's role.")}),
"B15": dict(r=("ينقصه معرفة العملية والملكية، فيضعف السبب والتبني", "He lacks process knowledge and ownership, so causes and adoption weaken"), o={
  "a": o("بطء الحل لأن كل شيء يمر عبر شخص واحد", "Slow fixes as everything goes through one person", "ليست المشكلة الأساسية.", "Not the main problem."),
  "c": o("زيادة العبء على مدير الجودة فقط", "Only overloading the quality manager", "جانب ثانوي.", "A minor side."),
  "d": o("لا مشكلة لأنه الخبير الأول في المنظمة", "No problem since he is the top expert", "الخبرة لا تعوض معرفة العملية.", "Expertise does not replace process knowledge.")}),
"B16": dict(o={
  "a": o("وصف المشكلة", "Problem description", "الخطوة الثانية.", "Step 2."),
  "b": o("الإجراء الدائم", "Permanent action", "الخطوة الخامسة والسادسة.", "Steps 5 and 6."),
  "d": o("السبب الجذري", "Root cause", "الخطوة الرابعة.", "Step 4.")}),
"B17": dict(r=("تحليل وإجراء ضعيفان لن يمنعا التكرار", "Weak analysis and action that won't stop recurrence"), o={
  "b": o("تقرير مقبول إذا وُثق التدريب جيدًا", "Acceptable if the training is well documented", "التوثيق لا يقوي الإجراء.", "Records do not strengthen the action."),
  "c": o("تحليل جيد يحتاج إجراءً أقوى فقط", "Good analysis that needs a stronger action only", "التحليل نفسه ضعيف.", "The analysis itself is weak."),
  "d": o("مكتمل إذا لم تتكرر المشكلة لشهر", "Complete if no recurrence for a month", "شهر لا يكفي ولا يصلح الضعف.", "A month is not enough.")}),
"B18": dict(r=("الانضباط: لا قفز من الوصف إلى الحل", "Discipline: no jumping from description to fix"), o={
  "a": o("نموذج موحد يسهل قراءة التقارير", "A standard form that eases reading", "فائدة جانبية.", "A side benefit."),
  "b": o("سرعة الرد على العميل خلال أيام", "Fast reply to the customer within days", "ليس جوهره.", "Not its core."),
  "c": o("إرضاء متطلبات العميل الموثقة", "Meeting the customer's documented requirements", "ليس جوهره.", "Not its core.")}),
"B19": dict(o={
  "a": o("في الخطوة الثانية مع وصف المشكلة", "In step 2 with the problem description", "ليس مكانه.", "Not its place."),
  "c": o("في الخطوة الثالثة مع الاحتواء", "In step 3 with containment", "ليس مكانه.", "Not its place."),
  "d": o("في الخطوة السابعة مع منع التكرار", "In step 7 with prevention", "ليس مكانه.", "Not its place.")}),
"B20": dict(r=("معايرة إلزامية بعد كل تغيير مع فحص عزم آلي", "Mandatory calibration after each change plus automatic torque checks"), o={
  "a": o("ملصق تذكير بالمعايرة على الماكينة", "A calibration reminder sticker on the machine", "حاجز ضعيف.", "A weak barrier."),
  "b": o("فحص يدوي إضافي لعزم كل منتج بعد التغيير", "Extra manual torque checks after each change", "يعتمد على الانتباه.", "Relies on attention."),
  "d": o("تدريب الفنيين على أهمية المعايرة", "Training technicians on why calibration matters", "إجراء ضعيف.", "A weak action.")}),
"B21": dict(r=("لا يقع الحدث إلا عند اجتماع كل الأسباب", "The event happens only when all causes coincide"), o={
  "a": o("أي سبب منفرد يكفي لوقوع الحدث", "Any single cause is enough for the event", "هذه بوابة أو.", "That is an OR gate."),
  "b": o("السبب الأول في الترتيب الزمني يكفي", "The first cause in time is enough", "خطأ.", "Wrong."),
  "c": o("سببان على الأقل من أي نوع", "At least two causes of any kind", "خطأ.", "Wrong.")}),
"B22": dict(r=("إلغاء الإدخال اليدوي وأخذ التاريخ آليًا من أمر الشغل", "Remove manual entry; take the date from the work order"), o={
  "a": o("تدريب المشغلين على قراءة أمر الشغل بدقة", "Training operators to read the work order carefully", "إجراء ضعيف.", "A weak action."),
  "b": o("تنبيه على الشاشة يطلب تأكيد التاريخ", "An on-screen prompt to confirm the date", "يمكن تجاوزه بالعادة.", "Easily clicked through."),
  "d": o("مراجعة ثانية لكل تاريخ قبل الطباعة", "A second check of every date before printing", "حاجز لاحق لا يزيل الفرصة.", "A later barrier, not removal.")}),
"B23": dict(r=("يوقف لوم الحلقة الأخيرة ويقوي عدة دفاعات", "It stops blaming the last link and strengthens several defences"), o={
  "a": o("يسرع التحقيق بالتركيز على حاجز واحد", "It speeds the investigation by focusing on one barrier", "عكس الفكرة.", "The opposite."),
  "b": o("يحمّل الإدارة المسؤولية بدل العاملين", "It puts the blame on management instead of staff", "ليس لومًا.", "It is not blame."),
  "c": o("يحدد بسرعة الشخص المسؤول عن الخطأ", "It quickly names who made the error", "عكس الفكرة.", "The opposite.")}),
"B24": dict(r=("سحب عينة بعد كل تغيير داخل الدفعة أو مطابقة ملصقات آلية", "Sample after every in-batch change, or automatic label reconciliation"), o={
  "a": o("مساءلة المفتش لأنه لم يكتشف الخطأ", "Hold the inspector accountable for missing it", "لوم لا يعالج الثغرة.", "Blame leaves the gap."),
  "c": o("زيادة حجم العينة الأولى إلى الضعف", "Double the first sample size", "تبقى من البداية.", "Still from the start."),
  "d": o("أخذ العينة من نهاية الدفعة بدل بدايتها", "Take the sample from the end instead", "يفوت تغييرات منتصف الدفعة.", "Misses mid-batch changes.")}),
"B25": dict(r=("مجلس أو شخص مخول بعد تقييم الأثر", "An authorised board or person after impact assessment"), o={
  "a": o("مشرف الوردية التي اكتُشف فيها", "The supervisor of the shift that found it", "غير مخول.", "Not authorised."),
  "b": o("مدير الإنتاج لأنه يعرف أثر التأخير", "The production manager, who knows the delay impact", "تضارب مصالح.", "A conflict of interest."),
  "c": o("المفتش الذي اكتشف عدم المطابقة", "The inspector who found it", "غير مخول.", "Not authorised.")}),
"B26": dict(r=("قرار تحت ضغط التسليم بلا صلاحية أو تقييم أثر أو موافقة العميل", "A decision under delivery pressure without authority, assessment or customer consent"), o={
  "a": o("مرونة مقبولة إذا وُثق القرار", "Acceptable flexibility if documented", "التوثيق لا يمنح الصلاحية.", "Records do not grant authority."),
  "b": o("قرار تجاري سليم لتجنب غرامة التأخير", "A sound commercial call to avoid a late penalty", "يتجاهل الصلاحية والعميل.", "It ignores authority and the customer."),
  "d": o("مقبول إذا كانت الدفعة صغيرة والانحراف بسيطًا", "Acceptable if the lot is small and the deviation minor", "الحجم لا يجيز القرار.", "Size does not justify it.")}),
"B27": dict(o={
  "b": o("يُشحن مع شهادة إصلاح", "Ships with a repair certificate", "بلا فحص.", "No re-inspection."),
  "c": o("يُشحن فورًا لأنه أُصلح", "Ships at once since it was repaired", "بلا تحقق.", "No verification."),
  "d": o("يُخزن بصفة دائمة كمنتج درجة ثانية", "Kept permanently as second grade", "ليس الإجراء.", "Not the rule.")}),
"B28": dict(r=("تحويل المنتج لاستخدام تسمح به مواصفته", "Moving the product to a use its specification allows"), o={
  "a": o("إعادة تشغيل المنتج ليطابق المواصفة", "Reworking product to meet the spec", "هذا إعادة تشغيل.", "That is rework."),
  "b": o("قبول المنتج بتنازل من العميل", "Accepting product with customer concession", "هذا تنازل.", "That is a concession."),
  "c": o("إصلاح المنتج ليصبح صالحًا للاستخدام", "Repairing product so it is usable", "هذا إصلاح.", "That is repair.")}),
"B29": dict(r=("هل يمس الانحراف الوظيفة أو السلامة أو الامتثال؟", "Does it affect function, safety or compliance?"), o={
  "a": o("هل يوافق مدير الإنتاج على القبول؟", "Does the production manager agree?", "ليس السؤال الحاكم.", "Not the key question."),
  "b": o("ما تكلفة الخردة مقارنة بالقبول؟", "What does scrap cost versus accepting?", "سؤال ثانوي.", "A secondary question."),
  "c": o("هل سيلاحظ العميل الفرق؟", "Will the customer notice?", "سؤال خاطئ.", "The wrong question.")}),
"B30": dict(r=("المسؤولية باقية؛ يجب التحقق من الرد والفعالية", "Responsibility remains; the reply and effectiveness must be verified"), o={
  "a": o("مقبول لأن المسؤولية انتقلت إلى المورد", "Fine, since responsibility moved to the supplier", "المسؤولية لا تنتقل.", "Responsibility does not move."),
  "c": o("صحيح إذا حُدد موعد للرد في الطلب", "Correct if the request set a reply date", "يبقى بلا تحقق.", "Still unverified."),
  "d": o("كفاءة إدارية تقلل الملفات المفتوحة", "Admin efficiency that cuts open files", "إغلاق شكلي.", "Cosmetic closure.")}),
"B31": dict(r=("الاحتواء: فرز مخزونه والبضاعة في الطريق", "Containment: sort his stock and goods in transit"), o={
  "a": o("تحليل سبب جذري كامل خلال 24 ساعة", "A full root-cause analysis within 24 hours", "غير واقعي، والاحتواء أسبق.", "Unrealistic; containment comes first."),
  "b": o("خصم على الدفعة المعيبة وتكلفة الفرز", "A discount on the lot and sorting cost", "تعويض لا حماية.", "Compensation, not protection."),
  "c": o("خطة تدريب لعماله على الفحص", "A training plan for his inspectors", "ليس الأسرع أثرًا.", "Not the fastest protection.")}),
"B32": dict(r=("فحص مشدد للدفعات التالية، ثم العودة للعادي بعد دفعات سليمة", "Tightened inspection of later lots, back to normal after clean lots"), o={
  "a": o("قبول خطابه وتقرير التحليل المرفق", "Accept his letter and attached analysis", "لا يثبت الفعالية.", "Proves no effectiveness."),
  "b": o("زيارة واحدة لموقعه بعد التنفيذ", "One site visit after implementation", "لقطة لا دليل مستمر.", "A snapshot, not ongoing evidence."),
  "c": o("متابعة الشكاوى في التقييم السنوي", "Watch complaints at the annual rating", "متأخر.", "Too late.")}),
"B33": dict(r=("عينات وصور وأرقام دفعات ونتائج فحص", "Samples, photos, lot numbers and inspection results"), o={
  "a": o("وصف المشتري للمشكلة كما رآها", "The buyer's description as they saw it", "غير كافٍ.", "Not enough."),
  "b": o("شكوى العميل النهائي كما وردت", "The end customer's complaint as received", "ناقص الأدلة الفنية.", "Missing technical evidence."),
  "c": o("خطاب شكوى رسمي موقع من الإدارة", "A formal complaint letter signed by management", "لا يكفي دليلًا.", "Not evidence enough.")}),
"B34": dict(o={
  "a": o("تقليل الطلبات منه تدريجيًا دون إبلاغه", "Quietly cut orders over time", "بلا شفافية أو تحسين.", "No openness or improvement."),
  "b": o("خطاب تحذير رسمي في ملفه", "A formal warning letter on file", "لا يكفي وحده.", "Not enough alone."),
  "d": o("استبداله فورًا دون تقييم", "Replace it at once without evaluation", "متسرع.", "Hasty.")}),
"B35": dict(r=("لا إغلاق بلا دليل فعالية، ومراجعة ثانية للحالات الحرجة، وتدريب على التحقق", "No closure without effectiveness evidence, second review for critical cases, verification training"), o={
  "b": o("تمديد مهلة الإغلاق لكل الحالات", "Extend closure deadlines for every case", "لا يعالج الجودة.", "It does not fix quality."),
  "c": o("إعادة فتح الحالات الأربع المتكررة فقط", "Reopen only the four recurring cases", "يترك الخلل النظامي.", "It leaves the system flaw."),
  "d": o("تدريب الفرق على كتابة التقارير", "Train teams in report writing", "ليس الخلل.", "Not the flaw.")}),
"B36": dict(r=("تقيس الكمية لا الجودة وتشجع الإغلاق الشكلي", "It measures quantity, not quality, and rewards cosmetic closure"), o={
  "a": o("تحتاج تصنيفًا حسب القسم فقط", "It only needs a split by department", "لا يعالج الخلل.", "Misses the flaw."),
  "b": o("كافية إذا حُدثت أسبوعيًا", "Enough if updated weekly", "التحديث لا يغير ما تقيسه.", "Frequency does not change what it measures."),
  "d": o("لا عيب إذا كانت نسبة الإغلاق مرتفعة", "No flaw if the closure rate is high", "قد تكون إغلاقات شكلية.", "They may be cosmetic.")}),
"B37": dict(o={
  "a": o("لحساب متوسط زمن الإغلاق فقط", "Only to compute average closure time", "سرعة لا جودة.", "Speed, not quality."),
  "b": o("لإعادة فتح كل الحالات القديمة", "To reopen all old cases", "غير لازم.", "Not needed."),
  "c": o("لتجهيز قائمة الأدلة للمدقق", "To prepare evidence for the auditor", "ليس الهدف.", "Not the aim.")}),
"B38": dict(o={
  "a": o("عدد أعضاء فريق التحليل", "Analysis team headcount", "مدخل.", "An input."),
  "c": o("متوسط زمن إغلاق كل الحالات", "Average closure time of all cases", "لا يحمي العميل مباشرة.", "Does not protect the customer directly."),
  "d": o("زمن إصدار تقرير الخطوات الثماني", "Time to issue the 8D report", "ورق لا حماية.", "Paper, not protection.")}),
"B39": dict(r=("احتواء وتصحيح، ثم سبب جذري وإجراء، ثم نشر الدروس", "Contain and correct, then root cause and action, then share lessons"), o={
  "a": o("سبب جذري أولًا لتجنب احتواء خاطئ", "Root cause first to avoid wrong containment", "العميل غير محمي.", "Leaves the customer unprotected."),
  "c": o("تحليل ثم احتواء ثم تصحيح", "Analyse, then contain, then correct", "ترتيب خاطئ.", "Wrong order."),
  "d": o("نشر الدروس ثم الاحتواء", "Share lessons, then contain", "ترتيب خاطئ.", "Wrong order.")}),
"B40": dict(o={
  "a": o("سبب قوي لأنه يفسر ما حدث", "A strong cause since it explains what happened", "لا يفسر ما لم يحدث.", "It does not explain the is-not."),
  "c": o("سبب مثبت جزئيًا يكفي للعمل", "Partly proven, enough to act", "غير كافٍ.", "Not enough."),
  "d": o("سبب مؤكد إذا وافقت البيانات", "Confirmed if data agree", "البيانات تخالفه في ما لم يحدث.", "The is-not data contradict it.")}),
"B41": dict(r=("لمعرفة هل تتزايد أو تستقر أو تتراجع", "To know whether it is growing, steady or shrinking"), o={
  "a": o("لمعرفة من وراء الزيادة", "To find who is behind the rise", "لوم.", "Blame."),
  "b": o("لتقدير التكلفة الإجمالية للمشكلة", "To estimate total cost of the problem", "ليس الغرض.", "Not the purpose."),
  "c": o("لإعداد تقرير الإدارة الشهري", "For the monthly management report", "ليس الغرض.", "Not the purpose.")}),
"B42": dict(r=("حالتان منفصلتان بنطاقين محددين", "Two separate cases with defined scopes"), o={
  "a": o("معالجة الأسهل أولًا ثم الأخرى", "Fix the easier one first, then the other", "يؤخر بلا سبب.", "Delays for no reason."),
  "c": o("حالة واحدة لأن العميل واحد", "One case since it is one customer", "خلط مشكلتين.", "Mixes two problems."),
  "d": o("حالة واحدة بفريقين فرعيين", "One case with two sub-teams", "نطاق غير واضح.", "Unclear scope.")}),
"B43": dict(o={
  "b": o("احتواء مؤقت", "Interim containment", "الخطوة الثالثة.", "Step 3."),
  "c": o("وصف المشكلة", "Describe the problem", "الخطوة الثانية.", "Step 2."),
  "d": o("تحديد السبب", "Identify the cause", "الخطوة الرابعة.", "Step 4.")}),
"B44": dict(r=("أي سبب منفرد يكفي لوقوع الحدث", "Any single cause is enough for the event"), o={
  "a": o("يقع الحدث فقط باجتماع كل الأسباب", "The event needs all causes together", "هذه بوابة و.", "That is an AND gate."),
  "b": o("يلزم سببان على الأقل", "At least two causes are needed", "خطأ.", "Wrong."),
  "d": o("أول سبب في التسلسل فقط", "Only the first cause in sequence", "خطأ.", "Wrong.")}),
"B45": dict(r=("القرار والمبرر والصلاحية والكمية والتتبع", "Decision, rationale, authority, quantity and traceability"), o={
  "a": o("التاريخ ورقم الدفعة فقط", "Date and lot number only", "ناقص.", "Incomplete."),
  "b": o("اسم المفتش ونتيجة الفحص", "Inspector's name and result", "ناقص.", "Incomplete."),
  "c": o("القرار وتوقيع المشرف", "Decision and supervisor signature", "ينقصه المبرر والتتبع.", "Missing rationale and traceability.")}),
"B46": dict(o={
  "b": o("غرامة تعاقدية حتى يتحسن", "A contract penalty until it improves", "لا تبني القدرة.", "Builds no capability."),
  "c": o("التهديد بإيقاف التعامل فقط", "Only threatening to drop the supplier", "لا يبني القدرة.", "Builds no capability."),
  "d": o("رفض كل تقاريره حتى تتحسن", "Reject every report until it improves", "لا يساعده.", "It does not help him.")}),
"B47": dict(r=("الاتجاهات والمصادر المتكررة والموارد والتدريب", "Trends, recurring sources, resources and training"), o={
  "a": o("عدد الحالات المغلقة فقط", "Only the number closed", "كمية فقط.", "Quantity only."),
  "c": o("متوسط زمن الإغلاق لكل قسم", "Average closure time by department", "سرعة فقط.", "Speed only."),
  "d": o("قائمة أسماء المسؤولين المتأخرين", "Names of late owners", "لوم.", "Blame.")}),
"B48": dict(r=("مدة تغطي عدة دورات محتملة، مثل ستة أشهر", "Long enough to cover several cycles, e.g. six months"), o={
  "a": o("شهر واحد بعد التنفيذ", "One month after implementation", "أقصر من دورة.", "Shorter than a cycle."),
  "b": o("شهران، أي دورة واحدة", "Two months, one cycle", "دورة واحدة لا تكفي.", "One cycle is not enough."),
  "d": o("أسبوع للتأكد من التنفيذ", "A week to confirm implementation", "قصير جدًا.", "Far too short.")}),
"B49": dict(r=("تنفيذ الإجراءات الدائمة والتحقق من فعاليتها", "Implement permanent actions and validate them"), o={
  "a": o("منع التكرار على مستوى النظام", "System-wide recurrence prevention", "الخطوة السابعة.", "Step 7."),
  "b": o("تحديد السبب الجذري وسبب التسرب", "Root and escape causes", "الخطوة الرابعة.", "Step 4."),
  "d": o("اختيار الإجراءات الدائمة", "Choose permanent actions", "الخطوة الخامسة.", "Step 5.")}),
"B50": dict(r=("تقوية كل حاجز بدءًا بالأقوى، كإزالة فرصة الخطأ", "Strengthen each, starting with the strongest, like removing the error"), o={
  "a": o("تقوية الحاجز الأخير لأنه الأقرب للعميل", "Strengthen the last barrier, closest to the customer", "يترك الباقي ضعيفًا.", "Leaves the rest weak."),
  "c": o("تقوية الحاجز الأول فقط لأنه منبع الخطأ", "Only the first barrier, where the error starts", "يترك الباقي.", "Leaves the rest."),
  "d": o("البدء بالأسهل تنفيذًا لكسب الوقت", "Start with the easiest to save time", "السهولة ليست معيارًا.", "Ease is not the criterion.")}),
"B51": dict(r=("الاتساق مع الحقائق المعروفة فقط", "Consistency with known facts only"), o={
  "a": o("تكرار المشكلة بإدخال السبب", "Reproducing it by introducing the cause", "الأقوى.", "The strongest."),
  "b": o("تجربة مضبوطة بمجموعة مقارنة", "A controlled trial with a comparison group", "قوي.", "Strong."),
  "c": o("ارتباط في البيانات التاريخية", "Correlation in historical data", "أقوى من الاتساق فقط.", "Stronger than consistency alone.")}),
"B52": dict(o={
  "a": o("نعم، إذا كانت الكمية صغيرة", "Yes, if the quantity is small", "المتطلب القانوني لا يُتنازل عنه.", "A legal requirement cannot be waived."),
  "b": o("نعم، بموافقة المبيعات والجودة", "Yes, with sales and quality approval", "لا صلاحية لهما.", "They have no authority."),
  "d": o("نعم، مع إخطار العميل بعد الشحن", "Yes, telling the customer after shipping", "لا يجيزه.", "Does not allow it.")}),
"B53": dict(r=("بعد عدد محدد من الدفعات السليمة تحت الفحص المشدد", "After a set number of clean lots under tightened inspection"), o={
  "a": o("فور استلام خطة الإجراء التصحيحي", "As soon as the corrective plan arrives", "قبل الدليل.", "Before evidence."),
  "b": o("بعد زيارة تحقق ناجحة", "After a successful verification visit", "لقطة لا سجل.", "A snapshot, not a record."),
  "c": o("بعد أول دفعة سليمة", "Right after the first good lot", "غير كافٍ.", "Not enough.")}),
"B54": dict(r=("أغلب الإجراءات ضعيفة، والتكرار مرجح", "Mostly weak actions; recurrence is likely"), o={
  "a": o("ثقافة تعلم قوية في المنظمة", "A strong learning culture", "قراءة خاطئة.", "A misreading."),
  "b": o("تركيز جيد على تطوير العاملين", "A good focus on staff development", "قراءة خاطئة.", "A misreading."),
  "c": o("كفاءة لأن التدريب سريع ورخيص", "Efficiency, as training is quick and cheap", "رخيص لكنه ضعيف.", "Cheap but weak.")}),
"B55": dict(o={
  "a": o("اعتباره سببًا مؤكدًا وتغيير الأغطية", "Treat it as confirmed and change caps", "قبل الاختبار.", "Before testing."),
  "c": o("تغيير مورد الأغطية فورًا", "Change the cap supplier now", "قبل الاختبار.", "Before testing."),
  "d": o("إبلاغ المورد وانتظار رده", "Tell the supplier and wait for his reply", "يؤجل الاختبار.", "Delays the test.")}),
"B56": dict(r=("تصحيح فوري واحتواء", "Immediate correction and containment"), o={
  "b": o("إجراء وقائي في الخطوط الأخرى", "Preventive action on other lines", "لا يحمي العميل الآن.", "Not protection now."),
  "c": o("تحليل السبب الجذري بسرعة", "A fast root-cause analysis", "يأتي بعد الاحتواء.", "Comes after containment."),
  "d": o("إجراء تصحيحي دائم", "A permanent corrective action", "يأخذ وقتًا.", "It takes time.")}),
"B57": dict(r=("حتى لا يمتد لأشهر", "So it does not drag on for months"), o={
  "a": o("لأن نموذج التقرير يطلبه", "Because the report form asks for it", "ليس الغرض.", "Not the purpose."),
  "b": o("لتجهيز أدلة للتدقيق", "To prepare audit evidence", "ليس الغرض.", "Not the purpose."),
  "d": o("لأن الإدارة تقيس عدد المشروعات", "Because management counts projects", "ليس الغرض.", "Not the purpose.")}),
"B58": dict(r=("مسح الباركود مقابل بيان الشحن", "Barcode scan against the manifest"), o={
  "a": o("خطاب تأكيد للعميل قبل الشحن", "A confirmation letter before shipping", "لا يمنع التحميل الخاطئ.", "Does not stop wrong loading."),
  "b": o("تدريب السائقين على مراجعة العناوين", "Training drivers to check addresses", "ضعيف.", "Weak."),
  "c": o("فحص بصري لملصقات الكراتين", "A visual check of carton labels", "يعتمد على الانتباه.", "Relies on attention.")}),
"B59": dict(r=("قائد ثانٍ مستقل عن الفريق", "A second leader independent of the team"), o={
  "a": o("قائد الفريق نفسه", "The team leader himself", "ليس مستقلًا.", "Not independent."),
  "b": o("ممثل العميل", "A customer representative", "ليس دوره.", "Not his role."),
  "d": o("أعضاء الفريق مجتمعين", "The team members together", "ليسوا مستقلين.", "Not independent.")}),
"B60": dict(r=("إغلاق مبني على بيانات بعد الإجراء تثبت الفعالية", "Closure based on post-action data proving effectiveness"), o={
  "a": o("إغلاق عند انتهاء الموعد المحدد", "Closure when the due date arrives", "بلا دليل.", "No evidence."),
  "b": o("إغلاق بعد توقيع كل المسؤولين", "Closure once all owners sign", "توقيعات لا دليل.", "Signatures, not evidence."),
  "c": o("إغلاق بعد تنفيذ كل الإجراءات", "Closure once all actions are done", "التنفيذ لا يثبت الفعالية.", "Done is not effective.")}),
}

# Second pass: one wrong option gets a fuller, equally plausible wording where the key was still the longest.
LONGER = {
"L01": ("a", "المشغلون في مركز التوزيع 2 لا يراجعون الملصقات قبل الشحن، وهذا سبب الأخطاء الأخيرة كلها", "DC-2 operators do not check labels before shipping, which explains all the recent errors"),
"SCN": ("a", "إعادة تدريب الفني تدريبًا أعمق مع اختبار عملي وتوقيعه على تعليمات العمل المحدثة", "Retrain the fitter in depth with a practical test and a signed, updated work instruction"),
"L06": ("a", "تنفيذ الإجراءات التصحيحية الدائمة والتحقق من فعاليتها بالبيانات بعد التنفيذ", "Implementing permanent corrective actions and validating them with post-change data"),
"L09": ("a", "تغيير المورد فورًا، لأن رد كهذا يدل على أن نظام الجودة لديه لا يعمل", "Switch supplier at once, since a reply like this shows his quality system does not work"),
"B04": ("c", "ارتباط إحصائي قوي بين وجود السبب وظهور المشكلة في البيانات التاريخية", "A strong statistical link between the cause and the problem in historical data"),
"B06": ("a", "تصويت الفريق لاختيار أهم ثلاثة أسباب ثم وضع إجراء لكل منها", "A team vote to pick the top three causes, then an action for each"),
"B08": ("c", "بقرار مدير القسم حسب تقديره لخطورة المشكلة وتأثيرها على العمل", "At the department manager's discretion, judging severity and business impact"),
"B09": ("b", "توسيع فريق الإجراءات التصحيحية وتوزيع الطلبات على أعضائه حسب القسم", "Grow the CAPA team and split the requests among its members by department"),
"B12": ("c", "قائمة الإجراءات المنفذة وتوقيع المدير المسؤول وتاريخ الإغلاق", "The list of actions done, the owner's signature and the closure date"),
"B13": ("c", "جودة خطوط التعبئة في المصنع خلال الربع الحالي", "Quality of the plant's filling lines this quarter"),
"B15": ("d", "لا مشكلة لأنه الخبير الأول في المنظمة ويعرف أدوات التحليل أكثر من غيره", "No problem; he is the top expert and knows the analysis tools better than anyone"),
"B20": ("b", "فحص يدوي إضافي لعزم كل منتج بعد التغيير مع تسجيل النتائج في نموذج", "Extra manual torque checks on each part after a change, logged on a form"),
"B23": ("c", "يحدد بسرعة الشخص المسؤول عن الخطأ حتى تُتخذ الإجراءات المناسبة معه", "It quickly names who made the error so the right action is taken with them"),
"B24": ("c", "زيادة حجم العينة الأولى إلى الضعف مع فحص الملصقات والتواريخ عليها", "Double the first sample and check labels and dates on it"),
"B25": ("b", "مدير الإنتاج، لأنه يعرف أثر التأخير على العميل وتكلفة الخردة", "The production manager, who knows the delay impact and scrap cost"),
"B26": ("b", "قرار تجاري سليم لتجنب غرامة التأخير، بشرط أن يُبلغ العميل إذا اشتكى", "A sound commercial call to avoid a late penalty, provided the customer is told if they complain"),
"B28": ("c", "إصلاح المنتج بحيث يصبح صالحًا للاستخدام وإن لم يطابق المواصفة", "Repairing product so it is usable even if not to spec"),
"B30": ("a", "مقبول، لأن المسؤولية انتقلت إلى المورد بمجرد إرسال الطلب إليه", "Fine, since responsibility passed to the supplier once the request was sent"),
"B32": ("a", "قبول خطابه وتقرير التحليل المرفق إذا كان موقعًا من مدير الجودة لديه", "Accept his letter and analysis if signed by his quality manager"),
"B34": ("b", "خطاب تحذير رسمي في ملفه مع مهلة محددة لتقديم خطة تحسين", "A formal warning on file with a deadline for an improvement plan"),
"B36": ("b", "كافية إذا حُدثت أسبوعيًا وعُرضت على الإدارة في كل اجتماع", "Enough if updated weekly and shown to management at each meeting"),
"B39": ("a", "تحديد السبب الجذري أولًا حتى لا يكون الاحتواء في المكان الخطأ", "Root cause first, so containment does not go to the wrong place"),
"B41": ("b", "لتقدير التكلفة الإجمالية للمشكلة خلال السنة", "To estimate the total cost of the problem over the year"),
"B45": ("c", "القرار وتوقيع المشرف المسؤول عن الوردية التي اكتشفته", "The decision and the signature of the shift supervisor who found it"),
"B47": ("c", "متوسط زمن الإغلاق لكل قسم ونسبة الحالات المتأخرة", "Average closure time by department and the share overdue"),
"B48": ("b", "شهران بعد التنفيذ، أي دورة واحدة كاملة للمشكلة", "Two months after implementation, one full cycle"),
"B49": ("d", "اختيار الإجراءات الدائمة والتحقق منها قبل التنفيذ", "Choosing permanent actions and verifying them before rollout"),
"B50": ("a", "تقوية الحاجز الأخير أولًا لأنه الأقرب للعميل والأسرع أثرًا", "Strengthen the last barrier first, as it is closest to the customer and acts fastest"),
"B53": ("b", "بعد زيارة تحقق ناجحة لموقعه وقبول خطة الإجراء التصحيحي", "After a successful site visit and acceptance of his corrective plan"),
"B55": ("d", "إبلاغ مورد الأغطية وانتظار رده قبل أي اختبار", "Tell the cap supplier and wait for a reply before testing"),
"B59": ("d", "أعضاء الفريق مجتمعين في اجتماع إغلاق", "The team members together at a closing meeting"),
"B60": ("c", "إغلاق بعد تنفيذ كل الإجراءات المخطط لها في موعدها", "Closure once every planned action is done on time"),
"B35": ("c", "إعادة فتح الحالات الأربع المتكررة فقط، وتكليف نفس الفرق بتحليل أعمق لكل منها", "Reopen only the four recurring cases and have the same teams analyse each in more depth"),
"B21": ("c", "يلزم سببان على الأقل من أي نوع حتى يقع الحدث", "At least two causes of any kind are needed for the event"),
}
for _sfx, (_id, _ar, _en) in LONGER.items():
    _spec = FIX[_sfx]["o"]; _a, _e, _war, _wen = _spec[_id]; _spec[_id] = (_ar, _en, _war, _wen)

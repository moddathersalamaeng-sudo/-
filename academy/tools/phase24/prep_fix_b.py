"""Phase 24: stronger wrong options for the CMQ/OE preparation bank (B31–B60)."""
FIX = {
"B31": dict(r=("أطر متراكمة بلا تكامل تضاعف الجهد وتشتت التركيز", "Stacked frameworks without integration, doubling effort and splitting focus"), o={
  "a": ("نضج مؤسسي عالٍ يعكس التزام الإدارة بالجودة", "High maturity reflecting management's commitment to quality", "تعدد الشهادات ليس نضجًا إن عملت منفصلة.", "Many certificates are not maturity when they run apart."),
  "b": ("ميزة تنافسية تزيد ثقة العملاء والجهات الرقابية", "A competitive edge that builds customer and regulator trust", "قد تفيد السمعة، لكن التشتت الداخلي يبقى.", "It may help reputation, but internal fragmentation remains."),
  "c": ("هيكل مناسب لأن كل إطار يحتاج فريقًا متخصصًا", "A sound set-up, since each framework needs its own team", "الفرق المنفصلة تكرر العمل وتتعارض أهدافها.", "Separate teams duplicate work and pull in different directions.")}),
"B32": dict(r=("بعد بناء أساس منضبط ومستقر، مع نية دمج النتائج", "After a stable, disciplined base exists, with intent to integrate the results"), o={
  "a": ("عند الرغبة في التقدم لجائزة تميز فقط", "Only when aiming for an excellence award", "النموذج أداة تحسين لا للجوائز فقط.", "The model is an improvement tool, not only for awards."),
  "b": ("فورًا ومن البداية قبل أي نظام إدارة", "Straight away, before any management system", "النموذج يفترض انضباطًا أساسيًا موجودًا.", "The model assumes basic discipline already exists."),
  "d": ("بعد الحصول على ثلاث شهادات ISO على الأقل", "After holding at least three ISO certificates", "عدد الشهادات ليس الشرط بل نضج الأساس.", "The number of certificates is not the test; the base's maturity is.")}),
"B33": dict(r=("عمليات منضبطة لكن الاستراتيجية لم تُترجم للأقسام", "Disciplined processes, but strategy not cascaded to departments"), o={
  "a": ("ضعف الانضباط التشغيلي في الأقسام السريرية", "Weak operational discipline in the clinical departments", "التقييم أظهر انضباطًا جيدًا في العمليات.", "The assessment showed good process discipline."),
  "b": ("عمليات غير موثقة تعتمد على اجتهاد الأفراد", "Undocumented processes that depend on individuals", "عكس ما أظهره التقييم.", "The opposite of what the assessment found."),
  "d": ("أداء متميز في كل المعايير دون فجوات", "Excellent results on every criterion with no gaps", "التقييم كشف فجوة في نشر الاستراتيجية.", "It revealed a gap in deploying strategy.")}),
"B34": dict(o={
  "a": ("في تقرير مستقل يُرفع للإدارة العليا للاطلاع", "In a separate report sent to top management for information", "تقرير للاطلاع لا يغير الأداء.", "A report for information changes nothing."),
  "c": ("في نظام موازٍ جديد بفريق متفرغ للتميز", "In a new parallel system with a dedicated excellence team", "يخلق ازدواجية مع النظام القائم.", "It duplicates the existing system."),
  "d": ("في خطة تحسين خاصة بقسم الجودة وحده", "In an improvement plan for the quality department alone", "نتائج التقييم تخص المنظمة كلها.", "The results concern the whole organisation.")}),
"B35": dict(o={
  "a": ("تدريب الموظفين على الاعتذار وتهدئة العملاء", "Training staff to apologise and calm customers", "يعالج العرض ويترك السبب في النظام.", "It treats the symptom and leaves the cause in the system."),
  "c": ("برنامج تدريب مكثف لكل موظفي خدمة العملاء", "Intensive training for all customer-service staff", "التدريب لا يصلح نظامًا لا يعرض الحالة.", "Training cannot fix a system that hides order status."),
  "d": ("جزاءات على الموظفين المتكرر ورود شكاوى عنهم", "Penalties for staff named in repeated complaints", "يعاقب الناس على خلل النظام.", "It punishes people for a system fault.")}),
"B36": dict(r=("رد الفعل، التعلم، السلوك، النتائج", "Reaction, learning, behaviour, results"), o={
  "b": ("الحضور، الرضا، الاختبار، الشهادة", "Attendance, satisfaction, test, certificate", "ليست مستويات كيركباتريك.", "These are not Kirkpatrick's levels."),
  "c": ("الساعات، التكلفة، عدد المتدربين، العائد", "Hours, cost, trainee count, return", "مؤشرات إدارية لا مستويات تقييم.", "Administrative measures, not evaluation levels."),
  "d": ("التخطيط، التصميم، التنفيذ، التقويم", "Planning, design, delivery, evaluation", "مراحل دورة التدريب لا مستويات التقييم.", "Training-cycle stages, not evaluation levels.")}),
"B37": dict(o={
  "b": ("زيادة ساعات التدريب السنوية لكل موظف", "More annual training hours per employee", "الساعات جهد لا أثر.", "Hours are effort, not effect."),
  "c": ("استبيانات رضا أكثر تفصيلًا بعد كل دورة", "More detailed satisfaction surveys after each course", "يبقى عند المستوى الأول.", "It stays at level one."),
  "d": ("اختبار معرفة بعد كل دورة لقياس التعلم", "A knowledge test after each course to measure learning", "خطوة جيدة لكنها لا تقيس التطبيق والأثر.", "A good step, but it misses use on the job and impact.")}),
"B38": dict(o={
  "a": ("نسبة حضور الدورة واستكمال وحداتها", "Course attendance and module completion", "لا يقيس السلوك.", "It does not measure behaviour."),
  "c": ("اختبار تحليل حالة فور انتهاء التدريب", "A case-analysis test right after training", "يقيس التعلم لا التطبيق في العمل.", "It measures learning, not use at work."),
  "d": ("استبيان رضا عن المدرب والمحتوى", "A satisfaction survey on trainer and content", "مستوى رد الفعل فقط.", "Reaction level only.")}),
"B39": dict(r=("تحويل الدروس إلى معرفة مشتركة تُستخدم في القرارات", "Turning lessons into shared knowledge used in decisions"), o={
  "a": ("مكتبة مراجع إلكترونية متاحة لكل الموظفين", "An e-library of references open to all staff", "مستودع معرفة لا تعلم مؤسسي بذاته.", "A store of knowledge, not organisational learning in itself."),
  "b": ("أرشفة تقارير المشاريع المنتهية بشكل منظم", "Archiving finished project reports in order", "الأرشفة دون استخدام لا تغير شيئًا.", "Archiving without reuse changes nothing."),
  "d": ("خطة تدريب سنوية لكل الموظفين", "An annual training plan for all staff", "تعلم فردي لا مؤسسي.", "Individual learning, not organisational.")}),
"B40": dict(o={
  "b": ("في الحملات الإعلانية ورسائل التسويق", "In advertising campaigns and marketing messages", "استخدام محدود يغفل التصميم.", "A narrow use that skips design."),
  "c": ("في تقرير سنوي لرضا العملاء", "In an annual customer satisfaction report", "رصد لا يغير المنتج أو العملية.", "Reporting that changes neither product nor process."),
  "d": ("في معالجة الشكاوى فقط بعد حدوثها", "Only in handling complaints after they happen", "رد فعل متأخر.", "A late reaction.")}),
"B41": dict(r=("مقاومة وإخفاء للمشكلات بدل التعاون", "Resistance and hidden problems instead of cooperation"), o={
  "a": ("انضباط أعلى في الإنتاج وأخطاء أقل", "Tighter production discipline and fewer errors", "الخوف يخفي الأخطاء ولا يقللها.", "Fear hides errors rather than reducing them."),
  "b": ("احترام أكبر لدور الجودة في المنظمة", "More respect for quality's role", "يولد العداء غالبًا لا الاحترام.", "It usually breeds hostility, not respect."),
  "d": ("وضوح أكبر لمسؤولية الإنتاج عن الجودة", "Clearer production ownership of quality", "الرقابة الخارجية تضعف الملكية الذاتية.", "Outside policing weakens self-ownership.")}),
"B42": dict(r=("يُترجم إلى أهداف ومبادرات ومؤشرات عبر الحوار", "It is translated into objectives, initiatives and measures through dialogue"), o={
  "a": ("يُعلّق في مكاتب الأقسام للتذكير الدائم", "It is posted in department offices as a reminder", "التذكير لا يحدد مساهمة القسم.", "A reminder does not define the department's part."),
  "c": ("يُنسخ كما هو هدفًا لكل قسم", "It is copied unchanged as each department's goal", "لا يناسب دور كل قسم.", "It ignores each department's role."),
  "d": ("يتابعه مكتب الاستراتيجية وحده دون الأقسام", "Only the strategy office tracks it, not departments", "الأقسام هي من ينفذ.", "Departments do the work.")}),
"B43": dict(o={
  "b": ("ما الميزانية المتاحة للسنوات الخمس القادمة؟", "What budget is available for the next five years?", "سؤال موارد لا اختيار استراتيجي.", "A resource question, not a strategic choice."),
  "c": ("من المسؤول عن تنفيذ كل هدف استراتيجي؟", "Who is responsible for each strategic objective?", "سؤال تنفيذ يأتي بعد الاختيار.", "An execution question that comes after the choice."),
  "d": ("كم موظفًا نحتاج لتحقيق النمو؟", "How many staff do we need to grow?", "سؤال تخطيط موارد.", "A resource-planning question.")}),
"B44": dict(r=("توجيه خبرته في دور محدد واستخدام أساليب تضمن مشاركة الجميع", "Channel their expertise into a role and use methods that let everyone contribute"), o={
  "a": ("ترك القرار له لأنه الأكثر خبرة في الفريق", "Letting them decide, as the most expert member", "يخسر الفريق آراء الآخرين.", "The team loses everyone else's views."),
  "b": ("تجاهل مداخلاته حتى يتوقف عن السيطرة", "Ignoring their comments until they stop dominating", "يهدر خبرة مفيدة ويخلق توترًا.", "It wastes useful expertise and creates tension."),
  "d": ("استبعاده من الفريق للحفاظ على التوازن", "Removing them from the team to keep balance", "يفقد الفريق خبرة مهمة.", "The team loses important expertise.")}),
"B45": dict(o={
  "a": ("موافقة مدير المعمل على موعد التشغيل", "The lab manager's sign-off on the go-live date", "الموافقة لا تثبت جاهزية النظام.", "Sign-off does not prove the system is ready."),
  "b": ("انقضاء المدة المخططة في الجدول الزمني", "The planned time in the schedule has passed", "الوقت لا يثبت الجاهزية.", "Elapsed time proves nothing about readiness."),
  "d": ("صرف الميزانية المخصصة للمرحلة بالكامل", "The phase budget has been fully spent", "الإنفاق ليس معيار جودة.", "Spending is not a quality criterion.")}),
"B46": dict(r=("عدد الأيام من طلب الوظيفة حتى مباشرة الموظف", "Days from vacancy request to start date"), o={
  "a": ("نسبة اجتياز الموظفين الجدد لفترة التجربة", "Share of new hires passing probation", "مؤشر فاعلية (جودة التوظيف) لا كفاءة.", "An effectiveness measure (quality of hire), not efficiency."),
  "b": ("رضا المديرين عن الموظفين المعينين", "Managers' satisfaction with new hires", "مؤشر فاعلية.", "An effectiveness measure."),
  "c": ("عدد المتقدمين لكل وظيفة شاغرة", "Applicants per vacancy", "مؤشر جاذبية لا كفاءة العملية.", "An attraction measure, not process efficiency.")}),
"B47": dict(r=("الغرض: متطلب عميل، أو تحسين شامل، أو جائزة", "The purpose: a customer requirement, broad improvement or an award"), o={
  "a": ("ما يطبقه المنافسون الرئيسيون في القطاع", "What the main competitors in the sector use", "ما يناسبهم قد لا يناسب غرضنا.", "What suits them may not suit our purpose."),
  "c": ("الإطار الأحدث والأكثر انتشارًا حاليًا", "The newest, most popular framework right now", "الانتشار ليس معيارًا.", "Popularity is not a criterion."),
  "d": ("الإطار الأقل تكلفة في التطبيق والإشهاد", "The cheapest framework to implement and certify", "التكلفة عامل، لا المعيار الأساسي.", "Cost is a factor, not the main criterion.")}),
"B48": dict(r=("كثير من المشكلات سببها الأدوات والإجراءات والحوافز", "Many problems come from tools, procedures and incentives"), o={
  "a": ("لأن الموظفين لا يحبون الدورات التدريبية", "Because staff dislike training courses", "ليس هذا السبب المهني.", "Not the professional reason."),
  "b": ("لأن التدريب مكلف دائمًا مقارنة بالبدائل", "Because training always costs more than alternatives", "ليس دائمًا؛ والمشكلة في ملاءمته للسبب.", "Not always; the point is whether it fits the cause."),
  "d": ("لأن أثر التدريب لا يمكن قياسه", "Because training's effect cannot be measured", "يمكن قياسه بمستويات كيركباتريك.", "It can be measured with Kirkpatrick's levels.")}),
"B49": dict(o={
  "a": ("تأجيله لنهاية الخطة بعد إتقان الباقي", "Leaving it to the end after mastering the rest", "يترك أكبر خطر حتى آخر لحظة.", "It leaves the biggest risk to the last moment."),
  "b": ("التركيز على نقاط القوة لضمان درجاتها", "Focusing on strengths to secure their marks", "مجال كبير الوزن وضعيف يكلف درجات كثيرة.", "A heavy, weak area costs many marks."),
  "d": ("توزيع الوقت بالتساوي على كل المجالات", "Splitting time equally across all areas", "يتجاهل الوزن والضعف.", "It ignores weight and weakness.")}),
"B50": dict(o={
  "a": ("زمن دورة معالجة الطلب", "Order-processing cycle time", "منظور العمليات الداخلية.", "Internal process perspective."),
  "c": ("نمو الإيرادات السنوي", "Annual revenue growth", "المنظور المالي.", "Financial perspective."),
  "d": ("نسبة رضا العملاء", "Customer satisfaction rate", "منظور العملاء.", "Customer perspective.")}),
"B51": dict(r=("اختيار الشركاء ومشاركة المتطلبات وتطوير القدرات والمخاطر المشتركة", "Choosing partners, sharing requirements, building capability, shared risk"), o={
  "a": ("فحص الاستلام لكل الشحنات الواردة", "Receiving inspection of every incoming shipment", "عنصر رقابي واحد لا الإدارة كلها.", "One control, not the whole of supply-chain quality."),
  "b": ("عقود محكمة بجزاءات على التأخير والعيوب", "Tight contracts with penalties for delay and defects", "العقود جزء، والتطوير المشترك غائب.", "Contracts are a part; joint development is missing."),
  "d": ("خفض الأسعار سنويًا عبر المناقصات", "Annual price cuts through tenders", "تركيز على السعر يضر الجودة غالبًا.", "A price focus often hurts quality.")}),
"B52": dict(o={
  "b": ("خفض الأسعار لمنافسة البديل الرقمي مباشرة", "Cutting prices to fight the digital rival head-on", "حرب أسعار مع منافس أرخص هيكليًا.", "A price war with a structurally cheaper rival."),
  "c": ("الانسحاب من الشريحة المهددة والتركيز على غيرها", "Leaving the threatened segment for others", "يهدر قوة حقيقية دون داعٍ.", "It wastes a real strength for no reason."),
  "d": ("بناء منصة رقمية منافسة بنفس السعر", "Building a rival digital platform at the same price", "ينافس في ملعب الآخر ويهمل القوة.", "It fights on the rival's ground and ignores the strength.")}),
"B53": dict(o={
  "a": ("الخلاف حول من يحصل على الموارد الأكبر", "Conflict over who gets the most resources", "صراع مصالح يضعف التعاون.", "A contest of interests that weakens cooperation."),
  "b": ("الخلاف الذي يُتجاهل حتى يهدأ وحده", "Conflict left alone until it calms down", "التجاهل يراكم التوتر.", "Ignoring it builds tension."),
  "d": ("الخلاف حول أسلوب أعضاء الفريق الشخصي", "Conflict about members' personal style", "خلاف شخصي يضر الفريق.", "Personal conflict harms the team.")}),
"B54": dict(r=("قائمة المخاطر مع تقييمها ومعالجتها والمسؤولين عنها", "A list of risks with rating, treatment and owners"), o={
  "a": ("الجدول الزمني للمشروع ومعالمه الرئيسية", "The project schedule and milestones", "ليس سجل مخاطر.", "Not a risk register."),
  "c": ("سجل المشكلات التي وقعت أثناء المشروع", "A log of problems that occurred during the project", "سجل المشكلات للأحداث الواقعة لا المحتملة.", "An issue log covers what happened, not what might."),
  "d": ("ميزانية الطوارئ المخصصة للمشروع", "The project's contingency budget", "أداة استجابة لا السجل نفسه.", "A response tool, not the register itself.")}),
"B55": dict(r=("قد تبدو الأقسام جيدة بينما النتيجة للعميل ضعيفة", "Departments can look fine while the customer outcome is poor"), o={
  "a": ("لأن العميل هو من يدفع الرواتب في النهاية", "Because in the end the customer pays the salaries", "شعار لا سبب قياسي.", "A slogan, not a measurement reason."),
  "b": ("للمقارنة مع المنافسين في السوق فقط", "Only to compare with competitors", "المقارنة فائدة جانبية.", "Comparison is a side benefit."),
  "d": ("لأن مؤشرات الأقسام غير موثوقة دائمًا", "Because department measures are always unreliable", "قد تكون دقيقة لكنها جزئية.", "They may be accurate but partial.")}),
"B56": dict(o={
  "a": ("التقدم للجائزة لأن متطلباتها تدفع لبناء النظام", "Applying for the award, since its demands drive system-building", "الجائزة تقيّم نضجًا قائمًا ولا تبنيه.", "The award assesses existing maturity; it does not build it."),
  "c": ("التقدم الآن واستخدام الملاحظات خطة تحسين", "Applying now and using the feedback as an improvement plan", "مكلف ومحبط بلا أساس.", "Costly and discouraging without a base."),
  "d": ("التعاقد مع مستشار جوائز لإعداد ملف المشاركة", "Hiring an award consultant to prepare the submission", "ملف جيد لا يخفي غياب الانضباط.", "A good file cannot hide missing discipline.")}),
"B57": dict(r=("توثيقه ونشره وتحديث الإجراءات والتدريب واستخدامه في التخطيط", "Record it, share it, update procedures and training, and use it in planning"), o={
  "b": ("حفظ تقرير الحادث في سجل الحوادث الرسمي", "Filing the incident report in the official log", "التوثيق وحده لا يغير الممارسة.", "Recording alone does not change practice."),
  "c": ("مناقشته مرة في اجتماع السلامة الشهري", "Discussing it once at the monthly safety meeting", "نقاش واحد دون تغيير إجراءات.", "One discussion with no procedure change."),
  "d": ("إرسال تقرير الحادث بالبريد لكل المديرين", "Emailing the incident report to all managers", "إبلاغ دون تحويل إلى تغيير.", "Informing without turning it into change.")}),
"B58": dict(r=("نتائج سريعة مرئية تبني الثقة في التغيير", "Quick visible results that build confidence in the change"), o={
  "a": ("المرحلة الأولى في خطة التغيير الرسمية", "The first stage of the formal change plan", "المكاسب السريعة نتائج لا مرحلة تخطيط.", "Early wins are results, not a planning stage."),
  "c": ("مكافآت مالية لأول من يطبق التغيير", "Cash rewards for the first adopters", "الحوافز أداة أخرى.", "Incentives are a different tool."),
  "d": ("الإنجازات المعلنة عند إغلاق مشروع التغيير", "Achievements announced when the change project closes", "تأتي متأخرة جدًا لتبني الزخم.", "Too late to build momentum.")}),
"B59": dict(r=("يكشف فجوات الفهم ويثبت التعلم", "It reveals gaps in understanding and fixes learning"), o={
  "b": ("لأنه يختصر وقت المذاكرة المطلوب", "Because it cuts the study time needed", "قد يأخذ وقتًا، وفائدته في كشف الفجوات.", "It can take time; its value is exposing gaps."),
  "c": ("لأنه يغني عن حل امتحانات تجريبية", "Because it replaces mock exams", "يكمل التدريب ولا يغني عنه.", "It complements practice, not replaces it."),
  "d": ("لأنه يساعد على حفظ التعريفات حرفيًا", "Because it helps memorise definitions word for word", "الشرح يبني فهمًا لا حفظًا حرفيًا.", "Explaining builds understanding, not rote recall.")}),
"B60": dict(o={
  "a": ("مستشار خارجي متخصص في إدارة العمليات", "An outside process-management consultant", "قد يساعد، لكن الدور الأساسي لقائد الجودة.", "May help, but the main role sits with the quality leader."),
  "c": ("المدقق الخارجي أثناء زيارة الإشهاد", "The external auditor during the certification visit", "المدقق يقيّم ولا يدرب.", "The auditor assesses; they do not train."),
  "d": ("مدير الموارد البشرية ضمن خطة التدريب", "The HR manager within the training plan", "يدعم التنظيم لا المحتوى الفني.", "Supports logistics, not the technical content.")}),
}

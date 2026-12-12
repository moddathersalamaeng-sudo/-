"""Phase 24: stronger wrong options for the CMQ/OE preparation bank (L01–L10, B01–B30).
Each entry replaces the named options' text and reason; R shortens the right option where it gave itself away by length."""
FIX = {
"L01": dict(o={
  "a": ("توجيهي: يحدد القائد الخطة وخطواتها ويتابع التنفيذ عن قرب", "Directive: the leader sets the plan and its steps and follows up closely", "التوجيه يناسب فريقًا قليل الخبرة، وهذا فريق خبير يريد ملكية الخطة.", "Directing suits an inexperienced team; this team is expert and wants ownership."),
  "c": ("إقناعي: يضع القائد الخطة ثم يشرح للفريق أسبابها ليقبلوها", "Selling: the leader writes the plan, then explains it so the team accepts it", "الإقناع يبقي القرار عند القائد، فلا يحقق رغبة الفريق في الملكية.", "Selling keeps the decision with the leader, so the team still does not own it."),
  "d": ("تعيين قائد جديد للفريق بخبرة أكبر في التخطيط", "Appointing a new team lead with more planning experience", "لا توجد مشكلة قيادة تستدعي التغيير؛ الفريق قادر وراغب.", "There is no leadership problem to fix; the team is able and willing.")}),
"L02": dict(o={
  "a": ("اعتماد أسرع للخطة من مجلس الإدارة دون جولات مراجعة", "Faster board approval of the plan with no review rounds", "الحوار يضيف جولات نقاش، لا يختصر الاعتماد.", "Catchball adds rounds of discussion; it does not shortcut approval."),
  "b": ("مؤشرات أداء إضافية في كل مستوى إداري لمتابعة أدق", "Extra KPIs at every management level for closer tracking", "زيادة المؤشرات ليست جوهر الحوار، بل الاتفاق على المساهمة.", "More KPIs are not the point; agreeing each level's contribution is."),
  "d": ("بديل عن الخطة السنوية بمراجعات شهرية مرنة", "A replacement for the annual plan with flexible monthly reviews", "الحوار جزء من نشر الخطة لا بديل عنها.", "Catchball is part of deploying the plan, not a replacement for it.")}),
"L03": dict(r=("مؤشرات الولاء: الاحتفاظ وتكرار الشراء وحصة الإنفاق", "Loyalty measures: retention, repeat purchase and share of spend"), o={
  "a": ("عدد الاستبيانات المرسلة ونسبة الاستجابة لها كل ربع", "Surveys sent each quarter and their response rate", "يقيس نشاط القياس لا نية العميل في البقاء.", "It measures survey activity, not whether customers will stay."),
  "b": ("متوسط درجة الرضا العام في الاستبيان السنوي", "The average overall score in the annual satisfaction survey", "الرضا وحده لا يتنبأ بالبقاء؛ عملاء راضون يغادرون.", "Satisfaction alone does not predict staying; satisfied customers still leave."),
  "c": ("انخفاض عدد الشكاوى المسجلة مقارنة بالعام الماضي", "Fewer complaints logged than last year", "قلة الشكاوى قد تعني يأس العملاء من الشكوى.", "Fewer complaints may mean customers gave up complaining.")}),
"L04": dict(o={
  "a": ("رد الفعل: تقييم المتدربين للدورة في نهايتها", "Reaction: trainees rating the course at the end", "يقيس الرضا لا التطبيق.", "It measures satisfaction, not use on the job."),
  "b": ("التعلم: اختبار المعرفة والمهارة عند نهاية الدورة", "Learning: a knowledge and skill test at the end of the course", "يقيس ما تعلموه لا ما يطبقونه.", "It measures what was learned, not what is applied."),
  "d": ("النتائج: أثر التدريب على مؤشرات المنظمة", "Results: training's effect on organisational measures", "النتائج تأتي بعد السلوك وتقيس أثره لا التطبيق نفسه.", "Results follow behaviour and measure its effect, not the use itself.")}),
"L05": dict(r=("غياب التركيز على أهداف قليلة حاسمة مرتبطة بالتحليل", "No focus on a few breakthrough objectives tied to the analysis"), o={
  "a": ("الأهداف قليلة ويجب إضافة أهداف لكل قسم", "Too few objectives; each department needs its own added", "25 هدفًا كثيرة أصلًا، والمشكلة في التركيز.", "25 is already many; focus is the problem."),
  "b": ("غياب مؤشرات أداء مالية لكل هدف من الأهداف", "Missing financial KPIs for each of the objectives", "المؤشرات مهمة لكن المديرين لا يعرفون أي الأهداف أهم.", "KPIs matter, but managers cannot tell which objectives matter most."),
  "c": ("الخطة لم تُعتمد رسميًا من مجلس الإدارة بعد", "The board has not formally approved the plan yet", "الاعتماد لا يحل غياب الأولويات.", "Approval does not fix the lack of priorities.")}),
"L06": dict(o={
  "a": ("الأداء: حين يعمل الفريق بكفاءة وانسجام", "Performing: when the team works efficiently together", "في الأداء تكون الأدوار قد استقرت.", "By performing, roles are already settled."),
  "b": ("الإنهاء: حين يقترب المشروع من نهايته", "Adjourning: as the project draws to a close", "الإنهاء مرحلة تسليم وتفكك لا خلاف على الأدوار.", "Adjourning is hand-over and break-up, not role disputes."),
  "d": ("التكوين: حين يتعرف الأعضاء على بعضهم", "Forming: as members get to know one another", "في التكوين يسود التحفظ لا الخلاف.", "Forming is polite and cautious, not argumentative.")}),
"L07": dict(o={
  "b": ("إضافة موارد للفريق لتنفيذ المتطلبات الجديدة", "Adding resources so the team can deliver the new requirements", "الموارد لا توقف تدفق المتطلبات غير المضبوط.", "Resources do not stop the uncontrolled flow of requirements."),
  "c": ("اجتماعات تنسيق أسبوعية مع كل الأقسام المعنية", "Weekly coordination meetings with every department involved", "الاجتماعات بلا آلية اعتماد للتغيير لا تضبط النطاق.", "Meetings without a change-approval step do not control scope."),
  "d": ("رفع ميزانية المشروع لاستيعاب الإضافات", "Raising the project budget to absorb the additions", "يموّل المشكلة ولا يعالجها.", "It funds the problem instead of fixing it.")}),
"L08": dict(r=("لا أحد يملك العملية كاملة أو يقيسها من منظور العميل", "No one owns the end-to-end process or measures it as the customer sees it"), o={
  "a": ("طبيعة هذا العميل الذي يطلب أكثر من المتفق عليه", "This customer asking for more than was agreed", "إلقاء اللوم على العميل يتجاهل الفجوة بين الأقسام.", "Blaming the customer ignores the gaps between departments."),
  "b": ("مؤشرات الأقسام سهلة ويجب رفع مستهدفاتها", "Department targets are too easy and should be raised", "رفع المستهدفات لا يربط الأقسام ببعضها.", "Higher targets do not link the departments together."),
  "c": ("ضعف التواصل بين خدمة العملاء والمبيعات فقط", "Poor communication between customer service and sales only", "جزء محتمل، لكن التأخير في التسليم بين كل المراحل.", "Possibly part of it, but the delay sits in hand-offs across all stages.")}),
"L09": dict(r=("المواصفة متطلبات أساسية قابلة للإشهاد، والنموذج إطار أوسع للتقييم والنضج", "The standard sets certifiable basic requirements; the model is a broader framework for assessment and maturity"), o={
  "a": ("النموذج أسهل تطبيقًا لأنه لا يتطلب توثيقًا", "The model is easier because it needs no documentation", "النموذج يتطلب أدلة ونضجًا أعلى عادةً.", "The model usually needs more evidence and maturity."),
  "b": ("المواصفة للخدمات والنموذج للصناعة فقط", "The standard is for services and the model for industry only", "كلاهما يطبق في كل القطاعات.", "Both apply in every sector."),
  "d": ("النموذج يُطبق بديلًا عن المواصفة ويُلغي الحاجة إليها", "The model replaces the standard and removes the need for it", "يكمل أحدهما الآخر ولا يلغيه.", "They complement each other; one does not cancel the other.")}),
"L10": dict(r=("تحليل الاحتياج: هل السبب نقص مهارة أم خلل في النظام؟", "Needs analysis: a skill gap, or a cause in the system?"), o={
  "a": ("تنظيم دورة خدمة عملاء لكل الموظفين هذا الشهر", "Running a customer-service course for all staff this month", "يقفز إلى الحل قبل معرفة السبب.", "It jumps to a solution before knowing the cause."),
  "b": ("شراء دورة إلكترونية جاهزة في التعامل مع الشكاوى", "Buying a ready-made e-course on handling complaints", "اختيار الوسيلة يأتي بعد تحديد الاحتياج.", "Choosing a delivery method comes after the need is defined."),
  "c": ("رفض الطلب لأن الشكاوى مسؤولية قسم الجودة", "Turning the request down because complaints belong to quality", "الرفض دون تحليل يترك المشكلة قائمة.", "Refusing without analysis leaves the problem in place.")}),
"B01": dict(r=("بربطها بنتائج العمل: العملاء والتكلفة والمخاطر", "By linking it to business results: customers, cost and risk"), o={
  "a": ("تقارير شهرية مفصلة بكل مؤشرات الجودة الفنية", "Detailed monthly reports with every technical quality metric", "التفاصيل الفنية لا تخاطب أولويات الإدارة العليا.", "Technical detail does not speak to top management's priorities."),
  "c": ("التأكيد على متطلبات المواصفة وخطر فقدان الشهادة", "Stressing the standard's requirements and the risk of losing the certificate", "الامتثال وحده دافع ضيق ولا يربط الجودة بالأعمال.", "Compliance alone is a narrow lever and does not tie quality to the business."),
  "d": ("رفع الشكاوى المتكررة من ضعف دعم الأقسام للجودة", "Escalating repeated complaints about weak departmental support", "الشكوى لا تبني قضية أعمال.", "Complaining does not build a business case.")}),
"B02": dict(o={
  "a": ("تشاركي: جمع آراء كل الأطراف قبل أي قرار", "Participative: gathering every view before any decision", "الأزمة تحتاج قرارًا سريعًا، والمشاركة الواسعة تؤخره.", "A crisis needs fast decisions; wide consultation delays them."),
  "b": ("تفويضي: ترك القرار لمدير الإنتاج المختص", "Delegating: leaving the decision to the production manager", "أزمة سلامة المنتج تحتاج قيادة واضحة من الأعلى.", "A product-safety crisis needs clear leadership from the top."),
  "d": ("تدريبي: استغلال الأزمة لتطوير مهارات الفريق", "Coaching: using the crisis to develop the team's skills", "التطوير مهم بعد احتواء الأزمة لا أثناءها.", "Development matters after containment, not during it.")}),
"B03": dict(o={
  "a": ("رؤية أوضح وحملة تواصل جديدة عن التغيير", "A clearer vision and a new communication campaign", "الرؤية كانت ناجحة؛ المشكلة أن الأنظمة لم تتغير.", "The vision worked; the systems were never changed."),
  "b": ("تدريب إضافي للموظفين على الطريقة الجديدة", "Extra training for staff on the new method", "الموظفون يعرفون الطريقة لكن الحوافز تكافئ القديمة.", "Staff know the method; the incentives reward the old one."),
  "c": ("تعيين مدير تغيير متفرغ لمتابعة الالتزام", "A full-time change manager to police compliance", "المتابعة لا تغلب حوافز تدفع في الاتجاه المعاكس.", "Policing cannot beat incentives pulling the other way.")}),
"B04": dict(o={
  "a": ("التعاقد مع مستشار خارجي يقود فريق التغيير", "Hiring an outside consultant to lead the change team", "المستشار قد يساعد، لكن بدون إحساس بالحاجة يقاوم الناس.", "A consultant may help, but without a felt need people resist."),
  "b": ("خطاب من الرئيس التنفيذي يعلن التغيير للجميع", "A CEO speech announcing the change to everyone", "الإعلان لا يخلق قناعة بالحاجة.", "An announcement does not create conviction."),
  "d": ("شراء نظام معلومات جديد يفرض الطريقة الجديدة", "Buying a new system that enforces the new way", "الأداة لا تصنع الدافع للتغيير.", "A tool does not create the reason to change.")}),
"B05": dict(o={
  "b": ("الإدارة العليا تعلن الأهداف وكل مستوى ينفذ حصته", "Top management announces targets and each level executes its share", "هذا نشر من أعلى لأسفل بلا حوار.", "That is top-down deployment with no dialogue."),
  "c": ("تصويت الموظفين على الأهداف الاستراتيجية المقترحة", "Employees voting on the proposed strategic objectives", "التصويت لا يوازن الأهداف بالقدرات والموارد.", "Voting does not balance objectives against capability and resources."),
  "d": ("اجتماع سنوي واحد لعرض الخطة على المديرين", "One yearly meeting to present the plan to managers", "العرض اتجاه واحد وليس حوارًا.", "A presentation is one-way, not a dialogue.")}),
"B06": dict(r=("المالي، العملاء، العمليات الداخلية، التعلم والنمو", "Financial, customer, internal process, learning and growth"), o={
  "a": ("المبيعات، التسويق، الإنتاج، الموارد البشرية", "Sales, marketing, production, human resources", "هذه أقسام لا منظورات.", "These are departments, not perspectives."),
  "c": ("المالي، التشغيلي، الامتثال، المخاطر", "Financial, operational, compliance, risk", "يغيب العميل والتعلم والنمو.", "Customer and learning-and-growth are missing."),
  "d": ("الجودة، السلامة، البيئة، الطاقة", "Quality, safety, environment, energy", "هذه أنظمة إدارة لا منظورات بطاقة الأداء.", "These are management systems, not scorecard perspectives.")}),
"B07": dict(r=("التضحية بقدرات المستقبل من أجل أرقام قصيرة المدى", "Trading future capability for short-term figures"), o={
  "a": ("تحسين الكفاءة بخفض التكاليف غير المباشرة", "Better efficiency through lower overheads", "التدريب والصيانة استثمار في القدرة لا هدر.", "Training and maintenance build capability; they are not waste."),
  "b": ("إدارة مالية منضبطة تحمي ربحية المساهمين", "Disciplined finance that protects shareholder profit", "تحمي الربع الحالي على حساب الأعوام التالية.", "It protects this quarter at the cost of later years."),
  "c": ("إعادة توجيه الموارد نحو الأنشطة الأعلى عائدًا", "Redirecting resources to the highest-return activities", "خفض الصيانة يرفع الأعطال والتكلفة لاحقًا.", "Cutting maintenance raises breakdowns and cost later.")}),
"B08": dict(r=("أهداف ومبادرات ومؤشرات لكل مستوى مع مراجعة منتظمة", "Objectives, initiatives and measures at each level, reviewed regularly"), o={
  "a": ("نشرها على موقع المنظمة الداخلي لكل الموظفين", "Publishing it on the intranet for all staff", "النشر يعرّف بالخطة ولا يحولها لعمل.", "Publishing informs people; it does not create action."),
  "b": ("مراجعة سنوية شاملة في اجتماع الإدارة العليا", "A full annual review at the top management meeting", "مراجعة سنوية واحدة بعيدة جدًا عن التنفيذ اليومي.", "One annual review is too far from daily execution."),
  "c": ("ربط مكافأة المدير العام بتحقيق الخطة", "Tying the general manager's bonus to the plan", "حافز لشخص واحد لا يترجم الخطة لكل المستويات.", "One person's incentive does not cascade the plan.")}),
"B09": dict(o={
  "b": ("استبيان رضا سنوي شامل لكل العملاء", "A full annual satisfaction survey of all customers", "نقطة قياس واحدة في السنة تفوت معظم التجربة.", "One point a year misses most of the experience."),
  "c": ("نمو المبيعات وتكرار الطلبات فقط", "Sales growth and repeat orders only", "نتائج متأخرة لا تبين أين تتعثر التجربة.", "Lagging results that do not show where the experience breaks."),
  "d": ("عدد الشكاوى المغلقة في الوقت المحدد", "Complaints closed on time", "يقيس معالجة المشكلات لا التجربة كلها.", "It measures fixing problems, not the whole experience.")}),
"B10": dict(o={
  "b": ("خدمة موحدة للجميع لضمان العدالة والاتساق", "One standard service for all, for fairness and consistency", "التوحيد يتجاهل اختلاف التوقعات.", "One service ignores different expectations."),
  "c": ("التركيز على الشريحة الأكبر لأنها الأكثر إيرادًا", "Focusing on the largest segment since it earns most", "يهمل شرائح قد تكون مربحة أو استراتيجية.", "It neglects segments that may be profitable or strategic."),
  "d": ("رفع مستوى الخدمة للجميع إلى أعلى توقع", "Raising service for everyone to the highest expectation", "مكلف ولا يناسب كل الشرائح.", "Costly, and not what every segment wants.")}),
"B11": dict(r=("إلى شركاء الإمداد بالمتطلبات والمتابعة والتطوير", "To supply-chain partners, through requirements, monitoring and development"), o={
  "b": ("مسؤولية الجودة تقف عند حدود المنظمة", "Quality responsibility stops at the company's boundary", "العميل يرى التجربة كاملة بما فيها الموزع.", "The customer sees the whole experience, distributor included."),
  "c": ("الموزع وحده مسؤول بموجب عقد التوزيع", "The distributor alone is responsible under its contract", "العقد لا يحمي سمعة المنظمة أمام العميل.", "The contract does not protect the company's name with customers."),
  "d": ("قسم المبيعات لأنه يدير العلاقة مع الموزع", "Sales, since it manages the distributor relationship", "الجودة تشمل متطلبات ومتابعة لا علاقة تجارية فقط.", "Quality needs requirements and monitoring, not just a sales relationship.")}),
"B12": dict(o={
  "b": ("بالتساوي بين المجالات لضمان تغطية كاملة", "Equally across areas to ensure full coverage", "يتجاهل الوزن والضعف.", "It ignores weight and weakness."),
  "c": ("بالتركيز على المجالات التي تحبها لرفع الحماس", "Mostly on areas you enjoy, to keep motivation up", "يترك الضعف دون معالجة.", "It leaves weaknesses untouched."),
  "d": ("حسب عدد صفحات كل مجال في المرجع", "By the page count of each area in the reference book", "طول المرجع لا يعكس الوزن في الامتحان.", "Book length does not reflect exam weight.")}),
"B13": dict(r=("التدريب النشط على أسئلة وحالات واختيار أفضل إجراء أول", "Active practice with questions and cases, choosing the best first action"), o={
  "a": ("حفظ التعريفات والمصطلحات من المرجع الرسمي", "Memorising definitions and terms from the official reference", "الامتحان يقيس التطبيق لا الحفظ.", "The exam tests application, not recall."),
  "b": ("مشاهدة محاضرات مسجلة كاملة أكثر من مرة", "Watching full recorded lectures more than once", "التعلم السلبي ضعيف الأثر.", "Passive learning has little effect."),
  "d": ("قراءة المرجع كاملًا مرتين قبل الامتحان", "Reading the whole reference twice before the exam", "القراءة دون تطبيق لا تبني مهارة الاختيار.", "Reading without practice does not build judgement.")}),
"B14": dict(o={
  "a": ("عدد الفصول التي أنهيت قراءتها من المرجع", "Chapters of the reference finished", "التغطية لا تعني الإتقان.", "Coverage is not mastery."),
  "b": ("شعورك بالثقة في كل مجال بعد المذاكرة", "Your sense of confidence in each area after study", "الشعور يضلل كثيرًا.", "Feelings often mislead."),
  "d": ("عدد ساعات المذاكرة الأسبوعية المسجلة", "Weekly study hours logged", "الساعات جهد لا نتيجة.", "Hours are effort, not results.")}),
"B15": dict(r=("العوامل السياسية والاقتصادية والاجتماعية والتقنية والبيئية والقانونية والمنافسة", "Political, economic, social, technological, environmental and legal factors, and competition"), o={
  "a": ("نقاط القوة والضعف الداخلية للمنظمة وقدراتها", "The organisation's internal strengths, weaknesses and capabilities", "هذا تحليل داخلي لا خارجي.", "That is internal analysis, not external."),
  "b": ("الميزانية والموارد المتاحة للخطة الاستراتيجية", "The budget and resources available for the plan", "موارد داخلية لا بيئة خارجية.", "Internal resources, not the outside environment."),
  "d": ("رضا الموظفين وثقافة المنظمة", "Employee satisfaction and organisational culture", "عوامل داخلية.", "Internal factors.")}),
"B16": dict(r=("لم يُستخدم التحليل لتحديد أين ننافس وكيف نفوز", "The analysis was not used to choose where to compete and how to win"), o={
  "a": ("التحليل قصير ويحتاج تفاصيل وبيانات أكثر", "The analysis is too short and needs more data", "ست صفحات كثيرة؛ المشكلة في غياب القرار.", "Six pages is plenty; the gap is the missing decision."),
  "c": ("لم يشارك فيه عدد كافٍ من الموظفين", "Too few employees took part in it", "المشاركة لا تعالج غياب الاختيار.", "More participants would not create the choice."),
  "d": ("كان يجب استخدام PESTLE بدل SWOT", "PESTLE should have been used instead of SWOT", "تغيير الأداة لا يعالج غياب القرار.", "Switching tools does not fix the missing decision.")}),
"B17": dict(r=("إدخال بيانات العملاء والجودة والعمليات وضمان قابلية القياس", "Bringing in customer, quality and process data and making the plan measurable"), o={
  "a": ("كتابة الخطة الاستراتيجية بالكامل نيابة عن الإدارة", "Writing the whole strategic plan on management's behalf", "الاستراتيجية مسؤولية القيادة العليا.", "Strategy belongs to top leadership."),
  "c": ("تنفيذ مشاريع التحسين بعد اعتماد الخطة فقط", "Running improvement projects only after the plan is approved", "يغيب عن صياغة الخطة نفسها.", "It misses shaping the plan itself."),
  "b": ("تدقيق الخطة بعد كتابتها للتأكد من مطابقتها للمواصفة", "Auditing the finished plan against the standard", "دور رقابي لاحق لا مساهمة في التخطيط.", "An after-the-fact check, not a contribution to planning.")}),
"B18": dict(o={
  "a": ("أن نصبح الشركة الأكثر تميزًا في المنطقة", "To become the most outstanding company in the region", "طموح غير قابل للقياس.", "Aspirational and not measurable."),
  "c": ("تحقيق نمو مستدام في الإيرادات والأرباح", "Sustainable growth in revenue and profit", "بلا رقم ولا موعد.", "No number and no deadline."),
  "d": ("رفع رضا العملاء وتحسين جودة الخدمات", "Higher customer satisfaction and better service quality", "اتجاه عام بلا مستهدف.", "A direction with no target.")}),
"B19": dict(o={
  "a": ("فريق أكثر انسجامًا وإنتاجية بسبب قلة الخلاف", "A more harmonious, productive team thanks to less conflict", "الانسجام الظاهري يخفي أخطاء القرار.", "Surface harmony hides decision errors."),
  "b": ("قرارات أسرع توفر وقت الاجتماعات", "Faster decisions that save meeting time", "السرعة على حساب الجودة.", "Speed at the cost of quality."),
  "d": ("ثقة أكبر من الفريق في قائده", "Greater team trust in the leader", "منع الرأي يضعف الثقة غالبًا.", "Silencing views usually weakens trust.")}),
"B20": dict(o={
  "a": ("عندما يتوفر وقت كافٍ لنقاش كل الآراء", "When there is time to discuss every view", "الوقت المتاح يفضل التعاون.", "Available time favours collaboration."),
  "b": ("في الأمور البسيطة التي لا تستحق النقاش", "In minor matters not worth discussing", "الأمور البسيطة تناسب التنازل أو التسوية.", "Minor matters suit accommodating or compromise."),
  "d": ("عندما يكون القائد هو الأكثر خبرة في الموضوع", "When the leader knows the subject best", "الخبرة لا تبرر الحسم دائمًا.", "Expertise alone does not justify forcing a decision.")}),
"B21": dict(r=("بيانات مشتركة وقواعد للنقاش ومهام مشتركة", "Shared data, discussion rules and joint tasks"), o={
  "b": ("نقل العضوين الأكثر خلافًا إلى فريق آخر", "Moving the two most combative members to another team", "يعالج العرض ويفقد الخبرة.", "It treats the symptom and loses expertise."),
  "c": ("تقليل الاجتماعات لتقليل فرص الخلاف", "Fewer meetings to reduce chances to clash", "يؤجل الخلاف ولا يحله.", "It postpones the conflict without solving it."),
  "d": ("اتخاذ القائد كل القرارات بنفسه مؤقتًا", "The leader making every decision personally for a while", "يلغي مشاركة الفريق دون حل الخلاف.", "It removes the team's voice without resolving the conflict.")}),
"B22": dict(o={
  "a": ("يزيد الرقابة لضمان استمرار الأداء العالي", "Tightens control to keep performance high", "الرقابة الزائدة تضعف فريقًا ناضجًا.", "Extra control weakens a mature team."),
  "b": ("يحل الفريق ويعيد تشكيله لتجديد الطاقة", "Disbands and re-forms the team to renew energy", "يعيده إلى مرحلة التكوين بلا داعٍ.", "It sends the team back to forming for no reason."),
  "c": ("يحافظ على نفس أسلوب التوجيه الذي نجح سابقًا", "Keeps the same directive style that worked before", "الأسلوب يجب أن يتغير مع النضج.", "Style should change as the team matures.")}),
"B23": dict(r=("أطول سلسلة أنشطة متتابعة تحدد موعد الانتهاء", "The longest chain of dependent activities, which sets the finish date"), o={
  "a": ("قائمة المهام التي يتابعها مدير المشروع بنفسه", "The tasks the project manager follows personally", "ليس هذا تعريف المسار الحرج.", "That is not what the critical path is."),
  "c": ("الأنشطة ذات الأولوية الأعلى لدى الراعي", "The activities the sponsor ranks highest", "الأهمية لا تحدد المسار الحرج بل التتابع والمدة.", "Priority does not set it; sequence and duration do."),
  "d": ("الأنشطة الأعلى تكلفة في ميزانية المشروع", "The costliest activities in the budget", "التكلفة لا علاقة لها بالمسار الحرج.", "Cost has nothing to do with the critical path.")}),
"B24": dict(o={
  "a": ("ساعات إضافية للفنيين بعد الدوام للمشروع", "Overtime for technicians after hours on the project", "حل مرهق وغير مستدام.", "Tiring and not sustainable."),
  "c": ("تأجيل المشروع حتى ينخفض حجم العمل الروتيني", "Postponing the project until routine work eases", "قد لا ينخفض أبدًا.", "It may never ease."),
  "d": ("إسناد المشروع لفنيين جدد بعقود مؤقتة", "Giving the project to new temporary technicians", "يفقد خبرة المعمل في المشروع.", "It loses the lab's own expertise.")}),
"B25": dict(r=("قرار الاستمرار أو التعديل وفق معايير محددة مسبقًا", "A continue-or-adjust decision against criteria set in advance"), o={
  "a": ("تقارير مالية دورية للإدارة عن الإنفاق", "Regular finance reports on spending", "جزء من المراجعة لا غايتها.", "Part of the review, not its purpose."),
  "c": ("الاحتفال بإنجاز كل مرحلة لرفع المعنويات", "Celebrating each phase to lift morale", "فائدة جانبية لا الغرض.", "A side benefit, not the purpose."),
  "d": ("عرض التقدم على الراعي دون اتخاذ قرار", "Presenting progress to the sponsor with no decision", "البوابة بلا قرار تفقد معناها.", "A gate without a decision loses its point.")}),
"B26": dict(r=("التقدم مقابل الخطة والإنفاق مقابل الميزانية", "Progress against plan and spend against budget"), o={
  "a": ("عدد صفحات ميثاق المشروع ومرفقاته", "The length of the charter and its annexes", "لا يقيس التقدم.", "It does not measure progress."),
  "c": ("عدد اجتماعات الفريق المنعقدة شهريًا", "Team meetings held each month", "نشاط لا تقدم.", "Activity, not progress."),
  "d": ("عدد أعضاء الفريق المشاركين", "Number of team members involved", "مدخل لا نتيجة.", "An input, not a result.")}),
"B27": dict(r=("مدى تحقيق العملية لما يريده العميل", "Whether the process delivers what the customer wants"), o={
  "a": ("تكلفة تشغيل العملية لكل وحدة", "Operating cost per unit of the process", "مؤشر كفاءة لا فاعلية.", "An efficiency measure, not effectiveness."),
  "b": ("عدد العاملين في العملية", "Headcount in the process", "مدخل موارد.", "A resource input."),
  "c": ("زمن دورة العملية من البداية للنهاية", "Process cycle time from start to end", "مؤشر كفاءة غالبًا.", "Mostly an efficiency measure.")}),
"B28": dict(o={
  "b": ("تعيين محاسبين إضافيين لمراجعة الفواتير", "Hiring extra accountants to review invoices", "يزيد الفحص ولا يمنع الخطأ.", "It adds checking but does not prevent errors."),
  "c": ("أتمتة تصحيح الفواتير لتسريع إعادة الإصدار", "Automating invoice correction to reissue faster", "يسرّع التصحيح ويترك مصدر الخطأ.", "It speeds correction but leaves the source."),
  "d": ("مكافأة الفريق على خفض زمن التصحيح", "Rewarding the team for faster correction", "يحفز المعالجة لا المنع.", "It rewards fixing, not preventing.")}),
"B29": dict(o={
  "a": ("عندما تكون المشكلات صغيرة ومتفرقة", "When problems are small and scattered", "تناسبها التحسينات التدريجية.", "Incremental improvement suits them."),
  "c": ("كلما بدأت المنظمة برنامج تحسين جديد", "Whenever a new improvement programme starts", "ليس قاعدة؛ يعتمد على حجم الفجوة.", "Not a rule; it depends on the size of the gap."),
  "d": ("عند ظهور أول مشكلة في عملية مستقرة", "At the first problem in a stable process", "عملية مستقرة تحتاج حل المشكلة لا إعادة تصميمها.", "A stable process needs the problem fixed, not a redesign.")}),
"B30": dict(r=("أداء العملية من بدايتها لنهايتها عبر الأقسام", "Performance from start to finish across departments"), o={
  "a": ("اعتماد إجراءات العملية وتوقيعها", "Approving and signing the process procedures", "جزء إداري صغير من الدور.", "A small administrative part of the role."),
  "b": ("إدارة الموظفين في كل مراحل العملية", "Managing the staff at every process stage", "يملك الأداء لا التبعية الإدارية لكل الموظفين.", "Owns performance, not line authority over everyone."),
  "d": ("أداء المرحلة التي تقع في قسمه فقط", "Only the stage inside their own department", "هذا عكس فكرة المالك الشامل.", "That is the opposite of end-to-end ownership.")}),
}

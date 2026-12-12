"""Phase 25: stronger wrong options for the stakeholder engagement bank (CRS-PM-STAKE).
Long right answers are said more briefly, and one weak wrong option becomes a fuller, plausible one
with its own short reason. Guessed pronouns in English answers become neutral."""
PREFIX = "Q-PM-STAKE-"
_E = {
"L01": (None, ("c", "إرسال كل تقرير أسبوعي إليها لتبقى على اطلاع بالصورة الكاملة دائمًا", "Send it every weekly report so it always has the full detailed picture", "كثرة التقارير لا تعني الرضا.", "More reports don't mean satisfaction.")),
"L02": (None, ("c", "عدد الرسائل التي أُرسلت لكل صاحب مصلحة خلال هذا الشهر", "The number of emails already sent to each stakeholder this month", "الكمية لا تقيس الانخراط.", "Volume doesn't measure engagement.")),
"L04": (None, ("a", "عندما يلزم قرار فوري يتعلق بالسلامة ولا يوجد وقت لاستشارة أحد", "When an immediate safety decision is needed and there is no time to consult anyone", "الطوارئ تحتاج حسمًا لا تعاونًا.", "Emergencies need decisiveness, not collaboration.")),
"SCN": (("مقابلتها لفهم فجوة الجاهزية والاتفاق على خطة قصيرة وتصعيد قرار الموعد لمن ينوب عن الراعي", "Meet her on the readiness gap, agree a short plan, and escalate the date to the sponsor's delegate"), ("a", "المضي في التشغيل لأن الموعد معتمد، مع توفير دعم ميداني إضافي لفريقها طوال الأسبوع الأول بعد التحويل", "Proceed with go-live because the date was approved, and arrange extra floor support for her team in the first week", "تجاوز اعتراض الجاهزية يعرض التشغيل للفشل.", "Overriding a readiness objection puts the go-live at risk.")),
"L05": (("معالجة مخاوفه في التصميم كإبقاء صلاحيته فوق حد معين", "Design around the fear, e.g. keep authority above a threshold"), ("a", "تجاهل المخاوف لأن المدير يبدو داعمًا للمشروع بالفعل منذ البداية", "Ignore the concern, since the manager already seems supportive of the project", "الدعم الظاهري قد يخفي مقاومة.", "Surface support can hide resistance.")),
"L07": (None, ("d", "التصعيد فورًا إلى الراعي حتى لا يطول الخلاف بين الطرفين", "Escalate at once to the sponsor so the dispute doesn't drag on", "التصعيد قبل استكشاف المصالح سابق لأوانه.", "Escalating before exploring interests is premature.")),
"L08": (None, ("a", "التاريخ الأكثر تفاؤلًا للحفاظ على حماس الراعي", "The most optimistic date, to keep the sponsor motivated", "التفاؤل يصنع فجوة توقعات.", "Optimism creates an expectation gap.")),
"L09": (None, ("b", "تقرير أطول يغطي كل مهمة وخطر وقضية مفتوحة بتفصيل كامل", "A longer report covering every task, risk and open issue in full detail", "الطول يدفن القرار المطلوب.", "Length buries the decision needed.")),
"B01": (None, ("a", "فريق المشروع فقط لأنهم من ينفذون العمل ويملكون مخرجاته كلها", "The project team only, since they are the ones doing the work and owning outputs", "التعريف أوسع من الفريق.", "The definition is wider than the team.")),
"B04": (None, ("b", "لأن السجل يُكتب مرة واحدة لكل مشروع ثم يُحفظ في الأرشيف", "Because the register is written once per project and then archived", "السجل وثيقة حية.", "The register is a living document.")),
"B06": (None, ("c", "مراجعة سجل المخاطر بحثًا عن مخاطر أصحاب المصلحة ومالكيها", "Reviewing the risk register for stakeholder-related risks and owners", "مصفوفة الانخراط تقارن الحالي بالمرغوب.", "The engagement matrix compares current with desired.")),
"B07": (("فهم مخاوفه", "Understand their concerns"), ("a", "الضغط عليه لقبول التغيير", "Pressure them to accept the change", "الضغط يزيد المقاومة.", "Pressure deepens resistance.")),
"B12": (None, ("d", "العكس: المطلع قبل القرار والمستشار بعده", "The reverse: informed before the decision, consulted after it", "المستشار يُسأل قبل القرار.", "The consulted are asked before.")),
"B13": (None, ("a", "أسماء أصحاب المصلحة وعناوين بريدهم الإلكتروني وجدول الاجتماعات الأسبوعية فقط", "Only the stakeholders' names, email addresses and the weekly meeting schedule", "الخطة تحدد المحتوى والقناة والتحقق.", "The plan covers content, channel and checking.")),
"B18": (None, ("a", "ضعف الولاء للمنظمة ولقيادتها ولأهدافها المعلنة", "Weak loyalty to the organization and its leadership", "المقاومة غالبًا خوف من الفقدان.", "Resistance is usually fear of loss.")),
"B21": (None, ("d", "لأن أصحاب المصلحة يراجعونه وقد يعترضون على تصنيفهم", "Because stakeholders review it and may object to their rating", "الخطر في التسرب لا المراجعة.", "The risk is leakage, not review.")),
"B22": (("إشراكه في التصميم كمؤثر غير رسمي", "Involve them in design as an informal influencer"), ("a", "التعامل مع المدير الرسمي فقط لأن المنصب هو ما يحدد الموافقات", "Deal only with the formal manager, since rank decides approvals", "التأثير غير الرسمي حقيقي.", "Informal influence is real.")),
"B25": (None, ("b", "قرارات أسرع وأقوى تحسم الأمور نهائيًا", "Faster, stronger decisions that settle matters for good", "الإجبار يخسر العلاقات.", "Forcing costs relationships.")),
"B27": (None, ("a", "الاتفاق نفسه كما يوقعه الطرفان على الطاولة", "The deal itself, as signed by both parties at the table", "البديل الأفضل يقع خارج الاتفاق.", "BATNA is your option outside the deal.")),
"B30": (None, ("b", "ضعف التحضير للأرقام فقط قبل الاجتماع", "Only weak preparation of the numbers before the meeting", "الخطأ الأكبر التمسك بالمواقف.", "The bigger error is clinging to positions.")),
"B33": (None, ("b", "تلبية التوقع على أي حال بإضافة نطاق وطلب ميزانية إضافية", "Fulfil the expectation anyway by adding scope and asking for more budget", "التوقع غير واقعي ويحتاج تصحيحًا.", "The expectation is unrealistic and needs correcting.")),
"B34": (None, ("b", "لتوثيق الموافقة قانونيًا تحسبًا لأي خلاف قد ينشأ لاحقًا", "To document consent legally in case of a later dispute", "الغرض التحقق من الفهم المشترك.", "The point is shared understanding.")),
"B35": (None, ("b", "بتاريخ المشروع وكيف وصل إلى هذه المرحلة", "With the project's history and how it reached this point", "ابدأ بالرسالة والقرار.", "Lead with the message and decision.")),
"B36": (None, ("b", "لجعل التقرير أجمل شكلًا وأسهل في القراءة لفريق الإدارة العليا", "To make the report look better and easier to read for the senior management team", "المعايير توضح متى يلزم القرار.", "Criteria show when a decision is needed.")),
"B37": (None, ("d", "كل شيء تحت السيطرة؛ بعض التأخيرات الصغيرة يعالجها الفريق داخليًا بالفعل الآن", "All under control; a few small delays the team is already handling internally", "تخفي المشكلة والقرار المطلوب.", "It hides the problem and the decision.")),
"B39": (None, ("c", "الصدمة ثم الإنكار ثم القبول بعد أن يأخذ الناس وقتهم", "Shock, denial, then acceptance, once people have had enough time", "هذا منحنى الحزن لا نموذج ADKAR.", "That is the grief curve, not ADKAR.")),
"B41": (None, ("a", "التدريب يكفي وحده ما دامت الدورة طويلة ومفصلة بالقدر الكافي", "Training is enough on its own as long as the course is long and detailed enough", "المعرفة وحدها لا تكفي للتغيير.", "Knowledge alone doesn't make change.")),
"B42": (None, ("a", "عناد يجب كسره بحزم وبسرعة قبل أن ينتشر", "Stubbornness that has to be broken firmly and quickly", "المقاومة إشارة لا عناد.", "Resistance is a signal, not stubbornness.")),
"B45": (("التوعية بالمشروع وأثره عليه", "Raise awareness of the project and its effect on them"), ("d", "التصعيد إلى مدير صاحب المصلحة المباشر لضمان حضوره", "Escalation to the stakeholder's line manager to secure attendance", "غير المدرك يحتاج توعية أولًا.", "An unaware stakeholder needs awareness first.")),
"B48": (None, ("a", "أرقام الهواتف والمسميات الوظيفية وأفضل أوقات التواصل مع كل شخص", "Phone numbers, job titles and the best times to reach each person", "التحليل يتناول المصالح والمخاوف.", "Analysis covers interests and concerns.")),
"B50": (None, ("d", "فقط لتحديد أعلى سعر لديك قبل أن يقدم الطرف الآخر عرضه", "Only to set your top price before the other side makes an offer", "البديل الأفضل يحدد متى تنسحب.", "BATNA tells you when to walk away.")),
"B51": (None, ("c", "عدم تقديم أي وعود على الإطلاق حتى لا يخيب أمل أحد لاحقًا", "Make no promises at all, so nobody can be disappointed later", "المطلوب إدارة الوعود لا إلغاؤها.", "Manage promises; don't drop them.")),
"B52": (None, ("b", "لا فرق بينهما ما دام التقرير يُرسل في موعده كل أسبوع", "No difference, as long as the report is sent on time each week", "الأحمر المبكر يتيح القرار.", "Early red allows a decision.")),
"B55": (None, ("d", "بناءً على المسمى الوظيفي وحده دون سؤال صاحب المصلحة", "Based on the stakeholder's job title alone, without asking them", "الأسلوب يُكتشف بالسؤال والملاحظة.", "Style is found by asking and observing.")),
"B56": (("فهم أهدافه وضغوطه", "Understand their goals and pressures"), ("d", "إرسال طلب دعم رسمي الآن مع نسخة إلى مديره", "Send a formal request for support now, copying their manager", "ابدأ بفهم الأهداف.", "Start by understanding their goals.")),
"B57": (None, ("c", "تأجيل المشروع حتى يمكن تعيين مهندسين بدوام كامل طوال مدة المشروع", "Delay the project until two full-time engineers can be hired for the whole period", "الحل المرن يلبي الحاجة دون تأخير.", "A flexible plan meets the need without delay.")),
"B59": (None, ("c", "الحكم سريعًا على من المحق حتى يمضي الحديث قدمًا", "Pass judgement quickly on who is right so the talk can move on", "الاستماع للمصالح يسبق الحلول.", "Listening for interests comes first.")),
"B60": (None, ("a", "عدد الموظفين المدربين على النظام الجديد حتى موعد التشغيل", "The number of staff trained on the new system by go-live", "التدريب لا يعني الاستخدام.", "Training is not use.")),
}
FIX = {}
for _s, (_r, (_i, _ar, _en, _war, _wen)) in _E.items():
    FIX[_s] = dict(o={_i: (_ar, _en, _war, _wen)})
    if _r: FIX[_s]["r"] = _r
_X = {
"L05": {"b": ("تصعيده", "Escalate the manager", "التصعيد لا يعالج الخوف.", "Escalation doesn't address the fear."),
        "c": ("استبعاده", "Exclude the manager", "الاستبعاد يحول الخوف إلى مقاومة.", "Exclusion turns fear into resistance.")},
"B07": {"b": ("تجاهله", "Ignore them", "التجاهل يزيد المقاومة.", "Ignoring deepens resistance.")},
"B22": {"b": ("إبعاده", "Sideline them", "الإبعاد يخسر مؤثرًا حقيقيًا.", "Sidelining loses a real influencer."),
        "d": ("تجاهله", "Ignore them", "التجاهل يهدر تأثيرًا غير رسمي.", "Ignoring wastes informal influence.")},
}
for _s, _o in _X.items():
    FIX.setdefault(_s, dict(o={}))["o"].update(_o)

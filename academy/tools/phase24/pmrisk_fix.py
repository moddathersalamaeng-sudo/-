"""Phase 25: stronger wrong options for the project risk management bank (CRS-PM-RISK).
Long right answers are said more briefly, and one weak wrong option becomes a fuller, plausible one
with its own short reason."""
PREFIX = "Q-PM-RISK-"
_E = {
"L01": (None, ("c", "تعطلت الرافعة أمس، لذلك أصبحت خطة الرفع للأسبوع القادم غير مؤكدة وقيد المراجعة من فريق الموقع", "The crane broke down yesterday, so next week's lifting plan is now uncertain and being reviewed by the site team", "هذه مشكلة وقعت لا خطر.", "That is an issue that happened, not a risk.")),
"L04": (None, ("a", "كل خطر مفتوح في السجل يُستعرض سطرًا سطرًا مع مالكه وتاريخ آخر تحديث", "Every open risk on the register, reviewed line by line with its owner", "المجلس يحتاج القرارات لا التفاصيل.", "The board needs decisions, not detail.")),
"SCN": (("التقديم مبكرًا بعد اجتماع تمهيدي، وإعادة ترتيب الأعمال التي لا تحتاج التصريح، ووضع مؤشر في الأسبوع 6 له مالك", "Apply early after a pre-application meeting, resequence permit-free work, and set a week-6 trigger with an owner"), ("c", "نقل الخطر بمطالبة البلدية بدفع تكلفة أي تأخير، وإضافة بند غرامة تأخير إلى طلب التصريح الرسمي المقدم إليها مسبقًا من المشروع", "Transfer the risk by asking the municipality to pay for any delay, and add a delay penalty clause to the formal permit request", "الجهة الحكومية لا تتحمل مخاطر المشروع.", "A public authority won't carry the project's risk.")),
"L05": (None, ("a", "تقديرات أكثر تحفظًا فقط بإضافة هامش أمان لكل نشاط في الجدول", "Only more conservative estimates, adding a margin to each activity", "المراجعة تكشف مخاطر جديدة.", "The review surfaces new risks.")),
"L06": (None, ("a", "التمسك بالتاريخ الأصلي لإبقاء الفريق تحت ضغط صحي ومحفز", "Insist on the original date to keep the team under healthy pressure", "الثقة المنخفضة تحتاج تاريخًا واقعيًا.", "Low confidence needs a realistic date.")),
"B04": (None, ("d", "لحساب القيمة النقدية المتوقعة لكل خطر بدقة كاملة في السجل", "To compute the expected monetary value of each risk precisely", "الصياغة تساعد على اختيار الاستجابة.", "The wording guides the response.")),
"B05": (None, ("c", "لتقليل عدد المخاطر التي تُصنَّف في النهاية مرتفعة", "To reduce the number of risks that end up rated as high", "الغرض توحيد التقييم.", "The aim is consistent rating.")),
"B06": (None, ("b", "تاريخ واحد وتكلفة واحدة أدق للمشروع كله", "A more exact single date and cost figure for the project", "المحاكاة تعطي توزيعًا لا رقمًا.", "Simulation gives a distribution, not a number.")),
"B07": (None, ("a", "ترتيب المخاطر حسب الاحتمال فقط مع إهمال أثرها", "Ranking risks by likelihood only, ignoring their impact", "القيمة المتوقعة تجمع الاحتمال والأثر.", "Expected value combines likelihood and impact.")),
"B11": (None, ("c", "حين يكون صغيرًا لا يستحق اهتمام الراعي", "When it is small enough not to need the sponsor's attention", "التصعيد عند تجاوز الصلاحية.", "Escalate when beyond authority.")),
"B17": (None, ("c", "التصويت العلني حتى يرى الفريق كله تقديرات بعضهم ويناقشها مباشرة", "Open voting, so the whole team can see and debate each other's estimates", "العلنية تعيد هيمنة الأصوات العالية.", "Open voting brings back loud voices.")),
"B18": (None, ("b", "سجل كامل يغطي بالفعل المخاوف الرئيسية للمشروع وأصحابه", "A full register that already covers the key concerns of the project", "العبارات العامة لا تُدار.", "Generic phrases can't be managed.")),
"B21": (None, ("b", "جدول زمني يبين متى يُتوقع أن يحدث كل عامل خطر", "A schedule showing when each risk factor is expected to occur", "المخطط يرتب العوامل حسب تأثيرها.", "A tornado chart ranks impact.")),
"B22": (None, ("d", "أفضل من البيانات لأن الخبراء يعرفون المشروع عن قرب", "Better than data, since experts know the project intimately", "المدخلات المختلقة لا تصح.", "Made-up inputs aren't reliable.")),
"B25": (None, ("a", "تمويل تغييرات النطاق التي يطلبها العميل أثناء التنفيذ عند ظهورها", "Funding scope changes the client asks for during delivery, as they arise", "التغييرات تُعتمد بميزانيتها.", "Changes come with their own budget.")),
"B26": (None, ("c", "ممارسة جيدة لأن النسبة الموحدة عادلة لكل المشاريع", "Good practice, since a uniform rate is fair to every project", "الاحتياطي يُبنى على المخاطر الفعلية.", "Reserve should follow actual risks.")),
"B27": (None, ("c", "البديل الأرخص لأنه يبقي ميزانية المشروع في أدناها", "The cheapest option, since it keeps the project budget lowest", "القرار بالقيمة المتوقعة الكاملة.", "Decide on full expected value.")),
"B28": (None, ("b", "دائمًا إلى المورد لأنه يتقاضى أجرًا لتحمّلها", "Always to the supplier, since they are paid to carry it", "الأقدر على الإدارة يتحملها.", "The party best able to manage it carries it.")),
"B30": (None, ("c", "إلغاء الشراء والبحث عن حل مختلف تمامًا عن الحالي", "Cancel the purchase and look for a completely different solution", "المورد البديل يقلل الخطر دون إلغاء.", "A backup supplier reduces risk without cancelling.")),
"B33": (None, ("d", "تحليل أسباب فشل المشروع بعد أن يفشل فعلًا ويُغلق", "Analysing why the project failed, after it has actually failed and closed", "التحليل المسبق يسبق الفشل.", "A pre-mortem comes before failure.")),
"B35": (None, ("b", "تقديرات أسرع حتى لا يجد الفريق وقتًا كافيًا للتفاؤل", "Faster estimates, so the team has less time to be optimistic", "البيانات التاريخية تصحح التفاؤل.", "History corrects optimism.")),
"B36": (None, ("d", "اعتماد رأي المدير الأعلى لأنه يتحمل المسؤولية", "Adopt the senior manager's view, since they carry the accountability", "التقدير المستقل يمنع الانحياز.", "Independent estimates prevent bias.")),
"B37": (None, ("a", "سجل امتثال يُحدَّث بانتظام وعناية من أجل فريق التدقيق الداخلي", "A compliance register kept carefully up to date for the audit team", "النضج أن تقود المخاطر القرارات.", "Maturity means risks drive decisions.")),
"B39": (None, ("d", "مزيد من الحرص على دقة التقارير من الآن فصاعدًا", "More care in accurate reporting from now on across the team", "اللوم يدفع لإخفاء المخاطر.", "Blame drives risks underground.")),
"B41": (("بسبب مورد وحيد، قد يتأخر التوريد، مما يؤخر التشغيل 6 أسابيع", "With one supplier, delivery may slip, delaying commissioning by 6 weeks"), ("b", "خطر مرتفع ناتج عن مشكلات محتملة لدى المورد قد يؤثر على جدول التشغيل", "High risk of supplier problems that could affect the commissioning schedule", "العبارة لا تذكر السبب والحدث والأثر.", "It lacks cause, event and effect.")),
"B45": (None, ("d", "محضر يسجل الحضور وما نوقش فقط", "Minutes recording who attended and what was discussed", "المراجعة تنتهي بقرارات.", "A review ends in decisions.")),
"B46": (("بسبب الأعمال التشغيلية قد يقل توفر الفريق مما يؤخر التسليم", "Operational duties may cut the team's availability, delaying delivery"), ("d", "نقص في الموارد عبر الفريق كله قد يؤثر على موعد التسليم المتفق عليه", "Resource shortage across the whole team that may affect the agreed delivery date", "العبارة لا تذكر السبب.", "It names no cause.")),
"B48": (None, ("b", "نعم إذا كانت التغييرات صغيرة وطلبها العميل", "Yes, if the changes are small and the client asks politely", "الاحتياطي للمخاطر لا للتغييرات.", "The reserve is for risks, not changes.")),
"B51": (None, ("a", "سجل بتنسيق أفضل مع ترميز بالألوان وعناوين أوضح لكل قسم من أقسامه", "A better-formatted register with colour coding and clearer headings", "التحسين في القرارات لا الشكل.", "The gain is decisions, not format.")),
"B54": (None, ("c", "بالعدد الذي يراه مدير المشروع كافيًا للعرض", "As many times as the project manager decides is enough for the board", "المحاكاة تحتاج آلاف التكرارات.", "Simulation needs thousands of runs.")),
"B55": (None, ("b", "خصم على سعر العقد مقابل الدفع المقدم", "A discount on the contract price in return for paying upfront", "الضمان يحمي من إخفاق المورد.", "The bond protects against supplier failure.")),
"B56": (None, ("c", "جلسة أسرع لأن دور محامي الشيطان يختصر النقاش ويحسمه", "A faster session, since devil's advocates cut the debate short", "الهدف كشف الافتراضات الضعيفة.", "The aim is exposing weak assumptions.")),
"B59": (None, ("b", "سجل مخاطر أكبر يثير إعجاب الراعي في المراجعة القادمة", "A bigger register that impresses the sponsor at the next review", "الهدف اكتشاف غير المتوقع.", "The aim is finding the unexpected.")),
"B60": (None, ("a", "سجل مخاطر لكل مشروع يُحفظ في الأرشيف عند إغلاقه", "A risk register kept for each project, archived when it closes", "النضج تعلم عبر المشاريع.", "Maturity is cross-project learning.")),
}
FIX = {}
for _s, (_r, (_i, _ar, _en, _war, _wen)) in _E.items():
    FIX[_s] = dict(o={_i: (_ar, _en, _war, _wen)})
    if _r: FIX[_s]["r"] = _r

"""Phase 25: stronger wrong options for the portfolio prioritisation bank (CRS-PFM-PRIOR).
Long right answers are said more briefly, and one weak wrong option becomes a fuller, plausible one
with its own short reason."""
PREFIX = "Q-PFM-PRIOR-"
_E = {
"L01": (None, ("d", "لمنح كل إدارة حصة الميزانية نفسها كل عام بغض النظر عن خططها ومشاريعها", "To give each department the same budget share every year, whatever its plans", "المساواة لا تحمي التغيير الاستراتيجي.", "Equal shares don't protect strategic change.")),
"L03": (None, ("d", "اختيار المبادرات التسع الأرخص حتى تكفي الميزانية لأكبر عدد ممكن منها", "Choose the 9 cheapest initiatives so the budget stretches as far as possible", "الرخص لا يعني القيمة أو الملاءمة للسعة.", "Cheap does not mean value or capacity fit.")),
"L04": (None, ("c", "المدة التي استغرقها المشروع حتى الآن وحجم الجهد الذي بذله الفريق فيه", "How long the project has been running and how much work the team has put in", "هذا جهد غارق لا يحدد القرار.", "That is sunk effort; it doesn't decide.")),
"SCN": (("تأمين فريق البيانات للإلزامية أولًا، ثم جدولة الأعلى ترتيبًا حول السعة وتسجيل القرار", "Secure the data team for the mandatory one first, schedule the top-ranked around capacity, record why"), ("c", "بدء المبادرتين الآن بنصف فريق البيانات لكل منهما حتى لا تنتظر أي منهما ويظهر تقدم في الاتجاهين معًا", "Start both now with half the data team each, so neither initiative waits and progress shows on both fronts", "التقسيم يبطئ الاثنتين ويعرّض الإلزامية للخطر.", "Splitting slows both and puts the mandatory one at risk.")),
"L05": (None, ("d", "استجابة سريعة لأولوية عليا تثبت أن عملية المحفظة مرنة عند الحاجة", "A fast response to a top priority that shows the portfolio process can flex", "تجاوز المحفظة يضعف الحوكمة مهما كان السبب.", "Bypassing the portfolio weakens governance whatever the reason.")),
"L08": (None, ("c", "عروض تقديمية أكثر تفصيلًا من كل مدير مشروع", "More detailed presentations from each project manager", "العروض تطيل الاجتماع دون قرارات.", "Presentations lengthen meetings without decisions.")),
"L10": (None, ("c", "إضافته فوق كل المشاريع الحالية ومطالبة الفرق باستيعاب العمل الإضافي", "Add it on top of everything and ask the teams to absorb the extra work", "الإضافة دون موازنة تبطئ الجميع.", "Adding without rebalancing slows everything.")),
"B01": (None, ("a", "ميزانية كبيرة لكل مشروع يقترحه مكتب الاستراتيجية كل عام", "A large budget for every project the strategy office proposes each year", "الميزانية لا تثبت التوافق.", "Budget does not prove alignment.")),
"B02": (None, ("d", "لمنح كل وحدة أعمال حصة متساوية من ميزانية الاستثمار السنوية", "To give each business unit an equal share of the investment budget", "المساواة لا تحمي الاستراتيجية.", "Equal shares don't protect strategy.")),
"B06": (None, ("c", "نعم؛ الترتيب نهائي وعلى الإدارة اتباعه كما هو دون تعديل", "Yes; the ranking is final and management should simply follow it", "النموذج يدعم الحكم ولا يلغيه.", "The model supports judgement, not replaces it.")),
"B07": (None, ("c", "بنسخ الأوزان التي تستخدمها شركة أخرى في القطاع نفسه", "By copying the weights another firm in the sector already uses", "أوزان غيرك لا تعكس استراتيجيتك.", "Another firm's weights don't fit your strategy.")),
"B08": (None, ("a", "قرارات أبطأ بينما ينتظر المجلس مزيدًا من البيانات والتحليل", "Slower decisions while the board waits for more data", "الأثر الأكبر فقدان الثقة.", "The bigger effect is lost trust.")),
"B10": (None, ("b", "الحد الأدنى من الدرجة اللازم للنظر في أي مشروع", "The minimum score a project needs before it can be considered", "هذا حد القبول لا خط القطع.", "That is a threshold, not the cut-off line.")),
"B13": (None, ("c", "القوالب ومواعيد الاجتماعات وعدد الأفكار الجديدة المقدمة كل عام", "Templates, meeting slots and the number of new ideas submitted each year", "القيود الحقيقية الموارد والقدرة.", "The real limits are resources and capacity.")),
"B14": (None, ("c", "هل اتبع كل القوالب ومراحل البوابات التي تتطلبها المنهجية حتى الآن؟", "Did it follow every template and stage gate the methodology requires so far?", "الالتزام بالقوالب لا يبرر الاستمرار.", "Following templates doesn't justify continuing.")),
"B16": (None, ("b", "لإغلاق المشروع رسميًا وأرشفة جميع وثائقه ومستنداته", "To close the project formally and archive its documents", "الغرض التعلم للتقديرات القادمة.", "The aim is better future estimates.")),
"B17": (None, ("d", "قبول مشاريع أكثر لأن عددًا أقل من الأفكار يتعطل في المراجعة", "More projects accepted, since fewer ideas get stuck in review", "الفائدة توفير الجهد لا قبول المزيد.", "The gain is saved effort, not more approvals.")),
"B18": (None, ("c", "جميع المتطلبات التفصيلية موقعة من كل الإدارات التي يمسها المشروع", "All detailed requirements, signed off by every department the project affects", "التفاصيل تأتي في الدراسة الكاملة.", "Detail comes in the full case.")),
"B20": (None, ("d", "يسترد تكلفته بسرعة خلال أول سنتين من التشغيل", "It pays back its cost quickly in the first two years", "القيمة الموجبة لا تعني استردادًا سريعًا.", "Positive NPV says nothing about payback speed.")),
"B21": (None, ("b", "معقدة جدًا لمعظم دراسات الجدوى وتحتاج أدوات متخصصة", "It is too complex for most business cases and needs specialist tools", "عيبها إهمال ما بعد الاسترداد.", "Its flaw is ignoring later flows.")),
"B24": (None, ("c", "عائد أعلى دائمًا على كل مشروع تعتمده المحفظة", "A higher return on every project the portfolio approves", "النتيجة رفض الاستراتيجي طويل الأمد.", "Long-term strategic work gets rejected.")),
"B26": (None, ("a", "لا شيء؛ إنها دائمًا قاعدة مالية سليمة يجب اتباعها بلا استثناء", "Nothing; it is always a financially sound rule to follow", "تهمل القيمة غير المالية.", "It ignores non-financial value.")),
"B27": (None, ("c", "إعادة حساب صافي القيمة الحالية لكل مشروع بأحدث أرقام المالية", "Recomputing every project's NPV with the latest figures from finance", "الحساسية تختبر تغير الترتيب.", "Sensitivity tests how the ranking shifts.")),
"B29": (None, ("d", "لا شيء؛ فوائد العملاء لا يمكن قياسها مسبقًا بأي طريقة", "None; customer benefits can't really be measured in advance", "يمكن قياسها بمؤشر محدد.", "It can be measured with a set indicator.")),
"B30": (None, ("c", "ممثلون ترسلهم الإدارات دون صلاحية لاتخاذ القرار", "Representatives sent by each department, without decision authority", "المجلس يحتاج أصحاب القرار.", "The board needs decision holders.")),
"B31": (None, ("c", "تقارير الحالة لجميع المشاريع تُستعرض واحدًا تلو الآخر في الاجتماع", "Status reports for every project, reviewed one by one in the meeting", "الاجتماع للقرارات لا للتقارير.", "The meeting is for decisions, not reports.")),
"B33": (None, ("c", "كل مدير مشروع منفردًا يعرض حالته أمام المجلس", "Each project manager separately, presenting their own case to the board", "التحضير مسؤولية مكتب المحفظة.", "Preparation is the portfolio office's job.")),
"B37": (None, ("c", "تأخر مشروع واحد عن خط الأساس المعتمد لجدوله", "One project running late against its approved baseline", "المقصود خطر يمس عدة مشاريع.", "It means one risk hitting several projects.")),
"B40": (None, ("b", "استقرار مفيد يسمح للفرق بالتخطيط للعام كاملًا", "Useful stability that lets the teams plan for the whole year", "الثبات على أولويات خاطئة هدر.", "Holding wrong priorities is waste.")),
"B44": (None, ("c", "فقط بعد إنفاق نصف الميزانية المعتمدة للمشروع", "Only after half of the approved budget has been spent", "الإيقاف حين يفقد مبرره.", "Stop when the case is lost.")),
"B45": (None, ("b", "تنفيذ مشاريع أكثر لأن الحصول على الاعتماد أصبح أسهل بكثير", "More projects executed because approval became much easier", "الفائدة توفير الجهد والجودة.", "The gain is saved effort and quality.")),
"B47": (None, ("d", "المشاريع الأكبر حجمًا لأنها تحمل القيمة الأعلى", "The largest projects, since they carry the most value", "الثبات عبر السيناريوهات هو المعيار.", "Robustness across scenarios is the test.")),
"B48": (None, ("c", "اجتماعات أطول ليأخذ كل مشروع دوره في العرض أمام المجلس", "Longer meetings so every project gets its turn to present", "الحل التركيز على القرارات.", "The fix is focusing on decisions.")),
"B49": (None, ("c", "التكلفة وحدها لأنها أسهل بُعد يمكن المقارنة عليه بين المشاريع", "Cost alone, since it's the easiest dimension to compare", "التوازن يحتاج أبعادًا عدة.", "Balance needs several dimensions.")),
"B53": (None, ("c", "فرق تنفيذ ضعيفة فقط لم تلتزم بالخطة المعتمدة بدقة كافية", "Only weak delivery teams who did not follow the approved plan closely", "النمط المتكرر يشير إلى تفاؤل التقديرات.", "A repeated pattern points to optimistic estimates.")),
"B55": (None, ("c", "موافقة المدير المالي قبل عرض الدراسة على المجلس", "Approval from the CFO before the case goes to the board", "الموافقة لا تغني عن افتراضات واضحة.", "Approval doesn't replace clear assumptions.")),
"B57": (("تعيين خبير ثانٍ أو إعادة جدولة الطلب على هذا الخبير", "Appoint a second expert or reschedule demand on that expert"), ("c", "مطالبة هذا الخبير بالعمل ساعات أطول حتى تنتهي ذروة الطلب", "Ask that expert to work longer hours until the demand peak has passed", "الإرهاق لا يحل قيد المورد.", "Overwork doesn't fix the constraint.")),
"B58": (None, ("b", "ما لون تقرير حالة كل مشروع في الشهر الماضي ومن الذي وقّع عليه من المديرين", "What colour each project's status report showed last month, and who signed it", "المراجعة الاستراتيجية تسأل عن المبرر.", "A strategic review asks about the case.")),
"B59": (None, ("a", "يدخل المحفظة لأن الراعي صاحب نفوذ وملتزم بنجاح المشروع", "It goes in, since the sponsor is powerful and committed", "النفوذ لا يغني عن المبرر.", "Influence doesn't replace a case.")),
"B60": (None, ("b", "دائمًا حتى تسهل مقارنة كل الفوائد بقيمتها المالية", "Always, so that every benefit is easy to compare in money", "التحويل يصح حين يكون منطقيًا.", "Conversion only when it's sensible.")),
}
FIX = {}
for _s, (_r, (_i, _ar, _en, _war, _wen)) in _E.items():
    FIX[_s] = dict(o={_i: (_ar, _en, _war, _wen)})
    if _r: FIX[_s]["r"] = _r

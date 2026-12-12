"""Phase 25: stronger wrong options for the evidence and assessment-writing bank (CRS-EX-EVID).
Long right answers are said more briefly, and one weak wrong option becomes a fuller, plausible one
with its own short reason."""
PREFIX = "Q-EX-EVID-"
_E = {
"L01": (("نتائج مستدامة عبر النطاق مرتبطة بالأسلوب", "Sustained results across the scope, linked to the approach"), ("c", "سجلات كاملة ومنظمة من موقع تجريبي واحد تغطي ثلاثة أشهر من التطبيق", "Complete, well-kept records from one pilot site covering three months of use", "موقع واحد لا يثبت النشر.", "One site does not prove deployment.")),
"L03": (None, ("d", "مقارنة الوصف بنص النموذج الرسمي بندًا بندًا", "A clause-by-clause comparison of the text with the official model", "المطلوب المراجعة والأثر.", "What's needed is review and effect.")),
"L04": (("«الأدلة محدودة على تحليل أسباب الشكاوى عبر الفروع، فقد تستمر المتكررة»", "“Limited evidence that complaint causes are analysed across branches; repeats may persist.”"), ("b", "«اشترِ نظامًا متكاملًا لإدارة علاقات العملاء واربطه بكل الفروع ودرّب الموظفين عليه خلال الربع القادم.»", "“Buy an integrated CRM system, connect every branch to it and train staff on it next quarter.”", "تفرض حلًا بدل وصف الفجوة.", "It imposes a fix instead of the gap.")),
"SCN": (("أسلوب في مرحلة مبكرة — معرَّف ومطبق جزئيًا وغير مقاس — مع مجال تحسين", "An early-stage approach — defined, partly deployed, unmeasured — with an AFI"), ("a", "نقطة قوة واضحة، لأن المدير الذي عرضه رفيع المستوى ويتابعه بنفسه ويؤكد أنه يعمل جيدًا في كل الإدارات", "A clear strength, because the senior director presenting it follows it personally and says it works well everywhere", "المنصب لا يثبت النشر.", "Seniority does not prove deployment.")),
"L06": (None, ("b", "سؤال المدير مرة أخرى بصيغة مختلفة حتى يؤكد كلامه بوضوح", "Ask the manager again in other words, so they confirm it clearly", "الدليل من مصادر أخرى.", "Evidence comes from other sources.")),
"L07": (("علامة تحذير تحتاج تحققًا؛ النشر ناقص", "A warning sign to check; deployment is incomplete"), ("d", "دليل قوي على الانتظام لأن السجلات كلها مكتملة ونظيفة", "Strong evidence of regularity, as every record is complete and clean", "الكمال المفاجئ علامة إعداد.", "Sudden perfection signals preparation.")),
"L08": (None, ("a", "تركيز أفضل على الشكاوى المهمة فقط", "Better focus on the complaints that really matter", "البيانات تقلل الحجم.", "The data understates volume.")),
"L09": (None, ("c", "تفتقد تقديرًا لتكلفة تنفيذ الحل المقترح", "It lacks a cost estimate for the proposed fix and a deadline", "المشكلة فرض الحل.", "The issue is imposing a fix.")),
"L10": (("ملخص تنفيذي وموضوعات مجمعة مرتبطة بالاستراتيجية", "An executive summary and ranked themes tied to strategy"), ("a", "إضافة مزيد من فرص التحسين حتى يكون التقرير شاملًا لكل الجوانب", "Add more improvement opportunities so the report covers every aspect", "الكثرة تشتت الإدارة.", "More scatters management.")),
"B02": (None, ("b", "ادعاء واثق من مدير متمرس", "A confident claim from an experienced manager", "الثقة ليست دليلًا.", "Confidence is not evidence.")),
"B05": (None, ("b", "موثق ومعتمد فقط في الإجراءات المكتوبة للإدارات", "Documented and approved in the written procedures only", "التوثيق ليس نشرًا.", "Documenting is not deploying.")),
"B06": (None, ("d", "أفضل مثال قدمته المنظمة في العرض", "The best example the organization presented", "الحكم بالأضعف الحاسم.", "Judge by the weakest decisive evidence.")),
"B09": (("مراجعة فصلية مع كل إدارة أعادت توجيه 3 مبادرات، بمحاضر", "Quarterly reviews with each unit redirected 3 initiatives, minuted"), ("c", "قيادة ملتزمة تتابع الأهداف عن قرب وتشجع الفرق باستمرار على تحقيقها", "Committed leadership that follows objectives closely and keeps urging teams on", "عبارة بلا دليل محدد.", "A claim with no specific evidence.")),
"B10": (("النهج والنشر والقياس والأثر بالدليل", "Approach, deployment, measures, effect, with evidence"), ("c", "الإشادة بجهد الفريق وتميز أدائه طوال العام", "Praise for the team's effort and fine work throughout the year", "القوة تُكتب بالدليل.", "A strength is written with evidence.")),
"B11": (None, ("d", "قصيرة وتحتاج أمثلة إضافية فقط", "Short, and just needs extra examples", "المشكلة العمومية.", "The issue is vagueness.")),
"B12": (None, ("a", "الحل المطلوب من الإدارة بالتفصيل", "The solution management must apply, in detail", "الفرصة تصف الفجوة.", "An AFI describes the gap.")),
"B13": (("لا قياس لأثر التدريب؛ التقييم يقف عند الرضا", "No measure of training's effect; it stops at satisfaction"), ("b", "شراء نظام لإدارة التدريب يتابع الحضور والتقييمات آليًا", "Buy a training system that tracks attendance and evaluations", "يفرض حلًا.", "It imposes a fix.")),
"B16": (None, ("c", "موثوق لأن مصدره متخصص في المجال", "Reliable, since the source is a specialist in the field", "الرأي يحتاج تحققًا.", "An opinion needs checking.")),
"B18": (None, ("c", "بشرح النموذج أولًا لتعريفهم بالمعايير", "By explaining the model first, to set out the criteria", "الأسئلة المفتوحة تكشف الممارسة.", "Open questions reveal practice.")),
"B19": (None, ("d", "كيف تجمعون الاقتراحات من الموظفين؟", "How do you collect suggestions from staff at all levels?", "هذا سؤال مفتوح سليم.", "That is a sound open question.")),
"B21": (None, ("d", "لأن منهجية التقييم تحدد عددًا ثابتًا", "Because the method sets a fixed number", "الغرض التحقق والتقاطع.", "The aim is checking and triangulating.")),
"B22": (("فرصة تحسين بأدلة متقاطعة", "An AFI backed by converging evidence"), ("b", "نقطة قوة في نظام الاقتراحات", "A strength in the suggestion system overall", "الأدلة تشير لفجوة.", "The evidence shows a gap.")),
"B23": (None, ("c", "ما يقدمه المضيف فقط من سجلات", "Only the records the host chooses to hand over", "العينة يختارها المقيم.", "The assessor picks the sample.")),
"B25": (None, ("c", "انتقال للنظام بالتأكيد دون حاجة للسؤال", "Definitely a system move, with no need to ask", "يحتاج سؤالًا.", "It needs asking.")),
"B26": (("السجل بالإجراء: هل تتبع الممارسة التصميم؟", "Record vs procedure: does practice match design?"), ("a", "كل سجل بالسجل الذي حُفظ قبله مباشرة", "Each record with the one filed just before it", "المقارنة بالتصميم.", "Compare to the design.")),
"B27": (("متابعة نهج من القمة للخط الأمامي والنتائج", "Following an approach from the top to front line"), ("b", "مراجعة الإجراءات المكتوبة لكل الإدارات واحدة تلو الأخرى", "Reviewing every department's written procedures in turn", "التتبع يسير مع النهج.", "Tracing follows the approach.")),
"B28": (None, ("c", "دقة أعلى في نتائج التقييم", "Higher accuracy in the assessment", "يفوت الفجوات.", "It misses gaps.")),
"B31": (None, ("c", "هل هي إيجابية وتشجع الفريق؟", "Is it positive and encouraging to the team?", "الوضوح للقارئ الخارجي.", "Clarity for an outside reader.")),
"B33": (("كشف الغموض والتناقض قبل وصوله للإدارة", "Catching ambiguity and contradiction first"), ("d", "كتابة التقرير النهائي للإدارة بسرعة أكبر", "Faster writing of the final report for management", "الغرض الجودة.", "The aim is quality.")),
"B35": (None, ("a", "كافية ما دامت تذكر المجال", "Enough, as long as it names the area", "تحتاج تحديد الفجوة.", "It needs the gap stated.")),
"B36": (None, ("d", "المنهجية التفصيلية للتقييم وكل خطوة اتبعها الفريق", "The detailed assessment method and every step the team followed", "القارئ يحتاج الخلاصة.", "Readers need the summary.")),
"B37": (None, ("b", "حفظ التقرير في ملف التميز للرجوع إليه", "Filing the report in the excellence folder for later", "القيمة في التحويل لمشاريع.", "Value is in projects.")),
"B38": (None, ("a", "تحسين أسرع لأن التركيز على المشكلات", "Faster improvement, as the focus is on problems", "يفقد ما يُبنى عليه.", "It loses what to build on.")),
"B40": (None, ("b", "توثيق عمل المقيمين وجهدهم للأرشيف", "Documenting the assessors' work and effort for the record", "التقرير لقرار إداري.", "The report is for a decision.")),
"B43": (None, ("c", "لأن قالب التقرير يطلب ذلك في كل قسم", "Because the report template asks for it in each section", "الغرض إثبات الأثر.", "The aim is proving effect.")),
"B44": (("تفرض حلولًا وتلغي ملكية المنظمة للخيار", "They impose fixes, removing ownership"), ("a", "وضوح يسرع التنفيذ من جانب الإدارة ويوفر وقتها", "Clarity that speeds up action by management", "الحل المفروض لا يُملك.", "An imposed fix isn't owned.")),
"B46": (None, ("d", "هل لديكم أمثلة على ذلك يمكن مشاركتها؟", "Do you have examples of that you could share?", "سؤال مغلق.", "A closed question.")),
"B47": (None, ("c", "تنظيم ممتاز للسجلات من فريق منضبط", "Excellent record-keeping by a well-organized team", "الكمال المفاجئ تحذير.", "Sudden perfection is a warning.")),
"B48": (("هل يعرفونه ويطبقونه كما صُمم وما الدليل؟", "Do they know it, apply it, and what's the evidence?"), ("c", "من كتب الإجراء ومتى اعتُمد من الإدارة؟", "Who wrote the procedure, and when was it approved?", "السؤال عن الممارسة.", "The question is practice.")),
"B54": (("الشكاوى الصغيرة لا تُسجل فتقل البيانات", "Small complaints go unlogged, understating data"), ("b", "نظام شكاوى جديد ومتكامل لكل الفروع", "A new, integrated complaints system for all branches", "يفرض حلًا.", "It imposes a fix.")),
"B56": (None, ("c", "تصديقه لأنه من مدير مسؤول", "Believe it, as a responsible manager said it", "يحتاج دليلًا.", "It needs evidence.")),
"B58": (None, ("c", "في لوحة المؤشرات الشهرية المرسلة للإدارة", "In the monthly dashboard sent to management", "الفجوة بين التصميم والممارسة.", "The gap is design vs practice.")),
"B60": (("بتوازن يعترف بالقوة ويحدد الفجوات", "Balanced: owns strengths, names gaps"), ("a", "الفجوات فقط لأنها ما يحتاج تحسينًا", "Gaps only, as they're what needs improving", "التوازن مطلوب.", "Balance is needed.")),
}
FIX = {}
for _s, (_r, (_i, _ar, _en, _war, _wen)) in _E.items():
    FIX[_s] = dict(o={_i: (_ar, _en, _war, _wen)})
    if _r: FIX[_s]["r"] = _r

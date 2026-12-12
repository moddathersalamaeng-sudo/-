"""Phase 25: stronger wrong options for the Supplier Quality course bank (CRS-Q-SUPPLIER). Same shape as prep_fix_a:
"o" replaces a wrong option's text and reason; "r" shortens the right option where its length gave it away."""
PREFIX = "Q-Q-SUPPLIER-"
def o(ar, en, war, wen): return (ar, en, war, wen)
FIX = {
"L01": dict(r=("يثبت نظام إدارة، لا أن قطعتك تفي بمتطلباتك", "It shows a management system, not that your part meets your requirements"), o={
  "a": o("الشهادات قد تكون مزورة ولا يمكن التحقق منها", "Certificates may be forged and cannot be checked", "يمكن التحقق من الشهادة في سجل جهة الاعتماد.", "A certificate can be checked in the certification body's register."),
  "b": o("ISO 9001 لا يغطي عمليات التصنيع الدقيقة", "ISO 9001 does not cover precision manufacturing", "المواصفة عامة لكل القطاعات؛ المشكلة أنها لا تثبت متطلباتك الخاصة.", "The standard covers every sector; it just does not prove your specific requirements."),
  "d": o("تكلفة التحقق من الشهادة أعلى من فائدتها", "Verifying the certificate costs more than it is worth", "التحقق رخيص؛ الحد الحقيقي في ما تثبته الشهادة.", "Checking is cheap; the real limit is what the certificate proves.")}),
"L02": dict(r=("تخفيف الفحص أو مراجعة الشهادة، مع قواعد للتشديد عند ظهور عيب", "Reduced inspection or certificate review, with rules to tighten on a defect"), o={
  "a": o("إيقاف كل الفحوص نهائيًا لأن الأداء أثبت نفسه", "Stopping all checks for good since performance is proven", "لا يُلغى التحقق نهائيًا؛ يُخفف مع قواعد للعودة.", "Verification is reduced with rules to return, never dropped for good."),
  "c": o("زيادة الفحص احتياطًا لأن طول السجل قد يخفي تراخيًا", "Increasing inspection in case the long record hides complacency", "يهدر الموارد دون دليل على خطر.", "It wastes effort with no evidence of risk."),
  "d": o("طلب شهادة جودة جديدة من المورد كل ثلاثة أشهر", "Asking the supplier for a new quality certificate every quarter", "الشهادة لا تضيف شيئًا لسجل أداء ممتاز.", "A certificate adds nothing to an excellent record.")}),
"L03": dict(o={
  "b": o("جولة تفاوض جديدة على الأسعار والكميات", "A new round of price and volume negotiation", "المراجعة تتعلق بالأداء والتحسين لا بالسعر وحده.", "The review is about performance and improvement, not price alone."),
  "c": o("خطاب إنذار رسمي يوثق أوجه القصور", "A formal warning letter recording the shortfalls", "قد يُستخدم عند الحاجة، لكنه ليس الخاتمة المعتادة.", "It may be needed at times, but it is not the usual close."),
  "d": o("توقيع المورد على محضر الاجتماع فقط", "The supplier signing the meeting minutes only", "التوقيع دون إجراءات ومسؤولين لا يغير شيئًا.", "A signature without actions and owners changes nothing.")}),
"L04": dict(r=("احتواء المخزون المشتبه به لدى المورد وفي الطريق ولدى العميل", "Contain suspect stock at the supplier, in transit and at the customer"), o={
  "b": o("دفع غرامة التأخير والتعويض المنصوص عليه في العقد", "Paying the delay penalty and compensation in the contract", "التعويض لا يمنع وصول قطع معيبة أخرى.", "Compensation does not stop more bad parts arriving."),
  "c": o("إعادة تدريب العاملين على الخط المتسبب", "Retraining the staff on the line involved", "إجراء قد يأتي لاحقًا بعد تحليل السبب، لا أولًا.", "It may follow root-cause analysis, not come first."),
  "d": o("تحليل السبب الجذري بطريقة الأسباب الخمسة", "Root-cause analysis with the five whys", "مهم، لكن الاحتواء يسبقه لحماية العميل.", "Important, but containment comes first to protect the customer.")}),
"L05": dict(r=("تقييم ضبط العملية والطاقة الإنتاجية وتجربة إنتاج", "Assessing process control, capacity and a production trial"), o={
  "a": o("عينات أكثر عند الاعتماد من نفس الدفعة", "More samples at approval from the same batch", "عينات أكثر من نفس الدفعة لا تكشف أداء الإنتاج بكميات كبيرة.", "More samples from one batch say nothing about volume production."),
  "c": o("عينة ثانية من مصنع آخر للمورد", "A second sample from another of the supplier's plants", "لا تقيّم المصنع الذي سيورد فعلًا.", "It does not assess the plant that will actually supply."),
  "d": o("شهادة مطابقة موقعة من مدير جودة المورد", "A conformity certificate signed by the supplier's quality manager", "الشهادة لا تثبت قدرة العملية تحت الضغط.", "A certificate does not prove the process copes under volume.")}),
"L06": dict(o={
  "b": o("نعم، إذا كان حجم العينة وفق الجداول القياسية", "Yes, if the sample size follows the standard tables", "الجداول تحدد احتمالات القبول، لا ضمانًا.", "The tables set acceptance probabilities, not a guarantee."),
  "c": o("نعم، إذا كانت العينة أكبر من 10% من الدفعة", "Yes, if the sample is over 10% of the lot", "أي عينة أقل من الكل تترك احتمال عيوب.", "Any sample short of the whole lot leaves a chance of defects."),
  "d": o("نعم، تحت الفحص المشدد فقط", "Yes, under tightened inspection only", "المشدد يخفض الاحتمال ولا يلغيه.", "Tightened inspection lowers the chance; it does not remove it.")}),
"L07": dict(r=("القطعة الأولى من خط الإنتاج والقوالب الفعلية", "The first article comes from the real production line and tooling"), o={
  "a": o("لا فرق؛ مصطلحان لنفس الاختبار", "None; two names for the same test", "الفرق في مصدر القطعة.", "They differ in where the part comes from."),
  "b": o("العينة تُقاس بدقة أعلى من القطعة الأولى", "The sample is measured more precisely than the first article", "الدقة ليست الفرق.", "Precision is not the difference."),
  "c": o("القطعة الأولى تُصنع يدويًا قبل تجهيز القوالب", "The first article is made by hand before tooling is ready", "العكس؛ القطعة الأولى من القوالب الفعلية.", "The opposite; the first article comes from real tooling.")}),
"L08": dict(r=("التغييرات المحددة يُبلّغ عنها مسبقًا، والمنظمة تحكم على أثرها", "Defined changes are notified in advance; the organisation judges their impact"), o={
  "a": o("مقبول إذا لم تظهر عيوب بعد التغيير", "Acceptable if no defects appeared afterwards", "غياب العيوب لا يعني غياب الخطر.", "No defects yet does not mean no risk."),
  "b": o("التغييرات البسيطة يقررها المورد وحده وفق خبرته", "The supplier decides minor changes alone from experience", "تقدير الأثر حق المنظمة.", "Judging impact belongs to the customer organisation."),
  "c": o("يكفي أن يذكر المورد التغيير في الفاتورة التالية", "It is enough to mention the change on the next invoice", "الإبلاغ يجب أن يكون مسبقًا.", "Notice must come in advance.")}),
"L09": dict(r=("رسم سلسلة الإمداد حتى المستوى الثاني للمواد الحرجة", "Map the supply chain to tier two for critical materials"), o={
  "b": o("زيادة عدد الموردين المباشرين لكل مادة", "Adding more direct suppliers for each material", "قد يعتمدون كلهم على المورد الفرعي نفسه.", "They may all depend on the same sub-supplier."),
  "c": o("نقل الشراء إلى موزع كبير يتحمل المخاطر", "Buying through a large distributor that carries the risk", "الموزع لا يكشف الاعتماد الخفي.", "A distributor does not reveal the hidden dependency."),
  "d": o("حدث استثنائي لا يستدعي تغييرًا في النظام", "A one-off event that needs no change to the system", "تجاهل درس واضح.", "It ignores a clear lesson.")}),
"L10": dict(o={
  "a": o("استبداله سنويًا للحفاظ على المنافسة", "Replacing it every year to keep competition", "لا بديل له، والاستبدال يهدد الإمداد.", "There is no alternative, and switching threatens supply."),
  "b": o("طرح مناقصات متكررة للضغط على السعر", "Running repeated tenders to push the price down", "لا يوجد منافس حقيقي لقطعة خاصة.", "There is no real competitor for a special part."),
  "d": o("علاقة عقدية روتينية بمؤشرات أداء شهرية", "A routine contract relationship with monthly KPIs", "تناسب المواد البديلة الكثيرة لا الحرجة.", "It suits items with many alternatives, not critical ones.")}),
"SCN": dict(r=("اعتبار الإغلاقات غير فعالة: تحليل مشترك وتدقيق عملية وخطة تطوير، مع تأهيل مصدر ثانٍ", "Treat the closures as ineffective: joint root cause and process audit, a development plan, and a second source"), o={
  "a": o("استبعاد المورد فورًا وتحويل الطلبات لمورد جديد", "Disqualify the supplier at once and move orders to a new one", "يعرض الإمداد للخطر قبل تأهيل بديل.", "It risks supply before an alternative is qualified."),
  "b": o("إصدار طلب إجراء تصحيحي رابع بمهلة أقصر", "Issue a fourth corrective action request with a shorter deadline", "تكرار ما فشل ثلاث مرات.", "Repeating what failed three times."),
  "d": o("رفع فحص الاستلام إلى 100% بصفة دائمة", "Move permanently to 100% receiving inspection", "حل مكلف لا يعالج السبب.", "A costly stopgap that leaves the cause.")}),
"B01": dict(r=("أهمية ما يورده وأثره على السلامة والوظيفة", "The importance of what is supplied and its effect on safety and function"), o={
  "a": o("حجم المورد وعدد موظفيه", "The supplier's size and headcount", "الحجم لا يعكس المخاطر.", "Size does not reflect risk."),
  "b": o("قيمة العقد السنوية مع المورد", "The annual contract value with the supplier", "القيمة مهمة لكن الأثر على المنتج أهم.", "Value matters, but effect on the product matters more."),
  "c": o("المسافة بين المورد والمصنع", "The distance between supplier and plant", "عامل لوجستي فقط.", "A logistics factor only.")}),
"B02": dict(r=("تقييم القدرة وتدقيق وعينات معتمدة وتجربة إنتاج", "Capability assessment, audit, approved samples and a production trial"), o={
  "a": o("شهادة ISO 9001 سارية من جهة معتمدة", "A valid ISO 9001 certificate from an accredited body", "لا تكفي لمادة حرجة.", "Not enough for a critical material."),
  "b": o("استبيان تقييم ذاتي يملؤه المورد", "A self-assessment questionnaire the supplier fills in", "أداة أولية فقط.", "Only a first screen."),
  "c": o("عرض سعر تنافسي مع ضمان استبدال", "A competitive price with a replacement guarantee", "السعر لا يثبت القدرة.", "Price proves no capability.")}),
"B03": dict(r=("القدرة على توريد منتج مطابق باستمرار", "The ability to supply conforming product consistently"), o={
  "a": o("عينة واحدة مطابقة لكل المواصفات", "One sample meeting every specification", "عينة واحدة لا تثبت الاستمرار.", "One sample does not prove consistency."),
  "b": o("أقل سعر بين المتقدمين المؤهلين", "The lowest price among qualified bidders", "السعر ليس هدف التأهيل.", "Price is not what qualification proves."),
  "c": o("سمعة جيدة لدى عملاء آخرين في القطاع", "A good reputation with other customers in the sector", "السمعة لا تغني عن الدليل.", "Reputation is no substitute for evidence.")}),
"B04": dict(r=("المواصفة ونسختها، والخصائص الحرجة، والتغليف، والوثائق، والتتبع، والإبلاغ عن التغيير", "Spec and revision, critical characteristics, packaging, documents, traceability, change notice"), o={
  "a": o("الكمية وموعد التسليم المطلوب فقط", "The quantity and required delivery date only", "تنقص المتطلبات الفنية.", "The technical requirements are missing."),
  "b": o("شعار المنظمة وتعليمات وضع العلامات", "The organisation's logo and marking instructions", "جزء صغير من المتطلبات.", "A small part of the requirements."),
  "d": o("السعر وشروط الدفع والضمان", "Price, payment terms and warranty", "شروط تجارية لا متطلبات جودة.", "Commercial terms, not quality requirements.")}),
"B05": dict(r=("في نقل المتطلبات وضبط نسخ المواصفات للموردين", "In flowing down requirements and controlling spec revisions to suppliers"), o={
  "a": o("على المورد وحده لأنه لم يسأل عن آخر نسخة", "On the supplier alone, for not asking for the latest revision", "المنظمة مسؤولة عن إيصال المتطلب.", "The customer is responsible for sending the requirement."),
  "b": o("في قسم الشحن الذي استلم الدفعة", "In the shipping team that received the lot", "الشحن ليس مصدر الخلل.", "Shipping is not where it failed."),
  "c": o("في فحص الاستلام الذي لم يكتشف الخطأ", "In receiving inspection, which missed it", "الفحص خط دفاع أخير لا سبب جذري.", "Inspection is a last line, not the root cause.")}),
"B06": dict(r=("الاعتماد على شهادته مع تحقق دوري", "Rely on his certificate with periodic verification"), o={
  "a": o("فحص كامل لكل دفعة لضمان استمرار الجودة", "Full inspection of every lot to keep quality up", "هدر مع سجل ممتاز.", "Wasteful with an excellent record."),
  "c": o("فحص مشدد لأن طول فترة النجاح قد يسبب تراخيًا", "Tightened inspection, since long success may breed laxity", "لا دليل على خطر.", "No evidence of risk."),
  "d": o("إلغاء أي تحقق لأن الثقة قائمة", "Dropping all verification because trust exists", "التحقق الدوري يبقى ضروريًا.", "Periodic verification is still needed.")}),
"B07": dict(r=("الجودة والتسليم والاستجابة، وأحيانًا التكلفة والاستدامة", "Quality, delivery, responsiveness, sometimes cost and sustainability"), o={
  "b": o("السعر وشروط الدفع فقط", "Price and payment terms only", "يغيب الأداء الفعلي.", "Actual performance is missing."),
  "c": o("حجم المورد ونموه السنوي", "Supplier size and annual growth", "لا تقيس أداءه معك.", "They do not measure performance with you."),
  "d": o("قرب المورد وسرعة الشحن", "Proximity and shipping speed", "جزء من التسليم فقط.", "Only part of delivery.")}),
"B08": dict(r=("نسبة الرفض بالجزء في المليون والشكاوى", "Rejects in parts per million and complaints"), o={
  "b": o("عدد زيارات التدقيق المنفذة سنويًا", "The number of audit visits a year", "نشاط لا نتيجة.", "Activity, not a result."),
  "c": o("عدد شهادات الأيزو التي يحملها", "How many ISO certificates it holds", "لا تقيس جودة التوريد الفعلية.", "They do not measure actual supply quality."),
  "d": o("تقييم المشتري الشخصي للمورد", "The buyer's personal rating of the supplier", "رأي غير موضوعي.", "A subjective opinion.")}),
"B09": dict(r=("مناقشة البيانات والأسباب وخطط التحسين وقرارات التوزيع", "Discussing data, causes, improvement plans and allocation decisions"), o={
  "a": o("الحفاظ على علاقة ودية مع إدارة المورد", "Keeping a friendly relationship with supplier management", "فائدة جانبية لا الهدف.", "A side benefit, not the aim."),
  "b": o("تذكير المورد بالجزاءات التعاقدية", "Reminding the supplier of contract penalties", "التهديد لا يحسن الأداء.", "Threats do not improve performance."),
  "c": o("التفاوض على خصم سنوي", "Negotiating an annual discount", "المراجعة ليست للسعر وحده.", "The review is not only about price.")}),
"B10": dict(o={
  "b": o("كل الموردين بالتساوي لضمان العدالة", "All suppliers equally, for fairness", "الموارد محدودة وتُوجه حسب الأهمية.", "Resources are limited and go where they matter."),
  "c": o("الموردون الأرخص لرفع جودتهم", "The cheapest suppliers, to raise their quality", "السعر ليس معيار التطوير.", "Price is not the criterion for development."),
  "d": o("الموردون الجدد حتى يستقروا", "New suppliers until they settle", "قد يحتاجون متابعة، لا برنامج تطوير.", "They may need follow-up, not a development programme.")}),
"B11": dict(r=("خطة خروج منظمة تحمي استمرار الإمداد", "An orderly exit plan that protects supply"), o={
  "a": o("الاستمرار في برنامج التطوير سنة إضافية", "Continuing the development programme another year", "سنتان دون تحسن كافيتان للحكم.", "Two years without progress is enough to judge."),
  "b": o("قبول الوضع لأنه مورد استراتيجي", "Accepting the situation since it is strategic", "يترك خطرًا قائمًا.", "It leaves the risk in place."),
  "d": o("إنهاء العقد فورًا", "Ending the contract immediately", "يهدد الإمداد دون بديل جاهز.", "It threatens supply with no alternative ready.")}),
"B12": dict(r=("اعتماد مشروط بخطة ضبط وفحص معزز لأول الدفعات", "Conditional approval with a control plan and enhanced first-lot inspection"), o={
  "b": o("اعتماد كامل لأن المعدات حديثة", "Full approval since the machines are modern", "المعدات لا تعوض غياب الضبط.", "Machines do not make up for missing control."),
  "c": o("رفض نهائي للمورد", "Final rejection of the supplier", "قسوة زائدة لفجوة قابلة للعلاج.", "Too harsh for a gap that can be fixed."),
  "d": o("تأجيل القرار حتى الزيارة التالية", "Deferring the decision to the next visit", "التقييم يجب أن ينتهي بقرار.", "An assessment should end in a decision.")}),
"B13": dict(o={
  "b": o("انطباع فريق التقييم عن المورد", "The assessment team's impression of the supplier", "الانطباع غير موثق ولا قابل للمتابعة.", "An impression is not recorded or traceable."),
  "c": o("تقرير مفصل بالملاحظات دون توصية", "A detailed report of findings with no recommendation", "التقرير دون قرار لا يوجه الشراء.", "A report without a decision does not guide buying."),
  "d": o("صور للمعدات وخطوط الإنتاج", "Photos of equipment and production lines", "أدلة جزئية لا قرار.", "Partial evidence, not a decision.")}),
"B14": dict(r=("تعثره يهدد استمرار الإمداد", "His failure threatens continuity of supply"), o={
  "a": o("لمعرفة قدرته على منح خصومات أكبر", "To gauge how much discount he can give", "ليس الغرض.", "Not the purpose."),
  "b": o("لأن المواصفات تشترط ذلك لكل مورد", "Because standards require it for every supplier", "يُطلب حسب الخطر لا لكل مورد.", "It depends on risk, not every supplier."),
  "d": o("لاستخدامه ورقة ضغط في التفاوض", "To use it as leverage in negotiation", "ليس الغرض المهني.", "Not the professional purpose.")}),
"B15": dict(r=("كيف يدير جودة مورديه ويضبطها", "How he manages and controls their quality"), o={
  "b": o("أسماء الموردين وعناوينهم فقط", "Their names and addresses only", "لا يكشف الضبط.", "It reveals nothing about control."),
  "c": o("نسبة ما يشتريه منهم من إجمالي مشترياته", "Their share of his total purchases", "معلومة تجارية لا رقابية.", "Commercial, not control information."),
  "d": o("أسعارهم مقارنة بالسوق", "Their prices against the market", "لا علاقة لها بالجودة.", "Unrelated to quality.")}),
"B16": dict(r=("رفض الدفعة وإبلاغ المورد والتحول للفحص المشدد", "Reject the lot, inform the supplier, switch to tightened"), o={
  "a": o("قبول الدفعة لأن العيبين ضمن هامش بسيط", "Accept the lot since two defects are a small margin", "الخطة تقول رفض عند عيبين.", "The plan says reject at two."),
  "c": o("قبولها مع خصم على السعر", "Accept it with a price discount", "يكسر خطة المعاينة.", "It breaks the sampling plan."),
  "d": o("إعادة سحب عينة ثانية للتأكد", "Draw a second sample to confirm", "إعادة المعاينة حتى النجاح تلغي الخطة.", "Resampling until it passes voids the plan.")}),
"B17": dict(r=("يلغي خطة المعاينة ويقبل دفعات سيئة", "It voids the sampling plan and accepts bad lots"), o={
  "a": o("دقة أعلى لأن عينات أكثر فُحصت", "More accuracy, since more samples were checked", "الدقة لا تأتي بالتكرار حتى النجاح.", "Repeating until it passes adds no accuracy."),
  "b": o("كفاءة لأنها تقلل الرفض غير الضروري", "Efficiency, since it cuts needless rejects", "تقبل دفعات معيبة.", "It accepts bad lots."),
  "d": o("حرص زائد يؤخر الاستلام فقط", "Extra care that only delays receipt", "المشكلة أكبر من التأخير.", "The problem is bigger than delay.")}),
"B18": dict(r=("عادي، ثم مشدد بعد الرفض، ومخفف بعد سلسلة جيدة", "Normal; tightened after rejects; reduced after a good run"), o={
  "a": o("تغيير المورد بعد أي دفعة مرفوضة", "Changing supplier after any rejected lot", "ليس هذا معنى التبديل في المعاينة.", "Not what switching means in sampling."),
  "c": o("تبديل المفتشين لتقليل التحيز", "Rotating inspectors to reduce bias", "ممارسة أخرى غير قواعد التبديل.", "A different practice from switching rules."),
  "d": o("تغيير حجم الدفعة لتسهيل الفحص", "Changing lot size to ease inspection", "ليس التبديل.", "Not switching.")}),
"B19": dict(r=("لا؛ يُطلب ضمان عملية لدى المورد أو فحص كامل", "No; require supplier process assurance or full inspection"), o={
  "a": o("لا فحص لأن المورد معتمد", "No inspection, since the supplier is approved", "قطعة سلامة لا تُترك بلا ضمان.", "A safety part is never left unassured."),
  "c": o("نعم، المعاينة الإحصائية كافية لأي قطعة", "Yes, statistical sampling suits any part", "المعاينة تقبل نسبة عيوب لا تُقبل في السلامة.", "Sampling accepts a defect rate safety cannot."),
  "d": o("نعم، مع عينة أكبر ومستوى قبول أدق", "Yes, with a bigger sample and a tighter acceptance level", "يقلل الخطر ولا يلغيه.", "It lowers risk but does not remove it.")}),
"B20": dict(r=("احتمال قبول الدفعات عند نسب عيوب مختلفة", "The probability of accepting lots at different defect rates"), o={
  "a": o("نسبة العيوب المتوقعة في إنتاج المورد", "The defect rate expected from the supplier", "يعرض أداء الخطة لا المورد.", "It shows the plan's behaviour, not the supplier's."),
  "b": o("زمن الفحص لكل حجم عينة", "Inspection time per sample size", "ليس هذا.", "Not this."),
  "c": o("تكلفة الفحص مقابل تكلفة العيوب", "Inspection cost against defect cost", "تحليل اقتصادي مختلف.", "A different economic analysis.")}),
"B21": dict(r=("إصلاحهما وإعادة الاعتماد قبل الإنتاج وتتبع رقم التجويف", "Fix them, re-approve before production and trace cavity numbers"), o={
  "a": o("فرز دائم لقطع التجويفين المعيبين", "Permanent sorting of parts from the two cavities", "حل مكلف لا يعالج السبب.", "A costly fix that leaves the cause."),
  "b": o("سد التجويفين والإنتاج بستة فقط دون إبلاغ", "Blocking the two cavities and running six without notice", "تغيير يحتاج إبلاغًا واعتمادًا.", "A change that needs notice and approval."),
  "d": o("قبول الإنتاج لأن 75% من التجويفات مطابقة", "Accepting production since 75% of cavities conform", "يقبل قطعًا معيبة.", "It accepts nonconforming parts.")}),
"B22": dict(r=("تغيير جوهري لم يتبعه إعادة اعتماد القطعة الأولى", "A significant change with no first-article re-approval"), o={
  "a": o("لا فجوة؛ نقل الإنتاج قرار داخلي للمورد", "No gap; moving production is the supplier's own decision", "تغيير الموقع يتطلب إبلاغًا واعتمادًا.", "A site change needs notice and re-approval."),
  "b": o("ضعف تدريب العاملين في المصنع الجديد فقط", "Only poor training at the new plant", "عرض، والفجوة في ضبط التغيير.", "A symptom; the gap is change control."),
  "c": o("خطأ في نقل القوالب إلى المصنع الجديد", "An error moving the tooling to the new plant", "سبب محتمل لكنه يعود لغياب إعادة الاعتماد.", "A possible cause, but the gap is the missing re-approval.")}),
"B23": dict(r=("قياس كامل لكل الخصائص مع الشهادات والاختبارات", "Full measurement of all characteristics, with certificates and tests"), o={
  "a": o("السعر وشروط التوريد المتفق عليها", "The agreed price and supply terms", "ليست محتوى فنيًا.", "Not technical content."),
  "b": o("تقييم المورد لجودة قطعته", "The supplier's own view of the part's quality", "رأي دون قياس.", "An opinion without measurement."),
  "d": o("قياس الخصائص الحرجة فقط مع صورة القطعة", "Measuring critical characteristics only, with a photo", "القطعة الأولى تقيس كل الخصائص.", "A first article measures every characteristic.")}),
"B24": dict(o={
  "a": o("تغيير شعار المورد على التغليف", "A new supplier logo on the packaging", "لا يؤثر على المنتج.", "It does not affect the product."),
  "b": o("زيادة سعر القطعة", "A rise in the part's price", "تغيير تجاري لا فني.", "A commercial change, not a technical one."),
  "d": o("تعيين مدير مبيعات جديد لدى المورد", "A new sales manager at the supplier", "لا يؤثر على العملية.", "It does not affect the process.")}),
"B25": dict(r=("بند تعاقدي، وطلب تغيير، وتقييم أثر، ومراجعة، وفحص معزز", "Contract clause, change request, impact assessment, review and enhanced inspection"), o={
  "a": o("اتصال هاتفي من المورد قبل الشحن", "A phone call from the supplier before shipping", "غير موثق ولا يسمح بالتقييم.", "Unrecorded, with no room to assess."),
  "b": o("إشعار شفهي من المورد يكفي", "A verbal notice from the supplier is enough", "يحتاج توثيقًا وتقييمًا.", "It needs recording and assessment."),
  "d": o("الاعتماد على شهادة المورد لضبط التغيير", "Relying on the supplier's certificate to control change", "الشهادة لا تحكم تغييرات منتجك.", "The certificate does not govern changes to your part.")}),
"B26": dict(r=("قائمة تغييرات إلزامية في العقد، وفحص لون إضافي، ومراجعة باقي الموردين", "A mandatory change list in the contract, extra colour checks and reviewing other suppliers"), o={
  "a": o("خطاب إنذار للمورد فقط", "A warning letter to the supplier only", "لا يمنع التكرار.", "It does not prevent recurrence."),
  "b": o("استبدال المورد فورًا", "Replacing the supplier at once", "يعالج موردًا ويترك الثغرة في النظام.", "It deals with one supplier and leaves the system gap."),
  "c": o("خصم على الدفعات المتأثرة", "A discount on the affected lots", "تعويض لا علاج.", "Compensation, not a fix.")}),
"B27": dict(r=("لكشف أي أثر للتغيير قبل الإنتاج أو العميل", "To catch any effect of the change before production or the customer"), o={
  "a": o("لتأخير الاستلام حتى يكتمل التقييم الورقي", "To hold receipt until paperwork is done", "ليس الغرض.", "Not the purpose."),
  "c": o("عقوبة للمورد على إجراء التغيير", "A penalty on the supplier for changing", "ليس عقابًا.", "It is not a penalty."),
  "d": o("لتعويض ضعف فحص المورد الداخلي", "To make up for the supplier's weak inspection", "السبب هو التغيير لا ضعف المورد.", "The reason is the change, not a weak supplier.")}),
"B28": dict(r=("مخالفة جسيمة تؤثر على تقييم المورد", "A serious breach that affects the supplier rating"), o={
  "a": o("أمر عادي إذا لم تظهر مشكلات", "Routine if no problems appeared", "الخطر قائم حتى دون مشكلات ظاهرة.", "The risk stands even with no visible problem."),
  "b": o("يُكتفى بتذكير شفهي في الاجتماع التالي", "A verbal reminder at the next meeting is enough", "أخف من جسامة المخالفة.", "Too light for the breach."),
  "c": o("يُقبل إذا قدم المورد مبررًا مقنعًا", "Accepted if the supplier gives a good reason", "الإبلاغ المسبق شرط لا يُستثنى.", "Advance notice is a firm requirement.")}),
"B29": dict(o={
  "a": o("مخزون أمان لمادة حرجة", "Safety stock for a critical material", "أداة تخفيف لا خطر.", "A mitigation, not a risk."),
  "b": o("عقد طويل الأجل مع مورد مستقر", "A long contract with a stable supplier", "يقلل المخاطر غالبًا.", "Usually lowers risk."),
  "d": o("مورد بديل مؤهل وجاهز", "A qualified alternative supplier ready to use", "أداة تخفيف لا خطر.", "A mitigation, not a risk.")}),
"B30": dict(r=("مخزون أمان، وتأهيل شريحة بديلة، ومراقبة أزمنة التوريد", "Safety stock, validating an alternative chip and watching lead times"), o={
  "a": o("الاعتماد على تعهد المورد بخطة طوارئ", "Relying on the supplier's contingency promise", "لا يحمي من كارثة في الموقع.", "It does not protect against a site disaster."),
  "b": o("زيادة المخزون إلى سنة كاملة", "Raising stock to a full year", "مكلف ولا يحل الاعتماد.", "Costly and leaves the dependency."),
  "c": o("تأمين ضد انقطاع الإمداد فقط", "Supply-interruption insurance only", "يعوض ماليًا ولا يحفظ الإنتاج.", "It pays out but does not keep production running.")}),
"B31": dict(r=("طول أزمنة التوريد وطلبات دفع مقدم غير معتادة", "Lengthening lead times and unusual advance-payment requests"), o={
  "b": o("زيارة ودية من إدارة المورد", "A friendly visit from supplier management", "لا تدل على ضعف.", "No sign of weakness."),
  "c": o("تغيير شعار المورد وهويته", "A new supplier logo and branding", "لا علاقة له بالاستقرار.", "Unrelated to stability."),
  "d": o("عرض خصم كبير على الطلبات الكبيرة", "A big discount offer on large orders", "قد يكون تجاريًا عاديًا.", "May be normal business.")}),
"B32": dict(r=("لا يغطي الانقطاع الطويل ويحمل تكلفة دون علاج جذري", "It does not cover long outages and costs money with no root fix"), o={
  "a": o("مكلف جدًا مقارنة بالتأمين", "Very costly compared with insurance", "المشكلة أعمق من التكلفة.", "The problem goes beyond cost."),
  "c": o("لا مشكلة؛ المخزون يغطي أي انقطاع", "No problem; stock covers any outage", "لا يغطي الانقطاع الطويل.", "It does not cover a long outage."),
  "d": o("المخزون يحتاج مساحة تخزين أكبر فقط", "Stock just needs more storage space", "ليست المشكلة الأساسية.", "Not the main problem.")}),
"B33": dict(r=("الأثر على الأعمال وصعوبة الاستبدال", "Business impact and difficulty of replacement"), o={
  "a": o("سعر الوحدة وحجم الإنفاق", "Unit price and spend", "جزء من الأثر فقط.", "Only part of the impact."),
  "b": o("الموقع الجغرافي للمورد", "The supplier's location", "عامل لوجستي.", "A logistics factor."),
  "d": o("حجم المورد وعمره في السوق", "The supplier's size and years in business", "لا يحدد الأهمية لك.", "It does not set importance to you.")}),
"B34": dict(r=("علاقة روتينية تُدار بكفاءة بالعقد والمؤشرات", "Routine, managed efficiently by contract and KPIs"), o={
  "b": o("شراكة استراتيجية لضمان الأسعار", "A strategic partnership to lock prices", "مبالغة لمادة بدائلها كثيرة.", "Overkill for an item with many alternatives."),
  "c": o("برنامج تطوير مكثف لرفع الجودة", "An intensive development programme to raise quality", "هدر للموارد.", "A waste of resources."),
  "d": o("اجتماعات قيادة ربعية لمتابعة الأداء", "Quarterly leadership meetings to follow performance", "أكثر من اللازم.", "More than needed.")}),
"B35": dict(r=("فقدان الاستقرار والتعلم المشترك وأولوية الإمداد", "Lost stability, shared learning and supply priority"), o={
  "a": o("جودة أفضل بسبب المنافسة المستمرة", "Better quality through constant competition", "التبديل المستمر يضر الجودة غالبًا.", "Constant switching usually harms quality."),
  "c": o("وفورات مضمونة كل سنة", "Guaranteed savings every year", "قد تختفي مع تكاليف التأهيل والمشكلات.", "They may vanish with qualification costs and problems."),
  "d": o("مرونة أكبر في التفاوض على الشروط", "More flexibility to negotiate terms", "على حساب العلاقة والاستقرار.", "At the cost of the relationship and stability.")}),
"B36": dict(r=("لا؛ شفافية ومساءلة متبادلة", "No; mutual transparency and accountability"), o={
  "a": o("أحيانًا، عند الحاجة للحفاظ على العلاقة", "Sometimes, when the relationship needs protecting", "المساءلة لا تتغير.", "Accountability does not change."),
  "b": o("يعتمد على حجم المشتريات من المورد", "It depends on how much is bought", "ليس معيارًا.", "Not a criterion."),
  "d": o("نعم، التسامح أساس الشراكة", "Yes, tolerance is the basis of partnership", "الشراكة لا تعني التساهل.", "Partnership is not leniency.")}),
"B37": dict(r=("مشروع مشترك لتخفيف وزن العبوة بوفورات مشتركة", "A joint project to cut pack weight with shared savings"), o={
  "a": o("تقليل التواصل لتجنب الاعتماد المتبادل", "Less contact to avoid mutual dependence", "عكس الشراكة.", "The opposite of partnership."),
  "c": o("مناقصة شهرية للحصول على أفضل سعر", "A monthly tender for the best price", "علاقة تنافسية لا شراكة.", "A competitive, not a partner, relationship."),
  "d": o("تقييم أداء شهري مع جزاءات", "Monthly scoring with penalties", "رقابة لا شراكة.", "Control, not partnership.")}),
"B38": dict(r=("لا؛ يلزم تقييم الخصائص الحرجة وعينات وتجربة", "No; critical characteristics, samples and a trial are needed"), o={
  "a": o("نعم، إذا كانت الشهادة صادرة خلال آخر سنة", "Yes, if issued within the last year", "الحداثة لا تغطي متطلباتك.", "Being recent does not cover your requirements."),
  "b": o("نعم، مع زيارة تعارف قصيرة", "Yes, with a short introductory visit", "غير كافٍ لمادة حرجة.", "Not enough for a critical material."),
  "d": o("نعم، إذا كانت الجهة المانحة معتمدة دوليًا", "Yes, if the body is internationally accredited", "لا يثبت قدرة المادة.", "It does not prove the material's capability.")}),
"B39": dict(r=("لتمكين التحقق من عمليات المورد عند الحاجة", "To allow checking the supplier's processes when needed"), o={
  "b": o("لإظهار الجدية أمام الإدارة العليا", "To show seriousness to top management", "ليس الغرض.", "Not the purpose."),
  "c": o("للحصول على سعر أفضل في التفاوض", "To get a better price in negotiation", "لا علاقة له.", "Unrelated."),
  "d": o("لتهديد المورد عند التأخير", "To threaten the supplier over delays", "ليس الغرض.", "Not the purpose.")}),
"B40": dict(r=("في خطة تحسين وقرارات توزيع الطلبات", "In an improvement plan and order-allocation decisions"), o={
  "a": o("لا يُستخدم إلا عند التجديد السنوي", "Used only at annual renewal", "يُستخدم باستمرار.", "It is used continuously."),
  "c": o("يُحفظ في ملف المورد للتدقيق", "Filed in the supplier file for audit", "الحفظ دون استخدام بلا قيمة.", "Filing without use has no value."),
  "d": o("يُرسل للمورد دون مناقشة", "Sent to the supplier without discussion", "يفقد فرصة التحسين المشترك.", "It loses the chance to improve together.")}),
"B41": dict(r=("تدريب، ومشروعات مشتركة، ومشاركة بيانات، ودعم فني", "Training, joint projects, data sharing and technical support"), o={
  "b": o("خفض الأسعار مقابل زيادة الكميات", "Price cuts in return for higher volumes", "اتفاق تجاري لا تطوير.", "A commercial deal, not development."),
  "c": o("زيارات اجتماعية دورية", "Regular social visits", "لا تطور القدرة.", "They do not build capability."),
  "d": o("تشديد فحص الاستلام", "Tighter receiving inspection", "رقابة لا تطوير.", "Control, not development.")}),
"B42": dict(r=("لإثبات القدرة بقوالب وكميات الإنتاج الفعلية", "To prove capability with real tooling and volumes"), o={
  "a": o("لتأخير الطلب الأول حتى تكتمل الوثائق", "To delay the first order until documents are complete", "ليس الغرض.", "Not the purpose."),
  "b": o("لتقليل كمية الطلب الأول", "To shrink the first order", "ليس الغرض.", "Not the purpose."),
  "c": o("للتحقق من أن العينات المعتمدة مطابقة للرسم", "To check the approved samples match the drawing", "هذا تم عند اعتماد العينات.", "That was done at sample approval.")}),
"B43": dict(r=("العودة إلى الفحص العادي", "Return to normal inspection"), o={
  "a": o("إلغاء الفحص لأن الأداء تحسن", "Stopping inspection since performance improved", "يعود للعادي لا يلغي.", "It returns to normal, not to none."),
  "b": o("التحول مباشرة للفحص المخفف", "Moving straight to reduced inspection", "المخفف يحتاج سلسلة جيدة تحت العادي.", "Reduced needs a good run under normal first."),
  "d": o("البقاء على المشدد حتى نهاية العقد", "Staying on tightened until the contract ends", "قواعد التبديل تعيده للعادي.", "Switching rules return it to normal.")}),
"B44": dict(o={
  "a": o("تخفيض السعر لتعويض فترة التوقف", "A price cut to make up for the stoppage", "لا يثبت قدرة العملية.", "It proves nothing about the process."),
  "c": o("معاينة عادية لأول دفعة", "Normal sampling of the first lot", "التوقف الطويل يتطلب إعادة اعتماد.", "A long stop needs re-approval."),
  "d": o("خطاب تأكيد من المورد بجاهزيته", "A letter from the supplier confirming readiness", "تأكيد دون دليل.", "A claim without evidence.")}),
"B45": dict(r=("إبلاغ مسبق، وتقييم، ومراجعة، وربما إعادة اعتماد", "Advance notice, assessment, review and possibly re-approval"), o={
  "a": o("موافقة شفهية من مهندس الجودة", "A verbal OK from the quality engineer", "غير موثقة ولا مقيّمة.", "Unrecorded and unassessed."),
  "c": o("موافقة المشتري على العرض", "Our buyer's approval of the offer", "قرار تجاري لا تقييم جودة.", "A commercial, not a quality, decision."),
  "d": o("إبلاغ بعد التنفيذ مع تقرير فحص", "Notice after the fact with an inspection report", "الإبلاغ يجب أن يسبق التغيير.", "Notice must come before the change.")}),
"B46": dict(r=("المستوى الثاني على الأقل", "At least tier two"), o={
  "a": o("العملاء النهائيون فقط", "End customers only", "لا علاقة له بالإمداد.", "Unrelated to supply."),
  "c": o("الموردون المباشرون فقط", "Direct suppliers only", "يخفي الاعتماد المشترك.", "It hides shared dependencies."),
  "d": o("كل المستويات حتى المواد الخام لكل مادة", "Every tier down to raw materials for every item", "مبالغ فيه لغير الحرجة.", "Excessive for non-critical items.")}),
"B47": dict(r=("تخطيط أفضل للطاقة وإمداد أكثر استقرارًا", "Better capacity planning and steadier supply"), o={
  "a": o("الضغط على المورد لخفض السعر", "Pressing the supplier on price", "ليس الغرض.", "Not the purpose."),
  "b": o("كشف أسرار المنظمة للمنافسين", "Revealing company secrets to competitors", "يُدار بالسرية التعاقدية.", "Handled by confidentiality terms."),
  "c": o("نقل مسؤولية المخزون كاملًا للمورد", "Moving all stock responsibility to the supplier", "ليس الفائدة الأساسية.", "Not the main benefit.")}),
"B48": dict(r=("بسيط: شهادة أو استبيان مع متابعة الأداء", "Simple: certificate or questionnaire plus performance monitoring"), o={
  "a": o("دراسة قدرة عملية كاملة", "A full process capability study", "مبالغة لمواد عامة.", "Overkill for general items."),
  "c": o("تدقيق كامل في موقع المورد", "A full on-site audit", "مبالغة.", "Overkill."),
  "d": o("اعتماد قطعة أولى", "First-article approval", "لا يناسب مواد عامة.", "Not suited to general items.")}),
"B49": dict(o={
  "a": o("المسافة بين المورد والمستودع", "Distance from supplier to warehouse", "ليس مؤشر أداء.", "Not a performance measure."),
  "b": o("عدد الفواتير الشهرية", "Number of invoices a month", "ليس مؤشر تسليم.", "Not a delivery measure."),
  "d": o("عدد الشاحنات المستخدمة", "Number of trucks used", "مدخل لا نتيجة.", "An input, not a result.")}),
"B50": dict(o={
  "b": o("في أوقات ضغط العمل في المستودع", "When the warehouse is busy", "ليس معيارًا.", "Not a criterion."),
  "c": o("عندما يطلب المورد ذلك", "When the supplier asks", "القرار للمنظمة وفق القواعد.", "The customer decides by the rules."),
  "d": o("تحت ضغط الإنتاج لتسريع الاستلام", "Under production pressure to speed receipt", "الضغط ليس سببًا مقبولًا.", "Pressure is not a valid reason.")}),
"B51": dict(o={
  "b": o("الفاتورة التجارية وقائمة التعبئة", "The commercial invoice and packing list", "لا تثبت الجودة.", "They prove nothing about quality."),
  "c": o("كتالوج المنتج من المورد", "The supplier's product catalogue", "لا يخص الدفعة.", "Not specific to the lot."),
  "d": o("صحيفة بيانات السلامة العامة فقط", "The general safety data sheet only", "مهمة للسلامة لا لجودة الدفعة.", "Important for safety, not lot quality.")}),
"B52": dict(r=("تطوير مشترك مع العمل على بديل مؤهل", "Joint development while working on a qualified alternative"), o={
  "a": o("جزاءات تعاقدية حتى يتحسن", "Contract penalties until it improves", "لا تبني القدرة.", "They build no capability."),
  "c": o("إنهاء العقد والبحث عن بديل", "Ending the contract and looking for another", "لا بديل جاهز.", "No alternative is ready."),
  "d": o("قبول الأداء المتوسط لأنه المورد الوحيد", "Accepting average performance as the only source", "يترك الخطر قائمًا.", "It leaves the risk standing.")}),
"B53": dict(r=("استبيان، وزيارة أو تدقيق، وعينات، وتجربة", "Questionnaire, visit or audit, samples and a trial"), o={
  "a": o("موقع المورد ومراجعاته على الإنترنت", "The supplier's website and online reviews", "مصدر غير موثوق.", "Not a reliable source."),
  "b": o("رأي زميل تعامل مع المورد سابقًا", "A colleague who dealt with the supplier before", "رأي لا دليل.", "Opinion, not evidence."),
  "c": o("عرض السعر وشروط الضمان", "The quote and warranty terms", "لا يقيس القدرة.", "It does not measure capability.")}),
"B54": dict(r=("للتأكد أن العملية تنتجها باستمرار، لا مرة واحدة", "To confirm the process makes them consistently, not once"), o={
  "b": o("لتحسين مظهر تقرير القطعة الأولى", "To improve the look of the first-article report", "ليس الغرض.", "Not the purpose."),
  "c": o("لإثبات أن القطعة الأولى مطابقة للرسم", "To prove the first part matches the drawing", "هذا هدف قياس القطعة الأولى نفسها.", "That is what measuring the first article itself does."),
  "d": o("لتبرير سعر أعلى للمورد", "To justify a higher price for the supplier", "ليس الغرض.", "Not the purpose.")}),
"B55": dict(r=("التأكد أن كل الموردين يعرفون متطلب الإبلاغ ويطبقونه", "Confirm all suppliers know and apply the notice requirement"), o={
  "a": o("معاقبة المورد المخالف وحده", "Penalising the offending supplier only", "لا يعمم الدرس.", "It does not spread the lesson."),
  "b": o("تشديد الفحص على هذا المورد فقط", "Tightening inspection on this supplier only", "يعالج موردًا واحدًا.", "It treats one supplier only."),
  "c": o("استبدال كل الموردين", "Replacing all suppliers", "مبالغة غير عملية.", "An impractical overreaction.")}),
"B56": dict(r=("تأهيل مادة أو قطعة بديلة في التصميم", "Validating an alternative material or part in the design"), o={
  "a": o("مخزون إضافي لثلاثة أشهر", "Three extra months of stock", "حل مؤقت.", "A temporary fix."),
  "b": o("الاعتماد على علاقة طويلة مع المورد", "Relying on a long relationship with the supplier", "لا يحمي من الانقطاع.", "It does not protect against outages."),
  "c": o("مضاعفة مخزون الأمان", "Doubling safety stock", "مكلف ولا يعالج الاعتماد.", "Costly and leaves the dependency.")}),
"B57": dict(r=("أسعار أكثر استقرارًا، وعيوب أقل، وأولوية عند النقص", "Steadier prices, fewer defects and priority in shortages"), o={
  "a": o("اعتمادية أقل بسبب الاعتماد المتبادل", "Less reliability because of mutual dependence", "عكس النتيجة المعتادة.", "The opposite of the usual result."),
  "c": o("أسعار أعلى مقابل خدمة أفضل", "Higher prices for better service", "ليس الناتج المعتاد.", "Not the usual outcome."),
  "d": o("لا أثر ملموس على الأداء", "No visible effect on performance", "الشراكات الناجحة لها أثر.", "Successful partnerships show results.")}),
"B58": dict(r=("سرعة الرد وجودة الإجراء التصحيحي", "Reply speed and corrective-action quality"), o={
  "a": o("سعر الوحدة مقارنة بالسوق", "Unit price against the market", "مؤشر تكلفة.", "A cost measure."),
  "b": o("قرب موقع المورد", "The supplier's proximity", "لا يقيس الاستجابة.", "It does not measure responsiveness."),
  "d": o("عدد موظفي خدمة العملاء لدى المورد", "The supplier's customer-service headcount", "مدخل لا أداء.", "An input, not performance.")}),
"B59": dict(r=("الجودة تُبنى في عملية المورد ولا تُفحص عند الاستلام", "Quality is built into the supplier's process, not inspected in at receipt"), o={
  "a": o("لأن العينات مكلفة في الوقت والمال", "Because samples cost time and money", "سبب ثانوي.", "A secondary reason."),
  "c": o("لأن المعاينة غير معترف بها في المواصفات", "Because standards do not recognise sampling", "غير صحيح.", "Not true."),
  "d": o("لأن الفحص يؤخر الإنتاج", "Because inspection delays production", "سبب ثانوي.", "A secondary reason.")}),
"B60": dict(r=("نعم، بعد تحقيق الشروط في المدة المحددة", "Yes, once the conditions are met in the set time"), o={
  "b": o("لا، الاعتماد المشروط نهائي", "No, conditional approval is final", "الشروط تعني مراجعة.", "Conditions imply review."),
  "c": o("فقط عند ورود شكوى من العميل", "Only when a customer complains", "متأخر جدًا.", "Too late."),
  "d": o("عند التجديد السنوي العادي", "At the normal annual renewal", "يُراجع عند انتهاء مهلة الشروط.", "It is reviewed when the conditions' deadline ends.")}),
}

# Second pass: in these items the right answer was still the longest option, so one wrong option gets a fuller,
# equally plausible wording (text only; its reason stays as above).
LONGER = {
"L01": ("d", "تكلفة التحقق من كل شهادة لدى جهة الاعتماد أعلى من الفائدة التي تعود منها", "Checking each certificate with the certification body costs more than the value it brings"),
"L02": ("c", "زيادة الفحص احتياطًا، لأن طول سجل النجاح قد يخفي تراخيًا لا تكشفه البيانات", "Increasing inspection, since a long clean record may hide laxity the data does not show"),
"L04": ("d", "تحليل السبب الجذري بطريقة الأسباب الخمسة قبل أي إجراء آخر حتى لا يتكرر العيب", "Root-cause analysis with the five whys before any other step, so the defect does not recur"),
"SCN": ("b", "إصدار طلب إجراء تصحيحي رابع بمهلة أقصر، مع تحذير مكتوب بأن الإخفاق التالي يعني الاستبعاد من قائمة الموردين", "Issue a fourth corrective action request with a shorter deadline and a written warning that the next failure means removal from the list"),
"L06": ("b", "نعم، إذا كان حجم العينة ومستوى القبول وفق الجداول القياسية المعتمدة", "Yes, if sample size and acceptance level follow the standard tables"),
"L07": ("c", "القطعة الأولى تُصنع يدويًا قبل تجهيز القوالب لتأكيد التصميم قبل الاستثمار فيها", "The first article is made by hand before tooling, to confirm the design before investing in it"),
"L08": ("b", "التغييرات البسيطة يقررها المورد وحده وفق خبرته، والجوهرية فقط تحتاج موافقة مسبقة من المنظمة", "The supplier decides minor changes alone from experience; only major ones need the customer's prior approval"),
"B01": ("b", "قيمة العقد السنوية مع المورد ونسبتها من إجمالي الإنفاق على المشتريات", "The annual contract value and its share of total purchasing spend"),
"B02": ("a", "شهادة ISO 9001 سارية من جهة معتمدة مع آخر تقرير تدقيق خارجي", "A valid ISO 9001 certificate from an accredited body with the latest external audit report"),
"B04": ("d", "السعر وشروط الدفع والضمان ومدة التوريد وغرامات التأخير المتفق عليها في العقد", "Price, payment terms, warranty, lead time and the late-delivery penalties agreed in the contract"),
"B05": ("c", "في فحص الاستلام الذي كان يجب أن يكتشف الخطأ قبل دخول الدفعة إلى الإنتاج", "In receiving inspection, which should have caught it before the lot went into production"),
"B07": ("c", "حجم المورد ونموه السنوي واستقراره المالي وحصته في السوق", "Supplier size, annual growth, financial stability and market share"),
"B09": ("b", "تذكير المورد بالجزاءات التعاقدية ومراجعة ما طُبق منها خلال الفترة", "Reminding the supplier of contract penalties and reviewing those applied in the period"),
"B10": ("d", "الموردون الجدد حتى يستقروا ويثبتوا أداءهم لمدة سنة على الأقل", "New suppliers until they settle and show a year of steady performance"),
"B12": ("d", "تأجيل القرار حتى الزيارة التالية بعد أن يوثق المورد إجراءات ضبط العملية", "Defer the decision to the next visit once the supplier documents process control"),
"B16": ("d", "سحب عينة ثانية بنفس الحجم للتأكد قبل اتخاذ قرار الرفض", "Draw a second sample of the same size to confirm before rejecting"),
"B18": ("c", "تبديل المفتشين بين خطوط الاستلام دوريًا لتقليل التحيز في الحكم", "Rotating inspectors across receiving lines to reduce bias in judgement"),
"B20": ("c", "المقارنة بين تكلفة الفحص وتكلفة العيوب المتسربة عند كل حجم عينة", "Comparing inspection cost with escaped-defect cost at each sample size"),
"B23": ("d", "قياس الخصائص الحرجة فقط مع صورة القطعة وشهادة مطابقة المادة", "Measuring critical characteristics only, with a photo and a material certificate"),
"B25": ("d", "الاعتماد على شهادة المورد ونظام ضبط التغيير الداخلي لديه بدلًا من بند خاص في العقد", "Relying on the supplier's certificate and internal change control instead of a contract clause"),
"B26": ("b", "استبدال المورد فورًا بمورد آخر معتمد وإبلاغ باقي الموردين بسبب الاستبعاد", "Replacing the supplier at once and telling the others why it was removed"),
"B27": ("d", "لتعويض ضعف فحص المورد الداخلي حتى يثبت أن نظامه يكتشف الانحرافات", "To make up for the supplier's weak inspection until it shows it catches deviations"),
"B30": ("b", "زيادة المخزون من الشريحة إلى ما يكفي سنة كاملة من الإنتاج", "Raising stock of the chip to a full year of production"),
"B31": ("d", "عرض خصم كبير على الطلبات الكبيرة مع طلب التزام بكميات سنوية", "A big discount on large orders with a request for an annual volume commitment"),
"B32": ("a", "مكلف جدًا مقارنة بالتأمين ضد انقطاع الإمداد لنفس الفترة", "Very costly compared with supply-interruption insurance for the same period"),
"B33": ("d", "حجم المورد وعمره في السوق ومدى انتشاره الجغرافي", "The supplier's size, years in business and geographic reach"),
"B35": ("d", "مرونة أكبر في التفاوض على الشروط والأسعار عند كل تجديد", "More flexibility to negotiate terms and prices at each renewal"),
"B37": ("d", "تقييم أداء شهري مع جزاءات واضحة عند أي تراجع في المؤشرات", "Monthly scoring with clear penalties for any drop in the measures"),
"B38": ("d", "نعم، إذا كانت الجهة المانحة معتمدة دوليًا ونطاق الشهادة يشمل المادة", "Yes, if the body is internationally accredited and the scope covers the material"),
"B40": ("c", "يُحفظ في ملف المورد ليكون مرجعًا عند التدقيق الخارجي على المنظمة", "Filed in the supplier file as a reference for external audits"),
"B41": ("b", "خفض الأسعار مقابل زيادة الكميات وعقود أطول مدة", "Price cuts in return for higher volumes and longer contracts"),
"B45": ("d", "إبلاغ بعد التنفيذ مع تقرير فحص يثبت أن القطع ما زالت مطابقة", "Notice after the fact with an inspection report showing parts still conform"),
"B48": ("a", "دراسة قدرة عملية كاملة لكل مادة قبل أول طلب شراء", "A full process capability study for each item before the first order"),
"B52": ("c", "إنهاء العقد والبحث عن بديل مؤهل خلال فترة الإشعار التعاقدية", "End the contract and find a qualified replacement within the notice period"),
"B55": ("b", "تشديد الفحص على هذا المورد فقط حتى يثبت التزامه لعدة دفعات", "Tightening inspection on this supplier only until it shows compliance over several lots"),
"B56": ("c", "مضاعفة مخزون الأمان وتوزيعه على أكثر من مستودع", "Doubling safety stock and spreading it across warehouses"),
"B57": ("c", "أسعار أعلى مقابل خدمة أفضل وأولوية في التسليم", "Higher prices in return for better service and delivery priority"),
"B59": ("a", "لأن العينات مكلفة في الوقت والمال، خاصة مع تكرار الدفعات الصغيرة", "Because samples cost time and money, especially with many small lots"),
"B60": ("d", "عند التجديد السنوي العادي بعد مراجعة أداء العام كله", "At the normal annual renewal after a review of the whole year"),
}
for _sfx, (_id, _ar, _en) in LONGER.items():
    _spec = FIX[_sfx]["o"]; _a, _e, _war, _wen = _spec[_id]; _spec[_id] = (_ar, _en, _war, _wen)

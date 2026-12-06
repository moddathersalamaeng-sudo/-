#!/usr/bin/env python3
"""Phase 19 builder — practical work review (idempotent). Run after build_phase18.py and before build_phase10a.mjs.
Writes data/seed/rubrics.json (generic rubrics for written items without a course rubric), the "rv19" strings (AR/EN)
and the honest wording of five existing strings, links assets/css/practical-review.css, lets the Academy's
Content-Security-Policy reach the platform's Supabase project (connect-src https://*.supabase.co) and sets version 2.5.0.
D-127: a submission was said to be scored by a named human reviewer, but no reviewer ever received it."""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "phase19"))
from strings import S, OVERRIDE  # noqa: E402
VERSION = "2.5.0"
TODAY = "2026-12-06"
GOV = {"content_status": "published", "content_source": "owner", "version": "1.0", "reviewer": "مدثر سلامه", "review_date": TODAY,
       "drafted_by": "ai_draft", "approval_basis": "owner_request_in_conversation",
       "change_note": "Generic rubric for written items without a course rubric (Phase 19, D-127, owner's request 6 Dec 2026). CIA-original wording; no standard text."}

def lv(m_ar, m_en, p_ar, p_en, n_ar, n_en):
    return {"meets": {"ar": m_ar, "en": m_en}, "partial": {"ar": p_ar, "en": p_en}, "not_yet": {"ar": n_ar, "en": n_en}}

GENERIC = [
    {"id": "c1", "weight": 25, "criterion": {"ar": "فهم المطلوب والالتزام به", "en": "Understands and answers the task"},
     "levels": lv("يجيب عن كل ما طُلب بالترتيب والحدود المطلوبة.", "Answers everything asked, in the required scope.",
                  "يجيب عن معظم المطلوب مع نقص أو خروج بسيط عن الموضوع.", "Answers most of it, with a small gap or drift.",
                  "يجيب عن سؤال آخر أو يترك أجزاء أساسية.", "Answers a different question or leaves out core parts.")},
    {"id": "c2", "weight": 25, "criterion": {"ar": "الدقة المهنية والمصطلحات", "en": "Professional accuracy and terms"},
     "levels": lv("المفاهيم والمصطلحات والمراجع صحيحة في كل المواضع.", "Concepts, terms and references are correct throughout.",
                  "خطأ بسيط في مفهوم أو مصطلح لا يغيّر النتيجة.", "A minor slip in a concept or term that does not change the outcome.",
                  "أخطاء في المفاهيم الأساسية أو خلط بين المصطلحات.", "Errors in core concepts or confused terms.")},
    {"id": "c3", "weight": 30, "criterion": {"ar": "الدليل والتبرير", "en": "Evidence and reasoning"},
     "levels": lv("كل حكم مدعوم بدليل محدد أو مبرر واضح يمكن التحقق منه.", "Every judgement rests on specific, checkable evidence or clear reasoning.",
                  "بعض الأحكام بلا دليل أو بتبرير عام.", "Some judgements lack evidence or rely on general statements.",
                  "آراء بلا دليل ولا تبرير.", "Opinions without evidence or reasoning.")},
    {"id": "c4", "weight": 20, "criterion": {"ar": "الوضوح والقابلية للتطبيق", "en": "Clarity and usefulness"},
     "levels": lv("واضح ومنظم ويمكن لزميل أن يعمل به مباشرة.", "Clear, organised and usable by a colleague as it stands.",
                  "مفهوم لكنه يحتاج تنظيمًا أو اختصارًا.", "Understandable but needs organising or tightening.",
                  "يصعب فهمه أو العمل به.", "Hard to follow or to act on.")},
]
NC = [
    {"id": "c1", "weight": 20, "criterion": {"ar": "المتطلب محدد بدقة", "en": "The requirement is stated precisely"},
     "levels": lv("يذكر البند أو المعيار المحدد الذي لم يُستوفَ.", "Names the specific clause or criterion not met.",
                  "يشير إلى المتطلب بشكل عام.", "Refers to the requirement only in general.", "لا يذكر أي متطلب.", "States no requirement.")},
    {"id": "c2", "weight": 35, "criterion": {"ar": "الدليل موضوعي وقابل للتحقق", "en": "Objective, verifiable evidence"},
     "levels": lv("يحدد أين ومتى وكم (عينة، سجلات، أرقام).", "States where, when and how many (sample, records, figures).",
                  "دليل موجود لكنه ناقص التحديد.", "Evidence is there but imprecise.", "انطباع أو رأي بلا دليل.", "An impression or opinion without evidence.")},
    {"id": "c3", "weight": 30, "criterion": {"ar": "بيان عدم المطابقة واضح ومحايد", "en": "Clear, neutral nonconformity statement"},
     "levels": lv("يصف ما لم يتحقق دون لوم أو مبالغة.", "Describes what was not met, without blame or exaggeration.",
                  "واضح لكن فيه حكم شخصي أو صياغة مطاطة.", "Clear but with a personal judgement or loose wording.", "غامض أو اتهامي.", "Vague or accusatory.")},
    {"id": "c4", "weight": 15, "criterion": {"ar": "الأثر دون فرض حل", "en": "Impact stated, no solution imposed"},
     "levels": lv("يوضح الأثر أو الخطر ولا يملي الحل على الجهة.", "States the effect or risk and does not dictate the fix.",
                  "يذكر الأثر بشكل عام أو يلمّح إلى حل.", "States the effect vaguely or hints at a fix.", "يفرض حلًا أو يغفل الأثر.", "Imposes a fix or ignores the effect.")},
]
rubrics = [{"id": "RUB-GEN-DEFAULT", "type": "default", "title": {"ar": "سلّم تقدير عام للإجابات الكتابية", "en": "General rubric for written answers"}, "criteria": GENERIC, "governance": GOV},
           {"id": "RUB-GEN-PRACTICAL", "type": "practical_assignment", "title": {"ar": "سلّم تقدير لكتابة ملاحظة عدم مطابقة", "en": "Rubric for a nonconformity statement"}, "criteria": NC, "governance": GOV}]
for r in rubrics: assert abs(sum(c["weight"] for c in r["criteria"]) - 100) < 1e-9, r["id"]
(ROOT / "data" / "seed" / "rubrics.json").write_text(json.dumps({"schema": "cia.rubrics.v1", "items": rubrics}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

ph = lambda s: set(re.findall(r"\{(\w+)\}", s))
for k, (ar, en) in S.items(): assert ar.strip() and en.strip() and ph(ar) == ph(en), k
for k, (ar, en) in OVERRIDE.items(): assert ph(ar) == ph(en), k

def tree(lang):
    out = {}
    for k, v in S.items():
        cur = out; parts = k.split(".")
        for p in parts[:-1]: cur = cur.setdefault(p, {})
        cur[parts[-1]] = v[0 if lang == "ar" else 1]
    return out

for lang in ("en", "ar"):
    p = ROOT / "data" / "i18n" / f"{lang}.json"; raw = p.read_text(encoding="utf-8"); d = json.loads(raw)
    d["rv19"] = tree(lang)
    for path, v in OVERRIDE.items():
        cur = d
        for x in path[:-1]: cur = cur.setdefault(x, {})
        cur[path[-1]] = v[0 if lang == "ar" else 1]
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n" if "\n" in raw.strip() else json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

cfg = ROOT / "data" / "config.json"; c = json.loads(cfg.read_text(encoding="utf-8"))
if tuple(map(int, c["version"].split("-")[0].split("."))) < tuple(map(int, VERSION.split("."))): c["version"] = VERSION
cfg.write_text(json.dumps(c, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

idx = ROOT / "index.html"; html = idx.read_text(encoding="utf-8")
if "assets/css/practical-review.css" not in html:
    html = html.replace('<link rel="stylesheet" href="./assets/css/video.css">\n', '<link rel="stylesheet" href="./assets/css/video.css">\n<link rel="stylesheet" href="./assets/css/practical-review.css">\n', 1)
if "connect-src 'self';" in html:
    html = html.replace("connect-src 'self';", "connect-src 'self' https://*.supabase.co;", 1)
idx.write_text(html, encoding="utf-8")
h2 = idx.read_text(encoding="utf-8")
assert "assets/css/practical-review.css" in h2 and "connect-src 'self' https://*.supabase.co;" in h2
pk = ROOT / "package.json"; pj = json.loads(pk.read_text(encoding="utf-8")); pj["version"] = VERSION
if "run_e2e_phase19.py" not in pj["scripts"]["test:e2e"]: pj["scripts"]["test:e2e"] += " && python3 tests/e2e/run_e2e_phase19.py"
pj["scripts"]["build:phase19"] = "python3 tools/build_phase19.py"
pk.write_text(json.dumps(pj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Phase 19 build: {len(rubrics)} generic rubrics, {len(S)} rv19 strings × 2, {len(OVERRIDE)} honest rewordings; config {c['version']}.")

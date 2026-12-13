#!/usr/bin/env python3
"""Phase 24 builder: a full CMQ/OE mock in the 2026 exam format (idempotent). Run on the current seed, then build_phase10a.mjs.

1. 70 new CIA-written CMQ/OE questions for the body-of-knowledge areas that had too few items: Training and Development (26),
   Customer-focused Organizations (20), Supply Chain Management (12) and Leadership (12). Each has a full explanation and a
   reason for every option. They join the CMQ/OE preparation course bank (CRS-CMQOE-PREP) and its final.
2. ASM-CMQOE-MOCK-2026: a timed 165-question paper (4 h 18 min) drawn per attempt from the published quality questions,
   with the count per area fixed to the ASQ 2026 body of knowledge (28/23/26/31/22/19/16). Each question's area is stored in
   the assessment's bok_areas map, so the result report scores the paper by area.
CIA-original wording; no ASQ exam question reproduced; no certification claim."""
import json, pathlib, sys, collections, importlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools")); sys.path.insert(0, str(ROOT / "tools" / "phase24"))
from review_hash import content_hash  # noqa: E402
import cmqoe_bank_t, cmqoe_bank_c, cmqoe_bank_s  # noqa: E402

TODAY = "2026-12-12"
OWNER = "مدثر سلامه"
NOTE = ("Phase 24 CMQ/OE mock in the 2026 exam format, on the owner's request in conversation (12 Dec 2026): \"implement the whole "
        "plan and publish the page\". New questions written by AI, checked by the AI pre-review and published on the platform "
        "owner's approval; not an independent expert review and not ASQ exam questions.")
COURSE = "CRS-CMQOE-PREP"
MODULE_OF_AREA = {0: "CRS-CMQOE-PREP-M01", 4: "CRS-CMQOE-PREP-M02", 5: "CRS-CMQOE-PREP-M02", 6: "CRS-CMQOE-PREP-M04"}
QUOTA = {"0": 28, "1": 23, "2": 26, "3": 31, "4": 22, "5": 19, "6": 16}
MOCK_ID, MOCK_SLUG, MINUTES, SIZE = "ASM-CMQOE-MOCK-2026", "cmqoe-full-mock-2026", 258, 165

def bi(p): return {"ar": p[0], "en": p[1]}
def gov(version, old=None):
    g = dict(old or {})
    g.update({"content_status": "published", "content_source": "owner", "version": version, "reviewer": OWNER, "review_date": TODAY,
              "drafted_by": "ai_draft", "approval_basis": "owner_approval_after_ai_prereview", "change_note": NOTE})
    g.pop("approved_hash", None)
    return g
def seal(rec):
    rec["governance"]["approved_hash"] = content_hash(rec); return rec

P = {n: ROOT / "data" / "seed" / f"{n}.json" for n in ("courses", "questions", "assessments")}
D = {n: json.loads(p.read_text(encoding="utf-8")) for n, p in P.items()}
courses = {c["id"]: c for c in D["courses"]["items"]}
qs = {q["id"]: q for q in D["questions"]["items"]}
asms = {a["id"]: a for a in D["assessments"]["items"]}
assert COURSE in courses, COURSE

# ---- 1. new questions
NEW = [(cmqoe_bank_t.AREA, x) for x in cmqoe_bank_t.ITEMS] + [(cmqoe_bank_c.AREA, x) for x in cmqoe_bank_c.ITEMS] \
    + [(5, x) for x in cmqoe_bank_s.SUPPLY] + [(0, x) for x in cmqoe_bank_s.LEADERSHIP]
new_area = {}
for area, x in NEW:
    qid = f"Q-CMQOE-PREP-N{x['sfx']}"
    ids = [o[0] for o in x["options"]]
    assert x["key"] in ids and len(set(ids)) == len(ids) == 4, qid
    rec = {"id": qid, "category": "quality", "course_id": COURSE, "module_id": MODULE_OF_AREA[area], "competency": x["comp"],
           "difficulty": x["diff"], "type": "single_choice", "format": "knowledge", "prompt": bi(x["prompt"]),
           "options": [{"id": o[0], "text": bi((o[1], o[2])), "why": bi((o[3], o[4]))} for o in x["options"]],
           "correct_answer": x["key"], "explanation": bi(x["expl"]), "reference": "SRC-CIA-Q", "weight": 1,
           "version": "1.0.0", "status": "active"}
    old = qs.get(qid)
    rec["governance"] = gov("1.0.0", old.get("governance") if old else None)
    qs[qid] = seal(rec)
    new_area[qid] = area
new_ids = list(new_area)

# ---- 1b. stronger wrong options for the older CMQ/OE preparation bank (L01–L10, B01–B60)
import prep_fix_a, prep_fix_b  # noqa: E402
fixed = 0
for sfx, spec in {**prep_fix_a.FIX, **prep_fix_b.FIX}.items():
    q = qs["Q-CMQOE-PREP-" + sfx]
    before = content_hash(q)
    for o in q["options"]:
        if o["id"] in spec.get("o", {}):
            assert o["id"] != q["correct_answer"], (sfx, o["id"])
            ar, en, why_ar, why_en = spec["o"][o["id"]]
            o["text"] = {"ar": ar, "en": en}; o["why"] = {"ar": why_ar, "en": why_en}
        elif o["id"] == q["correct_answer"] and "r" in spec:
            o["text"] = bi(spec["r"])
    if content_hash(q) != before or q.get("version") != "1.2.0":
        q["version"] = "1.2.0"; q["governance"] = gov("1.2.0", q["governance"]); seal(q)
    fixed += 1

# ---- 1b2. stronger wrong options for the other published banks, one module per course (PREFIX + FIX)
import importlib  # noqa: E402
BANK_FIXES = ["supplier_fix", "capa_fix", "audit_fix", "qms201_fix", "coq_fix", "lssgb_fix", "tools_fix", "spc_fix", "iso9001f_fix", "iso9001imp_fix", "iso9001aud_fix", "iso14001f_fix", "iso14001aud_fix", "iso45001f_fix", "iso45001aud_fix", "iso27001f_fix", "iso27001aud_fix", "isoims_fix", "iso101_fix", "isonc_fix", "isoread_fix", "isoaud_fix", "isorisk_fix", "pmokpi_fix", "pmodesign_fix", "pmpprep_fix", "pmagile_fix", "p3o_fix", "pm101_fix", "exradar_fix", "exaward_fix", "exsustain_fix", "exevid_fix", "exsa_fix", "explan_fix", "efqm101_fix", "pfmprior_fix", "pmstake_fix", "pmssc_fix", "pmrisk_fix", "cmqoeprep_fix", "diag_fix"]
for mod in BANK_FIXES:
    m = importlib.import_module(mod)
    for sfx, spec in m.FIX.items():
        q = qs[m.PREFIX + sfx]
        before = content_hash(q)
        for o in q["options"]:
            if o["id"] in spec.get("o", {}):
                assert o["id"] != q["correct_answer"], (mod, sfx, o["id"])
                ar, en, why_ar, why_en = spec["o"][o["id"]]
                o["text"] = {"ar": ar, "en": en}; o["why"] = {"ar": why_ar, "en": why_en}
            elif o["id"] == q["correct_answer"] and "r" in spec:
                o["text"] = bi(spec["r"])
        if content_hash(q) != before:
            parts = (q.get("version") or "1.0.0").split(".")
            nv = f"{parts[0]}.{int(parts[1]) + 1}.0"
            q["version"] = nv; q["governance"] = gov(nv, q["governance"]); seal(q)
        fixed += 1

# ---- 1c. an exam-focus block for each CMQ/OE preparation lesson (models, numbers and traps the 2026 BoK applies)
import cmqoe_exam_focus  # noqa: E402
crs = courses[COURSE]; before = content_hash(crs); focused = 0
for m in crs["modules"]:
    for l in m["lessons"]:
        if l["id"] not in cmqoe_exam_focus.FOCUS: continue
        ar, en = cmqoe_exam_focus.FOCUS[l["id"]]
        l["content_blocks"] = [b for b in l["content_blocks"] if b["type"] != "exam_focus"] + [{"type": "exam_focus", "text": {"ar": ar, "en": en}}]
        focused += 1
        for b in l["content_blocks"]:  # one leftover generic "he" in an older paragraph
            if b["type"] == "concept":
                b["text"]["en"] = b["text"]["en"].replace("A quality leader works through others: he links quality to business results (customers, cost, risk), builds alliances",
                                                          "A quality leader works through others: they link quality to business results (customers, cost, risk), build alliances") \
                                                 .replace("rather than policing them, and chooses a leadership style", "rather than policing them, and choose a leadership style")
import cmqoe_glossary  # noqa: E402
crs["glossary"] = [{"term": en, "ar": ar, "def": {"ar": dar, "en": den}} for en, ar, dar, den in cmqoe_glossary.G]
if content_hash(crs) != before:
    crs["governance"] = gov("1.3.0", crs.get("governance")); seal(crs)

# ---- 1d. Phase 27 (owner request, 13 Dec 2026): concept blocks whose second paragraph restated the first become one explanation
import concept_dedupe_a, concept_dedupe_b  # noqa: E402
DEDUPE = {**concept_dedupe_a.D, **concept_dedupe_b.D}
deduped = 0
for crs_ in courses.values():
    before_ = content_hash(crs_); hit = False
    for m in crs_.get("modules") or []:
        for l in m.get("lessons") or []:
            if l["id"] not in DEDUPE: continue
            ar, en = DEDUPE[l["id"]]
            for b in l["content_blocks"]:
                if b["type"] == "concept":
                    b["text"] = {**b["text"], "ar": ar, "en": en}; hit = True
            deduped += 1
    if hit and content_hash(crs_) != before_:
        parts = ((crs_.get("governance") or {}).get("version") or crs_.get("version") or "1.0.0").split(".")
        nv = f"{parts[0]}.{int(parts[1]) + 1}.0"
        drafted = (crs_.get("governance") or {}).get("drafted_by")
        crs_["governance"] = gov(nv, crs_.get("governance"))
        if drafted: crs_["governance"]["drafted_by"] = drafted
        crs_["governance"]["review_date"] = "2026-12-13"
        crs_["governance"]["change_note"] = ("Phase 27: lesson explanations that repeated themselves merged into one, on the owner's request in conversation "
            "(13 Dec 2026). Every fact kept once; nothing added. Edited by AI and published on the platform owner's approval; not an independent expert review.")
        seal(crs_)
assert deduped == len(DEDUPE), (deduped, len(DEDUPE))

final_id = courses[COURSE].get("assessments", {}).get("final")
if final_id in asms:
    f = asms[final_id]
    if any(i not in f["question_ids"] for i in new_ids):
        f["question_ids"] = list(dict.fromkeys(f["question_ids"] + new_ids))
        f["competencies"] = sorted(set(f.get("competencies") or []) | {qs[i]["competency"] for i in new_ids})
        f["governance"] = gov("1.3.0", f["governance"]); seal(f)

# ---- 2. body-of-knowledge area of every published quality question in the pool
POOL_COURSES = {COURSE, "CRS-QMS-201", "CRS-Q-TOOLS", "CRS-Q-CAPA", "CRS-Q-SPC", "CRS-Q-AUDIT", "CRS-LSS-GB", "CRS-Q-COQ", "CRS-Q-SUPPLIER",
                "CRS-EFQM-101", "CRS-EX-RADAR", "CRS-EX-EVID", "CRS-EX-SA", "CRS-EX-PLAN", "CRS-EX-AWARD", "CRS-EX-SUSTAIN", "CRS-PM-101",
                "CRS-M-RCA", "CRS-M-WHY5", "CRS-M-FISH", "CRS-M-CAPA", "CRS-M-PARETO", "CRS-M-PDCA", "CRS-M-A3", "CRS-M-DMAIC", "CRS-M-FMEA",
                "CRS-M-SWOT", "CRS-M-PESTLE", "CRS-M-STAKE", "CRS-M-LESSONS"}
AREA_OF_COMP = {"LDR-01": 0, "LDR-02": 1, "PERF-01": 1, "PERF-02": 1, "QM-01": 2, "OE-01": 2, "OE-02": 2, "AUD-01": 2, "AUD-02": 2,
                "AUD-03": 2, "RSK-01": 2, "RSK-02": 2, "PM-01": 2, "PM-02": 2, "PM-03": 2, "QM-02": 3, "QM-03": 3, "QM-04": 4}
def area_of(q):
    if q["id"] in new_area: return new_area[q["id"]]
    if q["course_id"] == "CRS-Q-SUPPLIER" and q.get("competency") in ("QM-04", "QM-01", "OE-02", "AUD-02", "RSK-01"): return 5
    return AREA_OF_COMP.get(q.get("competency"))
published = lambda q: q.get("governance", {}).get("content_status") == "published" and q.get("type") == "single_choice"
bok = {q["id"]: area_of(q) for q in qs.values() if q.get("course_id") in POOL_COURSES and published(q) and area_of(q) is not None}
count = collections.Counter(bok.values())
short = {a: n for a, n in QUOTA.items() if count[int(a)] < n}
if short: raise SystemExit(f"areas without enough questions for the quota: {short} (have {dict(count)})")

# ---- 3. the mock
rec = asms.get(MOCK_ID, {})
rec.update({"id": MOCK_ID, "slug": MOCK_SLUG, "kind": "mock", "course_id": None, "academy": "quality", "certification_id": "CERT-CMQOE",
    "title": bi(("محاكاة امتحان CMQ/OE بصيغة 2026", "CMQ/OE mock exam in the 2026 format")),
    "description": bi(("165 سؤالًا في 4 ساعات و18 دقيقة، موزعة على المجالات السبعة بنفس أعداد منهج ASQ لعام 2026 (28، 23، 26، 31، 22، 19، 16). "
                       "تظهر نتيجتك لكل مجال في النهاية. الأسئلة كتبتها CIA بالعربية والإنجليزية وليست أسئلة ASQ، والامتحان الحقيقي بالإنجليزية فقط.",
                       "165 questions in 4 hours 18 minutes, spread over the seven areas with the same counts as ASQ's 2026 body of knowledge "
                       "(28, 23, 26, 31, 22, 19, 16). You get a score per area at the end. Questions written by CIA in Arabic and English, not ASQ "
                       "questions; the real exam is in English only.")),
    "question_ids": list(bok), "bok_areas": {k: v for k, v in bok.items()}, "estimated_minutes": MINUTES, "allow_unknown": False,
    "competencies": sorted({qs[i]["competency"] for i in bok if qs[i].get("competency")}),
    "scoring": {"passing_score": 70, "method": "weighted_points", "manual_review_required_for_subjective": True},
    "integrity": {"randomize_questions": True, "randomize_options": True, "attempt_limit": None, "timed": True, "time_limit_minutes": MINUTES,
                  "show_answers": "after_submission", "draw_count": SIZE, "draw_keep": [], "draw_by": "bok", "draw_quota": QUOTA},
    "feedback": {"show_domain_breakdown": True, "show_explanations": True}})
old_hash = (rec.get("governance") or {}).get("approved_hash")
rec["governance"] = rec.get("governance") or gov("1.0.0")
if old_hash != content_hash(rec): rec["governance"] = gov("1.0.0", rec["governance"])
asms[MOCK_ID] = seal(rec)

D["questions"]["items"] = list(qs.values()); D["assessments"]["items"] = list(asms.values()); D["courses"]["items"] = list(courses.values())
for nme in ("questions", "assessments", "courses"):
    p = P[nme]; raw = p.read_text(encoding="utf-8")
    p.write_text(json.dumps(D[nme], ensure_ascii=False, indent=2) + "\n" if raw.lstrip().startswith("{\n") else json.dumps(D[nme], ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(f"Phase 24: {deduped} lesson explanations de-duplicated; {len(new_ids)} new questions, {fixed} older items with stronger wrong options, {focused} lessons with an exam-focus block; {MOCK_ID}: {SIZE} of {len(bok)} questions, by area {dict(sorted(count.items()))}")

#!/usr/bin/env python3
"""Phase 20 builder — deeper courses and a real question bank (idempotent). Run after build_phase19.py, then build_phase10a.mjs.
Pilot (6 Dec 2026, owner's request "more explanation and more questions"): CRS-ISO-9001-AUD from 4 to 10 lessons, deeper
concept blocks, 36 new questions (lesson checks + scenario bank), quiz = every lesson check, final = 25 items.
Content modules live in tools/phase20/<course>.py. CIA-original wording; no standard text reproduced."""
import json, math, pathlib, sys, importlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools")); sys.path.insert(0, str(ROOT / "tools" / "phase20"))
from review_hash import content_hash  # noqa: E402
TODAY = "2026-12-06"
OWNER = "مدثر سلامه"
NOTE = ("Phase 20 depth pilot: lessons and question bank written by AI on the owner's request in conversation (6 Dec 2026), "
        "checked by the AI pre-review (structure, bilingual text, no standard text, no certification claims) and published on the "
        "platform owner's approval; not an independent expert review.")
COURSES_DONE = ["crs_iso_9001_aud", "crs_iso_9001_f", "crs_iso_45001_f", "crs_iso_45001_aud", "crs_iso_14001_f", "crs_iso_14001_aud", "crs_iso_27001_f", "crs_iso_27001_aud", "crs_iso_101", "crs_iso_read", "crs_iso_risk", "crs_iso_ims", "crs_iso_nc", "crs_iso_aud", "crs_iso_9001_imp", "crs_q_tools", "crs_q_capa", "crs_q_spc", "crs_q_audit", "crs_lss_gb", "crs_cmqoe_prep", "crs_q_coq", "crs_q_supplier", "crs_qms_201", "crs_pm_101", "crs_pm_ssc", "crs_pm_risk", "crs_pm_stake", "crs_pmo_design", "crs_pmo_kpi", "crs_pfm_prior", "crs_pm_agile", "crs_pmp_prep", "crs_p3o_101", "crs_efqm_101", "crs_ex_radar", "crs_ex_evid", "crs_ex_sa", "crs_ex_plan", "crs_ex_award", "crs_ex_sustain"]

def bi(p): return {"ar": p[0], "en": p[1]}
def gov(version, old=None):
    g = dict(old or {})
    g.update({"content_status": "published", "content_source": "owner", "version": version, "reviewer": OWNER, "review_date": TODAY,
              "drafted_by": "ai_draft", "approval_basis": "owner_approval_after_ai_prereview", "change_note": NOTE})
    return g
import hashlib
def shift(qid, n): return int(hashlib.sha256(qid.encode()).hexdigest(), 16) % n
def rot(xs, qid): k = shift(qid, len(xs)); return xs[k:] + xs[:k]
def seal(rec):
    rec["governance"]["approved_hash"] = content_hash(rec); return rec

P = {n: ROOT / "data" / "seed" / f"{n}.json" for n in ("courses", "questions", "assessments")}
D = {n: json.loads(p.read_text(encoding="utf-8")) for n, p in P.items()}
courses = {c["id"]: c for c in D["courses"]["items"]}
qs = {q["id"]: q for q in D["questions"]["items"]}
asms = {a["id"]: a for a in D["assessments"]["items"]}

for modname in COURSES_DONE:
    M = importlib.import_module(modname)
    c = courses[M.COURSE]; pre = M.COURSE + "-"
    lessons = {l["id"][len(pre):]: l for m in c["modules"] for l in m["lessons"]}
    # 1. deepen existing concept blocks (append once)
    for k, para in M.DEEPEN.items():
        b = next(x for x in lessons[k]["content_blocks"] if x["type"] == "concept")
        if para[1] not in b["text"]["en"]:
            b["text"] = {"ar": b["text"]["ar"] + "\n\n" + para[0], "en": b["text"]["en"] + "\n\n" + para[1]}
    # 2. modules and new lessons
    mods = {m["id"][len(pre):]: m for m in c["modules"]}
    for spec in M.MODULES:
        if spec["key"] not in mods:
            m = {"id": pre + spec["key"], "title": bi(spec["title"]), "summary": bi(spec["summary"]), "lessons": []}
            c["modules"].append(m); mods[spec["key"]] = m
        m = mods[spec["key"]]
        for lk in spec["add"]:
            L = M.LESSONS[lk]; lid = pre + lk
            rec = {"id": lid, "title": bi(L["title"]), "estimated_minutes": L["minutes"], "objectives": [bi(o) for o in L["objectives"]],
                   "content_blocks": [{"type": t, "text": bi(L["blocks"][t])} for t in ("concept", "worked_example", "scenario", "common_mistake", "evidence")],
                   "exercise": {"prompt": bi(L["exercise"][0]), "model_answer": bi(L["exercise"][1])},
                   "check_question_id": "Q-" + M.COURSE[4:] + "-" + lk, "resources": [], "competencies": L["competencies"], "order": 0}
            ex = next((i for i, x in enumerate(m["lessons"]) if x["id"] == lid), None)
            if ex is None: m["lessons"].append(rec)
            else: m["lessons"][ex] = rec
    for i, m in enumerate(c["modules"]): m["order"] = i + 1
    lf_p = ROOT / "data" / "seed" / "lesson-figures.json"; lf = json.loads(lf_p.read_text(encoding="utf-8"))
    byid = {x["id"]: x for x in lf["items"]}
    for lk, figs in getattr(M, "FIGURES", {}).items():
        if pre + lk in byid: byid[pre + lk]["figures"] = figs
        else: lf["items"].append({"id": pre + lk, "figures": figs})
    lf_p.write_text(json.dumps(lf, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    order = 0
    for m in c["modules"]:
        for l in m["lessons"]: order += 1; l["order"] = order
    # 3. outcomes
    for o in M.OUTCOMES:
        if not any(x["en"] == o[1] for x in c["learning_outcomes"]): c["learning_outcomes"].append(bi(o))
    # 4. questions
    for q in M.QUESTIONS:
        qid = "Q-" + M.COURSE[4:] + "-" + q["sfx"]
        lesson = next(l for m in c["modules"] for l in m["lessons"] if l["id"] == pre + q["lk"])
        mid = next(m["id"] for m in c["modules"] if lesson in m["lessons"])
        rec = {"id": qid, "category": getattr(M, "CATEGORY", "iso"), "course_id": M.COURSE, "module_id": mid, "competency": q["comp"], "difficulty": q["diff"],
               "type": "single_choice", "format": q["fmt"] if q["fmt"] in ("knowledge", "scenario") else "scenario" if q["fmt"] == "application" else "knowledge",
               "prompt": bi(q["prompt"]),
               # Balanced answer key: options are rotated by a stable amount from the question id, so the correct letter
               # is spread across a–d instead of clustering on one position.
               "options": [{"id": "abcd"[i], "text": bi(o[0]), "why": bi(o[1])} for i, o in enumerate(rot(q["opts"], qid))],
               "correct_answer": "abcd"[(q["ok"] - shift(qid, len(q["opts"]))) % len(q["opts"])], "explanation": bi(q["expl"]), "reference": getattr(M, "REFERENCE", "SRC-CIA-ISO"), "weight": 1, "version": "1.0.0",
               "status": "active", "governance": gov("1.0.0")}
        qs[qid] = seal(rec)
    # 5. assessments: quiz = every lesson check; final = the course scenario + the bank, 25 items
    checks = [l["check_question_id"] for m in c["modules"] for l in m["lessons"]]
    a = c["assessments"]
    quiz = asms[a["quiz"]]; quiz["question_ids"] = checks
    bank = ["Q-" + M.COURSE[4:] + "-" + q["sfx"] for q in M.QUESTIONS if q["sfx"].startswith("B")]
    final = asms[a["final"]]; final["question_ids"] = ([c["scenario_question_id"]] if c.get("scenario_question_id") else []) + bank[:M.FINAL_SIZE - 1]
    final["estimated_minutes"] = getattr(M, "FINAL_MINUTES", 40)
    comps = sorted({qs[i]["competency"] for i in quiz["question_ids"] + final["question_ids"] if i in qs and qs[i].get("competency")})
    for x in (quiz, final): x["competencies"] = sorted(set(x.get("competencies") or []) | set(comps))
    for x in (quiz, final): x["governance"] = gov("1.1.0", x["governance"]); seal(x)
    # 6. day plan, hours, duration (one day per module; practical + final on the last day)
    days = []
    for i, m in enumerate(c["modules"]):
        ss = []
        for l in m["lessons"]:
            ss += [{"kind": "lesson", "ref": l["id"], "title": l["title"], "minutes": l["estimated_minutes"]},
                   {"kind": "exercise", "ref": l["id"], "title": {"en": "Exercise and knowledge check", "ar": "تمرين واختبار معرفي قصير"}, "minutes": 20}]
        if i == len(c["modules"]) - 1:
            ss += [{"kind": "practical", "ref": "practical", "title": {"en": "Practical task (self-review; human review on request)", "ar": "المهمة العملية (تقييم ذاتي؛ ومراجعة بشرية عند الطلب)"}, "minutes": 120},
                   {"kind": "assessment", "ref": "final", "title": {"en": "Final assessment", "ar": "التقييم الختامي"}, "minutes": getattr(M, "FINAL_MINUTES", 40)}]
        days.append({"day": i + 1, "focus": [m["id"]], "focus_titles": [m["title"]], "sessions": ss, "minutes": sum(s["minutes"] for s in ss)})
    c["daily_schedule"] = days; c["duration_days"] = len(days)
    c["training_hours"] = round(sum(d["minutes"] for d in days) / 60 * 2) / 2
    c["duration"] = f"{len(days)} day(s) · {c['training_hours']:g} h"
    c["version"] = "1.1.0"; c["review_date"] = TODAY
    c["governance"] = gov("1.1.0", c["governance"]); seal(c)
    print(f"{M.COURSE}: {sum(len(m['lessons']) for m in c['modules'])} lessons in {len(c['modules'])} modules, "
          f"{sum(1 for q in qs.values() if q.get('course_id') == M.COURSE)} questions, quiz {len(quiz['question_ids'])}, final {len(final['question_ids'])}, {c['duration']}")

D["courses"]["items"] = list(courses.values()); D["questions"]["items"] = list(qs.values()); D["assessments"]["items"] = list(asms.values())
for n, p in P.items():
    raw = p.read_text(encoding="utf-8")
    p.write_text(json.dumps(D[n], ensure_ascii=False, indent=2) + "\n" if raw.lstrip().startswith("{\n") else json.dumps(D[n], ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

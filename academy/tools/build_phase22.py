#!/usr/bin/env python3
"""Phase 22 builder: exam mode and fuller explanations (idempotent). Run after build_phase20.py, then build_phase10a.mjs.

1. Course finals (the 41 Phase 20 courses) become real exams: timed (the course's FINAL_MINUTES), a fresh paper of
   FINAL_SIZE questions drawn per attempt from the whole course bank (lesson checks + bank + the course scenario, which is
   always included), spread across the course modules, with question and option order shuffled per attempt.
2. Lesson quizzes shuffle their options.
3. Four full mock exams, one per academy, drawn from every published single-choice question of that academy's Phase 20
   courses, spread across the courses, timed.
4. Fuller explanations: tools/phase22/expl_<course>.py replaces the one-line explanation and the generic "Not correct."
   rationale of each wrong option with a real reason, keyed by question suffix and by the option's English text.
CIA-original wording; no standard or exam text reproduced; no certification claims."""
import json, pathlib, sys, importlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools")); sys.path.insert(0, str(ROOT / "tools" / "phase20")); sys.path.insert(0, str(ROOT / "tools" / "phase22"))
from review_hash import content_hash  # noqa: E402
TODAY = "2026-12-11"
OWNER = "مدثر سلامه"
NOTE = ("Phase 22 exam mode and explanations, on the owner's request in conversation (11 Dec 2026): \"thorough explanations and "
        "real assessment exams\". Exams are assembled from questions already published in Phase 20; explanations written by AI, "
        "checked by the AI pre-review and published on the platform owner's approval; not an independent expert review.")
sys.argv = sys.argv[:1]
import build_phase20 as B20  # noqa: E402  (re-running it is idempotent; it leaves the seed exactly as Phase 20/21A built it)

def bi(p): return {"ar": p[0], "en": p[1]}
def gov(version, old=None):
    g = dict(old or {})
    g.update({"content_status": "published", "content_source": "owner", "version": version, "reviewer": OWNER, "review_date": TODAY,
              "drafted_by": "ai_draft", "approval_basis": "owner_approval_after_ai_prereview", "change_note": NOTE})
    return g
def seal(rec):
    rec["governance"]["approved_hash"] = content_hash(rec); return rec

P = {n: ROOT / "data" / "seed" / f"{n}.json" for n in ("courses", "questions", "assessments")}
D = {n: json.loads(p.read_text(encoding="utf-8")) for n, p in P.items()}
courses = {c["id"]: c for c in D["courses"]["items"]}
qs = {q["id"]: q for q in D["questions"]["items"]}
asms = {a["id"]: a for a in D["assessments"]["items"]}
published = lambda q: q.get("governance", {}).get("content_status") == "published" and q.get("type") == "single_choice"

# ---- 4. explanations (first, so the exams below seal the final question text)
explained = 0
for modname in B20.COURSES_DONE:
    try: E = importlib.import_module("expl_" + modname)
    except ModuleNotFoundError: continue
    course = importlib.import_module(modname).COURSE
    for sfx, spec in E.EXPLAIN.items():
        q = qs["Q-" + course[4:] + "-" + sfx]
        if "expl" in spec: q["explanation"] = bi(spec["expl"])
        whys = spec.get("why", {})
        for o in q["options"]:
            if o["id"] == q["correct_answer"]:
                if "right" in spec: o["why"] = bi(spec["right"])
            elif o["text"]["en"] in whys:
                o["why"] = bi(whys[o["text"]["en"]])
        missing = [w for w in whys if not any(o["text"]["en"] == w for o in q["options"])]
        if missing: raise SystemExit(f"{q['id']}: no option with the text {missing}")
        q["version"] = "1.1.0"; q["governance"] = gov("1.1.0", q["governance"]); seal(q); explained += 1

# ---- 1-2. course finals and quizzes
finals = 0
for modname in B20.COURSES_DONE:
    M = importlib.import_module(modname)
    c = courses[M.COURSE]; a = c["assessments"]
    checks = [l["check_question_id"] for m in c["modules"] for l in m["lessons"]]
    bank = ["Q-" + M.COURSE[4:] + "-" + q["sfx"] for q in M.QUESTIONS if q["sfx"].startswith("B")]
    scn = [c["scenario_question_id"]] if c.get("scenario_question_id") else []
    pool = [i for i in dict.fromkeys(scn + bank + checks) if i in qs]
    final = asms[a["final"]]
    final["question_ids"] = pool
    final["estimated_minutes"] = getattr(M, "FINAL_MINUTES", 40)
    final["integrity"] = {"randomize_questions": True, "randomize_options": True, "attempt_limit": None,
                          "timed": True, "time_limit_minutes": getattr(M, "FINAL_MINUTES", 40), "show_answers": "after_submission",
                          "draw_count": min(M.FINAL_SIZE, len(pool)), "draw_keep": scn, "draw_by": "module"}
    final["competencies"] = sorted(set(final.get("competencies") or []) | {qs[i]["competency"] for i in pool if qs[i].get("competency")})
    final["governance"] = gov("1.2.0", final["governance"]); seal(final)
    quiz = asms[a["quiz"]]
    quiz["integrity"] = {**quiz.get("integrity", {}), "randomize_options": True}
    quiz["governance"] = gov("1.2.0", quiz["governance"]); seal(quiz)
    finals += 1

# ---- 3. mock exams, one per academy
ACADEMY_OF = {"iso": "iso", "quality": "quality", "project_management": "pmi", "pmo": "pmi", "p3o": "pmi", "efqm": "excellence"}
def academy(c): return ACADEMY_OF.get(c["category"]) or ("excellence" if c.get("ecosystem") == "efqm" else "iso")
MOCKS = [
    ("iso", "ASM-MOCK-ISO", "iso-full-mock-exam", 100, 150,
     ("امتحان المحاكاة الشامل — أكاديمية الأيزو", "Full mock exam — ISO Academy"),
     ("امتحان طويل بوقت محدد يغطي أنظمة الإدارة والتدقيق والمخاطر والتكامل في كل دورات أكاديمية الأيزو. أسئلة كتبتها CIA وليست أسئلة أي جهة مانحة للشهادات.",
      "A long timed exam covering management systems, auditing, risk and integration across every ISO Academy course. Questions written by CIA, not by any certification body.")),
    ("quality", "ASM-MOCK-QUALITY", "quality-full-mock-exam", 100, 150,
     ("امتحان المحاكاة الشامل — أكاديمية الجودة", "Full mock exam — Quality Academy"),
     ("امتحان طويل بوقت محدد يغطي قيادة الجودة وأدواتها والتحكم الإحصائي والتدقيق والموردين وتكلفة الجودة. مفيد قبل امتحانات شهادات الجودة، وأسئلته كتبتها CIA وليست أسئلة ASQ.",
      "A long timed exam covering quality leadership, tools, SPC, auditing, suppliers and cost of quality. Useful before quality certification exams; written by CIA, not ASQ exam questions.")),
    ("pmi", "ASM-MOCK-PM", "pm-pmo-full-mock-exam", 100, 150,
     ("امتحان المحاكاة الشامل — أكاديمية إدارة المشاريع ومكاتبها", "Full mock exam — Project Management and PMO Academy"),
     ("امتحان طويل بوقت محدد يغطي إدارة المشاريع والمخاطر وأصحاب المصلحة والأجايل ومكاتب إدارة المشاريع والمحافظ. أسئلة كتبتها CIA وليست أسئلة PMI.",
      "A long timed exam covering project, risk and stakeholder management, agile, PMOs and portfolios. Written by CIA, not PMI exam questions.")),
    ("excellence", "ASM-MOCK-EX", "excellence-full-mock-exam", 80, 120,
     ("امتحان المحاكاة الشامل — أكاديمية التميز المؤسسي", "Full mock exam — Excellence Academy"),
     ("امتحان طويل بوقت محدد يغطي نموذج التميز وRADAR والأدلة والتقييم الذاتي والجوائز واستدامة التميز. أسئلة كتبتها CIA وليست أسئلة EFQM.",
      "A long timed exam covering the excellence model, RADAR, evidence, self-assessment, awards and sustaining excellence. Written by CIA, not EFQM questions.")),
]
p20 = {importlib.import_module(m).COURSE for m in B20.COURSES_DONE}
for key, aid, slug, n, minutes, title, desc in MOCKS:
    crs = [cid for cid in courses if cid in p20 and academy(courses[cid]) == key]
    pool = [q["id"] for q in qs.values() if q.get("course_id") in crs and published(q)]
    rec = asms.get(aid, {})
    rec.update({"id": aid, "slug": slug, "title": bi(title), "kind": "mock", "course_id": None, "academy": key,
                "description": bi(desc), "question_ids": pool, "estimated_minutes": minutes, "allow_unknown": False,
                "competencies": sorted({qs[i]["competency"] for i in pool if qs[i].get("competency")}),
                "scoring": {"passing_score": 70, "method": "weighted_points", "manual_review_required_for_subjective": True},
                "integrity": {"randomize_questions": True, "randomize_options": True, "attempt_limit": None, "timed": True, "time_limit_minutes": minutes,
                              "show_answers": "after_submission", "draw_count": n, "draw_keep": [], "draw_by": "course"},
                "feedback": {"show_domain_breakdown": True, "show_explanations": True},
                "governance": gov("1.0.0", rec.get("governance"))})
    asms[aid] = seal(rec)
    print(f"{aid}: {n} of {len(pool)} questions from {len(crs)} courses, {minutes} min")

D["questions"]["items"] = list(qs.values()); D["assessments"]["items"] = list(asms.values())
for nme in ("questions", "assessments"):
    p = P[nme]; raw = p.read_text(encoding="utf-8")
    p.write_text(json.dumps(D[nme], ensure_ascii=False, indent=2) + "\n" if raw.lstrip().startswith("{\n") else json.dumps(D[nme], ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(f"Phase 22: {finals} finals in exam mode, {len(MOCKS)} mock exams, {explained} questions with fuller explanations")

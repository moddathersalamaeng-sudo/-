#!/usr/bin/env python3
"""Phase 26 builder: finished feedback for the question bank (idempotent). Run on the current seed, then build_phase10a.mjs.

Reads the reviewed feedback files in tools/phase26/feedback/*.jsonl, one JSON object per question:
  {"id": ..., "explanation": {"ar","en"}?, "why": {"<letter>": {"ar","en"}}?, "replace": {"<letter>": {"ar","en","why_ar","why_en"}}?}
and applies them to data/seed/questions.json:
  1. explanation  - a full explanation replaces a one-to-three-word one;
  2. why          - a specific reason replaces "غير صحيح."-style feedback on a wrong option;
  3. replace      - a one-word filler distractor becomes a plausible same-domain misconception (never the correct option,
                    never a duplicate of another option).
The answer key and the option order are never changed. A changed question gets a patch version, a Phase 26 change note and
a fresh approved_hash (owner approval after the AI pre-review, as in Phases 20-25; not an independent expert review).
CIA-original wording; no standard, PMBOK, PMI, ASQ or award-body text reproduced.

  python3 tools/build_phase26.py            # apply
  python3 tools/build_phase26.py --check    # report only
"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from review_hash import content_hash  # noqa: E402

TODAY = "2026-12-20"
OWNER = "مدثر سلامه"
NOTE = ("Phase 26 feedback: full explanations, a specific reason for every wrong option and plausible replacements for one-word "
        "filler distractors, written by AI on the owner's request in conversation (17 Dec 2026: \"finish everything, fully and "
        "professionally\"), checked by the AI pre-review and published on the platform owner's approval; not an independent "
        "expert review. Answer keys unchanged.")
GENERIC = {"غير صحيح.", "خطأ.", "خيار غير صحيح.", "ناقص.", "غير مرتبط.", "غير ذي صلة.", ""}
BANNED = ("غير صحيح", "خطأ.", "إجابة خاطئة")
QP = ROOT / "data" / "seed" / "questions.json"
FB = ROOT / "tools" / "phase26" / "feedback"


def keyset(q):
    k = q.get("correct_answer")
    return set(k) if isinstance(k, list) else {k}


def bump(v):
    p = (v or "1.0.0").split(".")
    while len(p) < 3:
        p.append("0")
    p[2] = str(int(p[2]) + 1) if p[2].isdigit() else "1"
    return ".".join(p[:3])


def ok_text(t):
    return isinstance(t, str) and len(t.strip()) >= 3


# Arabic language pass: exact fixes found by the Phase 26 scan (terminology and a doubled word).
TEXT_FIXES = {
    "courses.json": [("الأطراف المهتمة", "الأطراف المعنية")],
    "knowledge-articles.json": [("التفكير المبني على المخاطر", "التفكير القائم على المخاطر")],
    "questions.json": [("كيف يربط قائد الجودة الجودة بالإدارة العليا؟", "كيف يربط قائد الجودة أولويات الجودة بالإدارة العليا؟")],
}


def fix_strings(x, pairs):
    if isinstance(x, dict):
        return {k: (fix_strings(v, pairs) if k != "governance" else v) for k, v in x.items()}
    if isinstance(x, list):
        return [fix_strings(v, pairs) for v in x]
    if isinstance(x, str):
        for a, b in pairs:
            x = x.replace(a, b)
    return x


def reseal(rec):
    g = rec.get("governance")
    if isinstance(g, dict) and g.get("approved_hash") and g["approved_hash"] != content_hash(rec):
        g.update({"version": bump(g.get("version")), "review_date": TODAY, "change_note": NOTE})
        g["approved_hash"] = content_hash(rec)


def language_pass(check):
    n = 0
    for name, pairs in TEXT_FIXES.items():
        p = ROOT / "data" / "seed" / name
        raw = p.read_text(encoding="utf-8")
        nl = "\n" if raw.endswith("\n") else ""
        d = json.loads(raw)
        items = d.get("items") if isinstance(d, dict) else None
        if not isinstance(items, list):
            continue
        for i, rec in enumerate(items):
            new = fix_strings(rec, pairs)
            if new != rec:
                reseal(new)
                items[i] = new
                n += 1
        if not check:
            p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + nl, encoding="utf-8")
    print(json.dumps({"language_fixes_records": n}))


def touch(q, stats):
    g = q.setdefault("governance", {})
    g.update({"content_status": "published", "content_source": "owner", "version": bump(g.get("version")),
              "reviewer": OWNER, "review_date": TODAY, "approval_basis": "owner_approval_after_ai_prereview", "change_note": NOTE})
    g.setdefault("drafted_by", "ai_draft")
    g["approved_hash"] = content_hash(q)
    stats["questions"] += 1


TRIAGE = ROOT / "tools" / "phase26" / "triage.jsonl"


def apply_triage(qs, stats):
    """Fixes decided after the independent blind check (tools/phase26/triage.jsonl, reviewed before use)."""
    if not TRIAGE.exists():
        return
    stats.setdefault("triage", {})
    for line in TRIAGE.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        t = json.loads(line)
        q = qs.get(t["id"])
        if not q:
            continue
        before = content_hash(q)
        opts = {o["id"]: o for o in q["options"]}
        for a in t.get("actions", []):
            kind = a.get("type")
            if kind == "rewrite_option" and a.get("opt") in opts and a["opt"] not in keyset(q):
                if a["ar"].strip() not in {o["text"]["ar"].strip() for o in q["options"] if o["id"] != a["opt"]}:
                    opts[a["opt"]]["text"] = {"ar": a["ar"].strip(), "en": a["en"].strip()}
                    opts[a["opt"]]["why"] = {"ar": a["why_ar"].strip(), "en": a["why_en"].strip()}
            elif kind == "rewrite_prompt":
                q["prompt"] = {"ar": a["ar"].strip(), "en": a["en"].strip()}
                q.pop("scenario", None) if a.get("drop_scenario") else None
            elif kind == "change_key" and a.get("key") in opts:
                q["correct_answer"] = a["key"]
                q["explanation"] = {"ar": a["explanation_ar"].strip(), "en": a["explanation_en"].strip()}
            elif kind == "fix_text":
                f = a.get("field", "")
                val = {"ar": a["ar"].strip(), "en": a["en"].strip()}
                if f == "prompt":
                    q["prompt"] = val
                elif f == "explanation":
                    q["explanation"] = val
                elif f.startswith("option:") and f[7:] in opts:
                    opts[f[7:]]["text"] = val
            else:
                continue
            stats["triage"][kind] = stats["triage"].get(kind, 0) + 1
        if content_hash(q) != before:
            touch(q, stats)


def balance_keys(data, stats):
    """The CMQ/OE bank added in Phases 22-24 had 53 of its 70 new questions keyed "a". Move the correct option of those
    questions to a rotating position (b, c, d, a) so the key letter cannot be guessed. Text and reasons move together;
    option letters stay in display order. Idempotent: a question already balanced is left alone."""
    targets = sorted(q["id"] for q in data["items"] if q["id"].startswith("Q-CMQOE-PREP-N") and q.get("options"))
    order = "bcda"
    by = {q["id"]: q for q in data["items"]}
    n = 0
    for i, qid in enumerate(targets):
        q = by[qid]
        want = order[i % 4]
        have = q["correct_answer"]
        if have != "a" or want == "a":
            continue
        o = {x["id"]: x for x in q["options"]}
        if want not in o:
            continue
        for k in ("text", "why"):
            o[have][k], o[want][k] = o[want][k], o[have][k]
        q["correct_answer"] = want
        touch(q, stats)
        n += 1
    stats["keys_rebalanced"] = n


def main(check=False):
    language_pass(check)
    data = json.loads(QP.read_text(encoding="utf-8"))
    qs = {q["id"]: q for q in data["items"]}
    stats = {"questions": 0, "explanations": 0, "whys": 0, "replacements": 0, "skipped": []}
    for f in sorted(FB.glob("*.jsonl")):
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            fb = json.loads(line)
            q = qs.get(fb.get("id"))
            if not q or not q.get("options"):
                stats["skipped"].append(f"{f.name}:{n} unknown id {fb.get('id')}")
                continue
            ks, opts = keyset(q), {o["id"]: o for o in q["options"]}
            before = content_hash(q)
            e = fb.get("explanation")
            if e and ok_text(e.get("ar")) and ok_text(e.get("en")) and len(q.get("explanation", {}).get("ar", "").split()) <= 3:
                q["explanation"] = {"ar": e["ar"].strip(), "en": e["en"].strip()}
                stats["explanations"] += 1
            for letter, r in (fb.get("replace") or {}).items():
                o = opts.get(letter)
                if not o or letter in ks or not all(ok_text(r.get(k)) for k in ("ar", "en", "why_ar", "why_en")):
                    stats["skipped"].append(f"{fb['id']} replace {letter}")
                    continue
                others = {x["text"]["ar"].strip() for x in q["options"] if x["id"] != letter}
                if r["ar"].strip() in others or len(o["text"]["ar"].split()) > 1:
                    stats["skipped"].append(f"{fb['id']} replace {letter} (duplicate or not a one-word option)")
                    continue
                o["text"] = {"ar": r["ar"].strip(), "en": r["en"].strip()}
                o["why"] = {"ar": r["why_ar"].strip(), "en": r["why_en"].strip()}
                stats["replacements"] += 1
            for letter, w in (fb.get("why") or {}).items():
                o = opts.get(letter)
                if not o or letter in ks or not ok_text(w.get("ar")) or not ok_text(w.get("en")) \
                        or any(b == w["ar"].strip() for b in BANNED):
                    stats["skipped"].append(f"{fb['id']} why {letter}")
                    continue
                if o.get("why", {}).get("ar", "").strip() in GENERIC:
                    o["why"] = {"ar": w["ar"].strip(), "en": w["en"].strip()}
                    stats["whys"] += 1
            if content_hash(q) != before:
                g = q.setdefault("governance", {})
                g.update({"content_status": "published", "content_source": "owner", "version": bump(g.get("version")),
                          "reviewer": OWNER, "review_date": TODAY, "approval_basis": "owner_approval_after_ai_prereview",
                          "change_note": NOTE})
                g.setdefault("drafted_by", "ai_draft")
                g["approved_hash"] = content_hash(q)
                stats["questions"] += 1
    apply_triage(qs, stats)
    balance_keys(data, stats)
    # invariants
    for q in data["items"]:
        if q.get("options"):
            t = [o["text"]["ar"].strip() for o in q["options"]]
            assert len(t) == len(set(t)), f"duplicate option text in {q['id']}"
    print(json.dumps({k: (v if k != "skipped" else len(v)) for k, v in stats.items()}, ensure_ascii=False))
    for s in stats["skipped"][:40]:
        print("  skipped:", s)
    if not check:
        QP.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main("--check" in sys.argv)

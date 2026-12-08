# Shared helpers for Phase 20 course modules. (ar, en) pairs throughout.
S, A, K = "scenario", "application", "knowledge"
def blocks(c, w, s, m, e): return {"concept": c, "worked_example": w, "scenario": s, "common_mistake": m, "evidence": e}
def lesson(title, minutes, comps, objective, c, w, s, m, e, ex_q, ex_a):
    return {"title": title, "minutes": minutes, "competencies": comps, "objectives": [objective],
            "blocks": blocks(c, w, s, m, e), "exercise": (ex_q, ex_a)}
def o(a, e, wa="صحيح.", we="Correct."): return (a, e, wa, we)
def x(a, e, wa="غير صحيح.", we="Not correct."): return (a, e, wa, we)
def q(sfx, lk, comp, diff, fmt, p, opts, ok, ex):
    return dict(sfx=sfx, lk=lk, comp=comp, diff=diff, fmt=fmt, prompt=p, opts=[((a, e), (wa, we)) for a, e, wa, we in opts], ok=ok, expl=ex)
def mc(sfx, lk, comp, diff, fmt, p, right, wrongs, ex):
    """Correct option first; the builder rotates options by question id so the key is balanced."""
    return q(sfx, lk, comp, diff, fmt, p, [o(*right)] + [x(*w) for w in wrongs], 0, ex)

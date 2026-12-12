/**
 * Assessment engine (Phase 5, extended in Phase 7).
 * Pure functions: validation, grading, scoring, breakdowns. Subjective items are never
 * auto-graded — they stay `pending_review` until a named human reviewer scores them.
 * "I don't know" answers (UNKNOWN) are allowed where an assessment sets `allow_unknown`.
 */
export const QUESTION_TYPES = ['single_choice', 'multiple_choice', 'true_false', 'matching', 'scenario', 'case_study', 'short_answer', 'professional_judgment', 'evidence_review', 'document_review', 'practical_assignment', 'ai_evaluated_response'];
export const ASSESSMENT_KINDS = ['diagnostic', 'readiness', 'knowledge_quiz', 'scenario', 'practical', 'final', 'mock'];
export const AUTO_TYPES = ['single_choice', 'multiple_choice', 'true_false', 'matching'];
export const UNKNOWN = '__unknown__';
const uniq = a => [...new Set(a)];

export function validateQuestion(q) {
  const e = [];
  for (const k of ['id', 'category', 'competency', 'difficulty', 'type', 'prompt', 'weight', 'version', 'status', 'governance']) if (q?.[k] == null) e.push('missing_' + k);
  if (!QUESTION_TYPES.includes(q?.type)) e.push('bad_question_type');
  if (!(Number(q?.weight) > 0)) e.push('bad_weight');
  if (!['easy', 'medium', 'hard'].includes(q?.difficulty)) e.push('bad_difficulty');
  if (['single_choice', 'multiple_choice', 'true_false'].includes(q?.type) && (!Array.isArray(q.options) || q.options.length < 2)) e.push('missing_options');
  if (q?.type === 'matching' && (!Array.isArray(q.pairs) || q.pairs.length < 2)) e.push('missing_pairs');
  if (q?.type === 'single_choice' && Array.isArray(q.options) && !q.options.some(o => o.id === q.correct_answer)) e.push('correct_answer_not_an_option');
  if (q?.type === 'practical_assignment' && q.rubric && !q.rubric.length) e.push('empty_rubric');
  return uniq(e);
}

export function validateAssessment(a, questionIds = []) {
  const e = [];
  for (const k of ['id', 'slug', 'title', 'kind', 'question_ids', 'scoring', 'governance']) if (a?.[k] == null) e.push('missing_' + k);
  if (!ASSESSMENT_KINDS.includes(a?.kind)) e.push('bad_kind');
  if (!Array.isArray(a?.question_ids) || !a.question_ids.length) e.push('no_questions');
  if (a?.question_ids?.some(x => !questionIds.includes(x))) e.push('dangling_question');
  if (Array.isArray(a?.question_ids) && new Set(a.question_ids).size !== a.question_ids.length) e.push('duplicate_question');
  if (!(a?.scoring?.passing_score >= 0 && a.scoring.passing_score <= 100)) e.push('bad_passing_score');
  return uniq(e);
}

export function deterministicOrder(ids, seed = '') { return [...ids].sort((a, b) => hash(seed + a) - hash(seed + b) || a.localeCompare(b)); }
function hash(s) { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }

export function gradeQuestion(q, answer) {
  const max = Number(q.weight) || 1;
  if (answer === UNKNOWN) return { earned: 0, max, auto: true, unknown: true, correct: false, feedback: 'unknown' };
  let earned = 0, auto = true, feedback = '';
  switch (q.type) {
    case 'single_choice': case 'true_false': earned = answer === q.correct_answer ? max : 0; break;
    case 'multiple_choice': {
      const a = uniq(Array.isArray(answer) ? answer : []).sort(), b = uniq(q.correct_answer || []).sort();
      earned = JSON.stringify(a) === JSON.stringify(b) ? max : 0; break;
    }
    case 'matching': {
      const exp = q.correct_answer || {}; const keys = Object.keys(exp);
      earned = keys.length ? max * keys.filter(k => answer?.[k] === exp[k]).length / keys.length : 0; break;
    }
    default: auto = false; earned = 0; feedback = 'manual_review_required';
  }
  return { earned, max, auto, unknown: false, correct: auto && earned === max, feedback };
}

/** The option the learner chose and the correct option, each with its authored rationale (`why`). */
export function optionFeedback(q, answer) {
  if (!Array.isArray(q.options)) return null;
  return { chosen: q.options.find(o => o.id === answer) || null, correct: q.options.find(o => o.id === q.correct_answer) || null };
}

export function scoreAttempt(assessment, questions, answers, manualScores = {}) {
  let earned = 0, max = 0, pending = 0, unknown = 0;
  const detail = [];
  for (const q of questions) {
    const g = gradeQuestion(q, answers[q.id]);
    let e = g.earned;
    const reviewed = !g.auto && Number.isFinite(manualScores[q.id]);
    if (!g.auto) { if (reviewed) e = Math.max(0, Math.min(g.max, manualScores[q.id])); else pending++; }
    if (g.unknown) unknown++;
    earned += e; max += g.max;
    detail.push({ question_id: q.id, competency: q.competency, earned: e, max: g.max, auto: g.auto, unknown: g.unknown, correct: g.correct, reviewed });
  }
  const percent = max ? Math.round(earned / max * 100) : 0;
  return { earned, max, percent, pending_review: pending, unknown, passed: pending === 0 && percent >= assessment.scoring.passing_score, detail };
}

export function domainBreakdown(questions, detail) {
  const out = {};
  for (const q of questions) {
    const d = out[q.category] || (out[q.category] = { earned: 0, max: 0, percent: 0 });
    const x = detail.find(z => z.question_id === q.id);
    d.earned += x?.earned || 0; d.max += x?.max || 0;
  }
  for (const d of Object.values(out)) d.percent = d.max ? Math.round(d.earned / d.max * 100) : 0;
  return out;
}

/** Per-competency evidence from one attempt. Items still awaiting human review are not evidence yet. */
export function competencyBreakdown(questions, detail) {
  const out = {};
  for (const q of questions) {
    const x = detail.find(z => z.question_id === q.id);
    if (!x || (!x.auto && !x.reviewed)) continue;
    const d = out[q.competency] || (out[q.competency] = { earned: 0, max: 0, percent: 0, unknown: 0, items: 0 });
    d.earned += x.earned; d.max += x.max; d.items++; if (x.unknown) d.unknown++;
  }
  for (const d of Object.values(out)) d.percent = d.max ? Math.round(d.earned / d.max * 100) : 0;
  return out;
}

export function assessmentIntegrity(a) {
  const n = Number(a.integrity?.draw_count);
  return { randomize_questions: a.integrity?.randomize_questions !== false, randomize_options: a.integrity?.randomize_options === true,
    attempt_limit: a.integrity?.attempt_limit ?? null, time_limit_minutes: Number(a.integrity?.time_limit_minutes) > 0 ? Number(a.integrity.time_limit_minutes) : null,
    show_answers: a.integrity?.show_answers || 'after_submission',
    /* Phase 22: only an exam marked `timed: true` runs a clock; older seeds carry time_limit_minutes as a hint only. */
    timed: a.integrity?.timed === true && Number(a.integrity?.time_limit_minutes) > 0,
    draw_count: Number.isInteger(n) && n > 0 ? n : null, draw_keep: Array.isArray(a.integrity?.draw_keep) ? a.integrity.draw_keep : [],
    draw_by: ['course', 'bok'].includes(a.integrity?.draw_by) ? a.integrity.draw_by : 'module',
    /* Phase 24: a mock built on a body of knowledge draws a fixed number of items from each area (e.g. ASQ's 28/23/26/31/22/19/16). */
    draw_quota: a.integrity?.draw_quota && typeof a.integrity.draw_quota === 'object' && !Array.isArray(a.integrity.draw_quota) ? a.integrity.draw_quota : null };
}

/* ------------------------------------------------------------------ Phase 22: exam mode */

/**
 * Draw `count` questions from a pool for one attempt. Ids in `keep` are always included; the rest are taken in turn from
 * each group (a module or a course), so every part of the syllabus is covered and no group crowds out the others. The
 * draw is deterministic for a seed (learner + assessment + attempt number), so a resumed attempt sees the same paper,
 * and a new attempt sees a different one.
 */
export function drawQuestions(ids, { count, keep = [], seed = '', groupOf = () => '', quota = null } = {}) {
  const pool = uniq(ids);
  if (!count || count >= pool.length) return pool;
  if (quota) return drawByQuota(pool, { count, keep, seed, groupOf, quota });
  const kept = uniq(keep).filter(id => pool.includes(id)).slice(0, count);
  const groups = new Map();
  for (const id of deterministicOrder(pool.filter(id => !kept.includes(id)), seed)) {
    const g = String(groupOf(id) ?? '');
    if (!groups.has(g)) groups.set(g, []);
    groups.get(g).push(id);
  }
  const keys = deterministicOrder([...groups.keys()], seed + ':groups');
  const out = [...kept];
  for (let i = 0; out.length < count; i++) {
    let added = false;
    for (const k of keys) { const xs = groups.get(k); if (i < xs.length && out.length < count) { out.push(xs[i]); added = true; } }
    if (!added) break;
  }
  return out;
}

/**
 * Phase 24: draw with a quota per group (a body-of-knowledge area): each group gives up to its quota, in a seeded order;
 * when a group is short, the shortfall is filled round-robin from the other groups so the paper still has `count` items.
 */
export function drawByQuota(pool, { count, keep = [], seed = '', groupOf = () => '', quota = {} } = {}) {
  const kept = uniq(keep).filter(id => pool.includes(id)).slice(0, count);
  const groups = new Map();
  for (const id of deterministicOrder(pool.filter(id => !kept.includes(id)), seed)) {
    const g = String(groupOf(id) ?? '');
    if (!groups.has(g)) groups.set(g, []);
    groups.get(g).push(id);
  }
  const taken = new Map([...groups.keys()].map(k => [k, 0]));
  for (const id of kept) { const g = String(groupOf(id) ?? ''); taken.set(g, (taken.get(g) || 0) + 1); }
  const out = [...kept];
  const keys = deterministicOrder([...groups.keys()], seed + ':groups');
  for (const k of keys) {
    const want = Math.max(0, Number(quota[k] ?? 0) - (taken.get(k) || 0));
    const xs = groups.get(k);
    while (taken.get(k) < Number(quota[k] ?? 0) && xs.length && out.length < count && want > 0) { out.push(xs.shift()); taken.set(k, taken.get(k) + 1); }
  }
  for (let i = 0; out.length < count; i++) {
    let added = false;
    for (const k of keys) { const xs = groups.get(k); if (xs.length && out.length < count) { out.push(xs.shift()); added = true; } }
    if (!added) break;
  }
  return out;
}

/** The options of a question in a stable shuffled order for one attempt (ids and the answer key never change). */
export function orderOptions(options = [], seed = '') {
  const byId = new Map(options.map(o => [String(o.id), o]));
  return deterministicOrder([...byId.keys()], seed).map(id => byId.get(id));
}

/** Whole seconds left on an exam clock; null when the exam is not timed or has not started. */
export function secondsLeft(startedAt, limitMinutes, now = Date.now()) {
  const t = Date.parse(startedAt || '');
  if (!(limitMinutes > 0) || !Number.isFinite(t)) return null;
  return Math.max(0, Math.floor((t + limitMinutes * 60000 - now) / 1000));
}

/** Score per group (module or course) for an exam report: [{ key, earned, max, percent, items }]. */
export function groupBreakdown(questions, detail, groupOf = q => q.module_id) {
  const out = new Map();
  for (const q of questions) {
    const x = detail.find(z => z.question_id === q.id);
    if (!x || (!x.auto && !x.reviewed)) continue;
    const k = groupOf(q) ?? ''; // Phase 24: area 0 is a real group
    const d = out.get(k) || { key: k, earned: 0, max: 0, percent: 0, items: 0 };
    d.earned += x.earned; d.max += x.max; d.items++;
    out.set(k, d);
  }
  for (const d of out.values()) d.percent = d.max ? Math.round(d.earned / d.max * 100) : 0;
  return [...out.values()];
}

/**
 * Phase 24: confidence calibration. In a timed exam the learner may mark each answer "sure" or "guess"; after scoring,
 * an answer marked sure but wrong is a misconception to fix first, and a guess that happened to be right still needs study.
 */
export function confidenceReport(detail = [], confidence = {}) {
  const out = { sureRight: 0, sureWrong: 0, guessRight: 0, guessWrong: 0, marked: 0, sureWrongIds: [], guessRightIds: [] };
  for (const d of detail) {
    const c = confidence?.[d.question_id];
    if (!d.auto || d.unknown || (c !== 'sure' && c !== 'guess')) continue;
    out.marked++;
    if (c === 'sure') { if (d.correct) out.sureRight++; else { out.sureWrong++; out.sureWrongIds.push(d.question_id); } }
    else if (d.correct) { out.guessRight++; out.guessRightIds.push(d.question_id); } else out.guessWrong++;
  }
  return out;
}

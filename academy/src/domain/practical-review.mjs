/**
 * Practical work review (Phase 19, D-127). Pure functions.
 *
 * Subjective items (practical tasks, case studies, …) are never auto-graded. Two honest routes exist:
 *  1. Self-review — the learner scores their own answer against the rubric. Stored on the attempt as `self_review`;
 *     it NEVER changes the official score, `passed`, competency evidence, the passport's verified status or a certificate.
 *  2. Human review — a signed-in learner requests it; a named reviewer scores every criterion (Supabase queue). The result
 *     is applied through scoreAttempt(…, manualScores), exactly like any other reviewed item.
 * A rubric criterion is scored on three levels: meets (100%), partial (50%), not yet (0%), weighted by the criterion weight.
 */
import { AUTO_TYPES, scoreAttempt, competencyBreakdown, domainBreakdown } from './assessments.mjs';

export const LEVELS = ['meets', 'partial', 'not_yet'];
export const FACTOR = { meets: 1, partial: 0.5, not_yet: 0 };
export const MAX_ANSWER_CHARS = 8000;
export const MAX_FEEDBACK_CHARS = 4000;
export const MAX_OPEN_REQUESTS = 3;
export const REQUEST_STATES = ['open', 'assigned', 'completed', 'cancelled'];

export const isManual = q => !!q && !AUTO_TYPES.includes(q.type);

/** The rubric for one question: its course's practical-task rubric, else the generic rubric for its type, else the default one. */
export function rubricFor(q, { courseById = () => null, generic = {} } = {}) {
  const own = Array.isArray(q?.rubric) && q.rubric.length ? q.rubric : null;
  const course = q?.course_id ? courseById(q.course_id) : null;
  const fromCourse = q?.type === 'practical_assignment' && course?.practical_task?.rubric?.length ? course.practical_task.rubric : null;
  const g = generic[q?.type] || generic.default || [];
  const src = own || fromCourse || g;
  return src.map((r, i) => ({ id: r.id || `c${i + 1}`, weight: Number(r.weight) > 0 ? Number(r.weight) : 1, criterion: r.criterion, levels: r.levels || {} }));
}

/** 0–100 from the picks, or null while any criterion is unscored or a pick is not a known level. */
export function rubricPercent(rubric, picks) {
  if (!rubric?.length || !picks) return null;
  let got = 0, all = 0;
  for (const c of rubric) {
    const p = picks[c.id];
    if (!LEVELS.includes(p)) return null;
    got += c.weight * FACTOR[p]; all += c.weight;
  }
  return all ? Math.round(got / all * 100) : null;
}

/** The self-review summary for an attempt: per manual item and overall (weighted by question weight). Never official. */
export function selfSummary(questions, attempt, rubricOf) {
  const sr = attempt?.self_review || {};
  const items = questions.filter(isManual).map(q => ({ question_id: q.id, weight: Number(q.weight) || 1, percent: rubricPercent(rubricOf(q), sr[q.id]?.picks) }));
  const done = items.filter(i => i.percent != null);
  const w = done.reduce((s, i) => s + i.weight, 0);
  return { items, complete: items.length > 0 && done.length === items.length, any: done.length > 0,
    percent: w ? Math.round(done.reduce((s, i) => s + i.percent * i.weight, 0) / w) : null };
}

/** Store a self-review for one item; returns a new attempt (the official fields are untouched). */
export function withSelfReview(attempt, questionId, picks, now = new Date().toISOString()) {
  const clean = Object.fromEntries(Object.entries(picks || {}).filter(([, v]) => LEVELS.includes(v)));
  return { ...attempt, self_review: { ...(attempt.self_review || {}), [questionId]: { picks: clean, at: now } } };
}

const clip = (s, n) => { const t = String(s ?? ''); return t.length > n ? t.slice(0, n) + '…' : t; };
const answerText = a => typeof a === 'string' ? a : a == null ? '' : JSON.stringify(a);

/** What a reviewer sees: prompts, rubric, the learner's answers and self-scores. No e-mail, no other learner data. */
export function buildPayload({ assessment, questions, attempt, rubricOf }) {
  const items = questions.filter(isManual).map(q => ({
    question_id: q.id, type: q.type, prompt: q.prompt, weight: Number(q.weight) || 1,
    answer: clip(answerText(attempt.answers?.[q.id]), MAX_ANSWER_CHARS),
    rubric: rubricOf(q).map(c => ({ id: c.id, weight: c.weight, criterion: c.criterion, levels: c.levels })),
    self: attempt.self_review?.[q.id]?.picks || null
  }));
  return { v: 1, assessment: { id: assessment.id, slug: assessment.slug, title: assessment.title, passing_score: assessment.scoring?.passing_score ?? null },
    attempt: { id: attempt.id, attempt_no: attempt.attempt_no, submitted_at: attempt.submitted_at }, items };
}

/** Checks a reviewer's result against the payload (the database checks the same rules). */
export function validateResult(payload, result) {
  const errors = [];
  for (const it of payload?.items || []) {
    const r = result?.items?.[it.question_id];
    for (const c of it.rubric) if (!LEVELS.includes(r?.picks?.[c.id])) errors.push(`${it.question_id}:${c.id}`);
    if (String(r?.feedback || '').length > MAX_FEEDBACK_CHARS) errors.push(`${it.question_id}:feedback`);
  }
  if (String(result?.overall || '').length > MAX_FEEDBACK_CHARS) errors.push('overall');
  return errors;
}

/** Earned points per manual question from a completed review (criterion levels → percent of the question weight). */
export function manualScoresFrom(payload, result) {
  const out = {};
  for (const it of payload?.items || []) {
    const p = rubricPercent(it.rubric, result?.items?.[it.question_id]?.picks);
    if (p != null) out[it.question_id] = Math.round((Number(it.weight) || 1) * p) / 100;
  }
  return out;
}

/** Apply a completed human review to the attempt: official score, pass state and competency evidence are recomputed. */
export function applyReview({ assessment, questions, attempt, request }) {
  if (!request || request.status !== 'completed' || !request.result) return attempt;
  const manual = manualScoresFrom(request.payload, request.result);
  const s = scoreAttempt(assessment, questions, attempt.answers || {}, manual);
  return { ...attempt, score: s.percent, earned: s.earned, max: s.max, passed: s.passed, pending_review: s.pending_review, unknown: s.unknown,
    competency_breakdown: competencyBreakdown(questions, s.detail), domain_breakdown: domainBreakdown(questions, s.detail), detail: s.detail,
    human_review: { reference: request.reference, reviewer_name: request.reviewer_name || null, completed_at: request.completed_at || null,
      items: Object.fromEntries((request.payload?.items || []).map(it => [it.question_id, {
        percent: rubricPercent(it.rubric, request.result.items?.[it.question_id]?.picks),
        picks: request.result.items?.[it.question_id]?.picks || {}, feedback: request.result.items?.[it.question_id]?.feedback || '' }])),
      overall: request.result.overall || '' } };
}

/** The request for this attempt, preferring a live one over a cancelled one. */
export function requestFor(requests, attemptId) {
  const xs = (requests || []).filter(r => r.attempt_id === attemptId);
  return xs.find(r => r.status !== 'cancelled') || xs[0] || null;
}

export const openCount = requests => (requests || []).filter(r => r.status === 'open' || r.status === 'assigned').length;

/* The course pages' methodology line (41 courses) promised a reviewer for every practical task; shown with the honest wording. */
const METH = [['ومهمة عملية يقيّمها مراجع بشري مسمّى وفق معيار التقييم.', 'ومهمة عملية تقيّمها بنفسك وفق معيار التقييم، ويمكنك طلب مراجعتها من مراجع بشري مسمّى.'],
  ['and a practical task scored by a named human reviewer against the rubric.', 'and a practical task you score yourself against the rubric, with a named human reviewer on request.']];
export const honestMethodology = text => METH.reduce((s, [a, b]) => s.split(a).join(b), String(text || ''));

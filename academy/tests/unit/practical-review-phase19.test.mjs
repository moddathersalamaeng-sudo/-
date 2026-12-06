import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { rubricFor, rubricPercent, selfSummary, withSelfReview, buildPayload, validateResult, manualScoresFrom, applyReview, requestFor, openCount, isManual, LEVELS } from '../../src/domain/practical-review.mjs';
import { scoreAttempt } from '../../src/domain/assessments.mjs';

const rub = [{ id: 'c1', weight: 60, criterion: { en: 'A' } }, { id: 'c2', weight: 40, criterion: { en: 'B' } }];
const A = { id: 'ASM-P', slug: 'p', title: { en: 'P' }, scoring: { passing_score: 60 } };
const Q = [{ id: 'q1', type: 'single_choice', weight: 2, competency: 'X-1', category: 'iso', correct_answer: 'a' },
  { id: 'q2', type: 'practical_assignment', weight: 4, competency: 'X-2', category: 'iso', course_id: 'C1' }];
const course = { id: 'C1', practical_task: { rubric: [{ criterion: { en: 'Terms' }, weight: 20 }, { criterion: { en: 'Map' }, weight: 80 }] } };
const generic = JSON.parse(fs.readFileSync(new URL('../../data/seed/rubrics.json', import.meta.url))).items;
const G = Object.fromEntries(generic.map(r => [r.type, r.criteria]));
const rubricOf = q => rubricFor(q, { courseById: id => id === 'C1' ? course : null, generic: G });

test('generic rubrics: published, weights sum to 100, every level written in both languages', () => {
  for (const r of generic) {
    assert.equal(r.governance.content_status, 'published');
    assert.equal(r.criteria.reduce((s, c) => s + c.weight, 0), 100);
    for (const c of r.criteria) for (const l of LEVELS) { assert.ok(c.levels[l].ar.trim()); assert.ok(c.levels[l].en.trim()); }
  }
});

test('rubricFor: course rubric first (ids c1…), else generic by type, else default', () => {
  assert.deepEqual(rubricOf(Q[1]).map(c => [c.id, c.weight]), [['c1', 20], ['c2', 80]]);
  assert.equal(rubricOf({ id: 'x', type: 'practical_assignment' }).length, 4);
  assert.equal(rubricOf({ id: 'y', type: 'case_study' })[0].criterion.en, G.default[0].criterion.en);
  assert.equal(isManual(Q[0]), false); assert.equal(isManual(Q[1]), true);
});

test('rubricPercent: weighted, levels 100/50/0, null while incomplete or invalid', () => {
  assert.equal(rubricPercent(rub, { c1: 'meets', c2: 'partial' }), 80);
  assert.equal(rubricPercent(rub, { c1: 'not_yet', c2: 'meets' }), 40);
  assert.equal(rubricPercent(rub, { c1: 'meets' }), null);
  assert.equal(rubricPercent(rub, { c1: 'meets', c2: 'great' }), null);
});

test('self-review never changes the official score, pass state or evidence', () => {
  const s = scoreAttempt(A, Q, { q1: 'a', q2: 'my map' });
  const at = { id: 'at1', answers: { q1: 'a', q2: 'my map' }, score: s.percent, passed: s.passed, pending_review: s.pending_review, detail: s.detail };
  const at2 = withSelfReview(at, 'q2', { c1: 'meets', c2: 'meets', junk: 'x' });
  assert.deepEqual(Object.keys(at2.self_review.q2.picks), ['c1', 'c2']);
  for (const k of ['score', 'passed', 'pending_review', 'detail']) assert.deepEqual(at2[k], at[k]);
  const sum = selfSummary(Q, at2, rubricOf);
  assert.equal(sum.complete, true); assert.equal(sum.percent, 100);
  assert.equal(at2.pending_review, 1);
});

test('payload: only manual items, answer clipped, self picks included, no learner identity', () => {
  const at = withSelfReview({ id: 'at1', attempt_no: 1, submitted_at: '2026-12-06T10:00:00Z', answers: { q1: 'a', q2: 'x'.repeat(9000) } }, 'q2', { c1: 'meets', c2: 'partial' });
  const p = buildPayload({ assessment: A, questions: Q, attempt: at, rubricOf });
  assert.equal(p.items.length, 1); assert.equal(p.items[0].question_id, 'q2');
  assert.ok(p.items[0].answer.length <= 8001); assert.deepEqual(p.items[0].self, { c1: 'meets', c2: 'partial' });
  assert.ok(!JSON.stringify(p).includes('email'));
  assert.ok(Buffer.byteLength(JSON.stringify(p)) < 65536);
});

test('validateResult and manual scores; a completed review recomputes the official result', () => {
  const at = { id: 'at1', answers: { q1: 'a', q2: 'map' } };
  const p = buildPayload({ assessment: A, questions: Q, attempt: at, rubricOf });
  assert.deepEqual(validateResult(p, { items: { q2: { picks: { c1: 'meets' } } } }), ['q2:c2']);
  const result = { items: { q2: { picks: { c1: 'meets', c2: 'partial' }, feedback: 'good' } }, overall: 'ok' };
  assert.deepEqual(validateResult(p, result), []);
  assert.deepEqual(manualScoresFrom(p, result), { q2: 2.4 }); // 60% of weight 4
  const req = { status: 'completed', reference: 'CIA-R-2612-ABC123', reviewer_name: 'R', completed_at: '2026-12-07T00:00:00Z', payload: p, result };
  const s0 = scoreAttempt(A, Q, at.answers);
  const done = applyReview({ assessment: A, questions: Q, attempt: { ...at, score: s0.percent, pending_review: 1 }, request: req });
  assert.equal(done.pending_review, 0); assert.equal(done.score, Math.round((2 + 2.4) / 6 * 100)); assert.equal(done.passed, true);
  assert.equal(done.human_review.items.q2.percent, 60); assert.equal(done.human_review.reviewer_name, 'R');
  assert.ok(done.competency_breakdown['X-2']);
  assert.equal(applyReview({ assessment: A, questions: Q, attempt: at, request: { ...req, status: 'assigned' } }), at);
});

test('requestFor prefers a live request; openCount counts open and assigned', () => {
  const xs = [{ attempt_id: 'a', status: 'cancelled' }, { attempt_id: 'a', status: 'open' }, { attempt_id: 'b', status: 'assigned' }, { attempt_id: 'c', status: 'completed' }];
  assert.equal(requestFor(xs, 'a').status, 'open'); assert.equal(requestFor(xs, 'z'), null);
  assert.equal(openCount(xs), 2);
});

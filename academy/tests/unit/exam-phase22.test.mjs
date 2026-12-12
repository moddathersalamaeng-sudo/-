/**
 * Phase 22 — exam mode (src/domain/assessments.mjs): the per-attempt draw, option shuffle, the clock and the score per
 * module; the seed (41 timed finals drawn from the whole course bank, four mock exams); strings in both languages.
 */
import test from 'node:test';
import assert from 'node:assert/strict';
import * as A from '../../src/domain/assessments.mjs';
import { sanitizeDraft } from '../../src/domain/guided.mjs';
import { academyOfAssessment, ASSESSMENT_TYPE } from '../../src/domain/academies.mjs';
import { json } from './_util.mjs';

const ids = [...Array(30)].map((_, i) => 'Q' + String(i).padStart(2, '0'));
const groupOf = id => 'M' + (Number(id.slice(1)) % 3);

test('draw: the requested count, kept ids always in, no duplicates, every group covered evenly', () => {
  const d = A.drawQuestions(ids, { count: 12, keep: ['Q29'], seed: 's1', groupOf });
  assert.equal(d.length, 12);
  assert.ok(d.includes('Q29'));
  assert.equal(new Set(d).size, 12);
  const per = d.filter(x => x !== 'Q29').reduce((m, x) => (m[groupOf(x)] = (m[groupOf(x)] || 0) + 1, m), {});
  assert.ok(Math.max(...Object.values(per)) - Math.min(...Object.values(per)) <= 1, JSON.stringify(per));
});

test('draw: same seed, same paper; another attempt, another paper; no count returns the pool', () => {
  const a = A.drawQuestions(ids, { count: 10, seed: 'u|final|1', groupOf });
  assert.deepEqual(a, A.drawQuestions(ids, { count: 10, seed: 'u|final|1', groupOf }));
  assert.notDeepEqual([...a].sort(), [...A.drawQuestions(ids, { count: 10, seed: 'u|final|2', groupOf })].sort());
  assert.deepEqual(A.drawQuestions(ids, { count: null }), ids);
  assert.deepEqual(A.drawQuestions(ids, { count: 99 }), ids);
});

test('options: shuffled per seed, same set, answer key untouched', () => {
  const q = { options: ['a', 'b', 'c', 'd'].map(id => ({ id, text: id })), correct_answer: 'c' };
  const o = A.orderOptions(q.options, 'x');
  assert.deepEqual(o.map(x => x.id).sort(), ['a', 'b', 'c', 'd']);
  assert.deepEqual(o, A.orderOptions(q.options, 'x'));
  assert.equal(A.gradeQuestion({ ...q, type: 'single_choice', weight: 1 }, 'c').correct, true);
});

test('clock: seconds left, floor at zero, null when untimed or not started', () => {
  const now = Date.parse('2026-12-11T10:00:00Z');
  assert.equal(A.secondsLeft('2026-12-11T09:30:00Z', 90, now), 3600);
  assert.equal(A.secondsLeft('2026-12-11T08:00:00Z', 90, now), 0);
  assert.equal(A.secondsLeft(null, 90, now), null);
  assert.equal(A.secondsLeft('2026-12-11T09:30:00Z', null, now), null);
});

test('integrity: draw settings read safely', () => {
  const i = A.assessmentIntegrity({ integrity: { timed: true, time_limit_minutes: 90, draw_count: 60, draw_keep: ['X'], draw_by: 'course' } });
  assert.deepEqual([i.timed, i.time_limit_minutes, i.draw_count, i.draw_keep, i.draw_by], [true, 90, 60, ['X'], 'course']);
  assert.equal(A.assessmentIntegrity({ integrity: { time_limit_minutes: 30 } }).timed, false, 'a time hint without timed:true runs no clock');
  const j = A.assessmentIntegrity({ integrity: { time_limit_minutes: 0, draw_count: 'x' } });
  assert.deepEqual([j.time_limit_minutes, j.draw_count, j.draw_by], [null, null, 'module']);
});

test('group breakdown: per module, unreviewed manual items left out', () => {
  const qs = [{ id: 'a', module_id: 'M1' }, { id: 'b', module_id: 'M1' }, { id: 'c', module_id: 'M2' }, { id: 'd', module_id: 'M2' }];
  const detail = [{ question_id: 'a', earned: 1, max: 1, auto: true }, { question_id: 'b', earned: 0, max: 1, auto: true },
    { question_id: 'c', earned: 1, max: 1, auto: true }, { question_id: 'd', earned: 0, max: 1, auto: false, reviewed: false }];
  const g = Object.fromEntries(A.groupBreakdown(qs, detail).map(x => [x.key, [x.percent, x.items]]));
  assert.deepEqual(g, { M1: [50, 2], M2: [100, 1] });
});

test('draft: a timed exam keeps its start time even with no answers yet', () => {
  const now = Date.parse('2026-12-11T10:00:00Z');
  const d = { assessment_id: 'A', attempt_no: 1, answers: {}, updated_at: '2026-12-11T09:59:00Z', started_at: '2026-12-11T09:40:00Z' };
  assert.equal(sanitizeDraft(d, { assessmentId: 'A', attemptNo: 1, questionIds: ['x'], now })?.started_at, '2026-12-11T09:40:00Z');
  assert.equal(sanitizeDraft({ ...d, started_at: undefined }, { assessmentId: 'A', attemptNo: 1, questionIds: ['x'], now }), null);
});

test('seed: every Phase 20 final is a timed exam drawn from a bank larger than its paper', () => {
  const asm = json('data/seed/assessments.json').items;
  const qids = new Set(json('data/seed/questions.json').items.map(q => q.id));
  const finals = asm.filter(a => a.kind === 'final' && a.integrity?.draw_count);
  assert.equal(finals.length, 41);
  for (const a of finals) {
    assert.deepEqual(A.validateAssessment(a, [...qids]), [], a.id);
    assert.equal(a.integrity.time_limit_minutes, a.estimated_minutes, a.id);
    assert.equal(a.integrity.timed, true, a.id);
    assert.ok(a.question_ids.length > a.integrity.draw_count, a.id);
    assert.equal(a.integrity.randomize_options, true, a.id);
    for (const k of a.integrity.draw_keep) assert.ok(a.question_ids.includes(k), a.id);
  }
});

test('seed: four mock exams, one per academy, listed under their academy (plus certification mocks from Phase 24)', () => {
  const asm = json('data/seed/assessments.json').items;
  const mocks = asm.filter(a => a.kind === 'mock');
  assert.deepEqual(mocks.filter(a => !a.certification_id).map(a => academyOfAssessment(a)).sort(), ['excellence', 'iso', 'pmi', 'quality']);
  for (const a of mocks) {
    assert.equal(ASSESSMENT_TYPE(a), 'mock');
    assert.ok(a.question_ids.length >= a.integrity.draw_count * 4, a.id);
    assert.ok(a.integrity.time_limit_minutes >= 120, a.id);
    assert.equal(a.governance.content_status, 'published');
  }
});

test('strings: exam mode text in both languages', () => {
  const ar = json('data/i18n/ar.json').ex22, en = json('data/i18n/en.json').ex22;
  const keys = o => Object.entries(o).flatMap(([k, v]) => typeof v === 'object' ? keys(v).map(x => k + '.' + x) : [k]).sort();
  assert.deepEqual(keys(ar), keys(en));
});

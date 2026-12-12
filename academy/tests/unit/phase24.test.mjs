import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { drawQuestions, drawByQuota, assessmentIntegrity, groupBreakdown } from '../../src/domain/assessments.mjs';
import { sanitizeDraft } from '../../src/domain/guided.mjs';

const json = p => JSON.parse(readFileSync(new URL('../../' + p, import.meta.url), 'utf8'));
const asms = json('data/seed/assessments.json').items;
const qs = new Map(json('data/seed/questions.json').items.map(q => [q.id, q]));
const mock = asms.find(a => a.id === 'ASM-CMQOE-MOCK-2026');

test('seed: the CMQ/OE 2026 mock draws 165 questions in 258 minutes with the ASQ 2026 area counts', () => {
  assert.ok(mock, 'mock exists');
  const i = assessmentIntegrity(mock);
  assert.equal(i.draw_by, 'bok'); assert.equal(i.draw_count, 165); assert.equal(i.timed, true); assert.equal(mock.integrity.time_limit_minutes, 258);
  assert.deepEqual(Object.values(i.draw_quota).reduce((x, y) => x + y, 0), 165);
  const cert = json('data/seed/certifications.json').items.find(c => c.id === mock.certification_id);
  assert.deepEqual(Object.values(mock.integrity.draw_quota), cert.domains.map(d => d.questions));
  for (const id of mock.question_ids) {
    const q = qs.get(id);
    assert.ok(q && q.type === 'single_choice' && q.governance.content_status === 'published', id);
    assert.ok(Number.isInteger(mock.bok_areas[id]) && mock.bok_areas[id] >= 0 && mock.bok_areas[id] <= 6, id);
  }
  assert.match(mock.description.en, /not ASQ/);
});

test('draw: a paper meets every area quota and differs between attempts', () => {
  const groupOf = id => mock.bok_areas[id];
  const p1 = drawQuestions(mock.question_ids, { count: 165, seed: 'u1:a:1', groupOf, quota: mock.integrity.draw_quota });
  const p2 = drawQuestions(mock.question_ids, { count: 165, seed: 'u1:a:2', groupOf, quota: mock.integrity.draw_quota });
  assert.equal(p1.length, 165); assert.equal(new Set(p1).size, 165);
  const by = {}; for (const id of p1) by[groupOf(id)] = (by[groupOf(id)] || 0) + 1;
  for (const [k, n] of Object.entries(mock.integrity.draw_quota)) assert.equal(by[k], n, 'area ' + k);
  assert.notDeepEqual(p1, p2);
  assert.deepEqual(drawQuestions(mock.question_ids, { count: 165, seed: 'u1:a:1', groupOf, quota: mock.integrity.draw_quota }), p1);
});

test('draw: a short area is filled from the others so the paper keeps its size', () => {
  const ids = ['a1', 'b1', 'b2', 'b3', 'b4', 'c1', 'c2', 'c3'];
  const out = drawByQuota(ids, { count: 6, seed: 's', groupOf: id => id[0], quota: { a: 3, b: 2, c: 1 } });
  assert.equal(out.length, 6); assert.ok(out.includes('a1'));
});

test('report: area 0 is scored as its own group', () => {
  const qq = [{ id: 'x', a: 0 }, { id: 'y', a: 1 }];
  const g = groupBreakdown(qq, [{ question_id: 'x', auto: true, earned: 1, max: 1 }, { question_id: 'y', auto: true, earned: 0, max: 1 }], q => q.a);
  assert.deepEqual(g.map(x => [x.key, x.percent]).sort(), [[0, 100], [1, 0]]);
});

test('new CMQ/OE questions: bilingual, four options with reasons, and the key is not usually the longest option', () => {
  const nq = [...qs.values()].filter(q => /^Q-CMQOE-PREP-N/.test(q.id));
  assert.equal(nq.length, 70);
  let longest = 0;
  for (const q of nq) {
    assert.equal(q.options.length, 4, q.id);
    for (const o of q.options) assert.ok(o.text.ar && o.text.en && o.why.ar && o.why.en, q.id + o.id);
    assert.ok(q.explanation.ar.length > 60 && q.explanation.en.length > 60, q.id);
    const max = q.options.reduce((m, o) => o.text.en.length > m.text.en.length ? o : m);
    if (max.id === q.correct_answer) longest++;
  }
  assert.ok(longest / nq.length <= 0.5, `${longest} of ${nq.length} keys are the longest option`);
});

test('draft: flags survive only for questions on the paper', () => {
  const now = Date.parse('2026-12-12T10:00:00Z');
  const base = { assessment_id: 'A', answers: { q1: 'a' }, updated_at: '2026-12-12T09:00:00Z' };
  assert.deepEqual(sanitizeDraft({ ...base, flags: ['q2', 'zz'] }, { assessmentId: 'A', questionIds: ['q1', 'q2'], now }).flags, ['q2']);
  assert.equal('flags' in sanitizeDraft({ ...base, flags: ['zz'] }, { assessmentId: 'A', questionIds: ['q1', 'q2'], now }), false);
});

test('player: the bok mock is paged by area, ten questions to a page', async () => {
  const { buildStages } = await import('../../src/domain/guided.mjs');
  const groupOf = id => mock.bok_areas[id];
  const paper = drawQuestions(mock.question_ids, { count: 165, seed: 'x', groupOf, quota: mock.integrity.draw_quota }).map(id => qs.get(id));
  const st = buildStages(paper.sort((x, y) => groupOf(x.id) - groupOf(y.id)), { max: 10, keyOf: q => 'bok:' + groupOf(q.id) });
  assert.ok(st.length <= 21 && st.length >= 17, String(st.length));
  assert.ok(st.every(s => s.question_ids.length <= 10 && /^bok:[0-6]$/.test(s.competency)));
  assert.equal(st.reduce((n, s) => n + s.question_ids.length, 0), 165);
});

test('CMQ/OE preparation bank: the key is no longer the longest option in most items', () => {
  const old = [...qs.values()].filter(q => /^Q-CMQOE-PREP-[LB]\d\d$/.test(q.id) && q.type === 'single_choice');
  assert.equal(old.length, 70);
  const longest = old.filter(q => q.options.reduce((m, o) => o.text.en.length > m.text.en.length ? o : m).id === q.correct_answer).length;
  assert.ok(longest / old.length <= 0.55, `${longest} of ${old.length}`);
  for (const q of old) for (const o of q.options) assert.ok(o.why.ar && o.why.en && o.text.ar && o.text.en, q.id + o.id);
});

test('CMQ/OE lessons: each has an exam-focus block in both languages with points to apply', () => {
  const c = json('data/seed/courses.json').items.find(x => x.id === 'CRS-CMQOE-PREP');
  for (const l of c.modules.flatMap(m => m.lessons)) {
    const b = l.content_blocks.find(x => x.type === 'exam_focus');
    assert.ok(b, l.id);
    assert.ok((b.text.ar.match(/^- /gm) || []).length >= 4 && (b.text.en.match(/^- /gm) || []).length >= 4, l.id);
    assert.equal((b.text.ar.match(/^- /gm) || []).length, (b.text.en.match(/^- /gm) || []).length, l.id);
  }
  assert.doesNotMatch(JSON.stringify(c.modules), / he links /);
});

test('confidence: sure-but-wrong answers are listed first; guesses and unmarked items are counted apart', async () => {
  const { confidenceReport } = await import('../../src/domain/assessments.mjs');
  const detail = [
    { question_id: 'a', auto: true, correct: true }, { question_id: 'b', auto: true, correct: false },
    { question_id: 'c', auto: true, correct: true }, { question_id: 'd', auto: true, correct: false },
    { question_id: 'e', auto: true, correct: false }, { question_id: 'f', auto: false, correct: false }];
  const r = confidenceReport(detail, { a: 'sure', b: 'sure', c: 'guess', d: 'guess', f: 'sure', g: 'sure' });
  assert.deepEqual([r.sureRight, r.sureWrong, r.guessRight, r.guessWrong, r.marked], [1, 1, 1, 1, 4]);
  assert.deepEqual(r.sureWrongIds, ['b']);
  const now = Date.parse('2026-12-12T10:00:00Z');
  const d = sanitizeDraft({ assessment_id: 'A', answers: { q1: 'a' }, updated_at: '2026-12-12T09:00:00Z', confidence: { q1: 'sure', q2: 'maybe', zz: 'guess' } }, { assessmentId: 'A', questionIds: ['q1', 'q2'], now });
  assert.deepEqual(d.confidence, { q1: 'sure' });
});

test('arabic counter labels: the noun under a number takes the form that number needs', async () => {
  const { arabicCountLabel } = await import('../../src/core/i18n.js');
  assert.equal(arabicCountLabel(20, 'مراحل'), 'مرحلة');
  assert.equal(arabicCountLabel(5, 'مراحل'), 'مراحل');
  assert.equal(arabicCountLabel(165, 'سؤالًا'), 'سؤالًا');
  assert.equal(arabicCountLabel(100, 'سؤالًا'), 'سؤال');
  assert.equal(arabicCountLabel(7, 'سؤالًا'), 'أسئلة');
  assert.equal(arabicCountLabel(258, 'دقيقة (وقت محدد)'), 'دقيقة (وقت محدد)');
  assert.equal(arabicCountLabel(3, 'درجة النجاح'), 'درجة النجاح');
});

test('CMQ/OE readiness: the full mock feeds the same area reading as the diagnostic', async () => {
  const { bokAreaResults, readinessIndex } = await import('../../src/domain/quality.mjs');
  const cert = json('data/seed/certifications.json').items.find(c => c.id === 'CERT-CMQOE');
  const byArea = {}; for (const [id, k] of Object.entries(mock.bok_areas)) (byArea[k] ||= []).push(id);
  const detail = Object.keys(mock.integrity.draw_quota).flatMap(k => byArea[k].slice(0, 2).map((id, j) => ({ question_id: id, auto: true, earned: j ? 0 : 1, max: 1, correct: !j })));
  const r = bokAreaResults([{ assessment_id: mock.id, submitted_at: '2026-12-12T10:00:00Z', detail }], mock, cert.domains);
  assert.ok(r.attempt);
  assert.ok(r.areas.every(a => a.percent === 50));
  assert.equal(readinessIndex(r.areas), 50);
});

test('CMQ/OE key terms: at least 40 entries, each English term with an Arabic name and a meaning in both languages', () => {
  const c = json('data/seed/courses.json').items.find(x => x.id === 'CRS-CMQOE-PREP');
  assert.ok(c.glossary.length >= 40);
  assert.equal(new Set(c.glossary.map(x => x.term.toLowerCase())).size, c.glossary.length);
  for (const x of c.glossary) assert.ok(/[A-Za-z]/.test(x.term) && /[ء-ي]/.test(x.ar) && x.def.ar.length > 10 && x.def.en.length > 10, x.term);
  assert.equal(c.governance.approved_hash.length, 64);
});

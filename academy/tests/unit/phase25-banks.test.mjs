import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const json = p => JSON.parse(readFileSync(new URL('../../' + p, import.meta.url), 'utf8'));
const items = json('data/seed/questions.json').items;
const longestIsKey = (q, lang) => q.options.reduce((a, o) => (o.text[lang].length > a.text[lang].length ? o : a)).id === q.correct_answer;

for (const prefix of ['CRS-Q-SUPPLIER', 'CRS-Q-CAPA', 'CRS-Q-AUDIT', 'CRS-QMS-201', 'CRS-Q-COQ', 'CRS-LSS-GB', 'CRS-Q-TOOLS', 'CRS-Q-SPC', 'CRS-ISO-9001-F', 'CRS-ISO-9001-IMP', 'CRS-ISO-9001-AUD', 'CRS-ISO-14001-F', 'CRS-ISO-14001-AUD', 'CRS-ISO-45001-F', 'CRS-ISO-45001-AUD', 'CRS-ISO-27001-F', 'CRS-ISO-27001-AUD', 'CRS-ISO-IMS', 'CRS-ISO-101', 'CRS-ISO-NC', 'CRS-ISO-READ', 'CRS-ISO-AUD', 'CRS-ISO-RISK', 'CRS-PMO-KPI', 'CRS-PMO-DESIGN', 'CRS-PMP-PREP', 'CRS-PM-AGILE', 'CRS-P3O-101', 'CRS-PM-101', 'CRS-EX-RADAR', 'CRS-EX-AWARD', 'CRS-EX-SUSTAIN', 'CRS-EX-EVID', 'CRS-EX-SA', 'CRS-EX-PLAN', 'CRS-EFQM-101', 'CRS-PFM-PRIOR', 'CRS-PM-STAKE', 'CRS-PM-SSC', 'CRS-PM-RISK', 'CRS-CMQOE-PREP']) {
  const bank = items.filter(q => q.course_id === prefix && q.options?.length > 2);
  test(`${prefix} bank: the right answer is no longer given away by being the longest option`, () => {
    for (const lang of ['ar', 'en']) {
      const share = bank.filter(q => longestIsKey(q, lang)).length / bank.length;
      assert.ok(share <= 0.4, `${lang}: ${Math.round(share * 100)}%`);
    }
  });
  test(`${prefix} bank: every rewritten wrong option keeps a reason and distinct text`, () => {
    for (const q of bank) {
      assert.ok(q.options.some(o => o.id === q.correct_answer), q.id);
      for (const lang of ['ar', 'en']) assert.equal(new Set(q.options.map(o => o.text[lang])).size, q.options.length, `${q.id} ${lang}`);
      for (const o of q.options) if (o.id !== q.correct_answer && o.why) assert.ok(o.why.ar && o.why.en, `${q.id} ${o.id}`);
      assert.equal(q.governance.approved_hash.length, 64);
    }
  });
}

const diagnostics = items.filter(q => !q.course_id && q.options?.length > 2 && q.options.some(o => o.id === q.correct_answer));
test('readiness and route diagnostics: the right answer is no longer given away by being the longest option', () => {
  assert.ok(diagnostics.length >= 100);
  for (const lang of ['ar', 'en']) {
    const share = diagnostics.filter(q => longestIsKey(q, lang)).length / diagnostics.length;
    assert.ok(share <= 0.4, `${lang}: ${Math.round(share * 100)}%`);
  }
  for (const q of diagnostics) for (const lang of ['ar', 'en']) assert.equal(new Set(q.options.map(o => o.text[lang])).size, q.options.length, `${q.id} ${lang}`);
});

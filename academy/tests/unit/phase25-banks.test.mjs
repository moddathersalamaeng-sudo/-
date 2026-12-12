import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const json = p => JSON.parse(readFileSync(new URL('../../' + p, import.meta.url), 'utf8'));
const items = json('data/seed/questions.json').items;
const longestIsKey = (q, lang) => q.options.reduce((a, o) => (o.text[lang].length > a.text[lang].length ? o : a)).id === q.correct_answer;

for (const prefix of ['Q-Q-SUPPLIER-', 'Q-Q-CAPA-', 'Q-Q-AUDIT-', 'Q-QMS-201-', 'Q-Q-COQ-', 'Q-LSS-GB-', 'Q-Q-TOOLS-', 'Q-Q-SPC-']) {
  const bank = items.filter(q => q.id.startsWith(prefix) && q.options?.length);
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

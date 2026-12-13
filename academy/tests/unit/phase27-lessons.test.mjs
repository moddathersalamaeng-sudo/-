import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

/* Phase 27 (owner request, 13 Dec 2026): no lesson explanation restates itself in a second paragraph. */
const courses = JSON.parse(readFileSync(new URL('../../data/seed/courses.json', import.meta.url), 'utf8')).items;
const words = s => new Set(s.match(/[؀-ۿ]{3,}/g) || []);
const overlap = (a, b) => { const x = words(a), y = words(b); let n = 0; for (const w of x) if (y.has(w)) n++; return n / Math.max(1, Math.min(x.size, y.size)); };

test('no concept block repeats its first paragraph in the second (Arabic word overlap at most 25%)', () => {
  const bad = [];
  for (const c of courses) for (const m of c.modules || []) for (const l of m.lessons || []) for (const b of l.content_blocks || []) {
    if (b.type !== 'concept') continue;
    const ps = String(b.text.ar).split(/\n{2,}/).filter(p => p.trim());
    if (ps.length > 1 && overlap(ps[0], ps[1]) > 0.25) bad.push(l.id);
  }
  assert.deepEqual(bad, []);
});

test('every merged explanation is bilingual and non-empty', () => {
  const ids = ['CRS-PM-RISK-L03', 'CRS-Q-SPC-L02', 'CRS-CMQOE-PREP-L01', 'CRS-CMQOE-PREP-L02', 'CRS-ISO-101-L01'];
  for (const c of courses) for (const m of c.modules || []) for (const l of m.lessons || []) {
    if (!ids.includes(l.id)) continue;
    const b = l.content_blocks.find(x => x.type === 'concept');
    assert.ok(b.text.ar.length > 200 && b.text.en.length > 200, l.id);
    assert.ok(!/\n\n/.test(b.text.ar) && !/\n\n/.test(b.text.en), l.id);
  }
});

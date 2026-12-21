/* Phase 28 — visual polish: one icon set, the new home sections, and Arabic day counts. */
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { fixArabicCounts } from '../../src/core/i18n.js';

const root = new URL('../../', import.meta.url);
const read = p => readFileSync(new URL(p, root), 'utf8');
const ar = JSON.parse(read('data/i18n/ar.json'));
const en = JSON.parse(read('data/i18n/en.json'));

test('every icon is a single path drawn on the 24 grid, and the Lucide licence ships with them', () => {
  const dom = read('src/core/dom.js');
  const icons = [...dom.matchAll(/^  ([a-z]+): '([^']+)'/gm)];
  assert.ok(icons.length >= 65, String(icons.length));
  for (const [, name, d] of icons) assert.match(d, /^M[\d.\s-]/, name);
  assert.ok(existsSync(new URL('assets/icons/LICENSE-lucide.txt', root)));
  assert.match(read('assets/icons/LICENSE-lucide.txt'), /ISC License/);
});

test('home: hero band, real screens and the instructor section have their texts and images in both languages', () => {
  for (const d of [ar, en]) {
    for (const k of ['title1', 'title2', 'lede', 'cta1', 'cta2']) assert.ok(d.p28.hero[k], k);
    for (const k of ['years', 'iso', 'orgs', 'people']) assert.ok(d.p28.coach.f[k] && d.p28.coach.n[k], k);
  }
  for (const f of ['hero', 'fig', 'kc']) for (const l of ['ar', 'en']) assert.ok(existsSync(new URL(`assets/img/screens/${f}-${l}.webp`, root)), f + l);
  assert.ok(existsSync(new URL('assets/img/instructor.webp', root)));
  const home = read('src/views/home.js');
  assert.match(home, /home-band/); assert.match(home, /data-meet|meet: 'instructor'/);
  assert.equal((home.match(/h\('h1'/g) || []).length, 1, 'one h1 on the home page');
});

test('Arabic day counts agree with the number', () => {
  assert.equal(fixArabicCounts('4 يوم'), '4 أيام');
  assert.equal(fixArabicCounts('12 يوم'), '12 يومًا');
  assert.equal(fixArabicCounts('2 يوم'), '2 يومان');
});

test('course labels no longer show internal wording', () => {
  assert.notEqual(ar.courses.eyebrow, 'محرك التعلم');
  assert.notEqual(en.courses.eyebrow, 'Learning engine');
});

test('academy pages: real training photos from the owner, with alt text and captions in both languages', () => {
  const land = read('src/ui/landing.js');
  for (const ph of ['training-iso14001', 'training-handover-1', 'training-handover-2']) {
    assert.ok(land.includes(`'${ph}'`), ph);
    assert.ok(existsSync(new URL(`assets/img/photos/${ph}.webp`, root)), ph);
    for (const d of [ar, en]) assert.ok(d.p28.photo[ph].alt && d.p28.photo[ph].cap, ph);
  }
});

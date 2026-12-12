import test from 'node:test';
import assert from 'node:assert/strict';
import { CloudMirrorAdapter } from '../../src/data/adapters/cloud-mirror.js';
import { LocalStorageAdapter } from '../../src/data/adapters/local-storage.js';

function memStorage() {
  const m = new Map();
  return { getItem: k => (m.has(k) ? m.get(k) : null), setItem: (k, v) => m.set(k, String(v)), removeItem: k => m.delete(k),
    key: i => [...m.keys()][i] ?? null, get length() { return m.size; } };
}
/** A tiny stand-in for supabase-js over user_data, enforcing one user's rows. */
function fakeSb(rows = new Map(), { fail = false } = {}) {
  const calls = [];
  return { rows, calls, from: () => ({
    upsert: async (list) => { calls.push(['upsert', list.map(r => r.key)]); if (fail) return { error: new Error('down') }; for (const r of list) rows.set(r.key, r.value); return { error: null }; },
    select: () => ({ like: async (_c, pat) => { calls.push(['select', pat]); const pre = pat.slice(0, -1);
      return { data: [...rows].filter(([k]) => k.startsWith(pre)).map(([key, value]) => ({ key, value })), error: null }; } })
  }) };
}
const env = items => JSON.stringify({ schema: 1, updatedAt: '2026-12-12T00:00:00Z', items });

test('signed in: a write is kept on the device and sent to the account under the same key', async () => {
  const storage = memStorage(); const sb = fakeSb();
  const a = new CloudMirrorAdapter({ local: new LocalStorageAdapter({ storage, userId: 'local' }), client: async () => sb, userId: async () => 'u1', delay: 1 });
  await a.write('assessment_attempts', [{ id: 'x1', score: 80 }]);
  await a.push();
  assert.deepEqual(JSON.parse(sb.rows.get('cia:v1:local:assessment_attempts')).items, [{ id: 'x1', score: 80 }]);
  assert.equal(sb.rows.get('cia:v1:local:assessment_attempts'), storage.getItem('cia:v1:local:assessment_attempts'));
});

test('on start: the account copy and the device copy are merged record by record, nothing is lost', async () => {
  const storage = memStorage();
  storage.setItem('cia:v1:local:assessment_attempts', env([{ id: 'a', submitted_at: '2026-12-01' }]));
  const sb = fakeSb(new Map([['cia:v1:local:assessment_attempts', env([{ id: 'b', submitted_at: '2026-12-02' }])],
    ['cia:v1:local:prefs', env([{ id: 'ui', theme: 'dark' }])], ['iso9001tk:v1', '{"other":"tool"}']]));
  const a = new CloudMirrorAdapter({ local: new LocalStorageAdapter({ storage, userId: 'local' }), client: async () => sb, userId: async () => 'u1', delay: 1 });
  const changed = await a.pull();
  assert.equal(changed, 1);
  const ids = JSON.parse(storage.getItem('cia:v1:local:assessment_attempts')).items.map(x => x.id).sort();
  assert.deepEqual(ids, ['a', 'b']);
  assert.deepEqual(JSON.parse(sb.rows.get('cia:v1:local:assessment_attempts')).items.map(x => x.id).sort(), ['a', 'b']);
  assert.equal(storage.getItem('cia:v1:local:prefs'), null, 'device-only collections are never taken from the account');
  assert.equal(sb.rows.get('iso9001tk:v1'), '{"other":"tool"}', 'keys outside the Academy are left alone');
});

test('signed out or offline: the device copy stays the working copy and nothing is lost', async () => {
  const storage = memStorage();
  const out = new CloudMirrorAdapter({ local: new LocalStorageAdapter({ storage, userId: 'local' }), client: async () => null, userId: async () => null, delay: 1 });
  await out.write('course_progress', [{ id: 'C1', completed_lessons: ['L1'] }]);
  await out.push(); assert.equal(out.state, 'signed_out');
  assert.deepEqual(await out.read('course_progress'), [{ id: 'C1', completed_lessons: ['L1'] }]);
  const sb = fakeSb(new Map(), { fail: true });
  const down = new CloudMirrorAdapter({ local: new LocalStorageAdapter({ storage, userId: 'local' }), client: async () => sb, userId: async () => 'u1', delay: 100000 });
  await down.write('bookmarks', [{ id: 'k' }]); await down.push();
  assert.equal(down.state, 'error'); assert.ok(down.dirty.has('bookmarks'), 'kept for the next try');
  clearTimeout(down.timer);
});

test('records without ids are never dropped by the merge', async () => {
  const storage = memStorage();
  storage.setItem('cia:v1:local:notes', env([{ text: 'mine' }]));
  const sb = fakeSb(new Map([['cia:v1:local:notes', env([{ text: 'old' }])]]));
  const a = new CloudMirrorAdapter({ local: new LocalStorageAdapter({ storage, userId: 'local' }), client: async () => sb, userId: async () => 'u1', delay: 1 });
  await a.pull();
  assert.deepEqual(JSON.parse(storage.getItem('cia:v1:local:notes')).items, [{ text: 'mine' }]);
});

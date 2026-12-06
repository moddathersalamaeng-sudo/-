/**
 * Phase 19 — the Supabase review migration (supabase/019_reviews.sql), run on a fresh local PostgreSQL with a stand-in
 * for Supabase's auth schema. Every query runs as the `authenticated` role with a chosen user id, so row-level security
 * applies exactly as it does behind Supabase's Data API.
 */
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { randomBytes, randomUUID } from 'node:crypto';
import { pg } from '../../server/lib/pgdriver.mjs';
import { ACADEMY, ADMIN_URL } from './_harness.mjs';

const SQL = n => fs.readFileSync(path.join(ACADEMY, 'supabase', n), 'utf8');
const skip = !ADMIN_URL && 'CIA_TEST_PG not set';
const U = { a: randomUUID(), b: randomUUID(), rev: randomUUID(), adm: randomUUID(), rev2: randomUUID() };
const payload = (q = 'Q-1') => ({ assessment: { id: 'ASM-1', title: { ar: 'مهمة', en: 'Task' } }, items: [{ question_id: q, prompt: { ar: 'س', en: 'Q' }, answer: 'my work',
  rubric: [{ id: 'c1', weight: 60, criterion: { ar: 'أ', en: 'A' } }, { id: 'c2', weight: 40, criterion: { ar: 'ب', en: 'B' } }], self: { c1: 'meets', c2: 'partial' } }] });

test('Supabase review migration — RLS, limits and state machine', { skip }, async t => {
  const name = 'cia_rv_' + randomBytes(4).toString('hex');
  const admin = new pg.Client({ connectionString: ADMIN_URL }); await admin.connect();
  await admin.query(`create database ${name}`); await admin.end();
  const u = new URL(ADMIN_URL); u.pathname = '/' + name;
  const db = new pg.Client({ connectionString: u.toString() }); await db.connect();
  try {
    await db.query(SQL('_stub_auth.sql'));
    await db.query(SQL('019_reviews.sql'));
    await db.query(SQL('019_reviews.sql')); // re-runnable
    for (const [k, id] of Object.entries(U)) await db.query('insert into auth.users (id, email) values ($1, $2)', [id, k + '@x.test']);
    await db.query(`insert into public.cia_reviewers (user_id, display_name, role) values ($1, 'Reviewer One', 'reviewer'), ($2, 'مدثر سلامه', 'admin'), ($3, 'Reviewer Two', 'reviewer')`, [U.rev, U.adm, U.rev2]);

    const as = async (uid, sql, params = []) => {
      await db.query('begin');
      try {
        await db.query(uid ? 'set local role authenticated' : 'set local role anon');
        await db.query(`select set_config('request.jwt.claim.sub', $1, true)`, [uid || '']);
        const r = await db.query(sql, params); await db.query('commit'); return r;
      } catch (e) { await db.query('rollback'); throw e; }
    };
    const fails = async (p, re) => { await assert.rejects(p, e => re.test(e.message), 'expected ' + re); };
    const ins = (uid, att, extra = '') => as(uid, `insert into public.cia_review_requests (learner_name, item_id, attempt_id, payload${extra ? ', ' + extra.split('=')[0] : ''}) values ('Learner', 'ASM-1', $1, $2${extra ? ', ' + extra.split('=')[1] : ''}) returning *`, [att, payload()]);

    await t.test('anonymous users can do nothing', async () => {
      await fails(as(null, 'select * from public.cia_review_requests'), /permission denied/);
      await fails(as(null, 'select public.cia_is_reviewer()'), /permission denied/);
    });
    let r1;
    await t.test('a learner creates a request; reference, owner and status are set by the database', async () => {
      r1 = (await ins(U.a, 'att-1')).rows[0];
      assert.match(r1.reference, /^CIA-R-\d{4}-[0-9A-F]{6}$/); assert.equal(r1.learner_id, U.a); assert.equal(r1.status, 'open');
    });
    await t.test('a learner cannot insert for someone else, or pre-set a status, reviewer or result', async () => {
      await fails(as(U.a, `insert into public.cia_review_requests (learner_id, learner_name, item_id, attempt_id, payload) values ($1, 'X', 'A', 'z', '{}')`, [U.b]), /row-level security/);
      await fails(ins(U.a, 'att-x', `status='completed'`), /row-level security/);
      await fails(ins(U.a, 'att-y', `result='{"x":1}'::jsonb`), /row-level security/);
    });
    await t.test('same attempt twice is refused; a fourth open request is refused', async () => {
      await fails(ins(U.a, 'att-1'), /duplicate key/);
      await ins(U.a, 'att-2'); await ins(U.a, 'att-3');
      await fails(ins(U.a, 'att-4'), /too_many_open_requests/);
    });
    await t.test('payload over 64 KB is refused', async () => {
      await fails(as(U.b, `insert into public.cia_review_requests (learner_name, item_id, attempt_id, payload) values ('L', 'A', 'big', $1)`, [{ items: [], x: 'y'.repeat(70000) }]), /check constraint/);
    });
    await t.test('learners see only their own rows; no direct update or delete', async () => {
      assert.equal((await as(U.a, 'select * from public.cia_review_requests')).rowCount, 3);
      assert.equal((await as(U.b, 'select * from public.cia_review_requests')).rowCount, 0);
      await fails(as(U.a, `update public.cia_review_requests set status = 'completed'`), /permission denied/);
      await fails(as(U.a, 'delete from public.cia_review_requests'), /permission denied/);
    });
    await t.test('a non-reviewer cannot claim; a reviewer sees the open queue but not the learner e-mail', async () => {
      await fails(as(U.b, 'select * from public.cia_claim_review($1)', [r1.id]), /not_a_reviewer/);
      const q = await as(U.rev, 'select * from public.cia_review_requests');
      assert.equal(q.rowCount, 3); assert.ok(!('email' in q.rows[0]));
      assert.equal((await as(U.rev, 'select public.cia_is_reviewer() as x')).rows[0].x, true);
      assert.equal((await as(U.a, 'select public.cia_is_reviewer() as x')).rows[0].x, false);
    });
    await t.test('claim → only that reviewer (and the admin) still sees it; a second claim fails', async () => {
      const c = (await as(U.rev, 'select * from public.cia_claim_review($1)', [r1.id])).rows[0];
      assert.equal(c.status, 'assigned'); assert.equal(c.reviewer_name, 'Reviewer One');
      await fails(as(U.rev2, 'select * from public.cia_claim_review($1)', [r1.id]), /not_allowed/);
      assert.equal((await as(U.rev2, 'select * from public.cia_review_requests where id = $1', [r1.id])).rowCount, 0);
      assert.equal((await as(U.adm, 'select * from public.cia_review_requests where id = $1', [r1.id])).rowCount, 1);
      await fails(as(U.a, 'select * from public.cia_cancel_review($1)', [r1.id]), /not_allowed/);
    });
    await t.test('complete needs every criterion scored, valid levels, bounded feedback; only the assigned reviewer', async () => {
      await fails(as(U.rev, 'select * from public.cia_complete_review($1, $2)', [r1.id, { items: { 'Q-1': { picks: { c1: 'meets' } } } }]), /unscored_criterion/);
      await fails(as(U.rev, 'select * from public.cia_complete_review($1, $2)', [r1.id, { items: { 'Q-1': { picks: { c1: 'meets', c2: 'great' } } } }]), /unscored_criterion/);
      await fails(as(U.rev, 'select * from public.cia_complete_review($1, $2)', [r1.id, { items: { 'Q-1': { picks: { c1: 'meets', c2: 'partial' }, feedback: 'x'.repeat(4001) } } }]), /bad_result/);
      await fails(as(U.rev2, 'select * from public.cia_complete_review($1, $2)', [r1.id, { items: { 'Q-1': { picks: { c1: 'meets', c2: 'partial' } } } }]), /not_allowed/);
      const done = (await as(U.rev, 'select * from public.cia_complete_review($1, $2)', [r1.id, { items: { 'Q-1': { picks: { c1: 'meets', c2: 'partial' }, feedback: 'جيد' } }, overall: 'ok' }])).rows[0];
      assert.equal(done.status, 'completed'); assert.ok(done.completed_at);
      const mine = (await as(U.a, 'select status, result, reviewer_name from public.cia_review_requests where id = $1', [r1.id])).rows[0];
      assert.equal(mine.status, 'completed'); assert.equal(mine.result.items['Q-1'].feedback, 'جيد'); assert.equal(mine.reviewer_name, 'Reviewer One');
    });
    await t.test('a reviewer never reviews their own request', async () => {
      const own = (await ins(U.rev, 'rev-own')).rows[0];
      assert.equal((await as(U.rev, `select * from public.cia_review_requests where id = $1 and learner_id <> auth.uid()`, [own.id])).rowCount, 0);
      await fails(as(U.rev, 'select * from public.cia_claim_review($1)', [own.id]), /not_allowed/);
    });
    await t.test('release returns to the queue; cancel works only while open and only for the learner', async () => {
      const r2 = (await as(U.a, `select id from public.cia_review_requests where attempt_id = 'att-2'`)).rows[0];
      await as(U.rev2, 'select * from public.cia_claim_review($1)', [r2.id]);
      assert.equal((await as(U.rev2, 'select * from public.cia_release_review($1)', [r2.id])).rows[0].status, 'open');
      await fails(as(U.b, 'select * from public.cia_cancel_review($1)', [r2.id]), /not_allowed/);
      assert.equal((await as(U.a, 'select * from public.cia_cancel_review($1)', [r2.id])).rows[0].status, 'cancelled');
      await ins(U.a, 'att-4'); // a slot is free again (completed + cancelled no longer count)
    });
    await t.test('the audit trail is admin-only', async () => {
      assert.ok((await as(U.adm, 'select * from public.cia_review_events')).rowCount >= 6);
      assert.equal((await as(U.rev, 'select * from public.cia_review_events')).rowCount, 0);
      assert.equal((await as(U.a, 'select * from public.cia_review_events')).rowCount, 0);
    });
    await t.test('the reviewers list is readable only for your own row; nobody writes it from the client', async () => {
      assert.equal((await as(U.rev, 'select * from public.cia_reviewers')).rowCount, 1);
      await fails(as(U.a, `insert into public.cia_reviewers (user_id, display_name) values ($1, 'Me')`, [U.a]), /permission denied/);
    });
    await t.test('down-migration removes everything it added', async () => {
      await db.query(SQL('019_reviews.down.sql'));
      const left = await db.query(`select count(*)::int n from pg_tables where schemaname = 'public' and tablename like 'cia_review%'`);
      assert.equal(left.rows[0].n, 0);
      const fns = await db.query(`select count(*)::int n from pg_proc where proname like 'cia_%review%' or proname like 'cia_%reviewer%'`);
      assert.equal(fns.rows[0].n, 0);
    });
  } finally {
    await db.end();
    const a2 = new pg.Client({ connectionString: ADMIN_URL }); await a2.connect(); await a2.query(`drop database ${name} with (force)`); await a2.end();
  }
});

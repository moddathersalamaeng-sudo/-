/**
 * Human review through the platform's Supabase project (Phase 19, D-127).
 * Uses the hub's own cloud settings (../cloud-config.js: project URL and the PUBLIC anon key — never a service key)
 * and the hub's vendored supabase-js, with the hub's session key, so one sign-in serves the hub and the Academy.
 * The library loads only when a learner opens a review action. Row-level security in supabase/019_reviews.sql decides
 * what each person can read or change; this module only calls it.
 */
const LIB = '../assets/vendor/supabase-2.117.2.js';
const CFG = '../cloud-config.js';
const STORAGE_KEY = 'cia-cloud-auth'; // the hub's key (index.html, CLOUD_AUTH)
const T = 'cia_review_requests';
const COLS = 'id, reference, kind, item_id, attempt_id, learner_name, payload, status, reviewer_name, result, created_at, assigned_at, completed_at';

function loadScript(src) {
  return new Promise((res, rej) => {
    const s = document.createElement('script'); s.src = new URL(src, location.href).href; s.async = true;
    s.onload = () => res(); s.onerror = () => rej(new Error('offline')); document.head.append(s);
  });
}

export class ReviewError extends Error { constructor(code, cause) { super(code); this.code = code; this.cause = cause; } }
const codeOf = e => {
  const m = String(e?.message || e?.code || e || '');
  for (const c of ['too_many_open_requests', 'not_a_reviewer', 'not_allowed', 'unscored_criterion', 'bad_result', 'bad_payload']) if (m.includes(c)) return c;
  if (/duplicate key|23505/.test(m) || e?.code === '23505') return 'already_requested';
  if (/Failed to fetch|NetworkError|offline|network/i.test(m)) return 'offline';
  if (/JWT|not authenticated|401/.test(m)) return 'not_signed_in';
  return 'failed';
};

let client = null, loading = null;

export function reviewCloud() {
  async function sb() {
    if (client) return client;
    if (!loading) loading = (async () => {
      if (!window.CIA_CLOUD) await loadScript(CFG).catch(() => {});
      const cc = window.CIA_CLOUD || {};
      if (!cc.url || !cc.key) return null;
      if (!window.supabase?.createClient) await loadScript(LIB);
      client = window.supabase.createClient(String(cc.url).replace(/\/+$/, ''), cc.key, { auth: { storageKey: STORAGE_KEY, persistSession: true, autoRefreshToken: true, detectSessionInUrl: false } });
      return client;
    })().catch(e => { loading = null; throw new ReviewError('offline', e); });
    return loading;
  }
  const need = async () => { const c = await sb(); if (!c) throw new ReviewError('off'); return c; };
  const run = async p => { const { data, error } = await p; if (error) throw new ReviewError(codeOf(error), error); return data; };
  const rpc = async (fn, args) => run((await need()).rpc(fn, args));

  return {
    /** true when the platform has accounts switched on (cloud-config has a URL and a public key). */
    async available() { try { return !!(await sb()); } catch { return false; } },
    async user() { try { const c = await sb(); if (!c) return null; const { data } = await c.auth.getSession(); return data?.session?.user || null; } catch { return null; } },
    async sendCode(email) {
      const c = await need();
      const { error } = await c.auth.signInWithOtp({ email, options: { shouldCreateUser: true, emailRedirectTo: new URL('../', location.href).href } });
      if (error) throw new ReviewError(/rate|seconds/i.test(error.message) ? 'rate_limited' : codeOf(error), error);
    },
    async verifyCode(email, token) {
      const c = await need();
      const { data, error } = await c.auth.verifyOtp({ email, token, type: 'email' });
      if (error) throw new ReviewError('bad_code', error);
      return data?.user || null;
    },
    async isReviewer() { try { return !!(await rpc('cia_is_reviewer')); } catch { return false; } },
    async reviewerRole() { try { return (await rpc('cia_reviewer_role')) || null; } catch { return null; } },
    async mine() { const c = await need(); const u = await this.user(); if (!u) throw new ReviewError('not_signed_in');
      return run(c.from(T).select(COLS).eq('learner_id', u.id).order('created_at', { ascending: false })); },
    async request({ learner_name, item_id, attempt_id, payload, kind = 'assessment' }) {
      const c = await need();
      const rows = await run(c.from(T).insert({ learner_name, item_id, attempt_id, payload, kind }).select(COLS));
      return rows?.[0] || null;
    },
    cancel: id => rpc('cia_cancel_review', { p_id: id }),
    async queue() { const c = await need(); const u = await this.user(); if (!u) throw new ReviewError('not_signed_in');
      return run(c.from(T).select(COLS).neq('learner_id', u.id).in('status', ['open', 'assigned']).order('created_at', { ascending: true })); },
    async done() { const c = await need(); const u = await this.user(); if (!u) throw new ReviewError('not_signed_in');
      return run(c.from(T).select(COLS).neq('learner_id', u.id).eq('status', 'completed').order('completed_at', { ascending: false }).limit(50)); },
    claim: id => rpc('cia_claim_review', { p_id: id }),
    release: id => rpc('cia_release_review', { p_id: id }),
    complete: (id, result) => rpc('cia_complete_review', { p_id: id, p_result: result })
  };
}

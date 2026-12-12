/**
 * Phase 25: the platform's Supabase client, shared by the Academy's cloud features (human review, Phase 19; progress saved to
 * the learner's account, Phase 25). It reads the hub's own settings (../cloud-config.js: the project URL and the PUBLIC
 * publishable key, never a service key), loads the hub's vendored supabase-js, and uses the hub's session key, so one sign-in
 * on the platform serves the hub and the Academy. Nothing loads until a feature asks for it.
 */
const LIB = '../assets/vendor/supabase-2.117.2.js';
const CFG = '../cloud-config.js';
export const HUB_AUTH_KEY = 'cia-cloud-auth'; // the hub's key (index.html, CLOUD_AUTH)

function loadScript(src) {
  return new Promise((res, rej) => {
    const s = document.createElement('script'); s.src = new URL(src, location.href).href; s.async = true;
    s.onload = () => res(); s.onerror = () => rej(new Error('offline')); document.head.append(s);
  });
}

let client = null, loading = null;
/** The client, or null when the platform has no accounts configured. Rejects only when the library cannot load. */
export function hubClient() {
  if (client) return Promise.resolve(client);
  if (!loading) loading = (async () => {
    if (!window.CIA_CLOUD) await loadScript(CFG).catch(() => {});
    const cc = window.CIA_CLOUD || {};
    if (!cc.url || !cc.key) return null;
    if (!window.supabase?.createClient) await loadScript(LIB);
    client = window.supabase.createClient(String(cc.url).replace(/\/+$/, ''), cc.key, { auth: { storageKey: HUB_AUTH_KEY, persistSession: true, autoRefreshToken: true, detectSessionInUrl: false } });
    return client;
  })().catch(e => { loading = null; throw e; });
  return loading;
}

/** A cheap check before loading anything: has this browser signed in on the platform? */
export function hubSessionStored(storage = globalThis.localStorage) {
  try { return !!storage?.getItem(HUB_AUTH_KEY); } catch { return false; }
}

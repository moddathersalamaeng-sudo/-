/**
 * Phase 25: the learner's progress saved to their platform account, on the free Supabase project the hub already uses.
 *
 * The Academy keeps working from the device copy (LocalStorageAdapter). When the learner is signed in on the platform, each
 * collection the Academy writes is also saved in the account's `user_data` row under the same key as on the device
 * (`cia:v1:local:<collection>`) — the very row the hub's own sync uses for that key, so the two never disagree. On start the
 * account copy of every Academy collection is merged with the device copy record by record (mergeCollection: the newer record
 * wins, nothing is dropped), the merge is kept on the device and sent back. Row-level security on user_data decides that a
 * learner reads and writes only their own rows. Offline or signed out, nothing changes: the device copy stays the working copy.
 */
import { mergeCollection, DEVICE_ONLY, SERVER_GUARDED } from '../../domain/migration.mjs';
import { NS, SCHEMA_VERSION } from './local-storage.js';

const SKIP = new Set([...DEVICE_ONLY, ...SERVER_GUARDED]);
const parse = raw => { try { const e = JSON.parse(raw); return e && Array.isArray(e.items) ? e : null; } catch { return null; } };

export class CloudMirrorAdapter {
  /** @param {{ local: LocalStorageAdapter, client: () => Promise<any>, userId: () => Promise<string|null>, delay?: number, onStatus?: (s: string) => void }} o */
  constructor({ local, client, userId, delay = 1500, onStatus = null }) {
    Object.assign(this, { local, client, userId, delay, onStatus });
    this.readOnly = false; this.dirty = new Set(); this.timer = null; this.pushing = null; this.state = 'idle';
  }
  key(collection) { return this.local.key(collection); }
  #status(s) { this.state = s; this.onStatus?.(s); }
  #schedule() { clearTimeout(this.timer); this.timer = setTimeout(() => this.push(), this.delay); }

  async read(collection) { return this.local.read(collection); }
  async write(collection, items) {
    await this.local.write(collection, items);
    if (!SKIP.has(collection)) { this.dirty.add(collection); this.#schedule(); }
  }
  async collections() { return this.local.collections(); }
  async clear(collection) {
    await this.local.clear(collection);
    if (!SKIP.has(collection)) { this.dirty.add(collection); this.#schedule(); }
  }

  /** Send every changed collection to the account (a cleared one is sent as an empty list, so another device does not bring it back by merge). */
  push() {
    this.pushing ||= (async () => {
      try {
        const sb = await this.client(); const uid = sb ? await this.userId() : null;
        if (!sb || !uid) { this.#status('signed_out'); return; }
        while (this.dirty.size) {
          const names = [...this.dirty]; this.dirty.clear();
          const now = new Date().toISOString();
          /* the device's own stored text is sent as it is, so the hub's sync sees the same value on both sides */
          const rows = names.map(c => ({ user_id: uid, key: this.key(c), updated_at: now,
            value: this.local.storage?.getItem(this.key(c)) ?? JSON.stringify({ schema: SCHEMA_VERSION, updatedAt: now, items: [] }) }));
          this.#status('syncing');
          const { error } = await sb.from('user_data').upsert(rows, { onConflict: 'user_id,key' });
          if (error) { names.forEach(c => this.dirty.add(c)); throw error; }
        }
        this.#status('synced');
      } catch {
        this.#status('error'); clearTimeout(this.timer); this.timer = setTimeout(() => this.push(), 30000);
      } finally { this.pushing = null; }
    })();
    return this.pushing;
  }

  /** Merge the account copy into the device copy; returns how many collections changed on the device. */
  async pull() {
    try {
      const sb = await this.client(); const uid = sb ? await this.userId() : null;
      if (!sb || !uid) { this.#status('signed_out'); return 0; }
      const prefix = this.key('x').slice(0, -1); // cia:v1:local:
      const { data, error } = await sb.from('user_data').select('key,value').like('key', prefix + '%');
      if (error) throw error;
      const remote = new Map((data || []).map(r => [r.key.slice(prefix.length), parse(r.value)]).filter(([c, e]) => e && !SKIP.has(c)));
      const mine = (await this.local.collections()).filter(c => !SKIP.has(c) && c !== 'sync_queue');
      let changed = 0;
      for (const c of new Set([...remote.keys(), ...mine])) {
        const local = await this.local.read(c).catch(() => []);
        const acc = remote.get(c)?.items || [];
        /* records without an id cannot be matched; such a collection keeps the device copy and sends it */
        const ided = xs => xs.every(r => r && typeof r === 'object' && typeof r.id === 'string' && r.id);
        const merged = ided(local) && ided(acc) ? mergeCollection(c, local, acc) : (local.length ? local : acc);
        if (JSON.stringify(merged) !== JSON.stringify(local)) { await this.local.write(c, merged); changed++; }
        if (JSON.stringify(merged) !== JSON.stringify(acc)) this.dirty.add(c);
      }
      if (this.dirty.size) await this.push(); else this.#status('synced');
      return changed;
    } catch { this.#status('error'); return 0; }
  }
}
export { NS };

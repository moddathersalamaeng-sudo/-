/**
 * i18n service. Arabic (RTL) is the default locale; English is secondary (decision 0.5).
 * The platform-wide shared key `cia-lang` (used by the hub and all 17 toolkits) is the
 * single source of truth for the chosen language, so the Academy and the existing
 * platform always agree.
 */
import { Emitter } from './events.js';

export const LOCALES = {
  ar: { dir: 'rtl', bcp47: 'ar-SA', label: 'العربية' },
  en: { dir: 'ltr', bcp47: 'en-GB', label: 'English' }
};
export const DEFAULT_LOCALE = 'ar';
export const SHARED_LANG_KEY = 'cia-lang';

export function lookup(dict, key) {
  return key.split('.').reduce((o, k) => (o && typeof o === 'object' ? o[k] : undefined), dict);
}

export function interpolate(str, params) {
  if (!params) return str;
  return str.replace(/\{(\w+)\}/g, (m, k) => (k in params ? String(params[k]) : m));
}

/**
 * Phase 23: Arabic counted nouns. A template such as "{n} سؤالًا" is right only for 11–99; Arabic takes the plural for
 * 3–10 ("5 أسئلة"), the dual for 2 and the plain singular after 100, 200 … ("100 سؤال"). After interpolation, every
 * digit run followed by one of these nouns gets the form its number needs. Works with Latin and Arabic-Indic digits.
 */
const AR_NOUNS = [
  { forms: ['سؤالًا', 'أسئلة', 'سؤالان', 'سؤال'], one: 'سؤال', two: 'سؤالان', few: 'أسئلة', many: 'سؤالًا' },
  { forms: ['درسًا', 'دروس', 'درسان', 'درس'], one: 'درس', two: 'درسان', few: 'دروس', many: 'درسًا' },
  { forms: ['متطلبًا', 'متطلبات', 'متطلبان', 'متطلب'], one: 'متطلب', two: 'متطلبان', few: 'متطلبات', many: 'متطلبًا' },
  { forms: ['دورات', 'دورتان', 'دورة'], one: 'دورة', two: 'دورتان', few: 'دورات', many: 'دورة' },
  { forms: ['دقائق', 'دقيقتان', 'دقيقة'], one: 'دقيقة', two: 'دقيقتان', few: 'دقائق', many: 'دقيقة' },
  { forms: ['شرائح', 'شريحتان', 'شريحة'], one: 'شريحة', two: 'شريحتان', few: 'شرائح', many: 'شريحة' },
  { forms: ['ساعات', 'ساعتان', 'ساعة'], one: 'ساعة', two: 'ساعتان', few: 'ساعات', many: 'ساعة' },
  { forms: ['مراحل', 'مرحلتان', 'مرحلة'], one: 'مرحلة', two: 'مرحلتان', few: 'مراحل', many: 'مرحلة' },
  { forms: ['يومًا', 'أيام', 'يومان', 'يوم'], one: 'يوم', two: 'يومان', few: 'أيام', many: 'يومًا' }
];
const AR_FORM = new Map(AR_NOUNS.flatMap(n => n.forms.map(f => [f, n])));
const AR_COUNT_RE = new RegExp('(^|[^0-9٠-٩.,٫٬])([0-9٠-٩][0-9٠-٩,٬]*) (' +
  [...AR_FORM.keys()].sort((a, b) => b.length - a.length).join('|') + ')(?![ء-يً-ْ])', 'g');
export function arabicCountForm(n, noun) {
  if (!Number.isFinite(n) || n < 0) return noun.one;
  if (n === 2) return noun.two;
  const r = n % 100;
  if (n >= 3 && n <= 10 || n > 100 && r >= 3 && r <= 10) return noun.few;
  if (r >= 11 && r <= 99) return noun.many;
  return noun.one;
}
export function fixArabicCounts(str) {
  return String(str).replace(AR_COUNT_RE, (m, pre, num, word) => {
    const n = Number(num.replace(/[,٬]/g, '').replace(/[٠-٩]/g, d => String(d.charCodeAt(0) - 0x660)));
    return pre + num + ' ' + arabicCountForm(n, AR_FORM.get(word));
  });
}

/** Phase 24: a label shown under a number on its own (a counter tile) takes the noun form that number needs in Arabic. */
export function arabicCountLabel(n, label) {
  const m = /^(\S+)(.*)$/su.exec(String(label));
  const noun = m && AR_FORM.get(m[1]);
  return noun && Number.isFinite(n) ? arabicCountForm(n, noun) + m[2] : label;
}

/** Resolve the start-up locale: ?lang= → shared cia-lang → default. */
export function resolveInitialLocale({ search = '', storage = null } = {}) {
  const q = new URLSearchParams(search).get('lang');
  if (q && q in LOCALES) return q;
  try { const s = storage?.getItem(SHARED_LANG_KEY); if (s && s in LOCALES) return s; } catch { /* storage blocked */ }
  return DEFAULT_LOCALE;
}

/** Build an Intl locale tag that always uses the Gregorian calendar and the chosen digit system. */
export function intlTag(locale, digits) {
  const base = LOCALES[locale]?.bcp47 || 'en-GB';
  const nu = digits === 'arab' ? 'arab' : 'latn';
  return `${base}-u-ca-gregory-nu-${nu}`;
}

export class I18n extends Emitter {
  constructor({ dictionaries, locale = DEFAULT_LOCALE, digits = 'latn', onMissing = null }) {
    super();
    this.dicts = dictionaries;
    this.locale = locale in LOCALES ? locale : DEFAULT_LOCALE;
    this.digits = digits;
    this.onMissing = onMissing;
  }
  get dir() { return LOCALES[this.locale].dir; }
  t(key, params) {
    let v = lookup(this.dicts[this.locale], key);
    if (typeof v !== 'string') {
      this.onMissing?.(key, this.locale);
      v = lookup(this.dicts[DEFAULT_LOCALE], key);
      if (typeof v !== 'string') return key;
    }
    const out = interpolate(v, params);
    return params && this.locale === 'ar' ? fixArabicCounts(out) : out;
  }
  has(key) { return typeof lookup(this.dicts[this.locale], key) === 'string'; }
  setLocale(locale) {
    if (!(locale in LOCALES) || locale === this.locale) return;
    this.locale = locale; this.emit('change', { locale });
  }
  setDigits(d) { if (d !== this.digits) { this.digits = d === 'arab' ? 'arab' : 'latn'; this.emit('change', { digits: this.digits }); } }
  number(n, opts) { return new Intl.NumberFormat(intlTag(this.locale, this.digits), opts).format(n); }
  list(items) { return new Intl.ListFormat(LOCALES[this.locale].bcp47, { type: 'conjunction' }).format(items.map(String)); }
  /** Render any Western digits inside a string with the chosen digit system (e.g. "12A"). */
  digitize(s) { return this.digits === 'arab' ? String(s).replace(/[0-9]/g, d => '٠١٢٣٤٥٦٧٨٩'[d]) : String(s); }
  percent(ratio) { return this.number(ratio, { style: 'percent', maximumFractionDigits: 0 }); }
  /**
   * A calendar date ("2026-11-06") is a day, not an instant: it is read as UTC midnight and formatted in UTC, so it shows
   * the same day in every time zone (Phase 10A fix — west of UTC it used to show one day earlier). Timestamps keep the
   * viewer's local time zone.
   */
  date(value, opts = { year: 'numeric', month: 'long', day: 'numeric' }) {
    const dayOnly = typeof value === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(value);
    const d = value instanceof Date ? value : new Date(dayOnly ? value + 'T00:00:00Z' : value);
    if (Number.isNaN(d.getTime())) return '';
    return new Intl.DateTimeFormat(intlTag(this.locale, this.digits), dayOnly ? { ...opts, timeZone: 'UTC' } : opts).format(d);
  }
}

/** Flatten a dictionary to dotted keys — used by the key-parity test. */
export function flattenKeys(obj, prefix = '') {
  return Object.entries(obj).flatMap(([k, v]) =>
    v && typeof v === 'object' && !Array.isArray(v) ? flattenKeys(v, prefix + k + '.') : [prefix + k]);
}

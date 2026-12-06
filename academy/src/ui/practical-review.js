/**
 * Practical work review on the assessment result (Phase 19, D-127): self-review against the rubric (always available,
 * stays on the device, never official) and an optional human review through the platform's account (Supabase queue).
 * Also the learner's "My review requests" panel and the reviewer queue page (#/review-queue).
 */
import { h, icon } from '../core/dom.js';
import { Button, Badge, EmptyState, toast } from './components.js';
import { L, linkBtn, pageHead } from './academy.js';
import { LEVELS, isManual, rubricFor, rubricPercent, selfSummary, withSelfReview, buildPayload, validateResult, applyReview, requestFor,
  openCount, MAX_OPEN_REQUESTS, MAX_FEEDBACK_CHARS } from '../domain/practical-review.mjs';
import { reviewCloud } from '../data/adapters/reviews-cloud.js';
import { loadFullCourse, loadQuestions } from '../data/learner-state.js';

let cloud = null;
const cloudApi = ctx => ctx.reviewCloud || (cloud ||= reviewCloud());

/** Rubric resolver for a set of questions: full course records (practical-task rubrics) and the generic rubrics. */
export async function rubricResolver(ctx, questions, content) {
  const ids = [...new Set(questions.filter(isManual).map(q => q.course_id).filter(Boolean))];
  const full = await Promise.all(ids.map(id => loadFullCourse(ctx, (content?.courses || []).find(c => c.id === id)).catch(() => null)));
  const byId = new Map(full.filter(Boolean).map(c => [c.id, c]));
  let generic = {};
  try { generic = Object.fromEntries((await ctx.repos.rubrics.listVisible(ctx.session.roles)).map(r => [r.type, r.criteria])); } catch { /* rubrics are enrichment */ }
  return q => rubricFor(q, { courseById: id => byId.get(id) || null, generic });
}

const levelTone = { meets: 'ok', partial: 'info', not_yet: 'warn' };
const errText = (ctx, e) => ctx.t('rv19.err.' + (e?.code || 'failed'), { n: MAX_OPEN_REQUESTS });

/* ------------------------------------------------------------------ the rubric form (self or reviewer) */
function rubricForm(ctx, { idp, rubric, picks = {}, readOnly = false, onPick }) {
  return h('div', { class: 'rv19-rubric', role: 'group' }, rubric.map(c => h('fieldset', { class: 'rv19-crit', dataset: { criterion: c.id } },
    h('legend', null, h('strong', null, L(ctx, c.criterion)), ' ', h('span', { class: 'note' }, ctx.t('rv19.weight', { w: ctx.i18n.number(c.weight) }))),
    h('div', { class: 'rv19-levels' }, LEVELS.map(lv => {
      const id = `${idp}-${c.id}-${lv}`;
      return h('label', { class: 'rv19-level is-' + lv, for: id },
        h('input', { type: 'radio', id, name: `${idp}-${c.id}`, value: lv, checked: picks[c.id] === lv, disabled: readOnly, onchange: () => onPick?.(c.id, lv) }),
        h('span', { class: 'rv19-lvname' }, ctx.t('rv19.level.' + lv)),
        c.levels?.[lv] ? h('span', { class: 'rv19-lvdesc' }, L(ctx, c.levels[lv])) : null);
    })))));
}

const answerBox = (ctx, text) => h('div', { class: 'rv19-answer' }, h('p', { class: 'eyebrow' }, ctx.t('rv19.yourAnswer')),
  h('div', { class: 'rv19-answertext', dir: 'auto' }, String(text || '') || ctx.t('rv19.emptyAnswer')));

/* ------------------------------------------------------------------ on the result page */
/**
 * @param onChange(attempt) — called with the saved attempt after a self-review or an applied human review (the result re-renders).
 */
export function practicalReviewBlock(ctx, { assessment, questions, attempt, content, onChange }) {
  const { t, i18n } = ctx;
  const manual = questions.filter(isManual);
  if (!manual.length) return null;
  const root = h('section', { class: 'panel rv19', 'aria-labelledby': 'rv19-h', dataset: { rv19: attempt.id } }, h('p', { class: 'note' }, t('rv19.loading')));
  const save = async at => { await ctx.repos.assessmentAttempts.save(at); onChange?.(at); };

  (async () => {
    const rubricOf = await rubricResolver(ctx, questions, content);
    const sum = selfSummary(questions, attempt, rubricOf);
    const human = attempt.human_review;

    /* -- self-review */
    const draft = Object.fromEntries(manual.map(q => [q.id, { ...(attempt.self_review?.[q.id]?.picks || {}) }]));
    const items = manual.map((q, i) => {
      const rubric = rubricOf(q);
      const live = h('p', { class: 'rv19-live', 'aria-live': 'polite' });
      const upd = () => { const p = rubricPercent(rubric, draft[q.id]); live.textContent = p == null ? t('rv19.pickAll') : t('rv19.selfItem', { pct: i18n.number(p) }); };
      upd();
      return h('article', { class: 'rv19-item', dataset: { question: q.id } },
        h('h3', { class: 'h-sm' }, manual.length > 1 ? i18n.number(i + 1) + '. ' : '', L(ctx, q.prompt)),
        answerBox(ctx, attempt.answers?.[q.id]),
        rubric.length ? rubricForm(ctx, { idp: 'self-' + q.id.replace(/\W/g, ''), rubric, picks: draft[q.id], readOnly: !!human, onPick: (cid, lv) => { draft[q.id][cid] = lv; upd(); } })
          : h('p', { class: 'note' }, t('rv19.noRubric')),
        live);
    });
    const saveSelf = async () => {
      let at = attempt;
      for (const q of manual) at = withSelfReview(at, q.id, draft[q.id]);
      const s = selfSummary(questions, at, rubricOf);
      if (!s.complete) { toast(t('rv19.pickAll')); return; }
      await save(at); toast(t('rv19.selfSaved'));
    };
    const selfSec = h('div', { class: 'rv19-self' },
      h('h2', { id: 'rv19-h' }, icon('clipboard'), ' ', t('rv19.selfTitle')),
      h('p', null, t('rv19.selfLede')),
      sum.complete ? h('p', { class: 'banner banner-info', dataset: { selfPercent: String(sum.percent) } }, t('rv19.selfResult', { pct: i18n.number(sum.percent) })) : null,
      ...items,
      human ? null : h('div', { class: 'btnrow' }, Button({ label: sum.complete ? t('rv19.selfUpdate') : t('rv19.selfSave'), onClick: saveSelf, attrs: { 'data-action': 'rv19-self-save' } })));

    /* -- human review */
    const humanSec = h('div', { class: 'rv19-human', dataset: { state: 'loading' } }, h('h2', { class: 'h-sm' }, icon('users'), ' ', t('rv19.humanTitle')));
    root.replaceChildren(selfSec, humanSec);
    if (human) return renderHumanResult(ctx, humanSec, attempt, manual, rubricOf);
    await renderRequest(ctx, humanSec, { assessment, questions, attempt, rubricOf, complete: sum.complete, onApplied: save });
  })().catch(e => { console.error(e); root.replaceChildren(h('p', { class: 'errsum' }, t('rv19.err.failed'))); });
  return root;
}

function renderHumanResult(ctx, box, attempt, manual, rubricOf) {
  const { t, i18n } = ctx; const hr = attempt.human_review;
  box.dataset.state = 'completed';
  box.append(...[h('p', { class: 'oksum' }, t('rv19.reviewedBy', { name: hr.reviewer_name || t('rv19.aReviewer'), date: hr.completed_at ? i18n.date(hr.completed_at) : '', ref: hr.reference })),
    ...manual.map(q => {
      const r = hr.items?.[q.id] || {}; const rubric = rubricOf(q);
      return h('div', { class: 'rv19-hres', dataset: { question: q.id } },
        h('p', null, h('strong', null, L(ctx, q.prompt)), ' ', r.percent != null ? Badge({ label: i18n.number(r.percent) + '%', tone: 'ok' }) : null),
        h('ul', { class: 'plain' }, rubric.map(c => h('li', null, L(ctx, c.criterion), ': ', r.picks?.[c.id] ? Badge({ label: t('rv19.level.' + r.picks[c.id]), tone: levelTone[r.picks[c.id]] }) : '—'))),
        r.feedback ? h('blockquote', { class: 'rv19-fb', dir: 'auto' }, r.feedback) : null);
    }),
    hr.overall ? h('div', null, h('p', { class: 'eyebrow' }, t('rv19.overall')), h('blockquote', { class: 'rv19-fb', dir: 'auto' }, hr.overall)) : null].filter(Boolean));
}

async function renderRequest(ctx, box, { assessment, questions, attempt, rubricOf, complete, onApplied }) {
  const { t, i18n } = ctx; const api = cloudApi(ctx);
  const set = (state, ...kids) => { box.dataset.state = state; box.replaceChildren(box.firstChild, ...kids.filter(Boolean)); };
  if (!(await api.available())) return set('off', h('p', { class: 'note' }, t('rv19.off')));
  const user = await api.user();
  if (!user) return set('signed-out', h('p', null, t('rv19.signInLede')), signInForm(ctx, api, () => renderRequest(ctx, box, { assessment, questions, attempt, rubricOf, complete, onApplied })));
  let mine;
  try { mine = await api.mine(); } catch (e) { return set('error', h('p', { class: 'errsum' }, errText(ctx, e))); }
  const req = requestFor(mine, attempt.id);
  if (req?.status === 'completed') {
    const at = applyReview({ assessment, questions, attempt, request: req });
    await onApplied(at); toast(t('rv19.applied'));
    return;
  }
  if (req && (req.status === 'open' || req.status === 'assigned')) {
    const cancel = req.status === 'open' ? Button({ label: t('rv19.cancel'), variant: 'quiet', attrs: { 'data-action': 'rv19-cancel' }, onClick: async () => {
      try { await api.cancel(req.id); toast(t('rv19.cancelled')); renderRequest(ctx, box, { assessment, questions, attempt, rubricOf, complete, onApplied }); } catch (e) { toast(errText(ctx, e)); } } }) : null;
    return set(req.status, h('p', { class: 'banner banner-info', dataset: { reference: req.reference } },
      t('rv19.status.' + req.status, { ref: req.reference, name: req.reviewer_name || '', date: i18n.date(req.created_at) })),
      h('p', { class: 'note' }, t('rv19.whatNext')), h('div', { class: 'btnrow' }, linkBtn('#/my?tab=requests', t('rv19.myRequests'), 'secondary'), cancel));
  }
  if (req?.status === 'cancelled') return set('cancelled', h('p', { class: 'note' }, t('rv19.wasCancelled', { ref: req.reference })));
  if (!complete) return set('need-self', h('p', { class: 'note' }, t('rv19.selfFirst')));
  if (openCount(mine) >= MAX_OPEN_REQUESTS) return set('limit', h('p', { class: 'note' }, t('rv19.err.too_many_open_requests', { n: MAX_OPEN_REQUESTS })));
  const nameIn = h('input', { id: 'rv19-name', type: 'text', maxlength: 80, required: true, autocomplete: 'name', value: '' });
  const err = h('p', { class: 'errsum', role: 'alert', hidden: true });
  const send = async () => {
    const name = nameIn.value.trim();
    if (name.length < 2) { err.textContent = t('rv19.nameNeeded'); err.hidden = false; nameIn.focus(); return; }
    err.hidden = true;
    try {
      const r = await api.request({ learner_name: name, item_id: assessment.id, attempt_id: attempt.id, payload: buildPayload({ assessment, questions, attempt, rubricOf }) });
      toast(t('rv19.sent', { ref: r?.reference || '' }));
      renderRequest(ctx, box, { assessment, questions, attempt, rubricOf, complete, onApplied });
    } catch (e) { err.textContent = errText(ctx, e); err.hidden = false; }
  };
  set('ready', h('p', null, t('rv19.requestLede')),
    h('ul', { class: 'rv19-facts' }, [t('rv19.f1'), t('rv19.f2'), t('rv19.f3', { n: MAX_OPEN_REQUESTS })].map(x => h('li', null, x))),
    h('label', { class: 'field', for: 'rv19-name' }, h('span', null, t('rv19.nameLabel')), nameIn, h('span', { class: 'hint' }, t('rv19.nameHint'))),
    err, h('div', { class: 'btnrow' }, Button({ label: t('rv19.request'), onClick: send, attrs: { 'data-action': 'rv19-request' } })));
}

/* ------------------------------------------------------------------ sign-in with a 6-digit e-mail code (same account as the hub) */
export function signInForm(ctx, api, onDone) {
  const { t } = ctx;
  const email = h('input', { id: 'rv19-email', type: 'email', dir: 'ltr', autocomplete: 'email', required: true });
  const ok = h('input', { id: 'rv19-ok', type: 'checkbox' });
  const err = h('p', { class: 'errsum', role: 'alert', hidden: true });
  const box = h('div', { class: 'rv19-signin', dataset: { step: 'email' } });
  const fail = m => { err.textContent = m; err.hidden = false; };
  const stepCode = addr => {
    const code = h('input', { id: 'rv19-code', type: 'text', inputmode: 'numeric', autocomplete: 'one-time-code', maxlength: 8, dir: 'ltr', pattern: '[0-9]*' });
    const verify = async () => {
      const v = code.value.replace(/\D/g, '');
      if (v.length < 6) return fail(t('rv19.codeNeeded'));
      try { await api.verifyCode(addr, v); toast(t('rv19.signedIn')); onDone(); } catch (e) { fail(t('rv19.err.' + (e.code || 'bad_code'))); }
    };
    box.dataset.step = 'code'; err.hidden = true;
    box.replaceChildren(h('p', { class: 'oksum' }, t('rv19.codeSent', { email: addr })),
      h('label', { class: 'field', for: 'rv19-code' }, h('span', null, t('rv19.codeLabel')), code), err,
      h('div', { class: 'btnrow' }, Button({ label: t('rv19.verify'), onClick: verify, attrs: { 'data-action': 'rv19-verify' } }),
        Button({ label: t('rv19.otherEmail'), variant: 'quiet', onClick: () => { box.dataset.step = 'email'; box.replaceChildren(...first()); } })));
    code.focus();
  };
  const sendCode = async () => {
    const addr = email.value.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(addr)) return fail(t('rv19.emailBad'));
    if (!ok.checked) return fail(t('rv19.consentNeeded'));
    try { await api.sendCode(addr); stepCode(addr); } catch (e) { fail(t('rv19.err.' + (e.code || 'failed'))); }
  };
  const first = () => [
    h('label', { class: 'field', for: 'rv19-email' }, h('span', null, t('rv19.emailLabel')), email),
    h('label', { class: 'check', for: 'rv19-ok' }, ok, ' ', t('rv19.consent'), ' ', h('a', { href: '../privacy.html', target: '_blank', rel: 'noopener' }, t('rv19.privacy'))),
    err, h('div', { class: 'btnrow' }, Button({ label: t('rv19.sendCode'), onClick: sendCode, attrs: { 'data-action': 'rv19-send-code' } }))];
  box.replaceChildren(...first());
  return box;
}

/* ------------------------------------------------------------------ My space → "Review requests" */
export function myRequestsPanel(ctx) {
  const { t, i18n } = ctx; const api = cloudApi(ctx);
  const root = h('section', { class: 'rv19-mine', 'aria-labelledby': 'rv19-mine-h' }, h('h2', { id: 'rv19-mine-h' }, t('rv19.myRequests')), h('p', { class: 'note' }, t('rv19.loading')));
  const body = (...k) => root.replaceChildren(root.firstChild, ...k.filter(Boolean));
  const load = async () => {
    if (!(await api.available())) return body(h('p', { class: 'note' }, t('rv19.off')));
    if (!(await api.user())) return body(h('p', null, t('rv19.mineSignIn')), signInForm(ctx, api, load));
    let mine; try { mine = await api.mine(); } catch (e) { return body(h('p', { class: 'errsum' }, errText(ctx, e))); }
    /* completed reviews are applied to the matching attempts on this device */
    const attempts = await ctx.repos.assessmentAttempts.list();
    let applied = 0;
    for (const r of mine.filter(x => x.status === 'completed')) {
      const at = attempts.find(a => a.id === r.attempt_id);
      if (!at || at.human_review?.reference === r.reference) continue;
      const def = (await ctx.repos.assessments.listVisible(ctx.session.roles)).find(a => a.id === r.item_id);
      if (!def) continue;
      const qs = await loadQuestions(ctx, def.question_ids);
      await ctx.repos.assessmentAttempts.save(applyReview({ assessment: def, questions: qs, attempt: at, request: r })); applied++;
    }
    if (!mine.length) return body(EmptyState({ title: t('rv19.mineEmpty'), body: t('rv19.mineEmptyBody'), iconName: 'clipboard', action: linkBtn('#/assessments', t('assessments.title'), 'primary') }));
    body(applied ? h('p', { class: 'oksum' }, t('rv19.appliedN', { n: i18n.number(applied) })) : null,
      h('ul', { class: 'plain rv19-list' }, mine.map(r => h('li', { class: 'rv19-req is-' + r.status, dataset: { reference: r.reference, status: r.status } },
        h('p', null, h('strong', null, L(ctx, r.payload?.assessment?.title) || r.item_id), ' ', Badge({ label: t('rv19.state.' + r.status), tone: r.status === 'completed' ? 'ok' : r.status === 'cancelled' ? 'neutral' : 'info' })),
        h('p', { class: 'note' }, r.reference, ' · ', i18n.date(r.created_at), r.reviewer_name ? ' · ' + t('rv19.reviewer', { name: r.reviewer_name }) : ''),
        r.payload?.assessment?.slug ? h('a', { href: `#/assessments/${r.payload.assessment.slug}` }, t('rv19.openResult')) : null))));
  };
  load().catch(e => { console.error(e); body(h('p', { class: 'errsum' }, t('rv19.err.failed'))); });
  return root;
}

/* ------------------------------------------------------------------ #/review-queue (reviewers and the owner) */
export function reviewQueueView(ctx) {
  const { t, i18n } = ctx; const api = cloudApi(ctx);
  const root = h('div', { class: 'rv19-queue' },
    pageHead(ctx, { eyebrow: t('rv19.q.eyebrow'), title: t('rv19.q.title'), lede: t('rv19.q.lede') }));
  const main = h('div', { class: 'stack' }, h('p', { class: 'note' }, t('rv19.loading')));
  root.append(main);
  const show = (...k) => main.replaceChildren(...k.filter(Boolean));
  const load = async () => {
    if (!(await api.available())) return show(h('p', { class: 'note' }, t('rv19.off')));
    if (!(await api.user())) return show(h('p', null, t('rv19.q.signIn')), signInForm(ctx, api, load));
    if (!(await api.isReviewer())) return show(EmptyState({ title: t('rv19.q.notReviewer'), body: t('rv19.q.notReviewerBody'), iconName: 'lock' }));
    let rows, done; try { [rows, done] = await Promise.all([api.queue(), api.done().catch(() => [])]); } catch (e) { return show(h('p', { class: 'errsum' }, errText(ctx, e))); }
    const me = await api.user();
    const open = rows.filter(r => r.status === 'open'), mineA = rows.filter(r => r.status === 'assigned');
    const card = r => h('li', { class: 'rv19-qcard is-' + r.status, dataset: { reference: r.reference } },
      h('p', null, h('strong', null, L(ctx, r.payload?.assessment?.title) || r.item_id), ' ', Badge({ label: t('rv19.state.' + r.status), tone: r.status === 'open' ? 'info' : 'warn' })),
      h('p', { class: 'note' }, r.reference, ' · ', r.learner_name, ' · ', i18n.date(r.created_at), ' · ', t('rv19.q.age', { h: i18n.number(Math.max(0, Math.round((Date.now() - Date.parse(r.created_at)) / 36e5))) })),
      h('div', { class: 'btnrow' },
        r.status === 'open' ? Button({ label: t('rv19.q.claim'), attrs: { 'data-action': 'rv19-claim' }, onClick: async () => { try { await api.claim(r.id); load(); } catch (e) { toast(errText(ctx, e)); load(); } } }) : null,
        r.status === 'assigned' ? Button({ label: t('rv19.q.review'), attrs: { 'data-action': 'rv19-open' }, onClick: () => show(scoreForm(ctx, api, r, load)) }) : null,
        r.status === 'assigned' ? Button({ label: t('rv19.q.release'), variant: 'quiet', attrs: { 'data-action': 'rv19-release' }, onClick: async () => { try { await api.release(r.id); load(); } catch (e) { toast(errText(ctx, e)); } } }) : null));
    show(
      h('section', { 'aria-labelledby': 'rvq-a' }, h('h2', { id: 'rvq-a' }, t('rv19.q.mine'), ' (', i18n.number(mineA.length), ')'),
        mineA.length ? h('ul', { class: 'plain rv19-qlist' }, mineA.map(card)) : h('p', { class: 'note' }, t('rv19.q.none'))),
      h('section', { 'aria-labelledby': 'rvq-o' }, h('h2', { id: 'rvq-o' }, t('rv19.q.open'), ' (', i18n.number(open.length), ')'),
        open.length ? h('ul', { class: 'plain rv19-qlist' }, open.map(card)) : h('p', { class: 'note' }, t('rv19.q.none'))),
      done.length ? h('details', null, h('summary', null, t('rv19.q.done'), ' (', i18n.number(done.length), ')'),
        h('ul', { class: 'plain' }, done.map(r => h('li', null, r.reference, ' · ', L(ctx, r.payload?.assessment?.title) || r.item_id, ' · ', r.reviewer_name || '', ' · ', i18n.date(r.completed_at))))) : null,
      h('p', { class: 'note' }, t('rv19.q.signedAs', { email: me?.email || '' })));
  };
  load().catch(e => { console.error(e); show(h('p', { class: 'errsum' }, t('rv19.err.failed'))); });
  return root;
}

function scoreForm(ctx, api, r, back) {
  const { t, i18n } = ctx;
  const res = { items: {}, overall: '' };
  const items = (r.payload?.items || []).map((it, i) => {
    res.items[it.question_id] = { picks: {}, feedback: '' };
    const fb = h('textarea', { id: 'rv19-fb-' + i, rows: 4, maxlength: MAX_FEEDBACK_CHARS, dir: 'auto', oninput: e => { res.items[it.question_id].feedback = e.target.value; } });
    return h('article', { class: 'rv19-item', dataset: { question: it.question_id } },
      h('h3', { class: 'h-sm' }, i18n.number(i + 1), '. ', L(ctx, it.prompt)),
      answerBox(ctx, it.answer),
      it.self ? h('p', { class: 'note' }, t('rv19.q.learnerSelf', { pct: i18n.number(rubricPercent(it.rubric, it.self) ?? 0) })) : null,
      rubricForm(ctx, { idp: 'rq-' + i, rubric: it.rubric, picks: {}, onPick: (cid, lv) => { res.items[it.question_id].picks[cid] = lv; } }),
      h('label', { class: 'field', for: 'rv19-fb-' + i }, h('span', null, t('rv19.q.feedback')), fb));
  });
  const overall = h('textarea', { id: 'rv19-overall', rows: 4, maxlength: MAX_FEEDBACK_CHARS, dir: 'auto', oninput: e => { res.overall = e.target.value; } });
  const err = h('p', { class: 'errsum', role: 'alert', hidden: true });
  const submit = async () => {
    const bad = validateResult(r.payload, res);
    if (bad.length) { err.textContent = t('rv19.q.incomplete', { n: i18n.number(bad.length) }); err.hidden = false; return; }
    try { await api.complete(r.id, res); toast(t('rv19.q.completed', { ref: r.reference })); back(); } catch (e) { err.textContent = errText(ctx, e); err.hidden = false; }
  };
  return h('section', { class: 'panel rv19 rv19-score', dataset: { reference: r.reference } },
    h('p', null, Button({ label: t('rv19.q.back'), variant: 'quiet', onClick: back })),
    h('h2', null, L(ctx, r.payload?.assessment?.title) || r.item_id),
    h('p', { class: 'note' }, r.reference, ' · ', r.learner_name, ' · ', t('rv19.q.submitted', { date: i18n.date(r.payload?.attempt?.submitted_at || r.created_at) })),
    ...items,
    h('label', { class: 'field', for: 'rv19-overall' }, h('span', null, t('rv19.overall')), overall),
    err, h('div', { class: 'btnrow' }, Button({ label: t('rv19.q.complete'), attrs: { 'data-action': 'rv19-complete' }, onClick: submit })));
}


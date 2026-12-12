/**
 * Quality (ASQ-informed) Academy (Phase 9).
 *
 *  #/academy/quality                        qualityAcademyView — starting point, five routes, ASQ certifications, courses, method guides, CMQ/OE Center
 *  #/academy/quality/certifications         (pmi.js certificationsView with body ASQ)
 *  #/academy/quality/certifications/:slug   (pmi.js certificationView with body ASQ)
 *  #/academy/quality/cmqoe                  cmqoeCenterView — diagnostic, readiness, weak areas by BoK area, study hours, practice, progress, 12-week plan
 *
 * Facts come only from ASQ's official pages, each group verified (date), secondary (BoK counts from a dated provider summary) or
 * pending (go to ASQ). The Academy never claims to be an ASQ partner, never awards RUs and does not reproduce the BoK or exam questions.
 */
import { h, icon } from '../core/dom.js';
import { dataRegion, EmptyState, Badge, Table, ProgressRing, Tabs } from '../ui/components.js';
import { qualityStartingPoint, Q_ROLE_ROUTE, bokAreaResults, readinessIndex, weightedStudyHours, weakAreas, CMQOE_AREA_COURSES, CMQOE_DIAG, readinessBand } from '../domain/quality.mjs';
import { certFactState, showsFacts } from '../domain/pmi.mjs';
import { courseStatus } from '../domain/learner-model.mjs';
import { loadAll, loadFullCourse } from '../data/learner-state.js';
import { L, previewBanner, linkBtn, section, isReviewer, govBadge, toolLink } from '../ui/academy.js';
import { courseCard } from './courses.js';
import { certCard, certsOf, routeCard, stat, studyPlan, certHref } from './pmi.js';
import { academyBanner } from '../ui/art.js';
import { labsToolPanel } from './labs.js';
import { academyLanding, toolPanel, orderCourses } from '../ui/landing.js';
import { readinessBand as readinessBandUi } from '../ui/readiness.js';

const isQCourse = c => c.ecosystem === 'quality' && !c.guide;
const isQGuideCourse = c => c.guide && (c.category === 'quality' || c.ecosystem === 'quality' || c.id.startsWith('CRS-M-'));

function factorText(ctx, f, content) {
  const { t, i18n } = ctx;
  if (f.code === 'target_role') return t('q9.factor.target_role', { value: L(ctx, content.rolesAll.find(r => r.id === f.value)?.name) || f.value });
  if (f.code === 'intent') return t('q9.factor.intent', { value: t('q9.intent.' + f.value) });
  return t('q9.factor.' + f.code, { value: i18n.number(f.value ?? 0) });
}

function startingPoint(ctx, content, learner) {
  const { t } = ctx;
  const sp = qualityStartingPoint({ profile: learner.profile, evidence: learner.evidence, completed: learner.completed });
  const visible = sp.href.startsWith('#/learning-path') ? content.paths.some(p => p.id === sp.route_id) : content.visibleIds.has(sp.target_id);
  return h('section', { class: 'panel feature start', 'aria-labelledby': 'qsp-h', dataset: { start: sp.key, target: sp.target_id } },
    h('p', { class: 'eyebrow' }, icon('compass'), ' ', t('q9.startEyebrow')),
    h('h2', { id: 'qsp-h' }, L(ctx, sp.title)),
    h('p', null, L(ctx, sp.reason)),
    sp.factors.length ? h('details', null, h('summary', null, t('p7.iso.whyThis')), h('ul', null, sp.factors.map(f => h('li', null, factorText(ctx, f, content))))) : null,
    visible
      ? h('div', { class: 'btnrow' }, linkBtn(sp.href, t('p7.iso.startCta'), 'primary', { 'data-action': 'q-start' }), learner.profile ? null : linkBtn('#/welcome', t('phase6.completeProfile')))
      : h('div', null, h('p', { class: 'banner banner-info', role: 'note' }, t('q9.startPending')),
        h('div', { class: 'btnrow' }, linkBtn('#/guides', t('q9.readFundamentals'), 'primary'), learner.profile ? null : linkBtn('#/welcome', t('phase6.completeProfile')))),
    h('p', { class: 'note' }, t('p7.iso.yearsNote')));
}

/** The academy hero (same frame as the ISO and PMI heroes) with the Quality illustration behind the text. */
export function bannerHero(cls, family, iconName, ...kids) {
  return h('header', { class: ['iso-hero', 'q-hero', cls], dataset: { family } }, academyBanner(family, iconName, cls), ...kids);
}

/* ------------------------------------------------------------------ landing */

export function qualityAcademyView(ctx) {
  const { t, i18n } = ctx;
  const region = dataRegion({ t, load: () => loadAll(ctx), render: ({ content, learner }) => {
    const routes = content.paths.filter(p => p.kind === 'quality_route');
    const courses = content.courses.filter(isQCourse);
    const guideCourses = content.courses.filter(isQGuideCourse);
    const guides = (content.guides || []).filter(g => g.kind === 'method');
    const certs = certsOf(content, 'ASQ');
    const tools = content.tools.filter(m => m.system === 'aud' && m.id !== 'aud' && m.id !== 'oec');
    const ready = content.byId(content.assessments, 'ASM-READY-Q-001');
    const figN = (content.figures || []).filter(f => f.id.startsWith('FIG-Q-') || f.id.startsWith('FIG-M-')).length;
    const methodCourses = guideCourses.filter(c => guides.some(g => g.slug === c.guide));
    /* Phase 10A: the shared academy template (src/ui/landing.js). Method-guide courses follow the academy's own courses. */
    return academyLanding(ctx, {
      ready: readinessBandUi(ctx, content, 'quality'),
      key: 'quality', prefix: 'q', heroCls: ['q-hero', 'q-landing'], cls: 'q-landing', family: 'quality', iconName: 'award',
      eyebrow: t('q9.eyebrow'), title: t('q9.title'), lede: t('q9.lede'), statsLabel: t('q9.statsLabel'),
      stats: [stat('book', i18n.number(courses.length), t('q9.statCourses')), stat('image', i18n.number(figN), t('q9.statFigures')),
        stat('award', i18n.number(certs.length), t('q9.statCerts')), stat('route', i18n.number(routes.length), t('q9.statRoutes'))],
      primary: ready ? { href: `#/assessments/${ready.slug}`, label: t('q9.takeReadiness'), action: 'take-readiness' } : { href: '#/library?tab=guides', label: t('q9.readFundamentals') },
      secondary: { href: '#/academy/quality/certifications', label: t('q9.exploreCerts') },
      preview: previewBanner(ctx, [...courses, ...routes, ...certs]),
      next: startingPoint(ctx, content, learner),
      routes: { items: routes, title: t('q9.routes'), mineId: Q_ROLE_ROUTE[learner.profile?.target_role], card: p => routeCard(ctx, p, content, learner, Q_ROLE_ROUTE), pendingTitle: t('q9.routesPending') },
      courses: { items: [...orderCourses(courses, learner), ...methodCourses], title: t('q9.courses'), seeAll: '#/academy/courses?academy=quality', card: c => courseCard(ctx, c, learner), pendingTitle: t('q9.coursesPending') },
      certs: { title: t('q9.certs'), body: certs.length ? h('div', null, h('div', { class: 'cards' }, certs.map(c => certCard(ctx, c))), h('p', null, linkBtn('#/academy/quality/certifications', t('q9.compareCerts'))))
        : EmptyState({ title: t('q9.certsPending'), body: t('p7.pendingBody'), iconName: 'lock', level: 3 }) },
      tools: { title: t('x10a.landing.tools'), items: [
        /* Phase 11: practice labs of this academy (loads itself). */
        labsToolPanel(ctx, 'quality'),
        toolPanel(t('q9.center.eyebrow'), 'gauge', t('x10a.landing.cmqoeBody'), linkBtn('#/academy/quality/cmqoe', t('q9.openCenter'), 'primary', { 'data-action': 'open-center' })),
        toolPanel(t('p7.iso.useTitle'), 'grid', t('q9.useBody'), tools.length ? h('ul', { class: 'tools-mini' }, tools.map(m => h('li', null, toolLink(ctx, m)))) : h('p', { class: 'note' }, t('p7.none'))),
        guides.length ? toolPanel(t('q9.methods'), 'steps', t('q9.methodsNote'), h('ul', { class: 'chips' }, guides.map(g => h('li', { dataset: { guide: g.slug } }, h('a', { href: `#/guides/${g.slug}` }, L(ctx, g.title))))),
          h('p', null, h('a', { href: '#/library?tab=guides' }, t('gd.allGuides')))) : null] },
      about: [t('q9.honesty'), t('q9.certsNote')]
    });
  } });
  return h('div', { class: 'iso quality' }, region);
}

/* ------------------------------------------------------------------ CMQ/OE Center */

/* Phase 24: CMQ/OE key terms. The exam is in English, so each English term sits beside its Arabic name and meaning;
   a filter box narrows the list as the learner types. The list lives on the preparation course record. */
function termsTab(ctx, content) {
  const { t } = ctx;
  const box = h('div', { class: 'cc-terms', dataset: { terms: 'loading' } }, h('p', { class: 'note', role: 'status' }, t('p24.terms.loading')));
  loadFullCourse(ctx, content.byId(content.courses, 'CRS-CMQOE-PREP')).then(full => {
    const items = (full?.glossary || []).slice().sort((a, b) => a.term.localeCompare(b.term, 'en'));
    if (!items.length) { box.dataset.terms = 'none'; box.replaceChildren(h('p', { class: 'note' }, t('p7.pendingShort'))); return; }
    const input = h('input', { class: 'input', type: 'search', id: 'cc-terms-q', 'aria-describedby': 'cc-terms-n', autocomplete: 'off' });
    const count = h('p', { class: 'note', id: 'cc-terms-n', role: 'status', 'aria-live': 'polite' });
    const rows = items.map(x => h('div', { class: 'term', dataset: { term: x.term } },
      h('dt', null, h('span', { lang: 'en', dir: 'ltr' }, x.term), ' ', h('span', { class: 'term-ar', lang: 'ar' }, x.ar)),
      h('dd', null, L(ctx, x.def))));
    const paint = () => {
      const q = input.value.trim().toLowerCase(); let n = 0;
      for (const [i, el] of rows.entries()) { const x = items[i]; const hit = !q || [x.term, x.ar, x.def.ar, x.def.en].some(v => String(v).toLowerCase().includes(q)); el.hidden = !hit; if (hit) n++; }
      count.textContent = t('p24.terms.count', { n: ctx.i18n.number(n), total: ctx.i18n.number(items.length) });
    };
    input.addEventListener('input', paint);
    box.dataset.terms = 'ready';
    box.replaceChildren(h('p', null, t('p24.terms.lede')),
      h('div', { class: 'field' }, h('label', { for: 'cc-terms-q' }, t('p24.terms.search')), input), count, h('dl', { class: 'termlist' }, rows));
    paint();
  }).catch(() => { box.dataset.terms = 'error'; box.replaceChildren(h('p', { class: 'note' }, t('p7.pendingShort'))); });
  return box;
}

const CMQOE_TABS = ['status', 'plan', 'practice', 'terms'];
export function cmqoeCenterView(ctx) {
  const { t, i18n } = ctx;
  const region = dataRegion({ t, load: () => loadAll(ctx), render: ({ content, learner }) => {
    const cert = certsOf(content, 'ASQ').find(c => c.id === 'CERT-CMQOE');
    const diag = content.byId(content.assessments, CMQOE_DIAG);
    const route = content.paths.find(p => p.id === 'ROUTE-Q-CMQOE');
    const areas = cert && showsFacts(certFactState(cert).domains) ? cert.domains : [];
    /* Phase 24: the readiness reading comes from the newer of the diagnostic and the full 2026-format mock, so a mock
       taken after the diagnostic updates every area. */
    const mock = (content.assessments || []).find(a => a.kind === 'mock' && a.certification_id === 'CERT-CMQOE');
    const diagRes = bokAreaResults(learner.attempts, diag, areas);
    const mockRes = mock ? bokAreaResults(learner.attempts, mock, areas) : null;
    const fromMock = !!(mockRes?.attempt && (!diagRes.attempt || String(mockRes.attempt.submitted_at) > String(diagRes.attempt.submitted_at)));
    const res = fromMock ? mockRes : diagRes;
    const ri = readinessIndex(res.areas);
    const band = readinessBand(ri);
    const weak = weakAreas(res.areas);
    const totalQ = areas.reduce((a, d) => a + (d.questions || 0), 0) || 1;
    const courseLinks = ids => ids.map(id => content.byId(content.courses, id)).filter(Boolean)
      .map(cc => h('li', null, h('a', { href: `#/academy/courses/${cc.slug}` }, icon('book'), ' ', L(ctx, cc.title))));

    const hero = bannerHero('q-center', 'quality', 'crown',
      h('p', { class: 'eyebrow' }, icon('crown'), ' ', t('q9.center.eyebrow')), h('h1', null, t('q9.center.title')), h('p', null, t('q9.center.lede')),
      h('div', { class: 'btnrow' }, diag ? linkBtn(`#/assessments/${diag.slug}`, res.attempt ? t('q9.center.retakeDiag') : t('q9.center.takeDiag'), 'primary', { 'data-action': 'cmqoe-diag' }) : null,
        cert ? linkBtn(certHref(cert), t('q9.center.certLink')) : null, route ? linkBtn(`#/learning-path?route=${route.id}`, t('q9.center.routeLink')) : null));
    if (!cert) return h('div', null, hero, EmptyState({ title: t('q9.certsPending'), body: t('p7.pendingBody'), iconName: 'lock', action: linkBtn('#/academy/quality', t('nav.items.qualityAcademy')) }));

    const diagSec = section('cc-diag', t('q9.center.diagTitle'), h('p', null, t('q9.center.diagBody')),
      res.attempt ? h('p', { class: 'note', dataset: { attempt: 'true', source: fromMock ? 'mock' : 'diagnostic' } }, icon('calendar'), ' ', t('q9.center.lastAttempt', { date: i18n.date(String(res.attempt.submitted_at).slice(0, 10)), score: i18n.number(res.attempt.score ?? 0) }), fromMock ? [' ', t('p24.fromMock')] : null)
        : h('p', { class: 'note', dataset: { attempt: 'none' } }, t('q9.center.noAttempt')),
      diag ? null : h('p', { class: 'banner banner-info', role: 'note' }, t('p7.pendingShort')));

    const readySec = section('cc-ready', t('q9.center.readinessTitle'), h('div', { class: 'readiness' },
      ri === null ? h('div', { class: 'ring-empty', 'aria-hidden': 'true' }, icon('gauge')) : ProgressRing({ ratio: ri / 100, label: t('q9.center.readiness'), valueText: i18n.number(ri) + '%' }),
      h('div', null, h('p', { dataset: { readiness: ri === null ? 'none' : String(ri) } }, h('strong', null, t('q9.center.readiness'), ': '), ri === null ? t('q9.center.readinessNone') : [i18n.number(ri), '% — ', t('q9.center.readinessBand.' + band)]),
        h('p', { class: 'note' }, t('q9.center.readinessNote')),
        weak.length ? h('p', null, icon('alert'), ' ', t('q9.center.weakest', { list: weak.map(w => L(ctx, w.name)).join(' · ') })) : (res.attempt ? h('p', null, icon('check'), ' ', t('q9.center.noWeak')) : null))));

    const areaSec = section('cc-areas', t('q9.center.areasTitle'), h('p', { class: 'note' }, t('q9.center.areasNote')),
      certFactState(cert).domains === 'secondary' ? h('p', { class: 'note' }, icon('info'), ' ', t('q9.secondaryBody')) : null,
      h('ul', { class: 'bok-grid' }, res.areas.map(r => h('li', { dataset: { state: r.state === 'mid' ? 'none' : r.state, area: String(r.index) } },
        h('div', { class: 'bok-head' }, h('span', { class: 'bok-no' }, i18n.number(r.index + 1)), h('strong', null, L(ctx, r.name))),
        h('span', { class: 'bok-q' }, t('q9.center.areaQ', { n: i18n.number(r.questions), s: i18n.number(Math.round(100 * r.questions / totalQ)) })),
        h('div', null, Badge({ label: t('q9.center.areaState.' + r.state), tone: r.state === 'ok' ? 'ok' : r.state === 'weak' ? 'warn' : r.state === 'mid' ? 'info' : 'neutral' }),
          r.percent !== null ? [' ', t('q9.center.areaResult', { p: i18n.number(r.percent) })] : null),
        h('ul', { class: 'plain' }, courseLinks(CMQOE_AREA_COURSES[r.index] || []))))));

    const out = h('div', { class: 'planner-out', 'aria-live': 'polite' });
    const err = h('p', { class: 'field-error', id: 'cc-err', hidden: true });
    const input = h('input', { class: 'input', id: 'cc-total', type: 'number', min: '20', max: '400', step: '5', value: '100', inputmode: 'numeric', 'aria-describedby': 'cc-hint cc-err' });
    const paint = v => {
      const n = Number(v);
      if (!Number.isFinite(n) || n < 20 || n > 400) { err.hidden = false; err.textContent = t('q9.plannerInvalid'); input.setAttribute('aria-invalid', 'true'); return; }
      err.hidden = true; input.removeAttribute('aria-invalid');
      const plan = weightedStudyHours(res.areas, Math.round(n));
      out.replaceChildren(Table({ caption: t('q9.plannerCaption', { n: i18n.number(Math.round(n)) }), columns: [{ key: 'd', label: t('q9.col.domain') }, { key: 's', label: t('q9.col.weight') }, { key: 'h', label: t('q9.col.hours'), num: true }],
        rows: [...plan.areas.map(a => ({ d: L(ctx, a.name), s: t('q9.center.areaState.' + a.state), h: i18n.number(a.hours) })), { d: t('q9.practiceReserve'), s: '—', h: i18n.number(plan.practice) }] }));
    };
    input.addEventListener('input', e => paint(e.target.value));
    paint(100);
    const planSec = section('cc-plan', t('q9.center.planTitle'), h('p', { class: 'note' }, t('q9.center.planNote')),
      h('div', { class: 'planner', dataset: { planner: 'cmqoe' } }, h('div', { class: 'field' }, h('label', { for: 'cc-total' }, t('q9.plannerLabel')), h('p', { class: 'hint', id: 'cc-hint' }, t('q9.plannerHint')), input, err), out));

    const routeCourses = (route?.steps || []).filter(s => s.type === 'course').map(s => content.byId(content.courses, s.target_id)).filter(Boolean);
    const finals = routeCourses.map(c => content.byId(content.assessments, c.assessments?.final)).filter(Boolean);
    /* Phase 24: the full mock in the 2026 exam format comes first in the practice tab. */
    const practiceSec = section('cc-practice', t('q9.center.practiceTitle'),
      mock ? h('div', { class: 'cc-mock', dataset: { mock: mock.id } }, h('h3', null, icon('clipboard'), ' ', t('p24.mock.title')),
        h('p', null, t('p24.mock.body', { n: mock.integrity?.draw_count || 0, h: Math.floor((mock.integrity?.time_limit_minutes || 0) / 60), m: (mock.integrity?.time_limit_minutes || 0) % 60 })),
        h('div', { class: 'btnrow' }, linkBtn(`#/assessments/${mock.slug}`, t('p24.mock.cta'), 'primary', { 'data-action': 'cmqoe-mock' }))) : null,
      h('p', null, t('q9.center.practiceBody')),
      finals.length ? h('ul', { class: 'chips' }, finals.map(a => h('li', null, h('a', { href: `#/assessments/${a.slug}` }, icon('question'), ' ', L(ctx, a.title))))) : h('p', { class: 'note' }, t('p7.pendingShort')));
    const comps = (cert.competencies || []).map(id => content.byId(content.competencies, id)).filter(Boolean);
    const compSec = comps.length ? section('cc-comps', t('q9.center.competenciesTitle'), h('ul', { class: 'chips' }, comps.map(x => h('li', null,
      h('a', { href: '#/profile/competencies' }, x.id, ' ', L(ctx, x.name), Number.isFinite(learner.evidence?.[x.id]?.percent) ? ` · ${i18n.number(learner.evidence[x.id].percent)}%` : ''))))) : null;
    const progressSec = routeCourses.length ? section('cc-progress', t('q9.center.progressTitle'), h('p', { class: 'note' }, t('q9.center.progressNote')),
      h('div', { class: 'cards' }, routeCourses.map(c => courseCard(ctx, c, learner)))) : null;

    return h('div', null, hero, previewBanner(ctx, [cert, diag].filter(Boolean)),
      h('p', { class: 'banner banner-warn', role: 'note', dataset: { claims: 'true' } }, icon('shield'), ' ', L(ctx, cert.claims)),
      /* Phase 23 (owner: simplify crowded areas): one long column became three tabs — where you stand, your study plan,
         practice and courses. Every section is still built (tabs are not lazy) and the chosen tab is kept in the URL. */
      Tabs({ label: t('p23.cmqoe.tabs'), initial: Math.max(0, CMQOE_TABS.indexOf(new URLSearchParams(location.hash.split('?')[1] || '').get('tab'))),
        onSelect: i => { const base = location.hash.split('?')[0]; history.replaceState(null, '', base + (i ? '?tab=' + CMQOE_TABS[i] : '')); },
        tabs: [
          { key: 'status', label: t('p23.cmqoe.tStatus'), content: () => h('div', null, diagSec, readySec, areaSec) },
          { key: 'plan', label: t('p23.cmqoe.tPlan'), content: () => h('div', null, planSec, cert.study_plan ? h('div', { dataset: { plan12: 'true' } }, studyPlan(ctx, cert, content)) : null) },
          { key: 'practice', label: t('p23.cmqoe.tPractice'), content: () => h('div', null, practiceSec, compSec, progressSec) },
          { key: 'terms', label: t('p24.terms.tab'), content: () => termsTab(ctx, content) }
        ] }),
      isReviewer(ctx) ? h('p', { class: 'note' }, govBadge(ctx, cert)) : null);
  } });
  return h('div', { class: 'iso quality cmqoe' }, region);
}

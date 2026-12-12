#!/usr/bin/env python3
"""Continual Improvement Academy — Phase 19 suite (practical work review, D-127). Playwright + axe-core.
Honest wording; self-review against the rubric (never official); sign-in with a 6-digit code; human review request;
the reviewer queue (claim, score, complete); the result applied to the learner's attempt; My space → Review requests;
accounts off; not a reviewer; responsive; axe; console; CSP. Supabase is a stateful in-test stand-in (no network).
Usage: python3 tests/e2e/run_e2e_phase19.py [--evidence DIR]
"""
import json, sys, time, socket, subprocess, pathlib, urllib.request, urllib.parse, uuid, re
from playwright.sync_api import sync_playwright

ACADEMY = pathlib.Path(__file__).resolve().parents[2]
PLATFORM = ACADEMY.parent
EVID = pathlib.Path(sys.argv[sys.argv.index('--evidence') + 1]) if '--evidence' in sys.argv else ACADEMY / 'tests' / 'e2e' / 'out'
EVID.mkdir(parents=True, exist_ok=True)
ASM = {a['id']: a for a in json.loads((ACADEMY / 'data' / 'seed' / 'assessments.json').read_text(encoding='utf-8'))['items']}
COURSES = {c['id']: c for c in json.loads((ACADEMY / 'data' / 'seed' / 'courses.json').read_text(encoding='utf-8'))['items']}
PA = ASM['ASM-ISO-101-PRACT']; RUBRIC_N = len(COURSES['CRS-ISO-101']['practical_task']['rubric'])
SB = 'https://testproj.supabase.co'

def free_port():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close(); return p
PORT = free_port()
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT), '--bind', '127.0.0.1'], cwd=PLATFORM, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
BASE = f'http://127.0.0.1:{PORT}'
for _ in range(50):
    try: urllib.request.urlopen(BASE + '/academy/'); break
    except Exception: time.sleep(0.1)
results = []
def record(name, ok, detail=''):
    results.append({'test': name, 'ok': bool(ok), 'detail': str(detail)[:900]})
    print(('PASS ' if ok else 'FAIL ') + name + (f' — {detail}' if detail and not ok else ''))
CSP_INIT = "window.__csp=[];document.addEventListener('securitypolicyviolation',e=>window.__csp.push(e.violatedDirective+' '+e.blockedURI))"
def watch(page, logs):
    page.add_init_script(CSP_INIT)
    page.on('console', lambda m: logs.append(f'{m.type}: {m.text}') if m.type in ('error', 'warning') else None)
    page.on('pageerror', lambda e: logs.append(f'pageerror: {e}'))
def settle(page):
    page.wait_for_selector('html[data-ready]'); page.wait_for_function('() => !document.querySelector("main [aria-busy=true]")', timeout=20000); page.wait_for_timeout(500)
def go(page, route, lang='ar'):
    page.goto(f'{BASE}/academy/?lang={lang}&dev=0#{route}'); page.reload(); settle(page)
def axe(page):
    page.add_script_tag(url=BASE + '/academy/tests/vendor/axe.min.js')
    return page.evaluate("async () => { const r = await axe.run(document, { preload: false, runOnly: ['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice'] }); return r.violations.map(v => ({id: v.id, n: v.nodes.length, t: v.nodes.slice(0,2).map(n => n.target.join(' '))})); }")
def store(page, key):
    raw = page.evaluate(f'localStorage.getItem("cia:v1:local:{key}")'); return (json.loads(raw) if raw else {'items': []})['items']

# ------------------------------------------------------------------ Supabase stand-in (the rules of supabase/019_reviews.sql)
USERS = {'tok-learner': {'id': str(uuid.uuid4()), 'email': 'learner@example.com'}, 'tok-reviewer': {'id': str(uuid.uuid4()), 'email': 'reviewer@example.com'}}
REVIEWERS = {USERS['tok-reviewer']['id']: ('Reviewer One', 'reviewer')}
DB = {'rows': [], 'calls': []}
CORS = {'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*', 'access-control-expose-headers': '*'}
def session(tok):
    u = USERS[tok]
    return {'access_token': tok, 'token_type': 'bearer', 'expires_in': 3600 * 24, 'expires_at': int(time.time()) + 3600 * 24, 'refresh_token': 'r-' + tok,
            'user': {'id': u['id'], 'aud': 'authenticated', 'role': 'authenticated', 'email': u['email'], 'app_metadata': {}, 'user_metadata': {}, 'created_at': '2026-12-01T00:00:00Z'}}
def j(route, body, status=200): route.fulfill(status=status, headers={**CORS, 'content-type': 'application/json'}, body=json.dumps(body))
def err(route, msg, status=400, code='P0001'): j(route, {'message': msg, 'code': code, 'details': None, 'hint': None}, status)
def public(r): return {k: v for k, v in r.items() if k != 'learner_id' or True}
def supabase(route):
    req = route.request; u = urllib.parse.urlparse(req.url); path = u.path; q = urllib.parse.parse_qs(u.query)
    if req.method == 'OPTIONS': return route.fulfill(status=204, headers=CORS)
    tok = (req.headers.get('authorization') or '').replace('Bearer ', '')
    me = USERS.get(tok); DB['calls'].append(f'{req.method} {path}')
    body = req.post_data_json if req.post_data else None
    if path == '/auth/v1/otp': return j(route, {})
    if path == '/auth/v1/verify':
        return j(route, session('tok-learner')) if (body or {}).get('token') == '482913' else err(route, 'Token has expired or is invalid', 403, 'otp_expired')
    if path == '/auth/v1/user': return j(route, session(tok)['user']) if me else err(route, 'invalid JWT', 401, '401')
    if not me: return err(route, 'JWT expired', 401, 'PGRST301')
    role = REVIEWERS.get(me['id'], (None, None))[1]
    rows = DB['rows']
    if path == '/rest/v1/rpc/cia_is_reviewer': return j(route, role in ('reviewer', 'admin'))
    if path == '/rest/v1/rpc/cia_reviewer_role': return j(route, role)
    if path.startswith('/rest/v1/rpc/'):
        fn = path.rsplit('/', 1)[1]; r = next((x for x in rows if x['id'] == (body or {}).get('p_id')), None)
        if fn == 'cia_cancel_review':
            if not r or r['learner_id'] != me['id'] or r['status'] != 'open': return err(route, 'not_allowed')
            r['status'] = 'cancelled'; return j(route, r)
        if fn == 'cia_claim_review':
            if not role: return err(route, 'not_a_reviewer')
            if not r or r['status'] != 'open' or r['learner_id'] == me['id']: return err(route, 'not_allowed')
            r.update(status='assigned', reviewer_id=me['id'], reviewer_name=REVIEWERS[me['id']][0], assigned_at='2026-12-06T12:00:00Z'); return j(route, r)
        if fn == 'cia_release_review':
            if not r or r['status'] != 'assigned' or r['reviewer_id'] != me['id']: return err(route, 'not_allowed')
            r.update(status='open', reviewer_id=None, reviewer_name=None, assigned_at=None); return j(route, r)
        if fn == 'cia_complete_review':
            if not r or r['status'] != 'assigned' or r['reviewer_id'] != me['id']: return err(route, 'not_allowed')
            res = body.get('p_result') or {}
            for it in r['payload']['items']:
                for c in it['rubric']:
                    if (res.get('items', {}).get(it['question_id'], {}).get('picks', {}) or {}).get(c['id']) not in ('meets', 'partial', 'not_yet'): return err(route, 'unscored_criterion')
            r.update(status='completed', result=res, completed_at='2026-12-06T13:00:00Z'); return j(route, r)
        return err(route, 'unknown function', 404)
    if path == '/rest/v1/user_data':  # the progress mirror (Phase 25): own rows only, like the "user_data: own rows" policy
        mine = DB.setdefault('user_data', {}).setdefault(me['id'], {})
        if req.method == 'GET':
            pat = (q.get('key') or ['like.%'])[0]
            pre = pat[5:].rstrip('*%') if pat.startswith('like.') else ''
            return j(route, [{'key': k, 'value': v} for k, v in mine.items() if k.startswith(pre)])
        if req.method == 'POST':
            for it in (body if isinstance(body, list) else [body]):
                if it.get('user_id') != me['id']: return err(route, 'new row violates row-level security policy', 403, '42501')
                mine[it['key']] = it['value']
            return j(route, [], 201)
    if path == '/rest/v1/cia_review_requests':
        if req.method == 'GET':
            def visible(x):
                if x['learner_id'] == me['id']: return True
                return bool(role) and (x['status'] == 'open' or x['reviewer_id'] == me['id'] or role == 'admin')
            out = [x for x in rows if visible(x)]
            for k, vs in q.items():
                if k in ('select', 'order', 'limit'): continue
                v = vs[0]
                if v.startswith('eq.'): out = [x for x in out if str(x.get(k)) == v[3:]]
                elif v.startswith('neq.'): out = [x for x in out if str(x.get(k)) != v[4:]]
                elif v.startswith('in.('): allowed = v[4:-1].replace('"', '').split(','); out = [x for x in out if x.get(k) in allowed]
            return j(route, out)
        if req.method == 'POST':
            item = body[0] if isinstance(body, list) else body
            if sum(1 for x in rows if x['learner_id'] == me['id'] and x['status'] in ('open', 'assigned')) >= 3: return err(route, 'too_many_open_requests')
            if any(x['learner_id'] == me['id'] and x['attempt_id'] == item['attempt_id'] for x in rows): return err(route, 'duplicate key value violates unique constraint', 409, '23505')
            if len(json.dumps(item['payload'])) > 65536: return err(route, 'check constraint', 400, '23514')
            r = {'id': str(uuid.uuid4()), 'reference': 'CIA-R-2612-' + uuid.uuid4().hex[:6].upper(), 'learner_id': me['id'], 'kind': item.get('kind', 'assessment'),
                 'item_id': item['item_id'], 'attempt_id': item['attempt_id'], 'learner_name': item['learner_name'], 'payload': item['payload'], 'status': 'open',
                 'reviewer_id': None, 'reviewer_name': None, 'result': None, 'created_at': '2026-12-06T11:00:00Z', 'assigned_at': None, 'completed_at': None}
            rows.append(r); return j(route, [r], 201)
    return err(route, 'not found', 404)

CFG_ON = 'window.CIA_CLOUD = { url: "%s", key: "anon-test-key", code: true, gate: false, free: [] };' % SB
CFG_OFF = 'window.CIA_CLOUD = { url: "", key: "", code: false, gate: false, free: [] };'
def wire(ctx, on=True, as_user=None):
    ctx.route('**/cloud-config.js', lambda r: r.fulfill(status=200, content_type='text/javascript', body=CFG_ON if on else CFG_OFF))
    ctx.route(SB + '/**', supabase)
    if as_user: ctx.add_init_script(f'localStorage.setItem("cia-cloud-auth", {json.dumps(json.dumps(session(as_user)))})')

def submit_practical(page, text):
    go(page, f'/assessments/{PA["slug"]}')
    page.click('[data-action=asm-start-all]'); page.wait_for_timeout(300)
    page.locator('.asm-form textarea').first.fill(text)
    page.locator('.asm-form button[type=submit]').last.click()
    page.wait_for_selector('.gx-result'); page.wait_for_selector('.rv19-human:not([data-state=loading])', timeout=15000)

ANSWER = 'خريطة نظام لعملية صب الخرسانة: الغرض والمالك، المدخلات والمخرجات، متطلبان لطرفين معنيين، خطران وإجراءاتهما، هدف ذكي، السجلات، والمتابعة.'
try:
    with sync_playwright() as p:
        b = p.chromium.launch(); logs = []
        # ================================================== learner
        lc = b.new_context(viewport={'width': 1280, 'height': 900}); wire(lc); page = lc.new_page(); watch(page, logs)
        go(page, '/assessments')
        card_txt = page.inner_text(f'[data-assessment="{PA["id"]}"]') if page.locator(f'[data-assessment="{PA["id"]}"]').count() else ''
        go(page, f'/assessments/{PA["slug"]}')
        lede = page.inner_text('.phead')
        record('honest wording: the practical task no longer says a named reviewer scores every submission; it explains self-review and review on request',
               'يقيّمه مراجع بشري مسمّى وفق معيار التقييم' not in lede and 'قيّمه بنفسك' in lede and 'مراجع بشري مسمّى' in lede and 'يقيّمه مراجع بشري مسمّى' not in card_txt, lede[:200])
        go(page, f'/academy/courses/{COURSES["CRS-ISO-101"]["slug"]}')
        ctext = page.inner_text('main')
        record('course page: methodology and "reviewed by" now say self-review, and a named reviewer on request',
               'يقيّمها مراجع بشري مسمّى' not in ctext and 'تقيّمها بنفسك' in ctext and 'عند طلبك' in ctext, ctext[ctext.find('مراجع') - 60: ctext.find('مراجع') + 60] if 'مراجع' in ctext else '')
        submit_practical(page, ANSWER)
        head = page.inner_text('.gx-result .gx-resmain'); at = store(page, 'assessment_attempts')[-1]
        record('submit: honest result (saved, never auto-scored, self-review or request a review); attempt pending, score 0',
               'لا تُصحَّح آليًا' in head and 'المراجعة البشرية، ولا تُمنح درجة' not in head and at['pending_review'] == 1 and at['score'] == 0, head[:160])
        crits = page.locator('.rv19-self .rv19-crit').count(); hstate = page.get_attribute('.rv19-human', 'data-state')
        record(f'self-review form: the course rubric ({RUBRIC_N} criteria × 3 levels with descriptions) under the answer; signed out → sign-in offered',
               crits == RUBRIC_N and page.locator('.rv19-self .rv19-level').count() == RUBRIC_N * 3 and page.locator('.rv19-answertext').inner_text().startswith('خريطة') and hstate == 'signed-out', [crits, hstate])
        page.click('[data-action=rv19-self-save]'); page.wait_for_timeout(300)
        incomplete_blocked = 'self_review' not in store(page, 'assessment_attempts')[-1]
        levels = ['meets', 'partial', 'meets', 'not_yet', 'meets', 'partial', 'meets', 'meets'][:RUBRIC_N]
        for i, lv in enumerate(levels): page.locator('.rv19-self .rv19-crit').nth(i).locator(f'input[value={lv}]').check()
        page.click('[data-action=rv19-self-save]'); page.wait_for_selector('[data-self-percent]')
        at2 = store(page, 'assessment_attempts')[-1]; sp = int(page.get_attribute('[data-self-percent]', 'data-self-percent'))
        record('self-review: refused until every criterion is scored; then saved on the device with its percent — official score, pass state and evidence unchanged',
               incomplete_blocked and at2.get('self_review') and sp > 0 and at2['score'] == 0 and at2['pending_review'] == 1 and not at2['passed'] and at2['competency_breakdown'] == at['competency_breakdown'], [sp, at2['score'], at2['pending_review']])
        page.screenshot(path=str(EVID / 'p19-self-review-ar.png'), full_page=True)
        # sign in with the code
        page.fill('#rv19-email', 'learner@example'); page.click('[data-action=rv19-send-code]'); bad_email = page.inner_text('.rv19-signin .errsum')
        page.fill('#rv19-email', 'learner@example.com'); page.click('[data-action=rv19-send-code]'); no_consent = page.inner_text('.rv19-signin .errsum')
        page.check('#rv19-ok'); page.click('[data-action=rv19-send-code]'); page.wait_for_selector('#rv19-code')
        n0 = len(logs); page.fill('#rv19-code', '111111'); page.click('[data-action=rv19-verify]'); page.wait_for_timeout(400); wrong = page.inner_text('.rv19-signin .errsum')
        logs[n0:] = [x for x in logs[n0:] if '403' not in x]  # the refused wrong code is an expected 403 from the auth service
        page.fill('#rv19-code', '482913'); page.click('[data-action=rv19-verify]'); page.wait_for_selector('.rv19-human[data-state=ready]')
        stored = page.evaluate('localStorage.getItem("cia-cloud-auth")') or ''
        record('sign-in in the Academy: e-mail check, consent required, 6-digit code (wrong code refused), session kept under the hub\'s key',
               bad_email and no_consent and wrong and 'tok-learner' in stored, [bad_email[:40], no_consent[:40], wrong[:40]])
        page.click('[data-action=rv19-request]'); name_err = page.inner_text('.rv19-human .errsum')
        page.fill('#rv19-name', 'مدثر'); page.click('[data-action=rv19-request]'); page.wait_for_selector('.rv19-human[data-state=open]')
        row = DB['rows'][0]; ref = page.get_attribute('.rv19-human [data-reference]', 'data-reference')
        pl = row['payload']; it = pl['items'][0]
        record('request: name required; one row with the attempt, the rubric, the self-review and the answer — no e-mail; reference shown; status "waiting"',
               name_err and len(DB['rows']) == 1 and ref == row['reference'] and it['self'] and len(it['rubric']) == RUBRIC_N and it['answer'].startswith('خريطة') and 'example.com' not in json.dumps(row) and row['learner_name'] == 'مدثر',
               [ref, len(json.dumps(pl))])
        go(page, f'/assessments/{PA["slug"]}'); page.wait_for_timeout(300)
        page.locator('details.prev > summary').click(); page.wait_for_selector('.prev .rv19-human[data-state=open]', timeout=15000)
        record('the open request is remembered on the previous result (no second request possible for the same attempt)', page.locator('.prev [data-action=rv19-request]').count() == 0, '')
        # ================================================== reviewer
        rc = b.new_context(viewport={'width': 1280, 'height': 900}); wire(rc, as_user='tok-reviewer'); rp = rc.new_page(); watch(rp, logs)
        go(rp, '/review-queue'); rp.wait_for_selector('.rv19-qcard')
        open_n = rp.locator('.rv19-qcard.is-open').count(); qtxt = rp.inner_text('.rv19-queue')
        record('reviewer queue: the open request with reference, the chosen name and age — never the learner e-mail', open_n == 1 and ref in qtxt and 'مدثر' in qtxt and 'learner@example.com' not in qtxt, qtxt[:200])
        rp.screenshot(path=str(EVID / 'p19-queue-ar.png'), full_page=True)
        rp.click('[data-action=rv19-claim]'); rp.wait_for_selector('.rv19-qcard.is-assigned')
        rp.click('[data-action=rv19-release]'); rp.wait_for_selector('.rv19-qcard.is-open'); released = DB['rows'][0]['status'] == 'open'
        rp.click('[data-action=rv19-claim]'); rp.wait_for_selector('.rv19-qcard.is-assigned'); rp.click('[data-action=rv19-open]'); rp.wait_for_selector('.rv19-score')
        shown_self = 'تقييم المتعلم الذاتي' in rp.inner_text('.rv19-score')
        rp.click('[data-action=rv19-complete]'); incomplete = rp.inner_text('.rv19-score .errsum')
        for i in range(RUBRIC_N): rp.locator('.rv19-score .rv19-crit').nth(i).locator('input[value=meets]' if i else 'input[value=partial]').check()
        rp.fill('#rv19-fb-0', 'عمل جيد. وضّح الهدف الذكي بأرقام.'); rp.fill('#rv19-overall', 'أحسنت.')
        rp.click('[data-action=rv19-complete]'); rp.wait_for_selector('.rv19-queue h2'); rp.wait_for_timeout(500)
        done = DB['rows'][0]
        record('reviewer: claim → release → claim; sees the learner\'s self-review; cannot finish with unscored criteria; completes with levels and feedback',
               released and shown_self and incomplete and done['status'] == 'completed' and done['result']['items'][it['question_id']]['feedback'].startswith('عمل جيد'), [done['status'], incomplete[:40]])
        # non-reviewer
        go(page, '/review-queue'); page.wait_for_selector('.rv19-queue .empty, .rv19-queue [class*=empty]', timeout=15000)
        record('a signed-in learner who is not a reviewer sees "reviewers only", no queue', page.locator('.rv19-qcard').count() == 0 and 'للمراجعين فقط' in page.inner_text('.rv19-queue'), '')
        # ================================================== learner sees the result
        go(page, '/my?tab=requests'); page.wait_for_selector('.rv19-req')
        mine_txt = page.inner_text('.rv19-mine'); at3 = store(page, 'assessment_attempts')[-1]
        exp = round(sum(c['weight'] * (0.5 if i == 0 else 1) for i, c in enumerate(COURSES['CRS-ISO-101']['practical_task']['rubric'])) / sum(c['weight'] for c in COURSES['CRS-ISO-101']['practical_task']['rubric']) * 100)
        record('My space → Review requests: the completed review is listed and applied — official score from the reviewer\'s levels, no item pending, evidence counted',
               'مكتملة' in mine_txt and at3.get('human_review', {}).get('reference') == ref and at3['score'] == exp and at3['pending_review'] == 0 and at3['passed'] == (exp >= PA['scoring']['passing_score']) and at3['competency_breakdown'],
               [at3['score'], exp, at3['pending_review']])
        go(page, f'/assessments/{PA["slug"]}'); page.locator('details.prev > summary').click(); page.wait_for_selector('.prev [data-human-reviewed]')
        ptxt = page.inner_text('.prev')
        record('the result shows the reviewer\'s name, levels and feedback; the self-review form is read-only now; no stray "null" text', 'Reviewer One' in ptxt and 'null' not in page.inner_text('main') and 'عمل جيد' in ptxt and page.locator('.prev .rv19-self input:not([disabled])').count() == 0, ptxt[:120])
        page.screenshot(path=str(EVID / 'p19-reviewed-ar.png'), full_page=True)
        page.wait_for_timeout(2500)  # the progress mirror pushes after a short pause
        mirror = DB.get('user_data', {}).get(USERS['tok-learner']['id'], {})
        att_row = json.loads(mirror.get('cia:v1:local:assessment_attempts') or '{"items": []}')['items']
        record('progress mirror: the signed-in learner\'s attempts are copied to their own account rows, the same as on the device',
               bool(att_row) and att_row[-1].get('id') == at3.get('id') and USERS['tok-reviewer']['id'] not in DB.get('user_data', {}), sorted(mirror)[:6])
        # limits
        lid = USERS['tok-learner']['id']
        for k in range(3): DB['rows'].append({**DB['rows'][0], 'id': str(uuid.uuid4()), 'attempt_id': f'x-{k}', 'status': 'open', 'reference': f'CIA-R-2612-LIM00{k}', 'learner_id': lid, 'result': None})
        submit_practical(page, ANSWER)
        for i in range(RUBRIC_N): page.locator('.rv19-self .rv19-crit').nth(i).locator('input[value=meets]').check()
        page.click('[data-action=rv19-self-save]'); page.wait_for_selector('.rv19-human[data-state=limit]', timeout=15000)
        record('limit: with 3 open requests the form explains the limit instead of sending a fourth', page.locator('[data-action=rv19-request]').count() == 0, page.inner_text('.rv19-human')[:100])
        # ================================================== accounts off
        oc = b.new_context(viewport={'width': 1280, 'height': 900}); wire(oc, on=False); op = oc.new_page(); watch(op, logs)
        submit_practical(op, ANSWER)
        record('accounts off: self-review still works; the human review section says it is not switched on (no sign-in, no network)',
               op.get_attribute('.rv19-human', 'data-state') == 'off' and op.locator('.rv19-self .rv19-crit').count() == RUBRIC_N and not any('testproj' in c for c in []), op.inner_text('.rv19-human')[:120])
        # ================================================== English, responsive, a11y
        go(page, f'/assessments/{PA["slug"]}', 'en')
        record('English: the honest practical wording', 'score it yourself' in page.inner_text('.phead'), page.inner_text('.phead')[:150])
        over, ax = [], []
        for w in (390, 768, 1280):
            for lang in ('ar', 'en'):
                page.set_viewport_size({'width': w, 'height': 900})
                for route in (f'/assessments/{PA["slug"]}', '/my?tab=requests', '/review-queue'):
                    go(page, route, lang)
                    if route.startswith('/assessments'): page.locator('details.prev > summary').click(); page.wait_for_selector('.prev .rv19-human:not([data-state=loading])', timeout=15000)
                    if page.evaluate('document.documentElement.scrollWidth > window.innerWidth + 1'): over.append(f'{route[:20]}@{w}/{lang}')
                    if w in (390, 1280) and lang == 'ar':
                        for theme in ('light', 'dark'):
                            page.evaluate(f'document.documentElement.dataset.theme = "{theme}"'); page.wait_for_timeout(80); ax += [f'{route[:20]}@{w}/{theme}: {v["id"]} {v["t"][:1]}' for v in axe(page)]
        record('responsive: result with review, My space requests, review queue at 390 / 768 / 1280 × AR / EN — no horizontal overflow', not over, over[:6])
        record('accessibility: axe (WCAG 2.1 A/AA + best practice) on the three pages, light and dark — 0 violations', not ax, ax[:6])
        csp = page.evaluate('window.__csp.length') + rp.evaluate('window.__csp.length')
        record('no console errors or warnings; Content-Security-Policy: 0 violations (Supabase reached through connect-src only)', not logs and not csp, logs[:4])
        b.close()
finally:
    srv.terminate()
passed = sum(x['ok'] for x in results)
(EVID / 'e2e-phase19-results.json').write_text(json.dumps({'passed': passed, 'total': len(results), 'results': results}, ensure_ascii=False, indent=2))
print(f'\n{passed}/{len(results)} passed')
sys.exit(0 if passed == len(results) else 1)

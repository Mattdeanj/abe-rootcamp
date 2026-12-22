// Smoke test for the ABE Rootcamp app. Serves citation-trainer/ on a local port, opens every view at
// desktop and phone width, and walks the main flows with the Claude runtime mocked (voice, grading, saving).
// Run: node tests/smoke.js   (needs Playwright with Chromium). Exits non-zero on any failure.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const DIR = path.join(__dirname, '..', 'citation-trainer');
const SHOTS = process.env.SHOTS || '';
const TYPES = { '.css': 'text/css', '.svg': 'image/svg+xml', '.html': 'text/html','.js':'text/javascript', '.json': 'application/json', '.webp': 'image/webp' };
const server = http.createServer((req, res) => {
  const f = path.join(DIR, path.normalize(decodeURIComponent(req.url.split('?')[0])).replace(/^([/\\]|\.\.)+/, '') || 'index.html');
  fs.readFile(f.endsWith(path.sep) || f === DIR ? path.join(DIR, 'index.html') : f, (e, b) => {
    if (e) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'text/html' }); res.end(b);
  });
});
const fails = [];
const check = (ok, msg) => { if (!ok) { fails.push(msg); console.log('FAIL', msg); } };
const VIEWS = ['home', 'study', 'lessons', 'lesson-vpt', 'lesson-retreat', 'lesson-replant', 'lesson-emergencies', 'lesson-pulpbio', 'lesson-lookalikes', 'lessons/trauma', 'xray', 'sheets', 'browse', 'listen', 'cards', 'quiz', 'cases', 'rapid', 'pics', 'exam', 'sprint', 'casesheet/m02', 'casesheet/m02/examiner', 'progress'];
// A stand-in for the artifact runtime: no database (so progress stays in localStorage), instant voice, canned grading.
const MOCK = () => {
  window.__saved = []; window.__spoken = [];
  const caps = {
    tts: { speak: async t => { window.__spoken.push(typeof t === 'string' ? t : JSON.stringify(t)); await new Promise(r => setTimeout(r, 30)); }, stop() {}, pause() {}, resume() {}, onState() {} },
    sample: { json: async () => ({ score: 2, hit: ['Named the diagnosis'], missed: ['Did not mention CBCT'], wrong: [], cites_credited: ['Bender 1961'], cites_missed: [], feedback: 'Solid answer.', probe: 'Why?' }) },
    downloads: { save: async o => { window.__saved.push(o.filename); return { status: 'saved' }; } },
  };
  window.claude = { use: async n => caps[n] || null };
};
(async () => {
  await new Promise(r => server.listen(0, r));
  const base = 'http://localhost:' + server.address().port + '/index.html';
  const browser = await chromium.launch();
  for (const [name, w, h, scheme, mock] of [['desktop', 1200, 900, 'light', false], ['phone', 390, 800, 'dark', true]]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, colorScheme: scheme });
    if (mock) await ctx.addInitScript(MOCK);
    const p = await ctx.newPage(); const errs = [];
    p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|ERR_|fonts\./.test(m.text())) errs.push(m.text()); });
    p.on('pageerror', e => errs.push('pageerror: ' + e.message));
    const shot = async n => { if (SHOTS) await p.screenshot({ path: path.join(SHOTS, name + '-' + n.replace(/\W+/g, '_') + '.png') }); };
    for (const v of VIEWS) {
      await p.goto(base + '#' + v); await p.waitForTimeout(450);
      check((await p.locator('#view').innerText()).trim().length > 40, name + ' #' + v + ' rendered almost nothing');
      check(!(await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)), name + ' #' + v + ' scrolls sideways');
      await shot(v);
    }
    // first run: Start here panel and the Progress empty state, then dismiss the panel
    await p.goto(base + '#progress'); await p.waitForTimeout(300);
    check(await p.locator('.emptyst').count() === 1, name + ' progress empty state missing on first run');
    await p.goto(base + '#home'); await p.waitForTimeout(300);
    check(await p.locator('.starthere').count() === 1, name + ' Start here panel missing on first run'); await shot('home_start');
    await p.click('#introdone'); await p.waitForTimeout(150);
    check(await p.locator('.starthere').count() === 0, name + ' Start here panel did not hide');
    // Journal navigation preserves study links, the rating bar and optional case films.
    await p.click('#tabs a[href="#study"]');
    await p.waitForSelector('.jStudy');
    check(await p.locator('.jStudy .jRow').count() === 10, name + ' study index incomplete');
    await p.click('.jStudy a[href="#cards"]');
    await p.waitForSelector('#reveal');
    check(await p.locator('#tabs [aria-current="location"][href="#study"]').count() === 1, name + ' Study not active');
    await p.click('#reveal');
    await p.waitForSelector('.grade.g2');
    check(await p.locator('button.grade').count() === 4, name + ' flashcard grades missing');
    if (w <= 700) {
      const dock = await p.locator('#tabs').boundingBox();
      const rating = await p.locator('.grade.g2').boundingBox();
      check(rating.y + rating.height <= dock.y + 1, name + ' dock covers grading buttons');
    }
    await p.click('#tabs a[href="#exam"]');
    await p.waitForSelector('.jCaseList');
    const casesBefore = await p.locator('.examGrid [data-cid]').count();
    await p.click('[data-jfilms]');
    await p.waitForSelector('.examGrid:not(.jCaseList)');
    check(casesBefore > 0 && casesBefore === await p.locator('.examGrid [data-cid]').count(), name + ' preview toggle changed cases');
    await p.click('[data-jfilms]');
    // radiograph drill: tap the film to enlarge it, tap again to shrink
    await p.goto(base + '#xray'); await p.waitForTimeout(300);
    // job 121: before the answer, the film's description must not give the finding away
    check(await p.evaluate(() => [...document.querySelectorAll('#view .xfilm img')].every(i => /^Practice radiograph/.test(i.alt))), name + ' x-ray film alt text gives away the finding before the answer');
    await p.click('.xfilm'); await p.waitForTimeout(250);
    check(await p.locator('.xfilm.zoom').count() === 1, name + ' film did not enlarge'); await shot('xray_zoom');
    // job 118: focus moves into the viewer, + zooms, Invert filters the image not the frame
    check(await p.evaluate(() => document.getElementById('scope').contains(document.activeElement)), name + ' viewer opened without focus inside it');
    await p.keyboard.press('+'); await p.waitForTimeout(80);
    check(await p.evaluate(() => document.querySelector('#scope .scale').value) === '150%', name + ' + key did not zoom the viewer');
    await p.evaluate(() => document.querySelector('#scope [data-invert]').click()); await p.waitForTimeout(80);
    check(await p.evaluate(() => { const f = document.querySelector('#scope .xfilm'); return !f.style.filter && /invert\(1\)/.test(f.style.getPropertyValue('--flt')); }), name + ' invert should filter the image, not the frame');
    await p.click('.xfilm'); await p.waitForTimeout(150);
    check(await p.locator('.xfilm.zoom').count() === 0, name + ' film did not shrink');
    // lesson figure: on a phone, tap to enlarge the text
    if (w <= 600) {
      await p.goto(base + '#lesson-retreat'); await p.waitForTimeout(300);
      await p.evaluate(() => document.querySelector('.lfig').click()); await p.waitForTimeout(150);
      check(await p.locator('.lfig.zoom').count() === 1, name + ' lesson figure did not enlarge'); await shot('lfig_zoom');
      await p.evaluate(() => document.querySelector('.lfig').click()); await p.waitForTimeout(300); // job 326: closing the viewer steps history back; let that land before the next page
    }
    // a data file that fails to load shows a retry button, and retry recovers
    { let fail = true; await p.route('**/exam_cases.json', r => fail ? r.abort() : r.continue());
      await p.goto(base + '#exam'); await p.reload(); await p.waitForTimeout(800);
      check(await p.locator('[data-retry]').count() === 1, name + ' no retry button after a failed load');
      fail = false; await p.click('[data-retry]'); await p.waitForTimeout(500);
      check(await p.locator('.lcard').count() >= 40, name + ' retry did not load the mock cases'); await p.unroute('**/exam_cases.json'); }
    // job 142: the citation list failing shows Try again, which loads the course; blocked storage still works and says so
    { let fail = true; await p.route('**/citations.json', r => fail ? r.abort() : r.continue());
      await p.goto(base + '#cards'); await p.reload(); await p.waitForTimeout(800);
      check(await p.locator('[data-boot]').count() === 1, name + ' no Try again when the citation list fails');
      fail = false; await p.click('[data-boot]'); await p.waitForSelector('#view .card, #view .cardbox, #view [data-g]', { timeout: 5000 }).catch(() => {});
      check(!(await p.locator('[data-boot]').count()), name + ' Try again did not load the course'); await p.unroute('**/citations.json'); }
    { const c2 = await browser.newContext({ viewport: { width: w, height: h }, colorScheme: scheme });
      await c2.addInitScript(() => { Object.defineProperty(window, 'localStorage', { get() { throw new DOMException('blocked', 'SecurityError'); } }); });
      const p2 = await c2.newPage(); const e2 = []; p2.on('pageerror', e => e2.push(e.message));
      await p2.goto(base + '#home'); await p2.waitForSelector('.memwarn', { timeout: 5000 }).catch(() => {});
      check(await p2.locator('.memwarn').count() === 1 && !e2.length, name + ' blocked storage: no warning or a page error ' + e2.join(' | '));
      await c2.close(); }
    // citation of the day: reveal, mark known, counts for today
    await p.goto(base + '#home'); await p.waitForTimeout(300);
    check(await p.locator('.cotd').count() === 1, name + ' no citation of the day on Home');
    await p.click('[data-ct="show"]'); await p.click('[data-ct="knew"]'); await p.waitForTimeout(150);
    check(/in a row/.test(await p.locator('.cotd').innerText()), name + ' citation of the day did not record');
    // case drill: prev/next bar, and each option says right, missed or not for this case after checking
    await p.goto(base + '#cases'); await p.waitForTimeout(300);
    await p.click('.cnav [aria-label="Next case"]'); await p.waitForTimeout(100); check(/Case 2 of/.test(await p.locator('.cnav').innerText()), name + ' case drill next did not move');
    await p.click('.cnav [aria-label="Previous case"]'); await p.waitForTimeout(100);
    await p.click('.chk label >> nth=0'); await p.click('#csub'); await p.waitForTimeout(150);
    check(await p.locator('.chk .cv').filter({ hasText: /Right|Missed|Not for this case/ }).count() >= 1, name + ' case drill options have no verdicts');
    check(/of \d+ right/.test(await p.locator('#cres').innerText()), name + ' case drill result line missing above the options');
    check(await p.evaluate(() => document.activeElement.id) === 'cres', name + ' focus did not move to the case drill result'); await p.click('#cagain');
    // self-grading follows the rubric (job 92)
    check(await p.evaluate(() => selfScore(3, 3, true, true, false) === 3 && selfScore(3, 3, false, true, false) === 2 && selfScore(3, 3, true, false, false) === 1 && selfScore(1, 3, true, true, false) === 1 && selfScore(3, 3, true, true, true) === 0 && selfScore(0, 3, false, false, false) === 0 && selfScore(3, 4, true, true, false) === 3 && selfScore(2, 3, true, true, false) === 2 && selfScore(3, 5, true, true, false) === 2), name + ' self-grade scoring does not follow the rubric');
    check(await p.evaluate(() => spoken('Tooth #19: NaOCl vs CHX, 3-4 mm, ~86%, >2 mm short, 5.5 °C, CBCT & AAE, e.g. MTA') === 'Tooth number 19: sodium hypochlorite versus chlorhexidine, 3 to 4 millimetres, about 86%, more than 2 millimetres short, 5.5 degrees Celsius, C B C T and A A E, for example M T A'), name + ' speech text cleaner wrong: ' + await p.evaluate(() => spoken('Tooth #19: NaOCl vs CHX, 3-4 mm, ~86%, >2 mm short, 5.5 °C, CBCT & AAE, e.g. MTA')));
    {
      // search quality (job 99): abbreviations, spellings and word forms find the same citations
      const SQ = [['apicoectomy', 'Setzer'], ['re-treatment', 'Ng'], ['anaesthesia', ''], ['cone beam', ''], ['NaOCl', ''], ['chlorhexidine', 'Basrani'], ['VRF', ''], ['ECR', 'Patel'], ['avulsed', ''], ['fractured', ''], ['Kakehashi', 'Kakehashi'], ['Ng 2011', 'Ng'], ['MRONJ', 'Ruggiero'], ['electric pulp test', '']];
      const bad = await p.evaluate(SQ => SQ.filter(([q, who]) => { const R = searchHits(q.toLowerCase().split(/\s+/)); return !R.cite.length || (who && !R.cite.slice(0, 3).some(r => r[2].includes(who))); }).map(x => x[0]), SQ);
      check(!bad.length, name + ' search misses: ' + bad.join(', '));
    }
    check(await p.evaluate(async () => (await fetch('citations.json').then(r => r.json())).filter(c => /\b(1[89]|20)\d\d\b/.test(wText(c))).map(c => c.id).join()) === '', name + ' a cite-when prompt names a year');
    check(await p.evaluate(async () => (await fetch('citations.json').then(r => r.json())).filter(c => { const y = new RegExp('\\b' + String(c.year).replace(/\D/g, '') + '\\b'); return y.test(topicHint(c)) || y.test(plainMask(c, c.finding, 'blank')); }).map(c => c.id).join()) === '', name + ' a topic hint or spoken prompt names the year'); // job 323
    check(await p.evaluate(async () => { const cs = await fetch('citations.json').then(r => r.json()); const S7 = cs.find(c => c.id === 'S07-028'), S3 = cs.find(c => c.id === 'S03-001');
      return cs.every(c => !/[\u0000\u0001]/.test(maskText(c)) && !maskText(c).includes(c.year)) && /^This guidance: antibiotics/.test(maskText(S7)) && /Reaffirmed in 2021\.$/.test(maskText(S3)); }), name + ' masked prompts do not read naturally');
    check(await p.evaluate(async () => { const cs = await fetch('citations.json').then(r => r.json()); const A = cs.find(c => c.id === 'S06-038');
      return /^The revised trauma guidelines/.test(maskText(A)) && !cs.some(c => /Endodontists/.test(c.authors) && /\bAAE\b/.test(maskText(c))); }), name + ' an AAE prompt names the AAE');
    check(await p.evaluate(async () => { const cs = await fetch('citations.json').then(r => r.json()); const by = id => cs.find(c => c.id === id);
      return sayName(by('S07-016')) === 'Lockhart and colleagues, for the ADA, 2019' && sayName(by('S02-019')) === 'Miller and Glickman, 1950' && sayName(by('S06-022')) === 'AAE Position Statement on VPT, 2021, the one on VPT for irreversible pulpitis'
        && spoken('store in HBSS/milk/saline; MD -1.11') === 'store in H B S S or milk or saline; mean difference minus 1.11'
        && spoken('types I-VIII; IL-1 and TMD/myofascial pain at 6 h; US and European') === 'types one to eight; interleukin 1 and T M D or myofascial pain at 6 hours; U S and European'
        && spoken('above 7 kg; Micro-CT; 2× higher; 60 Gy') === 'above 7 kilograms; micro C T; 2 times higher; 60 gray'; }), name + ' Listen wording wrong');
    // Matt, Dec 21: longer first steps, and a retired study stays out until it is missed
    check(await p.evaluate(() => { const a = next(null, 2), b = next(next(null, 2), 2), e = next(null, 3), k = { r: 3, i: 3650, e: 2.5, l: 0, k: 1, d: Date.now() + 3650 * 864e5 };
      return a.i === 4 && b.i >= 8 && e.i === 10 && next(k, 2).k === 1 && next(k, 2).d === k.d && !next(k, 0).k && next(k, 0).i === 0; }), name + ' card intervals or retire rule wrong');
    check(await p.evaluate(() => dayWeak({exs: []}, {rows: {1: [1, 1], 2: [0, null], 3: [3, 3], 4: [2, "p"], 5: [1.5, 2]}}).map(w => w.k).join() === "2,1,5"), name + " exam day weakest sections wrong");
    // twins (job 91): a citation whose finding says the same thing is never a wrong option for the other
    check(await p.evaluate(async () => { const data = await (await fetch('citations.json')).json(), ls = await (await fetch('lessons.json')).json(); const c = data.find(x => x.id === 'S01-001'), L = ls.find(l => l.id === 'radiographs'), cs = L.cites.map(id => data.find(x => x.id === id)).filter(Boolean);
      for (let i = 0; i < 40; i++) { if (quizOpts(c, 'f').some(x => x.id === 'S01-017')) return false; if (lChkMake(L, cs).qs.some(q => q.c === 'S01-001' && q.ch.includes('S01-017'))) return false; } return true; }), name + ' a twin citation was offered as a wrong option');
    // lesson check-yourself: answering shows which study it was and when to cite it
    await p.goto(base + '#lesson-retreat'); await p.waitForTimeout(300);
    await p.evaluate(() => document.querySelector('[data-lq="0"][data-li="0"]').click()); await p.waitForTimeout(150);
    check(/When to cite/.test(await p.locator('.lqfb').first().innerText()), name + ' lesson check gave no feedback');
    // rapid fire: a full round ends in a compact result list
    await p.goto(base + '#rapid'); await p.waitForTimeout(300); await p.click('[data-r="start"]'); await p.waitForTimeout(150);
    for (let i = 0; i < 20; i++) { await p.evaluate(() => { const n = document.querySelector('[data-r="next"]') || document.querySelector('[data-r="check"]'); if (n) n.click(); }); await p.waitForTimeout(60); }
    check(await p.locator('.rres li').count() === 10, name + ' rapid fire results missing');
    // quiz: four distinct options; a wrong pick explains what that option was
    await p.goto(base + '#quiz'); await p.waitForTimeout(300);
    const qn = await p.locator('.opts .opt').count(); check(qn === 4, name + ' quiz shows ' + qn + ' options');
    // wait for each answer to render: slow CI runners missed it on Dec 15 (run 49544210230)
    for (let k = 0; k < 12; k++) { await p.waitForSelector('.opts .opt', { timeout: 10000 }); await p.click('.opts .opt >> nth=0');
      await p.waitForSelector('.opts .opt.wrong, .opts .opt.right, #nextq', { timeout: 10000 }).catch(() => {}); await p.waitForTimeout(150);
      if (await p.locator('.opts .opt.wrong').count()) break; await p.click('#nextq'); await p.waitForTimeout(150); }
    await p.waitForSelector('.qwhy', { timeout: 5000 }).catch(() => {});
    check(await p.locator('.qwhy').count() === 1, name + ' quiz gave no explanation for a wrong pick'); await shot('quiz_wrong');
    // flashcards: reveal, grade, undo, star
    await p.goto(base + '#cards'); await p.waitForTimeout(300); await p.click('.film.flip'); await p.waitForTimeout(150);
    check(await p.locator('.grade').count() === 4, name + ' tapping the card did not flip it');
    await p.click('[data-g="2"]'); await p.waitForTimeout(150);
    await p.goto(base + '#cards'); await p.waitForTimeout(300);
    await p.focus('#reveal'); await p.keyboard.press('Enter'); await p.waitForTimeout(150);
    check((await p.locator('.grade').allInnerTexts()).some(t => /back (tomorrow|in \d+ days)/.test(t)), name + ' grade buttons do not say when the card comes back');
    check(await p.evaluate(() => document.activeElement.classList.contains('grade')), name + ' focus lost after showing a flashcard answer with the keyboard');
    await p.waitForSelector('[data-g="2"]', { timeout: 10000 }).catch(() => {});
    await p.click('[data-g="2"]');
    // wait for the re-render instead of checking at once: a slow CI runner failed here on Dec 12 (run 48981730153)
    await p.waitForSelector('#undo', { timeout: 15000 }).catch(() => {});
    check(await p.locator('#undo').count() === 1, name + ' undo button missing after a grade');
    check(/Good/.test(await p.locator('#undo').innerText()) && /^Last card: .+, Good, back /.test(await p.locator('.lastg').innerText()), name + ' last-grade line or undo label wrong');
    await p.click('#undo'); await p.waitForSelector('[data-g="2"]', { timeout: 5000 }).catch(() => {}); check(await p.locator('[data-g="2"]').count() === 1, name + ' undo did not bring the card back');
    await p.click('[data-g="0"]'); await p.click('.jSession [data-star]');
    check(await p.evaluate(() => Object.keys(JSON.parse(localStorage.getItem('endo-trainer-v1')).meta.star || {}).length) === 1, name + ' star not saved');
    // search -> citation details -> where it comes up
    await p.click('[data-open="search"]'); await p.fill('#sq', 'sjogren 1990'); await p.waitForTimeout(100);
    check(await p.locator('.sres').count() >= 1, name + ' search found nothing for "sjogren 1990"'); await shot('search');
    await p.keyboard.press('Enter'); await p.waitForTimeout(100);
    check(/Sj.gren/.test(await p.locator('#dtitle').innerText()), name + ' citation details did not open'); await shot('cite');
    check(await p.locator('.uses li').count() >= 1, name + ' citation details list no uses');
    await p.keyboard.press('Escape');
    // settings: exam date and pace on Home
    await p.goto(base + '#home'); await p.click('[data-open="set"]');
    const d = new Date(Date.now() + 40 * 864e5), ds = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
    await p.fill('#sdate', ds); await p.dispatchEvent('#sdate', 'change'); await shot('settings');
    check(/That is 40 days away/.test(await p.locator('#sdateeff').innerText()), name + ' settings did not explain the exam date');
    await p.click('[data-d="npd"][data-n="40"]'); check(/At 40 a day, the last new card/.test(await p.locator('#snpdeff').innerText()), name + ' settings did not explain the pace');
    check(await p.evaluate(() => document.activeElement.dataset.n) === '40', name + ' focus lost after choosing new cards a day');
    await p.click('[data-d="npd"][data-n="20"]'); await p.keyboard.press('Escape');
    check(/40 days to your exam/.test(await p.locator('.plan').innerText()), name + ' countdown wrong: ' + (await p.locator('.plan').innerText()).slice(0, 60));
    await p.click('[data-pace]'); check(await p.evaluate(() => JSON.parse(localStorage.getItem('endo-trainer-v1')).meta.set.npd) > 20, name + ' pace button did not raise new cards'); await shot('home_plan');
    // picture quiz and memory pictures
    await p.goto(base + '#pics'); await p.click('[data-pq="start"]'); await p.waitForSelector('.pqimg img');
    check(await p.waitForFunction(() => { const i = document.querySelector('.pqimg img'); return i && i.complete && i.naturalWidth > 0; }, null, { timeout: 5000 }).then(() => true, () => false), name + ' picture did not load');
    await p.click('[data-pq="hint"]'); check(/Hint: /.test(await p.locator('.pqhint').innerText()), name + ' picture hint did not show');
    await p.click('[data-pq="show"]'); await p.click('[data-pq="miss"]'); await shot('picquiz');
    const npq = await p.evaluate(() => pqAll().length);
    for (let i = 1; i < npq; i++) { await p.click('[data-pq="show"]'); await p.click('[data-pq="got"]'); }
    check(new RegExp((npq - 1) + ' of ' + npq + ' named').test(await p.locator('#view').innerText()), name + ' picture quiz did not finish with one missed');
    await p.click('[data-pq="redo"]'); check(/of 1\b/.test(await p.locator('.pq .xbar').innerText()), name + ' retry of the missed picture did not start');
    await p.goto(base + '#pics'); await p.goto(base + '#home'); await p.goto(base + '#pics');
    await p.goto(base + '#lesson-lesions'); await p.click('.picrow button'); await p.waitForSelector('#dlg[open] .dpic'); await p.keyboard.press('Escape');
    await p.goto(base + '#listen'); await p.selectOption('#lnsrc', 'all'); await p.selectOption('#lngap', '3'); await p.click('[data-ln="start"]'); await p.waitForTimeout(400); await shot('listening');
    check(/1 of 20/.test(await p.locator('#view').innerText()), name + ' listen did not start');
    await p.click('[data-ln="skip"]'); await p.waitForTimeout(400); check(/2 of 20/.test(await p.locator('#view').innerText()), name + ' listen skip did not advance');
    if (mock) check(await p.evaluate(() => window.__spoken.length) >= 1, name + ' listen did not speak');
    await p.click('[data-ln="reveal"]'); await p.waitForSelector('.lnsteps li.on >> text=Answer', { timeout: 4000 });
    await p.keyboard.press('m'); check(await p.getAttribute('[data-ln="miss"]', 'aria-pressed') === 'true', name + ' listen missed-it mark did not stick');
    await p.click('[data-ln="stop"]');
    // a 10-citation session run to the end: the summary offers the missed ones as a deck
    await p.selectOption('#lnn', '10'); await p.click('[data-ln="start"]');
    for (let i = 0; i < 10; i++) { await p.evaluate(() => { const r = document.querySelector('[data-ln="reveal"]'); if (r) r.click(); }); await p.waitForSelector('[data-ln="miss"]', { timeout: 4000 }); if (i < 2) await p.click('[data-ln="miss"]'); await p.click('[data-ln="skip"]'); await p.waitForTimeout(150); }
    await p.waitForSelector('#lndone', { timeout: 4000 }); check(/Drill the 2 I missed/.test(await p.locator('#view').innerText()), name + ' listen summary did not offer the 2 missed');
    await p.click('[data-ln="drillmiss"]'); await p.waitForTimeout(300); check(/Missed in Listen/.test(await p.locator('#view').innerText()), name + ' listen missed deck did not open');
    // mock exam: answer one question, see grading and the model answer
    await p.goto(base + '#exam'); await p.waitForTimeout(300); await p.click('[data-x="start"]');
    // A quick switch to Home followed by a reload must keep the draft and original case.
    await p.fill('#xans', 'Journal resume check');
    await p.goto(base + '#home');
    await p.waitForSelector('.jAction');
    await p.reload();
    await p.click('.jAction[data-jresume="resume"]');
    await p.waitForSelector('#xans');
    check(await p.inputValue('#xans') === 'Journal resume check', name + ' case draft lost after Home and reload');
    check(await p.locator('#xcase .jReport:not([open])').count() === 1, name + ' image description exposed before interpretation');
    await p.fill('#xans', 'Deep distal caries near the pulp horn, widened PDL, no lesion (Bender and Seltzer 1961).'); await p.click('[data-x="submit"]'); await p.waitForTimeout(300);
    if (mock) check(/2 of 3/.test(await p.locator('.xgrade').innerText()), name + ' Claude grade not shown');
    else { await p.click('.xgrade input[data-kp] >> nth=0'); await p.click('[data-x="selfdone"]'); check(/You missed/.test(await p.locator('.xgrade').innerText()), name + ' self-grade lost the missed points'); }
    check(await p.locator('.xgrade .model').count() === 1, name + ' model answer missing'); await shot('exam_graded');
    await p.click('[data-x="quit"]'); await p.waitForTimeout(200);
    if (!mock) check(await p.locator('.xnext a[href="#sprint"]').count() === 1, name + ' results lack the work-on-next panel');
    check(/1\. Radiographic Examination/.test(await p.locator('.xrevsec').first().innerText()), name + ' results not grouped by section');
    await p.click('[data-x="revall"]'); check(await p.evaluate(() => [...document.querySelectorAll('#view details.xcase')].every(d => d.open)), name + ' open every answer did not work');
    if (mock) { await p.click('[data-sh="save"]'); await p.waitForTimeout(100); check((await p.evaluate(() => window.__saved)).some(f => /^abe-rootcamp-mock-case-results/.test(f)), name + ' results copy not saved'); }
    check(await p.evaluate(() => { const e = JSON.parse(localStorage.getItem('endo-trainer-v1')).meta.exams; return !!(e && e.m01 && e.m01.secs && e.m01.hist.length === 1); }), name + ' exam result not stored with section scores');
    await p.goto(base + '#progress'); await p.waitForTimeout(300); check(await p.locator('.ready .pill').count() === 1, name + ' progress shows no mock score'); await shot('progress2');
    check(/Study next/.test(await p.locator('#view').innerText()), name + ' progress has no study-next plan');
    check(await p.evaluate(() => { const e = JSON.parse(localStorage.getItem('endo-trainer-v1')).meta.exams.m01; return !!(e.hist[0].s && Object.keys(e.hist[0].s).length); }), name + ' mock run lacks section scores for trends');
    // section sprint: start on the default weakest sections, answer, score each question, see results and drill misses
    await p.goto(base + '#sprint'); await p.waitForTimeout(300); await p.click('[data-sp="start"]'); await p.waitForTimeout(200);
    const nsp = +(/of (\d+)/.exec(await p.locator('.xbar').innerText()) || [0, 0])[1]; check(nsp >= 6, name + ' sprint has too few questions: ' + nsp);
    for (let i = 0; i < nsp; i++) { if (i === 0) await p.fill('#spans', 'Test answer'); await p.click('[data-sp="show"]'); await p.click('[data-sp="score"][data-s="' + (i % 4) + '"]'); }
    await shot('sprint_done'); check(/Sprint results/.test(await p.locator('#view').innerText()), name + ' sprint did not finish');
    check(await p.evaluate(() => { const m = JSON.parse(localStorage.getItem('endo-trainer-v1')).meta.sprint; return !!(m && m.hist.length === 1 && Object.keys(m.secs).length === 2); }), name + ' sprint result not stored');
    await p.click('[data-sp="drill"]'); await p.waitForTimeout(200); check(/Section sprint misses/.test(await p.locator('#view').innerText()), name + ' sprint drill deck not opened');
    // flashcard session summary (job 79): grade the last 3 new cards of the day, one Again
    await p.evaluate(() => { const d = new Date(); const t = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); const j = JSON.parse(localStorage.getItem('endo-trainer-v1') || '{}'); localStorage.setItem('endo-trainer-v1', JSON.stringify({ st: {}, meta: Object.assign({}, j.meta || {}, { days: {}, newDay: t, newN: ((j.meta && j.meta.set && j.meta.set.npd) || 20) - 3 }) })); });
    await p.goto(base + '#cards'); await p.reload(); await p.waitForTimeout(600);
    for (const g of [0, 2, 3]) { await p.evaluate(() => document.getElementById('reveal').click()); await p.waitForTimeout(80); await p.evaluate(g => document.querySelector('[data-g="' + g + '"]').click(), g); await p.waitForTimeout(80); }
    check(/Session done/.test(await p.locator('#view').innerText()) && (await p.locator('.sess .clink').count()) === 1, name + ' flashcard session summary missing');
    await p.evaluate(() => document.querySelector('[data-sess="drill"]').click()); await p.waitForTimeout(150); check(/Missed this session.*1 citation\./.test(await p.locator('.deckbar').innerText()), name + ' missed-cards deck not opened');
    // lesson figure as text (job 80)
    await p.goto(base + '#lesson-diagnosis'); await p.waitForTimeout(300);
    check((await p.locator('.ftext li').count()) >= 10 && /Pulp necrosis/.test(await p.locator('.ftext').textContent()), name + ' figure text list missing');
    check(/Pulp diagnoses/.test(await p.locator('#lfdesc').textContent()), name + ' figure description not linked');
    // search (job 76): word-start matching, kind filter, arrow keys, no-result help, recent searches
    await p.goto(base + '#home'); await p.waitForTimeout(300); await p.keyboard.press('/'); await p.waitForTimeout(200);
    await p.fill('#sq', 'resorption'); await p.waitForTimeout(150);
    check(/\d+ results/.test(await p.locator('#scount').innerText()), name + ' search count missing');
    check((await p.locator('.sres mark').count()) > 3, name + ' search matches not highlighted');
    await p.keyboard.press('ArrowDown'); check(await p.evaluate(() => document.activeElement.classList.contains('sres')), name + ' arrow key does not reach results');
    await p.evaluate(() => document.querySelector('[data-d="sk"][data-k="film"]').click()); await p.waitForTimeout(100);
    check(await p.evaluate(() => [...document.querySelectorAll('.sres')].every(b => b.dataset.k === 'film')), name + ' search kind filter not applied');
    await p.fill('#sq', 'ng zebra'); await p.waitForTimeout(150); check((await p.locator('.sempty .chip').count()) === 1, name + ' no-result state lacks one-word suggestion');
    await p.fill('#sq', 'ng 2011'); await p.waitForTimeout(150); { const t = await p.$$eval('.sres', r => r.slice(0, 3).map(x => x.innerText)); check(t.length === 3 && new Set(t.map(x => x.split('·')[0].trim())).size === 3, name + ' search does not tell the three Ng 2011 papers apart by topic'); } /* job 280 */
    await p.fill('#sq', 'kakehashi'); await p.waitForTimeout(150); await p.keyboard.press('Enter'); await p.waitForTimeout(200);
    // job 131: a citation opened from search has focus on its heading and a way back to the same result
    await p.waitForSelector('[data-d="sback"]'); check(await p.evaluate(() => document.activeElement && document.activeElement.id === 'dtitle'), name + ' citation from search: focus not on heading');
    await p.evaluate(() => document.querySelector('[data-d="sback"]').click()); await p.waitForSelector('.sres:focus');
    await p.keyboard.press('Enter'); await p.waitForSelector('[data-d="sback"]');
    await p.keyboard.press('Escape'); await p.keyboard.press('/'); await p.waitForTimeout(200); await p.fill('#sq', ''); await p.waitForTimeout(150);
    check(/kakehashi/i.test(await p.locator('#sres').innerText()), name + ' recent search not kept'); await p.keyboard.press('Escape');
    // progress copy (job 77): save goes through downloads, a bad file is refused
    if (mock) { await p.goto(base + '#progress'); await p.waitForTimeout(400); await p.evaluate(() => document.getElementById('pexp').click()); await p.waitForTimeout(150);
      check((await p.evaluate(() => window.__saved)).some(f => /^abe-rootcamp-progress-/.test(f)), name + ' progress copy not saved');
      await p.setInputFiles('#pimp', { name: 'x.json', mimeType: 'application/json', buffer: Buffer.from('{"a":1}') }); await p.waitForTimeout(200);
      check(/not an ABE Rootcamp progress copy/.test(await p.locator('#toast').innerText()), name + ' bad progress file not refused');
      // job 392: two saved copies combine Rapid fire's missed figures and figures by section
      const pf = (nmiss, nsec, at) => Buffer.from(JSON.stringify({ app: 'abe-rootcamp', v: 1, st: {}, meta: { rapid: { best: 0, last: 0, of: 20, by: {}, at, nmiss, nsec } } }));
      await p.setInputFiles('#pimp', { name: 'a.json', mimeType: 'application/json', buffer: pf(['S09-031'], { 3: [1, 4] }, '2026-01-01') }); await p.waitForTimeout(250);
      await p.setInputFiles('#pimp', { name: 'b.json', mimeType: 'application/json', buffer: pf(['S09-037'], { 5: [2, 3] }, '2026-01-02') }); await p.waitForTimeout(300);
      const pt = await p.locator('#view').innerText();
      check(/2 studies whose figures you missed/.test(pt), name + ' saved copies did not combine missed figures');
      check(/Figures by section[\s\S]*3\. [\s\S]*1 of 4[\s\S]*/.test(pt) && /2 of 3/.test(pt), name + ' saved copies did not combine figures by section'); }
    // case sheets: examiner scoring and the printable answer sheet
    await p.goto(base + '#casesheet/m05/examiner'); await p.waitForTimeout(300);
    check((await p.locator('.sheet details').count()) >= 20, name + ' examiner mode shows too few questions');
    await p.click('[data-csh="1"][data-s="3"]'); await p.click('[data-csh="2"][data-s="1"]');
    check(/2\.0 of 3 over 2 of 10/.test(await p.locator('#view').innerText()), name + ' examiner score tally wrong');
    check(/2\/10/.test(await p.locator('.cshbar').innerText()), name + ' examiner bar does not show the tally');
    await p.reload(); await p.waitForTimeout(400); check(/2\.0 of 3 over 2 of 10/.test(await p.locator('#view').innerText()), name + ' examiner scores not kept after reload');
    // case film (job 75): m11 has none, m07 has one that enlarges on tap
    await p.goto(base + '#casesheet/m11'); await p.waitForTimeout(300);
    check(!(await p.locator('[data-layer=Schematic]').count()), name + ' schematic layer shown for a case without one');
    await p.goto(base + '#casesheet/m07'); await p.waitForTimeout(300);
    // job 129: the printed sheet carries the PA illustration; the schematic film lives in the on-screen viewer as a layer
    check((await p.locator('.printFilm .printPa img').count()) === 1, name + ' printable PA illustration missing on m07');
    check((await p.locator('[data-layer=Schematic]').count()) >= 1, name + ' schematic layer missing on m07');
    await p.goto(base + '#casesheet/m05/examiner'); await p.waitForTimeout(300);
    await p.selectOption('#cshcase', 'm07'); await p.waitForTimeout(200); check(/casesheet\/m07\/examiner$/.test(p.url()), name + ' case switch lost examiner mode');
    if (mock) { await p.goto(base + '#casesheet/m07'); await p.waitForTimeout(300); await p.click('[data-sh="save"]'); await p.waitForTimeout(100); check((await p.evaluate(() => window.__saved)).some(f => /^abe-rootcamp-furcation/.test(f)), name + ' answer sheet not saved: ' + (await p.evaluate(() => window.__saved)).join(',')); }
    if (mock) { await p.goto(base + '#sheets'); await p.waitForTimeout(300); await p.click('[data-sh="save"]'); await p.waitForTimeout(100); check((await p.evaluate(() => window.__saved)).includes('abe-rootcamp-1-radiographic-examination.html'), name + ' printable copy not saved'); }
    // keyboard focus (job 111): next quiz question lands on option 1; a lesson answer lands on its feedback
    await p.goto(base + '#quiz'); await p.waitForTimeout(300); if (!(await p.locator('.opt:not([disabled])').count())) { await p.click('#tstart'); await p.waitForTimeout(200); } await p.focus('.opt:not([disabled]) >> nth=0'); await p.keyboard.press('Enter'); await p.waitForTimeout(150); await p.keyboard.press('Enter'); await p.waitForTimeout(200);
    check(await p.evaluate(() => document.activeElement.matches('.opt')), name + ' focus lost after the next quiz question');
    await p.goto(base + '#lesson-replant'); await p.waitForTimeout(300); await p.focus('[data-lq="0"][data-li="1"]'); await p.keyboard.press('Enter'); await p.waitForTimeout(200);
    check(await p.evaluate(() => document.activeElement.matches('.lqfb')), name + ' lesson answer feedback not focused');
    // follow-ups (job 114): key points on the answer sheet
    await p.goto(base + '#casesheet/m01'); await p.waitForTimeout(300);
    check(/Follow-up: If the periapical film shows no lesion[\s\S]*cancellous bone is often invisible/.test(await p.locator('#view').innerText()), name + ' follow-up key points missing on the answer sheet');
    // printing (job 109): tabs, back links and buttons stay off paper
    await p.goto(base + '#lesson-replant'); await p.waitForTimeout(300); await p.emulateMedia({ media: 'print' });
    check(await p.evaluate(() => ['#subnav', '.backl'].every(q => { const e = document.querySelector(q); return !e || getComputedStyle(e).display === 'none'; })), name + ' print shows tabs or back link');
    await p.emulateMedia({ media: null });
    check(!errs.length, name + ' console errors: ' + errs.join(' | '));
    await ctx.close();
  }
  await browser.close(); server.close();
  console.log(fails.length ? fails.length + ' failure(s)' : 'smoke test passed');
  process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });

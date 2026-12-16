// Standalone asset checks. No browser or additional packages required.
const fs = require('node:fs'), path = require('node:path'), assert = require('node:assert/strict');
const root = path.resolve(__dirname, '../citation-trainer');
const data = name => JSON.parse(fs.readFileSync(path.join(root, name + '.json'), 'utf8'));
const v = data('visuals'), files = new Set();
let bytes = 0;
function check(src, entry) {
  assert.match(src, /^img\/(brand|films|films\/real|cases|lessons)\/[\w-]+\.(webp|svg|png)$/);
  const file = path.join(root, src), size = fs.statSync(file).size;
  assert(size > 0 && size < 180000, src + ' must be under 180 KB');
  assert(!files.has(src), 'Duplicate asset '+src);
  if (src.endsWith('.webp')) {
    const buf=fs.readFileSync(file);
    assert.equal(buf.toString('ascii',0,4),'RIFF',src);
    assert.equal(buf.toString('ascii',8,12),'WEBP',src);
    const codec=buf.toString('ascii',12,16);
    const dims=codec==='VP8X' ? [buf.readUIntLE(24,3)+1,buf.readUIntLE(27,3)+1] :
      codec==='VP8L' ? [(buf.readUInt32LE(21)&16383)+1,((buf.readUInt32LE(21)>>>14)&16383)+1] :
      [buf.readUInt16LE(26)&16383,buf.readUInt16LE(28)&16383];
    assert.deepEqual(dims,[entry.w,entry.h],src);
  }
  bytes+=size;
  files.add(src);
}
// Real radiographs (job 42): de-identified webp under img/films/real/ with no EXIF or XMP metadata.
function checkReal(r) {
  assert(r.src && r.alt && r.w && r.h, 'real film needs src, alt, w and h');
  assert.match(r.src, /^img\/films\/real\/x\d+\.webp$/);
  check(r.src, r);
  const buf = fs.readFileSync(path.join(root, r.src));
  for (const chunk of ['EXIF', 'XMP ', 'ICCP'])
    assert(buf.indexOf(chunk, 12) < 0, r.src + ' carries ' + chunk.trim() + ' metadata; re-add it with course-build/add_real_film.py');
}
function walk(entry) {
  if (typeof entry === 'string') return check(entry);
  if ('src' in entry) {
    assert(entry.alt && entry.w && entry.h, entry.src);
    check(entry.src,entry);
    if ('key' in entry) check(entry.key,entry);
    if ('real' in entry) checkReal(entry.real);
  } else Object.values(entry).forEach(walk);
}
for (const x of data('xray')) assert(v.films[x.id]?.key, x.id);
for (const c of data('exam_cases')) {
  assert(v.cases[c.id]?.pa, c.id);
  if (/CBCT/.test(c.images)) assert(v.cases[c.id].cbct, c.id);
}
for (const l of data('lessons')) assert(v.lessons[l.id], l.id);
for (const [key,value] of Object.entries(v)) if (key !== 'v') walk(value);
assert(bytes <= 20000000, 'Combined visuals exceed 20 MB');
console.log(files.size + ' image files verified, ' + bytes + ' bytes');

// Opt-in browser verification. Start the app locally and pass its URL as the first argument.
async function verify(url) {
  const { chromium } = require('playwright');
  const browser = await chromium.launch();
  try {
    const p = await browser.newPage({viewport:{width:390,height:844},hasTouch:true});
    p.setDefaultTimeout(8000);
    const errors=[], requests=[];
    p.on('pageerror', e=>errors.push(e.message));
    p.on('request', req=>requests.push(req.url()));
    const go = route => p.goto(new URL('#'+route,url).href);
    await go('home');
    await p.waitForSelector('.hero .art');
    assert(!requests.some(path=>/img\/(films|cases)\//.test(path)), 'Home preloads cases or films');
    await go('xray');
    for (const [i,x] of data('xray').entries()) {
      await p.selectOption('#filmPick',String(i));
      const show=p.locator('[data-xr=show]');
      const bottom=await show.evaluate(el=>el.getBoundingClientRect().bottom);
      assert(bottom<=844, x.id+' answer below phone viewport');
      const pa=p.locator('[data-pane=PA] img');
      await pa.evaluate(el=>el.decode());
      assert.equal(await pa.getAttribute('src'),v.films[x.id].src);
      await show.click();
      const key=p.locator('[data-pane=Findings] img');
      await key.evaluate(el=>el.decode());
      assert(await key.isVisible() && !await pa.isVisible(),x.id);
      assert.equal(await key.getAttribute('src'),v.films[x.id].key);
    }
    await p.tap('.xfilm');
    await p.tap('[data-more]');
    await p.tap('[data-invert]');
    assert.equal(await p.getAttribute('[data-invert]','aria-pressed'),'true');
    await p.tap('[data-reset]');
    assert.equal(await p.textContent('.scale'),'100%');
    await p.keyboard.press('Escape');
    await p.waitForSelector('#view .xfilm');
    await p.tap('[data-layer=Schematic]');
    assert(await p.isVisible('.reader svg'));
    await go('lesson-anatomy');
    await p.tap('.lfig');
    // job 125: a wide diagram opens turned sideways on a portrait phone; the button turns it back
    assert.equal(await p.getAttribute('.turnFigure','aria-pressed'),'true');
    await p.tap('.turnFigure');
    assert.equal(await p.getAttribute('.turnFigure','aria-pressed'),'false');
    assert.equal(await p.textContent('.turnFigure'),'Turn sideways');
    await p.tap('[data-close]');
    await p.waitForSelector('#view .lfig');
    await go('casesheet/m14');
    await p.tap('[data-layer=CBCT]');
    await p.locator('[data-pane=CBCT] img').evaluate(el=>el.decode());
    assert.match(await p.textContent('.viewLabel'),/Preoperative/);
    await p.route('**/img/films/x01-key.webp', r=>r.abort());
    await go('xray');
    await p.selectOption('#filmPick','0');
    await p.tap('[data-xr=show]');
    await p.waitForSelector('.assetNotice');
    assert(await p.isVisible('[data-pane=PA] img'));
    await p.route('**/visuals.json', r=>r.abort());
    await p.reload();
    await p.waitForSelector('.reader svg');
    assert.deepEqual(errors,[]);
    console.log('Viewer, all drill pairs, mobile answer placement and fallbacks passed.');
  } finally { await browser.close(); }
}
if(process.argv[2])verify(process.argv[2]).catch(err=>{console.error(err);process.exitCode=1;});

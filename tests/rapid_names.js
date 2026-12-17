// Rapid fire answer matching: author + year earns 2, author alone 1, for every citation.
const fs = require('fs'), path = require('path');
const html = fs.readFileSync(path.join(__dirname, '../citation-trainer/index.html'), 'utf8');
const src = html.slice(html.indexOf('const fold='), html.indexOf('function rfStart'));
const D = JSON.parse(fs.readFileSync(path.join(__dirname, '../citation-trainer/citations.json'), 'utf8'));
const { rfScore } = new Function('S', src + '; return { rfScore };')({ data: D });
const body = [[/American Association of Endodontists/, 'AAE'], [/European Society of Endodontology/, 'ESE']];
let bad = [];
for (const c of D) {
  let who = c.authors.replace(/\(.*?\)/g, ' ').split(/[;,&]| et al| and /)[0].trim();
  for (const [re, a] of body) if (re.test(c.authors)) who = a;
  const sur = who.split(/\s+/).filter(w => /^\p{Lu}/u.test(w))[0] || who;
  const got = [rfScore(c, sur + ' ' + c.year), rfScore(c, sur), rfScore(c, sur.toLowerCase() + ' ' + String(c.year).slice(2))];
  if (got.join() !== '2,1,2') bad.push(c.id + ' ' + c.authors + ' ' + c.year + ' -> ' + got.join());
}
if (bad.length) { console.error('rapid fire matching failed:\n' + bad.join('\n')); process.exit(1); }
console.log('rapid fire matching ok for ' + D.length + ' citations');
// job 259: common slips still score, a different author's name does not
const one = (id, ans) => rfScore(D.find(c => c.id === id), ans);
const cases = [['S09-004', 'DeChevigny 2008', 2], ['S10-009', 'Rudd 1972', 2], ['S07-020', 'Siquiera', 1], ['S10-001', 'orstavick 96', 2], ['S06-035', 'Seltzer 2010', 0], ['S06-020', 'Chek 1978', 0]];
const slips = cases.filter(([id, a, want]) => one(id, a) !== want).map(([id, a, want]) => id + ' "' + a + '" -> ' + one(id, a) + ', want ' + want);
if (slips.length) { console.error('rapid fire slips failed:\n' + slips.join('\n')); process.exit(1); }
console.log('rapid fire spelling slips ok');

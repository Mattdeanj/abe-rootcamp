// Search ranking: typical queries and the citation each should put first (or in the top 3).
// Runs the app's own citeRank() from index.html over citations.json.
const fs = require('fs'), path = require('path');
const html = fs.readFileSync(path.join(__dirname, '../citation-trainer/index.html'), 'utf8');
const line = a => { const i = html.indexOf(a); if (i < 0) throw new Error('missing ' + a); return html.slice(i, html.indexOf('\n', i)); };
const src = line('const fold=') + '\n' + line('function wpos(') + '\n' + html.slice(html.indexOf('const SALIAS='), html.indexOf('function searchHits('));
const { citeRank, sRank, fold, sWords } = new Function(src + ';return {citeRank,sRank,fold,sWords};')();
const J = f => JSON.parse(fs.readFileSync(path.join(__dirname, '../citation-trainer/' + f), 'utf8'));
const D = J('citations.json');
const X = J('xray.json');
const A = { lesson: J('lessons.json').sort((a, b) => a.section - b.section), /* the app sorts lessons by section */ mock: J('exam_cases.json'), drill: J('cases.json'), film: Array.isArray(X) ? X : X.items };
// other kinds: [query, kind, id of the first result (lessons and mocks by id, drills and films by title start)]
const other = [
  ['avulsion', 'lesson', 'trauma'], ['avulsion', 'mock', 'm15'], ['knocked out', 'mock', 'm03'], ['avulsion', 'drill', 'Avulsed incisor'],
  ['cracked', 'lesson', 'endoperio'], ['cracked', 'mock', 'm11'], ['cracked', 'drill', 'Cracked molar needing'],
  ['resorption', 'lesson', 'resorption'], ['CBCT', 'lesson', 'cbct'], ['CBCT', 'drill', 'Is a CBCT worth'],
  ['pulpotomy', 'lesson', 'vpt'], ['regenerative', 'lesson', 'regen'], ['sinus', 'film', 'Sinus floor'],
  ['retreatment', 'lesson', 'retreat'], ['flare-up', 'drill', 'Will it flare up'], ['#30', 'mock', 'm37'],
  ['pain', 'lesson', 'pain'], ['success rate', 'lesson', 'outcomes'], ['coronal leakage', 'lesson', 'restorability'], ['ferrule', 'lesson', 'restorability'], ['NaOCl', 'lesson', 'irrigation'], // job 325
];
const first = {
  'Kakehashi': 'S05-001', 'Ng 2011': 'S09-001', 'Sjogren': 'S06-014', 'Sjögren 1997': 'S09-026', 'Cvek': 'S06-020',
  'Andreasen 2002': 'S07-022', 'Siqueira': 'S07-020', 'Kulild': 'S07-005', 'Seltzer': 'S02-004', 'Bender': 'S01-001',
  'Aquilino': 'S06-017', 'Salehrabi': 'S09-010', 'de Chevigny': 'S09-004', 'Tewari': 'S06-047', 'Strindberg': 'S10-002',
  'Heithersay': 'S04-012', 'Patel 2026': 'S09-027', 'Torabinejad 1994': 'S06-030', 'Allen 1989': 'S09-023', 'Fouad 1996': 'S07-017',
  'avulsion': 'S06-032', 'knocked out': 'S06-032', 'MRONJ': 'S03-007', 'flare-up': 'S08-001', 'Hargreaves': 'S07-013',
  'paresthesia': 'S07-012', 'coronal leakage': 'S06-016', 'one visit': 'S06-046', 'ferrule': 'S06-018', 'intrusion': 'S09-017', // job 325
  '0.86': 'S01-011', '1.5mm': 'S06-018', '1.5 mm': 'S06-018', '82%': 'S09-005', // job 370: figures
};
const top3 = {
  'Ng 2011 retreatment': 'S09-002', 'CBCT': 'S01-007', 'cone beam': 'S01-007', 'antibiotics': 'S07-017', 'ECR': 'S04-013',
  'vertical root fracture': 'S02-016', 'regenerative': 'S06-044', 'apicoectomy': 'S06-035', 'Setzer': 'S06-035', 'Nair': 'S04-002', '47%': 'S09-023', '94 %': 'S06-035',
};
const bad = [];
const run = q => citeRank(D, sWords(q)).map(c => c.id);
for (const [q, id] of Object.entries(first)) { const r = run(q); if (r[0] !== id) bad.push(`"${q}" first ${r[0] || 'nothing'}, want ${id}`); }
for (const [q, id] of Object.entries(top3)) { const r = run(q); if (!r.slice(0, 3).includes(id)) bad.push(`"${q}" top 3 ${r.slice(0, 3).join(',') || 'nothing'}, want ${id}`); }
for (const [q, k, want] of other) {
  const r = sRank(A[k], fold(q).split(/\s+/).filter(Boolean), k), x = r[0] && r[0].x;
  const ok = x && (x.id === want || (x.title || '').startsWith(want));
  if (!ok) bad.push(`"${q}" ${k} first ${x ? (x.id || x.title) : 'nothing'}, want ${want}`);
}
const ids = new Set(D.map(c => c.id));
for (const id of [...Object.values(first), ...Object.values(top3)]) if (!ids.has(id)) bad.push('unknown id ' + id);
if (bad.length) { console.error('search ranking failed:\n' + bad.join('\n')); process.exit(1); }
console.log('search ranking ok for ' + (Object.keys(first).length + Object.keys(top3).length + other.length) + ' queries');

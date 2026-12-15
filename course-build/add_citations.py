#!/usr/bin/env python3
"""ABE Rootcamp: look up or add citations in the literature map.

  python3 add_citations.py check "Sjogren" 1997 [doi-or-title-words]
      -> prints map rows whose authors/reference/topic match (accent- and case-insensitive)
  python3 add_citations.py add new_rows.json
      -> new_rows.json: list of {section, topic, authors, year, finding, cite_when, reference, verification_url}
         assigns the next free id per section, writes the map JSON + CSV and citation-trainer/citations.json,
         prints the new ids.
"""
import json, csv, os, sys, unicodedata, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'literature-map', 'abe_literature_map.json')
T = os.path.join(ROOT, 'citation-trainer', 'citations.json')
def fold(s): return re.sub(r'[^a-z0-9 ]', ' ', unicodedata.normalize('NFKD', str(s)).encode('ascii', 'ignore').decode().lower())
d = json.load(open(P))
if sys.argv[1] == 'check':
    terms = [fold(t).strip() for t in sys.argv[2:] if t.strip()]
    hits = []
    for x in d['citations']:
        hay = fold(' '.join(str(x.get(k, '')) for k in ('authors', 'year', 'reference', 'topic', 'verification_url')))
        score = sum(t in hay for t in terms)
        if score >= max(1, len(terms) - 1):
            hits.append((score, x))
    for score, x in sorted(hits, key=lambda h: -h[0])[:15]:
        print(score, x['id'], x['authors'], x['year'], '|', x['topic'], '|', x['reference'][:120])
    sys.exit()
NM = d['exam_sections']
new = json.load(open(sys.argv[2]))
out = []
for r in new:
    s = int(r['section']); pre = 'S%02d-' % s
    n = max([int(x['id'][4:]) for x in d['citations'] if x['id'].startswith(pre)] + [0]) + 1
    i = pre + '%03d' % n
    d['citations'].append(dict(id=i, section=s, topic=r['topic'], authors=r['authors'], year=str(r['year']),
        finding=r['finding'], cite_when=r['cite_when'], source='LIT', reference=r['reference'], verification='web',
        verification_url=r.get('verification_url', ''), section_name=NM[str(s)],
        source_label='Added from published literature', verification_label='Title/authors confirmed by web search'))
    out.append(i)
d['citations'].sort(key=lambda x: (x['section'], x['id']))
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
cols = 'id,section,section_name,topic,authors,year,finding,cite_when,source_label,reference,verification_label,verification_url'.split(',')
with open(P.replace('.json', '.csv'), 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(cols)
    for x in d['citations']: w.writerow([x.get(k, '') for k in cols])
keys = 'id section topic authors year finding cite_when reference verification verification_url'.split()
json.dump([{k: x[k] for k in keys} for x in d['citations']], open(T, 'w'), ensure_ascii=False)
print('added', out, 'total', len(d['citations']))

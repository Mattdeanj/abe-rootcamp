# Quality audit for the mock case bank (job 61). Read-only: prints questions worth a human look.
#   python3 course-build/audit_cases.py
# Lists: follow-ups repeated across cases, very short model answers, and cites whose map entry
# shares no content words with the question and its key points (possible mismatches).
import json, os, re, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = {r['id']: r for r in json.load(open(os.path.join(ROOT, 'literature-map', 'abe_literature_map.json')))['citations']}
cs = json.load(open(os.path.join(ROOT, 'mock-exam', 'cases.json'))); cs = cs if isinstance(cs, list) else cs['cases']
STOP = set('the a an of and or in to for with is are be by on at as it its this that from was were not no than more less about into when who which what your you how why do does would'.split())
W = lambda t: {w for w in re.findall(r'[a-z]{4,}', t.lower()) if w not in STOP}
GENERIC = {'S03-017', 'S04-001', 'S10-003', 'S10-004'}
fu = collections.defaultdict(list); short = []; weak = []
for K in cs:
    for s in K['sections']:
        fu[s['followup'].strip().lower()].append(K['id'])
        for q in s['questions']:
            k = ' / '.join(q['key'])
            if len(k.split()) <= 5: short.append((K['id'], s['n'], q['q'], k))
            t = W(q['q'] + ' ' + k)
            for c in q['cites']:
                r = M[c]
                if c not in GENERIC and not t & W(r['topic'] + ' ' + r['finding'] + ' ' + r['cite_when']):
                    weak.append((K['id'], s['n'], q['q'][:60], c, r['topic'][:40]))
print('Repeated follow-ups:'); [print(' ', ids, t) for t, ids in fu.items() if len(ids) > 1]
print('Very short model answers:'); [print(' ', *x) for x in short]
print('Cites with no word overlap (check by hand):', len(weak)); [print(' ', *x) for x in weak]

# Job 156: a percentage in a model answer must appear in one of its cited findings (patient values like HbA1c excepted).
PCT = re.compile(r'(\d+(?:\.\d+)?)\s*%')
unbacked = []
for K in cs:
    for s in K['sections']:
        items = [(q['key'], q['cites']) for q in s['questions']] + ([(s['fkey'], s.get('fcites', []))] if s.get('fkey') else [])
        for keys, cites in items:
            src = ' '.join(M[c]['finding'] + ' ' + M[c]['cite_when'] for c in cites if c in M)
            for k in keys:
                if re.search(r'HbA1c|mepivacaine|lidocaine|articaine|chlorhexidine|hypochlorite|EDTA', k, re.I): continue
                for m in PCT.finditer(k):
                    if m.group(1) not in src and str(round(float(m.group(1)))) not in src: unbacked.append((K['id'], s['n'], k[:90]))
print('Percentages not found in the cited findings (check by hand):', len(unbacked)); [print(' ', *x) for x in unbacked]

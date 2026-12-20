#!/usr/bin/env python3
"""ABE Rootcamp: check that the course data is consistent. Run from anywhere: python3 course-build/validate.py

Checks the literature map, the app's data files and the links between them (every citation id used in a
lesson, case drill, mock case or film must exist in the map). Exits 1 and lists the problems if any are found.
"""
import json, os, re, sys
import xml.dom.minidom
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, 'citation-trainer')
load = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding='utf-8'))
errs = []
def err(m): errs.append(m)

m = load('literature-map', 'abe_literature_map.json')['citations']
cit = load('citation-trainer', 'citations.json')
ids = [c['id'] for c in cit]
if len(set(ids)) != len(ids): err('citations.json: duplicate ids')
KEYS = 'id section topic authors year finding cite_when reference verification verification_url'.split()
if [{k: x[k] for k in KEYS} for x in m] != cit: err('citations.json is out of sync with the literature map: rerun add_citations.py or regenerate it')
for c in cit:
    if not re.fullmatch(r'S\d\d-\d\d\d', c['id']) or int(c['id'][1:3]) != c['section']: err(f"{c['id']}: id does not match section {c['section']}")
    if not 1 <= c['section'] <= 10: err(f"{c['id']}: section out of range")
    for k in ('topic', 'authors', 'year', 'finding', 'cite_when', 'reference'):
        if not str(c.get(k, '')).strip(): err(f"{c['id']}: empty {k}")
    if c['verification'] not in ('web', 'blicher', 'blicher_text', 'memory'): err(f"{c['id']}: unknown verification {c['verification']}")
    if c['verification'] == 'web' and c['verification_url'] and not c['verification_url'].startswith('https://'): err(f"{c['id']}: verification_url is not https")
known = set(ids)
def cites(where, lst):
    for i in lst:
        if i not in known: err(f'{where}: unknown citation {i}')
def svg(where, s):
    try: xml.dom.minidom.parseString(s)
    except Exception as e: err(f'{where}: svg does not parse ({e})')
def unique(name, items):
    seen = [x['id'] for x in items]
    if len(set(seen)) != len(seen): err(f'{name}: duplicate ids')

lessons = load('citation-trainer', 'lessons.json'); unique('lessons.json', lessons)
for l in lessons:
    w = 'lesson ' + l['id']
    if not re.fullmatch(r'[a-z0-9]+', l['id']) or l['id'] == 'xray': err(f'{w}: id must be lowercase letters and digits (it is used in the page address)')
    for k in ('title', 'lead', 'svg', 'caption', 'points', 'cites'):
        if not l.get(k): err(f'{w}: missing {k}')
    if not 1 <= l['section'] <= 10: err(f'{w}: section out of range')
    if len(l['cites']) < 3: err(f'{w}: needs at least 3 citations for "Check yourself"')
    if len(set(l['cites'])) != len(l['cites']): err(f'{w}: repeated citation')
    cites(w, l['cites']); svg(w, l['svg'])
    t = l.get('table')
    if t and any(len(r) != len(t['head']) for r in t['rows']): err(f'{w}: table row width differs from its head')
    # job 352: a study named with its year in the lesson text must be in the lesson's cites (unless a same-name, same-year study is)
    _txt = ' '.join(l['points'] + [l['lead']] + ([' '.join(r) for r in t['rows']] if t else []))
    _nm = lambda c: re.split(r'[ ,&(]', c['authors'])[0]
    _have = {(_nm(c), str(c['year'])) for c in cit if c['id'] in l['cites']}
    for c in cit:
        if c['id'] in l['cites'] or (_nm(c), str(c['year'])) in _have: continue
        if re.search(r'(?<![\w-])' + re.escape(_nm(c)) + r'\b[^();.0-9]{0,40}?\b' + str(c['year']) + r'(?!\d)', _txt):
            err(f"{w}: names {_nm(c)} {c['year']} ({c['id']}) but does not cite it")

drills = load('citation-trainer', 'cases.json'); unique('cases.json', drills)
for k in drills:
    if not k['ans']: err(f"drill {k['id']}: no answers")
    cites('drill ' + k['id'], k['ans'])
    cites('drill ' + k['id'] + ' alt', k.get('alt', []))
    if set(k.get('alt', [])) & set(k['ans']): err(f"drill {k['id']}: a citation is both an answer and an also-fits")
    # job 351: a number with a unit in the explanation must come from a study it cites
    _src = ' '.join(str(c.get(f, '')) for c in cit if c['id'] in set(k['ans']) | set(k.get('alt', [])) for f in ('finding', 'topic', 'cite_when'))
    _srcn = set(re.findall(r'\d+(?:\.\d+)?', _src))
    for _n in re.findall(r'(\d+(?:\.\d+)?)\s?(?:%|mm\b|years?\b|months?\b|weeks?\b|days?\b|minutes?\b|mg\b|times\b|hours?\b)', k['why']):
        if _n not in _srcn: err(f"drill {k['id']}: 'why' quotes {_n} with a unit, but none of its cited findings has it")

films = load('citation-trainer', 'xray.json'); unique('xray.json', films)
for x in films:
    cites('film ' + x['id'], x['cites']); svg('film ' + x['id'], x['svg'])
    if not x['ans']: err(f"film {x['id']}: no answer points")

mock = load('citation-trainer', 'exam_cases.json'); unique('exam_cases.json', mock)
if mock != load('mock-exam', 'cases.json'): err('citation-trainer/exam_cases.json differs from mock-exam/cases.json: copy it across after build_bank.py')
if load('citation-trainer', 'rubric.json') != load('mock-exam', 'rubric.json'): err('citation-trainer/rubric.json differs from mock-exam/rubric.json')
cf = load('citation-trainer', 'case_films.json')
for cid, f in cf.items():
    if cid not in {K['id'] for K in mock}: err(f'case_films.json: {cid} is not a mock case')
    svg('case film ' + cid, f['svg'])
    if not f.get('label'): err(f'case film {cid}: no label')
nq = 0
for K in mock:
    w = 'mock ' + K['id']
    for k in ('title', 'teeth', 'patient', 'cc', 'history', 'exam', 'tests', 'images'):
        if not K.get(k): err(f'{w}: missing {k}')
    if [s['n'] for s in K['sections']] != list(range(1, 11)): err(f'{w}: must have sections 1 to 10 in order')
    for s in K['sections']:
        if not 2 <= len(s['questions']) <= 3: err(f"{w} section {s['n']}: {len(s['questions'])} questions (expected 2 or 3)")
        if not s.get('followup'): err(f"{w} section {s['n']}: no follow-up")
        if 'fkey' in s:  # job 114
            if not 2 <= len(s['fkey']) <= 4: err(f"{w} section {s['n']}: follow-up needs 2 to 4 key points")
            cites(f"{w} section {s['n']} follow-up", s.get('fcites', []))
        for q in s['questions']:
            nq += 1
            if not q['key']: err(f"{w} section {s['n']}: question without key points: {q['q'][:50]}")
            cites(f"{w} section {s['n']}", q['cites'])

used = set(i for l in lessons for i in l['cites']) | set(i for k in drills for i in k['ans']) | set(i for x in films for i in x['cites']) | set(i for K in mock for s in K['sections'] for q in s['questions'] for i in q['cites'])
print(f'{len(cit)} citations ({len(known - used)} not used outside the cards), {len(lessons)} lessons, {len(drills)} case drills, {len(films)} films, {len(mock)} mock cases ({nq} scored questions)')
pics = load('citation-trainer', 'pics.json')
for i in pics:
    if i not in ids: err(f'pics.json: unknown citation {i}')
    v = pics[i]
    if isinstance(v, dict):  # job 190: SVG memory picture {t, alt, f:'mn'}
        if not (v.get('t') and v.get('alt')): err(f'pics.json: {i} needs t and alt')
        if not os.path.exists(os.path.join(A, 'img', 'mn', i + '.svg')): err(f'pics.json: missing image img/mn/{i}.svg')
        else:
            import xml.dom.minidom
            try: xml.dom.minidom.parse(os.path.join(A, 'img', 'mn', i + '.svg'))
            except Exception as e: err(f'img/mn/{i}.svg is not valid XML: {e}')
    elif not os.path.exists(os.path.join(A, 'img', i + '.webp')): err(f'pics.json: missing image img/{i}.webp')
import html as _h  # job 201: numbers in a memory picture or its hook must come from the citation (small counts and rounding allowed)
_num = lambda x: set(re.findall(r'\d+(?:\.\d+)?', x))
_C = {c['id']: c for c in cit}
_ROUND = {'S06-053': {'75', '80', '85', '87'}, 'S09-034': {'97'}, 'S09-015': {'5'}, 'S05-007': {'5'}, 'S06-001': {'5'}, 'S06-017': {'6'}, 'S08-007': {'7'}, 'S07-014': {'5'}}
for i, v in pics.items():
    if not isinstance(v, dict) or i not in _C: continue
    c = _C[i]; ok = _num(' '.join(str(c.get(k, '')) for k in ('finding', 'cite_when', 'topic', 'authors', 'year', 'reference'))) | {'0', '1', '2', '3', '4', '10'} | _ROUND.get(i, set())
    f = os.path.join(A, 'img', 'mn', i + '.svg')
    txt = ' '.join(_h.unescape(x) for x in re.findall(r'<text[^>]*>([^<]*)</text>', open(f, encoding='utf-8').read())) if os.path.exists(f) else ''
    for where, x in (('hook', v.get('t', '')), ('picture', txt)):
        extra = sorted(_num(x) - ok)
        if extra: err(f'pics.json {i}: {where} has numbers not in the finding: {extra}')
for i in sorted(set(ids) - set(pics)): err(f'{i} has no memory picture (job 200: every citation needs one; see course-build/mnemo)')
html = open(os.path.join(A, 'index.html'), encoding='utf-8').read()
for const in ('TWINS', 'PQ_HOLD'):  # citation ids written into the app code (jobs 88, 91)
    m = re.search(r'const ' + const + r'=(\[.*?\]);', html)
    if not m: err(f'index.html: {const} not found'); continue
    for i in re.findall(r"'(S\d\d-\d{3})'", m.group(1)):
        if i not in ids: err(f'index.html {const}: unknown citation {i}')
if '--unused' in sys.argv:
    for c in cit:
        if c['id'] not in used: print('  unused:', c['id'], c['authors'], c['year'], '|', c['topic'])
if errs:
    print(f'{len(errs)} problem(s):'); [print(' -', e) for e in errs]; sys.exit(1)
print('All checks passed.')

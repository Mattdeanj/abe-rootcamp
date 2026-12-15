# Audit helper for the case drills (jobs 82, 134): rebuilds each drill's options exactly as the app does (caseOpts in
# index.html) and flags distractors whose topic or "cite when" overlaps the drill's stem and explanation, so a
# person can check that every option marked "Not for this case" really does not fit.
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, 'citation-trainer', 'citations.json')))
D = json.load(open(os.path.join(ROOT, 'citation-trainer', 'cases.json')))
by = {c['id']: c for c in C}
STOP = set('the a an and or of to in on for with is are was were be by at as from that this it its not no after before into than more less only when what which who how your you his her their about over under can may has have had does did do'.split())
def words(t): return {w for w in re.findall(r'[a-z][a-z0-9-]{2,}', t.lower()) if w not in STOP}
HTML = open(os.path.join(ROOT, 'citation-trainer', 'index.html'), encoding='utf-8').read()
TW = json.loads(re.search(r"const TWINS=(\[\[.*?\]\]);", HTML).group(1).replace("'", '"'))
QSTOP = set(re.search(r"const QSTOP=new Set\('([^']*)'", HTML).group(1).split(' '))
def qw(t): return {w for w in re.findall(r'[a-z][a-z-]{3,}', (t or '').lower()) if w not in QSTOP}
def jac(a, b):
    if not a or not b: return 0
    n = len(a & b); return n / (len(a) + len(b) - n)
def twin(i):
    for g in TW:
        if i in g: return [x for x in g if x != i]
    return []
def opts(K, with_close=False):
    # mirrors caseOpts in index.html (job 134): same seed, same order of rnd() calls, same ranking
    ans = [by[i] for i in K['ans'] if i in by]; secs = {c['section'] for c in ans}
    seed = 7
    for ch in K['id']: seed = (seed * 31 + ord(ch)) % 2147483647
    seed = seed or 1
    def rnd():
        nonlocal seed; seed = seed * 16807 % 2147483647; return seed / 2147483647
    alt = set(K.get('alt', [])) | {t for i in K['ans'] for t in twin(i)}
    near = [c for c in C if c['section'] in secs and c['id'] not in K['ans'] and c['id'] not in alt]
    far = [c for c in C if c['section'] not in secs and c['id'] not in alt]
    at = set().union(*[qw(c['topic']) for c in ans]); ctx = qw(K['title'] + ' ' + K['stem'])
    sc = [(2 * jac(qw(c['topic']), at) + jac(qw(c['topic'] + ' ' + c['cite_when']), ctx) + rnd() * 0.3, c) for c in near]
    sc = [c for _, c in sorted(sc, key=lambda p: -p[0])]
    dup = lambda o, c: any(x['authors'] + str(x['year']) == c['authors'] + str(c['year']) for x in o)
    shuf = lambda a: [x for _, x in sorted(((rnd(), x) for x in a), key=lambda p: p[0])]
    o = list(ans); close = []
    for c in sc:
        if len(close) >= 3: break
        if not dup(o, c): o.append(c); close.append(c['id'])
    for c in shuf(sc) + shuf(far):
        if len(o) >= 8: break
        if not dup(o, c): o.append(c)
    o = shuf(o)
    return (o, close) if with_close else o
if __name__ == '__main__':
    th = float(sys.argv[1]) if len(sys.argv) > 1 else 0.12
    for K in D:
        ctx = words(K['stem'] + ' ' + K['why'] + ' ' + K['title'])
        for c in opts(K):
            if c['id'] in K['ans']: continue
            w = words(c['topic'] + ' ' + c['cite_when']); sc = len(w & ctx) / max(1, len(w))
            if sc >= th: print(f"{K['id']} {K['title'][:40]:40} | {c['id']} {c['authors'][:22]} {c['year']} | {c['topic'][:50]} | {sc:.2f} | {' '.join(sorted(w & ctx))}")

M = by
# Job 176: a percentage, fold or 'N times' figure in a drill's 'why' must appear in a finding it can lean on
# (its answer and alt citations, or any citation the text names). Irrigant strengths are skipped.
NUM = re.compile(r'(\d+(?:\.\d+)?)\s*(?:%|-fold| times)')
unbacked = []
for K in D:
    ids = list(K['ans']) + list(K.get('alt', []))
    src = ' '.join(M[c]['finding'] + ' ' + M[c]['cite_when'] for c in ids if c in M)
    allsrc = ' '.join(c['finding'] for c in M.values())
    for m in NUM.finditer(K['why']):
        ctx = K['why'][max(0, m.start() - 40):m.end()]
        if re.search(r'hypochlorite|NaOCl|EDTA|chlorhexidine|CHX', ctx, re.I): continue
        n = m.group(1)
        if n not in src: unbacked.append((K['id'], n, 'elsewhere in map' if n in allsrc else 'NOT IN MAP', ctx.strip()))
print('Drill numbers not in their cited findings (check by hand):', len(unbacked)); [print(' ', *x) for x in unbacked]

# Job 177: the same check for the films (question and answer lines against the film's cites).
X = json.load(open(os.path.join(ROOT, 'citation-trainer', 'xray.json')))
XI = X['items'] if isinstance(X, dict) else X
fu = []
for x in XI:
    src = ' '.join(M[c]['finding'] + ' ' + M[c]['cite_when'] for c in x.get('cites', []) if c in M)
    t = x['q'] + ' ' + ' '.join(x['ans'])
    for m in NUM.finditer(t):
        if m.group(1) not in src: fu.append((x['id'], m.group(1), t[max(0, m.start() - 50):m.end()]))
print('Film numbers not in their cited findings (check by hand):', len(fu)); [print(' ', *x) for x in fu]

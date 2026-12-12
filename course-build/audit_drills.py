# Audit helper for the case drills (job 82): rebuilds each drill's options exactly as the app does (caseOpts in
# index.html) and flags distractors whose topic or "cite when" overlaps the drill's stem and explanation, so a
# person can check that every option marked "Not for this case" really does not fit.
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, 'citation-trainer', 'citations.json')))
D = json.load(open(os.path.join(ROOT, 'citation-trainer', 'cases.json')))
by = {c['id']: c for c in C}
STOP = set('the a an and or of to in on for with is are was were be by at as from that this it its not no after before into than more less only when what which who how your you his her their about over under can may has have had does did do'.split())
def words(t): return {w for w in re.findall(r'[a-z][a-z0-9-]{2,}', t.lower()) if w not in STOP}
def opts(K):
    ans = [by[i] for i in K['ans'] if i in by]; secs = {c['section'] for c in ans}
    seed = 7
    for ch in K['id']: seed = (seed * 31 + ord(ch)) % 2147483647
    seed = seed or 1
    def rnd():
        nonlocal seed; seed = seed * 16807 % 2147483647; return seed / 2147483647
    alt = set(K.get('alt', [])); skip = set(K.get('not', []))
    near = [c for c in C if c['section'] in secs and c['id'] not in K['ans'] and c['id'] not in alt and c['id'] not in skip]
    far = [c for c in C if c['section'] not in secs and c['id'] not in alt and c['id'] not in skip]
    shuf = lambda a: [x for _, x in sorted(((rnd(), x) for x in a), key=lambda p: p[0])]
    o = list(ans)
    for c in shuf(near) + shuf(far):
        if len(o) >= 8: break
        if not any(x['authors'] + str(x['year']) == c['authors'] + str(c['year']) for x in o): o.append(c)
    return o
if __name__ == '__main__':
    th = float(sys.argv[1]) if len(sys.argv) > 1 else 0.12
    for K in D:
        ctx = words(K['stem'] + ' ' + K['why'] + ' ' + K['title'])
        for c in opts(K):
            if c['id'] in K['ans']: continue
            w = words(c['topic'] + ' ' + c['cite_when']); sc = len(w & ctx) / max(1, len(w))
            if sc >= th: print(f"{K['id']} {K['title'][:40]:40} | {c['id']} {c['authors'][:22]} {c['year']} | {c['topic'][:50]} | {sc:.2f} | {' '.join(sorted(w & ctx))}")

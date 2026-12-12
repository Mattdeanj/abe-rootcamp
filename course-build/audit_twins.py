"""Find pairs of citations whose findings say nearly the same thing (job 91).
Asked 'which study showed this finding?', either one would be a fair answer, so the app must
never offer one as the wrong option for the other. Prints pairs above the threshold with the
lessons that cite both. Usage: python3 course-build/audit_twins.py [threshold]"""
import json, os, re, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
STOP = set('with that this from were have more than after when which their there into also only about over less after before being both other between these those would could should without within study studies teeth tooth patients cases rate rates found showed'.split())
words = lambda t: {w for w in re.findall(r'[a-z][a-z-]{3,}', (t or '').lower()) if w not in STOP}
def jac(a, b):
    return len(a & b) / len(a | b) if a and b else 0
cs = json.load(open(os.path.join(R, 'citation-trainer', 'citations.json')))
cs = cs if isinstance(cs, list) else cs.get('citations', cs)
ls = json.load(open(os.path.join(R, 'citation-trainer', 'lessons.json')))
th = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
W = {c['id']: words(c['finding']) for c in cs}
out = []
for i, a in enumerate(cs):
    for b in cs[i + 1:]:
        j = jac(W[a['id']], W[b['id']])
        if j >= th:
            both = [l['id'] for l in ls if a['id'] in l['cites'] and b['id'] in l['cites']]
            out.append((j, a, b, both))
for j, a, b, both in sorted(out, key=lambda x: -x[0]):
    print(f"{j:.2f} {a['id']} {a['authors'][:28]} {a['year']} | {b['id']} {b['authors'][:28]} {b['year']} | lessons: {','.join(both) or '-'}")
    print('     ', a['finding'][:110]); print('     ', b['finding'][:110])

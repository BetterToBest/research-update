"""cmp.py NB RR: for each folder and bound point rerun alone (seeds 1-50, no fix), compare its ESP lines with the Kaggle lines at the mapped call (piece 95-125: call = 2*(p-95+1)), seeds 1-50."""
import json, glob, os, sys, collections
NB, RR = sys.argv[1], sys.argv[2]
kag = collections.defaultdict(set)
for f in glob.glob(NB + '/*/result/r2-f-*.esp.jsonl'):
    t = os.path.basename(f).split('.')[0][len('r2-'):]
    for l in open(f):
        x = json.loads(l)
        if x['seed'] <= 50: kag[t].add((x['call'], x['row'], x['seed'], x['yr'], repr(x['pool'])))
tot = collections.Counter(); bad = []
for t in sorted(kag) if len(sys.argv) < 4 else sys.argv[3:]:
    for p in range(116, 126):
        o = f'{RR}/{t}.p{p}'
        if not os.path.exists(o + '.log') or not os.path.exists(o + '.json'): print(t, p, 'missing'); continue
        tr = [json.loads(l) for l in open(o + '.trace.jsonl')]; assert len(tr) == 2 and tr[0]['outer'] and not tr[1]['outer'], (t, p, tr)
        mine = set()
        if os.path.exists(o + '.esp.jsonl'):
            for l in open(o + '.esp.jsonl'):
                x = json.loads(l); assert x['call'] == 2; mine.add((2*(p - 95 + 1), x['row'], x['seed'], x['yr'], repr(x['pool'])))
        theirs = set(k for k in kag[t] if k[0] == 2*(p - 95 + 1))
        ok = mine == theirs; tot['cells'] += 1; tot['lines'] += len(mine); tot['equal'] += ok
        if not ok: bad.append((t, p, len(mine), len(theirs), len(mine - theirs), len(theirs - mine)))
        print(t, p, 'seeds', len(set(k[2] for k in mine)), 'lines', len(mine), 'equal' if ok else 'DIFFER')
# every Kaggle line on seeds 1-50 accounted for by some bound point?
allm = set()
for t in kag:
    for p in range(116, 126):
        f = f'{RR}/{t}.p{p}.esp.jsonl'
        if os.path.exists(f):
            for l in open(f): x = json.loads(l); allm.add((t, 2*(p - 95 + 1), x['row'], x['seed'], x['yr'], repr(x['pool'])))
left = sum(1 for t in kag for k in kag[t] if (t,) + k not in allm)
print(dict(tot), 'kaggle lines on seeds 1-50:', sum(len(v) for v in kag.values()), 'not from a bound point:', left, 'bad', bad)

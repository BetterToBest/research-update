"""map.py OUTPREFIX "P1 P2 ..." KIND: map S103 log lines (KIND: borrow, cmp or esp) to the job's design entries with the call trace of each piece.
Each design entry is one outer tbStudy call (study-level spending rule) and its inner call; calls before the design loop (a release start's checks) are the offset."""
import json, sys, os, collections
O, Q, kind = sys.argv[1], sys.argv[2].split(), sys.argv[3]; NE = int(sys.argv[4]) if len(sys.argv) > 4 else 1  # environments looped inside one process (the screen's --env=both: 2)
out = collections.OrderedDict(); n_lines = 0; design = {}
for q in Q:
    a = int(q.split('-')[0]); d = json.load(open(f'{O}.{q}.json')); des = d['_meta']['design']
    for i, x in enumerate(des): design[a + i] = x
    tr = [json.loads(l) for l in open(f'{O}.{q}.trace.jsonl')]; nd = len(des); off = len(tr) - 2*nd*NE
    assert off >= 0 and all(tr[off + 2*i]['outer'] and not tr[off + 2*i + 1]['outer'] for i in range(nd*NE)), (q, off)
    f = f'{O}.{q}.{kind}.jsonl'
    for l in (open(f) if os.path.exists(f) else []):
        x = json.loads(l); n_lines += 1; j = x['call'] - off
        assert j >= 2 and j % 2 == 0, (q, x['call'], off); jj = j//2 - 1; p = (jj // nd, a + jj % nd) if NE > 1 else a + jj
        out.setdefault(p, []).append(x)
print(json.dumps({'lines': n_lines, 'entries': len(design), 'reached': len(out)}))
for p, L in out.items():
    x = design[p[1] if NE > 1 else p]; name = x.get('id') or x.get('name'); rows = x.get('rows')
    extra = '' if kind != 'cmp' else ' equal %d of %d, max rel %g' % (sum(1 for y in L if y['equal']), len(L), max(y['maxRel'] for y in L))
    print(p, name, sorted(set(y['row'] for y in L)) if rows is None else [rows[r] for r in sorted(set(y['row'] for y in L))], len(L), extra)

"""reach_map.py OUTDIR TAG: map each process's store log to (point, row) using the rerun's _meta.design; print the reached points."""
import json, sys, glob, os, collections
O, t = sys.argv[1], sys.argv[2]
pieces = ['0-26', '27-53', '54-80', '81-106']; reached = collections.OrderedDict(); esp = 0; design = {}
for q in pieces:
    a = int(q.split('-')[0]); d = json.load(open(f'{O}/{t}.{q}.json'))
    for i, pt in enumerate(d['_meta']['design']): design[a + i] = pt
    f = f'{O}/{t}.{q}.borrow.jsonl'
    for line in (open(f) if os.path.exists(f) else []):
        x = json.loads(line); assert x['call'] % 2 == 0; p = a + x['call']//2 - 1; reached.setdefault(p, set()).add(x['row'])  # tbStudy calls itself once when o0.sc is set (r2MainStudy): two calls per point
    f = f'{O}/{t}.{q}.esp.jsonl'
    esp += sum(1 for _ in open(f)) if os.path.exists(f) else 0
print(t, 'points', len(design), 'reached points', len(reached), 'esp years', esp)
for p, rows in reached.items():
    pt = design[p]; print(' ', p, pt['id'], [pt['rows'][r] for r in sorted(rows)], 'of', pt['rows'])

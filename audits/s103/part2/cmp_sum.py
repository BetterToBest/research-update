"""cmp_sum.py PREFIX "P1 P2 ...": summary of a part S paths-only comparison run by cmp.sh (no trace there; the mapping point = first + call/2 - 1
was checked with the trace on seed 1): lookups, equal, and per point the number of lookups and the largest relative difference."""
import json, sys, collections
O, Q = sys.argv[1], sys.argv[2].split(); n = eq = 0; pts = collections.Counter(); bad = collections.defaultdict(float); seeds = set()
for q in Q:
    a = int(q.split('-')[0])
    for l in open(f'{O}.{q}.jsonl'):
        x = json.loads(l); assert x['call'] % 2 == 0; p = a + x['call']//2 - 1; n += 1; eq += x['equal']; pts[p] += 1; seeds.add(x['seed'])
        if not x['equal']: bad[p] = max(bad[p], x['maxRel'])
print(json.dumps({'lookups': n, 'equal': eq, 'points': len(pts), 'seeds': [min(seeds), max(seeds)], 'notEqual': dict(bad)}))

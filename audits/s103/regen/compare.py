#!/usr/bin/env python3
"""compare.py PUBLISHED_FOLDER REGEN_JSON [REGEN_ESP.jsonl]: every (row, key, seed) of the regenerated rerun equals the published value
except on seeds the ESP detector logged (those may differ, and must). Prints one JSON line."""
import json, glob, gzip, sys, os, re
pub, rj = sys.argv[1], sys.argv[2]; esp = sys.argv[3] if len(sys.argv) > 3 else None
def load(f): return json.load(gzip.open(f) if f.endswith('.gz') else open(f))
shards = [f for f in glob.glob(os.path.join(pub, 'shard-*.json*')) if not f.endswith('timing.json')]
shards = sorted(shards, key=lambda f: load(f)['_meta']['seeds'][0])
R = load(rj); rows = R['rows']; lo, hi = R['_meta']['seeds']
P = {}
for f in shards:
    j = load(f); a, b = j['_meta']['seeds']
    for r in rows:
        if r in j['rows']:
            for k, v in j['rows'][r].items(): P.setdefault(r, {}).setdefault(k, []).extend(v)
logged = set()
if esp and os.path.exists(esp):
    for l in open(esp):
        l = l.strip()
        if l: logged.add(json.loads(l)['seed'])
n = dif = difUn = 0; seeds_diff = set()
for r in rows:
    for k, v in rows[r].items():
        p = P[r][k][lo - 1:hi]; assert len(p) == len(v), (r, k, len(p), len(v))
        for i, (x, y) in enumerate(zip(v, p)):
            n += 1
            if x != y:
                dif += 1; seeds_diff.add(lo + i)
                if lo + i not in logged: difUn += 1
print(json.dumps({'folder': os.path.basename(pub.rstrip('/')), 'values': n, 'differing': dif, 'differing_on_unlogged_seeds': difUn, 'seeds_differing': len(seeds_diff), 'seeds_logged': len(logged), 'differing_seeds_not_logged': sorted(seeds_diff - logged)[:5]}))

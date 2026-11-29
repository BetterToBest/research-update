"""espcheck.py PUBDIR RERUN.json ESPLOG: a row rerun with the ESP rule backported, against the published shards, seed by seed.
Seeds where the detector logged no year must be identical on every key (the check); seeds with a logged year are the reached seeds:
prints their number, how many values differ there, and any difference on a seed with no logged year (which would fail the check)."""
import gzip, json, os, sys
pub, rf, lf = sys.argv[1:4]; r = json.load(open(rf)); r0 = r['_meta']['seeds'][0]
reached = set(json.loads(l)['seed'] for l in open(lf)) if os.path.exists(lf) else set()
shards = [json.load(gzip.open(os.path.join(pub, f)) if f.endswith('.gz') else open(os.path.join(pub, f))) for f in sorted(os.listdir(pub)) if f.startswith('shard-') and (f.endswith('.json.gz') or (f.endswith('.json') and not f.endswith('.timing.json')))]
bad_unreached = diff_reached = n = 0; bykey = {}
for name, row in r['rows'].items():
    for k, v in row.items():
        if not isinstance(v, list): continue
        for i, x in enumerate(v):
            s = r0 + i; sh = next(d for d in shards if d['_meta']['seeds'][0] <= s <= d['_meta']['seeds'][1]); y = sh['rows'][name][k][s - sh['_meta']['seeds'][0]]; n += 1
            if json.dumps(x) != json.dumps(y):
                if s in reached: diff_reached += 1; bykey[k] = bykey.get(k, 0) + 1
                else: bad_unreached += 1
print(json.dumps({'rows': list(r['rows']), 'values': n, 'reachedSeeds': len(reached), 'differOnReached': diff_reached, 'differOnUnreached': bad_unreached, 'keysMoved': len(bykey)}))

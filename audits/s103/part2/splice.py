"""splice.py PUBDIR OUTDIR RERUN.json [RERUN.json ...]: a corrected copy of a published folder: every row and key the reruns hold replaces the
published per-seed values of the same seeds (matched by seed number); every other file and value is copied unchanged. Prints counts."""
import gzip, json, os, shutil, sys
pub, out, reruns = sys.argv[1], sys.argv[2], [json.load(open(f)) for f in sys.argv[3:]]
os.makedirs(out, exist_ok=True); n = ch = 0; seen = set()
for f in sorted(os.listdir(pub)):
    src = os.path.join(pub, f)
    if not (f.startswith('shard-') and (f.endswith('.json.gz') or (f.endswith('.json') and not f.endswith('.timing.json')))): shutil.copy2(src, os.path.join(out, f)); continue
    d = json.load(gzip.open(src) if f.endswith('.gz') else open(src)); s0, s1 = d['_meta']['seeds']
    for r in reruns:
        r0, r1 = r['_meta']['seeds']
        for name, row in r['rows'].items():
            if name not in d['rows']: continue
            for k, v in row.items():
                if not isinstance(v, list): continue
                assert k in d['rows'][name], (name, k)
                for s in range(max(s0, r0), min(s1, r1) + 1):
                    a = d['rows'][name][k]; old = a[s - s0]; new = v[s - r0]; n += 1; seen.add((name, s))
                    if json.dumps(old) != json.dumps(new): ch += 1; a[s - s0] = new
    with (gzip.open(os.path.join(out, f), 'wt') if f.endswith('.gz') else open(os.path.join(out, f), 'w')) as g: json.dump(d, g)
print(json.dumps({'valuesReplaced': n, 'changed': ch, 'rowSeeds': len(seen)}))

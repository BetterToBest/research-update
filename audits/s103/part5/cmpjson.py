"""cmpjson.py PUBLISHED RERUN [--skip=k1,k2]: compare two JSON outputs (plain or .gz) value by value, exactly (NaN equals NaN).
Skips `_meta`, `manifest`, `secs`, `seconds`, timing and path fields (they record the run, not the model). Prints one JSON line:
values compared, differing, keys missing on either side, then up to 20 differing paths with both values."""
import json, gzip, sys, math
SKIP = {'_meta', 'manifest', 'secs', 'seconds', 'timing', 'elapsed', 'wall', 'command', 'out', 'node', 'host'}
args = [a for a in sys.argv[1:] if not a.startswith('--')]
for a in sys.argv[1:]:
    if a.startswith('--skip='): SKIP |= set(a[7:].split(','))
ld = lambda f: json.load(gzip.open(f, 'rt') if f.endswith('.gz') else open(f))
A, B = ld(args[0]), ld(args[1]); n = bad = miss = 0; ex = []
def eq(a, b): return a == b or (isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b))
def walk(a, b, p):
    global n, bad, miss
    if isinstance(a, dict) and isinstance(b, dict):
        for k in set(a) | set(b):
            if k in SKIP: continue
            if k not in a or k not in b: miss += 1; ex.append((p + '/' + k, 'missing', 'in published' if k not in a else 'in rerun')) if len(ex) < 20 else None; continue
            walk(a[k], b[k], p + '/' + k)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, p + '[%d]' % i)
    else:
        n += 1
        if not eq(a, b):
            bad += 1
            if len(ex) < 20: ex.append((p, a, b))
walk(A, B, '')
print(json.dumps({'values': n, 'differ': bad, 'missing': miss}))
for e in ex: print(' ', e[0], '|', str(e[1])[:80], '|', str(e[2])[:80])
sys.exit(0 if n and not bad and not miss else 1)

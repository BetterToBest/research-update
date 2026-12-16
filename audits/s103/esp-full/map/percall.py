import json, glob, collections, sys, os
S = sys.argv[1]
lines = collections.defaultdict(set)   # folder -> set of raw lines
pieces = collections.defaultdict(set)
for d in sorted(glob.glob(S + '/*/result')):
    for f in glob.glob(d + '/*.esp.jsonl'):
        t = os.path.basename(f).split('.')[0]
        for l in open(f): lines[t].add(l.strip())
    for l in open(d + '/pieces.jsonl'):
        x = json.loads(l); pieces[x.get('folder', '?')].add(x.get('seeds', '?'))
for t in sorted(lines):
    L = [json.loads(l) for l in lines[t]]
    key = collections.Counter((x['call'], x['row'], x['seed'], x['yr']) for x in L)
    dup = sum(1 for k, v in key.items() if v > 1)
    bycall = collections.defaultdict(set); rows = collections.defaultdict(set)
    for x in L: bycall[x['call']].add(x['seed']); rows[x['call']].add(x['row'])
    allseeds = set(x['seed'] for x in L)
    print(t, 'lines', len(L), 'dupkeys', dup, 'seeds', len(allseeds), 'range', min(allseeds), max(allseeds))
    for c in sorted(bycall): print('   call', c, 'point', 95 + c//2 - 1, 'rows', sorted(rows[c]), 'seeds', len(bycall[c]))
for k in sorted(pieces): print(k, len(pieces[k]))

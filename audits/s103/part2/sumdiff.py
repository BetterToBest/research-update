"""sumdiff.py A.json B.json: every leaf of two summary files that differs: numbers (with the change), and any text, flag or list of names."""
import json, sys
a, b = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); num = []; other = []
def walk(x, y, p):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in sorted(set(x) | set(y)): walk(x.get(k), y.get(k), p + '/' + str(k))
    elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y) and all(isinstance(v, (int, float, dict, list)) for v in x + y):
        for i, (u, v) in enumerate(zip(x, y)): walk(u, v, p + '[%d]' % i)
    elif isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
        if x != y: num.append((p, x, y))
    elif x != y: other.append((p, x, y))
walk(a, b, '')
print('numbers that differ:', len(num), '| other leaves that differ:', len(other))
for p, x, y in other: print('OTHER', p, json.dumps(x)[:150], '->', json.dumps(y)[:150])
sg = [(p, x, y) for p, x, y in num if (x > 0) != (y > 0) and x != 0 and y != 0]
print('sign changes:', len(sg)); [print('SIGN', p, x, y) for p, x, y in sg[:20]]

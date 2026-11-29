#!/bin/bash
# fsum.sh PREFIX: lookups, equal, seeds of a paths-only comparison (cmp logs of every piece)
cat $1.*.cmp.jsonl | python3 -c "
import sys,json; L=[json.loads(l) for l in sys.stdin]; s=sorted(set(x['seed'] for x in L))
print(len(L), 'lookups,', sum(x['equal'] for x in L), 'equal, seeds', s[0] if s else '-', '-', s[-1] if s else '-', ', max rel', max([x['maxRel'] for x in L] or [0]))"

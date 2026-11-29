#!/bin/bash
# reach.sh: seed 1 of each part S folder on the unpatched engine with the store log and the ESP detector, in the published
# process split (r2.js --procs=4 over 107 points: points 0-26, 27-53, 54-80, 81-106, one process each), one log per process.
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2; cd $S/eng/104691f; O=$S/out/reach
for e in ref adv str; do for y in 20 40; do t=r2-s-$e-$y
  for q in 0-26 27-53 54-80 81-106; do
    S103_LOG=$O/$t.$q.borrow.jsonl S103_ESP=$O/$t.$q.esp.jsonl node runner/jobs/r2.js --part=S --env=$e --years=$y --seeds=1-1 --points=$q --out=$O/$t.$q.json > $O/$t.$q.log 2>&1 &
  done; wait; echo "$t $(date -u +%T)" >> $O/done.txt; done; done

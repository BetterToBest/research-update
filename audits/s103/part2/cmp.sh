#!/bin/bash
# cmp.sh A B: the paths-only comparison (S103_PATHONLY, S103_CMP) of every part S folder, seeds A-B, published process split; then (if ESP=1) the ESP detector on seed 2, full job
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2; O=$S/out/cmp; A=$1; B=$2
[ -f $S/skip-cmp-$A ] && { rm -f $S/skip-cmp-$A; exit 0; }  # deferred: run later by tail4.sh
while pgrep -f reach.sh > /dev/null; do sleep 10; done
cd $S/eng/104691f-cmp
for e in ref adv str; do for y in 20 40; do t=r2-s-$e-$y
  for q in 0-26 27-53 54-80 81-106; do
    S103_PATHONLY=1 S103_CMP=$O/$t.s$A-$B.$q.jsonl node runner/jobs/r2.js --part=S --env=$e --years=$y --seeds=$A-$B --points=$q --out=$O/$t.s$A-$B.$q.json > $O/$t.s$A-$B.$q.log 2>&1 &
  done; wait; echo "cmp $t $A-$B $(date -u +%T)" >> $O/done.txt; done; done
if [ "$ESP" = 1 ]; then cd $S/eng/104691f; R=$S/out/reach
for e in ref adv str; do for y in 20 40; do t=r2-s-$e-$y
  for q in 0-26 27-53 54-80 81-106; do
    S103_ESP=$R/$t.$q.esp2.jsonl node runner/jobs/r2.js --part=S --env=$e --years=$y --seeds=2-2 --points=$q --out=$R/$t.$q.s2.json > $R/$t.$q.s2.log 2>&1 &
  done; wait; echo "esp2 $t $(date -u +%T)" >> $O/done.txt; done; done; fi

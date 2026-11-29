#!/bin/bash
# f.sh: round 2's financed rows, part F (r2.js --procs=4 over 126 points: 0-31, 32-63, 64-94, 95-125, one process each).
# 1 reach and ESP detector, seed 1; 2 ESP detector, seed 2; 3 paths-only comparison, seeds 1-10.
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2; O=$S/out/f; P=$S/tools/pieces.sh; Q="0-31 32-63 64-94 95-125"
while pgrep -f "cmp.sh|s82.sh" > /dev/null; do sleep 10; done
for e in ref adv str; do for y in 20 40; do t=r2-f-$e-$y
  LOGV=1 ESPV=1 TRV=1 $P $S/eng/104691f $O/$t.s1 points "$Q" runner/jobs/r2.js --part=F --env=$e --years=$y --seeds=1-1; echo "reach $t $(date -u +%T)" >> $O/done.txt; done; done
for e in ref adv str; do for y in 20 40; do t=r2-f-$e-$y
  ESPV=1 TRV=1 $P $S/eng/104691f $O/$t.s2 points "$Q" runner/jobs/r2.js --part=F --env=$e --years=$y --seeds=2-2; echo "esp2 $t $(date -u +%T)" >> $O/done.txt; done; done
for e in ref adv str; do for y in 20 40; do t=r2-f-$e-$y
  S103_PATHONLY=1 CMPV=1 TRV=1 $P $S/eng/104691f-cmp $O/$t.c1-10 points "$Q" runner/jobs/r2.js --part=F --env=$e --years=$y --seeds=1-10; echo "cmp $t $(date -u +%T)" >> $O/done.txt; done; done

#!/bin/bash
# s82.sh: the supply study's folders (s82.js --procs=4 over 231 rows: rows 0-57, 58-115, 116-173, 174-230, one process each).
# 1 reach and ESP detector, seed 1 (unpatched engine, switches off); 2 ESP detector, seed 2; 3 paths-only comparison, seeds 1-10.
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2; O=$S/out/s82; P=$S/tools/pieces.sh; Q="0-57 58-115 116-173 174-230"
while pgrep -f cmp.sh > /dev/null; do sleep 10; done
for e in ref adv str; do for y in 20 40; do t=s82-v6-$e-$y
  LOGV=1 ESPV=1 TRV=1 $P $S/eng/aa2a4e0 $O/$t.s1 rows "$Q" runner/jobs/s82.js --env=$e --years=$y --seeds=1-1; echo "reach $t $(date -u +%T)" >> $O/done.txt; done; done
for e in ref adv str; do for y in 20 40; do t=s82-v6-$e-$y
  ESPV=1 TRV=1 $P $S/eng/aa2a4e0 $O/$t.s2 rows "$Q" runner/jobs/s82.js --env=$e --years=$y --seeds=2-2; echo "esp2 $t $(date -u +%T)" >> $O/done.txt; done; done
for e in ref adv str; do for y in 20 40; do t=s82-v6-$e-$y
  S103_PATHONLY=1 CMPV=1 TRV=1 $P $S/eng/aa2a4e0-cmp $O/$t.c1-10 rows "$Q" runner/jobs/s82.js --env=$e --years=$y --seeds=1-10; echo "cmp $t $(date -u +%T)" >> $O/done.txt; done; done

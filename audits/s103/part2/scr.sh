#!/bin/bash
# scr.sh: the round-2 screen (s70-screen.js --env=both --procs=4; block S 408 points, F 504, cut in four contiguous pieces; ref then adv in each process).
# 1 reach and ESP detector, seed 1; 2 ESP detector, seed 2; 3 paths-only comparison, seeds 1-10.
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2; O=$S/out/scr; P=$S/tools/pieces.sh
QS="0-101 102-203 204-305 306-407"; QF="0-125 126-251 252-377 378-503"
while pgrep -f "cmp.sh|s82.sh|f.sh" > /dev/null; do sleep 10; done
for b in S F; do eval Q=\$Q$b; t=s70-screen-$b
  LOGV=1 ESPV=1 TRV=1 $P $S/eng/8b96cdd $O/$t.s1 points "$Q" runner/jobs/s70-screen.js --block=$b --env=both --seeds=1-1; echo "reach $t $(date -u +%T)" >> $O/done.txt; done
for b in S F; do eval Q=\$Q$b; t=s70-screen-$b
  ESPV=1 TRV=1 $P $S/eng/8b96cdd $O/$t.s2 points "$Q" runner/jobs/s70-screen.js --block=$b --env=both --seeds=2-2; echo "esp2 $t $(date -u +%T)" >> $O/done.txt; done
for b in S F; do eval Q=\$Q$b; t=s70-screen-$b
  S103_PATHONLY=1 CMPV=1 TRV=1 $P $S/eng/8b96cdd-cmp $O/$t.c1-10 points "$Q" runner/jobs/s70-screen.js --block=$b --env=both --seeds=1-10; echo "cmp $t $(date -u +%T)" >> $O/done.txt; done

#!/bin/bash
# tail.sh: after the other queues: (1) the supply study's rows 47-51 (B.w0.5.c0, a = 0-1) rerun alone with the v5.9.23 ESP rule backported
# (S103_ESPFIX=1) and the detector on, seeds 1-500, every environment and horizon; (2) round 2 part S paths-only comparison, seeds 11-100.
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2; O=$S/out/espfix
while pgrep -f "s103p2/tools/(cmp|s82|f|scr).sh" > /dev/null; do sleep 15; done
cd $S/eng/aa2a4e0
for y in 40 20; do for e in ref adv str; do t=s82-v6-$e-$y
  for r in 47 48 49 50 51; do
    S103_ESPFIX=1 S103_ESP=$O/$t.r$r.esp.jsonl node runner/jobs/s82.js --env=$e --years=$y --seeds=1-500 --rows=$r-$r --out=$O/$t.r$r.json > $O/$t.r$r.log 2>&1 &
  done; wait; echo "espfix $t $(date -u +%T)" >> $O/done.txt; done; done
$S/tools/cmp.sh 11 100

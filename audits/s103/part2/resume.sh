#!/bin/bash
# resume.sh (after the machine was paused at about 16:29 and restarted at 20:55): the rest of the ESP corrections of round 2's bound points
# (Reference 40 years was complete), then the readings' paths-only comparison on seeds 11-100. Same commands as tail2.sh and cmp.sh.
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2; O=$S/out/espfix; cd $S/eng/104691f
for ey in adv-40 str-40 ref-20 adv-20 str-20; do e=${ey%-*}; y=${ey#*-}; t=r2-f-$e-$y
  for g in "116 117 118 119" "120 121 122 123" "124 125"; do for p in $g; do
    S103_ESPFIX=1 S103_ESP=$O/$t.p$p.esp.jsonl node runner/jobs/r2.js --part=F --env=$e --years=$y --seeds=1-500 --points=$p-$p --out=$O/$t.p$p.json > $O/$t.p$p.log 2>&1 &
  done; wait; done; echo "espfix $t $(date -u +%T)" >> $O/done.txt; done
rm -f $S/skip-cmp-11; $S/tools/cmp.sh 11 100

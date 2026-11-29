#!/bin/bash
# tail2.sh: after tail.sh: round 2 part F's least-favourable bound points (116-125), each alone, with the v5.9.23 ESP rule backported
# (S103_ESPFIX=1) and the detector on, seeds 1-500, every environment, 40 years (HZ overrides the horizons).
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2; O=$S/out/espfix
while pgrep -f "s103p2/tools/(cmp|s82|f|scr|tail).sh" > /dev/null; do sleep 15; done
cd $S/eng/104691f
for y in ${HZ:-40}; do for e in ref adv str; do t=r2-f-$e-$y
  for g in "116 117 118 119" "120 121 122 123" "124 125"; do for p in $g; do
    S103_ESPFIX=1 S103_ESP=$O/$t.p$p.esp.jsonl node runner/jobs/r2.js --part=F --env=$e --years=$y --seeds=1-500 --points=$p-$p --out=$O/$t.p$p.json > $O/$t.p$p.log 2>&1 &
  done; wait; done; echo "espfix $t $(date -u +%T)" >> $O/done.txt; done; done

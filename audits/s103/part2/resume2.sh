#!/bin/bash
# resume2.sh (resume.sh reached its 2-hour task limit during Stress 20 years; its partial files were deleted): Stress 20 years, then the comparison.
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2; O=$S/out/espfix; cd $S/eng/104691f
for ey in str-20; do e=${ey%-*}; y=${ey#*-}; t=r2-f-$e-$y
  for g in "116 117 118 119" "120 121 122 123" "124 125"; do for p in $g; do
    S103_ESPFIX=1 S103_ESP=$O/$t.p$p.esp.jsonl node runner/jobs/r2.js --part=F --env=$e --years=$y --seeds=1-500 --points=$p-$p --out=$O/$t.p$p.json > $O/$t.p$p.log 2>&1 &
  done; wait; done; echo "espfix $t $(date -u +%T)" >> $O/done.txt; done
rm -f $S/skip-cmp-11; $S/tools/cmp.sh 11 100

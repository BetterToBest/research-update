#!/bin/bash
# mesp.sh: the ESP detector on every seed of round 2's main rows (part M: both designs, paid by the Source and financed), the published command
# (--procs=4), on the study's own engine with the S103 patches and every switch off except the detector, so the outputs must equal the published ones.
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2; O=$S/out/mesp; cd $S/eng/104691f
for ey in ref-40 adv-40 str-40 ref-20 adv-20 str-20; do e=${ey%-*}; y=${ey#*-}; t=r2-m-$e-$y
  S103_ESP=$O/$t.esp.jsonl node runner/jobs/r2.js --part=M --env=$e --years=$y --procs=4 --gzip --seeds=1-500 --out=$O/$t.json.gz > $O/$t.log 2>&1
  echo "mesp $t $(date -u +%T) exit $?" >> $O/done.txt; done

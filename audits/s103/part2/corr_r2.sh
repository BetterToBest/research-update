#!/bin/bash
# corr_r2.sh: round 2's corrected set: parts M, B, S and the published tables linked unchanged; the six part F folders spliced with the
# ESP-corrected bound points 116-125 (all ten points, 500 seeds each; unreached seeds equal the published values); then the study's table tool.
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2; C=$S/corr64; O=$S/out/espfix
rm -rf $C; mkdir -p $C
for d in $S/pub/r2-m-* $S/pub/r2-b-* $S/pub/r2-s-* $S/pub/r2-tables-104691f; do ln -s $d $C/; done
for t in ref-40 adv-40 str-40 ref-20 adv-20 str-20; do
  python3 $S/tools/splice.py $S/pub/r2-f-$t-104691f $C/r2-f-$t-104691f $O/r2-f-$t.p1{16,17,18,19,20,21,22,23,24,25}.json || exit 1; done
cd /home/user/compassionism-simulation && python3 dev/tools/s64_tables.py $C $S/tab/corr64 --bkm $S/pub/r2-tables-104691f/replay > $S/tab/corr64.log 2>&1
echo "tables done $(date -u +%T)" >> $S/out/espfix/done.txt

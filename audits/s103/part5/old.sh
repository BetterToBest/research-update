#!/bin/bash
# old.sh: the October releases (v5.4 fe88599, study12 65abdc6), whose files keep only means over 500 seeds: each piece on seeds 1-2,
# twice in the same order, unpatched (A) and with the per-run reset (B); the pair is compared (a difference is the previous run's state).
S=$(cd $(dirname $0); pwd); mkdir -p $S/o4
one(){ n=$1; shift; for m in A B; do f=$S/o4/$n.$m.json; [ -s $f ] && continue
  if [ $m = B ]; then export S103_RESET=1 S103_ESP=$S/o4/$n.esp.jsonl; else unset S103_RESET S103_ESP; fi
  "$@" --json=$f > $S/o4/$n.$m.log 2>&1 || echo "FAIL $n $m"; done; echo "$(date +%H:%M) $n"; }
cd $S/eng/fe88599
for e in ref adv st; do for i in 0 1 2 3 4 5; do one v54-p40-$e-$i node harness.js testbed 2 release $e --v54 --years=40 --part=$i/6; done
  for i in 0 1 2 3; do one v54-p20-$e-$i node harness.js testbed 2 release $e --v54 --part=$i/4; done
  one v54-bk-$e node harness.js testbed 2 backing $e --v54; done
cd $S/eng/65abdc6
for y in 40 20; do for e in ref adv st; do s=; [ $y = 40 ] && s=-40
  for m in A B; do f=$S/o4/s12-$e-$y.$m.json; [ -s $f ] && continue
    if [ $m = B ]; then export S103_RESET=1 S103_ESP=$S/o4/s12-$e-$y.esp.jsonl; else unset S103_RESET S103_ESP; fi
    NODE_OPTIONS=--max-old-space-size=6144 node dev/tools/explore_export.js $e $y 2 1 --v54 --study --snab --slope --panel=dev/runs/release-panel$s-$e.json --out=$f > $S/o4/s12-$e-$y.$m.log 2>&1 || echo "FAIL s12 $e $y $m"
  done; echo "$(date +%H:%M) s12-$e-$y"; done; done
echo ALLDONE

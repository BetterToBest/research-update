#!/bin/bash
# one.sh ENV YEARS POINT: one part-F bound point alone, seeds 1-50, ESP detector on, no fix.
# S: a scratch folder holding eng/ (engine 104691f with patch.py, patch_esp.py, patch_trace.py; runner/ at 0d10e44) and rr/ (output).
S=${S:?set S}; e=$1; y=$2; p=$3; o=$S/rr/f-$e-$y.p$p
cd $S/eng && S103_ESP=$o.esp.jsonl S103_TRACE=$o.trace.jsonl node runner/jobs/r2.js --part=F --env=$e --years=$y --points=$p-$p --seeds=1-50 --out=$o.json > $o.log 2>&1 && echo "done $e $y $p $(date -u +%T)"

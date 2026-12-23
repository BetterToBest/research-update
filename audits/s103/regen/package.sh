#!/usr/bin/env bash
# S113: turn the regenerated outputs (regen.sh) and the S112 row-59 reruns into deposit-ready results folders
# (run.txt + SHA256SUMS, as dev/tools/deposit.py expects), under $OUT. Never into git.
#   W=/tmp/s112fix OUT=/mnt/project-files/s113-deposit bash package.sh
set -euo pipefail
W=${W:-/tmp/s112fix}; OUT=${OUT:-/mnt/project-files/s113-deposit}; O=$W/regen; mkdir -p "$OUT"
MACH="$(nproc) cores, $(uname -m), node v22.22.0"; D=$(date -u +%F)
mk(){ local f=$1 cmd=$2 eng=$3 why=$4; shift 4; local d=$OUT/$f; rm -rf "$d"; mkdir -p "$d"; for x in "$@"; do [[ -f $x ]] && cp "$x" "$d/"; done
  printf 'Folder: %s\nEngine: %s with the S103 patches (audits/s103/patch.py, patch_esp.py, patch_trace.py)\nCommand: %s\nWhy: %s\nMachine: %s\nDate: %s\n' "$f" "$eng" "$cmd" "$why" "$MACH" "$D" > "$d/run.txt"
  (cd "$d" && sha256sum $(ls | grep -v SHA256SUMS) > SHA256SUMS); }
SUP=aa2a4e0c5b4a2b425596f4728051bd2d3cbcbdde; RF=104691f3993ac6f37d6ff1b8ccd4690120cfe949
for y in 40 20; do for e in ref adv str; do t=s82-v6-$e-$y-aa2a4e0; [[ -f $O/$t.rows47-51.done ]] || continue
  mk s103-r47-51-$e-$y-aa2a4e0 "S103_ESPFIX=1 node runner/jobs/s82.js --env=$e --years=$y --rows=47-51 --procs=4 --seeds=1-500" "$SUP" "S103 part 2: supply rows 47-51 rerun with the later ESP rule (v5.9.23), seeds 1-500; replaces those rows in $t" $O/$t.rows47-51.json $O/$t.rows47-51.esp.jsonl; done; done
for y in 40 20; do for e in ref adv str; do t=r2-f-$e-$y-104691f; [[ -f $O/$t.points116-125.done ]] || continue
  mk s103-f116-125-$e-$y-104691f "S103_ESPFIX=1 node runner/jobs/r2.js --part=F --env=$e --years=$y --points=116-125 --procs=4 --seeds=1-500" "$RF" "S103 part 2: round-2 financed bound points 116-125 rerun with the later ESP rule, seeds 1-500; replaces those points in $t" $O/$t.points116-125.json $O/$t.points116-125.esp.jsonl; done; done
for e in adv str; do R=/mnt/project-files/s112-reruns
  mk s112-row59-$e-40-aa2a4e0 "S103_ESPFIX=1 node runner/jobs/s82.js --env=$e --years=40 --rows=59-59 --procs=4 --seeds=1-500 (control: S103_ESPFIX=0)" "$SUP" "S112 full-seed check: seed 79 reached the ESP defect in row 59; corrected rerun and no-fix control" $R/s82-v6-$e-40-aa2a4e0.row59.espfix.seeds1-500.json $R/s82-v6-$e-40-aa2a4e0.row59.nofix.seeds1-500.json $R/$e.row59.espfix.esp.jsonl; done
ls "$OUT"

#!/usr/bin/env bash
# S113: regenerate S103 part 2's 90 corrected reruns (S103_ESPFIX=1, detector on, seeds 1-500), resumable.
#   supply study rows 47-51, six folders (env ref|adv|str x 20|40 years), engine aa2a4e0, one run of --rows=47-51 per folder
#   (a row alone computes what it computed in its process: audits/2026-11-29-s103-part2-audit.md)
#   round 2 part F points 116-125, six folders, engine 104691f, one run of --points=116-125 per folder
# Needs Node 22.22.0 (set up by esp-full/s112/run.sh setup, W=/tmp/s112fix) and the patched engines in $W/eng-supply, $W/eng-f.
#   W=/tmp/s112fix bash regen.sh run
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); S103=$(cd "$HERE/.." && pwd); W=${W:-/tmp/s112fix}; O=$W/regen; mkdir -p "$O"
export PATH=$W/node/bin:$PATH
ENGINE=104691f3993ac6f37d6ff1b8ccd4690120cfe949; RUNNER=0d10e44a7efaac4b4eb5982ace3ee34b53fc0ec5; REPO=https://github.com/BetterToBest/compassionism-simulation
say(){ echo "[$(date -u +%FT%TZ)] REGEN $*" | tee -a "$O/progress.log"; }
setupf(){ [[ -f $W/eng-f/PATCHED ]] && return 0; [[ -d $W/git ]] || git init -q "$W/git"
  git -C "$W/git" fetch -q --depth=1 "$REPO" "$ENGINE" "$RUNNER"; rm -rf "$W/eng-f"; mkdir -p "$W/eng-f"
  git -C "$W/git" archive "$ENGINE" index.html harness.js package.json data dev/tools | tar -x -C "$W/eng-f"
  git -C "$W/git" archive "$RUNNER" runner | tar -x -C "$W/eng-f"; rm -rf "$W/eng-f/runner/vm"
  for p in patch.py patch_esp.py patch_trace.py; do python3 "$S103/$p" "$W/eng-f/index.html"; done
  grep -q S103_ESPLOG "$W/eng-f/index.html"; echo "$ENGINE $RUNNER" > "$W/eng-f/PATCHED"; }
run(){
  setupf
  for y in 40 20; do for e in ref adv str; do t=s82-v6-$e-$y-aa2a4e0; [[ -f $O/$t.rows47-51.done ]] && continue; t0=$(date +%s)
    ( cd "$W/eng-supply" && S103_ESPFIX=1 S103_ESP=$O/$t.rows47-51.esp.jsonl node runner/jobs/s82.js --env=$e --years=$y --rows=47-51 --procs=4 --seeds=1-500 --out=$O/$t.rows47-51.json ) > "$O/$t.log" 2>&1 \
      && { touch "$O/$t.rows47-51.done"; say "ok $t rows 47-51 ($(( $(date +%s)-t0 )) s)"; } || { say "FAILED $t"; return 1; }; done; done
  for y in 40 20; do for e in ref adv str; do t=r2-f-$e-$y-104691f; [[ -f $O/$t.points116-125.done ]] && continue; t0=$(date +%s)
    ( cd "$W/eng-f" && S103_ESPFIX=1 S103_ESP=$O/$t.points116-125.esp.jsonl node runner/jobs/r2.js --part=F --env=$e --years=$y --points=116-125 --procs=4 --seeds=1-500 --out=$O/$t.points116-125.json ) > "$O/$t.log" 2>&1 \
      && { touch "$O/$t.points116-125.done"; say "ok $t points 116-125 ($(( $(date +%s)-t0 )) s)"; } || { say "FAILED $t"; return 1; }; done; done
  touch "$O/ALLDONE"; say "all done"
}
case "${1:-}" in run) run;; *) sed -n 2,8p "$0";; esac

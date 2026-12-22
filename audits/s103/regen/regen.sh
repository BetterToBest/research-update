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
NODE_VERSION=22.22.0; SUPPLY=aa2a4e0c5b4a2b425596f4728051bd2d3cbcbdde; SRUNNER=02fe302661509d7cf49a4da7a69dc1a5a36b94f5
declare -A NODE_SHA=([x64]=9aa8e9d2298ab68c600bd6fb86a6c13bce11a4eca1ba9b39d79fa021755d7c37 [arm64]=1bf1eb9ee63ffc4e5d324c0b9b62cf4a289f44332dfef9607cea1a0d9596ba6f)
ONLY=${ONLY:-"s82-40 s82-20 f-40 f-20"}      # groups to run; a folder list is also accepted: ONLY="s82-v6-adv-40-aa2a4e0 r2-f-ref-20-104691f"
say(){ echo "[$(date -u +%FT%TZ)] REGEN $*" | tee -a "$O/progress.log"; }
setupf(){ [[ -f $W/eng-f/PATCHED ]] && return 0; [[ -d $W/git ]] || git init -q "$W/git"
  git -C "$W/git" fetch -q --depth=1 "$REPO" "$ENGINE" "$RUNNER"; rm -rf "$W/eng-f"; mkdir -p "$W/eng-f"
  git -C "$W/git" archive "$ENGINE" index.html harness.js package.json data dev/tools | tar -x -C "$W/eng-f"
  git -C "$W/git" archive "$RUNNER" runner | tar -x -C "$W/eng-f"; rm -rf "$W/eng-f/runner/vm"
  for p in patch.py patch_esp.py patch_trace.py; do python3 "$S103/$p" "$W/eng-f/index.html"; done
  grep -q S103_ESPLOG "$W/eng-f/index.html"; echo "$ENGINE $RUNNER" > "$W/eng-f/PATCHED"; }
setup_base(){ mkdir -p "$W"; local a; case "$(uname -m)" in aarch64|arm64) a=arm64;; x86_64) a=x64;; esac
  if [[ ! -x $W/node/bin/node ]]; then local t=node-v$NODE_VERSION-linux-$a.tar.xz
    curl -fsSL --retry 6 --retry-delay 20 --retry-all-errors "https://nodejs.org/dist/v$NODE_VERSION/$t" -o "$W/$t"; echo "${NODE_SHA[$a]}  $W/$t" | sha256sum -c --quiet
    mkdir -p "$W/node"; tar -xJf "$W/$t" -C "$W/node" --strip-components=1; rm -f "$W/$t"; fi
  [[ -d $W/git ]] || git init -q "$W/git"
  if [[ ! -f $W/eng-supply/PATCHED ]]; then git -C "$W/git" fetch -q --depth=1 "$REPO" "$SUPPLY" "$SRUNNER"; rm -rf "$W/eng-supply"; mkdir -p "$W/eng-supply"
    git -C "$W/git" archive "$SUPPLY" index.html harness.js package.json data dev/tools | tar -x -C "$W/eng-supply"
    git -C "$W/git" archive "$SRUNNER" runner | tar -x -C "$W/eng-supply"; rm -rf "$W/eng-supply/runner/vm"
    for p in patch.py patch_esp.py patch_trace.py; do python3 "$S103/$p" "$W/eng-supply/index.html"; done
    grep -q S103_ESPLOG "$W/eng-supply/index.html"; echo "$SUPPLY $SRUNNER" > "$W/eng-supply/PATCHED"; fi; }
want(){ [[ " $ONLY " == *" $1 "* || " $ONLY " == *" $2 "* ]]; }
run(){
  setup_base; setupf
  for y in 40 20; do for e in ref adv str; do t=s82-v6-$e-$y-aa2a4e0; want s82-$y $t || continue; [[ -f $O/$t.rows47-51.done ]] && continue; t0=$(date +%s)
    ( cd "$W/eng-supply" && S103_ESPFIX=1 S103_ESP=$O/$t.rows47-51.esp.jsonl node runner/jobs/s82.js --env=$e --years=$y --rows=47-51 --procs=4 --seeds=1-500 --out=$O/$t.rows47-51.json ) > "$O/$t.log" 2>&1 \
      && { touch "$O/$t.rows47-51.done"; say "ok $t rows 47-51 ($(( $(date +%s)-t0 )) s)"; } || { say "FAILED $t"; return 1; }; done; done
  for y in 40 20; do for e in ref adv str; do t=r2-f-$e-$y-104691f; want f-$y $t || continue; [[ -f $O/$t.points116-125.done ]] && continue; t0=$(date +%s)
    ( cd "$W/eng-f" && S103_ESPFIX=1 S103_ESP=$O/$t.points116-125.esp.jsonl node runner/jobs/r2.js --part=F --env=$e --years=$y --points=116-125 --procs=4 --seeds=1-500 --out=$O/$t.points116-125.json ) > "$O/$t.log" 2>&1 \
      && { touch "$O/$t.points116-125.done"; say "ok $t points 116-125 ($(( $(date +%s)-t0 )) s)"; } || { say "FAILED $t"; return 1; }; done; done
  touch "$O/ALLDONE"; say "all done"
}
case "${1:-}" in run) run;; *) sed -n 2,8p "$0";; esac

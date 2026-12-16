#!/usr/bin/env bash
# The full-seed ESP check of the two studies S112 closes (Kaggle slices; same method as ../run.sh, S103 D43):
#   screen  (folders scr-s, scr-f):  round-2 screen, engine 8b96cdd, seeds 3-40 (seeds 1-2 were checked), pieces of 2 seeds
#   supply  (folders sup-{ref,adv,str}-{20,40}): supply study, engine aa2a4e0, seeds 1-500, pieces of 25 seeds,
#           rows 0-46 and 52-230 (rows 47-51 were already rerun corrected), each sub-run by the published --procs=4
# Every value must equal the published one (no fix is on); the detector logs each year the ESP pool had no wage weight.
# The first piece of a slice is its parity check: a machine that does not reproduce the published values stops everything.
#   ONLY="scr-s" SEEDS=3-14 W=/tmp/x bash run.sh run     (also: summary)
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); S103=$(cd "$HERE/../.." && pwd)
W=${W:-${HOME:-/root}/esp-check}
SUPPLY=aa2a4e0c5b4a2b425596f4728051bd2d3cbcbdde; SCREEN=8b96cdd1c6c14c0bef834ccc8a0144cf86036098
RUNNER=02fe302661509d7cf49a4da7a69dc1a5a36b94f5     # compassionism-simulation main (runner/jobs/s70-screen.js, s82.js)
REPO=https://github.com/BetterToBest/compassionism-simulation
NODE_VERSION=22.22.0
declare -A NODE_SHA=([x64]=9aa8e9d2298ab68c600bd6fb86a6c13bce11a4eca1ba9b39d79fa021755d7c37 [arm64]=1bf1eb9ee63ffc4e5d324c0b9b62cf4a289f44332dfef9607cea1a0d9596ba6f)
FOLDERS=${ONLY:-"scr-s scr-f sup-ref-40 sup-adv-40 sup-str-40 sup-ref-20 sup-adv-20 sup-str-20"}
SEEDS=${SEEDS:-}; CHUNK=${CHUNK:-}     # slice seeds; piece width (default: 2 for the screen, 25 for the supply study)
say(){ echo "[$(date -u +%FT%TZ)] ESP-CHECK $*" | tee -a "$W/progress.log"; }
pubname(){ case $1 in scr-*) echo s70-screen-${1#scr-}-8b96cdd;; sup-*) local e=${1#sup-}; echo s82-v6-${e%-*}-${e#*-}-aa2a4e0;; esac; }

setup(){
  mkdir -p "$W"/{pub,out,state,logs}
  local miss=(); for t in git curl python3 xz gzip sha256sum; do command -v $t >/dev/null || miss+=($t); done
  if ((${#miss[@]})); then say "installing ${miss[*]}"; sudo apt-get update -qq && sudo apt-get install -y -qq git curl python3 xz-utils gzip coreutils; fi
  local a; case "$(uname -m)" in aarch64|arm64) a=arm64;; x86_64) a=x64;; *) echo "unsupported machine $(uname -m)" >&2; exit 1;; esac
  if [[ ! -x $W/node/bin/node ]]; then local t=node-v$NODE_VERSION-linux-$a.tar.xz
    curl -fsSL --retry 6 --retry-delay 20 --retry-all-errors "https://nodejs.org/dist/v$NODE_VERSION/$t" -o "$W/$t"; echo "${NODE_SHA[$a]}  $W/$t" | sha256sum -c --quiet
    mkdir -p "$W/node"; tar -xJf "$W/$t" -C "$W/node" --strip-components=1; rm -f "$W/$t"; fi
  export PATH=$W/node/bin:$PATH; [[ "$(node -v)" == "v$NODE_VERSION" ]]
  # one engine directory per study actually needed: index.html, harness.js, package.json, data, dev/tools at the engine commit, runner/ at RUNNER, the S103 patches
  local need=" "; for f in $FOLDERS; do case $f in scr-*) need+="screen ";; sup-*) need+="supply ";; esac; done
  [[ -d $W/git ]] || git init -q "$W/git"
  local k c; for k in screen supply; do [[ $need == *" $k "* ]] || continue; [[ -f $W/eng-$k/PATCHED ]] && continue
    c=$SUPPLY; [[ $k == screen ]] && c=$SCREEN
    git -C "$W/git" fetch -q --depth=1 "$REPO" "$c" "$RUNNER"; rm -rf "$W/eng-$k"; mkdir -p "$W/eng-$k"
    git -C "$W/git" archive "$c" index.html harness.js package.json data dev/tools | tar -x -C "$W/eng-$k"
    git -C "$W/git" archive "$RUNNER" runner | tar -x -C "$W/eng-$k"; rm -rf "$W/eng-$k/runner/vm"
    for p in patch.py patch_esp.py patch_trace.py; do python3 "$S103/$p" "$W/eng-$k/index.html"; done
    grep -q S103_ESPLOG "$W/eng-$k/index.html"; echo "$c $RUNNER" > "$W/eng-$k/PATCHED"; done
  # published folders (OSF project 7v5ur, public): tarball SHA-256 from published.txt, then the folder's own SHA256SUMS
  local f h n u d; for f in $FOLDERS; do read -r h n u < <(grep " $(pubname $f).tar.gz " "$HERE/published.txt"); d=$W/pub/${n%.tar.gz}
    [[ -f $d/.ok ]] && continue
    curl -fsSL --retry 6 --retry-delay 20 --retry-all-errors "$u" -o "$W/pub/$n"; echo "$h  $W/pub/$n" | sha256sum -c --quiet
    tar -xzf "$W/pub/$n" -C "$W/pub"; (cd "$d" && sha256sum -c --quiet SHA256SUMS); rm -f "$W/pub/$n"; touch "$d/.ok"; done
  echo "$(nproc) cores, $(awk '/MemTotal/{printf "%.0f GB", $2/1048576}' /proc/meminfo), $(uname -m), $(grep -m1 -E 'model name|CPU part' /proc/cpuinfo | cut -d: -f2 | xargs); node $(node -v); research-update $(git -C "$HERE" rev-parse HEAD 2>/dev/null || echo unknown)" > "$W/machine.txt"
}

# One piece: folder F, seeds A-B. Pass = every value equals the published one. Sub-runs: the screen one; the supply study two row ranges.
piece(){ local f=$1 a=$2 b=$3 tag=$1.$2-$3 o k cmds=() i=0 r; o=$W/out/$tag
  [[ -f $W/state/$tag.json ]] && return 0
  rm -f "$o".*; local t0=$(date +%s) EXTRA=${EXTRA:-}
  case $f in
    scr-*) k=screen; local bl=${f#scr-}; cmds+=("runner/jobs/s70-screen.js --block=${bl^^} --env=both");;
    sup-*) k=supply; local e=${f#sup-}; for r in ${RANGES:-0-46 52-230}; do cmds+=("runner/jobs/s82.js --env=${e%-*} --years=${e#*-} --rows=$r"); done;;
  esac
  rm -f "$o.esp.jsonl" "$o.trace.jsonl"; local res=()
  for c in "${cmds[@]}"; do i=$((i+1))
    ( cd "$W/eng-$k" && S103_ESP=$o.esp.jsonl S103_TRACE=$o.trace.jsonl node $c $EXTRA --procs=4 --seeds=$a-$b --out=$o.$i.json ) > "$W/logs/$tag.$i.log" 2>&1 || { say "FAILED $tag (run $i; log $W/logs/$tag.$i.log)"; return 1; }
    res+=("$(python3 "$S103/part2/espcheck.py" "$W/pub/$(pubname $f)" "$o.$i.json" "$o.esp.jsonl")") || { say "FAILED $tag (compare)"; return 1; }
    gzip -n -f "$o.$i.json"; rm -f "$o.$i.part"*.json; done
  local r2; r2=$(python3 -c 'import json,sys
rs=[json.loads(x) for x in sys.argv[1:]]; c={"rows":sum([r["rows"] for r in rs],[]),"values":sum(r["values"] for r in rs),"reachedSeeds":max(r["reachedSeeds"] for r in rs),
"differOnReached":sum(r["differOnReached"] for r in rs),"differOnUnreached":sum(r["differOnUnreached"] for r in rs),"keysMoved":max(r["keysMoved"] for r in rs)};c["rows"]=len(c["rows"]);print(json.dumps(c))' "${res[@]}")
  local diff; diff=$(python3 -c 'import json,sys;r=json.loads(sys.argv[1]);print(r["differOnReached"]+r["differOnUnreached"])' "$r2")
  echo "{\"folder\":\"$(pubname $f)\",\"seeds\":\"$a-$b\",\"seconds\":$(( $(date +%s) - t0 )),\"check\":$r2}" > "$W/state/$tag.json"
  if [[ $diff != 0 ]]; then say "DIFFERS $tag: $r2"; return 2; fi
  say "ok $tag ($(( $(date +%s) - t0 )) s; $(python3 -c 'import json,sys;print(json.loads(sys.argv[1])["reachedSeeds"])' "$r2") seeds with an ESP year)"
}

run(){
  setup; say "start: $(cat "$W/machine.txt")"
  local f lo hi w a; for f in $FOLDERS; do
    case $f in scr-*) w=${CHUNK:-2}; lo=${SEEDS%-*}; hi=${SEEDS#*-}; : "${lo:=3}";;  *) w=${CHUNK:-25}; lo=${SEEDS%-*}; hi=${SEEDS#*-};; esac
    [[ -n $SEEDS ]] || { case $f in scr-*) lo=3; hi=40;; *) lo=1; hi=500;; esac; }
    for ((a = lo; a <= hi; a += w)); do piece $f $a $(( a + w - 1 < hi ? a + w - 1 : hi )) || { say "STOPPED at $f $a"; touch "$W/FAILED"; summary; return 1; }
      [[ -f $W/parity-said ]] || { say "parity passed: first piece reproduced the published values exactly"; touch "$W/parity-said"; }; done; done
  touch "$W/DONE"; say "all pieces done"; summary
}

summary(){
  local R=$W/result; rm -rf "$R"; mkdir -p "$R"; cp "$W/machine.txt" "$W/progress.log" "$R/" 2>/dev/null || true
  cat "$W"/state/*.json > "$R/pieces.jsonl" 2>/dev/null || true
  local f; for f in $FOLDERS; do cat "$W"/out/$f.*.esp.jsonl > "$R/$(pubname $f).esp.jsonl" 2>/dev/null || true; cat "$W"/out/$f.*.trace.jsonl > "$R/$(pubname $f).trace.jsonl" 2>/dev/null || true; done
  ( cd "$R" && sha256sum * > SHA256SUMS ); tar -czf "$W/esp-check-result.tar.gz" -C "$W" result
  python3 - "$R/pieces.jsonl" "$W/esp-check-result.tar.gz" "$(cat "$W/machine.txt")" "$([[ -f $W/DONE ]] && echo done || ([[ -f $W/FAILED ]] && echo FAILED || echo running))" <<'PY' | tee "$W/summary.txt"
import json, sys, hashlib, collections
rows = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
by = collections.OrderedDict()
for r in rows:
    b = by.setdefault(r['folder'], {'pieces': 0, 'values': 0, 'differ': 0, 'esp_seeds': 0, 'hours': 0.0})
    c = r['check']; b['pieces'] += 1; b['values'] += c['values']; b['differ'] += c['differOnReached'] + c['differOnUnreached']
    b['esp_seeds'] += c['reachedSeeds']; b['hours'] += r['seconds'] / 3600
print('----- ESP CHECK RESULT -----'); print('status:', sys.argv[4]); print('machine:', sys.argv[3])
for k, b in by.items(): print('%s  pieces %d  values %d  differing %d  seeds with an ESP year %d  hours %.1f' % (k, b['pieces'], b['values'], b['differ'], b['esp_seeds'], b['hours']))
print('result file sha256:', hashlib.sha256(open(sys.argv[2], 'rb').read()).hexdigest()); print('----- end -----')
PY
}
case "${1:-}" in run) run;; summary) summary;; *) sed -n 2,9p "$0";; esac

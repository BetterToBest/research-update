#!/usr/bin/env bash
# The full-seed ESP check (S103, ledger D43) on an always-on Linux machine: built for Oracle's free ARM machine
# (4 cores, 24 GB), and runs on any arm64 or x86-64 Linux with 4 cores.
#
#   bash run.sh start     check the machine, set everything up, and start the run detached (survives logout and reboot)
#   bash run.sh status    progress, time per piece, and any piece that failed
#   bash run.sh summary   the result block to copy back, and the result file (also printed when the run ends)
#   bash run.sh stop      stop the run (it resumes from the last finished piece on the next start)
#
# What it runs: round 2's readings (part S) and financed rows (part F), both horizons and all three environments,
# seeds 1-500, on the study's own engine (104691f) with the S103 patches and every switch off except the ESP detector,
# by the published command (--procs=4), in pieces of 25 seeds. Every value must equal the published one (no fix is on),
# and the detector logs every year the ESP pool had no wage weight. First, the parity check: the published main rows
# (Reference, 20 years, all 500 seeds) rerun here must equal the published folder exactly, or nothing else runs.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); S103=$(cd "$HERE/.." && pwd); SELF=$HERE/run.sh
W=${W:-${HOME:-/root}/esp-check}
ENGINE=104691f3993ac6f37d6ff1b8ccd4690120cfe949     # the study's engine (every published round-2 folder)
RUNNER=0d10e44a7efaac4b4eb5982ace3ee34b53fc0ec5     # compassionism-simulation main with the rebuilt job scripts (runner/jobs/r2.js)
REPO=https://github.com/BetterToBest/compassionism-simulation
NODE_VERSION=22.22.0
declare -A NODE_SHA=([x64]=9aa8e9d2298ab68c600bd6fb86a6c13bce11a4eca1ba9b39d79fa021755d7c37 [arm64]=1bf1eb9ee63ffc4e5d324c0b9b62cf4a289f44332dfef9607cea1a0d9596ba6f)
SEEDS=${SEEDS:-1-500}; CHUNK=${CHUNK:-25}
PARITY=m-ref-20
FOLDERS=${ONLY:-"s-ref-20 s-adv-20 s-str-20 f-ref-20 f-adv-20 f-str-20 s-ref-40 s-adv-40 s-str-40 f-ref-40 f-adv-40 f-str-40"}
# Progress also goes to the machine's serial console when writable (root), so Oracle's "Console history" page shows it in a browser.
toconsole(){ if [[ -w /dev/console ]]; then cat > /dev/console 2>/dev/null || true; else cat > /dev/null; fi; }
# If $W/upload.url holds a write link to a storage bucket (an Oracle pre-authenticated request ending in /o/), the progress
# log, the result block and the result file are copied there, so a session can read them without logging in to the machine.
upload(){ [[ -s $W/upload.url ]] || return 0; local f; for f in "$@"; do [[ -f $f ]] && curl -fsS -m 120 -X PUT --data-binary @"$f" "$(cat "$W/upload.url")$(basename "$f")" > /dev/null 2>&1 || true; done; }
say(){ echo "[$(date -u +%FT%TZ)] ESP-CHECK $*" | tee -a "$W/progress.log" | toconsole; upload "$W/progress.log"; }

setup(){
  mkdir -p "$W"/{pub,out,state,logs}
  # Tools: git, curl, python3, xz, gzip. Installed with sudo if missing (Ubuntu or Oracle Linux).
  local miss=(); for t in git curl python3 xz gzip sha256sum setsid; do command -v $t >/dev/null || miss+=($t); done
  if ((${#miss[@]})); then say "installing ${miss[*]}"
    if command -v apt-get >/dev/null; then sudo apt-get update -qq && sudo apt-get install -y -qq git curl python3 xz-utils gzip coreutils util-linux
    else sudo dnf install -y -q git curl python3 xz gzip coreutils util-linux; fi; fi
  # Node at the checks' version, verified against nodejs.org's published SHA-256 (pinned above).
  local a; case "$(uname -m)" in aarch64|arm64) a=arm64;; x86_64) a=x64;; *) echo "unsupported machine $(uname -m)" >&2; exit 1;; esac
  if [[ ! -x $W/node/bin/node ]]; then local t=node-v$NODE_VERSION-linux-$a.tar.xz
    curl -fsSL --retry 6 --retry-delay 20 --retry-all-errors "https://nodejs.org/dist/v$NODE_VERSION/$t" -o "$W/$t"; echo "${NODE_SHA[$a]}  $W/$t" | sha256sum -c --quiet
    mkdir -p "$W/node"; tar -xJf "$W/$t" -C "$W/node" --strip-components=1; rm -f "$W/$t"; fi
  export PATH=$W/node/bin:$PATH; [[ "$(node -v)" == "v$NODE_VERSION" ]]
  # The engine: index.html, harness.js, package.json, data, dev/tools at ENGINE; runner/ at RUNNER; the S103 patches.
  if [[ ! -f $W/eng/PATCHED ]]; then rm -rf "$W/eng" "$W/git"; git init -q "$W/git"
    git -C "$W/git" fetch -q --depth=1 "$REPO" "$ENGINE" "$RUNNER"; mkdir -p "$W/eng"
    git -C "$W/git" archive "$ENGINE" index.html harness.js package.json data dev/tools | tar -x -C "$W/eng"
    git -C "$W/git" archive "$RUNNER" runner | tar -x -C "$W/eng"; rm -rf "$W/eng/runner/vm"
    for p in patch.py patch_esp.py patch_trace.py; do python3 "$S103/$p" "$W/eng/index.html"; done
    grep -q S103_ESPLOG "$W/eng/index.html"; echo "$ENGINE $RUNNER" > "$W/eng/PATCHED"; fi
  # The published folders (OSF project 7v5ur, public), each tarball checked against the SHA-256 pinned in published.txt,
  # then each folder's own SHA256SUMS.
  while read -r h n u; do local d=$W/pub/${n%.tar.gz}
    [[ -f $d/.ok ]] && continue
    curl -fsSL --retry 6 --retry-delay 20 --retry-all-errors "$u" -o "$W/pub/$n"; echo "$h  $W/pub/$n" | sha256sum -c --quiet
    tar -xzf "$W/pub/$n" -C "$W/pub"; (cd "$d" && sha256sum -c --quiet SHA256SUMS); rm -f "$W/pub/$n"; touch "$d/.ok"
  done < "$HERE/published.txt"
  echo "$(nproc) cores, $(awk '/MemTotal/{printf "%.0f GB", $2/1048576}' /proc/meminfo), $(uname -m), $(grep -m1 -E 'model name|CPU part' /proc/cpuinfo | cut -d: -f2 | xargs); node $(node -v); research-update $(git -C "$HERE" rev-parse HEAD 2>/dev/null || echo unknown)" > "$W/machine.txt"
}

# One piece: folder F (p-env-years), seeds A-B. Pass = every value equals the published one.
piece(){ local f=$1 a=$2 b=$3 p e y; IFS=- read -r p e y <<< "$f"; local tag=$f.$a-$b
  [[ -f $W/state/$tag.json ]] && return 0
  local o=$W/out/$tag; rm -f "$o".json "$o".esp.jsonl "$o".trace.jsonl; local t0=$(date +%s)
  ( cd "$W/eng" && S103_ESP=$o.esp.jsonl S103_TRACE=$o.trace.jsonl node runner/jobs/r2.js --part=${p^^} --env=$e --years=$y \
      --procs=4 --seeds=$a-$b --out=$o.json ) > "$W/logs/$tag.log" 2>&1 || { say "FAILED $tag (run; log $W/logs/$tag.log)"; return 1; }
  local r; r=$(python3 "$S103/part2/espcheck.py" "$W/pub/r2-$f-104691f" "$o.json" "$o.esp.jsonl") || { say "FAILED $tag (compare)"; return 1; }
  local diff; diff=$(python3 -c 'import json,sys;r=json.loads(sys.argv[1]);print(r["differOnReached"]+r["differOnUnreached"])' "$r")
  gzip -n -f "$o.json"
  echo "{\"folder\":\"r2-$f-104691f\",\"seeds\":\"$a-$b\",\"seconds\":$(( $(date +%s) - t0 )),\"check\":$r}" > "$W/state/$tag.json"
  if [[ $diff != 0 ]]; then say "DIFFERS $tag: $r"; return 2; fi
  say "ok $tag ($(( $(date +%s) - t0 )) s; $(python3 -c 'import json,sys;print(json.loads(sys.argv[1])["reachedSeeds"])' "$r") seeds with an ESP year)"
}
pieces(){ local lo=${SEEDS%-*} hi=${SEEDS#*-} a; for ((a = lo; a <= hi; a += CHUNK)); do echo "$a $(( a + CHUNK - 1 < hi ? a + CHUNK - 1 : hi ))"; done; }

run(){
  setup; say "start: $(cat "$W/machine.txt")"
  # Parity: the published main rows, Reference, 20 years, every seed of SEEDS; one piece, as published (one shard).
  local ps=${PARITY_SEEDS:-$SEEDS}   # a slice run (Kaggle) checks parity on its first piece only
  piece $PARITY ${ps%-*} ${ps#*-} || { say "PARITY FAILED: this machine does not reproduce the published folder; nothing else runs"; touch "$W/FAILED"; summary_to_console; return 1; }
  say "parity passed: the published main rows (Reference, 20 years) reproduced exactly"
  local f a b; for f in $FOLDERS; do while read -r a b; do piece $f $a $b || { touch "$W/FAILED"; summary_to_console; return 1; }; done < <(pieces); done
  touch "$W/DONE"; say "all pieces done"; summary_to_console
  crontab -l 2>/dev/null | grep -v 'esp-full/run.sh' | crontab - 2>/dev/null || true
}

summary(){
  local R=$W/result; rm -rf "$R"; mkdir -p "$R"; cp "$W/machine.txt" "$W/progress.log" "$R/" 2>/dev/null || true
  cat "$W"/state/*.json > "$R/pieces.jsonl" 2>/dev/null || true
  for f in $PARITY $FOLDERS; do cat "$W"/out/$f.*.esp.jsonl > "$R/r2-$f.esp.jsonl" 2>/dev/null || true; cat "$W"/out/$f.*.trace.jsonl > "$R/r2-$f.trace.jsonl" 2>/dev/null || true; done
  ( cd "$R" && sha256sum * > SHA256SUMS ); tar -czf "$W/esp-check-result.tar.gz" -C "$W" result
  python3 - "$R/pieces.jsonl" "$W/esp-check-result.tar.gz" "$(cat "$W/machine.txt")" "$([[ -f $W/DONE ]] && echo done || ([[ -f $W/FAILED ]] && echo FAILED || echo running))" <<'PY'
import json, sys, hashlib, collections
rows = [json.loads(l) for l in open(sys.argv[1])] if open(sys.argv[1]).read().strip() else []
by = collections.OrderedDict()
for r in rows:
    b = by.setdefault(r['folder'], {'pieces': 0, 'values': 0, 'differ': 0, 'esp_seeds': 0, 'hours': 0.0})
    c = r['check']; b['pieces'] += 1; b['values'] += c['values']; b['differ'] += c['differOnReached'] + c['differOnUnreached']
    b['esp_seeds'] += c['reachedSeeds']; b['hours'] += r['seconds'] / 3600
print('----- ESP CHECK RESULT (copy from here) -----')
print('status:', sys.argv[4]); print('machine:', sys.argv[3])
for k, b in by.items(): print('%s  pieces %d  values %d  differing %d  seeds with an ESP year %d  hours %.1f' % (k, b['pieces'], b['values'], b['differ'], b['esp_seeds'], b['hours']))
print('result file sha256:', hashlib.sha256(open(sys.argv[2], 'rb').read()).hexdigest())
print('----- end -----')
PY
}
summary_to_console(){ summary | tee "$W/summary.txt" | toconsole; upload "$W/summary.txt" "$W/esp-check-result.tar.gz" "$W/progress.log"; }

status(){
  [[ -f $W/DONE ]] && echo "finished" || { [[ -f $W/FAILED ]] && echo "STOPPED ON A FAILURE (see below)" || { pgrep -f "esp-full/run.sh run" >/dev/null && echo "running" || echo "not running (start it again: bash $SELF start)"; }; }
  local total=$(( $(wc -w <<< "$FOLDERS") * $(pieces | wc -l) + 1 )) n; n=$(ls "$W"/state 2>/dev/null | wc -l)
  echo "pieces done: $n of $total"; tail -n 5 "$W/progress.log" 2>/dev/null
  python3 -c 'import json,glob,sys;s=[json.load(open(f))["seconds"] for f in glob.glob(sys.argv[1]+"/state/*.json")];left=int(sys.argv[2])-len(s)
print("hours so far %.1f; about %.0f hours left at the average piece so far" % (sum(s)/3600, left*(sum(s[1:])/max(1,len(s)-1))/3600) if len(s)>1 else "")' "$W" "$total"
}

case "${1:-}" in
  start) mkdir -p "$W"; [[ -f $W/FAILED ]] && { echo "a check failed earlier; see: bash $SELF status (delete $W/FAILED to retry)"; exit 1; }
    [[ -f $W/DONE ]] && { summary; exit 0; }
    pgrep -f "esp-full/run.sh run" >/dev/null && { echo "already running"; exit 0; }
    setup   # in the foreground once, so a setup problem shows here
    ( crontab -l 2>/dev/null | grep -v 'esp-full/run.sh'; echo "@reboot bash $SELF start >> $W/progress.log 2>&1" ) | crontab - 2>/dev/null || echo "(no crontab: after a reboot, run: bash $SELF start)"
    setsid nohup bash "$SELF" run >> "$W/run.out" 2>&1 < /dev/null & disown
    echo "started. Check with: bash $SELF status   (you can close this window)";;
  run) run;;
  status) status;;
  summary) summary;;
  stop) pkill -f "esp-full/run.sh run" || true; pkill -f "runner/jobs/r2.js" || true; crontab -l 2>/dev/null | grep -v 'esp-full/run.sh' | crontab - 2>/dev/null || true; echo stopped;;
  *) sed -n 2,9p "$0";;
esac

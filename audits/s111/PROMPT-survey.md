READ-ONLY SURVEY for a data recovery on Duke Johnson's research project. GitHub disabled the repository BetterToBest/compassionism-sim-results. In this task: do NOT fetch, pull, clone or push that repository; do NOT upload anything; do NOT use any token; do NOT delete, move or edit anything. Writing the two small files below to /tmp is the only write.

1. Save the names file and the script exactly as given, then run `bash /tmp/s111-survey.sh /tmp/s111-names.txt` once.
2. Reply with: (a) the script's output, keeping every line that starts with "--", "   CHECKED-OUT", "   GIT-OBJECTS", "   local objects", "   HEAD", "   origin/main", and everything under "stray copies" and "other archives"; (b) one sentence naming which folders you hold in full on this machine (CHECKED-OUT, or GIT-OBJECTS with blobs_present equal to the total). If there is no clone and no stray copy, say "nothing here" and stop.
3. If you have the send_message tool, also send that reply to session session_0141DSHDiV9AnLGc6188tRgp (the recovery session). Either way, give the reply in this chat.
Do not try to rebuild or repair anything.

```bash
cat > /tmp/s111-names.txt <<'NAMES'
r2-b-ref-20-50bc51d
s82-v6-age-str-20-50bc51d
s100-ref-40-50bc51d
s100-adv-20-50bc51d
s85-ref-20-50bc51d
s85-ref-40-50bc51d
s85-adv-20-50bc51d
s85-adv-40-50bc51d
s85sec-str-40-50bc51d
s94-ref-20-50bc51d
s94-ref-40-50bc51d
s94-str-20-50bc51d
s94-str-40-50bc51d
r2-erosion-50bc51d
r2-tables-50bc51d
s100-tables-50bc51d
s82-tables-50bc51d
s85-tables-50bc51d
s85-trace-50bc51d
s93-c3-50bc51d
s93-page-check-50bc51d
s93-release-tables-50bc51d
s93-wage-dec-50bc51d
s94-tables-50bc51d
x2-50bc51d
x3-50bc51d
x4-50bc51d
dry-s39-ce8d030
m-ce8d030
pilot-a-70d23be
pilot-b-70d23be
pilot-b10-70d23be
pilot-c-70d23be
pilot-d-70d23be
pilot-d10-70d23be
pilot-f-70d23be
pilot-k-395dd5b
pilot-k-3e79adb
pilot-l-f66dc67
prog-a-ce8d030
prog-b-ce8d030
prog-b10-ce8d030
prog-d-ce8d030
prog-d10-ce8d030
prog-g-ce8d030
prog-g10-ce8d030
prog-h-ce8d030
prog-i-ce8d030
prog-j-ce8d030
prog-t-0c93593
prog-u-0c93593
prog-u10-0c93593
prog-v-0c93593
prog-v10-0c93593
prog-vj-0c93593
prog-w-0c93593
prog-w10-0c93593
prog-y-0c93593
r2-erosion-104691f
r2-tables-104691f
s100-tables-e50a3b3
s137-a3582e2
s137b-41f2361
s165-5bf5bcc
s171-cfc3322
s34-baseline-realism-e8f8a77
s39-full-ce8d030
s39-k1-ce8d030
s39-path-ce8d030
s51-backing-6428b96
s52-shock-98b6100
s53-security-f15eaf6
s54-levers1-e6da050
s54-levers2-e6da050
s54-levers3-e6da050
s57-distribution-f156393
s58-price-74ca1a8
s59-assets-1d2cf29
s59-tail-62a189b
s60-bargain-69f69f5
s62-ptf-ops-3500d0b
s66-trace-4e9d841
s67-price-985f0c3
s68-financing-e03aa73
s70-screen-f-8b96cdd
s70-screen-s-8b96cdd
s71-creditors-f7572fd
s72-government-df9cfbe
s73-ageing-b362152
s73-participation-d12fd0f
s74-cb-5f11ceb
s74-fd-a60ecd1
s74-fd-e5649ef
s74-final-3beb5ff
s74-final-a60ecd1
s74-sweep-a60ecd1
s74-sweep-d94b73c
s75-eras-77a85d6
s75-panel-54e88bc
s82-tables-aa2a4e0
s82-tables-ab11c05
s85-tables-503fa48
s85-tables2-503fa48
s85-trace-503fa48
s90-tables-b8ccd8d
s94-tables-c5682f9
x2-5b62481
x3-6d095a1
x4-a60bd3e
NAMES
cat > /tmp/s111-survey.sh <<'SCRIPT'
#!/usr/bin/env bash
# S111 survey: READ-ONLY. Finds copies of compassionism-sim-results folders on this machine.
# Never fetches, pushes, uploads or deletes. Usage: bash survey.sh NAMES_FILE
export GIT_NO_LAZY_FETCH=1 GIT_TERMINAL_PROMPT=0
NAMES="${1:?names file}"
echo "== host $(hostname) $(date -u +%FT%TZ)"; df -h /home /tmp 2>/dev/null | sed -n '1,4p'
echo "== clones"
CLONES=$(find / -maxdepth 5 -type d -name 'compassionism-sim-results*' -not -path '/proc/*' 2>/dev/null | while read -r d; do [ -e "$d/.git" ] && echo "$d"; done)
[ -z "$CLONES" ] && echo "NO CLONE FOUND"
for C in $CLONES; do
  echo "-- $C  .git=$(du -sh "$C/.git" 2>/dev/null | cut -f1)"
  echo "   HEAD: $(git -C "$C" log -1 --format='%h %cd' 2>&1 | head -1)"
  echo "   origin/main: $(git -C "$C" log -1 --format='%h %cd' origin/main 2>&1 | head -1)"
  echo "   sparse patterns: $(git -C "$C" sparse-checkout list 2>/dev/null | wc -l)"
  echo "   runner/: $([ -d "$C/runner" ] && echo yes || echo no)  runner/jobs/: $([ -d "$C/runner/jobs" ] && echo yes || echo no)"
  TMPD=$(mktemp -d); git -C "$C" cat-file --batch-all-objects --batch-check='%(objectname)' 2>/dev/null | sort > "$TMPD/local"
  echo "   local objects: $(wc -l < "$TMPD/local")"
  echo "   checked-out top-level dirs: $(find "$C" -mindepth 1 -maxdepth 1 -type d -not -name .git | wc -l)"
  while read -r N; do
    [ -z "$N" ] && continue
    if [ -d "$C/$N" ]; then echo "   CHECKED-OUT  $N  $(du -sh "$C/$N" | cut -f1)  files=$(find "$C/$N" -type f | wc -l)"; continue; fi
    for REF in origin/main HEAD; do
      git -C "$C" ls-tree -r "$REF" -- "$N/" 2>/dev/null | awk '{print $3}' | sort > "$TMPD/want" 
      T=$(wc -l < "$TMPD/want"); [ "$T" -eq 0 ] && continue
      H=$(comm -12 "$TMPD/want" "$TMPD/local" | wc -l)
      echo "   GIT-OBJECTS  $N  ref=$REF  blobs_present=$H/$T"; break
    done
  done < "$NAMES"
  rm -rf "$TMPD"
done
echo "== stray copies (any dir or archive named like a target, outside the clones' tracked folders)"
find / -xdev \( -path /proc -o -path /sys -o -path '*/.git' -o -path '*/node_modules' \) -prune -o \( -type d -o -name '*.tar*' -o -name '*.tgz' -o -name '*.zip' \) -print 2>/dev/null \
 | awk -F/ 'NR==FNR{n[$1]=1;next} {b=$NF; sub(/\.(tar\.gz|tgz|tar|zip)$/,"",b); if(b in n) print}' "$NAMES" - | grep -v '/compassionism-sim-results[^/]*/[^/]*$' | head -80
echo "== other archives or SHA256SUMS files of interest"
find / -xdev -maxdepth 6 \( -path /proc -o -path /sys -o -path '*/node_modules/*' -o -path '*/.git/*' \) -prune -o \( -name 'SHA256SUMS*' -o -name 'DONE' \) -print 2>/dev/null | head -40
echo "== end"
SCRIPT
```

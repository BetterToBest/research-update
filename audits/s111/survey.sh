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

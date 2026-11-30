#!/bin/bash
# cmp_pilots.sh SCRATCH: every output file of the one-process-per-environment reruns (o3/<folder>/) against the published file of the same name
# (cmpjson.py: every value outside _meta and timing fields), and the count of ESP-detector and store-log lines per folder.
S=$1; P=$(dirname $0)
for D in $S/o3/*/; do d=$(basename $D)
  for f in $D*.json $D*.json.gz; do [ -f $f ] || continue; b=$(basename $f); echo "$d/$b | $(python3 $P/cmpjson.py $S/pub/$d/$b $f 2>/dev/null | head -1)"; done
  echo "$d | esp $(cat $D*.esp.jsonl 2>/dev/null | wc -l) | borrowed $(cat $D*.borrow.jsonl 2>/dev/null | wc -l) | commands done $(ls -A $D | grep -c '^.done')"
done

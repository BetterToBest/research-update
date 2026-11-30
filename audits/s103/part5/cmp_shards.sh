#!/bin/bash
# cmp_shards.sh SCRATCH: each finished shard-job rerun (o2/<folder>.json[.gz]) against the folder's published first shard, every row, key and seed
# (dev/tools/sample_compare.js; the first two shards, as some folders keep one seed per shard); the whole-file jobs (series, panel) with cmpjson.py. Also counts ESP-detector and store-log lines.
S=$1; T=/home/user/compassionism-simulation/dev/tools/sample_compare.js; P=$(dirname $0)
for f in $S/o2/*.done; do d=$(basename $f .done); o=$(ls $S/o2/$d.json* 2>/dev/null | head -1); p=$(ls $S/pub/$d/shard-0000.json* | head -1)
  # the job writes plain JSON under a .gz name (the old runner compressed it afterwards)
  [[ $o == *.gz ]] && ! gzip -t $o 2>/dev/null && { cp $o ${o%.gz}.plain.json; o=${o%.gz}.plain.json; }
  esp=$(cat $S/o2/$d.esp.jsonl 2>/dev/null | wc -l); bor=$(cat $S/o2/$d.borrow.jsonl 2>/dev/null | wc -l)
  case $d in panel*|x-*) r=$(python3 $P/cmpjson.py $p $o | head -1);; *) r=$(node $T $o $S/pub/$d/shard-000[01].json* | head -1);; esac
  echo "$d | $r | esp $esp | borrowed $bor"
done

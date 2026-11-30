#!/bin/bash
# shards.sh: each shard job of item 5, the first two seeds of its published range, on its own engine with the per-run reset (S103_RESET=1),
# the ESP detector and the store log on; two jobs at a time, two processes each. Output: o2/<folder>.json(.gz), .esp.jsonl, .borrow.jsonl, .log
S=$(cd $(dirname $0); pwd)
one(){ d=${1%%|*}; c=${1#*|}; c=${c%%   (*}; e=${d##*-}
  case $d in n3-*|n3x-*) sd=501-502;; s54-levers3-*) sd=51-52;; panel*|x-*) sd=1-1;; *) sd=1-2;; esac
  o=$S/o2/$d.json; [[ $c == *--gzip* ]] && o=$o.gz
  [ -f $S/o2/$d.done ] && return
  c=$(sed -e "s/--seeds=A-B/--seeds=$sd/" -e "s|--out=shard-NNNN.json|--out=$o|" -e "s/--procs=[0-9]/--procs=2/" <<<"$c")
  export S103_RESET=1 S103_ESP=$S/o2/$d.esp.jsonl S103_LOG=$S/o2/$d.borrow.jsonl
  cd $S/eng/$e || return
  t0=$SECONDS; $c > $S/o2/$d.log 2>&1; r=$?; echo "$((SECONDS-t0)) s exit $r" >> $S/o2/$d.log
  [ $r = 0 ] && touch $S/o2/$d.done
  echo "$(date +%H:%M) $d $(tail -1 $S/o2/$d.log)"; }
export -f one; export S
# cheapest first (published seconds per seed)
grep -v "^panel-merged" $S/shardcmds.txt | xargs -d '\n' -P 2 -I{} bash -c 'one "$@"' _ {}
echo ALLDONE

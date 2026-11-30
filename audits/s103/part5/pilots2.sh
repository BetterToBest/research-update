#!/bin/bash
# pilots2.sh: as pilots.sh, with P workers and a lock per command (mkdir), so two workers never run the same command.
S=$(cd $(dirname $0); pwd); P=${P:-2}
one(){ d=${1%%|*}; c=${1#*|}; e=${d##*-}; n=$(echo "$c" | md5sum | cut -c1-8); mkdir -p $S/o3/$d
  [ -f $S/o3/$d/.done.$n ] && return
  mkdir $S/o3/$d/.lock.$n 2>/dev/null || return
  c=$(sed -E "s#--out=([^ ]+)#--out=$S/o3/$d/\1#" <<<"$c")
  export S103_ESP=$S/o3/$d/$n.esp.jsonl S103_LOG=$S/o3/$d/$n.borrow.jsonl; [ $e != e03aa73 ] && export S103_RESET=1
  cd $S/eng/$e || return
  t0=$SECONDS; $c > $S/o3/$d/$n.log 2>&1; r=$?; echo "$c | $((SECONDS-t0)) s exit $r" >> $S/o3/$d/$n.log
  [ $r = 0 ] && touch $S/o3/$d/.done.$n
  echo "$(date +%H:%M) $d $(tail -1 $S/o3/$d/$n.log | cut -c1-160)"; }
export -f one; export S
xargs -d '\n' -P $P -I{} bash -c 'one "$@"' _ {} < $S/pilotcmds.txt
echo ALLDONE

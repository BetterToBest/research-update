#!/bin/bash
# pieces.sh ENGDIR OUTPREFIX PIECEFLAG "P1 P2 ..." NODEARGS...: one process per piece (the job's own --procs split, given explicitly), in parallel,
# with S103 switches taken from the environment; each piece's logs go to OUTPREFIX.<piece>.{json,log,borrow.jsonl,esp.jsonl,cmp.jsonl,trace.jsonl}
E=$1; O=$2; F=$3; Q=$4; shift 4; cd $E
for q in $Q; do
  env ${LOGV:+S103_LOG=$O.$q.borrow.jsonl} ${ESPV:+S103_ESP=$O.$q.esp.jsonl} ${CMPV:+S103_CMP=$O.$q.cmp.jsonl} ${TRV:+S103_TRACE=$O.$q.trace.jsonl} \
    node "$@" --$F=$q --out=$O.$q.json > $O.$q.log 2>&1 &
done; wait

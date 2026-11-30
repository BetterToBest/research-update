#!/bin/bash
# mk.sh COMMIT: scratch engine at COMMIT with the S103 reporting patches (store log, ESP detector, call trace, per-run reset)
set -e; C=$1; D=/tmp/claude-0/-home-user-research-update/51cadca6-ba00-5430-b889-ece9066e6aec/scratchpad/s5/eng/$C; T=/home/user/research-update/audits/s103
rm -rf $D; mkdir -p $D; cd /home/user/compassionism-simulation
git archive $C index.html harness.js package.json data dev/tools | tar -x -C $D
cp -r runner $D/runner
for p in ${ALLP:-patch.py patch_esp.py patch_trace.py ${PATCHES:-patch_reset.py}}; do python3 $T/$p $D/index.html; done
echo $D

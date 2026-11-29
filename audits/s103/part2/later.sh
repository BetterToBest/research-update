#!/bin/bash
# later.sh: after every other queue, the part S paths-only comparison on seeds 11-100 (cmp.sh, no ESP stage)
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2
while pgrep -f "s103p2/tools/(cmp|s82|f|scr).sh" > /dev/null; do sleep 15; done
$S/tools/cmp.sh 11 100

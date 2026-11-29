#!/bin/bash
# tail3.sh: after tail2.sh, the same ESP correction of part F's bound points at 20 years (seed 2 of Reference 20 years has an ESP year at point 116)
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2
while pgrep -f "s103p2/tools/(cmp|s82|f|scr|tail|tail2).sh" > /dev/null; do sleep 15; done
HZ=20 $S/tools/tail2.sh

#!/bin/bash
# tail4.sh: last, after the ESP corrections (tail.sh, tail2.sh, tail3.sh): round 2 part S paths-only comparison, seeds 11-100
S=/tmp/claude-0/-home-user-research-update/b3276753-32cb-5eca-90c3-0aa0c969de39/scratchpad/s103p2
sleep 60; while pgrep -f "s103p2/tools/(tail|tail2|tail3).sh" > /dev/null; do sleep 15; done
$S/tools/cmp.sh 11 100

"""S103 part 2: reporting-only, applied after patch.py. S103_TRACE=FILE logs every tbStudy call (its number, the number of rows, and
whether it is the outer call that sets a study-level spending rule and calls itself), so a log line's call number maps to the job's own
point or row without assuming how many calls come before the design loop."""
import sys
p = sys.argv[1]; s = open(p).read()
if 'S103_TRACE' in s: sys.exit(0)
a = "function tbStudy(cfgs, N, envP, o0, lo){ S103_CALL++;\n"; assert s.count(a) == 1
s = s.replace(a, "function tbStudy(cfgs, N, envP, o0, lo){ S103_CALL++; if (S103_TRACE) require('fs').appendFileSync(S103_TRACE, JSON.stringify({call: S103_CALL, rows: cfgs.length, outer: !!(o0 && typeof o0.sc === 'number'), lo: lo, N: N}) + '\\n');\n")
b = "var S103_FIX = "; assert s.count(b) == 1
s = s.replace(b, "var S103_TRACE = process.env.S103_TRACE || null;\nvar S103_FIX = ")
open(p, 'w').write(s)

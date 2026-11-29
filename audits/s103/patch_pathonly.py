"""S103 part 2: reporting-only, applied after patch_cmp.py. S103_PATHONLY=1: tbStudy builds each row's supply path exactly as before
(the lookup, and with S103_CMP the comparison of the borrowed and the own path) but skips the row's own run, so a whole job's lookups
are checked at a fraction of its cost. Its outputs are not results (every stored value is NaN); only the S103_CMP log is read.
Checked on seed 1 against the full job: the same lookups, in the same order, with the same verdicts."""
import sys
p = sys.argv[1]; s = open(p).read()
if 'S103_PATHONLY' in s: sys.exit(0)
a = "      try { var r = tbRun(c.p, sd, Object.assign({grp:grp}, o0 || {}, c.o || {}), FX && FX.sp ?"
assert s.count(a) == 1, a
s = s.replace(a, "      try { var r = (S103_PATHONLY ? s103Skip : tbRun)(c.p, sd, Object.assign({grp:grp}, o0 || {}, c.o || {}), FX && FX.sp ?")
b = "var S103_CMP = "; assert s.count(b) == 1
s = s.replace(b, "var S103_PATHONLY = process.env.S103_PATHONLY === '1'; function s103Skip(){ return {res: {}}; }\nvar S103_CMP = ")
open(p, 'w').write(s)

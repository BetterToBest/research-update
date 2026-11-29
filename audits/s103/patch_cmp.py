"""S103 part 2: reporting-only comparison of the borrowed and the own supply path, applied after patch.py.
S103_CMP=FILE: at every lookup that would take a path stored for other settings (the case S103_LOG names), the engine also builds the
path under the row's own settings (the v5.9.22 key), compares the two exactly, logs the result to FILE, and goes on with the borrowed
path, so the run's outputs stay as published. A lookup whose two paths are equal cannot change any value when the key is fixed."""
import sys
p = sys.argv[1]; s = open(p).read()
if 'S103_CMP' in s: sys.exit(0)
def once(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
once("var S103_FIX = ", """var S103_CMP = process.env.S103_CMP || null, S103_PEND = {}, S103_CSEEN = {};
function s103Diff(a, b){ var m = 0, n = 0;
  (function walk(x, y){ if (typeof x === 'number' && typeof y === 'number'){ if (x !== y && !(x !== x && y !== y)){ n++; var d = Math.abs(x - y)/Math.max(1e-300, Math.abs(x), Math.abs(y)); if (d > m || d !== d) m = d; } return; }
    if (x && y && typeof x === 'object' && typeof y === 'object'){ var ks = Object.keys(x).concat(Object.keys(y).filter(function(k){ return !(k in x); }));
      ks.forEach(function(k){ walk(x[k], y[k]); }); return; }
    if (x !== y){ n++; m = Infinity; } })(a, b);
  return {n: n, rel: m}; }
function s103Done(k){ var q = S103_PEND[k]; if (!q) return S3_CACHE[k]; delete S103_PEND[k];
  var own = S3_CACHE[k], bor = S3_CACHE[q.k0], eq = JSON.stringify(own) === JSON.stringify(bor), d = eq ? {n: 0, rel: 0} : s103Diff(own, bor);
  require('fs').appendFileSync(S103_CMP, JSON.stringify({w: q.w, call: q.call, row: q.row, seed: q.seed, equal: eq, nDiff: d.n, maxRel: d.rel, stored: q.stored, own: q.own}) + '\\n');
  return bor; }
var S103_FIX = """)
once("""  return S103_FIX ? k + x : k; }""", """  if (S103_CMP && !S103_FIX){ if (!(k in S103_CSEEN)) S103_CSEEN[k] = x;
    else if (S103_CSEEN[k] !== x){ S103_PEND[k + x] = {k0: k, w: where, call: S103_CALL, row: S103_ROW, seed: seed, stored: S103_CSEEN[k], own: x}; return k + x; } }
  return S103_FIX ? k + x : k; }""")
once("  k = s103Key(k, 's3', seed); if (!S3_CACHE[k]) S3_CACHE[k] = priceRun(bp, seed, {}, null).D;\n  return S3_CACHE[k];",
     "  k = s103Key(k, 's3', seed); if (!S3_CACHE[k]) S3_CACHE[k] = priceRun(bp, seed, {}, null).D;\n  return s103Done(k);")
once("  k = s103Key(k, 'tb', seed); if (S3_CACHE[k]) return S3_CACHE[k];", "  k = s103Key(k, 'tb', seed); if (S3_CACHE[k]) return s103Done(k);")
a = "REP_HOOK = sv.rh; }\n  return S3_CACHE[k];\n}"; assert s.count(a) == 1, a
s = s.replace(a, "REP_HOOK = sv.rh; }\n  return s103Done(k);\n}")
open(p, 'w').write(s)

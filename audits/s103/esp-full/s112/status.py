#!/usr/bin/env python3
"""Turn manage.py's printed progress into a short STATUS.md (step S119).

Usage:  python3 manage.py | tee /tmp/manage.out; python3 status.py /tmp/manage.out STATUS.md
Reads only the text manage.py prints. Writes nothing when the pieces-done line is
unchanged from the file already there, so the caller can commit only real progress.
Exit 0 = file written, 10 = unchanged, 2 = no progress line found.
"""
import re, sys, datetime
src, dst = sys.argv[1], sys.argv[2]
text = open(src).read()
m = re.search(r"^pieces done (\d+) of (\d+);.*$", text, re.M)
if not m:
    print("no progress line in", src); sys.exit(2)
halt = "HALT" in text
alldone = "ALL DONE" in text
rest = [l for l in text.splitlines() if l.startswith("  ") and not l.startswith("  would push") and not l.startswith("  push")]
body = [
    "# S112 status (Kaggle ESP check)",
    "",
    f"Updated {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d %H:%M} UTC by the check-in task. Source: `manage.py` output; the notebooks on Kaggle are the record.",
    "",
    f"**Pieces done: {m.group(1)} of {m.group(2)}.**" + (" ALL DONE." if alldone else "") + (" **HALT: see the check-in session's report.**" if halt else ""),
    "",
    "```",
    m.group(0),
    *rest,
    "```",
    "",
]
new = "\n".join(body)
try:
    old = open(dst).read()
    if re.search(r"Pieces done: (\d+) of", old) and re.search(r"Pieces done: (\d+) of", old).group(1) == m.group(1) and (("ALL DONE" in old) == alldone) and (("HALT" in old) == halt):
        print("unchanged"); sys.exit(10)
except FileNotFoundError:
    pass
open(dst, "w").write(new)
print("wrote", dst)

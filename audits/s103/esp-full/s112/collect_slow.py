#!/usr/bin/env python3
"""collect_slow.py OUTDIR [MAX_CALLS]: save the outputs of the finished esp-s112-* notebooks (S112) one listing at a time, resumable.
Kaggle's output endpoint refuses calls for hours after a burst (HTTP 429 with a Retry-After header), so this makes one listing per notebook,
waits out Retry-After, gives up after MAX_CALLS refused calls in a row, and skips notebooks already saved (OUTDIR/<slug>/DONE).
Saves progress.log, summary.txt, machine.txt, esp-check-result.tar.gz and state/*.json of each."""
import json, os, sys, time, urllib.request, urllib.error
API = "https://www.kaggle.com/api/v1"; USER = "bettertobestresearch"
out = sys.argv[1]; maxrefused = int(sys.argv[2]) if len(sys.argv) > 2 else 3; refused = 0
def req(url):
    return urllib.request.urlopen(urllib.request.Request(url), timeout=120)
def getj(path):
    global refused
    while True:
        try: return json.loads(req(API + path).read())
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            refused += 1; ra = int(e.headers.get("Retry-After", "60"))
            print(f"429 on {path.split('?')[0]}, Retry-After {ra} s ({refused} refused)", flush=True)
            if refused >= maxrefused: print("giving up for now"); sys.exit(2)
            time.sleep(ra + 20)
ks, page = [], 1
while True:
    got = getj(f"/kernels/list?user={USER}&pageSize=100&page={page}")
    ks += [k["ref"].split("/")[1] for k in got if k["ref"].split("/")[1].startswith("esp-s112-")]
    if len(got) < 100 or page >= 30: break
    page += 1
ks = sorted(set(ks)); print(len(ks), "notebooks"); os.makedirs(out, exist_ok=True)
for slug in ks:
    d = os.path.join(out, slug)
    if os.path.exists(d + "/DONE"): continue
    st = getj(f"/kernels/status?userName={USER}&kernelSlug={slug}").get("status", "").lower().split(".")[-1]
    if st != "complete": print(slug, st, "skipped"); continue
    o = getj(f"/kernels/output?userName={USER}&kernelSlug={slug}"); refused = 0
    os.makedirs(d + "/state", exist_ok=True); n = 0
    for x in o.get("files", []):
        name = x["fileName"]
        if name.endswith(("progress.log", "summary.txt", "machine.txt", "esp-check-result.tar.gz")) or "state/" in name:
            dest = os.path.join(d, "state" if "state/" in name else "", os.path.basename(name))
            open(dest, "wb").write(req(x["url"]).read()); n += 1
    open(d + "/DONE", "w").write(str(n)); print(slug, n, "files", flush=True); time.sleep(180)
print("all saved" if all(os.path.exists(os.path.join(out, s, "DONE")) for s in ks) else "some left")

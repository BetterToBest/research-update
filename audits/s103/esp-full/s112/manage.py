"""manage.py [--collect DIR] [--dry]: the full-seed ESP check of the round-2 screen and the supply study (S112) as Kaggle notebook slices, at most two at a time.

Kaggle holds all the state: each slice is a private notebook named esp-s112-<folder>-<from>-<to>[-r<n>], and a
finished notebook's output holds one state file per 25-seed piece (values compared, values differing, seeds with an ESP year,
seconds). Each call:
  1. reads every esp-check notebook's status and, for finished ones, their state files and progress log;
  2. stops everything (exit 3, pushes nothing) if any piece has a differing value, any parity check failed, or one range has
     failed twice with no piece saved;
  3. if fewer than two notebooks are running, pushes the next slices from the pieces neither done nor running, sized to about
     9.5 hours at the measured Kaggle pace per kind of folder (11.3-hour stop inside the notebook, Kaggle's limit is 12);
  4. prints progress; when every piece is done, prints ALL DONE and the per-folder totals (exit 0), and with --collect DIR
     writes every state file, progress log and result file there for the record.
The Kaggle token is added by the session's proxy (no key in this file)."""
import json, os, re, sys, time, urllib.request, urllib.error, subprocess, statistics
API = "https://www.kaggle.com/api/v1"; USER = "bettertobestresearch"; MAX_RUNNING = 2; TARGET = 34000; LIMIT = "11.3"
FOLDERS = "scr-s scr-f sup-ref-40 sup-adv-40 sup-str-40 sup-ref-20 sup-adv-20 sup-str-20".split()   # order: screen, supply 40-year, supply 20-year
WIDTH = {"scr": 2, "sup": 25}          # seeds per piece
STARTS = {"scr": list(range(3, 41, 2)), "sup": list(range(1, 501, 25))}   # screen seeds 3-40 (1-2 were checked), supply 1-500
SPS = {"scr-s": 1320, "scr-f": 1170, "sup-20": 240, "sup-40": 480}   # Kaggle seconds per seed, first guess (2.7 x the session machine's measured cost); replaced by the median of finished pieces
HERE = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv
COLLECT = sys.argv[sys.argv.index("--collect") + 1] if "--collect" in sys.argv else None

def get(path):
    for i in range(4):
        try: return json.loads(urllib.request.urlopen(API + path, timeout=60).read())
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and i < 3: time.sleep(20 * (i + 1)); continue
            raise
def fetch(url): return urllib.request.urlopen(url, timeout=120).read()
kind = lambda f: f if f.startswith("scr") else "sup-" + f.split("-")[2]
starts = lambda f: STARTS[f[:3]]
HI = lambda f: 40 if f.startswith("scr") else 500

ks, page = [], 1
while True:   # every page: a single page of 100 can hide notebooks and make finished pieces look unfinished
    got = get(f"/kernels/list?user={USER}&pageSize=100&page={page}")   # no search term: the search index lags behind new notebooks, so a running one can be missing from a search
    ks += [k["ref"].split("/")[1] for k in got if k["ref"].split("/")[1].startswith("esp-s112-")]
    if len(got) < 100 or page >= 30: break
    page += 1
ks = sorted(set(ks))
pat = re.compile(r"^esp-s112-(scr-[sf]|sup-(?:ref|adv|str)-(?:20|40))-(\d+)-(\d+)(?:-r(\d+))?$")
done, running, failed_empty, halt, logs, files, stat = {}, {}, {}, [], {}, {}, {}
for slug in sorted(ks):
    m = pat.match(slug)
    if not m: continue
    f, a, b = m.group(1), int(m.group(2)), int(m.group(3))
    st = get(f"/kernels/status?userName={USER}&kernelSlug={slug}").get("status", "").lower().split(".")[-1]
    stat[slug] = st
    if st in ("queued", "running"): running[slug] = (f, a, b); continue
    out = get(f"/kernels/output?userName={USER}&kernelSlug={slug}"); n = 0; files[slug] = out.get("files", [])
    for x in files[slug]:
        name = x["fileName"]
        if re.search(r"state/.+\.json$", name):
            r = json.loads(fetch(x["url"])); c = r["check"]; n += 1
            key = (re.sub(r"^s70-screen-([sf])-8b96cdd$", r"scr-\1", re.sub(r"^s82-v6-(\w+)-(\d+)-aa2a4e0$", r"sup-\1-\2", r["folder"])), r["seeds"])
            done[key] = r
            if c["differOnReached"] + c["differOnUnreached"]: halt.append(f"{slug}: {r['folder']} seeds {r['seeds']} has differing values: {c}")
        elif name.endswith("progress.log"):
            logs[slug] = fetch(x["url"]).decode()
            if "PARITY FAILED" in logs[slug]: halt.append(f"{slug}: parity failed (this Kaggle machine does not reproduce the published values)")
    stat[slug] += f" pieces={n}"
    if n == 0: failed_empty[(f, a, b)] = failed_empty.get((f, a, b), 0) + 1
for rng, k in failed_empty.items():
    if k >= 4: halt.append(f"range {rng} failed {k} times with no piece saved")

done_p = {(f, int(s.split("-")[0])) for (f, s) in done if f in FOLDERS}
busy = {(f, a) for (f, lo, hi) in running.values() for a in starts(f) if lo <= a <= hi}
remaining = [(f, a) for f in FOLDERS for a in starts(f) if (f, a) not in done_p and (f, a) not in busy]
# measured pace (Kaggle seconds per seed) per kind of folder, from finished pieces
for kd in SPS:
    xs = [r["seconds"] / WIDTH[f[:3]] for (f, s), r in done.items() if f in FOLDERS and kind(f) == kd and r["check"]["values"] > 0]
    if len(xs) >= 2: SPS[kd] = statistics.median(xs)

print(f"notebooks seen {len(ks)}; per notebook: " + "; ".join(f"{k.replace('esp-s112-','')} {v}" for k, v in sorted(stat.items())))
print(f"pieces done {len(done_p)} of {sum(len(starts(f)) for f in FOLDERS)}; running: {', '.join(running) or 'none'}; pace s/seed: " + ", ".join(f"{k} {v:.0f}" for k, v in SPS.items()))
for f in FOLDERS:
    rs = [r for (g, s), r in done.items() if g == f]
    print(f"  {f}: pieces {len(rs)}/{len(starts(f))}, values {sum(r['check']['values'] for r in rs)}, differing {sum(r['check']['differOnReached'] + r['check']['differOnUnreached'] for r in rs)}, seeds with an ESP year {sum(r['check']['reachedSeeds'] for r in rs)}")
left_h = sum(SPS[kind(f)] * WIDTH[f[:3]] for f, a in remaining + list(busy)) / 3600
print(f"  about {left_h:.0f} notebook-hours left, about {left_h / MAX_RUNNING / 24:.1f} days at {MAX_RUNNING} at a time")

if COLLECT:
    os.makedirs(COLLECT + "/state", exist_ok=True); os.makedirs(COLLECT + "/notebooks", exist_ok=True)
    for (f, s), r in sorted(done.items()): json.dump(r, open(f"{COLLECT}/state/{f}.{s}.json", "w"))
    for slug, fl in files.items():
        for x in fl:
            if x["fileName"].endswith(("progress.log", "summary.txt", "machine.txt", "esp-check-result.tar.gz")):
                d = f"{COLLECT}/notebooks/{slug}"; os.makedirs(d, exist_ok=True); open(f"{d}/{os.path.basename(x['fileName'])}", "wb").write(fetch(x["url"]))
    print("collected into", COLLECT)
if halt:
    print("HALT: nothing more is pushed.\n  " + "\n  ".join(halt)); sys.exit(3)
if not remaining and not running:
    print("ALL DONE"); sys.exit(0)

slots = MAX_RUNNING - len(running)
while slots > 0 and remaining:
    f, a = remaining[0]; n = max(1, int(TARGET // (SPS[kind(f)] * WIDTH[f[:3]]))); take = []
    for g, x in remaining:
        if g == f and x == a + WIDTH[f[:3]] * len(take) and len(take) < n: take.append((g, x))
    lo, hi = take[0][1], take[-1][1] + WIDTH[f[:3]] - 1; base = f"esp-s112-{f}-{lo}-{hi}"; slug = base; r = 1
    while slug in ks: r += 1; slug = f"{base}-r{r}"
    try: st = get(f"/kernels/status?userName={USER}&kernelSlug={slug}").get("status", "").lower().split(".")[-1]
    except urllib.error.HTTPError as e:
        if e.code not in (403, 404): raise   # Kaggle answers 403 or 404 for a notebook that does not exist
        st = ""
    if st:   # Kaggle has a notebook of this name that the list did not show (a new or running one): never push over it
        print(f"skip {slug}: exists on Kaggle with status '{st}' but was not in the list; counted as busy, read on the next run")
        remaining = [p for p in remaining if p not in take]; ks.append(slug); slots -= 1
        continue
    print(("would push " if DRY else "push ") + f"{slug} ({len(take)} pieces, about {SPS[kind(f)] * WIDTH[f[:3]] * len(take) / 3600:.1f} h)")
    if not DRY:
        print(subprocess.run([sys.executable, f"{HERE}/make.py", f"{lo}-{hi}", f, LIMIT, slug], capture_output=True, text=True).stdout.strip()[:300])
    remaining = [p for p in remaining if p not in take]; ks.append(slug); slots -= 1

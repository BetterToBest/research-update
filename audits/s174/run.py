#!/usr/bin/env python3
"""Monthly rows of prereg/2027-01-improved-housing-charter.md. HUB=<research-hub at f52b2d2> python3 run.py  -> rows.json.gz (seeds 1001-1400)."""
import gzip, json, pathlib, sys
from multiprocessing import Pool
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "s172"))
import trust_engine as E
from run_monthly import FULL, UNIT, SUR, AID15, summary

INF, GAP = .022, .03
WORLD = {"level": (0.0, 0.0), "outgrow": (INF, GAP), "same": (INF, INF)}
CHARTER = {"present": dict(), "present+interest": dict(real=.02),
           "C12": dict(real=.02, repair_cap=36, reserve_months=12, repair_months=6, paydown_months=6),
           "C9": dict(real=.02, repair_cap=36, reserve_months=9, repair_months=3, paydown_months=9),
           "C9-thin": dict(real=.02, repair_cap=36, reserve_months=9, repair_months=6, paydown_months=9)}
VALUE = {"7c": (.07, 0.0), "15c+aid": (.15, AID15), "15c": (.15, 0.0)}
SHOCK = {"calm": "none", "down": "shared"}
LEVELS = dict(exits=(.03, .05, .07, .13, .15, .20), sick_scale=(.25, .5, .75, 1.5, 2.0, 3.0), repair_scale=(.7, .8, .9, 1.1, 1.2, 1.3),
              run_scale=(.90, .95, .98, 1.02, 1.05, 1.10, 1 - 21 / E.B.RUN), fill=(.15, .25, .35, .75, 1.0))

def cfg(charter, world, shock, slow=0.0, **more):
    k = {**CHARTER[charter], **more}; gp, gc = WORLD[world]; real = k.pop("real", None)
    if real is not None: k["interest"] = (1 + gp) * (1 + real) - 1
    return {**E.BASE, **FULL, "shock": SHOCK[shock], "grow_pay": gp - slow, "grow_cost": gc, **k}

def rows():
    R = {}
    for w in ("level", "outgrow"):
        for s in SHOCK:
            for c in CHARTER:
                for v, (x, aid) in VALUE.items(): R[f"1|{c}|{w}|{s}|{v}"] = (cfg(c, w, s, cents=x), aid)
            for c in ("present+interest", "C12", "C9"):
                for v in ("7c", "15c+aid"):
                    aid = VALUE[v][1]
                    R[f"2|{c}|{w}|{s}|{v}|rental1"] = (cfg(c, w, s, cents=0.0, savings=(SUR + aid) / UNIT, acct_interest=True, fund_backs=True), aid)
                    R[f"2|{c}|{w}|{s}|{v}|rental2"] = (cfg(c, w, s, cents=0.0, savings_last=True, acct_interest=True), aid)
            for r in (0.0, .01, .03): R[f"3|C12|{w}|{s}|7c|real{100*r:.0f}"] = (cfg("C12", w, s, real=r), 0.0)
            R[f"3|C12|{w}|{s}|7c|pool"] = (cfg("C12", w, s, pool=True), 0.0)
    for w in ("same", "outgrow"):
        for s in SHOCK:
            for x in (0.0, .002, .005, .01):
                if w == "same" or x: R[f"4|C12|{w}|{s}|7c|slow{100*x:.1f}"] = (cfg("C12", w, s, slow=x), 0.0)
    for w in ("level", "outgrow"):
        for f, xs in LEVELS.items():
            for x in xs: R[f"5|C12|{w}|down|7c|{f}={x:.4f}"] = (cfg("C12", w, "down", **{f: x}), 0.0)
    return R

if __name__ == "__main__":
    todo = rows(); got = {}
    with Pool(4) as pool:
        for i, (n, (c, a)) in enumerate(todo.items()):
            got[n] = summary(pool.map(E.job, [(s, c, a) for s in range(1001, 1401)], chunksize=10)); print(i + 1, len(todo), n, flush=True)
    json.dump(got, gzip.open(HERE / "rows.json.gz", "wt"))

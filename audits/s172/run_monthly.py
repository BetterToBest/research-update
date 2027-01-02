#!/usr/bin/env python3
"""Monthly rows of prereg/2027-01-housing-improvement-levers.md. HUB=<research-hub at f52b2d2> python3 run_monthly.py [--fresh]
Writes monthly.json (seeds 1-200) or monthly-fresh.json (seeds 201-400, confirmation rows only)."""
import itertools, json, math, sys
from multiprocessing import Pool
import numpy as np
import trust_engine as E

FULL = dict(forced=.25, deaths=.10, hardship=.64, returns=.10, gradual=True)
RULE = dict(A=dict(repair_cap=36), B=dict(repair_months=6), C=dict(share_refill=True), D=dict(interest=.02), E=dict(pool=True))
def rules(s): return {k: v for x in s for k, v in RULE[x].items()}
G = dict(grow_pay=.022, grow_cost=.03); GI = dict(interest=1.022 * 1.02 - 1)
UNIT = E.B.PAY * E.B.CREDIT * (1 - E.B.VAC); SUR = E.NET - E.DEBT; AID15 = 55.6

def rows():
    R = {}
    def add(n, aid=0.0, **k): R[n] = ({**E.BASE, **FULL, **k}, aid)
    for s in ("none", "shared"):
        d = f", downturns {s}"
        for n in range(6):
            for q in itertools.combinations("ABCDE", n): add(f"Q1 rules {''.join(q) or '-'}{d}", shock=s, **rules(q))
        for p in ("", "ABCDE"): add(f"Q1 15 cents, rules {p or '-'}{d}", AID15, cents=.15, shock=s, **rules(p))
        for c, a0 in ((7, 0.0), (15, AID15)):
            for x in (25, 50, 75, 100): add(f"Q1 {c} cents, rules ABCDE, +${x}{d}", a0, cents=c / 100, extra_aid=float(x), shock=s, **rules("ABCDE"))
        for c in (9, 11, 13, 15): add(f"Q2 level dollars, rules ABCDE, {c} cents, no aid{d}", cents=c / 100, shock=s, **rules("ABCDE"))
        add(f"Q2 consistent dollars, rules -, 7 cents{d}", shock=s, **G)
        for c in (7, 10, 15, 20, 25): add(f"Q2 consistent dollars, rules ABCDE, {c} cents{d}", cents=c / 100, shock=s, **{**rules("ABCE"), **G, **GI})
        for w, g, i in (("level", {}, .02), ("consistent", G, GI["interest"])):
            for p in ("", "ABDE"):
                k = {**rules(p), **g}
                if "D" in p: k["interest"] = i
                add(f"Q3 {w} dollars, rules {p or '-'}, rental 1{d}", cents=0.0, savings=SUR / UNIT, shock=s, **k)
                add(f"Q3 {w} dollars, rules {p or '-'}, rental 2{d}", cents=0.0, savings_last=True, shock=s, **k)
                add(f"Q3 {w} dollars, rules {p or '-'}, PTH 7 cents{d}", shock=s, **k)
    for m in (6, 9, 12, 18):
        for n, k in (("PTH 7 cents", {}), ("rental 1", dict(cents=0.0, savings=SUR / UNIT)), ("rental 2", dict(cents=0.0, savings_last=True))): add(f"Q3 reserve of {m} months, {n}", shock="shared", reserve_months=m, **k)
    for n, k in {"package": {}, "5% leave a year": dict(exits=.05), "7% leave a year": dict(exits=.07), "15% leave a year": dict(exits=.15), "repairs 20% lower": dict(repair_scale=.8), "repairs 20% higher": dict(repair_scale=1.2),
                 "running costs 5% lower": dict(run_scale=.95), "running costs 10% lower": dict(run_scale=.9), "running costs 5% higher": dict(run_scale=1.05), "missed payments half": dict(sick_scale=.5), "missed payments double": dict(sick_scale=2.0),
                 "homes filled half as fast": dict(fill=.25), "homes filled half as fast again": dict(fill=.75), "200 homes a trust": dict(homes=200)}.items(): add("Q6 " + n, shock="shared", **{**rules("ABCDE"), **k})
    return R

def est(x, y):
    x, y = np.array(x, float), np.array(y, float)
    if not y.sum(): return None
    q = x.sum() / y.sum(); se = math.sqrt(((x - q * y) ** 2).sum() / max(1, len(x) - 1) / len(x)) / y.mean()
    return [round(100 * v, 1) for v in (q, max(0, q - 1.96 * se), min(1, q + 1.96 * se))]
def mean(v): v = np.array(v, float); return [round(float(v.mean())), round(1.96 * float(v.std(ddof=1)) / math.sqrt(len(v)))]
def summary(rs):
    col = lambda f: [f(r) for r in rs]
    return dict(trusts_failing_pct=est(col(lambda r: r["trusts_missed"]), col(lambda r: r["trusts"])), reserve_gone_pct=est(col(lambda r: r["reserve_gone"]), col(lambda r: r["trusts"])),
                vested_leavers_late_or_short_pct=est(col(lambda r: r["leaver"][0] - r["leaver"][1]), col(lambda r: r["leaver"][0])), transfers_settled_12_months_pct=est(col(lambda r: r["move"][1]), col(lambda r: r["move"][0])),
                claims_cut_pct=est(col(lambda r: r["leaver"][4] + r["move"][4] + r["hard"][4]), col(lambda r: r["leaver"][0] + r["move"][0] + r["hard"][0])),
                leavers_with_no_claim_pct=est(col(lambda r: r["nothing"]), col(lambda r: r["leavers"])), cash_per_leaver=mean(col(lambda r: r["cashed"] / max(1, r["leavers"]))),
                paid_per_home=mean(col(lambda r: r["s_paid"])), residents_hold_per_home=mean(col(lambda r: r["s_hold"])), trust_holds_net_per_home=mean(col(lambda r: r["s_trust"])),
                late_delay_months=(lambda l: [round(float(np.percentile(l, p))) for p in (50, 95)] if l else None)([x for r in rs for x in r["late"]]),
                net=dict(fail=[r["trusts_missed"] / r["trusts"] for r in rs], gone=[r["reserve_gone"] / r["trusts"] for r in rs], resident=[round(r["s_paid"] + r["s_hold"], 2) for r in rs], trust=[round(r["s_trust"], 2) for r in rs]))

def extra_rows():
    """Amendment 1, exploratory."""
    R = {}
    for s in ("none", "shared"):
        for w, g, i in (("level", {}, .02), ("consistent", G, GI["interest"])):
            k = {**rules("ABE"), **g, "interest": i, "shock": s}; d = f", {w} dollars, downturns {s}"
            for n, x in (("rental 1", dict(savings=SUR / UNIT)), ("rental 2", dict(savings_last=True))): R[f"X1 {n}, accounts earn interest{d}"] = ({**E.BASE, **FULL, **k, "cents": 0.0, "acct_interest": True, **x}, 0.0)
            for keep in (12, 9):
                for p in ("ADE", "ABDE"): R[f"X2 {keep} months kept, {18 - keep} used to borrow less, rules {p}{d}"] = ({**E.BASE, **FULL, **k, "repair_months": 6 if "B" in p else 0, "reserve_months": keep, "paydown_months": 18 - keep}, 0.0)
            R[f"X2 9 months kept, 9 used to borrow less, rules ADE, payment $40 lower{d}"] = ({**E.BASE, **FULL, **k, "repair_months": 0, "reserve_months": 9, "paydown_months": 9, "extra_aid": -40.0}, 0.0)
        for c in (7, 15): R[f"X3 costs rise with incomes, rules ABCDE, {c} cents, consistent dollars, downturns {s}"] = ({**E.BASE, **FULL, **rules("ABCE"), **GI, "grow_pay": .022, "grow_cost": .022, "shock": s, "cents": c / 100}, 0.0)
        for p, e, xs in (("-", {}, (75, 100, 150)), ("ABCDE", {**rules("ABCE"), **GI}, (25, 50, 75))):
            for x in xs: R[f"X4 consistent dollars, rules {p}, 7 cents, +${x}, downturns {s}"] = ({**E.BASE, **FULL, **G, **e, "shock": s, "extra_aid": float(x)}, 0.0)
    return R

if __name__ == "__main__":
    if "--extra" in sys.argv:
        part, of = (int(x) for x in sys.argv[sys.argv.index("--extra") + 1].split("/")); got = {}
        for n, (c, a) in [r for r in extra_rows().items() if r[0][:2] in sys.argv][part::of]: got[n] = summary([E.job((s, c, a)) for s in (range(201, 401) if "--fresh" in sys.argv else range(1, 201))]); print(n, got[n]["trusts_failing_pct"], flush=True)
        json.dump(got, open(f"extra{'-fresh' if '--fresh' in sys.argv else ''}-{part}{'-X4' if 'X4' in sys.argv else ''}.json", "w")); sys.exit()
    todo = rows(); fresh = "--fresh" in sys.argv; seeds = range(201, 401) if fresh else range(1, 201)
    if fresh:
        keep = json.load(open("headline_rows.json")); todo = {k: todo[k] for k in keep}
    got = {}
    with Pool(4) as pool:
        for i, (n, (c, a)) in enumerate(todo.items()): got[n] = summary(pool.map(E.job, [(s, c, a) for s in seeds], chunksize=5)); print(i + 1, len(todo), n, got[n]["trusts_failing_pct"], flush=True)
    json.dump(got, open("monthly-fresh.json" if fresh else "monthly.json", "w"))

#!/usr/bin/env python3
"""Shares, intervals and decision rules of prereg/2027-01-housing-improvement-levers.md, from monthly.json, monthly-fresh.json and yearly.json -> results.json."""
import itertools, json, math, os
import numpy as np
M = json.load(open("monthly.json")); F = json.load(open("monthly-fresh.json")) if os.path.exists("monthly-fresh.json") else {}
def parts(stem):
    r = {}
    for i in range(4):
        for f in (f"{stem}-{i}.json", f"{stem}-{i}-X4.json"):
            if os.path.exists(f): r.update(json.load(open(f)))
    return r
X, XF = parts("extra"), parts("extra-fresh")
NAMES = dict(A="repair money above 36 months goes back to the payout fund", B="six of the 18 reserve months start in the repair fund", C="surplus is shared once the reserve is two thirds full", D="reserves earn 2% above inflation", E="one repair fund for the network")
ci = lambda v, k=100: [round(k * float(x), 1) for x in (v.mean(), v.mean() - 1.96 * v.std(ddof=1) / math.sqrt(len(v)), v.mean() + 1.96 * v.std(ddof=1) / math.sqrt(len(v)))]
net = lambda src, n, k: np.array(src[n]["net"][k], float)
def shapley(key, s):
    cell = {"".join(q): net(M, f"Q1 rules {''.join(q) or '-'}, downturns {s}", key) for n in range(6) for q in itertools.combinations("ABCDE", n)}
    out = {}
    for x in "ABCDE":
        rest = [r for r in "ABCDE" if r != x]; v = 0
        for n in range(5):
            for q in itertools.combinations(rest, n): v = v + math.factorial(n) * math.factorial(4 - n) / 120 * (cell["".join(sorted(q + (x,)))] - cell["".join(q)])
        out[x] = dict(rule=NAMES[x], share_pts=ci(v), alone_pts=ci(cell[x] - cell[""]), added_last_pts=ci(cell["ABCDE"] - cell["".join(rest)]))
    tot = cell["ABCDE"] - cell[""]
    return dict(unchanged=ci(cell[""]), all_five=ci(cell["ABCDE"]), total_change=ci(tot), sum_of_alone_minus_total_pts=ci(tot - sum(cell[x] - cell[""] for x in "ABCDE")), rules=out, pairs_pts={a + b: ci(cell[a + b] - cell[a] - cell[b] + cell[""]) for a, b in itertools.combinations("ABCDE", 2)})
R = dict(Q1={s: dict(failing=shapley("fail", s), reserve_gone=shapley("gone", s)) for s in ("none", "shared")})
R["Q1"]["helps"] = {x: all(R["Q1"][s]["failing"]["rules"][x]["share_pts"][2] < 0 and R["Q1"][s]["reserve_gone"]["rules"][x]["share_pts"][0] <= 2 for s in ("none", "shared")) for x in "ABCDE"}
def duel(src, a, b): return {k: ci(net(src, a, j) - net(src, b, j), m) for k, j, m in (("residents_paid_and_held_per_home", "resident", 1), ("trust_holds_per_home", "trust", 1), ("reserve_gone_pts", "gone", 100), ("failing_pts", "fail", 100))}
pairs = []
for s in ("none", "shared"):
    for w in ("level", "consistent"):
        for p in ("-", "ABDE"): pairs += [(f"Q3 {w} dollars, rules {p}, PTH 7 cents, downturns {s}", f"Q3 {w} dollars, rules {p}, {r}, downturns {s}") for r in ("rental 1", "rental 2")]
for m in (6, 9, 12, 18): pairs += [(f"Q3 reserve of {m} months, PTH 7 cents", f"Q3 reserve of {m} months, {r}") for r in ("rental 1", "rental 2")]
R["Q3"] = {f"{a} minus {b.split(', ')[-2] if 'downturns' in b else b.split(', ')[-1]}": duel(M, a, b) for a, b in pairs}
base = "Q6 package"; R["Q6"] = {n: dict(M[n], net=None, change_in_failing_pts=ci(net(M, n, "fail") - net(M, base, "fail")), change_in_resident_money=ci(net(M, n, "resident") - net(M, base, "resident"), 1)) for n in M if n.startswith("Q6")}
R["X1 equal risk, accounts earn interest"] = {}
for w in ("level", "consistent"):
    for s in ("none", "shared"):
        for r in ("rental 1", "rental 2"):
            d = {}
            for lab, A, C in (("seeds 1-200", M, X), ("seeds 201-400", F, XF)):
                p, q = f"Q3 {w} dollars, rules ABDE, PTH 7 cents, downturns {s}", f"X1 {r}, accounts earn interest, {w} dollars, downturns {s}"
                if p in A and q in C: d[lab] = {k: ci(np.array(A[p]["net"][j], float) - np.array(C[q]["net"][j], float), m) for k, j, m in (("residents_paid_and_held_per_home", "resident", 1), ("trust_holds_per_home", "trust", 1), ("reserve_gone_pts", "gone", 100))}
            R["X1 equal risk, accounts earn interest"][f"PTH minus {r}, {w} dollars, downturns {s}"] = d
strip = lambda d: {n: {k: v for k, v in r.items() if k != "net"} for n, r in d.items()}
R["fresh_seed_check"] = {n: dict(first=M[n]["trusts_failing_pct"], fresh=F[n]["trusts_failing_pct"], inside=M[n]["trusts_failing_pct"][1] <= F[n]["trusts_failing_pct"][0] <= M[n]["trusts_failing_pct"][2]) for n in F}
R["rows_seeds_1_200"] = strip(M); R["rows_seeds_201_400"] = strip(F); R["exploratory_rows_seeds_1_200"] = strip(X); R["exploratory_rows_seeds_201_400"] = strip(XF); R["fresh_seed_check"].update({n: dict(first=X[n]["trusts_failing_pct"], fresh=XF[n]["trusts_failing_pct"], inside=X[n]["trusts_failing_pct"][1] <= XF[n]["trusts_failing_pct"][0] <= X[n]["trusts_failing_pct"][2]) for n in XF}); R["yearly"] = json.load(open("yearly.json"))
json.dump(R, open("results.json", "w"), indent=1)

#!/usr/bin/env python3
"""Decision rules of prereg/2027-01-improved-housing-charter.md: rows.json.gz -> results.json and tables.md."""
import gzip, json, math
import numpy as np
M = json.load(gzip.open("rows.json.gz")); net = lambda n, k: np.array(M[n]["net"][k], float)
ci = lambda v, k=1: [round(k * float(x), 1) for x in (v.mean(), v.mean() - 1.96 * v.std(ddof=1) / math.sqrt(len(v)), v.mean() + 1.96 * v.std(ddof=1) / math.sqrt(len(v)))]
SET = [(w, s) for w in ("level", "outgrow") for s in ("calm", "down")]; CH = ("present", "present+interest", "C12", "C9", "C9-thin"); VAL = ("7c", "15c+aid", "15c")
verdict = lambda e: "met" if e[2] <= 10 else "missed" if e[1] > 10 else "not settled"
fail = lambda n: M[n]["trusts_failing_pct"]; gone = lambda n: M[n]["reserve_gone_pct"]
diff = lambda a, b, k: ci(net(a, k) - net(b, k), 100 if k in ("fail", "gone") else 1)
R = dict(block1={}, rule2={}, rule4={}, rule5={}, rule6={}, rule7={})
for v in VAL:
    for w, s in SET:
        for c in CH:
            n, p = f"1|{c}|{w}|{s}|{v}", f"1|present|{w}|{s}|{v}"
            R["block1"][n[2:]] = dict(failing=fail(n), mark=verdict(fail(n)), reserve_gone=gone(n), change_failing=diff(n, p, "fail"), change_reserve_gone=diff(n, p, "gone"), change_failing_vs_interest_alone=diff(n, f"1|present+interest|{w}|{s}|{v}", "fail"), leavers_late=M[n]["vested_leavers_late_or_short_pct"], cash_per_leaver=M[n]["cash_per_leaver"])
    for c in CH[1:]:
        cells = {f"{w}|{s}": R["block1"][f"{c}|{w}|{s}|{v}"] for w, s in SET}
        R["rule2"][f"{c}|{v}"] = dict(better_than_present=all(x["change_failing"][2] < 0 for x in cells.values()), mark={k: x["mark"] for k, x in cells.items()}, enough_without_extra_money=all(x["mark"] == "met" for x in cells.values()), trades_building_safety=[k for k, x in cells.items() if x["change_reserve_gone"][1] > 0])
for c in ("present+interest", "C12", "C9"):
    for v in VAL[:2]:
        for w, s in SET:
            for r in ("rental1", "rental2"):
                a, b = f"1|{c}|{w}|{s}|{v}", f"2|{c}|{w}|{s}|{v}|{r}"; d = {k: diff(a, b, k) for k in ("resident", "trust", "gone")}
                hi = d["resident"][1] > 0 and d["trust"][2] >= 0 and d["gone"][1] <= 0; lo = d["resident"][2] < 0 and d["trust"][1] <= 0 and d["gone"][2] >= 0
                R["rule4"][b[2:]] = dict(d, total=ci(net(a, "resident") + net(a, "trust") - net(b, "resident") - net(b, "trust")), rental_reserve_gone=gone(b), pth_reserve_gone=gone(a), verdict="PTH better" if hi else "rental better" if lo else "neither",
                    resident_money=[round(float(net(x, "resident").mean())) for x in (a, b)], cash_per_leaver=[M[x]["cash_per_leaver"][0] for x in (a, b)])
for w, s in SET:
    row = {"2": fail(f"1|C12|{w}|{s}|7c"), **{x: fail(f"3|C12|{w}|{s}|7c|real{x}") for x in "013"}}
    R["rule5"][f"{w}|{s}"] = dict(failing_by_real_interest={k: row[k] for k in "0123"}, mark={k: verdict(row[k]) for k in "0123"}, depends_on_interest=verdict(row["0"]) != verdict(row["2"]), reserve_gone={"2": gone(f"1|C12|{w}|{s}|7c"), **{x: gone(f"3|C12|{w}|{s}|7c|real{x}") for x in "013"}}, pool_change=diff(f"3|C12|{w}|{s}|7c|pool", f"1|C12|{w}|{s}|7c", "fail"))
R["block4"] = {n[2:]: dict(failing=fail(n), mark=verdict(fail(n)), reserve_gone=gone(n)) for n in M if n[0] == "4"}
BASE = dict(exits=.10, sick_scale=1.0, repair_scale=1.0, run_scale=1.0, fill=.5)
for w in ("level", "outgrow"):
    b = f"1|C12|{w}|down|7c"; tot = lambda n: net(n, "resident") + net(n, "trust"); rows = {}
    for n in M:
        if n.startswith(f"5|C12|{w}|"): f, x = n.split("|")[-1].split("="); rows.setdefault(f, {})[float(x)] = n
    dollar = min(rows["run_scale"], key=lambda x: abs(x - (1 - 21 / 745.8333))); goal = float((tot(rows["run_scale"][dollar]) - tot(b)).mean())
    for f, d in rows.items():
        xs = sorted({**d, BASE[f]: b}.items()); F = [fail(n)[0] for _, n in xs]; T = [float((tot(n) - tot(b)).mean()) for _, n in xs]; X = [x for x, _ in xs]
        cross = lambda Y, y: [round(X[i] + (y - Y[i]) * (X[i + 1] - X[i]) / (Y[i + 1] - Y[i]), 3) for i in range(len(X) - 1) if Y[i] != Y[i + 1] and ((Y[i] - y) * (Y[i + 1] - y) < 0 or abs(Y[i + 1] - y) < 1e-6)]
        side = fail(b)[0] > 10
        R["rule6"][f"{f}|{w}"] = dict(levels={str(x): dict(failing=fail(n), reserve_gone=gone(n), gain_per_home=ci(tot(n) - tot(b))) for x, n in xs}, crosses_10pct_at=cross(F, 10) or "not reached",
            whole_interval_other_side=[x for x, n in xs if (fail(n)[2] <= 10 if side else fail(n)[1] > 10)], goal_21_dollars=round(goal), same_gain_as_21_at=cross(T, goal) or "not reached")
for v in VAL:
    d = {f"{w}|{s}": dict(failing=diff(f"1|C9|{w}|{s}|{v}", f"1|C12|{w}|{s}|{v}", "fail"), gone=diff(f"1|C9|{w}|{s}|{v}", f"1|C12|{w}|{s}|{v}", "gone")) for w, s in SET}
    R["rule7"][v] = dict(d, C9_replaces_C12=all(x["failing"][2] < 0 and x["gone"][1] <= 0 for x in d.values()))
R["after_loan"] = json.load(open("after_loan.json")); R["rows"] = {n: {k: v for k, v in r.items() if k != "net"} for n, r in M.items()}
json.dump(R, open("results.json", "w"), indent=1)
pc = lambda e: f"{e[0]:.0f}% ({e[1]:.0f}-{e[2]:.0f})"
with open("tables.md", "w") as o:
    o.write("# Every row (400 networks each, seeds 1001-1400)\n\nRow names: block | charter | prices | downturns | credit value | what changes.\n\n| Row | Trusts ever late or short | Reserve runs out | Vested leavers late or short | Cash per leaver | Residents paid and hold, per home | Trust holds, per home |\n|---|---|---|---|---|---|---|\n")
    for n, r in M.items():
        l = r["vested_leavers_late_or_short_pct"]; o.write(f"| `{n.replace('|', ' / ')}` | {pc(r['trusts_failing_pct'])} | {pc(r['reserve_gone_pct'])} | {pc(l) if l else 'none owed'} | ${r['cash_per_leaver'][0]:,} | ${net(n, 'resident').mean():,.0f} | ${net(n, 'trust').mean():,.0f} |\n")

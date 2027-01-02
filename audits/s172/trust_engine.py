"""Monthly housing-trust model with the added switches of prereg/2027-01-housing-improvement-levers.md (S172).

A copy of tools/portability_sim.py in BetterToBest/research-hub at commit f52b2d2 (functions Claim and network), with switches marked below.
All switches off = the same output as the original (check_same.py). Set HUB to a checkout of that commit.
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.environ["HUB"], "tools"))
import real_estate_ledger as L
import build_real_estate as B
import portability_sim as P
from portability_sim import REPAIRS, LOAN, DEBT, RESERVE, YEARS, MONTHS, NET

NEW = dict(repair_cap=0, repair_months=0, reserve_months=18, share_refill=False, interest=0.0, pool=False, savings_last=False,
           grow_pay=0.0, grow_cost=0.0, repair_scale=1.0, run_scale=1.0, sick_scale=1.0, exits=.10, acct_interest=False, paydown_months=0, fund_backs=False)
BASE = {**P.BASE, **NEW}
GROWS = lambda c: c["grow_cost"] or c["repair_scale"] != 1

class Claim:
    __slots__ = ("month", "asked", "left", "cut", "kind", "dest", "house", "done")
    def __init__(s, month, amount, kind, dest=None, house=None):
        s.month, s.asked, s.left, s.cut, s.kind, s.dest, s.house, s.done = month, amount, amount, False, kind, dest, house, None

def network(seed, c, aid):
    T, H = c["trusts"], c["homes"]; plan_aid = aid; aid = aid + c["extra_aid"]
    gp, gc = [(1 + c["grow_pay"]) ** y for y in range(YEARS)], [(1 + c["grow_cost"]) ** y for y in range(YEARS)]   # S172: consistent dollars
    REP = REPAIRS * c["repair_scale"]; earn = c["interest"] / 12; interest = 0.0; bucket = np.zeros(T)
    # each trust has its own stream, so the first trust is the same in networks of every size
    U = np.stack([np.random.default_rng([seed, t, 1]).random((MONTHS, H, 6)) for t in range(T)], 1)
    extra = np.random.default_rng([seed, 999])
    W = np.stack([np.random.default_rng([seed, t, 3]).random((MONTHS, H, 5)) for t in range(T)], 1)
    down_now = np.zeros((MONTHS, T), bool)
    if c["shock"] != "none":
        for t in range(T):
            r = np.random.default_rng([seed, 777] if c["shock"] == "shared" else [seed, t, 777]).random(MONTHS); m = 0
            while m < MONTHS:
                if r[m] < 1 / 96: down_now[m:m + 24, t] = True; m += 24
                else: m += 1
    aid0 = aid
    flat = {k: k in c["smooth"] for k in ("repairs", "arrears", "vacancy")}; keep = 1 - .025 * flat["arrears"] - .025 * flat["vacancy"]
    held = np.zeros(T); acct = np.zeros((T, H)); drew = np.full((T, H), -99); dormant = []; cashed = 0.0; first_bad = {}
    factor = np.array([1 + c["cost_sd"] * np.random.default_rng([seed, t, 2]).standard_normal() for t in range(T)])
    leave = 1 - (1 - c["exits"]) ** (1 / 12); recover = 1 / c["sick_months"]
    run0 = B.RUN * factor * H * c["run_scale"]; repair0 = REPAIRS * H; debt = DEBT * H; loan = LOAN
    month_cost = (B.RUN + REPAIRS) * H; raised = (month_cost + debt) * c["reserve_months"]; moved = (month_cost + debt) * c["repair_months"]
    if c["paydown_months"]: less = (month_cost + debt) * c["paydown_months"] / H; loan = LOAN - less; debt = (DEBT - B.pmt(less)) * H
    opening = raised - moved if c["repair_months"] else raised if c["reserve_months"] != 18 else RESERVE * H
    reserve = np.full(T, opening); fund = np.full(T, c["start_fund"] * H); repair = np.full(T, float(moved)); start_money = opening + moved
    worth = lambda y: np.maximum(0, ((B.PAY * (1 - B.VAC) + plan_aid) * gp[y] - B.RUN * factor * c["run_scale"] * gc[y] - REPAIRS * gc[y]) * 12 / .072) * H
    cred = np.zeros((T, H)); months = np.zeros((T, H), int); ill = np.zeros((T, H), bool); occ = np.ones((T, H), bool)
    empty = np.zeros((T, H), int); house = np.arange(T * H).reshape(T, H); next_house = T * H; offered = {}
    seek = {}                                   # household: [trust, home, month asked]
    queue = [[] for _ in range(T)]; claims = []; value = np.full(T, c["cents"]); allowance = .5 * fund; lost = 0
    low = value.copy(); gone = np.zeros(T, bool); requests = met = leavers = nothing = 0; gaps = []; flow = np.zeros((T, MONTHS))
    cash_in = np.zeros(T); cash_out = np.zeros(T)
    def depart(t, h, m, sure=False):
        nonlocal leavers, nothing, cashed, next_house
        leavers += 1
        share = 1.0 if sure else min(1.0, (months[t, h] // 12) / 5) if c["gradual"] else float(months[t, h] >= 60)
        if c["savings"] or c["savings_last"]: cashed += acct[t, h]
        elif share == 0: nothing += 1
        if share and cred[t, h] * value[t] > 0:
            k = Claim(m, cred[t, h] * value[t] * share, "leaver"); queue[t].append(k); claims.append((t, k)); flow[t, m] += k.asked
        if share < 1 and W[m, t, h, 2] < c["returns"]: dormant.append((m + 1 + int(W[m, t, h, 3] * 59), m + 60, t, cred[t, h] * (1 - share), months[t, h]))
        clear(t, h)
        if flat["vacancy"]: enter(t, h, next_house); next_house += 1
    def clear(t, h):
        cred[t, h] = 0; months[t, h] = 0; occ[t, h] = False; ill[t, h] = False; empty[t, h] = 0; house[t, h] = -1; acct[t, h] = 0; drew[t, h] = -99
    def enter(t, h, who):
        occ[t, h] = True; house[t, h] = who; empty[t, h] = 0
    for m in range(MONTHS):
        u = U[m]
        y = m // 12; PAY = B.PAY * gp[y]; run = run0 * gc[y]; repair_in = repair0 * gc[y]; aid = aid0 * gp[y]; restricted = worth(y)
        target = opening + month_cost * (c["reserve_months"] - c["repair_months"]) * (gc[y] - 1)
        paying = occ & ~ill
        rent = paying.sum(1) * PAY * keep; lost += T * H - paying.sum()
        cred += paying * (PAY * B.CREDIT * keep); months += occ
        got = np.full(T, aid * H) if c["shock"] == "none" else np.where(down_now[m], 0, aid * H + held); held = np.where(down_now[m], held + aid * H, 0)
        surplus = rent + got - run - repair_in - debt; cash_in += rent + got
        if earn:
            got_interest = earn * (np.maximum(0, reserve) + fund + repair); surplus = surplus + got_interest; cash_in += got_interest
        if c["acct_interest"]: cash_in += acct.sum(1) * earn; cash_out += acct.sum(1) * earn; acct += acct * earn   # the bank pays it into the accounts
        if c["savings"]:
            put = paying * (PAY * B.CREDIT * keep * c["savings"]); acct += put; surplus = surplus - put.sum(1); cash_out += put.sum(1)
        cost = np.full(T, repair_in) if flat["repairs"] else np.where(u[:, :, 0] < 1 / (36 * c["lump"]), -np.log(1 - u[:, :, 1]) * (REP * gc[y] if GROWS(c) else REPAIRS) * 36 * c["lump"], 0).sum(1)
        cash_out += run + debt + cost
        repair += repair_in - cost
        if c["pool"]: repair[:] = repair.sum() / T
        short = np.minimum(repair, 0); repair -= short; surplus = surplus + short
        down = np.minimum(surplus, 0); up = np.maximum(surplus, 0)
        reserve += down
        if c["fund_backs"]: x = np.minimum(np.maximum(0, fund), np.maximum(0, target - reserve)); reserve += x; fund -= x   # S174: a rental's own surplus fund tops up its reserve
        top = np.minimum(up, np.maximum(0, target - reserve))
        if c["share_refill"]: top = np.where(reserve >= target * 2 / 3, np.minimum(top, up / 2), top)
        reserve += top; spare = up - top
        if c["savings_last"]:                                                   # rental 2: what is left after the refill goes to tenants' accounts
            n = np.maximum(1, paying.sum(1)); acct += paying * (spare / n)[:, None]; cash_out += spare; spare = np.zeros(T)
        fund += spare; allowance += .5 * spare
        gone |= reserve < 0
        # losing and regaining the ability to pay
        sick = occ & ~ill & (u[:, :, 2] < (0 if flat["arrears"] else .0065 * c["sick_scale"] * (1 + 2 * down_now[m])[:, None])); well = ill & (u[:, :, 3] < recover); ill = (ill | sick) & ~well & occ
        if c["hardship"]:
            for t, h in np.argwhere(sick & (W[m, :, :, 1] < c["hardship"]) & (drew <= m - 12)):
                x = .25 * cred[t, h] * value[t]
                if x > 0:
                    k = Claim(m, x, "hardship"); queue[t].insert(sum(q.kind == "hardship" for q in queue[t]), k); claims.append((t, k)); flow[t, m] += x; cred[t, h] *= .75; drew[t, h] = m
        # homes that can be let: seekers from other trusts first, then outside applicants
        empty += ~occ
        ready = np.argwhere(~occ & (empty >= 2))
        for t, h in ready:
            taken = False
            for who, (st, sh, asked) in list(seek.items()):
                if st == t or (who, t, h, m - empty[t, h]) in offered: continue
                offered[(who, t, h, m - empty[t, h])] = 1
                if extra.random() < c["suit"]:
                    met += 1; del seek[who]
                    amount = cred[st, sh] * value[st]; stay = months[st, sh]; was_ill = ill[st, sh]; bank = acct[st, sh]; clear(st, sh); enter(t, h, who); acct[t, h] = bank; months[t, h] = stay; ill[t, h] = was_ill
                    if amount > 0:
                        k = Claim(m, amount, "move", t, who); queue[st].append(k); claims.append((st, k)); flow[st, m] += amount
                    taken = True; break
            if not taken and u[t, h, 4] < c["fill"] * (1 - .5 * down_now[m, t]):
                enter(t, h, next_house); next_house += 1
                back = next((d for d in dormant if d[2] == t and d[0] <= m < d[1]), None)
                if back: dormant.remove(back); cred[t, h] = back[3]; months[t, h] = back[4]
        # decisions to leave
        rate = leave * np.where(ill, 3, 1)
        if c["tenure"] == "early": rate = np.where(months < 36, 1 - .79 ** (1 / 12), 1 - .92 ** (1 / 12)) * np.where(ill, 3, 1)
        if c["tenure"] == "peak": rate = rate * np.where((months >= 60) & (months < 72), 2, 1)
        out = np.argwhere(occ & (u[:, :, 5] < rate * (1 + .5 * down_now[m])[:, None]))
        for t, h in out:
            who = house[t, h]
            if who in seek or months[t, h] == 0: continue
            if c["deaths"] and W[m, t, h, 0] < c["deaths"]: depart(t, h, m, True); continue
            if c["forced"] and W[m, t, h, 0] < c["deaths"] + c["forced"]: depart(t, h, m, True); continue
            if extra.random() < c["want_move"]:
                requests += 1
                if T > 1: seek[who] = [t, h, m]; continue
            depart(t, h, m)
        for who, (t, h, asked) in list(seek.items()):
            if m - asked >= 3: del seek[who]; depart(t, h, m)
        # January: one pool, every claim cut by the same share if assets fall short, then the new value
        if m % 12 == 0 and m and c["repair_cap"]:
            over = np.maximum(0, repair - c["repair_cap"] * repair_in); repair -= over
            top = np.minimum(over, np.maximum(0, target - reserve)); reserve += top; spare = over - top
            if c["savings_last"]: n = np.maximum(1, occ.sum(1)); acct += occ * (spare / n)[:, None]; cash_out += spare
            else: fund += spare
        if m % 12 == 0 and m:
            for t in range(T):
                owed = sum(k.left for k in queue[t]); want = cred[t].sum() * c["cents"] + owed
                have = restricted[t] + fund[t] + repair[t] - max(0, L.bal(loan, m, B.RATE)) * H + min(0, reserve[t])
                f = 1.0 if have >= want or want <= 0 else max(0, have) / want
                if f < 1:
                    for k in queue[t]: k.left *= f; k.cut = True; first_bad.setdefault(t, m)
                value[t] = c["cents"] * f
            low = np.minimum(low, value); allowance = .5 * fund; gaps.append(float(value.max() - value.min()))
        for t in range(T):
            while queue[t] and min(fund[t], allowance[t]) > .005:
                k = queue[t][0]; x = min(k.left, fund[t], allowance[t]); k.left -= x; fund[t] -= x; allowance[t] -= x
                if k.kind == "move" and (at := np.argwhere(house[k.dest] == k.house)).size:
                    h = at[0][0]; fund[k.dest] += x; allowance[k.dest] += .5 * x
                    if value[k.dest] > 0: cred[k.dest, h] += x / value[k.dest]
                else: cash_out[t] += x; cashed += x                 # the household left before settlement: the cash goes to it
                if k.left < .005:
                    k.done = m; queue[t].pop(0)
                    if m - k.month > 12: first_bad[t] = min(first_bad.get(t, m), m)
            for k in queue[t]:
                if m - k.month > 12: first_bad[t] = min(first_bad.get(t, m), m)
    assert abs((cash_in - cash_out).sum() + start_money * T + c["start_fund"] * H * T - (reserve + fund + repair).sum()) < 1, "cash does not reconcile"
    old = [(t, k) for t, k in claims if k.month < MONTHS - 12]
    good = lambda k: k.done is not None and k.done - k.month <= 12 and not k.cut
    late = [k.done - k.month for _, k in old if k.done is not None and k.done - k.month > 12]
    bad = {t for t, k in old if not good(k)} | {t for t, k in claims if k.cut}
    roll = np.array([[flow[t, i:i + 12].sum() for i in range(0, MONTHS - 11)] for t in range(T)]).max(1) / H
    wait = [((k.done if k.done is not None else MONTHS) - k.month) for _, k in old]
    def group(kind):
        K = [k for _, k in old if k.kind == kind]; return [len(K), sum(map(good, K)), sum(k.asked for k in K), sum(k.asked for k in K if good(k)), sum(k.cut for k in K)]
    homes_ = T * H; owed_end = sum(k.left for q in queue for k in q); hold = float((cred * value[:, None]).sum() + owed_end + acct.sum())
    trust_end = float((reserve + fund + repair).sum() - (cred * value[:, None]).sum() - owed_end)
    return dict(s_paid=cashed / homes_, s_hold=hold / homes_, s_trust=trust_end / homes_, requests=requests, met=met, move=group("move"), leaver=group("leaver"), trusts_missed=len(bad), trusts=T, reserve_gone=int(gone.sum()), below_target=int((low < c["cents"] - 1e-9).sum()),
                low=float(low.min()), leavers=leavers, nothing=nothing, wait=max(wait, default=0), roll=roll.tolist(), gap=max(gaps) if T > 1 else 0.0, lost=int(lost), home_months=T * H * MONTHS, first=sorted(first_bad.get(t, MONTHS) for t in bad), late=late, hard=group("hardship"), cashed=cashed,
                fund=float(fund.mean() / H), shocks=int(down_now.sum()))

def job(a): return network(*a)

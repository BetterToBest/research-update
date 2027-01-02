#!/usr/bin/env python3
"""Yearly-ledger and arithmetic parts (Q2 sweep, Q4, Q5, break-even of Q6) of prereg/2027-01-housing-improvement-levers.md.
HUB=<research-hub at f52b2d2> python3 yearly.py  -> yearly.json. No random numbers."""
import itertools, json, os, sys
sys.path.insert(0, os.path.join(os.environ["HUB"], "tools"))
import real_estate_ledger as L
import build_real_estate as B
REP = B.SOURCED["capital_needs_year"] / 12
LOAN, NET = B.size(B.PRICE, B.PAY, res=REP); GRANT = B.PRICE - LOAN; UNIT = B.PAY * B.CREDIT * (1 - B.VAC)
REAL = .02
def go(cents, g=0.0, gap=0.0, rate=B.RATE, repairs=REP, interest=True, cut=0.0, **kw):
    """Same grant in every case, so the loan is $44,342. Payments grow g - cut, costs g + gap; the reserve target rises with costs (top-ups are paid out of the surplus)."""
    gc = g + gap if g or gap else 0.0
    base = (B.RUN + repairs) * 18
    top = {y: dict(cost=base * ((1 + gc) ** (y - 1) - (1 + gc) ** (y - 2))) for y in range(2, 31)} if gc else {}
    return L.run(**{**B.SH, "repairs": repairs, "loan": LOAN, "rate": rate, "refi_years": (), "graduated": True, "cents": cents, "grow_pay": g - cut, "grow_cost": gc, "shocks": top,
                    "fund_rate": ((1 + g) * (1 + REAL) - 1) if interest else 0.0, **kw})
good = lambda r: not (r["breach"] or r["cut"] > 0 or r["reserve_gone"])
def highest(ok, lo, hi, n=18):
    if not ok(lo): return None
    if ok(hi): return hi
    for _ in range(n):
        m = (lo + hi) / 2
        if ok(m): lo = m
        else: hi = m
    return lo
def today(cents, g, years): return round(sum(B.PAY * B.CREDIT * 12 * (1 + g) ** k for k in range(years)) * cents / (1 + g) ** years)
out = {"budget": dict(loan=round(LOAN), grant=round(GRANT), surplus_month=round(NET - B.pmt(LOAN), 1), surplus_cents=round(100 * (NET - B.pmt(LOAN)) / UNIT, 1), reserve=round((B.RUN + REP + B.pmt(LOAN)) * 18), interest_month_at_2pct=round((B.RUN + REP + B.pmt(LOAN)) * 18 * .02 / 12, 1))}
Q2 = {}
for g, gap, rate, rep in itertools.product((0.0, .022, .03), (-.005, 0.0, .005, .008, .01, .015), (.05, .06, .072), (40.0, 150.0, REP)):
    c = highest(lambda x: good(go(x, g, gap, rate, rep)), .001, 1.5)
    x = highest(lambda q: good(go(.07, g, gap, rate, rep, cut=q)), 0.0, .05)
    Q2[f"incomes {100*g:.1f}%, costs {100*gap:+.1f} pts, loan {100*rate:.1f}%, repairs ${rep:.0f}"] = dict(highest_cents=None if c is None else round(100 * c, 1), after_10_years_today=None if c is None else today(c, g, 10), after_20_years_today=None if c is None else today(c, g, 20),
        payment_growth_cut_pts=None if x is None else round(100 * x, 2), payment_share_of_income_year_10_20_30=None if x is None else [round(30 * ((1 + g - x) / (1 + g)) ** n, 1) for n in (10, 20, 30)])
out["Q2"] = Q2
out["Q2_paper_basis_no_interest"] = round(100 * highest(lambda x: good(go(x, interest=False)), .001, 1.5), 1)
# Q4: the payment that carries the home and sets aside 7 cents for every credit
def payment(run=B.RUN, rep=REP, rate=B.RATE, n=360, vac=B.VAC, grant=GRANT, interest=0.0):
    debt = B.pmt(B.PRICE - grant, rate, n); reserve = (run + rep + debt) * 18
    return (run + rep + debt - reserve * interest / 12) / ((1 - vac) * (1 - .07 * B.CREDIT))
lev = {"loan rate 6%": dict(rate=.06), "loan rate 5%": dict(rate=.05), "40-year loan": dict(n=480), "property tax exemption (running costs 25% lower)": dict(run=B.RUN * .75), "running costs 10% lower": dict(run=B.RUN * .9), "repairs at $150": dict(rep=150.0),
       "empty homes and missed payments 3%": dict(vac=.03), "reserves earn 2% real": dict(interest=.02), "$10,000 more grant": dict(grant=GRANT + 10_000)}
p0 = payment(); single = {k: round(payment(**v) - p0) for k, v in lev.items()}
allk = dict(rate=.05, n=480, run=B.RUN * .75 * .9, rep=150.0, vac=.03, interest=.02, grant=GRANT + 10_000); used = [k for k in lev if k != "loan rate 6%"]
inc = B.PAY / .30
out["Q4"] = dict(base_payment=round(p0), share_of_median_renter_income_pct=round(100 * p0 / inc, 1), change_a_month=single, all_together=round(payment(**allk)), all_together_change=round(payment(**allk) - p0), sum_of_single=sum(single[k] for k in used), share_all_pct=round(100 * payment(**allk) / inc, 1),
                 no_tax_exemption_or_extra_grant=round(payment(**{**allk, "run": B.RUN * .9, "grant": GRANT})),
                 after_loan_repaid=dict(now=round(p0), then=round((B.RUN + REP) / ((1 - B.VAC) * (1 - .07 * B.CREDIT)))), after_loan_repaid_40_dollar_budget=dict(now=round(B.PAY), then=round((B.RUN + 40) / ((1 - B.VAC) * (1 - .07 * B.CREDIT)))))
# Q5
C = {c["name"]: c for c in B.cities()}["Cleveland city, Ohio"]; pay = C["at_30pct_of_income"]["payment"]
def saved(rent, payment_, r, years, d=.03): return round(sum(12 * (rent * (1 + r) ** k - payment_) / (1 + d) ** (k + .5) for k in range(years)))
H = {}
for who, rent in (("recent movers' rent $%d" % C["rent_moved_2023_on"], C["rent_moved_2023_on"]), ("three-bedroom rent $%d" % C["rent_3br"], C["rent_3br"]), ("long tenants' rent $%d" % C["rent_moved_2010_2019"], C["rent_moved_2010_2019"])):
    H[who] = {f"{100*r:+.1f} pts": {str(n): saved(rent, pay, r, n) for n in (5, 10, 20, 30)} for r in (-.01, 0.0, .008, .01, .02)}
us = dict(payment=round(B.PAY), rent=1557); Hn = {f"{100*r:+.1f} pts": {str(n): saved(us["rent"], B.PAY, r, n) for n in (5, 10, 20, 30)} for r in (-.01, 0.0, .008, .01, .02)}
run0 = C["owner_cost_no_mortgage"] + B.ASSUMED["routine_repairs_month"] + B.ASSUMED["management_month"]; up = C["price"] + (run0 + REP) * 18
def per_year(years, rent_gap, cost_gap, d=.03, cents_aid=26.0, rehab=0.0):
    ann = sum(1 / (1 + d) ** (k + .5) for k in range(years))
    short = lambda k: max(0.0, (run0 + REP) * (1 + cost_gap) ** k - pay * (1 - B.VAC)) + cents_aid
    home = (up + rehab + sum(12 * short(k) / (1 + d) ** (k + .5) for k in range(years))) / (ann * (1 - B.VAC))
    help_ = sum(1.1 * 12 * max(0, C["rent_moved_2023_on"] * (1 + rent_gap) ** k - pay) / (1 + d) ** (k + .5) for k in range(years)) / ann
    return dict(pth_home=round(home), rent_help=round(help_))
out["Q5"] = dict(cleveland_payment=pay, cleveland_saving_today=H, national=us, national_saving_today=Hn,
                 public_cost_per_household_year={f"{y} years, rents {100*rg:+.1f}, running costs {100*cg:+.1f} pts, discount {100*d:.0f}%": per_year(y, rg, cg, d) for d in (.03, .02) for y in (30, 45, 60) for rg, cg in ((0, 0), (.008, 0), (.008, .008), (.02, 0), (.02, .008))})
# Q6: monthly saving PTH alone would need for a 25% cash lead at equal public cost (the paper's $40-repairs equal-cost table, fixed five-year wait, and a fifth a year)
run = lambda **kw: L.run(**{**B.SH, **kw}); pv = B.pv; UN = B.PAY * B.CREDIT * (1 - B.VAC); sur = (B.NET - B.DEBT) / UN; rv = B.NET * 12 / .072; ann30 = pv([1 - B.VAC] * 30, .03)
def cost(r, aid):
    e = r["rows"][-1]; kept = rv + e["operating_reserve"] + e["payout_fund"] + e["repair_reserve"] - e["loan"] - e["current_vested_claims"] - e["current_unvested_claims"] - e["queued_claims"]
    return (B.GRANT + r["opening_reserve"] + pv([aid * 12] * 30, .03) - kept / 1.03 ** 30) / ann30
sav = lambda a: run(cents=sur + a / UN, protected=sur + a / UN, wait=0, refi_years=(), aid=a, loan=B.LOAN); avg = lambda r: r["paid_total"] / r["leavers"]
aid15 = B.bisect(lambda a: not (lambda r: r["breach"] or r["cut"] > 0)(run(cents=.15, refi_years=(), aid=a, loan=B.LOAN)), 0, 300); P15 = run(cents=.15, refi_years=(), aid=aid15, loan=B.LOAN)
def lead(x):
    """PTH alone runs x dollars a month cheaper, so it needs x less aid for the same payouts; the rental's aid is then set to the same lower public cost."""
    goal = cost(P15, aid15) - x * pv([12] * 30, .03) / ann30; a = B.bisect(lambda q: cost(sav(q), q) >= goal, -70, 400); return 100 * (avg(P15) / avg(sav(a)) - 1)
out["Q6_cash_lead_pct_by_monthly_saving"] = {str(x): round(lead(x), 1) for x in (0, 5, 10, 15, 20, 25, 30, 40)}
out["Q6_saving_needed_for_25pct"] = round(B.bisect(lambda x: lead(x) >= 25, 0, 60), 1); out["Q6_as_share_of_running_costs_pct"] = round(100 * out["Q6_saving_needed_for_25pct"] / B.RUN, 1)
json.dump(out, open("yearly.json", "w"), indent=1)

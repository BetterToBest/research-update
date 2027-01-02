#!/usr/bin/env python3
"""Payment that carries the home, before and after the loan is repaid (arithmetic part of prereg/2027-01-improved-housing-charter.md).
HUB=<research-hub at f52b2d2> python3 after_loan.py  -> after_loan.json. Today's dollars: nominal amounts divided by income growth."""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "s172"))
import trust_engine as E
B, INF = E.B, .022
COST = B.RUN + E.REPAIRS; MONTH = COST + E.DEBT; INCOME = B.PAY / .30
C = {"present rules": dict(loan=E.LOAN, kept=18, real=0.0), "C12": dict(loan=E.LOAN - 6 * MONTH, kept=12, real=.02),
     "C9": dict(loan=E.LOAN - 9 * MONTH, kept=9, real=.02)}
def need(c, year, gap, inf):
    """year 1 is the first. Payments must cover costs, the loan, 7 cents a credit and the reserve's growth with costs, less what the reserve earns."""
    up = ((1 + gap + inf) / (1 + inf)) ** (year - 1); debt = B.pmt(c["loan"]) / (1 + inf) ** (year - 1) if year <= 30 else 0.0
    earned = (1 + c["real"]) * (1 + inf) - 1 if c["real"] else 0.0
    kept = c["kept"] * MONTH * up; net = kept * ((earned - (inf + gap)) / (1 + inf)) / 12
    return (COST * up + debt - net) / ((1 - B.VAC) * (1 - .07 * B.CREDIT))
out = {}
for name, c in C.items():
    for lab, inf, gap in (("level prices", 0.0, 0.0), ("costs rise with incomes", INF, 0.0), ("costs 0.4 points faster", INF, .004), ("costs 0.8 points faster", INF, .008)):
        out[f"{name}, {lab}"] = {str(y): dict(payment=round(need(c, y, gap, inf)), share_of_income_pct=round(100 * need(c, y, gap, inf) / INCOME, 1)) for y in (1, 10, 20, 30, 31, 45)}
out["loan"] = {n: dict(loan=round(c["loan"]), monthly=round(B.pmt(c["loan"]), 1)) for n, c in C.items()}; out["charged"] = dict(payment=round(B.PAY), income=round(INCOME))
json.dump(out, open(HERE / "after_loan.json", "w"), indent=1)
for k, v in out.items(): print(k, v)

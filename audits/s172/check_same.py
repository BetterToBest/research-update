"""With every new switch off the copied engine must equal the pinned original. Run: HUB=... python3 check_same.py"""
from multiprocessing import Pool
import trust_engine as E, portability_sim as P, trust_risk_sim as R
def one(a):
    s, c, aid = a; x, y = P.network(s, c, aid), E.network(s, {**E.BASE, **c}, aid)
    return all(x[k] == y[k] for k in x)
if __name__ == "__main__":
    rows, _ = R.rows(); jobs = [(s, c, aid) for c, aid in rows.values() for s in (1, 2)] + [(s, c, aid) for c, aid in P.rows().values() for s in (3,)]
    with Pool(4) as p: out = p.map(one, jobs)
    print(f"{sum(out)} of {len(out)} runs identical over {len(rows) + len(P.rows())} rows"); assert all(out)

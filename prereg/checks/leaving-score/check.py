#!/usr/bin/env python3
"""Does a score of what leaving a job costs match the hardship that follows? US SIPP, job endings 2018-2024.

  python3 check.py prep  DATA_DIR              build people, incomes and replacement-income paths (opens no hardship answer)
  python3 check.py test  DATA_DIR              test the code on made-up hardship answers (opens no real one)
  python3 check.py run   DATA_DIR OUT.json     the check itself, on the real answers

Plan: prereg/2026-12-leaving-score-check.md. Files come from fetch.sh. Needs numpy and pandas.
In this file "year" (ly) is the calendar year a job ended. The file named <ly> covers the year before, and <ly>+1 covers ly itself."""
import sys, os, json, multiprocessing
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor as _Pool

def ProcessPoolExecutor(n): return _Pool(n, mp_context=multiprocessing.get_context('fork'))      # workers share the data already in memory

HERE = os.path.dirname(os.path.abspath(__file__)); K = ['SPANEL', 'SSUID', 'PNUM']
NORMAL, PANDEMIC = (2018, 2019, 2022, 2023, 2024), (2020, 2021)
LOST, LEFT = (1, 2, 3, 4, 5, 6), (8, 9, 11, 12, 13, 14, 16)   # main reason a job ended; 7 another job, 10 retired, 15 school
REPS, SEED, SMALLEST = 2000, 20261224, 0.10
J = range(1, 8)

# ---------------------------------------------------------------- people, incomes and paths (no hardship answers)
def read(d, kind, y): return pd.read_csv(f'{d}/{kind}{y}.gz', sep='|', dtype={'SSUID': str, 'ssuid': str}, low_memory=False).rename(columns=str.upper)

def budget(p, ref, inp):
    """Yearly official basics budget for the household, by tenure and size."""
    kids = p.RHNUMU18.fillna(0).to_numpy(); ad = np.maximum(p.RHNUMPER.to_numpy() - kids, 1)
    size = np.where(kids == 0, np.where(ad <= 2, ad ** .5, ad ** .7), np.where(ad == 1, (ad + .8 + .5 * (kids - 1)) ** .7, (ad + .5 * kids) ** .7)) / 3 ** .7
    own, debt = (p.ETENURE == 1).to_numpy(), (p.TRENTMORT.fillna(0) > 0).to_numpy(); b = inp['budget']; r = str(ref)
    return np.where(own & debt, b['Owners with mortgages'][r], np.where(own, b['Owners without mortgages'][r], b['Renters'][r])) * size

def prep(d):
    inp = json.load(open(f'{HERE}/inputs.json')); M = {y: read(d, 'main', y) for y in range(2018, 2026)}
    jobs = {}
    for y in range(2019, 2026):
        t = []
        for j in J:
            x = M[y].loc[M[y][f'EJB{j}_JOBID'].notna(), K + [f'EJB{j}_JOBID', f'EJB{j}_EMONTH', f'EJB{j}_RSEND']]; x.columns = K + ['jid', 'emonth', 'reason']; t.append(x)
        jobs[y] = pd.concat(t).drop_duplicates(K + ['jid'], keep='last')
    out = []
    for ly in range(2018, 2025):
        f = M[ly]; p = f[(f.MONTHCODE == 12) & f.TAGE.between(25, 59) & (f.SWAVE < 4) & (f.SPANEL != 2019)].copy()
        pay = np.stack([np.where(p[f'EJB{j}_JBORSE'] == 1, p[f'TJB{j}_MSUM'].fillna(0), -1) for j in J], 1); b = pay.argmax(1); n = np.arange(len(p))
        p['jid'] = np.stack([p[f'EJB{j}_JOBID'].fillna(-1) for j in J], 1)[n, b]; em = np.stack([p[f'EJB{j}_EMONTH'].fillna(-1) for j in J], 1)[n, b]
        p['slot'] = b + 1; p = p[(pay.max(1) > 0) & (em == 12)].copy(); p['ly'] = ly
        # savings figures the Census Bureau filled in, for anyone in the household
        flags = [c for c in f if c[0] == 'A' and c.endswith('VAL')]; dec = f[f.MONTHCODE == 12]
        filled = dec[flags].isin([2, 3, 4, 5, 6]).any(axis=1).groupby([dec.SSUID, dec.SPANEL, dec.SHHADID]).any().rename('savings_filled')
        p = p.merge(filled, left_on=['SSUID', 'SPANEL', 'SHHADID'], right_index=True, how='left')
        # October to December: pay from the main job, other household income, the person's other pay, unemployment benefit
        q = f[f.MONTHCODE >= 10].merge(p[K + ['jid', 'slot']], on=K)      # a job without an ID number is read from its own column
        q['mp'] = sum(np.where((q[f'EJB{j}_JOBID'] == q.jid) | ((q.jid == -1) & (q.slot == j)), q[f'TJB{j}_MSUM'].fillna(0), 0) for j in J)
        q['rest'] = q.THTOTINC.fillna(0) - q.mp; q['own'] = q.TPEARN.fillna(0) - q.mp; q['uc'] = q.TUC1AMT.fillna(0); q['pos'] = q.mp.where(q.mp > 0)
        g = q.groupby(K)[['pos', 'rest', 'own', 'uc']].mean().rename(columns={'pos': 'P', 'rest': 'N', 'own': 'O', 'uc': 'UC'}); g['N'] = g.N.clip(lower=0)
        p = p.merge(g, left_on=K, right_index=True, how='left')
        p['C'] = budget(p, ly - 1, inp) / 12; p['rel_pay'] = p.P / (inp['budget']['Renters'][str(ly - 1)] / 12)
        food = inp['food'][str(ly - 1)]['Monthly'] / 4; hn = p.RHNUMPER.to_numpy(); adj = np.select([hn == 1, hn == 2, hn == 3, hn == 4, hn <= 6], [1.2, 1.1, 1.05, 1., .95], .9)
        p['C_own'] = p.TRENTMORT.fillna(0) + p.TUTILS.fillna(0) + food * hn * adj
        p['L'] = p.THVAL_BANK.fillna(0).clip(lower=0); p['L_wide'] = p.L + p.THVAL_STMF.fillna(0).clip(lower=0) + p.THVAL_BOND.fillna(0).clip(lower=0)
        # what happened to the job the next year
        nx = M[ly + 1]; dn = nx[nx.MONTHCODE == 12][K].assign(seen=True); jan = nx[nx.MONTHCODE == 1][K + ['RMESR']].rename(columns={'RMESR': 'jan'})
        p = p.merge(dn, on=K, how='left').merge(jan, on=K, how='left').merge(jobs[ly + 1], on=K + ['jid'], how='left', indicator='link')
        p['seen'] = p.seen.eq(True)
        if ly + 2 <= 2025: p = p.merge(M[ly + 2].query('MONTHCODE==12')[K].assign(seen2=True), on=K, how='left'); p['seen2'] = p.seen2.eq(True)
        else: p['seen2'] = False
        kind = np.select([p.reason.isin(LOST), p.reason.isin(LEFT), p.reason.notna()], ['lost', 'left', 'out'], '')
        p['kind'] = kind; linked = (p.link == 'both') & p.seen
        p['status'] = np.select([linked & p.kind.isin(['lost', 'left']) & (p.emonth <= 6), linked & p.kind.isin(['lost', 'left']), linked & (p.kind == 'out'), linked & (p.emonth == 12), p.seen & (p.link != 'both') & p.jan.isin([6, 7, 8])],
                                ['early', 'late', 'out', 'kept', 'unlinked'], 'other')
        # replacement income after an early ending: new pay plus unemployment benefit, as a share of the old pay, months 1 to 12
        path = np.full((len(p), 12), np.nan); inc = np.full((len(p), 12), np.nan); p = p.reset_index(drop=True); e = p[p.status.isin(['early'])]
        for k in (1, 2):
            if ly + k > 2025: continue
            z = e[K + ['emonth', 'P', 'O', 'UC']].assign(i=e.index).merge(M[ly + k][K + ['MONTHCODE', 'TPEARN', 'TUC1AMT', 'THTOTINC']], on=K); m = (z.MONTHCODE + 12 * (k - 1) - z.emonth).astype(int); ok = m.between(1, 12)
            r = ((z.TPEARN.fillna(0) - z.O).clip(lower=0) + (z.TUC1AMT.fillna(0) - z.UC).clip(lower=0)) / z.P
            path[z.i[ok], m[ok] - 1] = r[ok].clip(0, 3)
            if k == 1: inc[z.i[ok], m[ok] - 1] = z.THTOTINC[ok].clip(lower=0)
        p['months_seen'] = np.isfinite(path).sum(1); path = pd.DataFrame(path).ffill(axis=1).to_numpy()
        for m in range(12): p[f'r{m}'], p[f'i{m}'] = path[:, m], inc[:, m]
        out.append(p[K + ['ly', 'WPFINWGT', 'TAGE', 'ETENURE', 'P', 'N', 'C', 'C_own', 'L', 'L_wide', 'rel_pay', 'savings_filled', 'seen', 'seen2', 'status', 'kind', 'emonth', 'months_seen'] + [f'r{m}' for m in range(12)] + [f'i{m}' for m in range(12)]])
    a = pd.concat(out, ignore_index=True); a['hh'] = pd.factorize(a.SPANEL.astype(str) + a.SSUID)[0]; a.to_pickle(f'{d}/people.pkl')
    print('people with a December job, followed panels:', len(a), '| seen the next year', round(a.seen.mean(), 3))
    print(a[a.ly.isin(NORMAL)].status.value_counts().to_dict(), '| 2020-21:', a[a.ly.isin(PANDEMIC)].status.value_counts().to_dict())
    return a

# ---------------------------------------------------------------- the score
def score_block(a):
    """Full days of basics that leaving would leave uncovered in a year, for each person (row) and each borrowed path (column)."""
    n, p, l, R = a; U = np.zeros((len(n), len(R)), np.float32); s0 = l.copy(); a0 = n + p; s = np.repeat(l[:, None], len(R), 1)
    for t in range(365):                                    # in units of one day's basics: income of the day first, then savings; left-over cash is saved
        av0 = a0 + s0; u0 = np.maximum(1 - av0, 0); s0 = np.maximum(av0 - 1, 0)
        av = n[:, None] + p[:, None] * R[None, :, t * 12 // 365] + s; U += np.maximum(np.maximum(1 - av, 0) - u0[:, None], 0); s = np.maximum(av - 1, 0)
    return U

def h0_days(n, p, l):
    a0, s, h = n + p, l.copy(), np.zeros(len(n))
    for t in range(365): av = a0 + s; h += np.maximum(1 - av, 0); s = np.maximum(av - 1, 0)
    return h

class Scores:
    """Holds person-by-path scores, so that redrawing households only needs new averages."""
    def __init__(s, people, donors, pool, scale=1., cost='C', save='L', tax=0.):
        C = people[cost].to_numpy() * scale; n = (people.N.to_numpy() * (1 - tax) / C).astype(np.float32); p = (people.P.to_numpy() * (1 - tax) / C).astype(np.float32); l = (people[save].to_numpy() / (C * 12 / 365)).astype(np.float32)
        s.n = len(people); s.h0 = h0_days(n, p, l); s.parts = []; todo = []; young = (people.TAGE < 40).to_numpy(); rel = people.rel_pay.to_numpy(); hh = people.hh.to_numpy(); need = n < 1
        for g in ('lost', 'left'):
            dg = donors[donors.kind == g]; cut = np.quantile(dg.rel_pay, [1 / 3, 2 / 3]); dt = np.digitize(dg.rel_pay, cut); pt = np.digitize(rel, cut); dy = (dg.TAGE < 40).to_numpy(); R = dg[[f'r{m}' for m in range(12)]].to_numpy(np.float32)
            for q in range(3):
                for y in (False, True):
                    di = np.where((dt == q) & (dy == y))[0]; pi = np.where((pt == q) & (young == y) & need)[0]
                    for c in np.array_split(pi, max(1, len(pi) // 400)):
                        if len(c): todo.append((g, c, dg.hh.to_numpy()[di], (n[c], p[c], l[c], R[di])))
        for (g, c, dh, _), U in zip(todo, pool.map(score_block, [t[3] for t in todo], chunksize=1)): own = hh[c][:, None] == dh[None, :]; s.parts.append((g, c, dh, np.where(own, 0, U), (~own).astype(np.float32)))
    def mean(s, share, mult=None):
        """share: weight on 'lost' paths for each person (1 or 0 when the kind of ending is known). mult: how often each household is drawn."""
        out = np.zeros(s.n)
        for g, c, dh, U, ok in s.parts:
            w = np.ones(len(dh), np.float32) if mult is None else mult[dh].astype(np.float32); z = share[c] if g == 'lost' else 1 - share[c]
            if z.any(): out[c] += z * (U @ w) / np.maximum(ok @ w, 1e-9)
        return out

# ---------------------------------------------------------------- estimates
band = lambda u: np.where(u < 1, 0, np.where(u < 30, 1, 2))
def wls(X, y, w): W = X * w[:, None]; return np.linalg.lstsq(X.T @ W, W.T @ y, rcond=None)[0]
def design(first, prior, h0, ly, years): return np.column_stack([np.ones(len(prior))] + first + [prior, h0 >= 1, h0 / 365] + [ly == k for k in years[1:]]).astype(float)
def auc(s, y, w):
    o = np.argsort(s, kind='stable'); s, y, w = s[o], y[o], w[o]; _, inv = np.unique(s, return_inverse=True); neg = np.bincount(inv, w * (1 - y)); pos = np.bincount(inv, w * y)
    return float((pos * (np.cumsum(neg) - neg / 2)).sum() / (pos.sum() * neg.sum()))

class Problem:
    """One version of the check. risk: everyone with a December job. ended, kept: rows of it. y, prior: hardship (0/1, nan when not reported)."""
    def __init__(s, risk, ended, kept, y, prior, donors, pool, years, only=None, weights='full', extra=None, **kw):
        s.risk, s.years, s.weights, s.only = risk, years, weights, only; s.nh = int(max(risk.hh.max(), donors.hh.max())) + 1; s.hh = risk.hh.to_numpy(); s.w0 = risk.WPFINWGT.to_numpy() / risk.WPFINWGT.mean()
        s.y, s.prior, s.ly = y, prior, risk.ly.to_numpy(); s.ok = np.isfinite(y); third = np.digitize(risk.rel_pay, np.quantile(risk.rel_pay, [1 / 3, 2 / 3]))
        pr = np.where(np.isfinite(prior), prior, 2).astype(int); cell = s.ly * 100 + np.where(pr == 2, 99, third * 8 + (risk.TAGE < 40).to_numpy() * 4 + (risk.ETENURE == 1).to_numpy() * 2 + pr); s.cell = np.unique(cell, return_inverse=True)[1]
        use = np.isfinite(y) & np.isfinite(prior); s.E = np.where(ended & use)[0]; s.Q = np.where(kept & use)[0]; kind = risk.kind.to_numpy()
        s.known = np.isin(kind[s.E], ['lost', 'left']); s.isl = kind[s.E] == 'lost'; s.sE = Scores(risk.iloc[s.E], donors, pool, **kw); s.sQ = Scores(risk.iloc[s.Q], donors, pool, **kw)
        cost, save = kw.get('cost', 'C'), kw.get('save', 'L'); s.months = (risk[save] / (risk[cost] * kw.get('scale', 1.))).to_numpy()[s.E]; s.income = ((risk.N + risk.P) / risk.C).to_numpy()[s.E]
    def fit(s, mult=None, w0=None, detail=False):
        m = np.ones(s.nh) if mult is None else mult; w = (s.w0 if w0 is None else w0) * m[s.hh]
        if s.weights == 'none': w = m[s.hh].astype(float)
        if s.weights == 'full': a = np.bincount(s.cell, w); b = np.bincount(s.cell, w * s.ok); w = w * (a / np.maximum(b, 1e-9))[s.cell]
        we, wq = w[s.E], w[s.Q]; k = s.known; pi = float((we[k] * s.isl[k]).sum() / we[k].sum())
        if s.only: pi = float(s.only == 'lost')
        ue = s.sE.mean(np.where(k, s.isl, pi).astype(float), mult); uq = s.sQ.mean(np.full(len(s.Q), pi), mult); be, bq = band(ue), band(uq); ye, yq = s.y[s.E], s.y[s.Q]
        X = lambda first, i, h: design(first, s.prior[i], h, s.ly[i], s.years); two = lambda b: [b == 1, b == 2]
        g1 = wls(X(two(be), s.E, s.sE.h0), ye, we)[2]; g0 = wls(X(two(bq), s.Q, s.sQ.h0), yq, wq)[2]; lo = s.months < 3
        g3 = wls(X(two(be), s.E, s.sE.h0)[lo], ye[lo], we[lo])[2]; c1 = wls(X([ue / 30], s.E, s.sE.h0), ye, we)[1]; c0 = wls(X([uq / 30], s.Q, s.sQ.h0), yq, wq)[1]
        out = dict(q1=g1, q2=g1 - g0, q3=g3, kept_gap=g0, per30_ended=c1, per30_extra=c1 - c0)
        if set(np.unique(ye)) <= {0., 1.}: a = [auc(v, ye, we) for v in (ue, -s.months, -s.income)]; out |= dict(rank_score=a[0], rank_savings=a[1], rank_income=a[2], rank_gain_savings=a[0] - a[1], rank_gain_income=a[0] - a[2])
        if detail:
            tab = lambda b, y, w: [dict(n=int((b == j).sum()), share=float(np.average(y[b == j], weights=w[b == j])) if (b == j).any() else None) for j in range(3)]
            return out, dict(ended=tab(be, ye, we), kept=tab(bq, yq, wq), ended_prior=tab(be, s.prior[s.E], we), kept_prior=tab(bq, s.prior[s.Q], wq), low_savings=tab(be[lo], ye[lo], we[lo]), share_lost=pi, mean_days=[float(ue[be == j].mean()) for j in range(3)], n_ended=len(s.E), n_kept=len(s.Q)), ue, we
        return out

P_ = None
def boot_chunk(seeds):
    r = []
    for q in seeds: g = np.random.default_rng([SEED, q]); m = np.bincount(g.integers(0, P_.nh, P_.nh), minlength=P_.nh); r.append(P_.fit(m))
    return r
def verdict(e, lo, hi): return 'supported' if e >= SMALLEST and lo > 0 else 'counts against' if hi < SMALLEST else 'unsettled'
def solve(P, reps=REPS):
    """Estimates with 95% ranges from redrawing households and repeating every step."""
    global P_
    P_ = P; e, d, ue, we = P.fit(detail=True)
    with ProcessPoolExecutor(4) as x: B = pd.DataFrame(sum(x.map(boot_chunk, np.array_split(np.arange(reps), 16)), []))
    r = {k: dict(estimate=float(v), low=float(np.quantile(B[k], .025)), high=float(np.quantile(B[k], .975))) for k, v in e.items()}
    for k in ('q1', 'q2', 'q3'): r[k]['verdict'] = verdict(r[k]['estimate'], r[k]['low'], r[k]['high'])
    return dict(results=r, detail=d), ue, we

def census_range(P, d):
    """The Census Bureau's own way of finding the range: 240 sets of weights, Fay's method with 0.5. Scores are held fixed."""
    keep = P.risk[['SSUID', 'PNUM', 'ly']].reset_index(drop=True); W = np.full((len(keep), 241), np.nan)
    for ly in P.years:
        r = read(d, 'rw', ly).drop(columns='MONTHCODE'); i = keep[keep.ly == ly].reset_index().merge(r, on=['SSUID', 'PNUM'], how='left'); W[i['index']] = i[[f'REPWGT{g}' for g in range(241)]].to_numpy()
    gap = ~np.isfinite(W).all(axis=1); assert gap.mean() < .002 and np.allclose(W[~gap, 0], P.risk.WPFINWGT[~gap], rtol=1e-3)
    W[gap] = P.risk.WPFINWGT.to_numpy()[gap, None]          # about 40 people of 58,000 are not in the replicate files; their weight is zero
    s0 = W[:, 0].mean(); T = pd.DataFrame([P.fit(w0=W[:, g] / s0) for g in range(241)]); out = {}
    for k in ('q1', 'q2', 'q3'): se = float(np.sqrt(((T[k][1:] - T[k][0]) ** 2).sum() / (240 * .25))); out[k] = dict(estimate=float(T[k][0]), low=float(T[k][0] - 1.96 * se), high=float(T[k][0] + 1.96 * se))
    return out

def held_out(P, ue, we):
    """How well each measure ranks people it was not fitted to: ten groups of households, each left out in turn."""
    f = np.random.default_rng(SEED).permutation(P.nh)[P.hh[P.E]] % 10; y = P.y[P.E]; base = np.column_stack([np.ones(len(y)), P.prior[P.E]] + [P.ly[P.E] == k for k in P.years[1:]]).astype(float); out = {}
    for nm, v in (('nothing added', None), ('score', ue), ('months of savings', -P.months), ('income', -P.income)):
        pr = np.zeros(len(y))
        for k in range(10):
            tr = f != k; X = base if v is None else np.column_stack([base, np.searchsorted(np.sort(v[tr]), v) / tr.sum()]); b = np.zeros(X.shape[1])
            for _ in range(25): q = 1 / (1 + np.exp(-X[tr] @ b)); h = we[tr] * q * (1 - q); b += np.linalg.solve((X[tr].T * h) @ X[tr] + 1e-6 * np.eye(len(b)), X[tr].T @ (we[tr] * (y[tr] - q)) - 1e-6 * b)
            pr[~tr] = X[~tr] @ b
        out[nm] = auc(pr, y, we)
    return out

# ---------------------------------------------------------------- hardship answers
def hardship(d, a, shift):
    """Hardship in the year of the job ending (shift 1), the year before (0) or the year after (2). Only answers people gave themselves."""
    res = np.full((len(a), 5), np.nan)
    for ly in sorted(a.ly.unique()):
        if ly + shift > 2025: continue
        h = read(d, 'hard', ly + shift); i = a.loc[a.ly == ly, K].reset_index().merge(h, on=K); ok = (i[['AAWBMORT', 'AAWBGAS', 'AFOOD1', 'AFOOD2', 'AFOOD3']] == 1).all(axis=1); i = i[ok]
        rent, bill, food = i.EAWBMORT == 1, i.EAWBGAS == 1, i.RFOODS >= 2; res[i['index']] = np.column_stack([rent | bill | food, rent, bill, food, i.RFOODR]).astype(float)
    return res

def forecast(P, a, donors):
    """Was the money forecast right? Share of the budget covered in the months after the ending, forecast against actual, within the calendar year."""
    e = P.risk.iloc[P.E]; R = donors[[f'r{m}' for m in range(12)]].to_numpy(); act = e[[f'i{m}' for m in range(12)]].to_numpy() / e.C.to_numpy()[:, None]; k = np.isfinite(act)
    f = np.zeros_like(act)
    for g in ('lost', 'left'): i = (e.kind == g).to_numpy(); r = R[(donors.kind == g).to_numpy()]; f[i] = np.stack([np.minimum(1, (e.N.to_numpy()[i, None] + e.P.to_numpy()[i, None] * r[None, :, m]) / e.C.to_numpy()[i, None]).mean(1) for m in range(12)], 1)
    A, F = np.where(k, np.minimum(act, 1), 0).sum(1) / k.sum(1), np.where(k, f, 0).sum(1) / k.sum(1); return A, F

def run(d, a, hard, reps=REPS, quick=False):
    """hard(shift) returns the hardship columns. Everything the plan lists is reported."""
    out = {}; a = a.reset_index(drop=True); y1, y0 = hard(1), hard(0); y2 = None if quick else hard(2)
    with ProcessPoolExecutor(4) as pool:
        def make(years=NORMAL, y=y1[:, 0], prior=y0[:, 0], status='early', keep=None, donors=None, **kw):
            m = a.ly.isin(years).to_numpy(); r = a[m]; st = r.status.to_numpy(); s = [status] if isinstance(status, str) else status; e = np.isin(st, s); q = st == 'kept'; yy, pp = y[m], prior[m]
            if keep is not None: r2 = keep[m]; e, q = e & r2, q & r2
            if kw.get('only'): e = e & (r.kind == kw['only']).to_numpy()
            return Problem(r, e, q, yy, pp, D if donors is None else donors, pool, years, **kw)
        D = a[(a.status == 'early') & a.ly.isin(NORMAL)]; main = make(); out['main'], ue, we = solve(main, reps)
        if quick: return out
        out['main']['census_method'] = census_range(main, d); out['main']['held_out_ranking'] = held_out(main, ue, we)
        A, F = forecast(main, a, D); b = band(ue); out['money_forecast'] = dict(actual=[float(np.average(A[b == j], weights=we[b == j])) for j in range(3)], forecast=[float(np.average(F[b == j], weights=we[b == j])) for j in range(3)], correlation=float(np.corrcoef(A, F)[0, 1]))
        sides = {'basics at 75%': dict(scale=.75), 'basics at 125%': dict(scale=1.25), 'basics at 150%': dict(scale=1.5), 'own rent and utilities plus food': dict(cost='C_own'), 'stocks and bonds counted as savings': dict(save='L_wide'), 'money before the ending reduced by 15% for tax': dict(tax=.15),
                 'laid off or fired only': dict(only='lost'), 'left only': dict(only='left'), 'reported savings only': dict(keep=~a.savings_filled.fillna(False).to_numpy(bool)), 'unlinked with no work in January added': dict(status=['early', 'unlinked']),
                 'paths followed for all 12 months only': dict(donors=D[D.months_seen == 12]), 'survey weights only': dict(weights='survey'), 'no weights': dict(weights='none')}
        out['side_checks'] = {k: solve(make(**v), reps)[0] for k, v in sides.items()}
        out['each_hardship'] = {k: solve(make(y=y1[:, j], prior=y0[:, j]), reps)[0] for j, k in ((1, 'rent or mortgage'), (2, 'utility bill'), (3, 'food'), (4, 'food count, 0 to 6'))}
        late = lambda: dict(years=(2018, 2022, 2023), y=y2[:, 0], status='late', keep=a.seen2.to_numpy()); out['year_after_a_late_ending'] = solve(make(**late()), reps)[0]
        out['2020 and 2021'] = solve(make(years=PANDEMIC), reps)[0]
    return out

# ---------------------------------------------------------------- made-up answers, to test the code
def fake(a, extra, seed, bands, missing=.07):
    """Hardship drawn at random: 12%, 18% and 25% by band, 3 points more after a job ending, plus `extra` for high scorers whose job ended."""
    g = np.random.default_rng(seed); b = bands; base = np.array([.12, .18, .25])[b]; end = a.status.isin(['early', 'late', 'unlinked']).to_numpy(); prior = (g.random(len(a)) < base).astype(float)
    p = np.clip(base + .4 * (prior - base) + end * (.03 + extra * (b == 2) + extra / 2 * (b == 1)), 0, 1); y = (g.random(len(a)) < p).astype(float); y[(g.random(len(a)) < missing) | ~a.seen.to_numpy()] = np.nan; prior[g.random(len(a)) < missing] = np.nan
    c = lambda v: np.column_stack([v, v, v, v, v * 3]); return {0: c(prior), 1: c(y), 2: c(y)}.__getitem__

if __name__ == '__main__':
    what, d = sys.argv[1], sys.argv[2]
    if what == 'prep': prep(d)
    elif what == 'test': import test_check; test_check.main(d)
    elif what == 'run':
        a = pd.read_pickle(f'{d}/people.pkl').reset_index(drop=True); out = run(d, a, lambda s: hardship(d, a, s)); json.dump(out, open(sys.argv[3], 'w'), indent=1); print(json.dumps({k: v for k, v in out['main']['results'].items() if k in ('q1', 'q2', 'q3')}, indent=1))

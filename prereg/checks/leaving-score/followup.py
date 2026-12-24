#!/usr/bin/env python3
"""What else is at play? Follow-up to check.py: other factors, better versions of the score, and other outcomes. Exploratory.

  python3 followup.py prep DATA_DIR              add partners, moves, local prices, food stamps and other factors (opens no hardship answer)
  python3 followup.py test DATA_DIR              test the code on made-up hardship answers
  python3 followup.py run  DATA_DIR OUT.json     the follow-up, on the real answers

Plan: prereg/2026-12-leaving-score-followup.md. Run check.py prep and fetch_followup.sh first. check.py is used as it was frozen."""
import sys, os, json, glob
import numpy as np, pandas as pd
import check as c
K, YEARS, REPS = c.K, c.NORMAL, 1000
M12 = range(12)

# ---------------------------------------------------------------- the score, allowing household income to fall as well as rise
def block(a):
    n, p, l, R = a; U = np.zeros((len(n), len(R)), np.float32); s0 = l.copy(); a0 = n + p; s = np.repeat(l[:, None], len(R), 1)
    for t in range(365):
        av0 = a0 + s0; u0 = np.maximum(1 - av0, 0); s0 = np.maximum(av0 - 1, 0)
        av = np.maximum(n[:, None] + p[:, None] * R[None, :, t * 12 // 365], 0) + s; U += np.maximum(np.maximum(1 - av, 0) - u0[:, None], 0); s = np.maximum(av - 1, 0)
    return U

class Scores(c.Scores):
    def __init__(s, people, donors, pool, scale=1., cost='C', save='L', tax=0.):
        C = people[cost].to_numpy() * scale; f = lambda v: np.asarray(v, np.float32); n, p, l = f(people.N * (1 - tax) / C), f(people.P * (1 - tax) / C), f(people[save] / (C * 12 / 365))
        s.n = len(people); s.h0 = c.h0_days(n, p, l); s.parts = []; todo = []; young = (people.TAGE < 40).to_numpy(); rel = people.rel_pay.to_numpy(); hh = people.hh.to_numpy()
        for g in ('lost', 'left'):
            dg = donors[donors.kind == g]; cut = np.quantile(dg.rel_pay, [1 / 3, 2 / 3]); dt = np.digitize(dg.rel_pay, cut); pt = np.digitize(rel, cut); dy = (dg.TAGE < 40).to_numpy(); R = dg[[f'r{m}' for m in M12]].to_numpy(np.float32); low = min(0, float(R.min()))
            for q in range(3):
                for y in (False, True):
                    di = np.where((dt == q) & (dy == y))[0]; pi = np.where((pt == q) & (young == y) & (n + p * low < 1))[0]
                    for k in np.array_split(pi, max(1, len(pi) // 400)):
                        if len(k): todo.append((g, k, dg.hh.to_numpy()[di], (n[k], p[k], l[k], R[di])))
        for (g, k, dh, _), U in zip(todo, pool.map(block, [t[3] for t in todo], chunksize=1)): own = hh[k][:, None] == dh[None, :]; s.parts.append((g, k, dh, np.where(own, 0, U), (~own).astype(np.float32)))
c.Scores = Scores

class Fixed:                                                   # a score that is already known for each person
    def __init__(s, u, h0): s.u, s.h0 = u, h0
    def mean(s, share, mult=None): return s.u

# ---------------------------------------------------------------- other factors (no hardship answers)
def prices(d):
    r = {}
    for f in ('SARPP_STATE', 'PARPP_PORT'):
        t = pd.read_csv(glob.glob(f'{d}/bea/{f}_*.csv')[0], encoding='latin1'); t = t[t.LineCode == 1]; g = t.GeoFIPS.astype(str).str.replace(r'[" ]', '', regex=True).astype(int)
        for y in range(2017, 2025): r.update({(int(k), y): float(v) for k, v in zip(g, t[str(y)]) if str(v).strip() not in ('(NA)', '')})
    def look(st, metro, y):                                    # metro or other part of the state; the whole state where the part is not given
        st = 0 if pd.isna(st) or st > 56 else int(st); part = {1: 998, 2: 999}.get(metro); return r.get((st * 1000 + part, y) if part and st else None, r.get((st * 1000, y), 100.)) / 100
    return look

def prep(d):
    inp = json.load(open(f'{c.HERE}/inputs.json')); look = prices(d); X = {}; a = pd.read_pickle(f'{d}/people.pkl'); a = a[a.ly.isin(YEARS)].reset_index(drop=True); out = []
    for y in range(2018, 2026):
        x = c.read(d, 'extra', y); s = x.groupby(['SPANEL', 'SSUID', 'SHHADID', 'MONTHCODE']).TSNAP_AMT.sum().rename('snap'); x = x.merge(s, left_on=['SPANEL', 'SSUID', 'SHHADID', 'MONTHCODE'], right_index=True, how='left')
        last = x[x.MONTHCODE == 12][K + ['TRENTMORT', 'ETENURE']]; x = x.drop(columns=['TRENTMORT', 'ETENURE']).merge(last, on=K, how='left'); x['inc'] = x.THTOTINC.fillna(0).clip(lower=0); X[y] = x
    def budgets(x, y):
        u = x[['TEHC_ST', 'TEHC_METRO']].drop_duplicates(); u['px'] = [look(s, m, y - 1) for s, m in zip(u.TEHC_ST, u.TEHC_METRO)]; x = x.merge(u, on=['TEHC_ST', 'TEHC_METRO'], how='left'); ok = x.RHNUMPER.notna() & x.ETENURE.notna(); x['cost'] = np.nan
        x.loc[ok, 'cost'] = c.budget(x[ok], y - 1, inp) / 12 * x.px[ok]; return x
    for ly in YEARS:
        p = a[a.ly == ly].copy(); p['i'] = p.index; x = X[ly]; q = x[x.MONTHCODE >= 10]
        b = budgets(x[x.MONTHCODE == 12], ly); b['partner'] = b.EPNSPOUSE.fillna(b.EPNCOHAB_EHC); med = (b.TMDPAY.fillna(0) + b.THIPAYC.fillna(0)).groupby([b.SPANEL, b.SSUID, b.SHHADID]).sum().rename('med') / 12
        b = b.merge(med, left_on=['SPANEL', 'SSUID', 'SHHADID'], right_index=True, how='left')
        b = b.merge(q.groupby(K).agg(snap3=('snap', 'mean')), left_on=K, right_index=True, how='left').merge(q.groupby(K).TPEARN.mean().rename('partner_pay').reset_index().rename(columns={'PNUM': 'partner'}), on=['SPANEL', 'SSUID', 'partner'], how='left')
        p = p.merge(b[K + ['partner', 'partner_pay', 'snap3', 'med', 'px', 'RHNUMU18', 'EEDUC', 'ESEX', 'ERACE', 'EORIGIN', 'EHLTSTAT', 'RDIS_ALT', 'RHLTHMTH', 'THDEBT_USEC', 'TRENTMORT']], on=K, how='left')
        p['partner_pay'] = p.partner_pay.fillna(0).clip(lower=0); p['snap3'] = p.snap3.fillna(0); p['med'] = p.med.fillna(0); p['px'] = p.px.fillna(1.)
        # afterwards: months 1 to 12 after the ending (for people who kept the job, from April)
        t = p[p.status.isin(['early', 'kept'])][K + ['i', 'emonth', 'status', 'partner']].copy(); t['start'] = np.where(t.status == 'early', t.emonth, 3)
        inc, cost = np.full((len(a), 12), np.nan), np.full((len(a), 12), np.nan); later = []
        for k in (1, 2):
            if ly + k > 2025: continue
            z = budgets(X[ly + k].merge(t, on=K), ly + k); z['m'] = (z.MONTHCODE + 12 * (k - 1) - z.start).astype(int); z = z[z.m.between(1, 12)]; inc[z.i, z.m - 1] = z.inc + z.snap.fillna(0); cost[z.i, z.m - 1] = z.cost
            if k == 1: later.append(z)
        z = later[0]; z['otherwork'] = np.any([z[f'EJB{j}_JBORSE'].isin([2, 3]) for j in c.J], axis=0); e = X[ly + 1][X[ly + 1].MONTHCODE == 12]
        w = z.groupby('i').agg(moved=('TMOVER', lambda v: float((v >= 2).any())), otherwork=('otherwork', 'max'), newpay=('TPEARN', lambda v: v.fillna(0).sum()), ui=('TUC1AMT', lambda v: float(v.fillna(0).sum() > 0)), uninsured=('RHLTHMTH', lambda v: float((v == 2).any())), snap_after=('snap', lambda v: float(v.fillna(0).sum() > 0)))
        pp = X[ly + 1][['SPANEL', 'SSUID', 'PNUM', 'MONTHCODE', 'TPEARN']].rename(columns={'PNUM': 'partner'}).merge(t[t.partner.notna()][['SPANEL', 'SSUID', 'partner', 'start', 'i']], on=['SPANEL', 'SSUID', 'partner']); pp = pp[pp.MONTHCODE > pp.start].groupby('i').TPEARN.agg(lambda v: v.fillna(0).mean()).rename('partner_after')
        en = e[K + ['THVAL_BANK', 'THDEBT_USEC', 'TRENTMORT', 'TLMPAMT']].rename(columns={'THVAL_BANK': 'L2', 'THDEBT_USEC': 'debt2', 'TRENTMORT': 'rent2', 'TLMPAMT': 'lump'})
        p = p.merge(w, left_on='i', right_index=True, how='left').merge(pp, left_on='i', right_index=True, how='left').merge(en, on=K, how='left'); I = p.i.to_numpy()
        ic, cc = pd.DataFrame(inc[I]).ffill(axis=1).to_numpy(), pd.DataFrame(cost[I]).ffill(axis=1).to_numpy()
        for m in M12: p[f'a{m}'], p[f'c{m}'] = ic[:, m], cc[:, m]
        out.append(p.drop(columns='i'))
    z = pd.concat(out, ignore_index=True); assert len(z) == len(a) and (z.PNUM.to_numpy() == a.PNUM.to_numpy()).all(); z.to_pickle(f'{d}/people2.pkl'); e = z[z.status == 'early']
    print('people', len(z), '| job ended', len(e), '| local prices', z.px.describe()[['min', '50%', 'max']].round(3).to_dict(), '| ended: moved', int(e.moved.sum()), 'other work', int(e.otherwork.sum()), 'missing after', int(e.a0.isna().sum()))

def factors(z):
    C = z.C; y = lambda v: np.asarray(v, float); hp = z.partner.notna()
    before = {'partner with pay': y(z.partner_pay > 0), 'partner without pay': y(hp & (z.partner_pay <= 0)), 'child at home': y(z.RHNUMU18.fillna(0) > 0), 'renter': y(z.ETENURE != 1), 'no college degree': y(z.EEDUC < 42), 'woman': y(z.ESEX == 2), 'under 40': y(z.TAGE < 40), 'Black': y(z.ERACE == 2), 'Hispanic': y(z.EORIGIN == 1),
              'disability': y(z.RDIS_ALT == 1), 'fair or poor health': y(z.EHLTSTAT >= 4), 'no health insurance': y(z.RHLTHMTH == 2), 'food stamps': y(z.snap3 > 0), 'local prices, per 10% higher': y(z.px * 10), 'unsecured debt over a month of basics': y(z.THDEBT_USEC.fillna(0) > C), 'medical costs over 10% of basics': y(z.med > .1 * C),
              'savings under 3 months': y(z.L < 3 * C), 'household income below the basics': y(z.N + z.P < C), 'other income below the basics': y(z.N < C)}
    after = {'moved': y(z.moved == 1), 'moved and pays less for housing': y((z.moved == 1) & (z.rent2.fillna(0) < z.TRENTMORT.fillna(0))), 'self-employed or other work': y(z.otherwork == True), 'no pay reported by December': y(z.newpay.fillna(0) <= 0), 'partner earns more': y(z.partner_after.fillna(0) > z.partner_pay + .1 * C),
             'unemployment benefit': y(z.ui == 1), 'lump sum (severance, pension)': y(z.lump.fillna(0) > 0), 'time without health insurance': y((z.uninsured == 1) & (z.RHLTHMTH != 2)), 'job ended in January to March': y(z.emonth <= 3)}
    return before, after

# ---------------------------------------------------------------- versions of the score
def hindsight(z, days):
    """Days of basics actually left uncovered beyond what carrying on would have brought, from income and prices as they turned out."""
    y0, L = ((z.N + z.P + z.snap3) * 12 / 365).to_numpy(), z.L.to_numpy(); c0 = (z.C * z.px * 12 / 365).to_numpy(); A, B = z[[f'a{m}' for m in M12]].to_numpy() * 12 / 365, z[[f'c{m}' for m in M12]].to_numpy() * 12 / 365
    B = np.where(np.isfinite(B), B, c0[:, None]); A = np.where(np.isfinite(A), A, y0[:, None]); s0, s1, U = L.copy(), L.copy(), np.zeros(len(z))
    for t in range(365):
        m = t * 12 // 365; h0, h1 = y0 + s0, A[:, m] + s1; U += np.maximum(np.maximum(1 - h1 / B[:, m], 0) - np.maximum(1 - h0 / c0, 0), 0) * (t < days); s0, s1 = np.maximum(h0 - c0, 0), np.maximum(h1 - B[:, m], 0)
    return U

def versions(z):
    dn = lambda z: z[z.status == 'early'].copy(); R = [f'r{m}' for m in M12]; after = z[[f'a{m}' for m in M12]].to_numpy()
    def whole(q, base): r = (after - base.to_numpy()[:, None]) / q.P.to_numpy()[:, None]; q[R] = np.clip(r, -1, 3); return q
    v = {'the score as published': (z, dn(z))}
    q = z.assign(N=(z.N - z.partner_pay).clip(lower=0)); v["partner's pay not shared"] = (q, dn(q))
    q = z.assign(N=z.N + z.snap3); v['food stamps counted'] = (q, dn(q))
    q = z.assign(C=z.C * z.px); v['local prices'] = (q, dn(q))
    q = z.assign(C=z.C + z.med); v['medical costs added to the basics'] = (q, dn(q))
    q = whole(z.copy(), z.N + z.snap3); v['the whole household responds'] = (z, dn(q))
    q = z.assign(N=z.N + z.snap3, C=z.C * z.px + z.med); v['all of these together'] = (q, dn(whole(q.copy(), q.N))); return v

# ---------------------------------------------------------------- estimates
def core(P, mult=None):
    m = np.ones(P.nh) if mult is None else mult; w = P.w0 * m[P.hh]; A = np.bincount(P.cell, w); B = np.bincount(P.cell, w * P.ok); w = w * (A / np.maximum(B, 1e-9))[P.cell]
    we, wq, k = w[P.E], w[P.Q], P.known; pi = float((we[k] * P.isl[k]).sum() / we[k].sum()); return we, wq, P.sE.mean(np.where(k, P.isl, pi).astype(float), mult), P.sQ.mean(np.full(len(P.Q), pi), mult)
def gaps(P, mult=None, X=None, y=None, inE=None, inQ=None):
    """The three questions, with extra terms X (one row per person at risk), another outcome y, or within a group."""
    we, wq, ue, uq = core(P, mult); y = P.y if y is None else y; r = []
    for i, w, u, h, inn in ((P.E, we, ue, P.sE.h0, inE), (P.Q, wq, uq, P.sQ.h0, inQ), (P.E, we, ue, P.sE.h0, (P.months < 3) & (True if inE is None else inE))):
        b = c.band(u); D = c.design([b == 1, b == 2], P.prior[i], h, P.ly[i], P.years); D = D if X is None else np.column_stack([D, X[i]]); s = np.isfinite(y[i]) & (True if inn is None else inn); r.append(c.wls(D[s], y[i][s], w[s])[2])
    return dict(q1=r[0], q2=r[0] - r[1], q3=r[2])
FN = None
def _chunk(seeds): return [FN(np.bincount(np.random.default_rng([c.SEED, q]).integers(0, n, n), minlength=n)) for q in seeds for n in (FN.nh,)]
def boot(P, fn, reps, normal=False):
    global FN
    FN = fn; FN.nh = P.nh; e = fn(None)
    with c.ProcessPoolExecutor(4) as x: B = pd.DataFrame(sum(x.map(_chunk, np.array_split(np.arange(reps), 16)), []))
    r = {k: dict(estimate=float(v), low=float(B[k].quantile(.025)), high=float(B[k].quantile(.975)), se=float(B[k].std())) for k, v in e.items()}
    if normal: [v.update(low=v['estimate'] - 1.96 * v['se'], high=v['estimate'] + 1.96 * v['se']) for v in r.values()]
    return r
def verdicts(r):
    for k in ('q1', 'q2', 'q3'):
        if k in r: r[k]['verdict'] = c.verdict(r[k]['estimate'], r[k]['low'], r[k]['high'])
    return r
def holm(r):
    from math import erfc; p = {k: erfc(abs(v['estimate']) / max(v['se'], 1e-12) / 2 ** .5) for k, v in r.items()}; top = 0
    for j, k in enumerate(sorted(p, key=p.get)): top = max(top, min(1, p[k] * (len(p) - j))); r[k]['p_all'] = top; r[k]['clear'] = top < .05
    return r
def logit(X, y, w, tr, lam=1.):
    s = X[tr].std(0); keep = s > 0; Z = np.column_stack([np.ones(len(X)), (X[:, keep] - X[tr][:, keep].mean(0)) / s[keep]]); b = np.zeros(Z.shape[1]); I = lam * np.eye(len(b)); I[0, 0] = 1e-6; w = w / w[tr].mean()
    for _ in range(30): q = 1 / (1 + np.exp(-Z[tr] @ b)); b += np.linalg.solve((Z[tr].T * (w[tr] * q * (1 - q))) @ Z[tr] + I, Z[tr].T @ (w[tr] * (y[tr] - q)) - I @ b)
    return Z @ b

def race(P, sets, base, y, we, splits=5):
    """Ranking of people left out of the fitting (ten groups of households). Every redraw refits every model."""
    hh = P.hh[P.E]; Xs = {k: np.column_stack([base[:, 1:]] + v).astype(float) for k, v in sets.items()}; F = [np.random.default_rng([c.SEED, 7, r]).permutation(P.nh)[hh] % 10 for r in range(splits)]
    def fn(mult):
        w = we if mult is None else we * mult[hh]; A = {}
        for k, X in Xs.items():
            got = []
            for f in (F if mult is None else F[:1]):
                s = np.zeros(len(y))
                for j in range(10): te = f == j; tr = ~te & (w > 0); s[te] = logit(X, y, w, tr)[te]
                got.append(c.auc(s[w > 0], y[w > 0], w[w > 0]))
            A[k] = float(np.mean(got))
        return {**A, **{'gain: ' + k: A[k] - A[k.split(' + score')[0]] for k in Xs if ' + score' in k}}
    return fn

def run(d, z, hard, reps=REPS):
    z = z.reset_index(drop=True); y1, y0, y2 = hard(1), hard(0), hard(2); E, Q = (z.status == 'early').to_numpy(), (z.status == 'kept').to_numpy(); bf, af = factors(z); out = {}
    with c.ProcessPoolExecutor(4) as pool:
        mk = lambda q, D, y=y1[:, 0], **k: c.Problem(q, E, Q, y, y0[:, 0], D, pool, YEARS, **k); V = versions(z); P = mk(*V['the score as published'])
        # A. versions of the score
        out['versions'] = {}
        for k, (q, D) in V.items(): r, *_ = c.solve(mk(q, D), reps); out['versions'][k] = r
        for k, days in (('hindsight, 12 months', 365), ('hindsight, up to December', None)):
            H = mk(*V['the score as published']); last = np.where(z.status == 'early', 12 - z.emonth.fillna(12), 9) * 365 / 12 if days is None else 365; u = hindsight(z, last); H.sE, H.sQ = Fixed(u[H.E], H.sE.h0), Fixed(u[H.Q], H.sQ.h0); r, *_ = c.solve(H, reps); out['versions'][k] = r
        # B. each factor's own link with hardship, among people whose job ended
        we, _, ue, _ = core(P); b = c.band(ue); i = P.E; yr = [P.ly[i] == k for k in YEARS[1:]]; base = np.column_stack([np.ones(len(i)), P.prior[i]] + yr).astype(float); full = np.column_stack([base, b == 1, b == 2, P.sE.h0 >= 1, P.sE.h0 / 365, np.minimum(P.months, 12), np.minimum(P.income, 5)]).astype(float); F = {**bf, **af}
        for nm, B in (('alone', base), ('with_money', full)):
            def fn(mult, B=B): w = we if mult is None else core(P, mult)[0]; return {k: c.wls(np.column_stack([B, v[i]]), P.y[i], w)[-1] for k, v in F.items()}
            out['factors_' + nm] = holm(boot(P, fn, reps))
        out['factor_counts'] = {k: dict(n=int((v[i] > 0).sum()) if 'per 10%' not in k else len(i), share=float(np.average(v[i], weights=we)), hardship_with=float(np.average(P.y[i][v[i] > 0], weights=we[v[i] > 0])) if (v[i] > 0).any() else None, hardship_without=float(np.average(P.y[i][v[i] <= 0], weights=we[v[i] <= 0])) if (v[i] <= 0).any() else None) for k, v in F.items()}
        # C. the three questions with everything known beforehand allowed for
        ppl = np.column_stack([v for k, v in bf.items() if k not in ('savings under 3 months', 'household income below the basics', 'other income below the basics')] + [z.TAGE / 10, (z.TAGE / 10) ** 2]); money = np.column_stack([np.minimum(z.L / z.C, 12), np.minimum((z.N + z.P) / z.C, 5), np.minimum(z.N / z.C, 5)])
        out['allowing_for'] = {k: verdicts(boot(P, lambda m, X=X: gaps(P, m, X), reps)) for k, X in (('people and place', ppl), ('people, place, savings and income', np.column_stack([ppl, money])))}
        # D. groups known beforehand
        out['groups'] = {}
        for k in ('partner with pay', 'child at home', 'renter', 'no college degree', 'under 40', 'high local prices'):
            g = (z.px >= 1).to_numpy() if k == 'high local prices' else bf[k] > 0; n = [int(((b == 2) & (g[i] == s)).sum()) for s in (True, False)]
            def fn(m, g=g): r = [gaps(P, m, inE=g[P.E] == s, inQ=g[P.Q] == s) for s in (True, False)]; return dict(q1_yes=r[0]['q1'], q1_no=r[1]['q1'], q2_yes=r[0]['q2'], q2_no=r[1]['q2'], q1_difference=r[0]['q1'] - r[1]['q1'], q2_difference=r[0]['q2'] - r[1]['q2'])
            out['groups'][k] = dict(high_scorers=n, results=boot(P, fn, reps))
        h = holm({(k, q): v['results'][q] for k, v in out['groups'].items() for q in ('q1_difference', 'q2_difference')})
        # E. other outcomes
        C = z.C.to_numpy(); L = z.L.to_numpy(); debt = z.THDEBT_USEC.fillna(0).to_numpy(); seen = np.isfinite(y1[:, 0]); nan = lambda v, ok: np.where(ok & seen, v, np.nan)
        O = {'savings used up, in months of basics': (nan(np.clip((L - z.L2.to_numpy()) / C, -12, 12), z.L2.notna()), np.minimum(L / C, 12)), 'unsecured debt up by a month of basics': (nan((z.debt2 - debt > C).astype(float), z.debt2.notna()), np.minimum(debt / C, 12)),
             'started food stamps': (nan((z.snap_after == 1).astype(float), z.snap3 <= 0), 0 * C), 'time without health insurance': (nan((z.uninsured == 1).astype(float), z.RHLTHMTH == 1), 0 * C)}
        out['other_outcomes'] = {k: boot(P, lambda m, y=y, x=x: gaps(P, m, x[:, None], y), reps) for k, (y, x) in O.items()}
        Y2 = c.Problem(z[z.ly.isin((2018, 2022, 2023))], E[z.ly.isin((2018, 2022, 2023))], Q[z.ly.isin((2018, 2022, 2023))], y2[z.ly.isin((2018, 2022, 2023)), 0], y0[z.ly.isin((2018, 2022, 2023)), 0], V['the score as published'][1], pool, (2018, 2022, 2023)); r, *_ = c.solve(Y2, reps); out['hardship_the_year_after'] = r
        # F. does the score add anything once other facts are known? Tested on people left out, by household
        y = P.y[i]; PA = mk(*V['all of these together']); ua = core(PA)[2]; rk = lambda v: pd.Series(v).rank(pct=True).to_numpy(); S1, S2 = [rk(ue), b == 1, b == 2], [rk(ua), c.band(ua) == 1, c.band(ua) == 2]; si = [rk(P.months), rk(P.income), rk(z.N.to_numpy()[i] / C[i])]; al = si + [ppl[i]] + [bf[k][i] for k in ('savings under 3 months', 'household income below the basics', 'other income below the basics')]; s0 = 'year and earlier hardship'
        sets = {s0: [], s0 + ' + score': S1, 'savings': si[:1], 'income': si[1:], 'savings and income': si, 'savings and income + score': si + S1, 'savings and income + score with all fixes': si + S2, 'everything': al, 'everything + score': al + S1, 'everything + score with all fixes': al + S2}
        out['prediction'] = boot(P, race(P, sets, base, y, we), min(reps, 400), normal=True); out['n'] = dict(ended=len(P.E), kept=len(P.Q), high=int((b == 2).sum()))
    return out

# ---------------------------------------------------------------- tests on made-up answers
def test(d):
    real = c.read
    def locked(d, kind, y): assert kind != 'hard', 'a real hardship file was opened during a test'; return real(d, kind, y)
    c.read = locked; g = np.random.default_rng(3); z = pd.read_pickle(f'{d}/people2.pkl').reset_index(drop=True); D = z[z.status == 'early']
    n, p, l = (g.random(50) * 2).astype(np.float32), (g.random(50) * 2).astype(np.float32), (g.random(50) * 90).astype(np.float32); R = (g.random((30, 12)) * 2).astype(np.float32); assert np.allclose(block((n, p, l, R)), c.score_block((n, p, l, R))); print('score is unchanged where income only rises')
    y0 = n[:1] + p[:1]; q = pd.DataFrame(dict(N=n * 900, P=p * 900, snap3=0., L=l * 900 * 12 / 365, C=900., px=1.)); r = R[:1]
    for m in M12: q[f'a{m}'], q[f'c{m}'] = (n + p * r[0, m]) * 900, 900.
    assert np.allclose(hindsight(q, 365), block((n, p, l, r))[:, 0], atol=.01); print('hindsight score equals the forecast score when the forecast is right')
    E, Q = (z.status == 'early').to_numpy(), (z.status == 'kept').to_numpy(); bf, af = factors(z); print('missing values in factors:', {k: int(np.isnan(v[E]).sum()) for k, v in {**bf, **af}.items() if np.isnan(v[E]).any()} or 'none')
    with c.ProcessPoolExecutor(4) as pool:
        b = np.zeros(len(z), int); i = np.where(E | Q)[0]; b[i] = c.band(Scores(z.iloc[i], D, pool).mean(np.where(E[i], z.kind.iloc[i] == 'lost', .47).astype(float))); est = []
        h = bf['partner with pay'] > 0
        for s in range(60):                                    # partners with pay: 8 points less hardship, whatever the score
            pr = (g.random(len(z)) < .2).astype(float); y = (g.random(len(z)) < .2 + .4 * pr + .1 * (b == 2) - .08 * h).astype(float); y[~z.seen.to_numpy()] = np.nan
            if s == 0: P = c.Problem(z, E, Q, y, pr, D, pool, YEARS)
            P.y, P.prior = y, pr; m = gaps(P); assert abs(m['q2'] - P.fit()['q2']) < 1e-9; we = core(P)[0]; j = P.E; est.append(c.wls(np.column_stack([np.ones(len(j)), pr[j], b[j] == 1, b[j] == 2, h[j]]).astype(float), y[j], we)[-1])
        t = np.array(est); print('three questions match check.py; planted partner effect -0.08, average found', t.mean().round(3), '+/-', (t.std() / 60 ** .5).round(3)); assert abs(t.mean() + .08) < .003 + 3 * t.std() / 60 ** .5
    i = P.E; P.y = np.where(np.isfinite(P.y), 1., np.nan); we, _, ue, _ = core(P); bd = c.band(ue); rk = lambda v: pd.Series(v).rank(pct=True).to_numpy(); si = [rk(P.months), rk(P.income)]; pr = (g.random(len(i)) < .2).astype(float); base = np.column_stack([np.ones(len(i)), pr]); sets = {'savings and income': si, 'savings and income + score': si + [rk(ue), bd == 1, bd == 2]}; hits, gain = 0, []
    for s in range(48):                                        # savings and income matter, the score adds nothing
        y = (g.random(len(i)) < 1 / (1 + np.exp(-(-.6 + 1.5 * pr - 1.5 * si[0] - 1.5 * si[1])))).astype(float); r = boot(P, race(P, sets, base, y, we), 40, normal=True)['gain: savings and income + score']; hits += r['low'] > 0; gain.append(r['estimate'])
    print(f'score that adds nothing: average gain {np.mean(gain):.4f}, called a gain in {hits} of 48 made-up data sets'); assert hits <= 4
    r = holm({k: dict(estimate=v, se=1.) for k, v in (('x', 4.), ('y', 2.), ('z', .1))}); assert r['x']['clear'] and not r['y']['clear']; print('adjustment for many looks works')

if __name__ == '__main__':
    what, d = sys.argv[1], sys.argv[2]
    if what == 'prep': prep(d)
    elif what == 'test': test(d)
    elif what == 'run': z = pd.read_pickle(f'{d}/people2.pkl').reset_index(drop=True); json.dump(run(d, z, lambda s: c.hardship(d, z, s)), open(sys.argv[3], 'w'), indent=1)

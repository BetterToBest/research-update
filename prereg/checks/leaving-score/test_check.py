"""Tests for check.py on made-up answers. Real hardship files are locked: opening one stops the test."""
import sys, json, random, time
import numpy as np, pandas as pd, check as c
from concurrent.futures import ProcessPoolExecutor

def slow_count(C, N, P, L, path):
    """The score written the long way, one day at a time in dollars, as the measure defines it."""
    def shares(income):
        s, u = L, []
        for t in range(365):
            have, need = income(t) + s, C * 12 / 365; u.append(max(0., need - have) / need); s = max(0., have - need)
        return u
    before, after = shares(lambda t: (N + P) * 12 / 365), shares(lambda t: (N + P * path[t * 12 // 365]) * 12 / 365)
    return sum(max(0., x - y) for x, y in zip(after, before)), sum(before)

def main(d):
    real = c.read
    def locked(d, kind, y): assert kind != 'hard', 'a real hardship file was opened during a test'; return real(d, kind, y)
    c.read = locked; t0 = time.time(); random.seed(1); g = np.random.default_rng(1)
    # 1. the score
    for _ in range(400):
        C, N, P, L = random.uniform(800, 5000), random.choice([0, random.uniform(0, 4000)]), random.uniform(200, 6000), random.choice([0, random.uniform(0, 20000)]); R = np.array([[random.choice([0, random.uniform(0, 1.5)]) for _ in range(12)]], np.float32)
        a = (np.array([N / C], np.float32), np.array([P / C], np.float32), np.array([L / (C * 12 / 365)], np.float32)); u, h = slow_count(C, N, P, L, R[0]); assert abs(c.score_block((*a, R))[0, 0] - u) < .02 and abs(c.h0_days(*a)[0] - h) < .02, (u, h)
    print('score matches the day-by-day reference in 400 random cases')
    # 2. ranking measure
    s, y, w = g.integers(0, 6, 80).astype(float), g.integers(0, 2, 80).astype(float), g.random(80); q = [(w[i] * w[j], (s[i] > s[j]) + .5 * (s[i] == s[j])) for i in range(80) for j in range(80) if y[i] == 1 and y[j] == 0]
    assert abs(c.auc(s, y, w) - sum(a * b for a, b in q) / sum(a for a, _ in q)) < 1e-9; print('ranking measure matches a pair-by-pair count')
    # 3. verdict rule
    assert [c.verdict(*x) for x in ((.12, .02, .2), (.05, -.02, .09), (.05, .01, .12), (.12, -.01, .25), (.02, .01, .03))] == ['supported', 'counts against', 'unsettled', 'unsettled', 'counts against']; print('verdict rule as written')
    # 4. the whole check on made-up answers with a known truth
    a = pd.read_pickle(f'{d}/people.pkl').reset_index(drop=True); D = a[(a.status == 'early') & a.ly.isin(c.NORMAL)]; b = np.zeros(len(a), int)
    with ProcessPoolExecutor(4) as pool:
        i = np.where(a.status.isin(['early', 'late', 'kept', 'unlinked']))[0]; r = a.iloc[i]; k = r.kind.isin(['lost', 'left']).to_numpy(); b[i] = c.band(c.Scores(r, D, pool).mean(np.where(k, r.kind == 'lost', (D.kind == 'lost').mean()).astype(float)))
    print('score bands, ended:', np.bincount(b[D.index]).tolist(), 'kept:', np.bincount(b[(a.status == 'kept') & a.ly.isin(c.NORMAL)]).tolist(), f'| {time.time()-t0:.0f}s')
    for extra in (0., .15):
        f = c.fake(a, extra, 11, b); out = c.run(d, a, f, 200, quick=True)['main']; P = c.P_; e = []
        for seed in range(60):                       # new made-up answers on the same people and scores
            z = c.fake(a, extra, 100 + seed, b, 0.); m = a.ly.isin(c.NORMAL).to_numpy(); y, p = z(1)[:, 0][m], z(0)[:, 0][m]
            e.append((np.where(np.isfinite(P.y), y, np.nan), np.where(np.isfinite(P.prior), p, np.nan)))
        est = []; keep = (P.y, P.prior)
        for y, p in e: P.y, P.prior = y, p; est.append(P.fit()['q2'])
        P.y, P.prior = keep; se = np.std(est) / 60 ** .5; q = out['results']['q2']
        print(f"true extra {extra:.2f}: average of 60 estimates {np.mean(est):.3f} (chance error {se:.3f}); one run {q['estimate']:.3f} [{q['low']:.3f}, {q['high']:.3f}], spread of estimates x1.96 = {1.96*np.std(est):.3f} | {time.time()-t0:.0f}s"); assert abs(np.mean(est) - extra) < .005 + 3 * se
    # 5. every listed output is produced
    if '--all' in sys.argv: out = c.run(d, a, c.fake(a, .15, 5, b), 8); print('all parts ran:', list(out), list(out['side_checks']), out['main']['census_method']['q2'], out['main']['held_out_ranking'], out['money_forecast'], f'| {time.time()-t0:.0f}s'); json.dump(out, open(f'{d}/fake.json', 'w'), indent=1)

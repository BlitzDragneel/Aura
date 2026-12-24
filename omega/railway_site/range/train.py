"""Learns the next hour's reach. Walk forward: each quarter is forecast by trees that saw only earlier hours, odds from the year before, renewed monthly.
usage: train.py ID. Writes model_ID.json (trees learned on everything, odds from the last year's walk-forward forecasts) and prints the held-back score."""
import sys, json, os
os.environ['OMP_NUM_THREADS'] = '1'
import numpy as np, pandas as pd, lightgbm as lgb
D = os.path.dirname(os.path.abspath(__file__)); ID = sys.argv[1]; f = ID.replace(':', '_')
ts = lambda s: pd.Timestamp(s).value // 10**9 // 60
d = pd.read_csv(f'{D}/{f}.csv', header=None).to_numpy(float); T, nxt, up, dn, px, X = d[:, 0], d[:, 1], d[:, 2], d[:, 3], d[:, 4], d[:, 5:]
good = nxt == T + 60; R = np.maximum(up, dn); ok = good & (R > 0); y = np.log(np.maximum(R, 1e-6))
P = dict(objective='l2', learning_rate=.05, num_leaves=15, min_data_in_leaf=200, lambda_l2=5, feature_fraction=.6, bagging_fraction=.7, bagging_freq=1, num_threads=1, verbose=-1, seed=3)
fit = lambda k: lgb.train(P, lgb.Dataset(X[k], y[k]), 150)
W = np.full(len(T), np.nan); B = [ts(x) for x in pd.date_range('2023-01-01', '2027-01-01', freq='3MS')]
for a, z in zip(B[:-1], B[1:]):
    t, k = ok & (T + 60 <= a), (T >= a) & (T < z)
    if t.sum() > 2000 and k.any(): W[k] = np.exp(fit(t).predict(X[k]))
e, eu, ed = R / W, up / W, dn / W; q = np.full((len(T), 2), np.nan); M = [ts(x) for x in pd.date_range('2024-01-01', '2027-01-01', freq='MS')]; pr = {.5: [], 1.: [], 1.5: []}; hits = {k: [] for k in pr}
for a, z in zip(M[:-1], M[1:]):
    k = (T >= a) & (T < z); t = ok & (T + 60 <= a) & (T >= a - 525600) & np.isfinite(e)
    if k.any() and t.sum() > 1000:
        q[k] = np.quantile(e[t], (.5, .8)); s = np.sort(np.r_[eu[t], ed[t]]); kk = k & ok
        for lv in pr:
            m = lv * np.exp(X[kk, 7]); p = 1 - np.searchsorted(s, m / W[kk], 'left') / len(s); pr[lv] += [p, p]; hits[lv] += [up[kk] >= m, dn[kk] >= m]
k = ok & (T >= ts('2025-01-01')) & np.isfinite(q[:, 0]); i50, i80 = R <= q[:, 0] * W, R <= q[:, 1] * W; g = np.digitize(W[k], np.quantile(W[k], [1/3, 2/3]))
yard = X[:, 7]; pin = lambda b, qq: np.where(R > b, qq * (R - b), (1 - qq) * (b - R)); e1 = R / np.exp(yard); q1 = np.quantile(e1[ok & (T < ts('2025-01-01')) & (T >= ts('2024-01-01'))], (.5, .8))
mine, simple = sum(pin(q[:, i] * W, v)[k].mean() for i, v in enumerate((.5, .8))), sum(pin(q1[i] * np.exp(yard), v)[k].mean() for i, v in enumerate((.5, .8)))
pp, hh = np.concatenate([np.concatenate(v) for v in pr.values()]), np.concatenate([np.concatenate(v) for v in hits.values()]); b = np.minimum((pp * 10).astype(int), 9); worst = max(abs(pp[b == j].mean() - hh[b == j].mean()) for j in range(10) if (b == j).sum() >= 300)
print(f'{ID}: {k.sum()} hours 2025-26. in 50%: {i50[k].mean():.3f}, in 80%: {i80[k].mean():.3f}, calm {i80[k][g == 0].mean():.3f}, busy {i80[k][g == 2].mean():.3f}. sharper than the usual range for that hour by {1 - mine / simple:.1%}. worst gap in touch odds {worst:.3f}')
last = ok & np.isfinite(e) & (T >= T.max() - 525600); steps = np.linspace(0, 1, 101); m = fit(ok); trees = []
def walk(n, t):
    if 'split_feature' not in n: t['v'].append(float('%.5g' % n['leaf_value'])); return -len(t['v'])
    i = len(t['f']); t['f'].append(n['split_feature']); t['x'].append(float('%.10g' % n['threshold'])); t['l'].append(0); t['r'].append(0); assert n['missing_type'] in ('None', 'NaN'), n['missing_type']
    t['nan'].append(1 if n['default_left'] and n['missing_type'] == 'NaN' else 0); t['l'][i] = walk(n['left_child'], t); t['r'][i] = walk(n['right_child'], t); return i
for r in m.dump_model()['tree_info']: t = dict(f=[], x=[], l=[], r=[], v=[], nan=[]); walk(r['tree_structure'], t); trees.append(t)
j = dict(trees=trees, reach=[float('%.5g' % v) for v in np.quantile(e[last], steps)], side=[float('%.5g' % v) for v in np.quantile(np.r_[eu[last], ed[last]], steps)], until=str(pd.Timestamp(int(T.max()) * 60, unit='s'))[:10], test=dict(n=int(k.sum()), in50=round(float(i50[k].mean()), 4), in80=round(float(i80[k].mean()), 4)))
json.dump(j, open(f'{D}/model_{f}.json', 'w'), separators=(',', ':')); c = np.arange(len(T))[-400:]; pd.DataFrame(np.c_[T[c], m.predict(X[c]), X[c]]).to_csv(f'{D}/check_{f}.csv', header=False, index=False, float_format='%.10g')

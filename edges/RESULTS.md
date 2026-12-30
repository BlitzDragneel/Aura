
## Research bot 1 — E37–E46: short-timeframe reversals and intraday timing (all FAIL)
Plans in `edges/plans/E37…E46_*.md` (common methods in each), code in `edges/research1/`, numbers in `edges/results/E<nn>_result.json`.
156 discovery variants counted (attempts.jsonl). Costs per `bt.round_trip_cost` (maker only when price trades through the limit).
Periods: 5m-based discovery 2022–23, 1h-based 2020–23; validation 2024; final 2025-01 → 2026-11.
Mean = bp per trade after costs; t = week-clustered.

| Plan | md5 | Var. | Discovery winner (mean, t, n, trades/day) | Luck: real vs random 95th pct | Validation | Final (chosen) | Verdict |
|---|---|---|---|---|---|---|---|
| E37 panic limit 5m | 946e62f6 | 24 | L288 k4 W3 H288: +72.6, t 2.56, 2,859, 4.1/d | 2.56 vs 0.29 | +93.8, t 1.83 | +31.8, t 1.05, n 3,345, 5.0/d, without best 5% −32.7 | FAIL (final t < 2) |
| E38 panic limit 15m | 32308a7d | 24 | L96 k2 W3 H96: +76.3, t 2.53, 3,158 | 2.53 vs 0.99 | W12: +85.5, t 1.70 | L96 k2 W12 H96: +2.8, t 0.10, n 4,095 | FAIL |
| E39 panic limit 4h (all perps) | d7ce76c1 | 24 | L6 k1 W6 H6: t 3.15 | 3.15 vs 3.91: **below luck** (random limit buys did as well in 2020–23) | +37.3, t 0.62 | info only: +11.6, t 0.47 | FAIL |
| E40 breadth panic 15m | 1dad56f5 | 16 | L96 b20 q5 H96: +92.5, t 2.63, 2,599 | no random variant had mean > 0 | +90.8, t 1.56 | +24.7, t 0.74, n 3,287, without best 5% −44.1 | FAIL |
| E41 climax 15m | a0ec9e97 | 8 | Z3 H12: +33.6, t 1.38, n 186 (0.3/day; V3 = V5: every such bar has more than 5× volume) | 1.38 vs 1.15 | not promoted | — | FAIL (discovery) |
| E42 climax 4h | ee37d5ec | 8 | Z3 V5 H3: +31.0, t 0.29, n 114 | 0.29 vs 1.96 | not promoted | — | FAIL |
| E43 funding-settlement windows | b3097a75 | 18 | none with mean > 0 (best w120 PRE-LOW −1.3, t −0.27) | — | — | — | FAIL |
| E44 US cash open (DST-correct) | 2288834e | 12 | FADE hold 2h big pre-move: +18.8, t 1.73 | 1.73 vs 0.93 | not promoted (t < 2) | — | FAIL |
| E45 turn of month | 763ec85e | 6 | N3 M1: +358, t 4.84, n 450 | 4.84 vs 2.81 | −36.5, t −0.19 | info only: −292, t −2.65 (2024–26 all negative) | FAIL |
| E46 5m wick/cascade | cebd78ca | 16 | CASCADE K6 V5 H48: +44.8, t 1.91, n 1,082 | no random variant had mean > 0 | not promoted | — | FAIL |

What this shows: the panic bounce does show up at 5m and 15m (and the market-wide 15m version). It gets past the luck check in
2022–23, was positive in every calendar year 2022–2026 and trades about 5 times a day. But its 2025–26 edge (+3 to +32 bp)
is too small to be significant, and without the best 5% of trades it loses. These are watch-list ideas, not tradable rules.
At 4h the panic trigger adds nothing beyond buying limit dips at random times. Climax at 15m/4h, 5m wick and cascade
spikes, funding windows and the US open did not pay costs. Turn of month was a 2020–23 effect and went negative after that.

Leverage (information only, E37/E38/E40 final trades, 5% margin per trade): 1× no liquidations (drawdown 10–15%); 2× already
liquidates; at **20× 29–31% of trades hit the liquidation distance and the account goes to about 1 USDT; 40× liquidates about
60% of trades**. Worst intrabar move −83% (Oct 2025 wick). Nothing from E37–E46 goes into approved.json.

## Research bot 3 — E63–E70: new data sources (all FAIL; E66 and E68-F6 go on the watch list, grade C)
Sources reachable without keys: `edges/research3/SOURCES.md` (Binance Vision premium/spot/metrics, Coinbase, OKX, Deribit DVOL,
DefiLlama, alternative.me, CoinMetrics community, blockchain.com, mempool; **blocked:** fapi.binance.com 451, api.bybit.com 403,
CryptoCompare needs a key). Fetcher `edges/research3/fetch_sources.py` → `/home/user/data/{premium_1h,spot_1h,coinbase_1h,
deribit_dvol,fear_greed,stablecoins,coinmetrics}`. Common rules `plans/E63_common_bot3.md` (e24aabc9): entry at the first open
after the data is public, `bt` costs and funding, week-clustered t, luck check = the external series **circularly shifted**
against prices and the whole grid rerun (best-t null). Mean = bp per trade after costs.

| Plan | md5 | Var. | Discovery best (mean, t, n) | Luck: real vs null 95th | Validation 2024 | Final 2025→ | Verdict |
|---|---|---|---|---|---|---|---|
| E63 Fear & Greed, BTC+ETH daily | 87cd0ef5 | 27 | L fng≤10 H7d +794, t 2.11, n 28 | 1.53 (n≥30) vs 3.46 | — | — | FAIL (luck) |
| E64 Deribit DVOL spike / IV−RV (disc. from 2021-03-24) | 032aef2a | 17 | B z≥3 H24 +76, t 1.12, n 81 | 1.12 vs 2.33 | — | — | FAIL (luck) |
| E65 Coinbase premium BTC/ETH 1h | d5d72c7e | 24 | follow W720 k2 H12 +27.0, t 2.42, n 1,199, all 4 yrs + | 2.42 vs 1.54 ✔ | W720 k2 H24 +62.2, t 2.49, n 202 | +6.7, t 0.34, n 358 (0.5/d), ex-top-5% −37 | FAIL (final) |
| E66 perp premium index, 60 coins 1h | b2f5c77b | 24 | Raw prem ≤ −0.6% long H12 +340, t 6.21, n 772 | 6.21 vs 2.63 ✔ | prem ≤ −0.3% H12 +140, t 2.49, n 209 | +49.2, t 1.47, n 1,111 (1.7/d), ex-top-5% −65; 2025 +102, 2026 +20 | FAIL (final) — grade C watch |
| E67 taker buy/sell imbalance, top-100 1h | 01cabcb1 | 18 | X z≤−3 & move≤−2σ H24 +43.6, t 0.61; momentum all t −6…−20 | null stopped (cannot change verdict) | — | — | FAIL |
| E68 filters on H1 / climax | e7e10cb0 | 16 | H1 + DVOL ≥ 1-yr p70: +501 vs base +110, t 3.30 (improvement 391 vs null p95 81) | ✔ (also H1+stable>0, CLX+FNG≤25) | H1+F6 +170 vs base +35, t 2.06, n 5,417 | +106 vs base +18, t 1.32, n 4,919, ex-top-5% −16; 2025 +323, 2026 +15 | FAIL (final) — grade C watch |
| E69 CoinMetrics exchange flows/activity | 17d4d7e0 | 22 | Out z≤−2 H14d +337, t 1.46, n 24 | 1.22 (n≥30) vs 3.19 | — | — | FAIL (luck) |
| E70 hold BTC vs cash by regime (owner request) | 47e31da4 | 12 | R1 stablecoin 30-d growth > 0, weekly: Sharpe 0.84 vs B&H 0.78, CAGR 37.6% vs 34.0%, max DD −60% vs −79%; ON-minus-OFF t 0.81 | 0.84 vs 1.39 | — | — | FAIL (luck) |

Notes. (1) **Side finding, E68 base rules over all ~880 perps with my implementation of the protocol text:** panic bounce H1
discovery +127 bp t 3.38 → 2024 +35 bp t 0.56 → 2025-26 +18 bp t 0.59 (50 fills/day); climax 2020-23 +126 t 1.65 → 2024 +120
t 1.41 → 2025-26 +109 t 0.78. Both still have a positive mean but neither is significant out of sample — the forward-ticket record
is needed before trusting them with money. (2) E66 (buy coins whose perp trades ≥0.3% under the index, hold 12 h) and E68-F6
(take H1 only when BTC DVOL is in the top 30% of its year) both look like the same thing seen through new data: crash rebounds;
they lived in 2025 and faded in 2026. Watch list only, no approved.json entry. (3) No plan passed, so no leverage table is
justified; at the drawdowns seen (single trades −60…−85%, mae up to −85%) 20× and 40× would liquidate on the first bad trade.
(4) E66's 24 discovery rows are logged twice in attempts.jsonl (rerun after a crash fix, identical code/numbers); E67's shift null
was stopped once it could not change the verdict. Code `edges/research3/`, results `edges/results/E63…E70_result.json`.

## Research bot 2 — E50–E55: trend, momentum, cross-section, positioning (slower timeframes) — all FAIL
Plans (md5): common rules `E50_common_bot2.md` bd067228…, E50 2daeedca…, E51 bac0f5b6…, E52 d80e1d85…, E53 791a5907…,
E54 d76471e5…, E55 0607685d…. Code `edges/research2/`. Crypto-only universe (stocks/ETFs/metals/stablecoins excluded,
`edges/research2/excluded.json`), survivorship-free top-N by 30-day volume, liquidity costs, real funding, 5% delisting penalty.
Selection: weakest discovery year (needs t ≥ 2 and every year > 0), luck check vs ≥ 200 null grids, ≤ 3 promoted.
Unique variants 512 (E50 192, E51 48, E52 128, E53 60, E54 36, E55 48); attempts.jsonl also holds 96 superseded E50 4h runs
(funding over-charge bug in my code, fixed) and 14 duplicate logs from restarted jobs.

| Plan | Idea | Luck check | Eligible / validation | 2025–26 (FINAL, info only unless promoted) | Verdict |
|---|---|---|---|---|---|
| E50 | own-trend (TSMOM) BTC/ETH/top-10, 1d & 4h, vol target | best +8.5 bp/day = 70th pct (need 95th) | 10 eligible, none promoted | BTC R60 L/S 4h: +4.2 bp/day t 0.54, CAGR +6.4%, DD −28% (BTC hold −14.6%, −54%) | FAIL |
| E51 | Donchian + ATR trail, 4h, 10 majors | random entries + same stop beat it (p95 +123 bp) | 0 eligible (2022 / 2020–21 losses) | N100 ×3 both: −42.5 bp/trade t −0.58, n 422 | FAIL |
| E52 | weekly / 4-weekly cross-section mom & rev, top-100 | passed (97th pct) | 0 eligible (best t 1.45) | 2026: short leg held RAVEUSDT (~50× in a week) → book lost >100% in a day | FAIL |
| E53 | ALT/BTC ratio trend | 37th pct | 0 eligible | +2.3 bp/day t 0.91, CAGR +7.9%, DD −18%; 2024 negative | FAIL |
| E54 | funding as contrarian signal (level, own-history z, market gauge) | passed (97th pct) | 3 promoted (funding level = E28 carry): 2024 t 0.33 / −0.39 / −0.87 | best: −8.6 bp/day, CAGR −43%, DD −73% | FAIL |
| E55 | BTC→alt lead-lag 5m/15m | 13th pct | 0 eligible: gross ≈ 0 bp, net −19 to −32 bp/trade | not run | FAIL |

Why: crypto trend following earns the market's drift, but no more than a shifted signal with the same long bias (E50). The
catch-up from BTC to alts is gone by the next bar's open (E55). Breakouts add nothing over a random entry with the same stop
(E51). Cross-sectional and funding effects were 2020–22 phenomena (E52, E54, as in E28). Market-neutral books with short alt
legs carry squeeze-ruin risk (E52, April 2026). Holding BTC lost 14.6%/yr in 2025–26; trend and ratio rules would have lost less
or made a little, but not significantly: a risk view, not an edge. No leverage table: nothing passed, and 20×/40× on any
of these books would have been liquidated: worst single days at 1× were −16.6% (E50 trend book), −16.8% (E54) and −4.5% even for
the low-risk E53 ratio book, which is already at 20×'s liquidation line (5% − 0.5% margin); 40× (2.0%) dies on ordinary days.

## Lead — E80 exit lab (md5 69205601…): FAIL
480 exit variants (hold 6–72 h × take-profit × stop × trailing stop) on the two passed rules, 923 perps, real costs and funding.
- **Panic bounce H1:** the best exit in 2020–23 is the original one (sell 24 h after the fill, no TP, no stop; +109 bp, t 3.02).
  Every take-profit, stop or trailing stop lowered t; stops hurt most (the edge lives in the deep rebounds). 2024 +31 bp (t 0.50),
  2025–26 +21 bp (t 0.69, n 39,383).
- **Climax:** TP +2% within 6 h had the best discovery t (3.46 vs 1.72 for the original 12 h hold, random-entry p95 1.58), but
  2024 −10 bp (t −0.13) and 2025–26 −23 bp (t −0.67, n 1,267), while the original exit made +126 / +109 bp. A quick TP cut the winners.
- **Conclusion:** keep the original exits; tighter stops or quick take-profits make these rules worse, and no exit design rescues their fading edge.

## Lead — E81 UpScout / DownScout (md5 8c6e9e6c…): FAIL as a trading rule, kept as forward-scored predictors
LightGBM on ~40 technical features, 30 liquid coins, 24 h horizon; one configuration; train 2020–23 → 2024, train 2020–24 → 2025–26.
| Scout | AUC 2024 | AUC 2025–26 | Brier skill 2025–26 | top-2% trades after costs 2024 | 2025–26 |
|---|---|---|---|---|---|
| UpScout (≥ +1σ in 24 h) | 0.618 | 0.612 | +0.016 | +121 bp, t 2.20 | +118 bp, t 1.29 |
| DownScout (≤ −1σ) | 0.607 | 0.567 | +0.001 | −112 bp, t −1.75 | +28 bp, t 0.43 |
| Trend turn up | 0.816 | 0.797 | +0.128 | +137 bp, t 1.46 | +47 bp, t 0.43 |
| Trend turn down | 0.807 | 0.808 | +0.148 | −93 bp, t −1.74 | −6 bp, t −0.13 |
Read with care: much of the AUC is a volatility forecast (when a big move comes, either way) and, for turns, the label
needs the trend to be down/up now, which the model sees. Direction skill is small. UpScout is the closest to useful
(positive both years) but misses t ≥ 2 in 2025–26 → not tradeable; both scouts run live as public, forward-scored
predictions (bot-state branch, scouts/) and feed no bot until their forward record shows skill.

## Lead — E82 fast scouts on 15-minute candles (md5 e4eabd0f…): FAIL as a trading rule, run live as information
Same model on 15m bars, 4 h horizon, 30 coins; train 2022–23 → 2024, train 2022–24 → 2025–26.
2025–26: FastUp AUC 0.623 (top-2% calls −24.7 bp after costs, t −1.70), FastDown 0.614 (−7.2 bp), turn-up 0.807 (−33.7 bp),
turn-down 0.817 (−19.3 bp, t −1.95). They see big moves coming as well as the hourly scouts, but 4-hour moves are too
small to pay costs. Live: every 15 minutes on GitHub (bot-state/fast_scouts/), and on demand at the Live API `/scouts`.

## Lead — E83 US index overnight drift (md5 40fdf85f…): FAIL after CFD costs (real before costs)
SPY/QQQ/IWM/DIA daily 2000–2026, buy the close / sell the next open; 12 variants; chosen IWM weekday nights.
Gross: +4.8 / +6.6 / +5.3 bp a night (t 3.8 / 2.9 / 2.3) in 2000–15 / 2016–20 / 2021–26 — the anomaly is real, and the day
session (open→close) lost in every period. Net as an Exness CFD (0.015% spread + 6.5%/yr financing per night): +1.3 / +3.1 /
+1.8 bp (t 1.07 / 1.38 / 0.80) → FAIL. With a zero-commission ETF broker at auction prices: 2021–26 +3.3 bp/night, +7.7%/yr,
max drawdown −18% (t 1.45) vs buy-and-hold +6.1%/yr, −33%. Not a pass; a low-cost broker variant stays on the watch list.

## Lead — E84 volatility-managed holding (md5 3badc45b…): FAIL
Exposure = target vol / EWMA vol (cap 1× or 2×), BTC/ETH, 24 variants. Chosen ETH tv 40% hl 10 cap 1×: Sharpe 1.17 vs 1.06
(2020–23), 0.82 vs 0.70 (2024), −0.10 vs −0.02 (2025–26); drawdown −56/−38/−55% vs −80/−48/−68%. Luck check fails: the
best Sharpe gain (+0.11) is far below shifted-volatility runs (95th pct +0.51) — the benefit is just holding less, not timing.

## Lead — E85 trend/volatility long-or-cash controller from the external handoff (md5 fb92a37b…): FAIL as an edge, works as a drawdown limiter
Rule exactly as given in OMEGA-HANDOFF (12–14 Nov): exposure = share of positive 20/60/120-day returns × min(1, 10% / max(vol20, vol60)).
One configuration, costs 0.10% (BTC) / 0.05% (gold) of turnover, BTC funding charged. Sharpe, CAGR, max drawdown:
| | controller | buy & hold | volatility-only |
|---|---|---|---|
| BTC 2020–23 | 1.25, +8.5%, −11% | 0.80, +35%, −79% | 0.76, +7.4%, −19% |
| BTC 2024 | 1.44, +11%, −6% | 1.47, +90%, −29% | 1.55, +16%, −7% |
| BTC 2025–26 | −0.09, −0.7%, −8% | −0.14, −14%, −54% | −0.26, −3%, −19% |
| Gold 2001–17 | 0.52, +3.6%, −23% | 0.61, +9.8%, −44% | 0.72, +6.9%, −30% |
| Gold 2018–21 | 0.53, +3.7%, −11% | 0.59, +8.2%, −19% | 0.61, +5.6%, −13% |
| Gold 2022–26 | 1.09, +8.7%, −8% | 0.91, +17%, −27% | 1.07, +11%, −14% |
Drawdowns are 3–7× smaller than holding, but returns are much lower and the trend part does not beat the simpler
volatility-only sizing in 2024 (BTC) or 2018–21 (gold). Same conclusion as the handoff: a risk-control tool, not an edge.

## BTC bot — E86–E98: day and swing nothing passed; holding: btc_gold_invvol PASS grade B (paper)
Common rules `plans/E86_common_btc.md` (e0ce60bc). Code `edges/research_btc/`, results `edges/results/E86…E98_result.json`.
166 unique variants (178 rows in attempts.jsonl, validation/final rows included). Costs: taker 0.07% per side, maker 0.02%
only on trade-through, funding on every settlement. Mean = bp per trade after costs; t = week-clustered (daily: Newey–West).
FOMC dates come from federalreserve.gov. **CPI/NFP not tested** (bls.gov 403, FRED connection reset; no dates typed from memory).

| Plan (md5) | Horizon | Var. | Best / chosen | Luck (real vs null p95) | 2024 | 2025–26 | Verdict |
|---|---|---|---|---|---|---|---|
| E86 handoff rules 15m (856f2ace) | day | 5 | breakout / compression / comp+conf / retest / failed auction, one config each | all below random-entry p95 | −12…−17, t −3…−9 | −13…−17, t −7…−11 (n 800–3,200); gross ≈ 0 | FAIL |
| E87 handoff models (7d82df2f) | day | 5 | A: price-only 3-class LightGBM | — | −17.1, t −3.57, n 295 | −14.3, t −3.35, n 215 | FAIL |
| E88 weekend/CME gap/Monday/Asia range 1h (4acf1760) | day | 14 | WEEKEND LONG +12.4 t 0.58 | 0.58 vs 2.41 | +12.5 t 0.42 | info −16.5 t −0.74 | FAIL |
| E89 BTC panic 5m/15m maker TP + vol gate (118e7893) | day | 32 | 5m L24 k4 TP HIVOL +29.2 t 2.12 n 192 | 2.12 vs 3.47 | +7.7 t 0.68 | info −3.0 t −0.32 | FAIL |
| E90 quiet-window maker reversion 15m (19486196) | day | 10 | none > 0 (−7…−9 bp, win 75–80%) | — | — | — | FAIL |
| E95 CME gap FOLLOW, 1 config (284b07db) | day | 1 | +35.1 t 0.72 n 115 (idea from E88's discovery) | 0.72 vs 1.20 | +196 t 3.42 n 26 | info −31.6 t −0.84 n 42 | FAIL |
| E96 movement-watch + stop-entry breakout (2da1f15f) | day | 8 | none > 0 (−13…−20) | — | −9…−22 | −13…−19 | FAIL |
| E91 post-shock drift daily (59a46b87) | swing | 32 | DN k2 FOLLOW H5 +149 t 1.15 n 43 | 1.15 vs 2.76 | −143 t −0.81 | info +153 t 1.33 n 20 | FAIL |
| E92 1–5 d mom/rev vol-targeted (18e5542b) | swing | 16 | N3 MOM long-only NW t 0.89 | 0.89 vs 1.86 | +8.8 bp/d t 0.93 | info −5.5 bp/d | FAIL |
| E93 BTC vs gold (PAXG) relative (7f41b26f) | swing | 16 | none positive in all of 2021–23 | — | — | — | FAIL |
| E98 dip in uptrend (cbb9fb91) | swing | 18 | none with n ≥ 30 and 3/4 years positive | — | — | — | FAIL |
| E94 holding combos (86293976) | hold | 8 | chosen H2 (E85 controller) | SMA timing fails shifted check | Sh 1.55 vs 1.53 | Sh −0.01 vs −0.08, CAGR −0.2% | FAIL (return < 0) |
| E97 H6 inverse-vol BTC/gold on untouched 2014–19 (9792bb1a) | hold | 1 | H6 (selected after seeing 2024–26, stated in plan) | allocation, no timing claim | (E94: Sh 2.13 vs 1.53, DD −8.5% vs −29%) | (E94: Sh 0.56 vs −0.08, DD −32% vs −54%) | **PASS → grade B** |

Handoff comparison, Sep–Oct 2026, account % at 6 bp/side (handoff in brackets): breakout 270 trades −25.6% (383, −29.6%);
compression 72, −11.5% (137, −14.6%); compression+confirmation 60, −7.8% (16, −1.6%); accepted retest 223, −21.9% (96, −8.1%);
failed auction 99, −5.2% (94, −4.6%); price-only model 15 trades, −0.30% (1, +0.25%). Over 2022–26 every family's gross
was 0 ± 3 bp, so the losses are costs. Movement timing (E87-B): big-move rate in the watch windows was 52% vs a 34% base
in 2025–26 (Sep–Oct 2026: 51% vs 32%; Nov: 47% vs 29%). Here the model BEAT the vol/clock control on log loss (0.613 vs 0.630),
which is the opposite of the handoff. That makes it information for sizing; it is not direction (E96: trading it loses).
FOMC 4 h follow, gross: 2024–25 +85 bp → 2026 −5 bp (handoff +64 → −13), n = 39 meetings 2022–26.

**Passed: btc_gold_invvol (hold, grade B, paper, max_leverage 1).** On the first UTC day of each month, set the BTC weight
to (1/σ60_BTC) / (1/σ60_BTC + 1/σ60_gold); gold (PAXG) gets the rest; long only, 1×. 2014–19, judged once: Sharpe 0.90 vs
BTC 0.88, CAGR +14.6% vs +46.3%, max DD −30% vs −84%, 4 of 6 years positive. 2020-09–23: Sharpe 0.71 vs 0.70, DD −28% vs −79%.
Weak points: it was picked after seeing 2024–26; the Sharpe edge is tiny outside 2024–26; returns are much lower in bull
markets. It is a drawdown tool. Leverage (2020–26): 1× DD −32%, 2× −57%, 3× −74%, 5× −92%, 10×/20×/40× wiped out.
Files: `bots/strategies/btc_gold_invvol.py`, `tests_bots/test_btc_gold_invvol.py` (weights and timing equal the research
for all 70 months 2021–26), approved.json entry. Paper only: the runner does not yet size orders by weight.

**Per horizon (the content intended for `edges/assets/BTC/FINDINGS.md`; the harness blocked this bot from creating that
file, so the lead should create it from this section):**
- *Day:* nothing passed. Gross edge ≈ 0 for every breakout-type rule; mean-reversion rules win 75–80% of trades but lose on
  rare deep moves; the weekend and CME clocks are not special; every rule that looked good in 2024 (gap follow +196 bp,
  FOMC follow, panic bounce) weakened or reversed in 2025–26. Best evidence remains the 30-coin E37/E38 watch rules. The
  BTC bot should log the E87-B movement-watch flag as a "stand aside / size down" input only.
- *Swing:* nothing passed. Best-evidence rule, LABELLED FAILED: go long for 5 days after a ≥ 2σ daily fall (E91). It made
  +153 bp per trade in 2025–26 (n 20, t 1.33), lost in 2024, and failed the luck check. Paper-log only.
- *Hold:* btc_gold_invvol (grade B, paper). The E85 controller is rejected as an edge: 2014–19 Sharpe 1.56 with DD −10%,
  but CAGR ≤ 12% and flat in 2025–26. SMA200 timing failed the shifted-signal check.
- *Current market (data to 3 Nov 2026):* BTC 77,442, which is 38% below the 6 Oct 2025 high of 124,628. It is −30% over a
  year but +22% over 120 days and above its SMA200 (73,151). The last 20 and 60 days are negative (−6.8%, −4.7%). Volatility
  is 27% annualised over 20 days and 33% over 60 days. The E85 controller would hold ~10% exposure. The inverse-vol BTC weight
  was 0.38 on 1 Oct 2026 and is 0.35 now.

## Gold (XAU) bot — E100–E115: nothing passed on any horizon (day, swing, hold)
Common rules `plans/E100_common_xau.md` (md5 78d284f7…). Code `edges/assets/XAU/code/`. Numbers
`edges/results/E101…E115_result.json` plus `E101_perp_description.json`; md5s in `assets/XAU/code/plan_md5.json`.
304 gold variants are logged in attempts.jsonl; 24 are empty rows from a first E114 run with a timestamp bug, rerun.
Costs: CFD 0.02%/side plus 6.5%/yr financing per NY rollover (stress 2×); daily rules 0.05% of turnover. Periods per the
brief. Day rules were searched on PAXG 2020–23 (hourly correlation with GC 0.984) and checked on GC 1h 2026.
Not available: Dukascopy (not attempted); BLS calendars answer 403, so CPI/NFP/PPI were skipped. FOMC dates come from
federalreserve.gov. Fetched: PAXG 15m, Binance XAUUSDT perp 15m/1h + funding, Yahoo DXY/^IRX/^TNX (`code/fetch_xau.py`).
**`edges/assets/XAU/FINDINGS.md` could not be created: this agent's file tool refuses new .md report files. This section
is the full findings, and the lead should copy it there.**

**E101 handoff re-run** (account %, 10k, 25 risk/trade, 6 bp/side):
| family | handoff Sep–Oct 26 | re-run, same sample (perp 15m) | PAXG 2025-01→26-10 | GC 1h 2026 |
|---|---|---|---|---|
| price-only model | 71 tr −0.71% | 14 tr −0.35% | 236 tr −4.9% (at CFD 2 bp: +5.5 bp/tr, t 1.52) | 25 tr −2.0% |
| break-even/side | ≈5.2 bp | 5.3 bp (14 tr) | 4.7 bp | <0 |
| breakout | 433 −36.3% | 272 −24.2% | 2,962 −255% | 299 −8.9% |
| compression | 118 −13.8% | 152 −14.5% | 1,646 −142% | 140 −4.3% |
| accepted retest | 82 −5.3% | 217 −19.5% | 2,298 −190% | 232 −6.2% |
| failed auction | 100 −8.2% | 97 −8.0% | 979 −89% | 75 −1.1% |
In NY 08–12 the model made +0.09% on 2 trades vs a constant short on the same bars −0.24%. Shorting every 08:00 NY lost
(−1.3% perp, −52% PAXG), so the claim that "constant short beat the model" is not reproduced. Weekend windows were flat
73.9% (perp) / 59.9% (PAXG) vs 82.8% claimed. The movement watch BEAT its vol/clock control on 15m (log loss 0.453 vs
0.476 perp, 0.510 vs 0.537 PAXG; large-move rate 21.8% → 38.4% in watch windows) but not on GC 1h (0.433 vs 0.411).
Perp vs futures (11 months, too short to judge): ρ 0.984; it trades 0.42% below GC; 29% of its hours fall in the CME
closure, with volatility 9 vs 35 bp/h; funding is paid every 4 h, about **+12.7%/yr paid by longs**.

| Plan | Horizon | Idea | Var. | Discovery best | Luck (real vs null p95) | Verdict |
|---|---|---|---|---|---|---|
| E102 | day | FOMC follow/fade 4 h | 4 | follow 60 m +14 bp, t 1.49 (26 ev.); 2024 +13 (8), 2025–26 +30 (16) | — | FAIL (t, events) |
| E103 | day | sessions Asia/London/NY, opens, outside-US | 16 | OUTUS long +0.7 bp, t 0.38 | 0.38 vs 0.13 | FAIL (nothing ≥ cost) |
| E104 | day | London fix 10:30/15:00 | 16 | AM fade −1.0 bp (gross +3) | −0.4 vs 0.29 | FAIL |
| E105 | day | CME break gap fade/follow | 12 | fade big gaps 2 h +1.2, t 0.58 | 0.58 vs 0.12 | FAIL |
| E106 | day | session range breakout, vol gate, maker fade | 20 | maker fade −0.4 (gross +3.6) | not needed | FAIL |
| E107 | day | intraday momentum | 12 | all < 0 | — | FAIL |
| E114 | day | hourly panic bounce / spike fade | 24 | spike-fade limit k3 H12 +20 bp, t 1.89 | 1.89 vs 3.41 | FAIL (luck) |
| E108 | swing | TSMOM 5–250 d, vol 10%, CFD-financed | 12 | 250 d long/flat, NW t 1.97 | 1.97 vs 1.85 | FAIL (t < 2) |
| E109 | swing | post-shock drift/reversal | 32 | 3σ down, follow 1 d +33 bp, t 1.87 | 1.87 vs 2.43 | FAIL (luck) |
| E110 | swing | DXY trend / 10y yields | 10 | DXY < MA200 long/flat, t 0.92 | 0.92 vs 1.77 | FAIL |
| E111 | hold | 8 trend/vol controllers + E85 | 9 | none beats B&H AND matched vol-only in 2016–20 and 2021–26 | only 12-1 mom ok | FAIL |
| E112 | hold | seasonality (months, Aug–Feb, TOM, weekday) | 5 | best-6 months on−off t 2.52 | 2.52 vs 3.46 | FAIL (reverses 2016–20) |
| E113 | hold | vol-managed gold (contaminated: E85/E111 control) | 2 | excess Sharpe 0.62 vs B&H 0.49 | 0.13 vs 0.08 gain ✔ | not a pass (2016–20 0.76 < 0.79) |
| E115 | hold | rotation gold/silver/cash | 3 | worse than gold in all periods | fails | FAIL |
Disclosure: the hold plans (E111/E112/E113/E115) and E102 report every registered variant in validation/FINAL by design.
None was selected from those numbers and none passed.

Holding, unfunded, cash in T-bills — Sharpe / CAGR / max DD for 2000–15 | 2016–20 | 2021–26:
- **buy & hold:** 0.57/9.3%/−44% | 0.86/12.4%/−17% | 0.75/13.0%/−27%.
- **via CFD swap 6.5%:** 0.21/2.3%/−58% | 0.42/5.2%/−25% | 0.40/5.8%/−31%.
- **vol-only 10%:** 0.78/7.3%/−29% | 0.87/8.3%/−13% | 1.04/10.2%/−13%.
- **E85:** 0.70/4.8%/−23% | 0.68/5.0%/−11% | 1.10/8.5%/−8%.

**Best-evidence rules (all LABELLED NOT PASSED, paper-watch only, nothing in approved.json, no strategy file):**
- *Day:*
  - Long gold outside US hours (17:00 → 08:00 NY): +0.7 / +7.4 / +5.8 bp (PAXG), +5.4 bp (GC 2026); t never ≥ 2, and the
    split was already seen in E3/E5.
  - The 15m price-only model: positive only if costs stay ≤ ~4.7 bp/side.
  - FOMC 1-hour follow: few events.
  - Gross intraday edges are 0–4 bp against a 4 bp CFD round trip: gold day-trading is a cost problem.
- *Swing:* 12-month trend, long/flat with a 10% vol target (t 1.97). The 6.5%/yr CFD financing is the main drag.
- *Hold:* vol-managed gold, min(1, 10%/max(vol20, vol60)) with cash in T-bills (E113).
  - It halves drawdowns (−13% vs −27% in 2021–26) and raises Sharpe in 2000–15 and 2021–26; luck check ok; whole-sample
    bootstrap p = 0.052.
  - It misses 2016–20 and is contaminated, so it is a drawdown limiter, not an edge. It gives up CAGR in bull runs
    (10.2% vs 13.0%).
  - Hold gold unfunded: CFD swaps and perp funding (≈ 6.5–12.7%/yr) eat most of gold's long-run return.
- *Leverage:* nothing passed, so there is no table. 20× (≈ −4.5% liquidation) and 40× (≈ −2%) are liquidated by ordinary
  bad gold days.

## Silver (XAG) bot — E120–E128: nothing passed on any horizon (day, swing, hold)
Common methods `plans/E120_common_xag.md` (8cb3848d). Code `edges/research_xag/`, numbers `results/E121–E128_result.json`.
197 logged attempts, about 170 distinct variants (E121 was run twice after a bug fix: FOMC window and in-sample model
selection; both runs are logged). Costs: CFD 0.04%/side for silver and 0.02% for gold + 6.5%/yr financing per night;
maker variants use perp costs. Hourly data is 1h only (no 15m) and is short, and the bar was not lowered for it.
BLS calendars returned 403, so CPI/NFP were skipped. FOMC dates are from federalreserve.gov.

| Plan | md5 | Var. | Discovery best | Luck (95th pct) | Validation | Final | Verdict |
|---|---|---|---|---|---|---|---|
| E121 handoff families 1h | 214c2b88 | 9 | failed auction −3.6 bp, t −0.4 (model's discovery = training, excluded) | grid t 0.97 | breakout −2.0; compr+conf +22.4 (t 1.1); model +1.6 (t 0.4) | info: breakout −16.6 (t −2.2), model −9.8 (n 393) | FAIL |
| E122 break gap / silver fix / ORB | 3528118b | 24 | ORB NY hi-vol +2.3, t 0.2 | grid t 1.15 | not promoted | info −25.7 | FAIL |
| E123A hourly shocks × vol gate | ead0af26 | 24 | z3 FADE high-vol h4 +19.3, t 1.2 (n 40) | grid t 1.70 | not promoted | — | FAIL |
| E123B maker dip limit (perp) | ead0af26 | 4 (+4 mirror) | k3 H4 +25.4 bp, t 3.47, n 254 | random −0.0 bp | **+44.9, t 2.82, n 108** | **−4.7, t −0.41, n 168 (ex-top5% −27.8)** | FAIL at FINAL → grade C watch |
| E124 gold/silver ratio MR + trend | 99ad36a4 | 18 | trend L20 silver +0.1 bp/day, t 0.03 | grid t 1.71 | −4.0 | info −1.9 | FAIL |
| E125 momentum/reversal + post-shock | 997a208b | 28 | MOM L10 long +2.4 bp/day, t 1.34 | grid t 2.43 | −2.3 | info +0.1 | FAIL |
| E126 hold: E85 / improvements / rotation | 13cd962b | 13 | E85: Sharpe 0.26/0.31 (val/final) vs B&H 0.63/0.46; best B 0.50; best rotation 0.47 | Sharpe 0.52 / 0.64 | — | — | FAIL |
| E127 residual reversal 1–5 d | cdd9350a | 12 | best t −0.37 | grid t 1.36 | −3.8 | info −3.1 | FAIL |
| E128 hold: MA gates (silver/gold/both) | 349a4ae4 | 12 | gold-MA200 + vol size Sharpe 0.44 | Sharpe 0.66 | — | — | FAIL |

- *Day:* the handoff's gold findings carry over to silver. Breakouts lose most, there is no direction edge, and the
  movement-timing model sees big moves (21–27% hit rate vs 14%) but has worse log loss than a vol-and-clock control.
  The cost share is the same as gold's (8 bp ≈ 10.6% of the average 4 h move), so the missing edge, not costs, is the
  problem. The maker dip limit (E123B) is the only rule that passed validation; it failed 2026.
- *Swing:* ratio mean reversion and ratio/residual trades are all negative. Silver momentum/shock rules fail the luck check.
- *Hold:* E85 as written fails (2%/yr, drawdown −15% vs −57%). Trend gates whipsaw on silver. The best-evidence risk
  tool is vol-only sizing (20% target: final Sharpe 0.48 vs 0.46, drawdown −31% vs −57%). Holding gold beat holding
  silver on Sharpe in every period.
- *Perp (info, too short to judge):* Binance XAGUSDT Jan–Oct 2026 saved to /home/user/data/metals/XAGUSDT_perp_*.parquet:
  about $790M per day, 0.993 hourly correlation with COMEX. **Longs paid about 20%/yr in funding** (4-hourly; 6.3% in
  Jan 2026). Weekends are quiet (11 vs 49 bp mean |hourly move|).
- *Leverage:* nothing passed, so there is no table. Silver fell −31% close-to-close on 30 Jan 2026. The watch rule's
  worst 2026 intrabar move was −16%, which liquidates 5× and above; 20×/40× die on ordinary days (2σ ≈ 4%).

## Lead — E140 gold pyramiding: add on strength, trail one stop (md5 791d7764…): FAIL
Owner's question: a signal trader starts small, adds while the move continues and exits fast when it turns. Tested on
XAUUSDT perp 1-minute (Dec 2025–Nov 2026) and PAXG 1-minute (2021–2025), momentum entries (5m close beyond the 60-min
range) and a random-entry control, trailing stop 1×ATR(5m), max 4 h, spread 0.20 USD per unit (each add pays it).
- XAU FINAL (Sep–Nov 2026), mean R per trade: SINGLE −0.02 (win 34%); PYR k0.5 N6 +0.71 (t 2.66, win 18%).
  But the RANDOM-entry pyramid did as well or better: +0.76 (t 4.35). The gain is gold's 2026 trend, not the entry.
  Doubled spread turns every momentum pyramid negative (−0.14 to −0.22 R).
- PAXG 2021–2024: every pyramid loses heavily (−0.5 to −0.9 R, t ≈ −10 to −12); 2025 (the big gold rally) positive.
  Pyramiding is a bet that the market trends: it pays in trend years and bleeds in ranges.
- Typical trade: 80% of pyramid trades lose; the average per unit of peak risk is negative (−0.3 to −0.45); a few big
  trend days pay for everything.
- At the trader's size (balance $560, 0.1 lot = 10 oz per unit), taking every momentum signal wiped the account within
  the first days of every period, every variant.
Verdict: FAIL (does not beat random entries; does not survive double costs). Recorded for the owner: adding to winners
only works while gold trends, and at 0.1 lot per add on a $560 account one choppy day ends it.

## Lead — E141 learn-from-losses cycle on gold pyramiding (md5 d32d08c1…): FAIL
Reflection on E140's DISCOVERY trades only (80 buckets examined: hour, weekday, 24h trend efficiency, volatility
percentile, daily-trend agreement). Losses and wins clustered in different places on the two gold series (perp: weekends
good; PAXG: weekends worst), so the only bucket ranking well on both was hour = 08 UTC. Filtered rule: XAU validation
+0.33R (t 0.48), FINAL −0.85R (t −4.5); PAXG validation −1.29R. The "lesson" from the losses did not carry forward.
New tool: edges/lib/reflect.py (counts every bucket it looks at) for future cycles.

## Lead — E142 movement forecast and WATCH-armed breakouts, BTC and gold (md5 5f8d4899…): forecasts of SIZE work, trading FAIL
15-minute bars; LightGBM trained on TRAIN, tuned on VALIDATION, judged on FINAL (BTC 2025–Nov 2026, gold perp Sep–Nov
2026, PAXG 2025). Control = volatility + clock only.
**When/how much (works):** big-move WATCH (top quarter of predictions):
| | base rate of a big 4h move | inside WATCH | median 4h range in WATCH vs outside | days with a WATCH |
|---|---|---|---|---|
| BTC | 34.6% | 54.1% | $1,266 vs $829 | 599 of 671 |
| Gold perp | 23.7% | 42.2% | $35.8 vs $18.6 | 64 of 74 |
| PAXG | 19.0% | 34.8% | $24.7 vs $13.0 | 260 of 334 |
AUC 0.66 (BTC) / 0.75 (gold) / 0.73 (PAXG) for 4h; 0.76–0.79 for "big move by the end of the day". Range-size error is
26–37% lower than "same as the last 4–8 h", but only 1–4% lower than the volatility+clock control (significant on BTC
4h/day and PAXG; not on the short gold-perp sample). An external claim of a 17–21% cut vs a vol/clock control is not
reproduced here. Most of the forecast is "volatility clusters and follows the clock".
**Which way (does not work):** direction AUC 0.51–0.53 everywhere; on gold perp the confident-direction calls were right
49% (4h). "Reaches +$4/+$7 before −$4/−$7" was predicted no better than by the control.
**Trading (all FAIL), FINAL mean per trade after costs:** WATCH-armed breakout BTC −14.5 bp (gross −0.5; t −11), gold
−0.9 bp at 2 bp/side (gross +3.2), +2.7 bp at a tight 0.20 USD round trip (t 1.52; validation −1.0 → fail), PAXG −20.
Every-bar breakout (control) −16 / −4 / −23. WATCH + direction model: +15 bp gross in training, −1 to −5 gross out of
sample (overfit). Fading the break: negative. WATCH roughly halves the breakout's losses but the break itself has no
follow-through after costs.
Use: WATCH is kept as an alarm ("a big move is likely in the next 4 hours; direction unknown") on the asset desks.

## Lead — E143 direction from positioning: top traders vs crowd, open interest (md5 2a8b2b87…): FAIL, one gold lead (grade C watch)
New data: Binance futures metrics (5m OI, top-trader and all-account long/short ratios, taker ratio), BTC 2022–Nov 2026,
gold perp Dec 2025–Nov 2026. 24 variants, entries at the next 15m open, 1m/5m path, random-entry control.
- BTC: every rule negative on FINAL after 0.07%/side. Before costs: follow-smart-vs-crowd 4h +2.3 bp, fade-crowd 24h
  +8 bp (train +35, validation +54, final +8: decaying). Model with positioning: AUC 0.537 (4h) / 0.531 (24h) vs
  price-only 0.533 / 0.506; confident calls right 55.5% (4h), not enough for the costs (−13.6 bp/trade, t −14).
- Gold: positioning made the model worse (AUC 0.50 vs 0.54; short sample). Rules P1–P3, P5: nothing.
- **Lead: P4 "OI-confirmed move" on gold** (open interest jumps ≥ 2σ over 4 h while price moved ≥ 2 ATR: follow the
  move). 4h hold: train −2.3 bp, validation +4.8 bp (t 0.80, n 48), FINAL +10.4 bp after 2 bp/side (t 2.35, n 41, win
  54%; control −5.7). 24h hold: FINAL +66.5 bp (t 2.76, n 16), validation +4.1 (t 0.21). Fails the pass mark (validation
  t < 1.5, tiny n, only 11 months of history, and BTC shows nothing for the same rule), so grade C: paper log only.
Verdict: FAIL. Positioning data adds little direction information on BTC; gold P4 goes to the forward watch list.

## Lead — E144 replication of the gold "OI-confirmed move" lead (md5 b8460baf…): stays grade C (forward paper log started)
Nothing re-tuned. Silver perp (Jan–Nov 2026), same rule: 4h hold FINAL +6.0 bp after 4 bp/side (n 41, t 0.49, win 54%;
random control −4.4), VALIDATION −10.3 (n 55); 24h hold VALIDATION +46.9 (t 1.07, n 28), FINAL +88.7 (t 3.59, n 20;
control +15.9). Gold neighbourhood (z 1.5/2/2.5 × move 1.5/2/3 ATR): FINAL positive in 9 of 9 cells (+3.8 to +14.8 bp),
VALIDATION positive in 5 of 9 (needed 6). Pooled gold+silver 4h: VALIDATION −3.2 bp (n 103), FINAL +8.2 (t 1.31, n 82).
Reading: consistent sign on FINAL in both metals and every nearby setting, strongest for 24h holds, but the Jun–Aug
validation window is flat/negative for 4h holds and samples are small (11 months of these markets exist).
Not promoted. edges/watch/oi_move.py now logs every signal forward as a paper trade (gold and silver, 4h version as
tested) and sends it to the alert channels labelled "watch-list, paper only"; ~50 closed trades decide.

## Lead — E145 "OI-confirmed move" on nine markets it had never seen (md5 2b55cb6a…): FAIL — the gold/silver lead is not replicated
Identical rule, no tuning. After costs, mean per trade (all history since listing):
platinum −8.4 / −11.0 bp (4h / 24h), palladium −14.4 / −25.2, copper −11.1 / −10.2, natural gas −12.8 / −12.4,
crude −31.4 / −42.3, QQQ −13.9 / −3.3, SPY −7.7 / −18.4, ETH −10.8 / +13.2 (t 0.5), SOL −22.9 / −29.3.
Pooled commodities: 4h −13.9 bp (t −5.9, n 820; random control −7.9), 24h −18.1 (t −3.2, n 506; control −2.3). Positive
in 0 of 5 commodity markets for both holds; worse than random entries.
Verdict: FAIL. The E143/E144 result on gold and silver is most likely a period effect (both metals trended hard in
Sep–Nov 2026), not a property of open-interest jumps. The forward paper log (edges/watch/oi_move.py) keeps running as
grade C, now with this evidence against it; it is not to be promoted without ~50 forward trades.

## Lead — E146 weekly gold/silver direction from CFTC positioning (COT, 2006–2026) (md5 41f5fee7…): FAIL
New data (publicreporting.cftc.gov, managed money and producers, acted on the Monday after publication). Annual return
after costs, DISCOVERY / VALIDATION / FINAL (Newey–West t on FINAL):
gold: fade crowded funds −1.2 / +1.8 / −3.6% (t −1.4); follow fund flows −6.1 / +1.8 / −6.9% (t −1.7); follow producers
−1.1 / +1.3 / −4.7% (t −1.4); "long unless crowded" Sharpe 0.59 vs buy-and-hold 0.79 on FINAL.
silver: fade −4.1 / −0.4 / +0.9%; flows −1.6 / −2.8 / +1.7%; follow producers −2.4 / +1.3 / +15.5% (t 1.9, validation
t 0.31: not passed); long-unless-crowded = buy-and-hold. Gold-vs-silver crowding spread: +4.0 / −0.6 / −0.8%.
Verdict: FAIL. Futures positioning does not time gold or silver week to week. Latest (report acted 9 Nov 2026): gold
funds neutral (z −0.45), silver funds unusually light (z −1.6), producers unusually un-hedged in both (z +2.3 / +1.8).

## Lead — E147 the Profit4Life gold template on random entries, and a fib-pullback entry (md5 bf144f09…): fib FAIL; template explains most of the recap
Template from the owner's screenshots: stop 10 USD, targets every 5 USD to +25, recap ticks a win when TP1 is reached
and books the furthest target reached (×10 pips), a loss is −100.
A. 20,000 coin-flip entries on gold (07–20 UTC weekdays, Dec 2025–Nov 2026): TP1 reached before the stop 66.2% of the
   time; recap +42 "pips" per trade; a week of 13 such signals: median +550 recap pips, 10th–90th percentile 0 to
   +1,100, positive in 89% of weeks, 69% ticks. Money result of the same coin flips: −0.22 USD/oz per trade (all out at
   TP1) and −0.23 (fifths, stop to entry after TP1): the 20-cent spread, nothing else.
   Their recaps: week 7 gold 11 rows, 64% ticks, +920; week 8 gold about 12 rows, +2,210 (rows of 340–720 pips are
   beyond TP5, so they book past the last target). Week 7 is inside the coin-flip range; week 8 is above its 90th
   percentile under my capped accounting. Two weeks cannot separate skill from the template.
B. Fib pullback (limit at the 50% / 61.8% retracement of a ≥3 ATR 15m impulse, same template): 50%: train +0.71 USD
   (t 2.3), validation +0.08, FINAL −0.32 (control −0.29); 61.8%: FINAL −0.85. FAIL.

## Lead — E148 replay of the Signal Lab's seven setups on gold (11 months) and BTC (2024–2026) (md5 ea55b16d…)
Unchanged live code replayed bar by bar; R = fifths with the stop moved to entry after TP1, after spread.
Every setup wins 60–70% of the time (the template) and averages about zero: gold −0.15 to +0.32R, BTC −0.07 to +0.09R on
FINAL. By the rule fixed in the plan:
MUTED (negative in validation and final): gold trend-pullback with the trend (FINAL −0.15R, t −2.4), gold big-move
both sides (−0.10 / −0.21R; validation −0.30 / −0.33, t −2.9 / −3.5), BTC trend-pullback with the trend (−0.06R, t −1.9),
BTC stretch-fade with the trend (validation −0.19, t −2.0). These are still alerted as events and scored, with no trade plan.
BACKTEST+ (positive in validation and final, t ≥ 2 on final): gold session-drive with the trend (validation +0.17R,
FINAL +0.32R, t 2.25, n 22; but TRAIN −0.24R, so weak evidence). Nothing on BTC.
Following a big hourly move in gold loses: by the time it shows on a closed 15m bar, the move is mostly done.

## Lead — E149 Signal Lab replay on silver, ETH and SOL + cross-market view (md5 f763f098…)
Same code and rule as E148. FINAL average R per signal (gold / BTC / silver / ETH / SOL):
trend-pullback with trend −0.15 / −0.06 / −0.26 / −0.14 / −0.04 (negative on all five) · breakout with trend
0.00 / −0.03 / −0.27 / −0.15 / −0.19 · breakout against trend +0.12 / +0.01 / +0.07 / −0.03 / −0.01 · fib pullback with
−0.00 / −0.01 / −0.18 / +0.04 / −0.01, against +0.06 / −0.03 / +0.08 / +0.01 / −0.07 · session drive with
+0.32 / +0.03 / −0.05 / +0.06 / −0.06, against negative on all five · daily bias with trend +0.01 / +0.09 / −0.03 /
+0.01 / +0.05 (positive on 4 of 5 but tiny) · big move against −0.21 / +0.01 / −0.44 / −0.10 / −0.17.
Muted on every market (negative on ≥4 of 5): trend-pullback with trend, breakout with trend, fib pullback with trend,
session drive against trend, big move against trend; plus the per-asset muted cells. No cell earned BACKTEST+ beyond
gold's session drive. Pattern: on closed 15-minute bars, joining a move that is already with the trend loses on these
markets; nothing is reliably positive.

## Lead — E150 after a break: accepted or rejected in the next 15 minutes (md5 7641bece…): FAIL
Five markets (gold, BTC, silver, ETH, SOL), lab template and scorer. Pooled FINAL average R per trade: follow after
ACCEPTANCE −0.065 (t −3.0, n 1,310, positive on 0 of 5 markets); fade after REJECTION −0.035 (t −1.7, n 1,625, 1 of 5);
controls: follow every break −0.068, fade every break −0.034. Waiting 15 minutes to see whether a break holds adds
nothing: neither side is predictable from the first minutes after the break.

## Note — external repo Jakeschincariol/day-trader-skill (reviewed 15 Nov 2026)
MIT, 11 Claude skills for US stocks (Yahoo/SEC/House data): scanner, news, entry timer (closed-bar breakouts), exit
planner (stop/target before entry), "time machine" (bootstrap replay of the last 60 days of 5m bars + every past firing),
risk gate, sizing, alerts, paper broker. No edge claim and no test results of its own. Adopted ideas: a per-signal
history line in the Signal Lab (how this setup did on this market's own recent history, from the E148/E149 replays)
and, next, a daily risk gate for the paper record. Its code is not vendored (stocks, Yahoo); kept for reference only.

## Lead — E151 stop-and-reverse after a Signal Lab stop-out (md5 7e70e04b…): FAIL
After every lab trade that hit its stop, trade the other way from the stop price (same R and targets). Pooled FINAL
average 0.00R (n 1,869, t 0.0), VALIDATION −0.05R; random direction at the same moments −0.01R. Gold: validation +0.12R
(t 2.1) but FINAL +0.01R; silver −0.06; BTC +0.02; ETH −0.00; SOL −0.03. A stop-out says nothing about the next move.

## Lead — E152 US news surprises (Forex Factory calendar, 598 events 2020–2026) → gold and BTC direction (md5 c2555513…): FAIL
Data found via GitHub search: ehsanrs2/forexfactory-scraper (high-impact calendar with actual/forecast; times checked).
Entry 2 minutes after the release (fade the dollar surprise) or 5 minutes after (follow the first move), held 1h / 4h.
FINAL (2025–Jan 2026) after costs: gold fade 4h −13.6 bp at the PAXG cost (gross +6.4, right 55.5%, n 119; at a perp's
2 bp/side ≈ +2.4 bp, too small and validation was −0.0 gross); gold follow-5m −17.7 / −18.1 bp; BTC every variant negative
(fade 4h −45.7 bp). The direction of the surprise does not tell where gold or BTC go after the first minutes.
What news DOES give: size. Gold's median 1-hour range after a high-impact USD release is 0.42% vs 0.29% at the same clock
time on other weekdays (+45%, n 664, PAXG 2023–2025). Used as a timing alert ("news in 30 minutes"), not a direction.

## Lead — E153 Smart Money Concepts, causal versions (md5 fd52ca82…): FAIL, plus a scorer bug found and fixed
The library (joshyattridge/smart-money-concepts) has look-ahead: fvg() uses the next candle and swing_highs_lows() a
centred window, so its signals cannot be backtested as-is. Causal rules on 15m bars, five markets, lab template.
Pooled FINAL average R: fair-value-gap retest −0.045 (t −2.2, n 3,038; positive on 1 of 5 markets), with the 1h trend
−0.036; order-block retest −0.024 / with trend −0.038; liquidity sweep and reclaim −0.074 (t −6.2, n 5,796) / with trend
−0.069. Silver, ETH and SOL lost on every rule.
The one positive cell (BTC fair-value-gap retest +0.058R, t 2.7, 76% wins) was an artefact: for a LIMIT entry filled
inside a bar, the scorer also counted targets touched earlier in that same bar. Fixed in edges/auditor/core.py (no
target on the fill bar of a limit fill; market fills unchanged, so E148–E152 are unaffected). Re-run: BTC FVG −0.069R
(t −2.6), gold FVG −0.070R.

## Lead — E154 higher-timeframe filter for the Signal Lab (md5 see registry): FAIL — the bigger trend does not help
From the 15 Nov BTC loss (a pullback BUY inside a 4h/daily downtrend). Five markets, lab replay. Pooled FINAL average R:
signals AGREEING with both the 4h and daily trend −0.035 (n 2,820, positive on 0 of 5 markets); MIXED −0.065; against
both (CONFLICT) −0.036 (n 2,346). Validation: −0.047 / −0.030 / −0.016. Trading with the bigger trend is no better than
against it for these setups; the BTC loss was not caused by ignoring the bigger trend. No filter added.

## Lead — E155 targets from what the market has been doing (owner's request) — ADOPTED (realism, not an edge)
TP1/TP2/TP3 = the move reached before a 1R adverse move in 60% / 40% / 20% of the 4-hour windows of the previous 3 days.
Same signals, gold + BTC + ETH. Pooled FINAL: adaptive −0.031R vs fixed ladder −0.022R (n 4,271), TP1 reached 65.9% vs
65.8%; VALIDATION −0.020 vs −0.015. Within the plan's 0.02R tolerance, so the lab now sends targets sized to the
market's recent behaviour, each with how often it was reached. Neither version has an edge.

## Lead — E156 trading the movement forecast with BTC option straddles (indicative pricing) : FAIL
WATCH (E142 BTC model) entries, 1-day ATM straddle priced at DVOL x m, held 4h, 3% round-trip cost. FINAL (2025–Nov
2026, n 1,527): −1.3% of premium per trade at m 1.0 (t −1.9), −4.2% at 1.2, −6.1% at 1.4 (the realistic short-dated
level); validation −3.9 / −6.1 / −7.5%. Controls (every 4h): −4.5 / −6.6 / −7.9%.
Realised 4h volatility / implied: 0.86 in WATCH windows vs 0.70 in ordinary ones (FINAL). The movement forecast is real,
but the options market already prices more movement than arrives even in WATCH windows, so buying it loses.
The mirror image (selling options in ordinary windows, realised 0.70 of implied) is the textbook volatility premium;
it carries rare, very large losses and needs margin — not suitable for the owner's account; not pursued.

## Lead — E157 does order-book liquidity control movement? (Binance bookDepth archives, BTC 2023–2026, gold 2025–26)
New tool: edges/data/fetch_depth.py (free 30-second depth within ±0.2–5% of price, stored as 5-minute rows).
SIZE: a thin book does mean bigger moves on BTC: median next-4h range 1.25% when depth within ±1% is in its thinnest
fifth vs 0.99% in the middle and 0.95% in the thickest fifth (FINAL, n 64k bars). On gold the reverse (0.39% vs 0.60%),
because gold's book is thinnest in quiet hours.
DIRECTION: on BTC, more bids than asks within 1% predicts the next hour slightly in all three periods (rank IC 0.058 /
0.033 / 0.035 train / validation / final) — the first direction feature consistent everywhere. But most of it is
short-term mean reversion seen through the book (imbalance vs the past hour's return: correlation −0.39 to −0.48); net of
past 15m/1h/4h returns the IC is 0.018 / 0.011 / 0.020. As trades: "follow the book" made +2 to +9 bp gross per trade
(right 53–58%), −5 to −12 bp after 0.07%/side taker costs (FAIL); the opposite ("liquidity magnet") lost. Gold: no
consistent sign (final IC −0.02). Verdict: FAIL as a rule; BTC book imbalance kept as a candidate feature, and as a
maker-only rule for a future test (needs a registered plan: gross 5–9 bp vs 4 bp maker round trip).

## Live review, 17 Nov 2026 (first 2 days of the 15-minute Signal Lab, read from the Observer's journals)
104 signals closed, average −0.25R (t −3.2) — all markets, mostly logged only. Signals SENT with a trade plan: 8, average
−0.74R (6 stopped out): mainly breakouts against the 15m trend, which the backtests had rated "not proven bad" (≈0R)
rather than good; live 12 signals / 4 separate hours at −0.90R. Changes: (1) trade plans now need POSITIVE evidence
(BACKTEST+, EARNED live, or a live PROMISING/CONFIDENT grade); everything else is an alert without a plan; (2) the
self-learning counts signals that fire in the same hour on several markets as one result (they move together; the
07:00 daily-bias signals were 12 signals but 1 moment), and needs 15 separate hours before muting/earning; (3) reasons
quote the real TP1 distance (targets are adaptive now); (4) the journal covers the owner's five markets in detail, other
coins as a summary, a live scoreboard by setup, and the record of signals actually sent.

## Lead — E158 BTC order-book pressure with limit (maker) orders: FAIL
Limit entry at the signal close, filled only if traded through within 15 minutes; limit exit (else market). Net per
trade, VALIDATION / FINAL: z1 follow 1h +1.8 / −2.4 bp (t 0.7 / −1.4); z1 follow 4h +4.0 / +0.6 bp (t 0.8 / 0.2);
z5 follow 1h −3.5 / −3.9; z5 follow 4h +1.6 / +2.3 bp (t 0.2 / 0.5; random direction with the same fills +1.9).
Cheaper execution brings the book signal to about zero, not into profit; fills through a limit select worse trades.

## Lead — E159 daily bias with the trend on BTC 2022–2023 (never-examined data): FAIL
S6 with the trend: 411 signals, −0.033R (t −1.0; 2022 −0.02, 2023 −0.05). The 12/12 live win on 16 Nov was one market
moment, not evidence. All other lab setups on this untouched data: −0.13R (breakout against the trend, t −3.1), −0.11R
(breakout with), −0.10R (session drive against), −0.08 / −0.07R (pullbacks), −0.05R (trend pullback, stretch fade);
only big-move-with-trend was mildly positive (+0.063R, t 1.2). This independently confirms the 17 Nov change: trade plans
only with positive evidence, and breakouts against the trend are not one.

## Lead — E160 gold session drive with the trend on 5 years of PAXG (2021–2025): BACKTEST+ REMOVED
The only cell with a BACKTEST+ tag: −0.033R per signal (n 523, t −0.96; years −0.22 / −0.04 / +0.08 / −0.00 / +0.05).
Its +0.32R on the gold perp's last 11 months was a short-sample effect. Tag removed: no setup now has positive evidence,
so the lab sends no trade plans until a setup earns them in its live record (PROMISING after 15+ closed with a positive
average; EARNED via the hour-clustered learning). Other setups on PAXG: stretch fade with the trend +0.077R, with the
others between −0.19 and +0.02R.

## Lead — E161 mass search: 100,000 rule backtests + 100,000-rule null (md5 038725c0…): NOTHING beyond luck
50,000 random rule draws per asset (1–3 of ~60 conditions × long/short × hold 1/4/12/24 h); after merging duplicates
20,061 distinct rules on BTC and 19,232 on gold (PAXG) — essentially the whole space of 1–3-condition rules — plus the
same 100,000 draws on sign-scrambled returns (the luck baseline). Costs: BTC 0.14%, gold 0.04% round trip.
| | best DISCOVERY t | pass VALIDATION (of top 100) | pass FINAL |
|---|---|---|---|
| BTC real | 6.4 | 25 | 0 |
| BTC null | 3.0 | 3 | 0 |
| Gold real | 6.2 | 16 | 0 |
| Gold null | 2.9 | 2 | 0 |
Reading: 2020–2022 had real structure (discovery t 6 vs 3 for luck; far more rules survive 2023 than the null) — it was
mean reversion: BTC "fell over 1h and 24h (and 72h) → long for 12–24h", gold "rose over 1h above its 20-hour average →
short 4h". On 2024–2026 (FINAL, non-overlapping trades) the best BTC dip-buys are still positive after costs (+9 to +19 bp
per trade, n 174–463) but t ≤ 1.1, and gold's +6 bp (t 1.1); none passes t ≥ 2 with every year positive. The effect has
weakened to below what can be distinguished from noise. No survivors, so no Monte Carlo was run.

## Lead — E162 candle memory: "what came next after candles like this one" (md5 ae889ac7…): REAL INFORMATION, NO TRADE
Each closed 15m candle is described by 26 numbers (shape of the last 4 candles in ATR units, 1h/4h/24h move, place in the
day's range, distance to 20/50 averages, volatility rank, session, weekend). The 200 most similar past candles (memory
refreshed monthly, never containing the future) vote on what follows. FINAL period (data it never saw):
| | next candle AUC | next hour AUC | next 4h AUC | big move in 4h AUC | confident 10%: right | shuffled memory | trade net per trade |
|---|---|---|---|---|---|---|---|
| BTC (2025-26) | 0.533 | 0.530 | 0.533 | 0.740 | 56.7% | 0.501 | −13.2 bp (t −11) |
| Gold PAXG (2025) | 0.534 | 0.552 | 0.547 | 0.702 | 60.6% | 0.501 | −3.7 bp (t −10) |
| Gold perp (Sep–Nov 26) | 0.521 | 0.524 | 0.547 | 0.751 | 58.0% | 0.498 | −0.5 bp |
| Silver perp | 0.537 | 0.516 | 0.526 | 0.749 | 54.0% | 0.500 | −3.0 bp |
Reading: candle patterns DO carry direction information (AUC 0.52–0.55 against 0.50 for a shuffled memory, holding up
across validation and final), and they predict WHEN a big move comes very well (0.70–0.75). But the typical next-hour
move it gets right is smaller than the cost of trading it, so taking its confident calls loses after costs. Deployed as
an information bot (edges/memory/live.py): predicts every candle on the five markets, scores itself, and adds every
finished candle to its memory. It becomes a candidate filter for lab signals only after 500+ scored predictions per
market show ≥ 52% (registered test).

## Lead — E163 candle memory that learns from its mistakes (md5 3d56d65d…): BETTER PREDICTIONS ON 4/4, STILL NO TRADE
Variants walk-forward on E162's data and periods. D = look-alike candles on a richer description (adds the 1h and 4h
candle, yesterday's high/low, today's open, colour streak, weekday) averaged with gradient boosting retrained monthly.
E = a MISTAKE MODEL trained only on D's own earlier out-of-sample rights and wrongs, deciding when D makes a call.
| FINAL | E162 AUC | D AUC | D right | E calls right | share of candles called | best trade net (any variant) |
|---|---|---|---|---|---|---|
| BTC 2025-26 | 0.530 | 0.541 | 52.9% | 55.9% | 32% | −9.6 bp |
| Gold PAXG 2025 | 0.552 | 0.560 | 53.2% | 55.9% | 45% | −2.4 bp |
| Gold perp Sep–Nov | 0.524 | 0.541 | 52.2% | 54.9% | 29% | +2.3 bp (B, n 72, not significant) |
| Silver perp Sep–Nov | 0.516 | 0.527 | 52.4% | 56.0% | 34% | −2.9 bp |
D was chosen on VALIDATION (best or tied on all four) and beats E162 on FINAL on all four. The mistake model adds
+2.5 to +3.7 points of accuracy on the calls it approves (its own AUC 0.52–0.54: it can partly tell when it will be
wrong). Where it is wrong most (BTC, VAL+FINAL, ~99k candles): close votes 51.6% vs 55.7% otherwise; calls WITH the
24h move 51.6% vs AGAINST it 54.2% (it is best at fading); late session (20–24 UTC) and weekends best (56%). Every
trade test is negative after costs: being right 56% of the time on 1-hour moves does not pay the spread.
Deployed: edges/memory/live.py (retrains every 15 min on all memory, explains every wrong call in mistakes.csv,
mistake model retrained every run on the replay + every live result) and edges/memory/review.py (daily self-review:
re-tunes its call threshold and blocks situations where it is reliably wrong, only if the change holds on newer data).

## Lead — E164 direction call only when a big move is expected (md5 71570a3e…): FAIL
Same predictions; trade only when the mistake model approves AND P(big move in 4h) is in the top 20% (fixed from the
warm-up). Exits 1h and 4h, no overlapping trades. Every market and exit is negative on FINAL (BTC −13.6 / −15.4 bp,
PAXG −3.0 / −5.1, gold perp −4.8 / −8.2, silver −2.4 / −1.5) and no better than the coin-flip control. Why: "big move"
is measured relative to recent volatility, so those candles do not move more in price (BTC 31 vs 30 bp average 1h
move), and the direction accuracy on non-overlapping trades falls to 50–56%.

## Lead — E165 follow or fade by market phase (md5 5216aad5…): FAIL — at the lab's trigger points direction is a coin flip
Owner's observation: the 9 plans sent lost −0.77R as called and would have made +0.44R flipped (all 105 live: −0.23R vs
−0.18R). Replay of the seven setups on gold, silver, BTC, ETH, SOL (19,809 signals), each scored as called AND mirrored:
| pooled FINAL | follow (as called) | fade (flipped) | R1 phase switch (learned on discovery) | R2 online flip (last 20) | R3 R2 + skip | R2 shuffled |
|---|---|---|---|---|---|---|
| avg R (t) | −0.041 (−2.8) | −0.041 (−2.9) | −0.035 (−1.5); discovery +0.068 | −0.059 (−4.9) | −0.061 (−4.5) | −0.034 |
Following and fading lose the SAME amount: the loss is the trade template (spread, stop and target placement), not the
direction. Signals against both the week and the 20-day trend: as called −0.042R, flipped −0.038R (n 5,414); with both:
−0.042 / −0.038. Learning the side from recent results is worse than chance (results do not persist). The live flip
win is 9 signals in one strong sell-off; history says flipping is not a rule.

## Lead — E166 big picture: week/month regime and money flow → next week (md5 ea697f90…): FAIL (one near miss)
Weekly, hold one week, costs BTC 0.14% / gold 0.04%. FINAL = 2024-01..2026-11 (150 weeks).
| | 2019–22 | 2023 | 2024–26 | 2024–26 total |
|---|---|---|---|---|
| BTC always long | +0.99%/wk | +1.93 | +0.31 (t 0.6) | +46% |
| BTC money flow (stablecoin supply 4w up → long, down → short) | +1.15 | −0.48 | +0.90 (t 1.8) | +135% |
| BTC momentum 12w + money flow agree | +1.17 | −0.28 | +0.45 (t 1.1) | +67% |
| BTC logistic (all) | +1.63 | −1.24 | +0.01 | +1% |
| Gold always long | +0.15 | +0.20 | +0.42 (t 1.9) | +63% |
| Gold momentum + dollar agree | −0.06 | −0.00 | +0.35 (t 2.4) | +52% |
The owner's idea (money leaving crypto drives prices down) is the best of the BTC rules over 2019–26 but lost in 2023,
so it does not pass. Shown daily as information in the big-picture report (edges/observer/bigpicture.py) with its record.
Now (17 Nov): stablecoin supply −5.0% in 4 weeks (−$15bn), BTC −20% in 4 weeks, Fear & Greed 12; all five markets in
a down trend.

## E168 Big move in PIPS (absolute) - PASS on Bitcoin and gold, FAIL on silver (20 Dec 2026)
Plan md5 66ac124a (registered as E167_abs_bigmove, renamed E168: E167 was taken by the daily order-flow plan). Trigger: the live candle memory's "big move in 4h" (range > 4x 15m ATR) came true 66-75% vs ~50% base,
but those windows moved the SAME or FEWER pips than usual (gold median 4h range 0.21% when flagged vs 0.76% otherwise):
it spots quiet markets. Target here: next-4h range in the top 20% of the previous 20 days (past-only threshold).
Alert = top 5% of model scores (cut fixed on discovery). Precision at the same alert rate:

| Market | Period | Base | Model | Hour-of-week schedule | Volatility now | Median 4h range when alerted vs all |
|---|---|---|---|---|---|---|
| BTC | validation | 21% | 69% | 57% | 60% | 2.19% vs 1.06% |
| BTC | final (Oct 2025-Dec 2026) | 21% | **78%** | 57% | 54% | 2.41% vs 1.13% |
| Gold | validation | 19% | 53% | 45% | 39% | 1.02% vs 0.59% |
| Gold | final (Sep-Dec 2026) | 21% | **67%** | 58% | 44% | 1.31% vs 0.61% |
| Silver | validation | 18% | 38% | 52% | 31% | fail |
NAS100/US30: 60 days only, not eligible. Caveat: windows overlap (one move = several alerting candles); live alerts are
capped at one per market per 4h. Out-of-sample check 6-20 Dec (model fit before 6 Dec): BTC 0/2, gold 1/4 reached the
top-20% bar (base rate only 10% then - the bar was inflated by the 3-6 Dec crash), but alerted windows did move more
than normal (BTC 1,340 vs 973 pips; gold 410 vs 250). Live from 20 Dec: edges/memory/bigmove.py, scored and posted.

## Lead — E169 trade-template redesign on the Signal Lab's own setups (md5 1562a82f…): FAIL — the template is not the problem
9 templates (current ladder; 1R/2R; 1R/3R; 1.5R/1.5R; 2R chandelier trail; break-even then trail; 2R stop + 4h exit;
3R stop + 24h exit; half at 1R + trail) on every lab signal replayed from the bots' 15m memory (BTC 2022-26 9,638
signals, gold 2,200, silver 2,031), each also run on RANDOM direction at the same moments. Pooled FINAL avg R after
costs: current ladder −0.22 (random −0.24); best, 2R chandelier trail −0.11 (random −0.21) and 3R/24h −0.13 (−0.19).
Best per setup chosen on discovery was the 3R/24h template for all seven; none passed (S7 big move: disc +0.34 t 1.8,
val −0.13, final +0.10 t 0.4). Why: before costs every template is ≈ 0R on every market (BTC −0.03, gold ≈ 0,
silver −0.05 for the current ladder), and the same as random direction; costs are 0.12–0.22R per trade because the
lab's stops are 0.3–0.7% of price. Stops and targets only reshuffle a zero; they cannot create an edge. Template kept.
Indices (60 days, not judged): NAS100 2R trail +0.21R, US30 all negative — noise at this size.

## Lead — E170 order book, liquidations, open interest, funding, taker flow -> direction (md5 507eae7d…): FAIL
The bots' Recorder, 17 Nov - 20 Dec 2026 (33 days, a snapshot every 15 min), BTC / gold / silver; 7 rules with the
direction fixed in the plan, 1h and 4h, non-overlapping samples; discovery 17 Nov-3 Dec, validation 4-11 Dec, final
12-20 Dec. 46 cells: NONE passed (positive in all three periods with final t >= 2). Gross effects are a few bp against
costs of 4-14 bp. Most consistent pattern (backwards to the plan): BTC book imbalance (more bids within 0.25-1%) was
followed by a slightly LOWER next hour in all three periods (gross -0.5 to -8 bp; net t -1.5 to -5) - resting bids
look like absorption/spoofing rather than demand, but the size is far below the cost of a trade. Liquidation fade
(H2): BTC -1 to +16 bp gross, gold -1 to +4, silver negative - no bounce after liquidation bursts at 1h/4h. Funding and
long/short crowding (H4/H6): inside noise. At E168 big-move moments (H7) only 13-14 BTC and 9 gold cases in discovery:
book side did not pick the break (-17 / +1 bp). Caveat: 33 days, one regime (post-crash). The Recorder keeps running;
re-run with the same plan at 3 months (file edges/lead/e170_book.py, same md5).

## Lead — E171 intraday lead-lag: other markets' last hour -> our next hour (md5 f0f426be…): FAIL
Yahoo 1h Aug 2024 - Dec 2026 + BTC from the 15m memory; leader's last hour beyond its 70th percentile (past 20 days).
Final (May - Dec 2026) gross bp per trade / hit rate: NQ->BTC -3.2 / 46%, ES->BTC -2.7 / 47%, DXY->gold (opposite)
-0.1 / 49%, US10Y->gold -0.0 / 48%, BTC->NQ +0.8 / 50%, gold->silver -2.1 / 49%, DXY->silver +0.2 / 49%,
NQ->gold -1.4 / 48%. Nothing passes; BTC->NQ is the only rule positive gross in all three periods (+0.5 / +1.6 / +0.8 bp)
but below a 2 bp round trip. Cross-market information is priced within the hour.
(^TNX bars start at :20, so its last finished bar is used; the 20-day threshold needs 60 past values - both fixed after
a first run returned no ^TNX trades; L1-L3 numbers moved by < 0.6 bp.)

## Lead — E172 Bitcoin "CME gap fill" (md5 23c366c9…): FAIL — the belief is backwards
236 weekends 2022-06 -> 2026-12 (OKX perp 15m), 108 gaps >= 1% between the CME Friday close and Sunday reopen.
Gap touched within 24h vs a random level at the same distance: discovery 33% vs 49%, validation 42% vs 46%, final 38%
vs 47%; within 7 days 67-79% vs 69-80%. Gaps get "filled" no more (within a day, LESS) than any level that close.
Fading the gap after costs: G1 target = fill, 1:1 stop: -94 / -75 / -42 bp (t -2.8 / -1.0 / -1.0); G2 hold 24h:
-160 / -90 / +5; G3 half-gap target: -78 / -101 / -51. If anything the weekend move continues (fading lost in 8 of 9
cells), but following the gap was not in the plan; it would need its own plan and fresh data (about 25 gaps a year).

## Lead — E173 clean re-test of E168 with Astra's review fixes (md5 3e1bc386…): PASS Bitcoin, FAIL gold and silver
Fixes from Astra (issue #3): rows with gapped past/next 4h dropped (weekends, daily closes); 4h15m purge before each
split; threshold locked from training predictions; alerts de-clustered 1 per 4h; verdict on independent days; baselines
at the same alert count (volatility now, hour-of-week). Gate: >= 30 alert days, >= 2x base, >= best baseline + 5 pts,
day-clustered t >= 2, in validation AND final.
| Market | Period | Alerts (days) | Precision | Base | Vol-now same count | Hour-of-week same count | Day t |
|---|---|---|---|---|---|---|---|
| BTC | validation | 238 (141) | 71.0% | 21.1% | 50.8% | 54.6% | 12.4 |
| BTC | final | 217 (122) | 71.9% | 20.7% | 36.9% | 57.6% | 11.6 |
| Gold | validation | 27 (26) | 74.1% | 19.3% | 33.3% | 48.1% | 6.1 |
| Gold | final | 39 (33) | 64.1% | 21.1% | 30.8% | 61.5% | 4.4 |
| Silver | validation | 24 (24) | 29.2% | 17.7% | 29.2% | 50.0% | 1.2 |
| Silver | final | 37 (31) | 62.2% | 21.4% | 32.4% | 70.3% | 4.3 |
BTC alerts were followed by a median 4h range of 2.1-2.3% vs 1.1% normally. Gold fails: too few alert days in
validation and only +2.6 points over the clock-only baseline in final (most of its skill is "New York hours").
Action: gold's live big-move alert removed (none had been sent); Bitcoin's stays. Astra's M01 (1h bars, 2h horizon,
ridge logistic, 2018-26) independently found the same pattern: BTC 67% vs 21% base, direction negative everywhere.

## Lead — E174 trading the break at BTC big-move alert moments (md5 5fc11933…): FAIL
E173 alerts (BTC, purged, locked threshold, 1 per 4h). Past-hour range at the alert; costs at the owner's broker spread
(USD 10) and 0.14% stress. Net bp per trade at USD 10, validation / final (trades ~200 each):
B1 stop orders both sides, 2x-range target: +16.5 (t 2.3) / -10.8 (t -1.0) - chosen on validation, fails final.
B2 wait for a 15m close outside, follow: +2.4 / -17.5. B3 fade the break (the owner's "fakeout" idea): -5.4 / -0.7,
win rate 10-15%. Random direction at B2's entries: -5.9 / -12.0 (control flaw: random sides whose stop was already
crossed were skipped, so it has ~half the trades). Knowing a big move is coming does not tell which side breaks, and
neither following nor fading the first break pays after costs.

## Lead — E175 follow the BTC weekend move (md5 0afeea0b…): FAIL on fresh data
Idea from E172 (fading CME gaps lost). Fresh sample: Binance BTCUSDT 15m 2019-06 -> 2022-05, 96 weekends with a gap
>= 1%. Net bp at the owner's spread (USD 10), discovery / validation: F1 follow, stop at Friday close, 1-gap target:
+42.8 (t 0.67) / -37.4 (t -0.64) - chosen on discovery, fails validation; F2 hold 24h: -15.2 / -20.7; F3 2-gap target:
+34.5 / +66.3 (t 0.45 / 0.83). On the already-seen 2022-26 weekends the same rules show +46 to +90 bp (t 1.3-2.8):
the pattern that suggested the idea does not repeat on data it was not found in. No forward record.
IDEAS.md entry ticked.

## Lead — E176 range fade only when the E168 model expects a quiet 4h (md5 543afd61…): FAIL
Fade 15m closes beyond the last 4h range when the size model's big-move probability is in its bottom 20%; 1 ATR stop
and target, 4h time exit, owner spread. Mean net R (day t), validation / final:
- BTC: quiet fade -0.025 (-0.7) / -0.024 (-1.2), ~470 trades each; fading every break -0.04 / -0.035; following the
  quiet breaks -0.17 / -0.27. Fakeouts are real in quiet BTC (win 52-54%, follow loses), but the edge is about the
  size of the spread (cost 0.07-0.10 R).
- Gold: -0.14 / -0.32 (cost 0.23-0.29 R); silver: about -1.0 R (the spread is more than 1 ATR when it is quiet).
Lesson: on the owner's broker, quiet markets are too small to trade; a fade needs a wider target than 1 ATR to beat
the spread, which E169 already showed has no edge.

## Lead — E177 direction at BTC E173 alert moments: follow the trend into the alert? (md5 23fd9a68…): FAIL
Same alerts as E173 (243 validation / 219 final), hold the 4h window, owner spread. Net bp (day t):
- D4 (last-4h direction), chosen on validation: +18.4 (1.51) -> final +2.2 (-1.05), gross hit 49%.
- D1 (last-1h): -0.6 / -1.1; always long: +11.9 / -6.7 (BTC drift).
The alert tells WHEN BTC moves big, not WHICH WAY; the trend going in is a coin flip in the final period.

## Lead — E178 large Tether (USDT) mints on Ethereum -> BTC (md5 1af10977…): FAIL
New data: 80 Issue events >= 100M USDT on Ethereum (Etherscan; 2023-03 -> 2026-04; none 2022-06..2023-02), saved in
edges/data/usdt_eth_mints.csv; 71 after merging mints within 4h (measured from the kept mint; the plan said "previous
one" - same result here except chains). Long BTC 15 min after the mint, owner spread. Excess over period drift, bp (t):
- H24 (chosen on discovery): +84.9 (1.07) / validation +68.7 (1.23) / final -49.4 (-1.55), up 48%.
- H4: +3.6 / +30.5 / -18.5.
"Tether prints -> BTC up" held loosely in 2023-25 bull markets but reversed in 2025-26; never significant. Tron mints
not covered.
E177 reconciliation (Astra's question, 21 Dec): E173 ran on the bot-state of 20 Dec 21:31 (238/217 alerts); E177 on 21 Dec
01:39 (243/219). The 50%/75% split points moved 2-3 h and the retrained models changed: only 120/124 alert times are
identical (195/178 within 1 h). E177 re-run on E173's exact snapshot: D4 chosen again, final +5.8 bp (day t -0.78):
same FAIL. Lesson: the alert set is sensitive to small retraining changes; pin the snapshot in every future plan.

## Lead — E179 NAS100/US30 previous-day high/low sweep and reclaim, NY session (md5 f566f9aa…): FAIL
Data: TopstepX NQ/YM 1h futures (2025-03 -> 2026-04, pinned 60abd3f) + bot-state Yahoo 15m->1h (Sep-Dec 2026), NY time
with DST. Sweep bar 10:00-14:00 NY closes back inside PDH/PDL -> fade, stop at the sweep extreme, exit 16:00, owner
spread + 1 pt. Mean net R (t) discovery / validation / final:
- NAS100: -0.35 (-2.7, 66) / -0.14 (-0.7, 47) / -0.41 (-2.1, 15); win 13-36%. FOLLOW +0.03 / -0.08 / -0.01.
- US30: -0.07 (-0.5, 73) / -0.40 (-3.4, 44) / +0.20 (0.8, 28); FOLLOW -0.16 / +0.41 / -0.08.
The swept extreme is usually taken again before 16:00 (stop hit 64-87% of the time). Same verdict as E153 on gold/BTC.

## Lead — E180 NAS100/US30 intraday momentum (morning or 14-15h -> last hour) (md5 93065b6e…): FAIL
Same data/periods as E179. Chosen S1 (prev 16:00 -> 10:00 sign, trade 15:00-16:00): NAS100 -3.1 / -1.5 / +3.1 bp net,
val+final t 0.10; US30 -1.7 / -6.0 / +4.1, t -1.03. S2 (14:00-15:00 sign) was negative in all periods on NAS100, so its
OPPOSITE looked positive (+4.3 / +3.5 / +5.2, t <= 1.4) - seen after the fact, sent to E181.

## Lead — E181 NAS100 last-hour fade on never-used data (md5 af0689f2…): FAIL
Fade the 14:00->15:00 NY move during 15:00->16:00, owner spread + 1 pt, Yahoo NQ=F/YM=F 1h windows not used by
E179/E180 (2024-07-31..2025-03-20 and 2026-04-16..2026-09-08; data in edges/data/yahoo_1h_*.csv). NAS100: +0.68 bp
(155) / +0.56 (100), combined +0.64 bp, t 0.27, win 52%. US30 +0.68, t 0.46. The E180 hint shrank to ~0 on fresh data.

## E182 The live Lab's setups on NAS100 / US30, clean data (22 Dec 2026): FAIL
The forward record looked good (NAS100 +0.13R on 82, US30 +0.11R on 86) but the data under it was faulty:
- Yahoo futures arrive 10 minutes late, so the "closed" 15-minute candle the Lab judged was only partly there.
- The futures-to-cash gap was re-estimated between issue and scoring, moving entries against their own stops. 92 of 168 fills
  were more than 0.15R off the issue price, a few beyond the stop (a stop-out scored as +0.97R). The other 76: +0.04R, t 0.4.
- 72 hours of history spans the weekend, so no index signal could fire on Monday or Tuesday.

Same detectors on complete NQ/YM 1-minute bars, 20 Jan to 15 Apr 2026, spread charged:

| fill | trades | avg R | daily t | NAS100 | US30 |
|---|---|---|---|---|---|
| 15 min after the candle (primary) | 727 | +0.012 | 0.35 | -0.017 | +0.040 |
| at the candle close | 802 | -0.006 | -0.18 | -0.045 | +0.032 |

No edge. NAS100/US30 Lab results before 22 Dec 2026 are not valid evidence. Lab fixed the same day: waits for complete candles,
120 h of history, basis fixed per signal, scored from the moment the signal was known, void if price had already passed stop or TP1.

## Practice account (from 22 Dec 2026)
`edges/siglab/practice.py`, run after the Lab every 15 minutes: virtual 1,000 USD, five markets, 1% risk, fills after the signal is
seen, journal of every win, loss and refused trade in `bot-state:siglab/PRACTICE.md`. For learning; it proves nothing until it has
a long record, and nothing from it goes to Telegram.

## E183 Volume confirms the break (accumulation/distribution reel, 22 Dec 2026): FAIL
Every number (8-bar range, 2x volume, stop beyond the range, 2R target) is ours; the reel gives none. R after spread, all markets:

| rule | 15m | 1h |
|---|---|---|
| A1 reel: reversal break on high volume | -0.127 (1,246 trades, t -4.7) | -0.014 (594, t -0.3) |
| A0 control: same break on LOW volume | -0.055 (1,780, t -2.1) | +0.101 (443, t 1.6) |
| A2 any break on high volume | -0.067 (8,251, t -5.6) | +0.004 (3,139, t 0.2) |
| B volume pressure | -0.079 (14,124, t -8.4) | -0.027 (4,781, t -1.6) |

High volume did not help: on both timeframes the low-volume breaks did better. Every 15m version lost.

## E184 Gold 1h volume breakout on older data: FAIL, narrowly (kept as a lead)
Picked from E183 (A2 1h gold +0.209R, 212 trades, t 2.46). Older COMEX gold, Aug 2024 to 10 Dec 2025: +0.117R, 208 trades, t 1.69, halves
+0.122 / +0.112. Needed t 2. A first run on the cme-futures-ohlc GC file is void: that file mixes in illiquid contracts. (NQ there is
clean; YM has 3 bad minutes in 83,370, so E182 stands.)
E185 now tracks the frozen rule forward on paper (`siglab/volbreak.json`), judged once at 100 trades. Not sent as a signal.

## E186 Buying a BTC straddle at the big-move alert, real Deribit traded prices (22 Dec 2026): FAIL
Return on premium paid, sold after 4 h (primary), fees plus an assumed 3% of premium lost to the spread per side:

| period | trades (days) | net | day t | before costs | control 7 days earlier, net |
|---|---|---|---|---|---|
| validation Sep 2024-Oct 2025 | 200 (118) | -14.1% | -8.9 | -1.9% | -12.9% |
| final Nov 2025-Dec 2026 | 204 (120) | -11.9% | -5.6 | +0.1% | -7.7% |

Holding to expiry: -7.6% / -16.4% net. The alert is right about size, but the market knows too: in the final period traded volatility
is 54 at alerts against 36 a week earlier, and it falls to about 50 four hours later. Even before costs there is nothing to
collect. Selling is not a mirror win: gross is about zero and costs are paid either way, with open-ended risk.

## E187 / E187b The day's open as a map (22 Dec 2026): odds PASS as information, trade rules not proven
E187's first run dropped Yahoo's zero-volume opening hour and with it ~80% of gold/index days. E187b keeps it: 4,500 days, five markets, ADR units.
- **Bias odds** hold up out of sample. Test: price 0.25-0.5 ADR from the open at 08:00 New York closed on that side 80% of days (learn 77%), >0.75 ADR
  94% (95%). Most of it is arithmetic: a random walk gives 73% / 95%. The excess over a random walk is 2-10 points for mid distances.
- **Trend day** (24% of days) from distance, range, efficiency, crossings: test AUC 0.61 / 0.68 / 0.75 / 0.84 at 03/08/10/12 New York.
  At 12:00 the top fifth said 71%, happened 70%. Distance from the open alone gives nearly all of it.
- **Flip**: after a close back through the open from >= 0.3 ADR away, 62.6% (learn) and 62.6% (test) closed on the new side. Trading it: +0.036 ADR, t 1.2, FAIL.
- **Fading a stretched day** (>= 1 ADR by 12:00) lost in both periods (-0.077, -0.098, t -3.2).
- **F0** (03:00 New York, 04:00 UTC for BTC, follow the side if >= 0.25 ADR, stop at the open, exit at the close): learn +0.054 (t 2.2), test +0.075
  (t 2.9), 5 of 5 markets. Meets the pass bar on the amended data. F1 (08:00) missed: test t 2.77; on days new to it +0.026, t 1.1.

## E188 F0 on unseen data: FAIL
Pooled 1,293 trades +0.020 ADR, t 1.1. BTC/ETH spot 2017-19 -0.017; ETH perp 2020-26 +0.045 (t 1.8); oil +0.084 (t 1.6); euro -0.035.
Copper and silver futures not fetched (Yahoo rate limit). About 60% of trades lose, and without the best 5% it loses.
Best on gold in known data: 237 trades, +0.085, t 2.8. Paper ledger only.
Live: `edges/observer/daymap.py` writes `bot-state:bigpicture/DAYMAP.md`, logs each checkpoint on time and scores itself.

## Why the big-move alert missed BTC's +8% on 22 Dec 2026
Not a schedule fault: every 15-minute run was on time (16 min after bar open, none late). The E173 model scored 0.06-0.09 (cut 0.65) from 16:00
to 20:15 UTC because the market was quiet; it peaked at 0.38 during the move. At 20:25 UTC one minute traded 78M USD on OKX (median 2M).
No alert has fired live since 20 Dec. Headlines name a surprise research release on quantum risk as the cause; exact news time not confirmed.
Recall was never measured before: E173 is right 73-75% but catches 36-38% of big-move episodes, ~24% of those that start quiet.

## E189 minute order flow, BTC 1m 2020-01..2026-12-21 (plan md5 27cccc5b): FAIL as signals
- A. Burst (5 min >= 8x volume, >= 3 std move, ~11 a week): next 4h big 40% / 39% vs base 21% but no better than hour-of-week (42%). FAIL alone.
- B. Direction, 12 cells, net of 10 USD: none pass. Follow big-trade burst 4h -1.6 / +0.7 / +0.8 bp; follow ordinary burst -5.0 / -2.6 / +0.2;
  stop hunt (sweep of the 24h high/low and back) -8.3 / -4.2 / -2.5; new high on net selling -9.1 / -4.4 / +5.8.
  Price was further the same way 4h after a burst 46% of the time. Gold and silver, same frozen rules: nothing beyond noise.
- C. Walk-forward LightGBM: 1h final 6,733 trades, right 54.6%, gross +1.6 bp, net +0.25 bp (t 0.4), validation -3.4. AUC 0.536; price-only the same
  (0.537), so taker flow adds nothing. 4h: +1.6 bp net (t 0.9), validation -6.4. FAIL.
- D. E173 + flow features: precision 71.5 / 70.3% vs 72.7 / 74.6%. FAIL (more caught, less precise).
Part C and A/D were first started in parallel, stalled on CPU contention, stopped without output and rerun unchanged (one helper made faster).

## E190 absorption (heavy taker buying/selling that does not move price: trade against it) on 8 unseen coins (md5 d749a155): FAIL
852 trades 1h +2.4 bp (t 0.9), 4h +4.1 bp (t 0.9); without the best 5% -7 / -14 bp. Closed.

## E191 grade each burst (will the next 4h be big?): FAIL by its bar
Precision 57% / 54% (base 21%), but picking the same number of bursts by the old E173 score gives 64% / 56%, and hour-of-week 53% / 49%.
E173 + E191 together catch 52% / 65% of episodes vs 38% / 36% (E191's times shifted at random: 15% / 24%). When E173 was silent: right 48% / 46%.
Live: `edges/observer/whales.py` logs bursts (BTC, gold, silver) to `bigpicture/WHALES.md`, scores them, sends nothing.

Data fault: the Recorder saved OKX's UNFINISHED 5-minute taker volume (taker_buy / taker_sell) until 22 Dec 2026. Those columns before the fix
are not usable, and the taker-flow hypothesis in E170 was therefore not validly tested there (E189 now covers it with Binance data). Fixed.

## E192 Signal Lab forward review, 15 Nov to 23 Dec 2026 (md5 192f4088, bot-state e5808f3): FAIL, no setup has earned an edge
2,970 closed signals, R after spread, t clustered by day. Rules frozen beforehand, so all of it is forward data.

| market | closed | avg R | day t | before spread |
|---|---|---|---|---|
| Bitcoin | 212 | +0.009 | 0.2 | +0.029 |
| Gold | 224 | -0.012 | -0.3 | +0.004 |
| Silver | 222 | -0.164 | -4.0 | -0.064 |
| 10 other coins | 2,136 | -0.017 | -0.5 | - |
| signals sent with a trade plan | 15 | -0.638 | -3.5 | - |

NAS100/US30: 176 closed, only 8 scored since the 22 Dec data fix, so no verdict (E182).
- **Cells** (setup x trend side x market): none of the cells with 30+ signals has t >= 2. The luck bar (best of all cells by chance) is t 3.3.
- **No repeat**: cell averages in the first and second half are unrelated (Spearman -0.12, 18 cells). Last week's winners do not carry over,
  which also answers W52's questions on S2 with, S4 against and S7 with: no cell of theirs passes.
- **Unmute rule**: only gold S1 with the trend qualifies (38 signals, +0.124R, t 1.1). Proposed, not applied; it would change the
  alert's wording only, not give it trade plans.
- **Silver** loses even before the spread, and the spread costs another 0.10R a trade.
- **Is the record flattered by timing?** No. Signals are published a median 1.6 minutes after the candle close (99%: 2.5). Rescored on
  Binance 1m candles (correlation with the record 0.97, 610 trades): -0.082 from the close, -0.011 from publication.
  AMENDMENT, made after seeing that: R was divided by the smaller risk left when a late entry is nearer the stop (one trade showed +5.2R).
  With risk fixed at issue and the 23 signals already past stop or TP1 counted as zero: -0.069 -> -0.031 (t of the difference 4.5).
  Slightly less bad, still not positive. No scoring change needed. A waiting-entry test is in IDEAS.md, for new signals only.
- **How this got here**: the 23 Dec daily run could not push (its session had no write access). Plan, code and text were rebuilt from that
  run's own log the same day: the plan's md5 matches, and part A re-run on the pinned snapshot gives identical numbers (all 39 cells). Part B's
  numbers are copied from the log, not re-run (needs Binance 1m files). The 39 fixed-risk cells were never printed and are marked as lost.

## E189-R Was the Bitcoin big-move alert early? (Astra's audit of E189's recall, 23 Dec 2026; md5 of the amended plan in registry.jsonl)
Astra is right: E189's "catches 36-38% of big-move episodes" counted any alert up to 8 h after the episode's first bar. It means PRESENT, not
warned. Timed on E173's exact data (bot-state ebf3dbb9; 238 / 217 alerts, 71.0% / 71.9% right, reproduced):

| period | episodes | present | before the move | during it | after it was complete | before + during | chance (mean / 95th pct) |
|---|---|---|---|---|---|---|---|
| validation Sep 2024-Oct 2025 | 479 | 34.7% | 5.8% | 10.9% | 18.0% | 16.7% | 15.3% / 16.9% |
| final Oct 2025-Dec 2026 | 490 | 30.0% | 5.3% | 6.1% | 18.6% | 11.4% | 12.2% / 13.9% |

Chance = the same alerts moved by whole weeks. As a warning for an episode's FIRST move the alert is no better than its usual hours of the week.
When it was before or during, a median 66% / 72% of the move was left; median entry over all caught episodes was 105 minutes after the onset.
The alert's own claim stands: the 4 h AFTER an alert are big 71-72% of the time (base 21%). Looked at afterwards: 56% / 72% of alerts came when the
last 4 h were already big; in the others (104 / 60 alerts) it was still right 61.5% / 58.3%. So it says "stay careful", rarely "it is about to start".
The plan's first run used a wrong snapshot (244 / 216 alerts); the result was the same (17.3% / 10.6%). One candle less moved precision 71.0% -> 68.4%.
Burst timing, gaps and fold ends need Binance minute data: E189-R2 is registered, coded and tested on made-up data only (top of IDEAS.md).

Data fault 2: the Recorder asked OKX for at most 100 liquidations per snapshot. 582 of 3,323 BTC rows to 20 Dec (17.5%) hit that ceiling, exactly at the
busiest moments, so E170's BTC liquidation rule (H2) was judged on cut-off sums and is not a valid test either way. Gold: 25 rows, silver: 2.

## E189-R2 E189's bursts and 15m model on minute data under Astra's rules (23 Dec 2026, md5 3e5bd53f): nothing tradeable; bursts mark moves under way
Data check passed: 3,667,680 rows to 2026-12-21 23:59. 369 synthetic minutes; 1,170 of 244,512 15m rows fall in the gap windows.

| period | episodes | bursts | present | before | during | after | before + during | chance (mean / 95th pct) |
|---|---|---|---|---|---|---|---|---|
| validation Jul 2023-Mar 2025 | 705 | 1,030 | 76.2% | 10.1% | 40.1% | 26.0% | 50.2% | 33.7% / 35.9% |
| final Mar 2025-Dec 2026 | 761 | 1,043 | 76.3% | 9.2% | 41.4% | 25.8% | 50.6% | 33.7% / 36.1% |

The plan's "no warning value" condition is not met: before + during beats chance in both periods. All of the excess is DURING. BEFORE is below the
chance mean (11.1% / 12.0%), so bursts do not come early. Read afterwards, not in the plan: a burst needs a 3-std 5-minute move, so it falling
inside a big move is partly by construction. Median entry 101 min after onset; for before + during, a median 52% / 51% of the move was left.
This says nothing about direction or profit; E189 part B already failed there.
Part C, stricter rows, net bp (weekly t), validation then final: flow 1h -3.15 (-3.6), +0.08 (0.2); price 1h -3.22 (-3.0), +0.43 (0.7);
flow 4h -4.52 (-1.6), +0.63 (0.4); price 4h -9.23 (-2.4), +3.02 (1.5). All four FAIL, as in E189.
Bursts, episodes and all timing shares were recounted with separate loop code: identical to three decimals. The chance draws and part C were not
independently re-implemented.

## E193 Daily dip-buying on indices (24 Dec 2026, md5 in registry): D3 PASSES, the first rule to clear its bar; NAS100 carries it
D3 = three lower closes in a row above the 200-day average, buy that close, sell the first close above the 5-day average or after 10 days. Published
settings, no tuning. Net of 3 bp and 6.5%/yr financing, bp per trade (weekly t):

| | to 2004 | 2005-15 | 2016-26 |
|---|---|---|---|
| NAS100 + US30 | +41 (2.5) | +31 (2.2) | +30 (2.4) |
| NAS100 | +49 (1.9) | +51 (3.2) | +52 (3.2) |
| US30 | +29 (2.5) | +5 (0.2) | +10 (0.6) |

Above the market's own drift: +29 (3.0). Eight other indices 2005+: +15 (2.0), 7 of 8 positive. D1 (RSI2 < 10) fails narrowly (2005-15 t 1.65, others t 1.0);
D2, D4, D5 fail. Gold and silver: nothing reliable.
**Weak points:** picking NAS100 alone is a choice after the results. One day late it fades (2016-26: +4, t 0.4), so the entry must be at the close.
With a 3-ATR stop NAS100 is +42 (2.0) / +37 (1.8). The unseen t of 2.03 only just passes. ~9 trades a year, worst trade -5.7% (2005+), worst run -11.9%.
**E193-V:** 400 shifted-signal draws, any of the five rules met the main bar in 0.5%. On real NQ futures at 16:00-17:00 New York, 21 trades since Aug 2024:
+60 bp gross vs +65 on the index. 16 of 22 years positive or flat-positive on NAS100. US30 without its best 5% loses.
**E195 live:** `edges/siglab/dip.py`, NAS100 sent as a signal at the owner's request, US30 on paper. OFF today: NAS100 27,865 is under its average 28,284.

## E194 How the five markets change (description only)
Trend = 2% above/below the 200-day average. Switches a year: NAS100 2.4, US30 2.3, gold 2.0, silver 4.0, Bitcoin 3.6. Same trend a month later: 82-87%.
Up phases last a median 111 / 74 / 104 / 27 / 86 trading days, down phases 26 / 30 / 37 / 29 / 21. Mood (calm/normal/wild) changes 15-31 times a year, but a
wild day is followed by another wild-mood day 92-95% of the time.
Stocks below the average did not fall on average (NAS100 +7 bp a day vs +6 above); they swung 1.8x as much. After NAS100 turned DOWN it was lower 20
days later only 35% of the time (US30 31%). Bitcoin: +21 bp a day in UP, 0 in DOWN; 9 of 11 UP switches kept going 20 days (few cases, 2020+).
Moved with switches: VIX +39% / +33% in the 20 days into NAS100 / US30 DOWN switches; dollar +1.6% into gold DOWN, -0.6% into gold UP.
Links that changed: stocks vs 10-year yield +0.5 (2010-12) to about -0.1 (2022-24); gold vs yields 0 before 2013, about -0.4 since 2016 (weaker in 2025+);
gold vs dollar steady at -0.3 to -0.5; Bitcoin vs NAS100 up from 0.36 to 0.46. Moving together is not proof of cause.

## E196 Seven more published daily rules on NAS100 (24 Dec 2026): all FAIL the plan's bar; nothing goes live
Net bp per trade (weekly t) on NAS100, then the eight other indices 2005+:

| rule | 2005-15 | 2016-26 | other indices | fails on |
|---|---|---|---|---|
| R1 Double 7 | +34 (1.4) | +55 (2.0) | +3 (0.3) | validation, excess, others |
| R2 VIX stretch | +17 (0.7) | +16 (0.6) | +5 (0.5) | everything recent |
| R3 fear spike | +24 (0.7) | +40 (1.1) | +11 (0.5) | everything recent |
| R4 D3 under the 200-day average | +127 (3.7) | +82 (2.3) | +18 (0.9) | others (n 78 on NAS100, seen before) |
| R5 turn of the month | +52 (1.9) | +59 (2.1) | +31 (2.0), 8 of 8 up | validation and excess, narrowly |
| R6 shock day | +40 (1.8) | +68 (2.8) | +3 (0.2) | validation, others |
| R7 Monday dip | +77 (3.5) | +70 (4.3) | +24 (1.7), 7 of 8 up | others, narrowly |

Luck: any of the seven met the NAS100 bar in 2 of 300 shifted draws. The pattern: buying dips works on NAS100 and the S&P far better than elsewhere, so "NAS100
is special" and "chosen because it did well" cannot be told apart from this data. R5 and R7 get one more test on untouched indices (E197).
**Note on D3 as sent (E195):** the pass was for NAS100 + US30 pooled, without a stop. The live version is NAS100 only, chosen afterwards, with a 3-ATR stop: t 2.0 in
2005-15, 1.8 in 2016-26, 2.7 for 2005-26. That is good evidence, not proof.

### D3 at a small account (24 Dec 2026; description of the live version, NAS100, 3-ATR stop, 198 trades 2005-2026)
Average +0.09R a trade, about 9 a year, median stop 4.0% from entry. 9% of trades ended at or near a full loss; the worst was -2.8R (gap through the stop). Longest losing run 3.
Resampled years (trades drawn at random, so crash clustering is understated): risk 1% a trade = about +1% a year, losing year 27%, worst historic drop -6%;
risk 5% = about +5% (5-95%: -10 to +15), drop -27%; risk 10% = about +9%, drop -49%. So the rule is worth having but cannot carry a small account alone.
The channel message now says to check the broker's contract size (0.01 lot = 0.01 USD a point is an assumption) and that gaps can exceed the stop.

## E197 The two near misses on ten untouched indices, 2005+ (24 Dec 2026): Monday dip FAILS, turn of the month passes exactly on the line
CAC, Euro Stoxx, IBEX, SMI, AEX, KOSPI, Taiwan, Sensex, Bovespa, Mexico. Net bp (weekly t); bar t 2.24 on both net and excess:

| rule | net | above drift | 2005-15 | 2016-26 | positive |
|---|---|---|---|---|---|
| R7 Monday dip | +27 (2.22) | +25 (2.07) | +57 (3.9) | -4 (-0.2) | 10/10 | 
| R5 turn of the month | +37 (2.40) | +34 (2.24) | +57 (2.2) | +17 (1.0) | 10/10 |
| D3, information | +15 (2.28) | +15 (2.28) | +21 (2.2) | +10 (1.1) | 9/10 |

Bug fixed before these numbers: the unfinished current month was treated as ended, adding one false R5 entry per market (E196 and E197 re-run; first E197 run gave
2.45 / 2.29, no verdict changed). Same financing (6.5%) everywhere, which is too low for Brazil, India and Mexico, so their share is flattering.
All three were weaker after 2016 outside the US. R5 goes on a paper record only (E198, `edges/siglab/turn.py`, first entry due at the 24 Dec close).
D3 holding up on 9 of 10 fresh markets is real support for the live signal, although weaker than on NAS100.

## Daily book, two locked plans (24 Dec 2026; md5 5359347f and 223ce303, trading-research/daily_book): month-end bond buying PASSES to paper, seven others FAIL, the book misses by one mark
Daily bars 2007-26, one version each, chosen to 2019 (coins to 2022), judged after. Net bp a trade (weekly t, all markets of a test in one week counted together):

| Test | choosing | judged | all, t | Verdict |
|---|---|---|---|---|
| Weak close, 12 country funds | +14 (1.5) | +24 (2.2), 12 of 12 up | 2.5 | FAIL, near |
| Weak close, 5 commodity funds | -21 | -10 | -2.0 | FAIL |
| Weak close both ways, 7 pairs | +12 (4.6) | +7 (2.7) | 5.3 | VOID: wrong daily closes for EUR/USD and GBP/USD; on hourly prices -0.5 and -0.2 |
| Weak close, 29 coins | +33 (0.6) | -32 (-0.7) | -0.2 | FAIL |
| Slow trend 21/63/252 days, 32 markets | -1.1%/yr | -2.8%/yr | -0.9 | FAIL |
| Strong close under the 200-day average, short, 16 share funds | +17 (0.9) | -14 (-0.5) | 0.4 | FAIL |
| Bonds and gold 5 days after SPY -2% | +7 (0.4) | +2 (0.1) | 0.4 | FAIL |
| **Month-end: buy IEF TLT IEI TLH 5 trading days before the last, sell the last close** | +31 (4.4) | +24 (2.0) | 4.6 | **PASS, paper** (`edges/bots/month_end_bonds.py`) |

Month-end checks: beats 100% of same-month random windows in both periods; next open +31 / +18; a day late +26 / +17; without its best 5% +19 / +8; at 6.5% a year for nights +18 / +11; 2020-22 weak (t 0.8).
It is 12 trades a year, and its monthly result does not move with the share rules (-0.06).
**Book** (weak close US500 and US30, D3 and R5 on NAS100, month-end bonds; one usual day = 0.25% of the account): 2020-26 +7.3% a year, t 3.1, 7 of 7 years, worst fall 6%, a buy or sell on 49% of days.
After the markets' own moves t 1.9, needed 2: **missed**. Three members were chosen with 2020-26 in view, so it is flattered.

## E199 What a late entry costs on the live dip signal (24 Dec 2026, description; NAS100 D3 with the 3-ATR stop, net bp, weekly t)
| | 2005-15 (103) | 2016-26 (95) |
|---|---|---|
| enter at the signal close | +42 (2.0) | +37 (1.8) |
| enter at the next US open | +33 (1.7) | +9 (0.5) |
| enter at the next close | +31 (1.8) | -11 (-0.6) |
| signal close, leave one open later | +40 (1.8) | +43 (2.0) |

Overnight after the signal the index rose +9 bp, then +28 bp: since 2016 most of the gain comes before the next US open. NQ futures on 21 trades since Aug 2024 (few):
16:00 +78, 17:00 +67, 19:00 +70, 10:00 next day +61 bp gross. So the same evening looks fine, the next morning fails the plan's 75% test, and the message now says to
skip a missed entry. The rule itself is unchanged. It also means the live signal depends on the message arriving the same evening.

## E200 Bitcoin trend trades, days to weeks (24 Dec 2026): FAIL, with a real near miss (20-day breakout)
Bitstamp BTC daily Sep 2014 to 23 Dec 2026, net of 0.07% a side and 11% a year on longs. Return a year (simple, 1x), daily Newey-West t:

| rule | all | to 2018 | 2019-22 | 2023-26 | timing alpha t | 11 other coins t / alpha t | worst drop |
|---|---|---|---|---|---|---|---|
| T1 20-day breakout, 10-day exit | +45% (3.4) | 2.5 | 1.5 | **+31% (1.93)** | 2.9 | 2.5 / 2.7 | -58% |
| T2 55/20 | +44% (3.5) | 2.1 | 2.3 | +24% (1.6) | 2.8 | 2.2 / 2.1 | -55% |
| T3 100/50 | +46% (3.4) | 2.3 | 2.4 | +11% (0.8) | 2.4 | 1.8 / 1.5 | -54% |
| T4 28-day momentum | +50% (3.5) | 2.5 | 2.0 | +24% (1.5) | 2.6 | 2.1 / 2.1 | -71% |
| T5 T1 plus shorts | +40% (2.3) | 1.8 | 1.2 | +21% (1.0) | 2.5 | 2.0 / 2.1 | -67% |
| holding | +50% (2.6) | | | +27% | | | -85% |

Every rule misses t >= 2 in 2023-26. T1 passes all the rest (luck: any rule in 2.8% of 1,000 shifted draws). At 25% a year financing T1 keeps +25% in 2023-26.
Differences from E51/E92, which failed: daily closes and longer holds instead of 4h with ATR trails or 1-5 days. The second set leaves out dead coins, which flatters it.
Even if real it is a holding-type trade: in the market 41% of the time, about 7 entries a year, and a -58% worst drop at 1x, so leverage would have ruined it.
Paper record from 24 Dec: E201, `edges/siglab/btctrend.py`. Yahoo was limiting this machine; data came from Bitstamp and Binance's archive (plan amended first).

## E202 Gold dips while the dollar is weak, held for days (24 Dec 2026): FAIL, nothing there
GC=F 2000-2026, net bp (weekly t): three lower closes in an up-trend with a weak dollar +7 (0.4), n 117; without gold's own filter +9 (0.6), n 142; RSI(2) < 10
+6 (0.3), n 110. Above gold's drift: +3, +5, +1. With the dollar STRONG the same dips made +36 (1.3), +5 (0.2), +37 (1.4): the filter points the wrong way if anywhere.
So the dollar link in E194 describes moves that happen together; it does not time dips. Platinum and palladium were not fetched (Yahoo limited the
machine) and are not needed for a fail. Dip-buying after E193 and E202: works on stock indices, not on gold. No more gold dip variants.

## E203 The Bitcoin 20/10-day breakout, unchanged, on gold and silver (24 Dec 2026): FAIL on both
GC=F and SI=F 2000-2026, net, return a year at 1x (Newey-West t):
| | all | to 2010 | 2011-18 | 2019-26 | alpha against holding, t | worst drop | holding |
|---|---|---|---|---|---|---|---|
| Gold long only | +1.6% (0.7) | +4.7 (1.2) | -1.4 (-0.4) | +0.6 (0.1) | -0.3 | -39% | +4.9% (1.5) |
| Silver long only | +1.3% (0.3) | +5.4 (0.8) | -2.1 (-0.4) | -0.4 (-0.1) | -0.5 | -74% | +7.2% (1.2) |
With shorts: gold -3.9% (-1.3), silver -2.9% (-0.5). Platinum and palladium not needed. Trend following on metals is now closed on daily bars (E108, E125, E203).
It also says the E200 result belongs to crypto, not to breakouts in general; E201 stays on paper.

## E204 Does silver catch up after a gold breakout? (24 Dec 2026): FAIL
Gold closes at a 20-day high, silver does not; buy silver. 2000-2026, net bp (weekly t): 1 day -6 (-0.5) n 449; 3 days -3 (-0.1) n 294; 5 days -4 (-0.1) n 233.
One day late is worse (-26, -26, -29). Above silver's drift: +1, -4, -13. When both break out: -17, +2, +15.
Mirror (gold at a 20-day low, silver not, short silver 3 days): -73 (-3.0), n 180: silver tended to RISE instead. By period, gross: -98, -55, -24 bp, so it has been
fading, and against silver's drift t is only -1.95. Buying it would be a flip chosen after the fact on spent data, worth about 14 bp after costs lately: not pursued.

## E205 NAS100 around Fed decisions and first Fridays (24 Dec 2026): FAIL; the Fed-day effect was real and has faded
263 scheduled decision days 1994-2026 from federalreserve.gov (`edges/data/fomc_dates.csv`, with 2027 dates). Net bp a trade (weekly t):
| trade (one day) | all | 1994-2004 | 2005-15 | 2016-26 |
|---|---|---|---|---|
| F1 close before to decision-day close | +32 (3.2) | +33 (1.6) | +48 (3.3) | **+16 (1.0)** |
| F2 the day before that | +2 (0.2) | -4 | +2 | +8 (0.6) |
| F3 the day after the decision | +2 (0.2) | +49 (1.8) | -27 (-1.6) | -16 (-1.0) |
| J1 first Friday (stand-in for the jobs report) | +12 (1.3) | +42 (2.0) | -4 | -3 |
F1 clears the all-years bar, luck (0.2%) and excess (3.0) but not the recent period; S&P, Russell and US30 together are -3 bp since 2016. It matches a known paper's
effect fading after publication. CPI not tested: bls.gov refuses automated visits. A time-zone bug and six missed month-crossing meetings were fixed mid-run (noted in the plan).

## Daily book, round 3 (24 Dec 2026; plan md5 1ad9404a plus two amendments): nothing new joins the book
Net of costs. Needed: both periods above zero, judged t 2, overall t 3.
- **Funding, coin held against a sold perpetual (BTC and ETH, half each):** 14.5% a year 2020-22, 5.7% 2023 to Apr 2026, **2.9% since 2025**, before a 4% cash rate. Meets its marks by the letter (t 4.8, 2.03, 4.7),
  asleep since 2025. The perpetual rose up to 134% (BTC) and 203% (ETH) in 30 days, so margin needs topping up. Look again when it pays over 10% a year for a month.
- **60/40 rebalancing pressure (Harvey, Mazzoleni, Melone 2025), SPY against IEF daily:** to 2019 t 4.0, judged t 1.8: **FAIL**. The book with it met all marks, then the pass was withdrawn by a check fixed beforehand:
  at the next open the book is t 2.55, and the rule alone made nothing in 2023-26. Any rule bought at the close should be scored at the next open too.
- **Near against far funds:** oil and gas (USO/USL, UNG/UNL) -6.6% a year, **FAIL**. VIXY/VIXM t 0.5, **FAIL**.
- **Month-end bonds outside the US (BNDX, IAGG):** to 2019 t 2.7, judged 1.5: not confirmed. Index rolls closed on published evidence (gone since about 2012).
- Twelve Data's DAILY closes for EUR/USD and GBP/USD are wrong (they faked t 5.3). Use hourly.

## Three bold styles, one version each (24 Dec 2026; plan md5 ffc3db0c plus one amendment): one thin pass, two FAIL
29 coins, hourly, 0.18% round trip plus 0.03% a day funding, entry at the next open.
- **Crash bounce** (BTC -8% in 24h: buy the 5 hardest hit, hold 48h, one round at a time). Found in 2024-26, judged on 2018-23: +1.89%, 516 trades, weekly t 2.5, beats 100% of random days: **PASS, thin**.
  Bought an hour later t 1.6; with a dead coin every 40 rounds, 3x costs and an hour late together +0.5%, t 0.6; BTC alone +0.05%, ETH alone +0.5%. Coins that died are not in the data.
- **Trend with adding** (close over the 20-day high, up to 4 units an ATR14 apart, out under the 10-day low): 2018-22 +9.4%, judged 2023-26 +2.9%, 837 trades, t 1.8: **FAIL**. Lost in 2025 and 2026. Cousin of E200.
- **Explosion day** (day +15%, top fifth of range, 3x volume; out under the previous day's low or after 10 days): judged +3.3%, 117 trades, t 1.0: **FAIL**.
**Growing a small account 200 times:** resampled in 30 and 90 day blocks with forced close-outs and smallest orders. With each past gain halved, the best way on an exchange (trend with adding at 5x) gets there
within three years 2.6% of the time and loses nearly everything 97% of the time; every other rule is under 1.5%. More size only reaches zero sooner. Named versions so far: about 16,025.

## E206 NAS100 in options-expiry week and the week after (24 Dec 2026): FAIL
494 expiry weeks 1985-2026, net bp a trade (weekly t):
| trade | all | to 2004 | 2005-15 | 2016-26 | other weeks |
|---|---|---|---|---|---|
| O1 buy the whole expiry week | +7 (0.5) | +19 | +7 | -14 (-0.5) | +18 (2.3) |
| O2 the same, out on Thursday | +28 (2.1) | +51 (2.3) | +7 | +8 (0.4) | +14 (2.0) |
| O3 short the week after | -26 (-1.9) | +1 | -41 | -59 (-2.4) | -37 (-4.5) |
Expiry week is no better than a normal week (O1 trails NAS100's own drift by 10 bp), and shorting the week after loses. Luck 1.3% for the family. S&P, Russell and US30
since 2016: -25, -17, -43. Calendar rules on NAS100 (E196, E197, E205, E206) are now mostly used up; only the turn of the month is on paper (E198).

## E207 Bitcoin after a strong or weak NAS100 close (24 Dec 2026): FAIL, no follow-through
NAS100 moves of at least one 60-day standard deviation, Bitcoin entered at 00:00 UTC, Sep 2014 - Dec 2026. Net bp a trade (weekly t):
| rule | n | all | 2014-18 | 2019-22 | 2023-26 | above Bitcoin's drift |
|---|---|---|---|---|---|---|
| buy after strong, 1 day | 508 | -15 (-1.1) | +1 | -31 | -18 | -15 (-1.0) |
| buy after strong, 3 days | 424 | -29 (-1.0) | +10 | -58 | -42 | -56 (-2.0) |
| short after weak, 1 day | 425 | -27 (-1.4) | -13 | -47 | -21 | +4 (0.2) |
| short after weak, 3 days | 349 | -71 (-1.9) | -1 | -135 | -76 | -7 (-0.2) |
By midnight UTC Bitcoin already holds whatever NAS100 told it. Its rise after weak NAS100 days is just its usual drift, not a dip to buy. ETH, LTC and XRP: also nothing.

## Bold rules on fresh coins, planned entries, four pretend accounts (24 Dec 2026; PLAN_TIMING, seven amendments, 15 versions)
Net of 0.18% a round trip and 0.03% a day unless said. 50 coins never used by these rules, first day to Dec 2026 (public minute copies of Binance spot).
- **Trend riding with adding (20-day high in, 10-day low out, up to 4 units): PASS on the 50 fresh coins.** 4,457 units, +12.5%, t 2.8 by month of a daily curve, 2.5 after the coins' own average move, 2.7 a day late, 2.7 at 3x costs,
  39 of 50 coins ahead. 2018-22 +21.3%, 2023-26 +7.2%, but 2025 -0.6% and 2026 -0.3%. The first 29 coins had missed (t 1.8). With BTC and ETH sold against it on those 29: t 1.96, FAIL.
- **Only when over half the coins are above their 100-day average: dropped.** t falls (2.82 to 2.65 on the fresh coins) because it skips winners too.
- **Planned entries (pullback to the break, buyers return, 14:00 UTC next day) on three rules: 0 of 9.** Trend, gain per signal 2018-22: at once 15.8%, 11.6%, 13.0%, 15.4%. In 3 of 10 signals the pullback never came, and those made 18% against 6%.
- **Comeback** (down 70%, then a 60-day high): FAIL, no better than random days. **Broken parabola** (short after +60% in 7 days): FAIL, -10.3% and -5.2%. **First dip**, its mirror, on the fresh coins: +2.9%, 233 trades, t 1.8: near miss.
  **Explosion day** on the fresh coins: +4.4%, 354 trades, t 1.9: near miss.
- **On paper from 25 Dec 00:00 UTC, each a pretend 50 of its own:** `edges/bots/fifty.py` (trend riding, explosion day, first dip) and `edges/bots/crash_watch.py` (market crash, looks every minute while coins fall). Compared only from 30 finished trades
  (12 crash days). Every paper trade of the bot now carries a plan written before its entry (`edges/alerts/plans.py`). Named versions so far: about 16,175.

## E208 Failed breakdowns and breakouts on daily closes, all five markets (24 Dec 2026): FAIL
A close beyond the 20-day low (or high), then back inside within 3 days; trade the return. Pooled, since 2005, in units of each market's daily deviation (weekly t):
| rule | n | all | 2005-11 | 2012-18 | 2019-26 | above drift | 29 other markets |
|---|---|---|---|---|---|---|---|
| buy the failed low, 5 days | 498 | +0.07 (0.7) | -0.02 | -0.04 | +0.22 (1.3) | +0.01 (0.1) | +0.07 (0.7) |
| buy the failed low, 10 days | 426 | +0.07 (0.4) | +0.10 | -0.23 | +0.29 (1.1) | -0.10 (-0.5) | +0.19 (1.4) |
| short the failed high, 5 days | 596 | -0.14 (-1.4) | -0.09 | -0.14 | -0.16 | +0.14 (1.5) | -0.16 (-2.4) |
| short the failed high, 10 days | 522 | -0.32 (-2.1) | -0.26 | -0.33 | -0.35 | +0.20 (1.3) | -0.31 (-2.9) |
Luck 1.3% (300 draws). US30 alone, buy for 5 days, shows t 2.45: one of 20 cells, so expected by chance, and NAS100 beside it shows nothing. Not pursued.
Shorting a "bull trap" on the daily chart loses money. The 15-minute version had already failed.

## E209 The dip idea on weekly closes, NAS100 and US30 (24 Dec 2026): FAIL, one mild near miss
Lower weekly closes above the 40-week average, bought at the weekly close; two markets as one book; % a year at 1x net (Newey-West t):
| rule | trades | bp a trade | since 2005 | to 2004 | 2005-15 | 2016-26 | above drift, t | 18 other indices |
|---|---|---|---|---|---|---|---|---|
| A 2 lower, 1 week | 397 | +29 | +2.3 (2.5) | +0.8 | +1.7 | +2.9 (1.9) | 2.2 | +0.3 (0.6) |
| B 2 lower, to first higher close | 263 | +49 | +2.5 (2.5) | +0.4 | +1.8 | +3.3 (2.1) | 2.1 | +0.6 (1.1) |
| C 3 lower, 1 week | 136 | +15 | +0.3 (0.6) | +0.5 | +0.7 | -0.1 | 0.4 | -0.1 |
| D 3 lower, to first higher close | 88 | +32 | +0.5 (1.1) | +0.4 | +0.6 | +0.4 | 0.8 | +0.3 (1.1) |
| E 3 lower, 4 weeks | 88 | +52 | +1.0 (1.3) | +0.5 | +0.4 | +1.5 | 0.8 | +0.9 (2.1) |
Luck 2.2%. B needs t 3 (has 2.5) and does not carry over to the other indices; more red weeks make it worse, not better, which a real dip effect should not do.
Nearly half the entries fall inside a D3 trade, so it is partly the live rule again. Worst single trade -25% (October 1987). No paper record; do not re-test.

## E210 The live NAS100 dip rule, unchanged, on Bitcoin (24 Dec 2026): FAIL, a near miss; paper record E211 running
Third lower daily close in a row above the 200-day average, out above the 5-day average or after 10 days. Net a trade (weekly t), Bitcoin from 2014:
| | n | won | net | 2015-18 | 2019-22 | 2023-26 | above drift |
|---|---|---|---|---|---|---|---|
| Bitcoin | 119 | 66% | +1.29% (3.2) | +1.54% (1.6) | +2.23% (2.4) | +0.61% (1.8, needs 2) | +0.63% (1.5, needs 2) |
| 11 other coins | 549 | 62% | +1.24% (1.4, needs 2) | | | +0.28% (0.5) | +0.64% (0.7) |
Luck 0.6%. Three of the bars missed: recent years, drift, other coins. About half the gain is simply being in Bitcoin during an uptrend. No stop; worst trade -13.7%, -58% on another coin.
Not to be tuned or re-tested on past data. E211 keeps a paper record (siglab/BTCDIP.md), never sent; the rule is OFF now (47,013 against a 200-day average of 68,581).
First live check of E195 and E198 after the 24 Dec half day: both ran 16 minutes after the close and logged correctly.

## 150 to 500 pips a day: nine published gold rules, word for word (24 Dec 2026; plan locked first, 9 versions): FAIL
Minute gold 2006 to Nov 2026 (2011 left out). Cost 0.025% there and back. "Today's pips": 1% = 364 pips at gold 3,635. Days without a trade count as zero. Unseen = years before the author's own data.
| Rule | Trades unseen | Per day unseen | t by week | Years up | Per day 2025-26 | Worst day 2025-26 |
|---|---|---|---|---|---|---|
| First-hour breakout, half-range target | 4,855 | -5.0 | -1.3 | 5/14 | -11.9 | -806 |
| The same, no target | 2,800 | +7.2 | 1.3 | 5/14 | +3.7 | -806 |
| New York first hour, Jan 2026 settings | 1,369 | -4.5 | -3.9 | 2/13 | -0.1 | -193 |
| The same, Apr 2026 settings | 1,236 | -5.5 | -4.7 | 0/13 | -0.7 | -452 |
| 8:45 New York range with the overnight gap | 924 | -0.4 | -0.3 | 7/17 | +4.7 | -498 |
| London range, broker clock (New York + 7) | 2,484 | +2.4 | 0.9 | 9/15 | +19.5 | -227 |
| London range, London clock | 2,476 | -1.3 | -0.5 | 6/15 | +1.8 | -228 |
| Night range with hourly EMA(100) | 2,731 | +1.3 | 0.7 | 10/17 | +10.2 | -818 |
| London range with the daily trend, held for days | 1,150 | -8.8 | -0.9 | 4/13 | +35.7 | -1,441 |
Pass needed t 2.5, 60% of years, above zero at double cost and better than the reversed trades. None. Free of all costs the best is +39 a day in 2025-26.
A coin flip with a 500 pip stop and target has a +150 day 28% of the time and a -150 day 31%: such days say nothing about skill.
Author's years flatter: the daily-trend rule made +47 a day in its shown years 2023-25 and -9 in 2006-20.

## E212 NAS100 against US30: does a big gap close or widen? (24 Dec 2026): FAIL both ways
Gap moves of at least 1.5 deviations over 5 or 20 days; both legs, equal money. Net bp a trade (weekly t); trading and financing cost about 19 bp for 5 days, 58 bp for 20:
| bet | since 2005 | before costs | to 2004 | 2005-15 | 2016-26 | 6 other pairs |
|---|---|---|---|---|---|---|
| closes, 5 days | -4 (-0.4) | +15 | +19 | -12 | +4 (0.3) | -6 (-1.4), +13 before costs |
| closes, 20 days | -47 (-1.5) | +11 | +82 | -89 | -10 | -37 (-3.2) |
| widens, 5 days | -34 (-3.7) | -15 | -56 | -26 | -42 | -32 (-7.7) |
| widens, 20 days | -69 (-2.2) | -11 | -197 | -27 | -105 | -80 (-7.0) |
Large gaps do close a little within a week, on every pair, but by less than it costs to hold both sides at a retail broker. Do not chase the index that just ran ahead.

## Chart Rules: eight chart setups and the "beginner" trades they warn against (24 Dec 2026; readings locked first, 245 versions): FAIL, two warnings hold
Gold minutes 2006 to Nov 2026 (5m, 15m, 1h, 4h), EURUSD GBPUSD USDJPY AUDUSD 1h, BTC ETH SOL 15m and 1h, US500 15m. Each with its mirror. R = amount risked. Coin = same moment, stop and target, side by coin flip.
| Setup | Gold 15m n, net R (t) | Gold 1h n, net R (t) | Against a coin, gold 1h t | Against a coin, 11 other series t |
|---|---|---|---|---|
| Double top, neckline retest | 799, -0.19 (-5.5) | 175, +0.06 (0.8) | +2.3 | -1.7 |
| Trend change, retest | 826, -0.36 (-7.0) | 199, -0.25 (-2.5) | -0.5 | -2.8 |
| Long wick, buy support | 685, -0.32 (-5.7) | 174, -0.21 (-2.0) | -2.0 | -0.5 |
| Pullback in a downtrend | 3,514, -0.26 (-12.1) | 898, -0.09 (-2.1) | +1.1 | -1.7 |
| Strong close, retest | 372, -0.18 (-3.6) | 62, +0.09 (0.7) | +1.1 | +0.6 |
| Spike, base | 19, +0.16 (0.6) | 11, +0.33 (0.9) | +1.4 | -0.5 |
| Climax, base | 1,775, -0.05 (-2.4) | 349, -0.06 (-1.2) | -0.2 | +0.7 |
| Bull flag, retest | 600, -0.34 (-6.2) | 196, -0.08 (-0.8) | +0.3 | -2.7 |
Warnings, against a coin (gold 15m / 1h / others): shorting a flag's dip t -3.2 / -2.6 / -4.7 (holds); shorting a vertical rise +0.4 / -2.4 / -5.3 (mostly holds); buying a weak poke -2.2 / +0.4 / -1.6.
Wrong way round: buying the second high +1.7 / +3.1 / +6.1, riding a 3-ATR candle +0.1 / +3.6 / +7.4. Moves go on a little more often than they turn; costs eat it.
Follow-ups locked first: both on 50 fresh coins, 1h -0.06 and -0.16 R, 4h 0.00 and -0.06 R; spike ride 4h on 26 large coins 0.00 R (t -0.1). FAIL. (BTC, ETH, SOL 4h +0.18 R t 2.6, gold 4h +0.13 R t 2.0, seen first.)

## E213 Gold after a hard NAS100 fall (24 Dec 2026): FAIL, no rush into gold you can still catch
452 NAS100 falls of 1.5 deviations or more, 2001-2026; gold entered at its reopening the same evening. Net bp a trade (weekly t):
| rule | n | all | 2001-10 | 2011-18 | 2019-26 | silver |
|---|---|---|---|---|---|---|
| buy, next session's close | 452 | -14 (-2.8) | -18 | -15 | -10 (-1.0) | -35 (-3.7) |
| buy, 3 sessions | 381 | -6 (-0.6) | -7 | -18 | +9 (0.5) | -26 (-1.3) |
| buy, 5 sessions | 314 | +5 (0.4) | +10 | -25 | +29 (1.1) | -12 (-0.4) |
| short, next session's close | 452 | +5 (0.9) | +8 | +5 | +0 | +13 (1.4) |
| short, 5 sessions | 314 | -25 (-1.7) | -30 | +5 | -49 | -20 |
On the day of the fall gold gained just 6 bp on average, and it slips about 9 bp before costs in the next session: too little to short, and wrong for buying.
Note for later work: GC=F's daily close is set BEFORE the US stock close, so a rule that buys gold at the same day's close on a stock signal looks ahead.

## E214 The four daily trades as one small account (24 Dec 2026): description, flattering by design
NAS100 dip, turn of month, Bitcoin breakout, Bitcoin dip; May 2015 to Dec 2026, after costs. Chosen on these same years, and the two Bitcoin rules FAILED their bars.
Each trade sized so that a loss of three normal days costs R% of the account. About 38 trades a year; weekly correlations between rules at most 0.12.
| R | past return a year | worst drop | losing years | next year if the edge is HALF as good: middle | 1 year in 20 worse than | losing chance |
|---|---|---|---|---|---|---|
| 1% | +10.6% | -9% | 2 of 12 | +4.5% | -6.5% | 26% |
| 2% | +21.7% | -16% | 2 of 12 | +8.7% | -13% | 27% |
| 3% | +33.3% | -24% | 2 of 12 | +12% | -19% | 28% |
| 5% | +57.4% | -37% | 2 of 12 | +18% | -31% | 31% |
By rule at 1%: Bitcoin breakout +6.3% a year, turn of month +1.9%, Bitcoin dip +1.5%, NAS100 dip +0.6%. The two index rules alone: +2.5%, worst drop -7%.
So more than half of it is the Bitcoin breakout. The whole account did best in 2016, 2017, 2020 and 2023 (+18 to +33% at 1%). What does hold up is the principle: several small, unrelated trades give a steadier account
than one trade with bigger size. Nothing changes live. The paper records E195, E198, E201 and E211 decide.

## Taught chart ideas as building blocks (24 Dec 2026; two plans locked first, 76 readings, 900 idea and condition pairs): two carry information, none pays
Right = share of times price goes 1.5 ATR the idea's way before 1.5 ATR the other way, each idea with its mirror and against its exact opposite (coin = 50). Gold minutes 2006 to Nov 2026 without 2011, EURUSD GBPUSD USDJPY AUDUSD 1h,
BTC ETH SOL 15m and 1h, US500 15m. Break-even after costs on gold: about 53 on 1h, 57 on 15m, 65 on 5m. One plain reading of each idea.
| Idea | Gold 1h (t) | Gold 15m (t) | Others (t) |
|---|---|---|---|
| Fair value gap, first return | 53.2 (3.5) | 51.1 (2.3) | 51.3 (4.0) |
| ... with the 100-candle trend, 2006-16 / 2017-26 | 53.8 (2.7) / 54.8 (3.0), net +0.01 R | | 51.5 (4.0) |
| Displacement candle (1.5 ATR body), followed at once | 52.0 (3.1) | 49.9 (-0.3) | 52.7 (9.1) |
| Range break, at once / after waiting for the gap | 52.5 (2.4) / 51.6 (1.2) | 50.2 / 50.4 | 53.2 (8.2) / 50.6 (1.2) |
| Close beyond the previous day's high | 51.8 (2.5) | 50.1 (0.2) | 51.2 (3.1) |
| Sweeps, equal lows, change of character, order blocks (with rejection, after a sweep, with a gap), hanging man, box, day-hour-5-minute, gap midpoints | 46 to 51 | 47 to 52 | 47 to 52 |
Conditions (trend, four sessions, busy or quiet) that held in both halves: gap return with the trend on 1h; a break of the last swing high while under the 100-candle average turns back (15m 46.6, others 45.7, t -7.4); change of
character in the New York afternoon turns back (gold 15m 45.6 only); selling an inverse gap's retest in a busy 1h market loses (43.9, others 49.1).
Three kinds of gap by candle three's close (gold 15m, back at the gap within 20 candles): inside the wick 89%, beyond it ("breakaway") 78%, red inside the body 94%. At the same distance from the gap the difference is 1 point. No direction in any.
10:00 New York open sequence on 1-minute gold: won 57.0%, needs 57.6%; every other hour 57.1% against 57.1%.
As timing for trend riding, explosion day, first dip and crash buy: seven ways to wait, all earn less per signal than entering at once, in 2018-22 and in 2023-26.
Follow-up locked first, both leading ideas with the trend on 76 coins: FAIL. Strong 4h candle with the trend: 26 large coins +0.05 R (t 2.6), 50 small +0.03 R (t 1.3); BTC, ETH, SOL +0.13 R (t 4.6) but +0.02 in 2025 and +0.07 in 2026. Closed for past prices.

## E215 The turn-of-month rule, unchanged, on Bitcoin (25 Dec 2026): FAIL
147 months, held 10 days on average, net a trade (weekly t):
| | all | 2014-18 | 2019-22 | 2023-26 | above drift |
|---|---|---|---|---|---|
| Bitcoin | +2.2% (2.3) | +2.7% (1.4) | +3.8% (2.3) | **-0.1% (-0.1)** | +0.9% (0.9) |
| 11 other coins, monthly average | +2.3% (1.7) | | | +0.8% (0.5) | +1.6% (1.1) |
One in eight sets of randomly moved windows did better, so most of the gain is Bitcoin's own rise. Nothing since 2023. No paper record; E198 stays on NAS100 and US30.

## The owner's six markets taken apart: gold, BTC, EURUSD, GBPUSD, US500, US30 (25 Dec 2026; plan and three amendments locked, 251 versions on the finding years, three rules judged once): no pass, one near miss
**Corrected 25 Dec, see "Corrections after the audit" at the end: the 4h near miss failed on BTC 2012-17, and the weak close is lower at the next open.**
From now on ideas are judged on these six. Altcoins are extra data only.
Right / needed to break even, in 100, after costs. Chart ideas on the finding years, race of 1.5 ATR each way; day ideas on all years.
| | Gold | BTC | EURUSD | GBPUSD | US500 | US30 (fund) |
|---|---|---|---|---|---|---|
| Follow strength 15m | 49/57 | 52/59 | 51/56 | 49/58 | 49/56 | 50/54 |
| Follow strength 1h | 52/53 | 53/54 | 51/53 | 50/54 | 48/53 | 51/50 |
| Follow strength 4h | 54/52 | 54/52 | 51/52 | 50/52 | 49/52 | 53/49 |
| Gap return 1h | 53/54 | 52/54 | 51/53 | 49/54 | 52/53 | 52/48 |
| Sweeps, order blocks, change of character 1h | 51/53 | 49/54 | 50/53 | 49/54 | 51/53 | 53/52 |
| 20-day ride | 34/37 | 36/28 | 37/38 | 35/46 | 33/43 | 32/49 |
| Weak close | 64/60 | 61/65 | 59/63 | 57/64 | **71/62, t 3.2** | **74/61, t 3.3** |
Losers sorted (1h): never got going 41%, halfway and back 33%, in between 26%, stopped and then reached the target 56%. Coin-flip entries: 41, 33, 26, 55. So stops and targets don't repair them. On 15m cost is the whole loss.
What winners show more: price already far from its 20-candle average on the trade's side. Finding years, 1h: 2 to 3 ATR away 0.00 R, over 3 +0.11, over 4 +0.23.
| Rule (judged once) | n | net R (t) | before costs |
|---|---|---|---|
| Follow strength when over 3 ATR from the 20-candle mean, 1h, stop 1.5 ATR, out after 20 candles | 2,430 | +0.03 (0.8) FAIL | +0.12 (3.4) |
| the same on 4h | 634 | **+0.15 (1.7) FAIL, near miss**, 5 of 6 markets up | +0.22 (2.5) |
| Three-day dip on all six | 248 | -0.02 (-0.4) FAIL | |
The 1h pattern before costs on 23 other markets: +0.09 (t 5.4), 20 of 23 up, but -0.07 after costs. On 43 altcoins: nothing. 4h on both groups: nothing after costs.
BTC 4h: +0.68 R in 2018-22 (n 100, t 3.0), +0.76 R in 2023-26 (n 89, t 2.4), 8 of 9 years up. Best of 18 looks and alone it needed t 3.5, so no pass.
Weak close on the US500 index 2005-12, another price source: +0.39%, t 3.2.
Method note: random entries drawn within 30 days of a signal in the same direction already know the move. Use coin-flip entries from any date.

## Three strategies of our own (24 and 25 Dec 2026; plans locked, about 330 versions in the first design): no pass, the crash half holds
- **Slow Rider** (day and 4h 20-candle direction, 15m gap return, 5m entry, days-long ride): 11,768 set-aside trades, +0.10 R, t 1.3; oil, gas, grains, metals -0.16 R (t -2.5); shares, bonds, currencies -0.31 R (t -7.2). The 15m set-up and 5m timing add nothing.
- **Weak close, three-day dip, turn of month, month-end bonds at each market's own close** on UK, French, Dutch, Japanese, Australian, small US shares and German, UK, US bonds, 2005-20: -0.4% a year, t -0.5. German and UK 10-year month-end +0.09% and +0.12%, t 1.7 and 1.9.
- **20-day ride plus market crash buy, 43 coins neither had touched:** book t 1.4, FAIL. Crash buy alone: **+2.3% a crash day after 0.5% costs, 74 days, 52 up, t 4.1**, 2023-26 +1.6% (t 4.4). Same dates as before, only the coins are new. Ride alone t 1.9 by month, -3.2% a unit in 2025-26.


## E216 The 20/10-day breakout, unchanged, long only, on NAS100 and US30 (25 Dec 2026): FAIL
Half in each, net, return a year at 1x (Newey-West t): since 2005 +1.3% (0.8); to 2004 +0.3% (0.1); 2005-15 -1.3% (-0.5); 2016-26 +3.9% (1.6). Holding both: +5.5% (1.6).
Alpha against holding t 0.0. NAS100 alone +2.8% (1.2), US30 -0.2% (-0.1). 18 other indices -0.1% (-0.1). It halves the worst drop (-27% against -57%) by being out half the time, no more.
With E203 (metals) the breakout works on Bitcoin only, if at all. Daily trend rules are now closed on gold, silver, NAS100 and US30.

## E217 Gold and Bitcoin around scheduled Fed decisions, bought (25 Dec 2026; five versions locked first): all FAIL
Net per trade in bp, weekly t. Gold periods to 2010 / 2011-18 / 2019-26 (207 decisions); Bitcoin 2014-18 / 2019-22 / 2023-26 (97).
| Trade | All (t) | Three periods | Second set (t) |
|---|---|---|---|
| Gold, the day up to the decision | +0.1 (0.0) | -10 / +7 / +6 | silver +8 (0.6) |
| Gold, through the statement to the next close | -4.5 (-0.3) | +24 / -41 / -3 | silver -11 (-0.5) |
| Bitcoin, the day before | -13 (-0.4) | -41 / +30 / -26 | 11 coins -5 (-0.1) |
| Bitcoin, decision day | +24 (0.6) | -112 / +180 / +16 | 11 coins +83 (1.7) |
| Bitcoin, the day after | -16 (-0.4) | +43 / -19 / -75 | 11 coins +26 (0.3) |
Bitcoin's good decision days sit in 2019-22 (t 2.4) and shrink to +16 bp (t 0.3) after. Shorts were not tested. With E102 and E205, scheduled Fed days are closed on daily prices.

## Corrections after the audit (25 Dec 2026; an outside audit of the paper rules, each point rebuilt with separate code): two rules fall, one stands
| Rule | First written | Rebuilt | Now |
|---|---|---|---|
| Follow strength over 3 ATR from the mean, 4h, BTC | +0.68 R (2018-22), +0.76 R (2023-26) | **2012-17, never used: -0.06 R, 186 trades** (Bitstamp, 0.20% there and back) | not confirmed |
| the same, 4h, all six markets, all years | +0.15 R, t 1.7 on the judged years | +0.09 R, t 1.8, 1,732 trades; without BTC +0.01 (t 0.3); since May 2020 without BTC -0.10 (t -1.1) | falls |
| the same, 1h | +0.12 R before costs, t 3.4 | since May 2020 without BTC +0.02 before costs, -0.06 after, 1,344 trades | faded |
| Weak close US500 | +0.48% 2020-26, t 3.8, at the signal's own close | next open, in and out: 2007-26 +0.30%, 547 trades, t 3.5; 2020-26 +0.28%, t 1.9; 2025-26 +0.16% | stands, weaker |
| Weak close US30 | +0.32% 2020-26, t 2.6 | next open: 2007-26 +0.29%, 561 trades, t 3.4; 2020-26 +0.34%, t 2.4; 2025-26 +0.34% | stands |
| Weak close, 12 other countries' funds | +0.24% to +0.27%, t 2.2 to 2.5 | next open +0.11%, t 0.9; to 2019 +0.04% (audit) | falls |
| Month-end US bonds | t 4.6 | sold at the month's last close +0.27%, t 4.6; sold at the next open +0.04%, t 0.6 (audit) | stands, only with the last close |
| US500 last half hour follows a day over 1% | not in this file | 2005 to May 2020 +9.2 bp, t 4.1; 2020-26 -3.8 bp, t -2.5 (audit) | fail |
Two lessons. (1) Old years alone don't pass a rule: it needs to be above zero before and after 2020. (2) With a mark of t 3, 300 trades only show an edge of 0.27 R a trade, 1,000 show 0.15, 5,000 show 0.07. A fail on a few hundred trades means no big edge seen, not that nothing is there.

## E218 A close out of an unusually quiet day (narrowest range of 7), followed, all five markets (25 Dec 2026; four versions locked first): all FAIL
Net in the market's own daily sigma (weekly t), pooled; 18 other indices as the second set.
| Version | All | 2005-11 / 2012-18 / 2019-26 | Against the market's own drift | Second set |
|---|---|---|---|---|
| Up, 1 day (n 1,818) | -0.01 (-0.3) | 0.00 / +0.04 / -0.05 | 0.00 (0.1) | -0.09 (-5.3) |
| Up, 5 days (1,423) | +0.06 (0.9) | -0.12 / +0.22 / +0.02 | -0.06 (-0.8) | -0.12 (-2.2) |
| Down, 1 day (1,454) | -0.11 (-3.7) | -0.20 / -0.03 / -0.13 | -0.02 (-0.7) | -0.03 (-1.4) |
| Down, 5 days (1,285) | -0.40 (-5.4) | -0.56 / -0.20 / -0.48 | -0.11 (-1.5) | -0.21 (-2.8) |
Quiet days say nothing about direction. Don't pick out Bitcoin up (t 2.4): best of 20 looks, at a time Bitcoin itself rose.
**D3 repeated by Astra** (issue #3, 25 Dec 01:42 and 02:04 UTC) from FRED's NASDAQ-100 closes with its own code, no stop: 2005-15 +49 bp, 102 trades, t 3.1; 2016-26 +52 bp, 91 trades, t 3.2.
At the next session's close instead +7 bp, t 0.5 since 2016. So the numbers are right and the late-entry weakness (E199) is confirmed; same index and years, so it is no new evidence for the edge. US30 and the stop were not repeated.

## E219 The NAS100 dip signal at real CFD prices (25 Dec 2026; timing study, plan locked first): holds, an evening entry is as good as the close
New free data: HistData NSXUSD, one-minute NAS100 CFD, Nov 2010 to 13 Nov 2026 (bid). Clock checked: New York time all year, not the fixed EST its site states. 15:59 moves with the index close to 2-5 bp a day.
Same 152 trades, stop checked every minute, nights included, net (weekly t): index +36 bp (2.1), CFD bought 15:59 +37 (2.4), bought 18:05 +42 (2.6). By halves, CFD: 2010-18 +23 (1.1), 2019-26 +56 (2.5). Without a stop +56 (4.3).
| Entry (138 trades that have every time) | 2010-18, bp (t) | 2019-26, bp (t) |
|---|---|---|
| 15:59 | +9 (0.4) | +54 (2.2) |
| 16:10 | +17 (0.8) | +51 (2.1) |
| 18:05 (Sunday after a Friday) | +18 (0.8) | +46 (1.9) |
| 20:00 | +23 (1.1) | +43 (1.8) |
| 03:00 | +20 (1.0) | +46 (2.1) |
| 09:31 | +9 (0.4) | +25 (1.2) |
This table frees the next trade only at the rule's exit, not at a stop, so it leaves out some re-entries after stops and reads lower than the line above.
Early call, 2010-18 / 2019-26: 15:45 confirmed by the close 96% / 90%, signals caught 93% / 87%, net +13 / +53 bp; 15:30 is clearly worse (88% confirmed, 84% caught since 2019). It met the condition to replace the after-close message,
but gains nothing over an evening entry and is wrong 1 time in 10, so the live rule stays. I also let the bot send an entry until 20:00 New York. That was a mistake: E195's locked plan says 15-50 minutes after the close, never later, so the main channel is putting it back. What the evening prices show is unchanged.
Same trades as E193, so this supports the prices and the timing, not the edge itself. The bid is used on both sides; the spread is in the 3 bp.
**Correction, 25 Dec 2026 (main channel, after Astra's check in #3, 8055260406).** (1) The clock is New York time only to 2018. From 2019 it is London time minus 5 hours, one hour behind New York in the weeks when the US is on summer time and Europe is not. Two public copies of these files (gym-market-data, nasdaq-qqq-options-data) found the same.
By index closes, 2 of about 65 trades since 2019 touch such a week (bought 2021-03-25 and 2024-03-15). Even a 1% wrong price on both would move the 2019-26 average by about 3 bp of 54, so the result stands. It was not run again.
(2) The headline 152 trades and +37 bp are not what the committed script gives: its results file has 147 trades and +28 bp at 15:59 (84 at +11.5 to 2018, 63 at +50.3 after). The table is right. (3) If the 16:10 price is missing, the script sells at 15:59, before the close is known. How often that happened wasn't counted.
**Rerun with all three fixed (25 Dec 2026, `edges/lib/histdata.py` clock, exit always after the close):** 149 trades bought at 15:59, +29 bp: 84 to 2018 at +11.5 (t 0.6), 65 since 2019 at +51.9 (t 2.4). 18:05 gives +18 (0.8) and +48 (2.1).
No entry time moved by more than about 2 bp. The conclusion holds; the figures in the headline above (152 trades, +37, +42, +56) do not and should not be quoted.

## Something that trades every day: one book of six rules, and the currency fixes (25 Dec 2026; two plans locked first, 3 versions): both miss
**The everyday book** (weak close US500 and US30, NAS100 dip, turn of the month, month-end bonds, crash buy on 43 coins at 1% costs, trend riding on the 76 coins with prices here; shares filled at the next open, calendar rules by closing order, sizes set beforehand). Per day, t by week:
| | a year | t | after the markets' own moves | months up |
|---|---|---|---|---|
| 2008-19 | +7.3% | 3.2 | 2.5 | 65% |
| 2020-26 | +16.7% | 2.99 (needed 3) | 2.2 | 56% (needed 75) |
| 2025-26 | -3.8% | -0.4 | 0.0 | 38% |
Something open every weekday since 2020, a buy or sell on 74%, up on 53%. Worst fall 17%. Trend riding on coins lost 10.7% a year in 2025-26, the share and bond rules made 7.4%. Most members were chosen with 2020-26 in view. No size or member is to be changed afterwards.
**Euro and pound around the fixes** (Krohn, Mueller, Whelan, Journal of Finance 2024, exact windows): Europe (sell 8:00 Frankfurt to the ECB fix, buy the London fix to 17:00 New York) 2005-19 +2.1 bp a day after costs, t 3.3 (before costs +4.8, t 7.6); **2020-26 -1.3 bp** (before costs +1.4, t 1.7).
Tokyo version 2005-19 +0.6, t 1.5; 2020-26 -2.9 bp, t -6.5. Real to 2019 in all eight legs, mostly gone since. Don't try other clock times on these prices.
**Options activity on SPY, DIA and GLD:** new, but not scored: the free history (Alpha Vantage, back to 2008) gives 25 readings a day.

## E220 Trading days next to a US market holiday, NAS100 and US30 (25 Dec 2026; three versions locked first): all FAIL
Net bp per holiday, mean of the two (weekly t); about 9 a year.
| Version | since 2005 | 1993-2004 / 2005-15 / 2016-26 | 16 foreign indices, own holidays |
|---|---|---|---|
| The last day before | +9 (1.5) | -7 / +9 / +9 | -4 (-1.2) |
| The first day after | -5 (-0.6) | +4 / +4 / -14 | -7 (-1.2) |
| Held through both | +7 (0.7) | 0 / +18 / -3 | -5 (-0.6) |
Holidays were read from gaps in the prices (8 to 10 a year, 1993 cut short); foreign gaps can include missing Yahoo days.

## Price gaps that need no direction (25 Dec 2026; one plan locked first, 4 versions): both fail
**The same coin's funding on Binance and Bybit** (3-day average gap of 1 bp per 8 hours or more, short the dearer side and buy the cheaper, 0.30% a round trip, money on both sides, top-ups and forced closes). Last 300 days: SOL, XRP, DOGE and LINK took 1 to 3 trades each, earned 0.05 to 0.17% and paid 0.30 to 0.75%.
At half the gap -4.3 to -5.4%, at double no trades. Four of ten below zero ends it (7 of 10 above zero were needed), so the other six coins and the old years were not scored. BTC's largest 3-day gap in 90 days was 0.41 bp. Limits: one funding print a day, the price difference between the two futures left out. In the FTX week the gaps were 1 to 4% per 8 hours with the two futures 4 to 6% apart.
**Buy bitcoin, sell the dated future** (CME front month through BITO, spot at the same moment, monthly; 0.7% a year costs, 4/3 of the size tied up, 2% a year for an exchange failing, less the 3-month bill):
| | before costs, a year | t | after everything | t |
|---|---|---|---|---|
| Dec 2021 to 2023 | 5.8% | 2.9 | -1.8% | -1.2 |
| 2024 to Nov 2026 | 9.1% | 11.3 | -0.2% | -0.3 |
The gap is real but about the size of the cash rate; without the failing-exchange charge it is 1.2% a year over cash (3% needed). Funding, last 30 days: BTC 4.5 to 5.3% a year, ETH 3.7 to 4.7%, under the 10% line.

## E221 The published "noise band" day trade on NAS100 (25 Dec 2026; plan locked first, two versions): FAIL after costs, a clear effect before them
One-minute CFD prices 2011 to 13 Nov 2026. Follow a move beyond the usual size for that time of day, checked every half hour, flat by the close. Net bp per day traded (weekly t), 3 bp a round trip.
| | all | 2011-15 / 2016-20 / 2021-26 | before costs | at 1.5 bp | since May 2024 (published) |
|---|---|---|---|---|---|
| NAS100, paper's final form | +2.0 (1.7) | +0.8 / +1.9 / +3.3 | +6.4 (5.2) | +4.2 (3.4) | +1.7 (0.4) |
| NAS100, held to the opposite band | +2.9 (1.8) | +0.9 / +0.4 / +7.0 | +6.0 (3.8) | +4.5 (2.8) | +5.0 (1.3) |
| US500, paper's final form | -0.6 (-0.6) | +1.1 / -2.6 / -0.2 | +3.9 (3.9) | +1.7 (1.6) | -4.0 (-1.6) |
| US500, held to the opposite band | +0.1 (0.1) | +1.7 / -2.1 / +0.8 | +3.3 (2.3) | +1.7 (1.2) | -0.9 (-0.3) |
Large moves for the time of day do carry on a little on both indices, but break-even is about 4 to 6 bp a round trip on NAS100 and 3 on US500. That is too thin at CFD costs. It fails the bar at 1.5 bp too (US500 t 1.6 and 1.2), and little is left on US500 since publication.
Changes from the paper: rules from public summaries, no volume so VWAP is a plain average, no volatility sizing. Do not re-tune on these prices; only new prices could change the answer.

## E222 The published 5-minute opening range day trade on NAS100 (25 Dec 2026; plan locked first, two versions): FAIL, costs take all of it
One-minute CFD prices 2011 to 13 Nov 2026. Buy or sell in the direction of the first five minutes, out by the close. 1% of the account at risk, at most 4 times the account (it was at 4 times on at least half the days). Net bp of the account per day (weekly t), 3 bp a round trip.
| | all | 2011-15 / 2016-20 / 2021-26 | before costs | at 1.5 bp | days won |
|---|---|---|---|---|---|
| NAS100, stop at the range's other end, target 10 times the risk | -0.6 (-0.2) | -6.0 / +2.9 / +0.9 | +10.2 (3.9) | +4.8 (1.8) | 23% |
| NAS100, stop 5% of the average day's range | -1.6 (-0.7) | -3.5 / +1.5 / -2.8 | +10.4 (4.5) | +4.4 (1.9) | 10% |
| US500, first version | -4.7 (-2.0) | -1.5 / -7.5 / -4.6 | +6.9 (3.0) | +1.1 (0.5) | 20% |
| US500, second version | -10.3 (-6.1) | -6.4 / -12.4 / -11.4 | +1.7 (1.0) | -4.3 (-2.5) | 9% |
In the paper's own years (2016 to Feb 2023) NAS100's first version made +14.3 bp a day before costs (t 3.7) and +3.8 after (t 1.0); in all other years -4.4 after. At size 1 the gain is 2.5 to 3 bp a trade before costs, the size of the cost itself.
With E221: big early moves do carry on a little within the day, by 3 to 6 bp a trade on NAS100. No version of that pays a CFD spread. More rules that follow the day's move on index minutes are not worth testing unless the expected move is several times larger.
Rules from summaries and memory, the paper itself was not read.

## E223 NAS100 in the hours after a Fed decision (25 Dec 2026; four versions locked first): all FAIL, a coin flip
122 of 126 scheduled meetings 2011 to Nov 2026 (four in 2023 have no usable prices), one-minute CFD prices, sold or covered at 15:59. Net bp a trade at 5 bp cost (weekly t):
| | NAS100 | before costs | 2011-15 / 2016-20 / 2021-26 | US500 |
|---|---|---|---|---|
| With the first 30 minutes | -10.5 (-1.0) | -5.5 | -16 / -5 / -11 | -7.2 (-0.8) |
| Against the first 30 minutes | +0.5 (0.1) | +5.5 | +6 / -5 / +1 | -2.8 (-0.3) |
| With the first 60 minutes | -5.3 (-0.8) | -0.3 | -10 / -3 / -3 | -1.0 (-0.2) |
| Against the first 60 minutes | -4.7 (-0.7) | +0.3 | 0 / -7 / -7 | -9.0 (-1.5) |
The usual first move is 0.2 to 0.35%, and it does not say which way the afternoon ends, also not after the larger half of reactions. With E102, E205 and E217, Fed days are closed.

## E224 NAS100 at night after a weak day (25 Dec 2026; four versions locked first): all FAIL; one is close, too thin after costs
One-minute CFD prices 2011 to 13 Nov 2026, sold at 03:30 New York. Weak = the day fell; big = it fell by more than the average daily move. Net bp a night at 3 bp cost (weekly t):
| Bought | NAS100 | 2011-15 / 2016-20 / 2021-26 | before costs | over other nights | US500 |
|---|---|---|---|---|---|
| 18:05 after a weak day | +2.7 (2.3) | +2.1 / +4.4 / +1.9 | +5.7 (4.9) | -0.1 (-0.1) | +3.0 (2.6) |
| 18:05 after a big fall, about 43 a year | +6.0 (2.8) | +4.8 / +9.6 / +4.1 (1.3) | +9.0 (4.2) | +3.0 (1.4) | +6.2 (2.9), since 2021 +1.8 (0.6) |
| 01:30 after a weak day | -0.2 (-0.2) | +0.4 / +0.2 / -1.0 | +2.8 (3.6) | -1.4 (-1.8) | -0.1 (-0.1) |
| 01:30 after a big fall | +1.4 (1.1) | +3.3 / +1.9 / -0.6 | +4.4 (3.4) | 0.0 (0.0) | +2.1 (1.2) |
Luck: 0.2% of random draws met the first marks. The night rise is real before costs (every night 18:05 to 03:30: NAS100 +4.1 bp, t 5.7; US500 +3.1, t 4.3), the size of a CFD spread, and has shrunk since 2021. The weak-day condition adds little on NAS100. Near miss = FAIL; not to be re-cut on these prices.
Useful for the dip signal: after a fall, a buy at 18:05 or later that evening is on the right side of the night. Paper read from memory.

## E225 Junk bonds against NAS100 and US30, held 5 to 10 days (25 Dec 2026; four versions locked first): all FAIL, one near miss
Credit = HYG over IEI with dividends, daily, trades 2008 to 24 Dec 2026, both markets pooled. Net bp a trade (weekly t):
| Version | all | 2008-13 / 2014-19 / 2020-26 | over the market's average day | 16 foreign indices |
|---|---|---|---|---|
| Index near its high, credit weaker over 20 days: short 10 sessions | -3 (-0.1) | +18 / +6 / -29 | +48 (1.9) | +12 (0.5) |
| Index down over 20 days, credit stronger: buy 10 sessions | +50 (1.9) | +89 / +51 / +23 | -1 (-0.1) | +41 (1.7) |
| Credit far stronger over 5 days than the index explains: buy 5 sessions | +48 (2.7) | +109 (3.9) / +1 (0.0) / +60 (1.7) | +22 (1.3) | +35 (2.3) |
| Credit far weaker than the index explains: short 5 sessions | -40 (-1.7) | -67 / -59 / -10 | -14 (-0.6) | -25 (-1.3) |
Luck for the family 0.3%. The third is a near miss: nothing in 2014-19, and more than half of it is the market's usual rise. NAS100 alone reads t 3.1 and US30 1.3; do not pick NAS100 out. JNK in place of HYG gives the same picture.
Weak credit near a high meant smaller rises, not falls: no use for shorts.

## E226 Chip shares leading NAS100, held 5 or 20 days (26 Dec 2026; four versions locked first): all FAIL
^SOX against ^NDX, daily closes, trades 1996 to 23 Dec 2026. Strong or weak = the 20-day chip move beyond what the index explains, in the top or bottom tenth of its last 250 days. Net bp a trade (weekly t):
| Version | 1996-2004 / 2005-14 / 2015-26 | 2005-26 | over NAS100's average day, 2005-26 | 16 foreign indices |
|---|---|---|---|---|
| Strong chips: buy 5 sessions | +68 / +20 / +20 | +20 (0.9) | -11 (-0.5) | +6 (0.4) |
| Strong chips: buy 20 sessions | +319 / -60 / +108 | +33 (0.5) | -90 (-1.4) | +19 (0.4) |
| Weak chips: short 5 sessions | -129 / -43 / -43 | -43 (-2.0) | -12 (-0.6) | -34 (-2.2) |
| Weak chips: short 20 sessions | -76 / -208 / -77 | -133 (-1.9) | -8 (-0.1) | -57 (-1.1) |
Luck for the family 2.1%. The buys earn less than an ordinary NAS100 day; the shorts lose because the index rises anyway. US30, US500 and the Composite say the same. The short losses are not a buy signal: over the average day they are nothing.

## Too late in, too long in: the owner's two ideas (26 Dec 2026; one plan locked first, 27 looks): true as a description, no fix passes
47,000 past trades of the live and chart rules, 744 ended paper trades, random entries beside them. A move = a swing with turns of 3 average candles, known only afterwards.
**What happens:** following strength on gold, BTC, EURUSD, GBPUSD, US500 and US30 (1h and 4h) has 62% of the move behind it at entry (random 49%, random after the same run 60%), is ahead by 1.43 of the risk at best, keeps 0.05, and 67% of trades end after the move has turned (random 69%). A move is only visible after about 60% of a usual one.
The live bounce trades are the other way round: 87% bought while price was still falling.
**Entry in the middle** (a third to two thirds of the usual move already run, known at that moment), judged years: -0.05 of the risk after costs, against -0.03 for the rest, t of the difference -0.5. Trend riding on coins: +0.20 in the middle, +0.77 past the usual size.
**Earlier ways out**, change per trade in risks, judged part (t):
| | now | thirds at TP1 and TP2, rest as now | thirds at TP1 to TP3 | out on a stall | out after giving back half |
|---|---|---|---|---|---|
| following strength | -0.04 | -0.03 (-3.8) | -0.04 (-3.5) | -0.02 (-2.1) | -0.01 (-1.7) |
| trend riding, coins | +0.77 | -0.41 (-2.4) | -0.57 (-2.4) | -0.35 (-1.7) | -0.24 (-2.3) |
| trend riding on days, six markets | -0.14 | 0.00 (0.1) | 0.00 (0.1) | +0.02 (0.4) | 0.00 (0.0) |
| weak close, NAS100 dip | +0.15 | 0.00 (0.3) | 0.00 (0.4) | -0.12 (-2.8) | -0.01 (-0.9) |
| crash buys | +0.06 | +0.03 (0.9) | +0.05 (1.1) | -0.17 (-3.0) | -0.03 (-1.7) |
Parts take trend riding on coins from +11.6% to +5.3% a buy. Ended paper trades (34 days, described only): -1.4% a trade, -1.0 to -1.3% with an earlier way out; they still lose.
Correction after scoring: on hour candles a stop and a target can share a candle, and counting the stop first makes parts look about 0.02 worse. On 5-minute prices: -0.026 (t -3.3) judged, random entries -0.014. Read the chart rows as "no gain". The verdict is unchanged. Nothing changes in the live rules.

## E227 Fear coming down: buy after VIX drops a quarter from a peak (26 Dec 2026; two versions locked first): both FAIL
VIX's 10-day highest close in the top tenth of 250 days, today at least 25% below it. NAS100 and US30 pooled, 1991 to 23 Dec 2026, 111 separate spells. Net bp a trade (weekly t):
| Held | 1991-2004 / 2005-14 / 2015-26 | 2005-26 | over the market's average day, 2005-26 | 16 foreign indices |
|---|---|---|---|---|
| 10 sessions | +82 / -46 / +27 | +1 (0.0) | -49 (-0.9) | +22 (0.7) |
| 20 sessions | +259 / -39 / +54 | +19 (0.2) | -79 (-0.8) | +48 (0.8) |
Luck for the family 1.1%. Buying a day later changes nothing. By the time fear has dropped the bounce has already happened; worst single trade -29%.

## Built from that into the paper bot's messages (26 Dec 2026): what is shown changes, no rule changes
- **Kept off Telegram, still traded and recorded:** the four bounce rules (panic_h1, panic5m_watch, panic15m_watch, breadth15m_watch). `edges/alerts/quiet.json` holds the list, the reasons, the way back and what would bring one back. Together 787 ended trades to 25 Dec, -2.02% each, 36% won, t -1.9 by day. One by one only the 5-minute (t -2.1) and the 1-hour rule (t -1.9) lose clearly; the 15-minute one (t -1.4) and the market-wide one (t -0.9) go with them because they are the same idea and none made money in its judged past years (E22, E37, E38, E40). It is the paper record of eight falling weeks, not proof of a loss for ever. UpScout, climax, the pretend 50s, weak close, bonds, gold and silver and the monthly mix are still sent.
- **How much of a usual move had run** is on each new trade, from candles that had ended before the entry. `edges/alerts/moves.py` gives the study's own figures (696 of 696 checks). UpScout buys while price is still falling in 85% of 106 past trades.
- **A stalled trade** is told once: at least one step ahead before, then no new best close for a quarter of its time. On past UpScout trades that is 61 of 106; they stood at +3.1% then and ended at +2.6% after costs, so leaving there is no gain once costs are out. Information only.
- **Crash buys sold in thirds at TP1 to TP3** are kept beside the real exit (`thirds` in alerts/levels.json). To be looked at after 12 crash days, as agreed for those accounts.

## E228 A strong bounce after a deep fall, held 20 sessions (26 Dec 2026; two versions locked first): both FAIL
Index 10% or more under its 250-day high, then up 4% or more in 3 sessions. NAS100 from 1986 and US30 from 1992 pooled, to 23 Dec 2026, 152 trades. Net bp a trade (weekly t):
| Version | to 2004 / 2005-14 / 2015-26 | 2005-26 | over the market's average days, 2005-26 | 16 foreign indices, own signals |
|---|---|---|---|---|
| Buy the bounce | +62 / +35 / +87 | +64 (0.6) | -41 (-0.4) | +40 (1.2), 6 of 16 up |
| Sell it short | -120 / -92 / -144 | -121 (-1.2) | -17 (-0.2) | -105 (-3.1) |
Luck for the family 1.4%. Positive in every period but no better than holding for any 20 days, with single trades down to -32%. "Bear-market rallies fail" is not true often enough to short.

## E229 Fear gauge switch on the paper book's share trades (26 Dec 2026; one version locked first): FAIL
NAS100 dip and turn of the month at 1% risk, held only on evenings when VIX closes under VIX3M (off 11% of days). Jul 2006 to 23 Dec 2026, after costs.
| | without | with the switch |
|---|---|---|
| A year | +2.8% | +2.1% |
| Return per unit of risk, 2006-12 / 2013-18 / 2019-26 | 0.78 / 0.59 / 0.74 | 0.61 / 0.56 / 0.67 |
| Worst drop | -6.8% | -6.8% |
| 16 foreign indices, return per unit of risk | 0.52 | 0.47 |
Better than only 25% of random switches (foreign 45%). It removes a tenth of the days in the market and a quarter of the money: these rules earn when others are afraid. Do not add fear filters to them.

## Forced traders and known clocks (26 Dec 2026; 14 versions, plan locked before scoring, each scored once)
Net bp a trade (t by week or month):
| Rule | older years | recent years | Verdict |
|---|---|---|---|
| **Month-end bonds, unchanged rule on LQD MBB TIP MUB** (never used before) | to 2019: +19 (4.7) | 2020-26: +20 (2.6); 2023-26: +21 (2.3) | **PASS, paper** (`edges/bots/month_end_bonds.py`, second book). All: t 5.1, 215 months, 68% up, 4 of 4 funds. Over other 5-day stretches of the same months +22 (3.7). Moves with the first four funds (0.79): it backs that rule up, it is not a second edge |
| Five standing rules as one book, equal monthly swing | 2010-19: t 3.4 | 2020-26: +2.4% a year (3.1), worst fall 3.0%; 2025-26 +0.9% (0.5) | Better than any one alone (2.1). NOT PROOF: rules were chosen with those years in view |
| Bitcoin with funds heavily short (Astra's rule, repeated) | 2020-22: +330 a week | 2023-26: +130 (1.2) | Sums confirmed: all +220 (2.2). No picks in 2026 |
| Same rule on EUR GBP JPY AUD, gold, silver, US500, US30 | | 2020-26: -2 (-0.1), 660 weeks | FAIL |
| Same rule on ether | 2022-23: -87 | 2024-26: +247 (1.2) | No big edge seen, 48 weeks |
| Dollar/yen gotobi, long into the Tokyo fix / short after | to 2018: +5.8 (5.1) / +4.6 (5.3) | 2019-26: +0.5 (0.4) / +0.9 (0.8) | FAIL now |
| Month-end hedging into the London fix, EUR and GBP / after it | to 2019: +16 (4.4) / 0 | 2020-26: -5 (-1.1) / 0 | FAIL now |
| Even weeks after the Fed, US500 and US30 | 1998-2016: (3.4) | 2017-26: (-1.7) | FAIL |
| Mid-month pay days, US500 and US30 | 1998-2019: +22 (2.3) | 2020-26: -6 | FAIL |
| Bonds after a 10- or 30-year auction, IEF and TLT, 5 days | 2008-16: +25 (1.9) | 2017-26: -14 (-1.1) | FAIL |
| Bitcoin funds at 4 PM New York | | 2024-26: -6 | FAIL |
| New coins sold against bitcoin | | 100 coins: -830 (-0.7), 66% won | No lead. A few runaways wipe it out |
The known clocks paid until about 2016-19 and stopped. Month-end bond buying is the one still there.

## E230 Hold the strongest of the five for a month (26 Dec 2026; two versions locked first): both FAIL
NAS100, US30, gold, silver, and Bitcoin once it has 6 months of prices. Each month end, buy the best of the last 6 months if it rose. Mar 2001 to 23 Dec 2026, after costs and financing. % a month (t):
| Ranked on | 2001-08 / 2009-17 / 2018-26 | 2005-26 | over holding all five, 2005-26 / 2018-26 | best 4 of 19 foreign markets, over all 19 | worst drop |
|---|---|---|---|---|---|
| Plain 6-month return | -0.15 / +4.76 / +0.94 | +2.33 (2.7) | +1.42 (2.1) / +0.04 (0.0) | +0.15 (0.8) | -71% |
| Return per unit of risk | -0.13 / +3.71 / +1.05 | +1.98 (2.6) | +1.06 (1.7) / +0.15 (0.1) | +0.13 (0.8) | -62% |
Luck for the family 1.7%. Without its Bitcoin months the rule makes +0.2 to +0.3% a month (t 0.5 to 0.7). It is a bet on Bitcoin's early years. Holding all five equally made +0.8% a month (t 2.6), worst drop -36%.

## E231 Gold and silver around first notice day (27 Dec 2026; two versions locked first): both FAIL
Does rolling out of COMEX contracts push the metal down? GLD and SLV (no contract jumps), 214 trades, Nov 2004 to 24 Dec 2026, after costs. Net bp a trade (weekly t):
| Version | 2004-11 / 2012-18 / 2019-26 | all | over the same trade at other month ends | platinum and palladium |
|---|---|---|---|---|
| Short the 5 sessions before | -110 / +11 / +15 | -24 (-1.0) | +10 (0.4) | -16 (-0.5) |
| Buy the 5 sessions after | +9 / -13 / +58 | +20 (0.7) | -4 (-0.1) | +88 (2.1) |
Luck for the family 0%. Notice days are like any other month end. The platinum and palladium figure is the second set of a rule that failed: do not pick it out.

## E232 Many weak signs together, NAS100 and US30, 5 sessions (27 Dec 2026; two versions locked first): both FAIL
Ridge model on 14 daily signs (own trend, dips, VIX, 10-year yield, dollar, chips, credit, month end), refitted each New Year on earlier years only. Trades 2001 to 23 Dec 2026, after costs. Net bp a trade (weekly t):
| Version | 2001-08 / 2009-17 / 2018-26 | 2005-26 | over the market's average days | same recipe on 16 foreign indices |
|---|---|---|---|---|
| Buys and shorts (1,057 trades) | +39 / +10 / +22 | +22 (1.7) | +6 (0.5) | -7 (-0.9) |
| Buys only (925) | +32 / +27 / +21 | +27 (1.9) | +5 (0.4) | +7 (0.8) |
Luck for the family 0.8%. The 135 shorts made -8 bp each. The largest weights are high fear and month end, both already on paper through D3 and the turn of the month. Adding the weak signs up does not make a strong one.

## E233 NAS100 around big-tech results (27 Dec 2026; two versions locked first): both FAIL
Apple, Microsoft, Alphabet, Amazon; 89 results seasons Oct 2004 to Nov 2026, dates from SEC filings, after costs. Net bp a trade (weekly t):
| Version | 2004-11 / 2012-18 / 2019-26 | all | over NAS100's average days | US30 around four big banks' results |
|---|---|---|---|---|
| Buy 5 sessions before the first reports, sell on its day | +50 / +37 / -19 | +21 (0.7) | -10 (-0.4) | +34 (1.6) |
| Buy the session after the last, hold 10 | -1 / +38 / +105 | +49 (1.3) | -13 (-0.4) | +23 (0.9) |
Luck for the family 0.9%. Whatever single shares do around their results, the index does nothing special.

## E234 Gold around Lunar New Year and Diwali (27 Dec 2026; two versions locked first): both FAIL
GLD, 44 festivals 2005 to 2026, dates computed, after costs. Net bp a trade (weekly t):
| Version | 2005-11 / 2012-18 / 2019-26 | all | over gold's average days | silver |
|---|---|---|---|---|
| Buy the 15 sessions before | +73 / -22 / +124 | +64 (0.9) | -3 (0.0) | +43 (0.4) |
| Short the 10 sessions after | -134 / +53 / +97 | +10 (0.2) | +52 (0.8) | -53 (-0.4) |
Luck for the family 0.3%. The rise before the festivals is gold's usual rise. Lunar New Year alone +107 (1.4), Diwali alone +20 (0.2); neither is a reading to act on.

## E235 Gold after big money flows in GLD (27 Dec 2026; four versions locked first): all FAIL
Change in the fund's tonnes over 5 sessions, top or bottom tenth of the last 250 days; traded at the next close, held 10 sessions, 2006 to 24 Dec 2026, after costs. Net bp a trade (weekly t):
| Version | 2006-11 / 2012-18 / 2019-26 | all | over gold's average days | silver and miners, same days |
|---|---|---|---|---|
| Big inflow, buy | +24 / -24 / +11 | +3 (0.1) | -40 (-1.6) | -44 (-0.8) |
| Big inflow, short | -60 / -12 / -47 | -39 (-1.6) | +4 (0.1) | -2 (0.0) |
| Big outflow, short | -35 / -8 / -112 | -56 (-1.8) | -13 (-0.4) | -116 (-2.1) |
| Big outflow, buy | -1 / -28 / +77 | +20 (0.6) | -23 (-0.7) | +70 (1.3) |
Luck for the family 0.3%. Knowing what the big fund bought or sold last week says nothing about gold's next two weeks.

## E236 The price of fear against real swings, NAS100 and US30, 20 sessions (27 Dec 2026; two versions locked first): both FAIL
Gap = VIX squared / 12 less the S&P 500's real swings over 21 sessions; top or bottom fifth of the last 750 days. Trades 1993 to 23 Dec 2026, after costs. Net bp a trade (weekly t):
| Version | 1993-2004 / 2005-14 / 2015-26 | 2005-26 | over the market's average days, 2005-26 | 16 foreign indices |
|---|---|---|---|---|
| Fear dear: buy | +119 / +32 / +87 | +66 (1.5) | -32 (-0.8) | +53 (1.5) |
| Fear cheap: short | -217 / -20 / -79 | -49 (-1.0) | +45 (0.9) | -106 (-3.0) |
Luck for the family 0.6%. Buying when fear is dear made money in every period, but less than an ordinary 20 sessions since 2005, with a worst trade of -34%. Gold with its own gauge: +24 (0.4) and -75 (-1.6), for information.

## E237 Jumps in public attention, gold and Bitcoin (27 Dec 2026; four versions locked first): all FAIL
Wikipedia page views; hot = above the 95th percentile of the last year. Traded at the next close with or against the last 5 closes' move, held 5 closes, Jul 2016 to 24 Dec 2026 (the plan says Sep; the data allowed Jul), after costs. Net bp a trade (weekly t):
| Version | to 2019 / 2020-22 / 2023-26 | all | over the market's average days | second set (silver, ether) |
|---|---|---|---|---|
| Gold chased | -47 / -58 / +33 | -14 (-0.6) | -13 (-0.5) | +13 (0.2) |
| Gold faded | +24 / +35 / -56 | -9 (-0.3) | -10 (-0.4) | -46 (-0.7) |
| Bitcoin chased | +206 / +268 / +107 | +182 (1.9) | +161 (1.8) | +112 (0.8) |
| Bitcoin faded | -241 / -303 / -142 | -217 (-2.3) | -196 (-2.1) | -147 (-1.0) |
Luck for the family 0.1%. Bitcoin chased is a near miss, which is a fail: 93 trades, t 1.2 in 2023-26, weak in ether. Its gain is all from buying after a rise (+350, t 2.7); shorting after a fall lost. Seen afterwards, and close to the Bitcoin trend rule already on paper (E200).
The SEC insider-trading files could not be tested: www.sec.gov refuses automated downloads from here.

## E238 The first record high in months (27 Dec 2026; two versions locked first): both FAIL
First record close after at least 60 sessions without one, held 20 sessions, NAS100 (18), US30 (19), gold (5), Bitcoin (5), 1993 to 24 Dec 2026, after costs. Net bp a trade (weekly t):
| Version | to 2004 / 2005-14 / 2015-26 | 2005-26 | over the market's average days, 2005-26 | 16 foreign indices (all; 2015-26) |
|---|---|---|---|---|
| Buy | +137 / +145 / +248 | +233 (2.5) | +97 (1.1) | +49 (1.4); -28 (-0.7) |
| Short | -194 / -204 / -310 | -295 (-3.2) | -158 (-1.9) | -113 (-3.2); -36 (-0.9) |
Luck for the family 0.1%. Buying is a near miss, which is a fail: most of the gain is the market's own rise, five Bitcoin trades (+795 on average) carry much of the rest, and foreign indices do not repeat it.

## E239 Broad or narrow market, NAS100 and US30, 10 sessions (27 Dec 2026; four versions locked first): all FAIL
Gap = 20-session change of the equal-weight S&P fund less SPY; top (broad) or bottom (narrow) tenth of the last 250 days. Trades Jun 2004 to 23 Dec 2026, after costs. Net bp a trade (weekly t):
| Version | 2004-11 / 2012-18 / 2019-26 | all | over the market's average days | small caps as the gap, 1993-2026 |
|---|---|---|---|---|
| Broad, buy | -42 / +53 / +12 | +6 (0.2) | -42 (-1.5) | +36 (1.5) |
| Broad, short | +10 / -85 / -43 | -38 (-1.3) | +11 (0.4) | -68 (-2.8) |
| Narrow, buy | -20 / -16 / +55 | +8 (0.2) | -40 (-1.1) | +16 (0.4) |
| Narrow, short | -11 / -16 / -87 | -40 (-1.1) | +8 (0.2) | -47 (-1.4) |
Luck for the family 1.0%. "Only a few giants are rising" is not a reason to sell, and a broad rise is not a reason to buy.

## E240 Copper against gold as a growth gauge, 10 sessions (27 Dec 2026; four versions locked first): all FAIL
20-session change of copper less gold futures, top or bottom tenth of the last 250 days, traded both ways, to 23 Dec 2026, after costs. Net bp a trade (weekly t):
| Version | to 2011 / 2012-18 / 2019-26 | all | over the market's average days | second set (16 indices; silver) |
|---|---|---|---|---|
| US30 with it | +34 / -13 / -54 | -9 (-0.4) | -11 (-0.6) | -22 (-1.1) |
| US30 against it | -65 / -19 / +23 | -23 (-1.2) | -21 (-1.1) | -16 (-0.8) |
| Gold short when copper leads, long when it lags | -44 / -44 / +13 | -22 (-0.9) | -22 (-0.9) | -15 (-0.4) |
| Gold the opposite | +8 / +7 / -49 | -14 (-0.6) | -14 (-0.6) | -31 (-0.7) |
Luck for the family 0.0%. The gauge may describe growth; it does not say where US30 or gold goes next.

## E241 Bitcoin when miners come back, "hash ribbons" (27 Dec 2026; two versions locked first): both FAIL
30-day average hash rate back above its 60-day average after at least 10 days below; bought a day later. 24 signals 2012 to Aug 2026, after costs. Net % a trade (weekly t):
| Version | 2012-16 / 2017-21 / 2022-26 | all | over Bitcoin's average days | Litecoin, own hash rate |
|---|---|---|---|---|
| Hold 20 days | +5.7 / +4.2 / -2.1 | +1.9 (0.6) | -2.4 (-0.8) | +8.0 (1.1) |
| Hold 60 days | +127 / +20 / -8.3 | +38 (1.2) | +24 (0.8) | +18 (1.2) |
Luck for the family 0.3%. The fame rests on Bitcoin's huge early years: since 2022 the 60-day version won 1 of 7. Do not use it.

## E242 High volume, market by market (27 Dec 2026; seven tests and the marks locked first): no pass
Volume at 2, 3 or 5 times the usual for that hour, split by whether the bar rose, fell or stalled, next 1 to 24 bars, 5-minute to daily charts, 83 price series from sources other than Binance. Later years held back. Entry at the next bar's open, after costs.
- 6,154 direction cells: 50 survived the correction for many tries, 22 kept their side later with t 2, **none made money after costs at t 2**.
- What it does say: the next move is bigger (about 15 to 50% over the next four hours, on every market), at the same bar size and hour. Not which way.
- Selling that stops pushing price down, buyers absorbing selling, volume building bar by bar, weekly open interest on heavy weeks: nothing.
- Closest: coins turning back up in the 24 hours after a heavy falling hour. Under the mark. Scored once more on 28 Mar 2027, on new hours only.
Don't test volume as a direction signal again without a new reason. Per-market figures are kept outside this repository because a price source's terms bar publishing them.

## E243 A sudden move in the US 10-year yield, 10 sessions (27 Dec 2026; four versions locked first): all FAIL
10-session change in the top or bottom tenth of the last 250 days, traded both ways, Nov 2004 to 23 Dec 2026, after costs. Net bp a trade (weekly t):
| Version | 2004-11 / 2012-18 / 2019-26 | all | over the market's average days | second set (16 indices; silver) |
|---|---|---|---|---|
| NAS100 with the yield | -20 / -68 / -18 | -34 (-1.4) | -37 (-1.5) | -49 (-2.4) |
| NAS100 against it | -12 / +37 / -14 | +2 (0.1) | +5 (0.2) | +11 (0.5) |
| Gold with it | +1 / -49 / -74 | -42 (-1.9) | -43 (-1.9) | +0 (0.0) |
| Gold against it | -36 / +14 / +39 | +6 (0.3) | +7 (0.3) | -46 (-1.2) |
Luck for the family 0.0%. Logged first as E242, a number another chat had just used (md5 cecdce49); the plan is unchanged.

## E244 Bitcoin against what its holders paid, MVRV (27 Dec 2026; four versions locked first): all FAIL
Cheap = MVRV below 1, bought. Dear = top tenth of the last 1000 days, sold short. 2012 to 26 Dec 2026, a day late, after costs. Net % a trade (weekly t):
| Version | trades, spells | all | mean of spells (t) | over Bitcoin's average days | ether and Litecoin |
|---|---|---|---|---|---|
| Cheap, 20 days | 42, 6 | +3.6 (1.8) | +8.5 (2.7), 6 of 6 up | -1.9 (-0.9) | +1.1 (0.8) |
| Cheap, 60 days | 17, 5 | +12.7 (1.6) | +18.8 (1.8), 4 of 5 up | -4.7 (-0.6) | +6.2 (1.3) |
| Dear, 20 days, short | 44, 5 | -14.8 (-2.4) | -17.7 (-1.0) | -9.8 (-1.6) | -15.4 (-2.3) |
| Dear, 60 days, short | 18, 5 | -42.8 (-3.1) | -46.7 (-1.5) | -27.8 (-2.1) | -37.4 (-2.4) |
Luck for the family 3.0%. MVRV was 0.997 on 26 Dec 2026, so Bitcoin is "cheap" now. Past spells made money, but no more than holding on ordinary days did, with single trades down 27%. Never short Bitcoin because it looks dear.

## Textbook technical analysis on the owner's six markets (27 Dec 2026; plan and marks locked first): one of 52 rules, and the trend did it
Gold, BTC, EURUSD, GBPUSD, US500, US30, 2005 to Dec 2026, 1 hour, 4 hours and days, next-open entry, after costs, in units of the risk. 52 rules, 148 results.
- **Corrections** (what we had been calling a bounce or a pullback): over 46,163 pushes, the odds that the push resumes are just the share of the push still left. Fibonacci levels do no better than the levels between them (-0.3 points, t -2.2). Speed, size, time, divergence, the 200 average: nothing after costs.
- **1 hour: 0 of 52 rules ahead in both periods.** Closed. Fading the first touch of a round number loses (-0.09, t -7.8).
- **The one pass, day chart:** stochastic(14,3) back over 20 above the 200-day average. Buys only: 415, +0.19, t 2.6. It isn't trend riding under another name (6 buys in 100 come while a 20-day-high ride is open, monthly results 0.13 together). It is the up side of the average under another name: any day there makes +0.10, and once holding the up side is taken out nothing is left (t -0.5).
- Forward test on paper, locked 27 Dec 2026 (md5 98e97d1d): signals 28 Dec 2026 to 16 Nov 2029, one score on 7 Jan 2030, against any other up-side day. About 100 buys, so a miss will mean "no big edge seen". Not in the live bot.
Use the old name when an idea has one: correction, Donchian breakout (trend riding), capitulation (crash buy), first pullback (first dip), Connors pullback (three-day dip), squeeze (quiet spell), fair value gap, seasonality.

## E245 Dow theory, 20 sessions (27 Dec 2026; three versions locked first): all FAIL
US30 at its highest close of 60 sessions, with (confirmed) or without (alone) the Dow Transports at theirs within 5 sessions. 1992 to 23 Dec 2026, after costs. Net bp a trade (weekly t):
| Version | to 2004 / 2005-14 / 2015-26 | 2005-26 | over US30's average days, 2005-26 | 16 foreign indices |
|---|---|---|---|---|
| Confirmed, buy | +62 / -47 / +6 | -23 (-0.7) | -89 (-2.8) | +12 (0.4) |
| Alone, short | -26 / -78 / -21 | -46 (-1.5) | +23 (0.7) | -58 (-1.8) |
| Alone, buy | -32 / +20 / -38 | -12 (-0.4) | -81 (-2.6) | -6 (-0.2) |
Luck for the family 0.3%. The transports add nothing, and buying US30 at a three-month high has been worse than an ordinary day since 2005.

## E246 Gold out of line with inflation-linked bonds, 10 sessions (27 Dec 2026; two versions locked first): both FAIL
GLD's 20-session change left over after its usual link with TIP, top or bottom tenth of the last 250 days, Dec 2006 to 24 Dec 2026, after costs. Net bp a trade (weekly t):
| Version | to 2011 / 2012-18 / 2019-26 | all | over gold's average days | silver, own fit |
|---|---|---|---|---|
| Fade it | -29 / +1 / +1 | -6 (-0.3) | -6 (-0.3) | -62 (-1.1) |
| Follow it | -7 / -37 / -37 | -30 (-1.3) | -30 (-1.3) | +16 (0.3) |
Luck for the family 0.0%. Gold being out of line with real rates does not say which way it goes next.

## E247 The price of crash insurance (SKEW), NAS100 and US30, 20 sessions (27 Dec 2026; four versions locked first): all FAIL
^SKEW in the top or bottom tenth of its last 250 days, traded at the next close, 1992 to 24 Dec 2026, after costs. Net bp a trade (weekly t):
| Version | to 2004 / 2005-14 / 2015-26 | 2005-26 | over the market's average days, 2005-26 | 16 foreign indices |
|---|---|---|---|---|
| Dear, buy | +60 / +8 / +5 | +7 (0.2) | -89 (-2.2) | +21 (0.6) |
| Dear, short | -117 / -66 / -63 | -65 (-1.6) | +31 (0.8) | -85 (-2.5) |
| Cheap, buy | +116 / -1 / +91 | +45 (0.9) | -49 (-0.9) | +56 (1.5) |
| Cheap, short | -173 / -57 / -148 | -103 (-2.0) | -9 (-0.2) | -120 (-3.2) |
Luck for the family 1.9%. "Big players are buying crash protection" has not been a reason to sell: shorting on it lost in every period.

## E248 Oil shocks, US30 and gold, 20 sessions (27 Dec 2026; four versions locked first): all FAIL
Crude's 20-session change in the top or bottom tenth of the last 250 days, traded both ways, to 24 Dec 2026, after costs. Net bp a trade (weekly t):
| Version | to 2011 / 2012-18 / 2019-26 | all | over the market's average days | second set (16 indices; silver) |
|---|---|---|---|---|
| US30 against oil (the published rule) | -63 / -112 / -43 | -69 (-2.0) | -67 (-2.0) | -47 (-1.4) |
| US30 with oil | +5 / +54 / -15 | +11 (0.3) | +10 (0.3) | -17 (-0.5) |
| Gold with oil | -139 / -61 / -16 | -72 (-1.9) | -73 (-1.9) | -130 (-1.9) |
| Gold against oil | +77 / -1 / -45 | +10 (0.3) | +11 (0.3) | +58 (0.8) |
Luck for the family 0.0%. The published effect is gone since 2002: selling US30 after an oil jump lost 1.1% a trade.

## E249 Do gold miners lead gold? 10 sessions (27 Dec 2026; two versions locked first): both FAIL
GDX's 10-session change left over after its usual link with GLD, top or bottom tenth of the last 250 days, Jun 2008 to 24 Dec 2026, after costs. Net bp a trade (weekly t):
| Version | to 2011 / 2012-18 / 2019-26 | all | over gold's average days | silver with silver miners |
|---|---|---|---|---|
| Gold with the miners | +44 / +54 / +30 | +41 (1.7) | +35 (1.4) | -18 (-0.4) |
| Gold against the miners | -80 / -90 / -65 | -77 (-3.1) | -71 (-2.8) | -28 (-0.6) |
Luck for the family 0.0%. Positive in every period but far below the bar (t 3), and silver does not repeat it: not a trade. Do not trade gold against its miners.

## E250 Bitcoin around the monthly CME futures expiry (28 Dec 2026; four versions locked first): all FAIL
The 72 hours before and after 16:00 London on the last Friday (109 expiries, Dec 2017 to 24 Dec 2026), Bitstamp hourly, after costs. Net bp a trade (weekly t):
| Version | to 2020 / 2021-23 / 2024-26 | all | over Bitcoin's average 72 hours | ether from Feb 2021 |
|---|---|---|---|---|
| Before, buy | -175 / +102 / -75 | -50 (-1.0) | -84 (-1.7) | -31 (-0.5) |
| Before, short | +146 / -131 / +46 | +21 (0.4) | +55 (1.1) | +2 (0.0) |
| After, buy | +60 / +56 / -28 | +30 (0.6) | -4 (-0.1) | +68 (1.1) |
| After, short | -89 / -86 / -1 | -59 (-1.3) | -25 (-0.5) | -97 (-1.5) |
Luck for the family 0.0%. The "pushed down into expiry" pattern reversed in 2021-23, and the days after are ordinary Bitcoin days.

## E251 Money hiding in safe shares, NAS100 and US30, 20 sessions (28 Dec 2026; four versions locked first): all FAIL
Utilities (XLU) against SPY over 20 sessions, top (hiding) or bottom (bold) tenth of the last 250 days, Jan 2000 to Dec 2026, after costs. Net bp a trade (weekly t):
| Version | to 2004 / 2005-14 / 2015-26 | 2005-26 | over the market's average days, 2005-26 | 16 foreign indices |
|---|---|---|---|---|
| Hiding, short | -19 / -121 / -33 | -73 (-1.1) | +22 (0.3) | -56 (-1.0) |
| Hiding, buy | -38 / +63 / -25 | +15 (0.2) | -80 (-1.2) | -8 (-0.2) |
| Bold, buy | +43 / -47 / +148 | +60 (1.0) | -36 (-0.6) | +39 (0.8) |
| Bold, short | -99 / -11 / -206 | -117 (-2.0) | -22 (-0.4) | -103 (-2.1) |
Luck for the family 1.0%.

## E252 The winter half-year, NAS100 and US30 (28 Dec 2026; two versions locked first): both FAIL
Last October close to last April close (buy) and the summer half (short), finished halves, after costs. Net % a half (weekly t):
| Version | to 2004 / 2005-14 / 2015-26 | 2005-26 | over the market's average days, 2005-26 | 16 foreign indices |
|---|---|---|---|---|
| Winter, buy | +8.0 / +3.4 / +3.2 | +3.3 (1.6) | -2.5 (-1.2) | +7.2 (4.1) |
| Summer, short | -2.8 / -3.4 / -7.6 | -5.7 (-2.6) | +0.4 (0.2) | -2.6 (-1.3) |
Luck for the family 0.2%. Abroad winter really was the better half, but on our two markets it has earned less than ordinary days since 2005. "Sell in May" lost money.

## Slow and awkward flows in currencies and Bitcoin (28 Dec 2026; four plans locked first, 9 versions and 6 looks): all FAIL
- **Trend in currencies their central bank holds back** (SGD, INR, TWD, KRW, THB, CNY, MYR; 60-day sign, a day late, after costs): 2015-26 +1.2% a year, t 0.7. Before costs to 2014 t 4 to 5 at 5, 20 and 60 days, so it was real; since 2015 the costs take it. Free currencies: below zero.
- **Holding high-interest currencies**, as two real funds ran it: DBV 2006-22 +0.3% a year (t 0.1), CEW 2009-26 +0.6% (t 0.4), before taking off cash. Closed.
- **Korea's Bitcoin price gap** (won price against dollar price, own 90-day average, next 7 days, 2020-26): low gap bought t 0.5 and under Bitcoin's own average week, high gap shorted t -1.5. No link with the next week. Closed.
- **The yuan alone** stood out in the first test, so it was checked at tradable USD/CNH prices: 2015-26 t 2.2, but 2020-26 t 0.8, before interest. Six more held-back currencies never looked at (PHP, IDR, VND, PEN, ILS, RON): t -1.6, one of six above zero. Luck of the pick.

## Offering the price on a prediction market, and token releases (28 Dec 2026; plans locked first, 12 versions): all FAIL
- **Offering the price on Polymarket** (order books and trades of 3,100 markets, 10 samples; choosing Jun to Aug, judging Sep to Dec): a small resting offer one cent better than the best price lost 3.3 cents a dollar on the judging samples (t -7.3, all four kinds of market below zero, rebate counted). All makers together: -3.0 cents, then -5.6. Quiet hours only: t 0.5. Closed.
- **Answers that must add to one:** buying every "No" paid in July in New York weather, never in 22 market-days of December. Closed.
- **Near-certain answers (0.98 or more, held to the end):** 71 of 71 won, but only 17 events; larger outside records show the rare loss eats the gain. Not proven, not on paper.
- **Coins about to release locked tokens** (monthly lists, Feb to Jul 2026, short the biggest fifth, buy the rest): -3.0% a month, 2 of 5 months above zero, after taking out one coin whose listed price is wrong. No big edge seen.
- Data: Marketlens samples (CC BY 4.0), OrcaLayer Research (CC BY 4.0), hrishi-tailor/prediction-market-calibration and CH4RL3I/honest-odds (MIT), Cryip token release lists (CC0).

## The hourly scouts live, forward verdict (28 Dec 2026): information only, no trade
First written score of UpScout and DownScout: 5,688 calls that have ended, 30 coins, 7 Nov to 28 Dec 2026, but only 51 separate days. A flat 20 bp a round trip.
| Scout | AUC (95% range by day) | flags, days | hit when flagged, usual rate | net per flag | net per flag day (t) |
|---|---|---|---|---|---|
| UpScout | 0.605 (0.49 to 0.72) | 53, 13 | 15.1%, 6.8% | -14 bp | +91 bp (1.3) |
| DownScout | 0.648 (0.56 to 0.72) | 92, 9 | 7.6%, 14.0% | -145 bp | +22 bp (0.2) |
- DownScout ranks coins better than chance, but its flags come true less often than an ordinary call and lose money. Never short on them.
- UpScout's flags hit twice the usual rate, on 13 days, which proves nothing yet. It says 13% on average and 7% came, so its percentages are too high.
- The board counts its costs differently (+3 and -148 bp a trade); the verdict is the same. `edges/lead/scout_verdict.py`. Next look at 40 flag days.

## E253 UpScout after Bitcoin's own 5% day (28 Dec 2026): plan locked, no result
Only entries from 29 Dec 2026 count. One score at 20 separate entry days or on 31 Dec 2027. md5 6f22fa18.

## E254 Oil and gas, the day after a big surprise in the US stock report (28 Dec 2026; two versions locked first): both FAIL
Surprise = actual less forecast, bigger than two thirds of the last 52. USO and UNG, in at the report day's close, out at the next close, Jan 2008 to Apr 2025 (the forecast data ends there), 302 oil and 274 gas trades. Assumed costs 6 and 25 bp. Net bp a trade (weekly t):
| Version | to 2019 | 2020 to Apr 2025 | all | oil / gas | before costs | front futures, no roll days | beats random days |
|---|---|---|---|---|---|---|---|
| Follow it | -11 (-1.1) | +8 (0.3) | -5 (-0.5) | -1 / -9 | +11 | -22 (-1.6) | 84% |
| Fade it | -21 (-2.1) | -41 (-1.5) | -27 (-2.5) | -13 / -43 | -11 | -9 (-0.7) | 17% |
The surprise is real news: on the report day itself oil moved 0.55% (t 4.2) and gas 1.46% (t 7.4) its way. By that day's close it is in the price. In at the next open is no better (-6 and -24 bp).
About 32 bp a trade was the smallest edge this many trades could show at t 3, so a small one can't be ruled out; it would not pay for gas. The two price sources disagree on the sign before costs, which also says there is nothing there.
Forecasts come from a third-party copy of the Forex Factory calendar; EIA's own site refuses downloads from here.
The run that made E253, E254 and the scout verdict could not push; all three were saved from its log at 13:30 UTC the same day. Plan fingerprints match and the scout score was repeated exactly. E254 was not run a second time: its numbers are as that run printed them.

## Answers to the weekly review 2026-W53 (28 Dec 2026)
- **S1 with (+0.18R) and S4 with (+0.16R) this week:** no re-test. Over all live signals they stand at -0.04R (235 moments) and -0.01R (136). S2 with and S4 against, last week's good ones, gave -0.03R and -0.28R this week: weekly winners do not last.
- **Bitcoin liquidation bursts (+38 bp the hour after, 45 bursts):** the week before it was -1 bp on 52. The recorder now holds six weeks, so one locked test is queued in IDEAS.md.
- **Candle memory over 54% on 500+ calls:** silver only (54.1% of 1,792). Gold 53.5, Bitcoin 52.4, NAS100 51.8, US30 47.8. Queued for silver alone.

## E255 Oil in the hours after a big US stock-report surprise (29 Dec 2026; one version locked first): FAIL
Follow the surprise from 5 minutes after the report (10:35 New York on Wednesdays, 11:05 on other days) to the 14:30 settlement. HistData minutes: WTI from Nov 2010 to Nov 2023, Brent after that to Apr 2025. 250 trades. Costs 5 cents (the median spread measured in 23 sample months of ticks) plus 2 bp. Net bp a trade (weekly t):
| to 2019 | 2020 to Apr 2025 | all | before costs | Brent alone, all days | beats random days | opposite side, not judged |
|---|---|---|---|---|---|---|
| -27 (-2.3) | -22 (-1.2) | -25 (-2.5) | -16 | -26 (-2.7) | 3.5% | +6 (0.6) |
The move is real and over in minutes: from the minute before the report to 5 minutes after it oil goes 30 bp with the surprise (t 8.4). After that it gives back about half by the settlement, before costs.
Taking the other side earns 16 bp before costs and 6 after (t 0.6): not a trade, and seen only after the fact. About 30 bp was the smallest edge this many trades could show at t 3.
With E254 this closes stock-report surprises in oil: too fast to follow, too small to fade. Checked before the plan: the loudest minute on report days is usually 10:30 on Wednesdays and 11:00 on other days, so the clock and report times hold.
Prices end in Apr 2025 because the free forecast data does. HistData's yearly WTI files for 2024 and 2025 did not download from here.

## One share before a share merge that rounds up (reverse split arbitrage, 29 Dec 2026; plan locked first, 1 version): FAIL
20 merges that one large broker's public tracker shows as rounded up, 29 Oct to 10 Dec 2026. Buy one old share at the last close, sell the one new share on day 10, 5% worse on both: +1.25 dollars a share, 20 of 20 above zero, halves 1.59 and 0.90 (mark was 1 dollar in each). About 25 dollars in six weeks, one share a holder at most. Of 268 merges on that tracker only 34 were rounded up. Not usable without a broker that passes it on. Closed.

## E256 Gold's break after a flat day on a second source (30 Dec 2026): FAIL
Plan locked first (md5 b188bfec). The rule exactly as in gold_core.ts at 085fa8b. Two separate codes agree on every trade. bp of price after costs.
| Source | Trades | Per trade | t | Won |
|---|---|---|---|---|
| PAXG token, Oct 2020 to Dec 2026 (judged) | 554 | -3.7 | -1.03 | 41% |
| of which 2020-23 | 313 | -14.4 | -3.54 | 35% |
| of which 2024-26 | 241 | +10.1 | 1.59 | 49% |
| XAUUSDT perpetual, Jan to Dec 2026 (shown) | 65 | +29.7 | 1.91 | 60% |
| GC futures hourly, Jan 2025 to Dec 2026 (shown) | 157 | +6.2 | 0.72 | 48% |
Passed one of four marks: better than 99.9% of random break days on PAXG, so the flat day does carry something against other days. Failed: total, 2020-23, and 4 bp cost.
Every flat/stop pair in the grid lost on PAXG (-1.0 to -6.4), so no other setting rescues it. One bar late: +1.9 on PAXG, +25.2 on the perpetual, +5.3 on GC.
Possible reason, not proven: thin token trading in 2020-23 makes false touches; all breaks lost there too. Dates overlap the first study, so this checks the source, not new time.
Without its best 5% of trades GC goes to -7.0. At this spread of results an edge of 10 bp needs roughly 390 trades, about five years, to reach t 2.
Side replay of Astra's morning rule (results/E256_astra_morning_rule_replay.json): original loses, confirmed +6.5 bp, t 0.82, 90 trades on PAXG from 30 Dec 2024. Not proven.
Code: lead/e256/ (fetch.py, then run.ts and judge.py; price files and gold_core.ts are not copied in).

## E258 The 2025 forex champion's gold pullback, from his own webinar (30 Dec 2026): FAIL as coded
Plan md5 236438b4. Buy 50% and 61.8% back in an uptrend with 5-minute RSI oversold, stop 78.6%, target the high; mirrored for sells.
PAXG, June 2021 to Dec 2026: 127 pushes, -0.05 R each (t -0.38), 31% won against the 78% reported for him in 2025. 2021-23 -0.16 R, 2024-26 +0.03 R. Better than only 6% of random entries of the same shape. XAUUSDT 2026: 23 pushes, -0.10 R. Buys alone +0.09 R, t 0.47.
Limit: the code misses some winners he shows (28 August and 30 September 2025), so this fails the mechanical version, not his judgement. Not tuned to match.

## E259 Gold only while above its price of 24 months ago (30 Dec 2026): FAIL
Plan md5 b991c015. Years after the published study, 2016 to Nov 2026: rule 8.4% a year, ratio 0.74, worst fall 24%; holding 12.3%, 0.99, 24%. Better than 18% of shifted patterns. 7 switches.
In the study's own years (1990-2015) it did help: 5.9% against 3.8%, worst fall 24% against 39%. 12 to 36 months all trail holding since 2016. World Bank monthly averages, CC BY 4.0.

## Other people's tests of published gold rules, read 30 Dec 2026 (not rerun here)
AlphaMinted: 1 of 124 passed, its rules withheld. FX Absolute: 20 setups popular on YouTube, all lost in 2021-24, none positive in both periods. RipBacktest: 12 opening-range versions over 22 years, none passed.

## E260 Astra's confirmed 10:00 gold rule on older days (30 Dec 2026): FAIL on proof, 3 of 4 marks met
Plan md5 73c5a088. PAXG 1 minute, Sep 2020 to 29 Dec 2024, parameters untouched: 110 trades, +6.7 bp each, t 1.03 (needed 2), 49% won. 2020-22 +6.2 (78), 2023-24 +8.1 (32), about +3.6 at 4 bp. The same entries without the confirmation: -4.2 (385); original 9:30: -4.5 (439).
After the result: all 200 trades Sep 2020 to Dec 2026 give +6.6 bp, t 1.31; without the best 10 trades -2.9. 2022 carries it: 28 trades at +38.4, so the other 82 older trades lose about 4 bp each. The confirmation beats 99.7% of random picks from the delayed trades. At this spread t 2 needs about 465 trades, 32 a year.
A lead to keep on paper, not an edge.

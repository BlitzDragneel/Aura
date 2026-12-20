# OMEGA Daily Edge Brief — paper-only (2026-12-20)

This additive research module leaves existing bot execution, approved.json, model weights and production services untouched. Claude's existing research branch remains the source of truth for the wider system. No keys, order clients, or leverage.

## What is new

- E167 preregistered daily order-flow probability study, 5 fixed USDT-M markets. Frozen model, chronological validation/final, Brier baseline and net cost stresses. **FAIL**: no promotion or tuning.
- E82 raw forward FastUp audit; at 20bp cost 59 scored calls averaged +203.52bp, but they formed only 10 unique forecast timestamps / 9 UTC days, largest day 27 flags. Close-to-close markout, not fills. Do not treat the 91.5% positive markout rate as independent or as a forecast of profitability.
- `daily_brief.py` reports current FastUp research watches and blocks simultaneous DOWN flags, unclosed or >45-minute-old bars and invalid/duplicate inputs. It always returns NO TRADE. A model score refers to a volatility-scaled price event, not a trade win probability. No stale entry prices.
- `test_daily.py` tests conflict, staleness, duplicates and deterministic finite predictions.

## Reproduce

Python 3.11+, numpy and pandas. From repository root:

```sh
python -m unittest discover -s edges/daily_edge -p 'test_daily.py' -v
python edges/daily_edge/audit_fast_scout.py /path/to/bot-state/fast_scouts/predictions.csv /tmp/audit.json
python edges/daily_edge/daily_brief.py /path/to/bot-state/fast_scouts/predictions.csv --now 2026-12-20T21:31:00Z --out /tmp/brief.json
python edges/daily_edge/daily_edge.py --data /path/to/candles --asof 2026-12-20T20:42:00Z --out /tmp/e167.json
```

Historical input is public Binance USDT-M daily kline endpoint (connector extraction, limit 1500, end time 2026-12-19 23:59:59.999 UTC). Headerless CSV per symbol: open timestamp ms, open, high, low, close, quote volume, taker-buy quote volume, close timestamp ms; numeric columns converted with Number(), then comma-joined. Exact source hashes in result. Re-fetching the historical data may differ if exchange revises a candle. E82 raw input is the bot-state branch's fast_scouts/predictions.csv snapshot, hash in result. Use the commit as of report time to reproduce; current rolling state will change.

## Next forward test (implemented, not yet activated)

Freeze E82 FastUp model/thresholds (record hashes per prediction). Lock new forecasts with UTC publication time, per-coin source, and feature availability; schedule at the 15m runner rather than retroactively issuing entries. New unconflicted flags only; record reference close, first eligible bar open strictly AFTER recorded publication, next 4h exit and observed fees, spread, slippage and funding (or explicit missing field). No actual orders. Maintain all rejected flags, conflicts and outages. Track fixed 20/40bp cost stress plus realized simulation; one position per symbol, equal portfolio slots, diversify simultaneous exposures; log every outcome, including abstentions. Judge prospectively only after 100 unique signal UTC days, >=200 eligible scored flags, positive net at both cost levels, day-block 95% lower bound >0, calibrated probabilities vs event-rate baseline, and stable subperiods. Do not optimize on this forward period. Existing historical E82 failed, so no promotion on the current audit.

Daily report: use latest timestamped bot-state snapshot, report only paper watches / open and closed simulated trades as historical observations; no new entry from older open position. Deliver NO TRADE if fresh unconflicted candidate not available. The prospective runner now records each fresh flag in prospective_fastup.json with issuance and lock time, model digest, per-symbol provider, conflict and overlap status. It marks the first 15m opening strictly after the lock and the close four hours later using contiguous same-source candles; the summary separates model cohorts and clusters by UTC day. Fees/funding/spread are not actually recorded, so results remain markouts at fixed 20/40bp costs. This branch does not deploy to Render or activate a GitHub Actions workflow; the current main workflow checks out Claude’s branch and will use this logic only after merge.

Additional tests: python -m unittest edges.scouts.test_forward -v (three tests passed).

### Daily report delivery via the existing runner

The fast-scout workflow now also writes `bot-state/fast_scouts/latest_brief.json`
on every successfully completed paper run, and creates
`bot-state/fast_scouts/daily_briefs/YYYY-MM-DD.json` once on the first run
at or after 09:00 America/Port_of_Spain. The dated file is immutable; later
runs refresh only the latest report. GitHub scheduling may be delayed or skipped,
so the first daily report may be late or absent; never fabricate one. This is
a GitHub report, not a ChatGPT push notification. No new workflow or paid service.

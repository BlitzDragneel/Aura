"""The alarm look: when something happens, look at what moved, run the paper bot's rules at once, and save what was seen.

  python -W ignore -m edges.bots.alarm --home DIR [--feed URL_OR_FILE] [--main-state URL_OR_FILE] [--bars DIR] [--cache DIR]
                                       [--fast] [--no-own]        (a server that raises its own alarms uses both)

Paper only: no keys, no orders. It reads the regular bot's book (state.json) and NEVER writes to it, so no rule's record,
UpScout's included, can change. The rules run as the regular cycle on a throw-away copy of that book.

Where alarms come from (both are read on every run; an alarm is looked at once):
  - the server's feed (names, times and sizes; the format is in the project's ALARM_TO_BOT.md);
  - this file's own check of the 30 coins' closed 5-minute candles, so nothing waits for the server:
      jolt     a 5-minute move of 10x its usual size for that clock time and 0.15 of a normal day's range, half of it
               still there one candle later (20x = very strong), then quiet for 2 hours unless a jolt twice as big comes;
      big_day  the coin has moved a whole normal day's range from the day's open (once a day each way).
No trade twice: a trade is rule + coin + candle. One the look sees first is saved with the price at that moment; when the
regular run reaches the same candle it becomes "same trade as the regular run" and is never counted again. It is still
followed, to measure whether being early was worth anything.
Files in DIR: book.json (what is done, what is still followed), looks/YYYY-MM.json, ALARMS.md (to read).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

from edges.bots.core import bar_time, dense, tf_delta

COINS = None                                    # filled from UpScout's list on first use
STRONG, VERY, DAY_SHARE = 10.0, 20.0, 0.15
QUIET = pd.Timedelta(hours=2)
M5 = pd.Timedelta(minutes=5)
SIZES = ("alarm", "strong", "very_strong")
CAUSES = ("scheduled", "everything", "yen", "forced_closes", "one_market", "feed_gap", "big_day", "slow")
AFTER = {"15m": 15, "1h": 60, "4h": 240, "24h": 1440}
GITHUB_STATE = "https://api.github.com/repos/BlitzDragneel/Aura/contents/home/state.json?ref=bot-state"   # the regular book, public
FAST_RULES = ("upscout_watch", "panic5m_watch", "panic15m_watch", "breadth15m_watch")    # rules on the 30 listed coins only
FEE = 0.10                                      # per cent, both sides
MAX_AGE = pd.Timedelta(hours=24)
NAMES = {"XAU", "XAG", "US500", "US30", "US100", "OIL", "EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "USDCHF"}


def iso(t):
    return pd.Timestamp(t).isoformat()


def coins():
    global COINS
    if COINS is None:
        from edges.bots.strategies.upscout_watch import UpScoutWatch
        COINS = list(UpScoutWatch.universe)
    return COINS


def short(sym):
    return re.sub(r"^1000", "", sym[:-4] if sym.endswith("USDT") else sym)


def to_sym(name):
    """Feed name -> the bot's symbol, or None when the bot has no candles for it (currencies, stock indices)."""
    for s in coins():
        if short(s) == name:
            return s
    if name in ("XAU", "XAG"):
        return name + "USDT"
    return None if name in NAMES else name + "USDT"


# ---------------------------------------------------------------- reading things
def read(src, limit=20_000_000):
    """Text of a local file or an https address (no redirects)."""
    if str(src).startswith("https://"):
        import httpx
        r = httpx.get(str(src), timeout=25, headers={"User-Agent": "omega-bots/1.0", "Accept": "application/vnd.github.raw"} if "api.github.com" in str(src)
                      else {"User-Agent": "omega-bots/1.0"})
        if r.status_code != 200:
            raise OSError(f"HTTP {r.status_code}")
        if len(r.content) > limit:
            raise OSError("answer too big")
        return r.text
    if "://" in str(src):
        raise OSError("only https addresses or files")
    return Path(src).read_text(encoding="utf-8")


def clean_event(x, now):
    """One feed row -> a checked event. Raises ValueError on anything unexpected: the feed is data, never trusted."""
    if not isinstance(x, dict):
        raise ValueError("not a row")
    eid, mk = str(x.get("id", "")), str(x.get("market", ""))
    if not re.fullmatch(r"[A-Za-z0-9_.:-]{3,48}", eid):
        raise ValueError("bad id")
    if not re.fullmatch(r"[A-Z0-9]{2,12}", mk):
        raise ValueError("bad market")
    mks = [m for m in (x.get("markets") or [mk]) if isinstance(m, str) and re.fullmatch(r"[A-Z0-9]{2,12}", m)][:60]
    t = pd.Timestamp(str(x.get("utc")))
    if t is pd.NaT:
        raise ValueError("bad time")
    t = t.tz_localize("UTC") if t.tzinfo is None else t.tz_convert("UTC")
    if t > now + pd.Timedelta(minutes=5):
        raise ValueError("time is in the future")
    if x.get("size") not in SIZES or x.get("cause") not in CAUSES:
        raise ValueError("unknown size or cause")
    tu = x.get("times_usual")
    ev = dict(id=eid, utc=iso(t), market=mk, markets=list(dict.fromkeys([mk] + mks)), cause=x["cause"], size=x["size"],
              times_usual=round(float(tu), 1) if isinstance(tu, (int, float)) and np.isfinite(tu) else None, source="server")
    if x.get("late") is True:
        ev["late"] = True                       # found afterwards from candles: logged, never traded
    if isinstance(x.get("look"), dict) and isinstance(x["look"].get("looked_at"), str) and len(json.dumps(x["look"], default=str)) < 30_000:
        ev["look"] = x["look"]                  # the server already ran this same look
    return ev


def feed_events(src, now):
    """(events, health line). A feed that is down or says a source is silent is reported, never read as a quiet market."""
    if not src:
        return [], dict(feed="not set up yet")
    try:
        d = json.loads(read(src, 1_000_000))
        rows = d["alarms"]
        said = pd.Timestamp(d["now"])
        said = said.tz_localize("UTC") if said.tzinfo is None else said
    except Exception as e:
        return [], dict(feed="NOT ANSWERING", why=f"{type(e).__name__}: {e}"[:160])
    out, bad = [], 0
    for x in rows[:400]:
        try:
            out.append(clean_event(x, now))
        except (ValueError, TypeError):
            bad += 1
    h = dict(feed="ok", silent=[str(s)[:20] for s in (d.get("silent") or [])][:20], bad_rows=bad)
    if d.get("feeds_ok") is False or h["silent"]:
        h["feed"] = "answers, but a price source is silent"
    if abs((now - said).total_seconds()) > 900:
        h["feed"] = "STALE"
    return out, h


def candles(market, cache, sym, n, now, tf="5m"):
    """The last n closed candles, dense, from the cache plus what is new. Never joins two exchanges in one history."""
    step, last = tf_delta(tf), bar_time(now, tf)
    f = Path(cache) / tf / f"{sym}.parquet" if cache else None
    d = None
    if f is not None and f.exists():
        try:
            d = pd.read_parquet(f)
        except Exception:
            d = None
    if d is not None and len(d) and d.index[-1] < last:
        k = int((last - d.index[-1]) / step) + 3
        new = market.history(sym, tf, k) if k < n else None
        if new is not None and new.attrs.get("source") == d.attrs.get("source") and len(new) and new.index[0] <= d.index[-1]:
            keep = dict(d.attrs)
            d = pd.concat([d, new])
            d = d[~d.index.duplicated(keep="last")].sort_index()
            d.attrs.update(keep)
        else:
            d = None
    if d is None or not len(d) or (d.index[0] > last - (n - 1) * step and not d.attrs.get("young")):
        d = market.history(sym, tf, n)
        d.attrs["young"] = len(d) < n
    d = d[d.index <= last]
    keep = dict(d.attrs)
    d = d.iloc[-(n + 50):]
    d.attrs.update(keep)
    if f is not None and len(d):
        f.parent.mkdir(parents=True, exist_ok=True)
        d.to_parquet(str(f) + ".tmp")
        os.replace(str(f) + ".tmp", f)
    out = dense(d, tf)
    out.attrs.update(keep)
    return out


# ---------------------------------------------------------------- the bot's own check of the candles
def jolts(d, since=None):
    """Confirmed jolts in one coin's 5-minute candles, known after `since`. Only past candles are used for 'usual'."""
    c = d.c.to_numpy(float)
    t = d.index
    mv = np.r_[np.nan, c[1:] / c[:-1] - 1]
    out, day = [], daily_range(d)
    slot = t.hour.to_numpy() * 12 + t.minute.to_numpy() // 5
    wk = t.dayofweek.to_numpy() >= 5
    for i in range(max(1, len(c) - 600), len(c) - 1):
        known = t[i + 1] + M5
        if (since is not None and known <= since) or not np.isfinite(mv[i]) or not np.isfinite(c[i + 1]):
            continue
        rng = day.get(t[i].floor("D"))
        if rng is None or not abs(mv[i]) >= DAY_SHARE * rng:
            continue
        lo = max(0, i - 20 * 288)
        gap = np.abs(slot[lo:i] - slot[i])
        near = (np.minimum(gap, 288 - gap) <= 6) & (wk[lo:i] == wk[i]) & (t[lo:i] < t[i] - pd.Timedelta(hours=2))
        past = np.abs(mv[lo:i][near])
        past = past[np.isfinite(past)]
        if len(past) < 13 * (2 if wk[i] else 5):                   # five weekdays (or two weekend days) of history
            continue
        usual = max(float(np.median(past)), 1e-5)
        k = abs(mv[i]) / usual
        if k >= STRONG and np.sign(mv[i]) * (c[i + 1] / c[i - 1] - 1) >= 0.5 * abs(mv[i]):
            out.append(dict(t=known, times=float(k), move=float(100 * mv[i])))
    return out


def daily_range(d):
    """{day: average high-to-low range of the 20 full days before it} as a fraction."""
    g = d.resample("1D").agg(dict(h="max", l="min", c="last", v="count"))
    r = ((g.h - g.l) / g.c).where(g.v >= 200).rolling(20, min_periods=5).mean().shift(1)
    return {k: float(v) for k, v in r.items() if np.isfinite(v)}


def big_day(d):
    """(+1/-1, share of a normal day) when the coin has moved a whole normal day's range from today's open, else None."""
    t0 = d.index[-1].floor("D")
    x = d[d.index >= t0]
    rng = daily_range(d).get(t0)
    if rng is None or not len(x) or not np.isfinite(x.o.iloc[0]) or not len(x.c.dropna()):
        return None
    m = float(x.c.dropna().iloc[-1] / x.o.iloc[0] - 1)
    return (int(np.sign(m)), abs(m) / rng, 100 * m) if abs(m) >= rng else None


def own_events(frames, book, now):
    """Alarms from the candles, grouped: coins that jolt within 10 minutes of each other are one alarm."""
    seen, last, hits = book.setdefault("scanned", {}), book.setdefault("last_jolt", {}), []
    for s, d in frames.items():
        since = max(pd.Timestamp(seen.get(s) or iso(now - pd.Timedelta(minutes=30))), now - MAX_AGE)
        seen[s] = iso(d.index[-1] + M5)                            # per coin: a coin that was late is checked next time
        for j in jolts(d, since):
            p = last.get(s)
            if p and j["t"] - pd.Timestamp(p["t"]) < QUIET and abs(j["move"]) < 2 * p["move"]:
                continue
            last[s] = dict(t=iso(j["t"]), move=abs(j["move"]))
            hits.append(dict(j, sym=s))
    hits.sort(key=lambda x: x["t"])
    out, grp = [], []
    for h in hits + [None]:
        if h is not None and (not grp or h["t"] - grp[0]["t"] <= pd.Timedelta(minutes=10)):
            grp.append(h)
            continue
        if grp:
            out.append(group(grp, len(frames)))
        grp = [h] if h is not None else []
    today, done = now.strftime("%Y-%m-%d"), book.setdefault("big_day", {})
    big = []
    for s, d in frames.items():
        b = big_day(d)
        if b and done.get(s) != f"{today}{b[0]:+d}":
            done[s] = f"{today}{b[0]:+d}"
            big.append((b[1], s, b))
    if big:
        big.sort(reverse=True)
        names = [short(s) for _, s, _ in big]
        mk = "BTC" if "BTC" in names else names[0]
        out.append(dict(id=f"{now:%Y%m%dT%H%MZ}-day-{mk}", utc=iso(now.floor("min")), market=mk, markets=names, cause="big_day",
                        size="strong", times_usual=None, source="candles",
                        moves={short(s): round(b[2], 2) for _, s, b in big}))
    return out


def group(g, n):
    names = list(dict.fromkeys(short(h["sym"]) for h in sorted(g, key=lambda x: -x["times"])))
    mk, t = ("BTC" if "BTC" in names else names[0]), max(h["t"] for h in g)
    k = max(h["times"] for h in g)
    return dict(id=f"{t:%Y%m%dT%H%MZ}-own-{mk}", utc=iso(t), market=mk, markets=names, source="candles",
                cause="everything" if len(names) >= max(3, n / 2) else "one_market",
                size="very_strong" if k >= VERY else "strong", times_usual=round(k, 1),
                moves={short(h["sym"]): round(h["move"], 2) for h in g})


# ---------------------------------------------------------------- the look
def pct(d, mins):
    """Per cent move over the last `mins` minutes of a 5-minute frame."""
    c = d.c
    k = mins // 5
    if len(c) <= k or not np.isfinite(c.iloc[-1]) or not np.isfinite(c.iloc[-1 - k]):
        return None
    return round(float(100 * (c.iloc[-1] / c.iloc[-1 - k] - 1)), 2)


def snapshot(d):
    q = d.qv.to_numpy(float)
    base = np.nanmedian(q[-2016:]) if len(q) > 300 else np.nan
    v = float(np.nanmean(q[-3:]) / base) if np.isfinite(base) and base > 0 and np.isfinite(q[-3:]).any() else None
    return dict(m5=pct(d, 5), m15=pct(d, 15), h1=pct(d, 60), h4=pct(d, 240), h24=pct(d, 1440),
                volume_times_usual=None if v is None else round(v, 1))


def upscout_scores(runner):
    """UpScout's chance for each coin on the last closed hour (nothing is placed). {} when candles are missing."""
    st = runner.strats.get("upscout_watch")
    fr = runner.frames.get("1h", {})
    btc = fr.get("BTCUSDT")
    out = {}
    if st is None or btc is None:
        return out, None
    for s in st.universe:
        d = fr.get(s)
        if d is None or len(d) < 400 or d.index[-1] != btc.index[-1] or not np.isfinite(d.c.values[-1]):
            continue
        _, p = st._probs(dense(d, "1h"), dense(btc, "1h"), [len(d) - 1])
        out[short(s)] = round(float(p[0]), 3)
    return out, st.threshold


def run_rules(main_state, bars, market, now_fn, config=None, fast=False):
    """The regular cycle on a throw-away copy of the regular book. Returns (new entries, runner, problems)."""
    from edges.bots import config as C
    from edges.bots.live import Runner
    tmp = Path(tempfile.mkdtemp(prefix="alarm_look_"))
    old = {k: os.environ.get(k) for k in ("OMEGA_BOTS_HOME", "OMEGA_BOTS_QUIET")}
    try:
        (tmp / "state.json").write_text(json.dumps(main_state), encoding="utf-8")
        if config and Path(config).is_file():
            shutil.copy(config, tmp / "config.json")               # the regular bot's own settings
        if fast:
            c = load_json(tmp / "config.json", {})
            c["strategies"] = [x for x in (c.get("strategies") or FAST_RULES) if x in FAST_RULES]
            save_json(tmp / "config.json", c)
        os.environ["OMEGA_BOTS_HOME"], os.environ["OMEGA_BOTS_QUIET"] = str(tmp), "1"
        if bars and Path(bars).is_dir():
            os.symlink(Path(bars).resolve(), tmp / "bars")
        r = Runner(mode="paper", market=market, now_fn=now_fn)
        res = r.cycle(full=True)
        r.refresh(r.needs(now_fn()), now_fn())                     # also when no candle was due: the scores need them
        bad = [x for x in C.tail(400) if x.get("event") in ("data_error", "strategy_error", "rule_error", "order_error")]
        return res.get("placed") or [], r, dict(killed=bool(res.get("killed")), candle_errors=len(bad))
    finally:
        for k, v in old.items():
            os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)
        if (tmp / "bars").is_symlink():
            (tmp / "bars").unlink()
        shutil.rmtree(tmp, ignore_errors=True)


def early_trade(o, price, now, hold_step):
    sb = pd.Timestamp(o["signal_bar"])
    due = sb + (o["hold_bars"] + 1) * hold_step                    # a limit order's clock starts when it fills
    if o["kind"] == "limit":
        due = pd.Timestamp(o["expires_at"]) + o["hold_bars"] * hold_step
    return dict(key=f"{o['strategy']}|{o['sym']}|{o['signal_bar']}", rule=o["strategy"], sym=o["sym"], side=o["side"],
                kind=o["kind"], limit=o.get("price"), signal_bar=o["signal_bar"], tf=o.get("tf", "1h"), seen_at=iso(now),
                price_then=price, exit_due=iso(due), hold_bars=o["hold_bars"], good_until=o.get("expires_at"), regular="not there yet", counted=False,
                result_pct=None)


def look(ev, now, frames, placed, scores, threshold, problems, price_of):
    """What was seen and done for one alarm."""
    known = pd.Timestamp(ev["utc"])
    seen = {}
    for m in list(dict.fromkeys(ev["markets"][:12] + ["BTC", "ETH"])):
        d = frames.get(to_sym(m) or "")
        seen[m] = snapshot(d) if d is not None and len(d) > 300 else "no candles here for this market"
    trades = [early_trade(o, price_of(o["sym"]), now, tf_delta(o.get("tf", "1h"))) for o in placed]
    top = sorted(scores.items(), key=lambda x: -x[1])[:5]
    did = "looked, no rule fired" if not trades else \
        "; ".join(f"{r} fired on {', '.join(short(t['sym']) for t in trades if t['rule'] == r)}" for r in dict.fromkeys(t["rule"] for t in trades))
    if problems.get("killed"):
        did = "looked, but the bot is switched off (kill switch)"
    if problems.get("failed"):
        did = f"could not run the rules: {problems['failed']}"
    return dict(looked_at=iso(now), minutes_after_alarm=round((now - known).total_seconds() / 60, 1), saw=seen,
                upscout=dict(needs=None if threshold is None else round(threshold, 3), best=dict(top),
                             firing=[k for k, v in scores.items() if threshold is not None and v >= threshold]),
                did=did, trades=trades, candle_errors=problems.get("candle_errors", 0),
                start={m: float(frames[to_sym(m)].c.dropna().iloc[-1]) for m in seen if isinstance(seen[m], dict)}, after={})


# ---------------------------------------------------------------- following up
def match_regular(tr, main):
    """What the regular run did with the same rule, coin and candle. None = it hasn't reached that candle yet."""
    if tr["key"] not in set(main.get("seen") or []):
        return None
    step, sb = tf_delta(tr["tf"]), pd.Timestamp(tr["signal_bar"])
    end = pd.Timestamp(tr["good_until"]) if tr.get("good_until") else sb + step
    for o in (main.get("orders") or {}).values():
        if o["strategy"] == tr["rule"] and o["sym"] == tr["sym"] and pd.Timestamp(o["signal_bar"]) == sb:
            return dict(what="waiting for its price")
    for p in list((main.get("positions") or {}).values()) + list(main.get("closed") or [])[-3000:]:
        if p["strategy"] != tr["rule"] or p["sym"] != tr["sym"] or not p.get("entry_bar"):
            continue
        eb = pd.Timestamp(p["entry_bar"])
        if eb == sb or (tr["kind"] == "limit" and sb < eb <= end):
            return dict(what="same trade as the regular run", id=p["id"], price=p["entry"], acted_at=p.get("entry_acted_at"),
                        price_then=p.get("entry_reach_price"))
    return dict(what="the regular run turned it down or its price was never reached")


def finish_trade(tr, d, now):
    """Result from the price the look could have had (limit rules: their own limit, only if traded through AFTER the look)."""
    step5, due = M5, pd.Timestamp(tr["exit_due"])
    sgn = 1 if tr["side"] == "long" else -1
    seen = pd.Timestamp(tr["seen_at"])
    x = d[(d.index >= seen.ceil("5min")) & (d.index + step5 <= due)]
    entry = tr["price_then"]
    if tr["kind"] == "limit":
        w = x[x.index < pd.Timestamp(tr["good_until"])]
        hit = w[w.l < tr["limit"]] if sgn > 0 else w[w.h > tr["limit"]]
        if not len(hit):
            return dict(result="never filled")
        entry = tr["limit"]
        due = hit.index[0].floor(tf_delta(tr["tf"])) + (tr["hold_bars"] + 1) * tf_delta(tr["tf"])
        x = x[x.index + step5 <= due]
    c = x.c.dropna()
    if not len(c) or not entry or c.index[-1] < due - pd.Timedelta(minutes=30):
        return dict(result="no candles to score it")
    return dict(result_pct=round(float(100 * sgn * (c.iloc[-1] / entry - 1) - FEE), 2))


def follow(rows, main, get, now):
    """Fill in what happened after each look and what became of its trades. Returns how many rows changed."""
    n = 0
    for r in rows:
        try:
            n += follow_one(r, main, get, now)
        except Exception as e:                                     # one odd row (a look copied from the server) never stops the rest
            r["follow_problem"] = f"{type(e).__name__}: {e}"[:160]
    return n


def follow_one(r, main, get, now):
    lk, n = r.get("look"), 0
    if not lk or r.get("closed"):
        return 0
    at = pd.Timestamp(lk["looked_at"])
    for name, mins in AFTER.items():
        if name in lk["after"] or now < at + pd.Timedelta(minutes=mins + 5):
            continue
        got = {}
        for m, p0 in (lk.get("start") or {}).items():
            d = get(to_sym(m), at)
            if d is None:
                continue
            w = d.c[d.index + M5 <= at + pd.Timedelta(minutes=mins)].dropna()
            if len(w) and w.index[-1] > at + pd.Timedelta(minutes=mins - 20) and p0:
                got[m] = round(float(100 * (w.iloc[-1] / p0 - 1)), 2)
        lk["after"][name] = got
        n += 1
    open_ = 0
    for tr in lk.get("trades") or []:
        if tr["regular"] in ("not there yet", "waiting for its price"):
            m = match_regular(tr, main)
            if m:
                tr["regular"] = m.pop("what")
                tr.update({"regular_" + k: v for k, v in m.items()})
                n += 1
            elif now > pd.Timestamp(tr["seen_at"]) + pd.Timedelta(hours=26):
                tr["regular"], tr["counted"] = "only the alarm saw it", True
                n += 1
        if tr.get("result_pct") is None and not tr.get("result") and now >= pd.Timestamp(tr["exit_due"]) + M5:
            d = get(tr["sym"], pd.Timestamp(tr["seen_at"]))
            tr.update(finish_trade(tr, d, now) if d is not None else {})
            n += 1
        open_ += tr.get("result_pct") is None and not tr.get("result")
    if set(lk["after"]) == set(AFTER) and not open_:
        r["closed"] = True
        n += 1
    return n


# ---------------------------------------------------------------- the page
def local(t):
    return pd.Timestamp(t).tz_convert("America/Port_of_Spain").strftime("%d %b %I:%M %p").replace(" 0", " ")


WHY = dict(scheduled="scheduled news", everything="most markets at once", yen="the yen alone", forced_closes="traders being forced out",
           one_market="one market, cause unknown", feed_gap="a price feed gap", big_day="a big day under way", slow="a slow big move")


def page(rows, health, now):
    L = ["# Alarms and what the paper bot did", f"Updated {local(now)} Trinidad. Paper only. An alarm never says which way: up or down after one was a coin toss in tests.", "",
         f"- **Server alarm feed:** {health.get('feed')}" + (f" (silent: {', '.join(health['silent'])})" if health.get("silent") else ""),
         f"- **Own check of the candles:** {health.get('own')}", ""]
    tr = [t for r in rows for t in ((r.get("look") or {}).get("trades") or [])]
    both = [t for t in tr if t.get("result_pct") is not None]
    L += [f"Last 30 days: {len(rows)} alarms, {sum(bool((r.get('look') or {}).get('trades')) for r in rows)} with a rule firing, {len(tr)} early paper trades"
          + (f", average {np.mean([t['result_pct'] for t in both]):+.2f}% after fees on {len(both)} finished." if both else "."), "",
          "| When | What | Size | Bot looked | What it did | Main market 1 h later | 4 h | 24 h |", "|---|---|---|---|---|---|---|---|"]
    for r in rows[::-1][:40]:
        lk = r.get("look") or {}
        a = lk.get("after") or {}
        mk = r["market"]
        def cell(k, a=a, mk=mk):
            x = a.get(k) or {}
            return f"{x[mk]:+.2f}%" if x.get(mk) is not None else f"BTC {x['BTC']:+.2f}%" if x.get("BTC") is not None else ""       # no candles here for that market: say whose move it is
        why = "several coins together, cause unknown" if r["cause"] == "one_market" and len(r["markets"]) > 1 else WHY.get(r["cause"], r["cause"])
        names = ", ".join(r["markets"][:4]) + (f" and {len(r['markets']) - 4} more" if len(r["markets"]) > 4 else "")
        L.append(f"| {local(r['utc'])} | {names}: {why} | {r['size'].replace('_', ' ')} | "
                 + (f"{lk['minutes_after_alarm']:.0f} min later" if lk else "no") + f" | {lk.get('did') or r.get('note', '')} | {cell('1h')} | {cell('4h')} | {cell('24h')} |")
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- one run
def load_json(p, default):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default


def save_json(p, x):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    t = p.with_name(p.name + ".tmp")
    t.write_text(json.dumps(x, indent=1, default=str), encoding="utf-8")
    os.replace(t, p)


def month_files(home, now):
    return [Path(home) / "looks" / f"{m}.json" for m in sorted({(now - pd.Timedelta(days=30)).strftime("%Y-%m"), now.strftime("%Y-%m")})]


def run(home, feed=None, main_state=None, bars=None, cache=None, market=None, now_fn=None, own=True, fast=False, warm=False):
    now_fn = now_fn or (lambda: pd.Timestamp.now(tz="UTC"))
    now = now_fn()
    home = Path(home)
    home.mkdir(parents=True, exist_ok=True)
    if market is None:
        from edges.bots import config as C
        from edges.bots.exchange_binance import MarketData
        b = C.DEFAULTS["binance"]
        market = MarketData(b["data_url"], spacing=b["request_spacing_s"], alt_gap_s=b["fallback_gap_s"])
    book = load_json(home / "book.json", dict(done=[]))
    files = {f: load_json(f, []) for f in month_files(home, now)}
    main = json.loads(read(main_state)) if main_state else dict(orders={}, positions={}, closed=[], seen=[])
    frames, missing = {}, []

    def frame(sym):
        if sym and sym not in frames and sym not in missing:
            try:
                d = candles(market, cache, sym, 21 * 288, now)
                if not len(d):
                    raise ValueError("empty")
                frames[sym] = d
            except Exception:
                missing.append(sym)
        return frames.get(sym)

    events, health = feed_events(feed, now)
    if own:
        for s in coins():
            frame(s)
        fresh = {s: d for s, d in frames.items() if d.index[-1] >= bar_time(now, "5m") - 3 * M5}
        health["own"] = f"{len(fresh)} of {len(coins())} coins read" + ("" if fresh else ", so nothing could be checked")
        if fresh:
            events += own_events(fresh, book, now)
    else:
        health["own"] = "off"
    done, new = set(book["done"]), []
    for ev in sorted(events, key=lambda e: e["utc"]):
        if ev["id"] in done:
            continue
        done.add(ev["id"])
        book["done"].append(ev["id"])
        new.append(ev)
    if warm and not new:                                           # fill the candle caches while nothing is happening
        try:
            run_rules(main, bars, market, now_fn, None, fast)
        except (Exception, SystemExit) as e:
            health["warm_up"] = f"{type(e).__name__}: {e}"[:160]
    todo = [e for e in new if "look" not in e and not e.get("late") and now - pd.Timestamp(e["utc"]) <= MAX_AGE]
    for e in new:
        if "look" not in e and e not in todo:
            e["note"] = "noticed too late to look at" if e.get("late") else "more than a day old when it arrived, so not looked at"
    if todo:
        problems, placed, scores, thr, r = {}, [], {}, None, None
        try:
            local_home = main_state and "://" not in str(main_state)
            placed, r, problems = run_rules(main, bars, market, now_fn, Path(main_state).with_name("config.json") if local_home else None, fast)
            scores, thr = upscout_scores(r)
        except (Exception, SystemExit) as e:
            problems = dict(failed=f"{type(e).__name__}: {e}"[:160])
        for e in todo:
            for m in e["markets"][:12] + ["BTC", "ETH"]:
                frame(to_sym(m))
        price = lambda s: (float(frame(s).c.dropna().iloc[-1]) if frame(s) is not None else (r.broker.price(s) if r else None))
        taken = {t["key"] for rows in files.values() for x in rows for t in ((x.get("look") or {}).get("trades") or [])}
        for e in todo:
            fresh_ = [o for o in placed if f"{o['strategy']}|{o['sym']}|{o['signal_bar']}" not in taken]
            e["look"] = look(e, now_fn(), frames, fresh_, scores, thr, problems, price)
            taken |= {t["key"] for t in e["look"]["trades"]}     # two alarms at once: the trade is saved with the first one
    for e in new:
        f = home / "looks" / f"{pd.Timestamp(e['utc']):%Y-%m}.json"
        files.setdefault(f, load_json(f, []))
        files[f].append(e)

    old = {}

    def past(sym, since):                                          # candles that reach back to `since`
        d = frame(sym)
        if d is not None and d.index[0] <= since:
            return d
        if sym not in old:
            try:
                old[sym] = dense(market.history(sym, "5m", 1500), "5m")
            except Exception:
                old[sym] = None
        return old[sym]

    changed = follow([r for rows in files.values() for r in rows], main, past, now)
    book["done"] = book["done"][-3000:]
    book["health"] = dict(health, at=iso(now))
    for f, rows in files.items():
        if rows:
            save_json(f, rows)
    save_json(home / "book.json", book)
    rows = sorted((r for x in files.values() for r in x if pd.Timestamp(r["utc"]) > now - pd.Timedelta(days=30)), key=lambda r: r["utc"])
    (home / "ALARMS.md").write_text(page(rows, health, now), encoding="utf-8")
    return dict(now=iso(now), health=health, new=[dict(id=e["id"], did=(e.get("look") or {}).get("did", e.get("note"))) for e in new],
                followed=changed)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--home", required=True)
    ap.add_argument("--feed", default=os.environ.get("OMEGA_ALARM_FEED") or None)
    ap.add_argument("--main-state", default=GITHUB_STATE, help="the regular book, only read (default: the public copy on GitHub)")
    ap.add_argument("--bars", default=None, help="the regular bot's candle cache (a private copy: it may be refreshed)")
    ap.add_argument("--cache", default=None, help="where this look keeps its own 5-minute candles between runs")
    ap.add_argument("--fast", action="store_true", help="only the rules on the 30 listed coins (seconds instead of minutes)")
    ap.add_argument("--warm", action="store_true", help="with no new alarm, still load the candles so that the next look is quick")
    ap.add_argument("--no-own", action="store_true", help="only the server's alarms, no check of the candles")
    a = ap.parse_args(argv)
    print(json.dumps(run(a.home, a.feed, a.main_state, a.bars, a.cache, own=not a.no_own, fast=a.fast, warm=a.warm), indent=1, default=str))


if __name__ == "__main__":
    main()

"""v6.5.124: the live trade recorder when an exchange does not answer (seen on the live page, 23 Dec 2026). CREED's engine is byte-identical.
 1. SLOW SWITCH. A Binance connection that opened but never sent a trade was given 45 seconds, twice, plus the wait for its
    volume figures: about 2 minutes on "Connecting…" before OKX was tried. Now 15 seconds, once.
 2. STUCK. An OKX connection that answered pings but sent no trades counted as alive and was kept for 15 minutes; the same for a
    stream that stopped sending trades later. What counts now is trades (when Bitcoin or Ethereum is on the list; quieter
    markets can be silent for a while and are left alone once they have sent something).
 3. HOLES. On OKX it went back to test Binance every 15 minutes. It now waits longer each time Binance stays silent (up to 4 hours).
 4. LARGE ORDERS were not marked without Binance's volume; on OKX the size now comes from OKX's own 24-hour volume.
 5. The card says when neither exchange answers instead of "Connecting…".
 6. Home: "Strongest by daily RSI: . Weakest: ." when no or few markets had been read.
usage: python3 patch124.py <v6.5.123> <out>
"""
import sys, re, datetime
src, dst = sys.argv[1], sys.argv[2]; s = open(src, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140])
    s = s.replace(a, b)


rep("fails = 0, okxUntil = 0, retryT = null,", "fails = 0, okxUntil = 0, okxFor = 15*M, mute = {}, retryT = null,")
rep("function dropped(){ var got = conn.T > 0, src = conn.src; close(); if(got){ fails = 0; wait = 2000; } else if(src === 1 && ++fails >= 2){ okxUntil = Date.now() + 15*M; fails = 0; } else if(src === 2) okxUntil = 0;",
    "function loud(){ return (conn.syms || cfg.syms).some(function(s){ return s === 'BTCUSDT' || s === 'ETHUSDT'; }); }\n"
    "function dropped(silent){ var got = conn.T > 0, src = conn.src; close(); if(got){ fails = 0; wait = 2000; } else { mute[src] = 1; if(src === 1 && (silent === true || ++fails >= 2)){ okxUntil = Date.now() + okxFor; okxFor = Math.min(okxFor*2, 240*M); fails = 0; if(!mute[2]) wait = 2000; } else if(src === 2){ okxUntil = 0; okxFor = 15*M; } }")
# nothing heard 15 seconds after opening: move on
rep("w.onopen = function(){ if(src === 2)", "setTimeout(function(){ if(conn.ws === w && !conn.T && (w.readyState !== 1 || loud())) dropped(true); }, 15e3);\nw.onopen = function(){ if(src === 2)")
rep("w.onclose = dropped;", "w.onclose = function(){ dropped(); };")
rep("function heard(T){ ", "function heard(T){ conn.got = Date.now(); if(mute[1] || mute[2]) mute = {}; if(conn.src === 1) okxFor = 15*M; ")
rep("var idle = Date.now() - conn.wall; if(", "var idle = Date.now() - conn.wall; if(conn.T && loud()) idle = Math.max(idle, Date.now() - conn.got); if(")
# sizes and volumes
rep("await Promise.race([thresholds(), sleep(9000)]);\n", "if(src === 1) await Promise.race([thresholds(), sleep(9000)]);\n")
rep("retryT = setTimeout(function(){ retryT = null; connect(); }, wait); wait = Math.min(wait*2, 60e3); return; } }\nif(!allowed()",
    "mute[2] = 1; okxFor = 15*M; retryT = setTimeout(function(){ retryT = null; connect(); }, wait); wait = Math.min(wait*2, 60e3); return; } okxThr(); }\nif(!allowed()")
rep("var opening = false;\nasync function connect(){",
    "function okxThr(){ cfg.syms.forEach(async function(s){ if(thr[s]) return; try{ var j = await getJSON(OKX + 'market/ticker?instId=' + s.replace(/USDT$/, '-USDT-SWAP')), d = j.data[0], v = +d.volCcy24h*+d.last; if(v > 0 && !thr[s]){ thr[s] = Math.max(10000, +(v*2e-5).toPrecision(1)); var r = recs[key(s, Math.floor(now()/DAY))]; if(r && r.thr == null) r.thr = thr[s]; } }catch(e){} }); }\n"
    "var opening = false;\nasync function connect(){")
rep("esc(why) + '.' : 'Connecting…';", "esc(why) + '.' : mute[1] && mute[2] ? '<span class=\"tp-dn\">Neither Binance nor OKX is sending live trades here.</span> Still trying; minutes are filled from candles when one answers.' : mute[1] ? 'Binance is not answering. Connecting to OKX…' : 'Connecting…';")

# Home
rep("'<p class=\"ad-note\" style=\"color:var(--text);\">Strongest by daily RSI: ' +", "(rs.length ? '<p class=\"ad-note\" style=\"color:var(--text);\">Strongest by daily RSI: ' +")
rep(".join(', ') + '. Weakest: ' + rs.slice(Math.min(3, rs.length)).slice(-3).reverse().map(function(x){ return esc(x[0]) + ' ' + Math.round(x[1]); }).join(', ') + '.</p>' +",
    ".join(', ') + (rs.length > 3 ? '. Weakest: ' + rs.slice(3).slice(-3).reverse().map(function(x){ return esc(x[0]) + ' ' + Math.round(x[1]); }).join(', ') : '') + '.</p>' : '') +")

now = datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%d %H:%M')
o = re.search(r'v6\.5\.123 (?:·|\\u00b7) build (\d{4}-\d{2}-\d{2} \d{2}:\d{2}) UTC', s).group(1)
for sep in ['·', '\\u00b7']:
    s = s.replace('v6.5.123 ' + sep + ' build ' + o + ' UTC', 'v6.5.124 ' + sep + ' build ' + now + ' UTC')
assert 'v6.5.124 · build' in s and 'v6.5.123 · build' not in s
open(dst, 'w', encoding='utf-8').write(s); print('wrote', dst, now, len(s.encode()))

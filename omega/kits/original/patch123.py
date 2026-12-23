"""v6.5.123: bugs found by using v6.5.122 on a pretend market that hangs, fails and answers partly. CREED's engine is byte-identical.
 1. ONE UNANSWERED REQUEST STOPPED THE AUTOPILOT. Most data requests had no time limit, and a job's lane was only freed when its
    job finished: one request the network never answered (funding, open interest, a ticker) stopped every watching job, the
    paper trades included, until the app was reopened, while the page still said "Watching". Every read now gives up after 60
    seconds; a job that has not finished after 30 minutes (2 hours for downloads) is reported as a problem and its lane moves on.
 2. BLANK SCREEN ON A WEAK SIGNAL. The page waited for Google's fonts and a chart library on another site before showing
    anything. The library now comes with the app (apps/lightweight-charts-5.0.2.js, Apache 2.0, unchanged); unpkg, still pinned
    by its hash, is only the fallback, and neither it nor the fonts hold up the page.
 3. WRONG MONTHS OF GOLD/SILVER HISTORY. With Binance unreachable, a request for an old month was answered by OKX or the Live API
    with TODAY's candles, stored as that month and marked complete. Range requests now fetch that range from OKX or fail; months
    stored with bars from outside them are fetched again. A page with one bad candle no longer ends a month's download early.
 4. SAVES THAT NEVER FINISHED on a full phone: three stores did not listen for an aborted write.
 5. PRICE STREAM: "websocket live" was shown for a connection that had gone silent. Quiet for a minute is no longer called live;
    after 90 seconds it reconnects (the liquidation stream after 10 minutes).
 6. AUTOPILOT PAPER ACCOUNT kept its last 300 trades and forgot the money of the older ones; their totals are now carried.
 7. Text: "Crowded undefined", "-0.00".
 8. Room: the indentation of three scripts goes (the app's own 2.8 MB limit).
usage: python3 patch123.py <v6.5.122> <out>
"""
import sys, re, datetime
src, dst = sys.argv[1], sys.argv[2]; s = open(src, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140])
    s = s.replace(a, b)


# 1a. every read has a time limit (requests that carry their own, and everything that is not a read, are left alone)
rep("var p = f0.apply(this, arguments);\n    var isK =",
    "var args = arguments;\n"
    "    if((typeof input === 'string' || (input && input.href)) && !(init && (init.signal || (init.method && !/^get$/i.test(init.method)))) && typeof AbortController !== 'undefined'){   // v6.5.123: no read may wait for ever\n"
    "      var ac = new AbortController(); args = [input, Object.assign({}, init, { signal:ac.signal })];\n"
    "      setTimeout(function(){ try{ ac.abort(new DOMException('no answer in 60 seconds', 'TimeoutError')); }catch(e){ ac.abort(); } }, 60e3); }\n"
    "    var p = f0.apply(this, args);\n    var isK =")
# 1b. a lane outlives its job
rep("    lane.busy = p.then(function(v){ lane.busy = null; return v; }, function(){ lane.busy = null; return null; });\n    return lane.busy;\n",
    "    var LIM = laneOf(j) === 'heavy' ? 120 : 30, wd, mine;   // v6.5.123: a job that never ends may not hold its lane\n"
    "    var late = new Promise(function(res){ wd = setTimeout(function(){ s.fails = (s.fails||0) + 1; s.last = t0; s.retryAt = Date.now() + 30*60e3; s.result = 'Problem: not finished after '+LIM+' minutes; the other jobs went on without it'; record(j.id, 'error', s.result, LIM*60e3);\n"
    "      save(); setNow(j.id, null); sweepDone(j.id); render(); res(null); if(on()) setTimeout(function(){ tick(); }, 0); }, LIM*60e3); });\n"
    "    mine = lane.busy = Promise.race([p.catch(function(){ return null; }), late]).then(function(v){ clearTimeout(wd); if(lane.busy === mine) lane.busy = null; return v; });\n"
    "    return mine;\n")

# 2. nothing on another site holds up the page
rep('<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">',
    '<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet" media="print" onload="this.media=\'all\'">')
m = re.search(r'<script src="(https://unpkg\.com/lightweight-charts@5\.0\.2/dist/lightweight-charts\.standalone\.production\.js)" integrity="(sha384-[^"]+)" crossorigin="anonymous"></script>', s)
rep(m[0], '<script src="./lightweight-charts-5.0.2.js"></script>\n<script>if(!window.LightweightCharts)(function(){var l=document.createElement("script");l.src="%s";l.integrity="%s";l.crossOrigin="anonymous";l.onload=function(){try{OMEGA_HEAVEN.lib()}catch(e){}};document.head.appendChild(l)})()</script>' % (m[1], m[2]))
rep("  var LW = window.LightweightCharts;\n  if(LW && typeof LW.createChart", "  function lib(){ var LW = window.LightweightCharts, c0 = document.getElementById('chart'); if(LW && c0 && c0.__noLib){ c0.__noLib = false; c0.innerHTML = ''; }   // v6.5.123: also when the library arrives late\n  if(LW && typeof LW.createChart")
rep("Object.assign({}, LW, { createChart:wrapped }); }catch(x){} } }\n", "Object.assign({}, LW, { createChart:wrapped }); }catch(x){} } } }\n  lib();\n")
rep("window.OMEGA_HEAVEN = { charts:charts, on:heaven };", "window.OMEGA_HEAVEN = { charts:charts, on:heaven, lib:lib };")

# 3a. gold/silver: a request for a span of time gets that span or an error
rep("limit:Math.max(1, Math.min(1000, +url.searchParams.get('limit') || 500)) }; }catch",
    "limit:Math.max(1, Math.min(1000, +url.searchParams.get('limit') || 500)), from:+url.searchParams.get('startTime') || 0, to:+url.searchParams.get('endTime') || 0 }; }catch")
rep("      var d = await okxGet('/api/v5/market/candles?instId='",
    "      if(q.from || q.to){ var st = STEP[q.iv], out = [], now = Date.now(), a = q.from || q.to - st*(q.limit - 1), z = Math.min(q.to || now, now);   // v6.5.123: that span, never today's candles in its place\n"
    "        a = Math.ceil(a/st)*st; if(q.iv === '1w' || q.iv === '1M') throw new Error('OKX: no ' + q.iv + ' spans here');\n"
    "        while(a <= z && out.length < q.limit){ var e = Math.min(z + 1, a + 100*st), h = await okxGet('/api/v5/market/' + (a < now - 1400*st ? 'history-' : '') + 'candles?instId=' + P.okx + '&bar=' + bar + '&after=' + e + '&before=' + (a - 1) + '&limit=100');\n"
    "          h.slice().reverse().forEach(function(k){ if(+k[0] >= a && +k[0] < e && out.length < q.limit) out.push(bnRow(+k[0], k[1], k[2], k[3], k[4], k[6], k[7], q.iv)); }); if(!h.length && !out.length) break; a += 100*st; if(a <= z && out.length < q.limit) await new Promise(function(r){ setTimeout(r, 110); }); }\n"
    "        return out; }\n"
    "      var d = await okxGet('/api/v5/market/candles?instId='")
rep("    if(q.kind === 'klines'){ if(!LIVE_TF[q.iv]) throw new Error('the Live API has no ' + q.iv + ' candles');\n",
    "    if(q.kind === 'klines'){ if(!LIVE_TF[q.iv]) throw new Error('the Live API has no ' + q.iv + ' candles'); if(q.from || q.to) throw new Error('the Live API has only the latest candles');\n")
# 3b. the history store: a short page is not the end of the month; months holding other months' bars are fetched again
rep("      if(d.length < 1000) break;\n      cursor = d[d.length-1][0] + (iv==='15m' ? 900000 : 60000);\n",
    "      var nx = d[d.length-1][0] + (iv==='15m' ? 900000 : 60000); if(!(nx > cursor)) break; cursor = nx;   // v6.5.123: to the end of the span, not to the first short page\n")
rep("  async function downloadMonth(sym, k, onProg){\n",
    "  function strayBars(k, x){ return !!(x && x.n && (x.last*60000 >= mNext(k) || x.first*60000 < mStart(k))); }\n  async function downloadMonth(sym, k, onProg){\n")
rep("    var meta = index[sym].months[k];\n    if(meta && meta.complete) return 'skip';", "    var meta = index[sym].months[k]; if(strayBars(k, meta)) meta = null;\n    if(meta && meta.complete) return 'skip';")

# 4. an aborted write ends the wait
rep("t.objectStore('chunks').delete(key); t.oncomplete = function(){ res(); }; t.onerror =", "t.objectStore('chunks').delete(key); t.oncomplete = function(){ res(); }; t.onabort = t.onerror =")
rep("t.objectStore('series').put(rec); t.oncomplete = function(){ res(); }; t.onerror =", "t.objectStore('series').put(rec); t.oncomplete = function(){ res(); }; t.onabort = t.onerror =")
rep("if(mem[k]) st.put(mem[k]); }); t.oncomplete = function(){ res(); }; t.onerror =", "if(mem[k]) st.put(mem[k]); }); t.oncomplete = function(){ res(); }; t.onabort = t.onerror =")

# 5. live means messages arrive
rep("      WS.sock = sock; WS.state='connecting';\n      sock.onopen = function(){ WS.state='live';", "      WS.sock = sock; WS.state='connecting'; WS.at=Date.now();\n      sock.onopen = function(){ WS.at=Date.now(); WS.state='live';")
rep("          var m = JSON.parse(ev.data), d = m && m.data;\n          if(d && d.s && d.p)", "          WS.at = Date.now(); var m = JSON.parse(ev.data), d = m && m.data;\n          if(d && d.s && d.p)")
rep("    status: function(){ return WS.state; },\n", "    status: function(){ return WS.state === 'live' && Date.now() - WS.at > 60e3 ? 'quiet' : WS.state; },\n")
rep("if(Object.keys(WS.want).length && WS.state !== 'live'){ wsRebuild(); return true; } return false; }\n  };\n",
    "if(Object.keys(WS.want).length && this.status() !== 'live'){ wsRebuild(); return true; } return false; }\n  };\n"
    "  setInterval(function(){ if(WS.sock && WS.state !== 'off' && Date.now() - WS.at > 90e3) wsRebuild(); }, 30e3);   // v6.5.123: a connection can die without closing\n")
rep("    if(ws || typeof WebSocket === 'undefined') return false;\n    try{\n",
    "    if(ws && Date.now() - wsAt > 600e3){ try{ ws.onclose = null; ws.close(); }catch(e){} ws = null; }   // v6.5.123: silent for 10 minutes: start again\n    if(ws || typeof WebSocket === 'undefined') return false;\n    wsAt = Date.now(); try{\n")
rep("wsState = 'off', liqWait = {};", "wsState = 'off', wsAt = 0, liqWait = {};")
rep("      ws.onmessage = function(m){ if(wsState !== 'live'){", "      ws.onmessage = function(m){ wsAt = Date.now(); if(wsState !== 'live'){")

# 6. the paper account remembers the money of trades it no longer lists
rep("if(acc.closed.length>300) acc.closed=acc.closed.slice(-300); if(acc.declined", "if(acc.closed.length>300){ var B=base(); acc.closed.splice(0, acc.closed.length-300).forEach(function(t){ B.n++; if(t.r>0) B.w++; B.R+=t.r; B.p+=t.pnl||0; B.pk=Math.max(B.pk,B.p); B.dd=Math.max(B.dd,(B.pk-B.p)/(cfg.startEquity+B.pk)); }); acc.base=B; } if(acc.declined")
rep("  function lossesInARow(){", "  function base(){ return acc.base || { n:0, w:0, R:0, p:0, pk:0, dd:0 }; }   // v6.5.123: totals of trades older than the last 300\n  function lossesInARow(){")
rep("eq = Math.max(1e-9, cfg.startEquity + acc.closed.reduce(function(a,t){ return a + (t.pnl || 0); }, 0)), lev", "eq = Math.max(1e-9, cfg.startEquity + base().p + acc.closed.reduce(function(a,t){ return a + (t.pnl || 0); }, 0)), lev")
rep("    var R = acc.closed.reduce(function(a,t){ return a+t.r; }, 0), pnl = acc.closed.reduce(function(a,t){ return a+t.pnl; }, 0);\n    var eq = cfg.startEquity, peak = eq, dd = 0; acc.closed",
    "    var B = base(), R = acc.closed.reduce(function(a,t){ return a+t.r; }, B.R), pnl = acc.closed.reduce(function(a,t){ return a+t.pnl; }, B.p);\n    var eq = cfg.startEquity + B.p, peak = cfg.startEquity + B.pk, dd = B.dd; acc.closed")
rep("    return { n:acc.closed.length, wins:w, R:R, pnl:pnl, equity:", "    return { n:B.n+acc.closed.length, wins:B.w+w, R:R, pnl:pnl, equity:")

# 7. text
rep("['Crowded', A ? A.crowd : '—']", "['Crowded', A && A.crowd || '—']")
rep("'+(p.shift>=0?'+':'')+p.shift.toFixed(2)+'", "'+(p.shift>=0.005?'+':'')+(Math.round(p.shift*100)/100 || 0).toFixed(2)+'", 2)

# 8. room: leading spaces of three scripts that hold no text spanning lines (checked with acorn: no string or template in them runs over a line)
def flat(name):
    global s
    i = s.index(name); a = s.rindex('<script>', 0, i) + 8; z = s.index('</script>', i); t = s[a:z]
    assert 'CREED / ACCEPTANCE STRATEGY MODULE' not in t and '\\\n' not in t, name
    s = s[:a] + re.sub(r'\n[ \t]+', '\n', t) + s[z:]


for n in ['  function ensureChart(){', "  window.OMEGA_WS = {"]:
    flat(n)

now = datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%d %H:%M')
o = re.search(r'v6\.5\.122 (?:·|\\u00b7) build (\d{4}-\d{2}-\d{2} \d{2}:\d{2}) UTC', s).group(1)
for sep in ['·', '\\u00b7']:
    s = s.replace('v6.5.122 ' + sep + ' build ' + o + ' UTC', 'v6.5.123 ' + sep + ' build ' + now + ' UTC')
assert 'v6.5.123 · build' in s and 'v6.5.122 · build' not in s
open(dst, 'w', encoding='utf-8').write(s); print('wrote', dst, now, len(s.encode()))

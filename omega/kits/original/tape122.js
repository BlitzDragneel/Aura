<style>
.tp-row{border-top:1px solid var(--border);padding:9px 0;cursor:pointer}.tp-row:first-child{border-top:0}
.tp-top{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;font-size:13px;color:var(--text)}.tp-sub{font-size:12px;color:var(--text-dim);line-height:1.55;margin-top:2px}
.tp-row.on .tp-top b{text-decoration:underline;text-underline-offset:3px}
.tp-up{color:var(--bull);font-weight:600}.tp-dn{color:var(--bear);font-weight:600}
.tp-opts{display:flex;flex-wrap:wrap;gap:6px 14px;margin:8px 0;font-size:12.5px;color:var(--text)}.tp-opts label{display:inline-flex;align-items:center;gap:6px;min-height:32px}
.tp-chart{width:100%;height:auto;display:block;touch-action:pan-y}.tp-ax{font:9px 'IBM Plex Mono',monospace;fill:var(--text-dim)}
.tp-body{padding:4px 2px 8px}
.tp-read{font-size:12px;color:var(--text-dim);min-height:34px;margin:4px 0 0;line-height:1.45}
</style>
<script>/* ═══ TRADE RECORDER (v6.5.122) — who is buying and selling at market, minute by minute, kept and exportable ═══
   Free and keyless. For each chosen market it listens to every trade on Binance's USD-M futures (OKX's perpetual if Binance
   does not answer) and keeps ONE ROW PER MINUTE: open/high/low/close, dollars bought at market, dollars sold at market,
   number of trades, large single orders, and forced closes (liquidations: Binance sends at most the largest one per market
   per second, so that column undercounts).
   · Minutes the app missed (closed, asleep, no signal) are filled from Binance's own 1-minute candles, which carry the same
     buy/sell split. Large orders and liquidations cannot be recovered that way: they stay blank, and "live_seconds" says how
     much of each minute was really heard.
   · Every half hour the recorded minutes are compared with Binance's candles. A minute more than 2% off is replaced by the
     candle and counted, so a silent loss of trades shows up as a number instead of as bad data.
   · A source that does not answer leaves blanks. Nothing is estimated.
   Light by design (v6.5.90's lesson: streaming 25 coins with order books made phones stick): a few markets, no order books,
   no drawing per trade. It listens only while the app is open. Information only: rounds E189-E191 found that this kind of
   data does not call direction after costs. It never votes and never places an order. */
(function(){
  'use strict';
  var M = 60e3, DAY = 864e5, H = 3600e3, FAPI = 'https://fapi.binance.com/fapi/v1/', OKX = 'https://www.okx.com/api/v5/';
  var F = ['o','h','l','c','buy','sell','n','bigB','bigS','bigN','maxB','maxS','liqL','liqS','cov','src'], NF = F.length, X = {}; F.forEach(function(k, i){ X[k] = i; });
  // where a minute's price and volume came from
  var SRC = { 1:'binance_trades', 2:'okx_trades', 3:'binance_candle', 4:'price_only_candle', 5:'none_at_exchange' }, FULL = 58, BIG_MAX = 4000;
  var MARKETS = { BTCUSDT:'Bitcoin', ETHUSDT:'Ethereum', SOLUSDT:'Solana', XRPUSDT:'XRP', BNBUSDT:'BNB', DOGEUSDT:'Dogecoin', XAUUSDT:'Gold', XAGUSDT:'Silver' };
  var CFG_KEY = 'omega_tape_cfg_v1', ST_KEY = 'omega_tape_stats_v1', DBN = 'omega_tape';
  function lsGet(k, d){ try{ var x = JSON.parse(localStorage.getItem(k) || 'null'); return x && typeof x === 'object' && !Array.isArray(x) ? x : d; }catch(e){ return d; } }
  function lsSet(k, v){ try{ localStorage.setItem(k, JSON.stringify(v)); }catch(e){} }
  var cfg = lsGet(CFG_KEY, {}); (function(){ var d = { on:false, syms:['BTCUSDT','XAUUSDT','XAGUSDT'], wifi:true, back:7, keep:90 }; for(var k in d) if(!(k in cfg)) cfg[k] = d[k]; if(!Array.isArray(cfg.syms)) cfg.syms = d.syms; cfg.syms = cfg.syms.filter(function(s){ return MARKETS[s]; }); })();
  function saveCfg(){ lsSet(CFG_KEY, cfg); }
  function el(id){ return document.getElementById(id); }
  function esc(t){ return String(t == null ? '' : t).replace(/[&<>"]/g, function(c){ return { '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;' }[c]; }); }
  function sleep(ms){ return new Promise(function(r){ setTimeout(r, ms); }); }
  function nan(x){ return x !== x; }
  function dayStr(d){ return new Date(d*DAY).toISOString().slice(0, 10); }

  // ── storage: one record per market per UTC day (1,440 rows), plus that day's large orders ──
  var DB = null, dbErr = '', ready = new Promise(function(res){ try{ if(typeof indexedDB === 'undefined' || !indexedDB){ dbErr = 'this browser has no database'; return res(null); }
      var r = indexedDB.open(DBN, 1); r.onupgradeneeded = function(){ var d = r.result; ['min', 'big'].forEach(function(n){ if(!d.objectStoreNames.contains(n)) d.createObjectStore(n, { keyPath:'k' }); }); };
      r.onsuccess = function(){ DB = r.result; res(DB); }; r.onerror = function(){ dbErr = 'the browser refused its database'; res(null); }; r.onblocked = function(){ dbErr = 'another open copy of the app blocks the database'; res(null); }; }catch(e){ dbErr = String(e && e.message || e); res(null); } });
  function idb(name, mode, fn){ return ready.then(function(){ if(!DB) return undefined; return new Promise(function(res, rej){ var t = DB.transaction(name, mode), q = fn(t.objectStore(name)); t.oncomplete = function(){ res(q ? q.result : undefined); }; t.onerror = t.onabort = function(){ rej(t.error || new Error('storage failed')); }; }); }); }
  var recs = {}, bigs = {}, loading = {}, loaded = {}, failedLoad = {}, dirty = {};
  function key(sym, day){ return sym + '|' + day; }
  function blank(sym, day){ var a = new Float32Array(1440*NF); a.fill(NaN); return { k:key(sym, day), sym:sym, day:day, thr:null, a:a }; }
  // two halves of the same minute (the app was reloaded inside it) are added together; otherwise what is already there stays
  function mergeRec(into, from){ if(!from || !from.a || from.a.length !== into.a.length) return; if(into.thr == null) into.thr = from.thr;
    for(var m=0; m<1440; m++){ var i = m*NF, A = into.a, B = from.a, sa = A[i + X.src], sb = B[i + X.src]; if(nan(sb)) continue;
      if(nan(sa)){ for(var j=0; j<NF; j++) A[i + j] = B[i + j]; continue; }
      if(sa !== sb || sa > 2) continue;
      if(!nan(B[i])) A[i] = B[i]; if(nan(A[i + X.c])) A[i + X.c] = B[i + X.c];
      if(nan(A[i + 1]) || B[i + 1] > A[i + 1]) A[i + 1] = B[i + 1]; if(nan(A[i + 2]) || B[i + 2] < A[i + 2]) A[i + 2] = B[i + 2];
      ['buy','sell','n','bigB','bigS','bigN','liqL','liqS'].forEach(function(f){ if(!nan(B[i + X[f]])) A[i + X[f]] = (nan(A[i + X[f]]) ? 0 : A[i + X[f]]) + B[i + X[f]]; });
      ['maxB','maxS'].forEach(function(f){ if(!nan(B[i + X[f]]) && !(A[i + X[f]] >= B[i + X[f]])) A[i + X[f]] = B[i + X[f]]; });
      A[i + X.cov] = Math.min(60, (nan(A[i + X.cov]) ? 0 : A[i + X.cov]) + (nan(B[i + X.cov]) ? 0 : B[i + X.cov])); } }
  function rec(sym, day){ var k = key(sym, day), r = recs[k]; if(r) return r; r = recs[k] = blank(sym, day); bigs[k] = { k:k, rows:[] };
    loading[k] = Promise.all([idb('min', 'readonly', function(s){ return s.get(k); }), idb('big', 'readonly', function(s){ return s.get(k); })]).then(function(v){ mergeRec(r, v[0]); if(v[1] && v[1].rows) bigs[k].rows = v[1].rows.concat(bigs[k].rows); loaded[k] = true; }, function(e){ dbErr = String(e && e.message || e); failedLoad[k] = true; });   // a day that could not be read is never written over
    return r; }
  function recA(sym, day){ rec(sym, day); return loading[key(sym, day)].then(function(){ return recs[key(sym, day)] || rec(sym, day); }); }
  async function flush(){ settle(); var ks = Object.keys(dirty).filter(function(k){ return loaded[k] && !failedLoad[k]; }); if(!ks.length) return; var d = {}; ks.forEach(function(k){ d[k] = 1; delete dirty[k]; });
    try{ await idb('min', 'readwrite', function(s){ ks.forEach(function(k){ s.put(recs[k]); }); return null; }); await idb('big', 'readwrite', function(s){ ks.forEach(function(k){ s.put(bigs[k]); }); return null; }); if(DB) dbErr = ''; }
    catch(e){ dbErr = 'not saved: ' + String(e && e.message || e); ks.forEach(function(k){ dirty[k] = 1; }); }
    var old = Math.floor(now()/DAY) - 1; Object.keys(recs).forEach(function(k){ if(recs[k].day < old && !dirty[k] && loaded[k] && !busy){ delete recs[k]; delete bigs[k]; delete loading[k]; delete loaded[k]; } }); }
  async function prune(){ var cut = Math.floor(now()/DAY) - cfg.keep; for(var n of ['min', 'big']){ var ks = (await idb(n, 'readonly', function(s){ return s.getAllKeys(); })) || [], del = ks.filter(function(k){ return +k.split('|')[1] < cut; }); if(del.length) await idb(n, 'readwrite', function(s){ del.forEach(function(k){ s.delete(k); }); return null; }); } }

  // ── clock: the exchange's, learned from trade times (a phone's clock can be off) ──
  var skew = 0, skewN = 0; function tick(T){ var d = Date.now() - T; if(Math.abs(d) > 864e5) return; if(!skewN++) skew = d; else if(Math.abs(d - skew) < 300e3) skew += (d - skew)*0.02; }
  function now(){ return Date.now() - skew; }

  // ── one trade ──
  var thr = {}, pend = {}, lastPx = {};
  function slot(sym, T, src){ var day = Math.floor(T/DAY), r = rec(sym, day), i = Math.floor((T - day*DAY)/M)*NF, a = r.a, s = a[i + X.src];
    if(nan(s)){ a[i + X.src] = src; a[i + X.buy] = a[i + X.sell] = a[i + X.n] = 0; a[i + X.cov] = 0; if(src === 1) a[i + X.liqL] = a[i + X.liqS] = 0; if(r.thr == null && thr[sym] > 0) r.thr = thr[sym]; if(r.thr > 0) a[i + X.bigB] = a[i + X.bigS] = a[i + X.bigN] = a[i + X.maxB] = a[i + X.maxS] = 0; }
    else if(s !== src) return -1;                                              // that minute already belongs to another source: never mixed
    dirty[r.k] = 1; return i; }
  function onTrade(sym, p, usd, T, sell, n, src){ if(!(p > 0) || !(usd > 0) || !(T > 0)) return; var i = slot(sym, T, src); lastPx[sym] = p; if(i < 0) return;
    var a = recs[key(sym, Math.floor(T/DAY))].a; if(nan(a[i])){ a[i] = a[i + 1] = a[i + 2] = p; } if(p > a[i + 1]) a[i + 1] = p; if(p < a[i + 2]) a[i + 2] = p; a[i + X.c] = p;
    a[i + (sell ? X.sell : X.buy)] += usd; a[i + X.n] += n;
    var q = pend[sym]; if(q && q.T === T && q.sell === sell){ q.usd += usd; q.p = p; } else { if(q) order(sym, q); pend[sym] = { T:T, sell:sell, usd:usd, p:p, src:src }; } }
  // fills of one market order arrive as several trades with the same time and side: they are one order
  function order(sym, q){ var day = Math.floor(q.T/DAY), k = key(sym, day), r = recs[k]; if(!r || !(r.thr > 0)) return; var i = Math.floor((q.T - day*DAY)/M)*NF, a = r.a; if(a[i + X.src] !== q.src || nan(a[i + X.maxB])) return;
    var mx = i + (q.sell ? X.maxS : X.maxB); if(q.usd > a[mx]) a[mx] = q.usd; if(q.usd < r.thr) return;
    a[i + (q.sell ? X.bigS : X.bigB)] += q.usd; a[i + X.bigN]++; var L = bigs[k].rows; L.push([q.T, q.p, Math.round(q.usd), q.sell ? -1 : 1, q.src]);
    if(L.length > BIG_MAX){ L.sort(function(x, y){ return y[2] - x[2]; }); L.length = Math.floor(BIG_MAX*0.75); L.sort(function(x, y){ return x[0] - y[0]; }); r.capped = true; } }
  function onLiq(o){ var sym = o && o.s; if(!sym || cfg.syms.indexOf(sym) < 0) return; var usd = (+o.ap || +o.p)*(+o.z || +o.q), T = +o.T; if(!(usd > 0) || !(T > 0)) return; var i = slot(sym, T, 1); if(i < 0) return; recs[key(sym, Math.floor(T/DAY))].a[i + (o.S === 'SELL' ? X.liqL : X.liqS)] += usd; }   // a forced SELL closes a long

  // ── coverage: how many seconds of each minute the stream was really heard (gaps over 10 s are not counted) ──
  var covMs = {};
  function heard(T){ if(conn.T && T > conn.T && T - conn.T <= 10e3){ var a = conn.T; while(a < T){ var m = Math.floor(a/M), e = Math.min(T, (m + 1)*M); covMs[m] = (covMs[m] || 0) + e - a; a = e; } } if(!conn.T || T > conn.T) conn.T = T; }
  function settle(){ var cur = Math.floor(now()/M); Object.keys(covMs).forEach(function(k){ var m = +k, t = m*M; (conn.syms || cfg.syms).forEach(function(s){ var i = slot(s, t, conn.src); if(i >= 0){ var a = recs[key(s, Math.floor(t/DAY))].a, b = conn.done || (conn.done = {}), id = s + m; a[i + X.cov] = Math.min(60, a[i + X.cov] + (covMs[k] - (b[id] || 0))/1000); b[id] = covMs[k]; if(m < cur - 2) delete b[id]; } }); if(m < cur - 2) delete covMs[k]; }); }

  // ── connection ──
  var conn = { ws:null, src:0, state:'off', wall:0, T:0, at:0 }, fails = 0, okxUntil = 0, retryT = null, wait = 2000, why = '', ctv = null, stats = lsGet(ST_KEY, {});
  function stDay(){ var d = dayStr(Math.floor(now()/DAY)); if(stats.day !== d) stats = { day:d, bytes:0, live:0, off:0, chkN:0, fixed:0, to:stats.to }; return stats; }
  function mobile(){ var c = typeof navigator !== 'undefined' && navigator.connection; return !!(c && c.type === 'cellular'); }
  function leader(){ return !window.OMEGA_TAB || window.OMEGA_TAB.leader(); }
  function allowed(){ if(!cfg.on){ why = ''; return false; } if(!cfg.syms.length){ why = 'choose at least one market'; return false; } if(!leader()){ why = 'another open tab of OMEGA is recording'; return false; }
    if(cfg.wifi && mobile()){ why = 'on mobile data: trades wait for Wi-Fi, minutes are filled from candles'; return false; } if(typeof WebSocket === 'undefined'){ why = 'this browser has no live streams'; return false; } why = ''; return true; }
  function close(){ if(retryT){ clearTimeout(retryT); retryT = null; } var w = conn.ws; if(w){ w.onopen = w.onmessage = w.onclose = w.onerror = null; try{ w.close(); }catch(e){} } settle(); for(var s in pend) order(s, pend[s]); pend = {}; covMs = {}; conn = { ws:null, src:0, state:'off', wall:0, T:0, at:0 }; }
  function dropped(){ var got = conn.T > 0, src = conn.src; close(); if(got){ fails = 0; wait = 2000; } else if(src === 1 && ++fails >= 2){ okxUntil = Date.now() + 15*M; fails = 0; } else if(src === 2) okxUntil = 0;
    if(!allowed()) return; conn.state = 'reconnecting'; retryT = setTimeout(function(){ retryT = null; connect(); }, wait); wait = Math.min(wait*2, 60e3); }
  async function thresholds(){ await Promise.all(cfg.syms.map(async function(s){ if(thr[s] && thr[s + '@'] === stDay().day) return; try{ var j = await getJSON(FAPI + 'ticker/24hr?symbol=' + s, 8000), v = +j.quoteVolume; if(v > 0){ thr[s] = Math.max(10000, +(v*2e-5).toPrecision(1)); thr[s + '@'] = stDay().day; var r = recs[key(s, Math.floor(now()/DAY))]; if(r && r.thr == null) r.thr = thr[s]; } }catch(e){} })); }
  async function getJSON(u, ms){ var c = typeof AbortController !== 'undefined' ? new AbortController() : null, t = c && setTimeout(function(){ c.abort(); }, ms || 15000); try{ var r = await fetch(u, c ? { signal:c.signal } : {}); if(!r.ok) throw new Error('HTTP ' + r.status); return await r.json(); }finally{ if(t) clearTimeout(t); } }
  async function okxSizes(){ if(ctv) return ctv; var out = {}; for(var i=0; i<cfg.syms.length; i++){ var id = cfg.syms[i].replace(/USDT$/, '-USDT-SWAP'), j = await getJSON(OKX + 'public/instruments?instType=SWAP&instId=' + id), d = j && j.data && j.data[0]; if(d && +d.ctVal > 0) out[id] = { sym:cfg.syms[i], ct:+d.ctVal*(+d.ctMult || 1) }; } if(!Object.keys(out).length) throw new Error('OKX gave no contract sizes'); return (ctv = out); }
  var opening = false;
  async function connect(){ if(opening || conn.ws || !allowed()) { draw(); return; } opening = true; try{
    var src = Date.now() < okxUntil ? 2 : 1, syms = cfg.syms.slice(), sizes = null; conn.state = 'connecting'; draw();
    await Promise.race([thresholds(), sleep(9000)]);
    if(src === 2){ try{ sizes = await okxSizes(); }catch(e){ okxUntil = 0; conn.state = 'reconnecting'; retryT = setTimeout(function(){ retryT = null; connect(); }, wait); wait = Math.min(wait*2, 60e3); return; } }
    if(!allowed() || syms.join() !== cfg.syms.join()){ conn.state = 'off'; retryT = setTimeout(function(){ retryT = null; connect(); }, 200); return; }
    var w = new WebSocket(src === 1 ? 'wss://fstream.binance.com/market/stream?streams=' + syms.map(function(s){ s = s.toLowerCase(); return s + '@aggTrade/' + s + '@forceOrder'; }).join('/') : 'wss://ws.okx.com:8443/ws/v5/public');
    conn = { ws:w, src:src, state:'connecting', wall:Date.now(), T:0, at:Date.now(), syms:src === 1 ? syms : Object.keys(sizes).map(function(k){ return sizes[k].sym; }), ping:0 };
    w.onopen = function(){ if(src === 2) w.send(JSON.stringify({ op:'subscribe', args:Object.keys(sizes).map(function(k){ return { channel:'trades', instId:k }; }) })); };
    w.onclose = dropped; w.onerror = function(){ try{ w.close(); }catch(e){} };
    w.onmessage = function(ev){ var s = ev.data, m; if(typeof s !== 'string') return; conn.wall = Date.now(); stDay().bytes += s.length; if(s === 'pong') return; try{ m = JSON.parse(s); }catch(e){ return; }
      if(src === 1){ var d = m.data; if(!d) return; if(d.e === 'aggTrade'){ var T = +d.T; if(!conn.T){ tick(T); conn.state = 'live'; why = ''; draw(); } else tick(T); heard(T); var p = +d.p; onTrade(d.s, p, p*d.q, T, d.m === true, d.l >= d.f ? d.l - d.f + 1 : 1, 1); } else if(d.e === 'forceOrder') onLiq(d.o); }
      else if(m.arg && m.arg.channel === 'trades' && Array.isArray(m.data)) m.data.forEach(function(d){ var z = sizes[d.instId]; if(!z) return; var T = +d.ts, p = +d.px; tick(T); if(!conn.T){ conn.state = 'live'; draw(); } heard(T); onTrade(z.sym, p, p*d.sz*z.ct, T, d.side === 'sell', +d.count || 1, 2); }); };
    }catch(e){ conn.state = 'reconnecting'; retryT = setTimeout(function(){ retryT = null; connect(); }, wait); wait = Math.min(wait*2, 60e3); }finally{ opening = false; } }

  // ── gaps and the check against Binance's own candles ──
  var busy = false, lastFill = 0, fillMsg = '';
  // pure: which minutes of [from, to) still need the exchange's candle
  function need(a, m){ var i = m*NF, s = a[i + X.src]; return nan(s) || s === 4 || (s <= 2 && (!(a[i + X.cov] >= FULL) || nan(a[i]))); }
  function applyCandle(r, m, k, st){ var a = r.a, i = m*NF, s = a[i + X.src], tb = k[10] == null || k[10] === '' ? NaN : +k[10], q = +k[7], split = isFinite(tb) && isFinite(q);
    if(s === 1 && !need(a, m)){ if(!split || !(q > 0)) return false; var live = a[i + X.buy] + a[i + X.sell], abs = r.day*1440 + m, to = st.to || (st.to = {}); if(!(abs <= to[r.sym])){ to[r.sym] = abs; st.chkN++; st.live += live; st.off += q; }   /* each minute is counted once */ if(Math.abs(live/q - 1) <= 0.02 && Math.abs(a[i + X.buy] - tb) <= 0.02*q) return false; st.fixed++; }
    else if(!need(a, m)) return false;
    if(!split && s <= 2 && !nan(a[i])) return false;                            // a price-only candle never replaces recorded trades
    if(s === 4 && !split) return false;
    if(nan(s) || s === 4) a[i + X.cov] = 0;
    a[i] = +k[1]; a[i + 1] = +k[2]; a[i + 2] = +k[3]; a[i + 3] = +k[4]; a[i + X.buy] = split ? tb : NaN; a[i + X.sell] = split ? Math.max(0, q - tb) : NaN; a[i + X.n] = split ? +k[8] : NaN; a[i + X.src] = split ? 3 : 4; return true; }
  async function fill(){ if(busy) return 'Already filling.'; if(!leader()) return 'Another open tab of OMEGA keeps the record.'; busy = true; var got = 0, err = '', split = true;
    try{ await ready; settle(); var to = Math.floor(now()/M) - 2, from = to - cfg.back*1440, syms = cfg.syms.slice();
      for(var si=0; si<syms.length; si++){ var sym = syms[si], days = {}, runs = [], cur = null;
        for(var d = Math.floor(from/1440); d <= Math.floor(to/1440); d++) days[d] = await recA(sym, d);
        for(var m = from; m <= to; m++){ var day = Math.floor(m/1440), want = need(days[day].a, m - day*1440) || m > to - 120; if(!want) continue; if(cur && m - cur[1] <= 200 && m - cur[0] < 1000) cur[1] = m; else runs.push(cur = [m, m]); }
        for(var ri=0; ri<runs.length; ri++){ var u = FAPI + 'klines?symbol=' + sym + '&interval=1m&startTime=' + runs[ri][0]*M + '&endTime=' + (runs[ri][1]*M + M - 1) + '&limit=1000', K;
          try{ K = await getJSON(u); if(!Array.isArray(K)) throw new Error('no candles'); }catch(e){ err = MARKETS[sym] + ': ' + (e && e.name === 'AbortError' ? 'no answer' : (e && e.message) || e); break; }
          var seen = {}, real = false; K.forEach(function(k){ var mm = Math.floor(+k[0]/M); if(mm < runs[ri][0] || mm > runs[ri][1] || !(+k[4] > 0)) return; seen[mm] = 1; if(isFinite(+k[10]) && k[10] != null) real = true; else split = false; var dd = Math.floor(mm/1440); if(applyCandle(days[dd], mm - dd*1440, k, stDay())){ got++; dirty[days[dd].k] = 1; } });
          if(real) for(var x = runs[ri][0]; x <= runs[ri][1] - 10; x++){ var xd = Math.floor(x/1440), xi = (x - xd*1440)*NF; if(!seen[x] && nan(days[xd].a[xi + X.src])){ days[xd].a[xi + X.src] = 5; days[xd].a[xi + X.cov] = 0; dirty[days[xd].k] = 1; } }
          await sleep(PACE); } }
      lastFill = Date.now(); }catch(e){ err = String(e && e.message || e); }finally{ busy = false; }
    lsSet(ST_KEY, stDay()); await flush();
    fillMsg = (err ? 'Not all filled. ' + err + '. ' : '') + (got ? got.toLocaleString() + (got === 1 ? ' minute' : ' minutes') + ' filled or corrected' : 'No minutes were missing') + (split ? '.' : '; Binance did not answer for some, so those have prices without the buy and sell split.'); draw(); return fillMsg; }
  var PACE = 250;

  // ── start, stop, watch ──
  function start(){ cfg.on = true; saveCfg(); try{ navigator.storage && navigator.storage.persist && navigator.storage.persist(); }catch(e){} wait = 2000; connect(); setTimeout(fill, 1500); draw(); }
  function stop(){ cfg.on = false; saveCfg(); close(); flush(); draw(); }
  function watchdog(){ if(!cfg.on) return; if(!allowed()){ if(conn.ws || retryT) close(); }
    else if(conn.ws){ var idle = Date.now() - conn.wall; if(conn.src === 2 && idle > 20e3 && Date.now() - conn.ping > 15e3){ conn.ping = Date.now(); try{ conn.ws.send('ping'); }catch(e){} } if(idle > 45e3 || (conn.src === 2 && !(Date.now() < okxUntil))){ if(conn.src === 2 && idle <= 45e3) close(), connect(); else dropped(); } }
    else if(!retryT && !opening) connect();
    if(Date.now() - lastFill > 45*M && !busy) fill(); draw(); }
  function visible(){ if(document.hidden){ flush(); return; } if(cfg.on && conn.ws && Date.now() - conn.wall > 15e3) dropped(); if(cfg.on) watchdog(); }

  // ── reading it back ──
  function rowsOf(sym, n){ var end = Math.floor(now()/M), out = []; for(var m = end - n + 1; m <= end; m++){ var d = Math.floor(m/1440), r = recs[key(sym, d)], i = (m - d*1440)*NF; out.push(r ? Array.prototype.slice.call(r.a, i, i + NF) : null); } return out; }
  function sumLast(sym, n){ var R = rowsOf(sym, n), b = 0, s = 0, k = 0; R.forEach(function(x){ if(x && !nan(x[X.buy])){ b += x[X.buy]; s += x[X.sell]; k++; } }); return k ? { buy:b, sell:s, n:k } : null; }
  function usual(sym){ var R = rowsOf(sym, 1445).slice(0, 1440), v = []; for(var i=0; i<1440; i+=5){ var s = 0, k = 0; for(var j=0; j<5; j++){ var x = R[i + j]; if(x && !nan(x[X.buy])){ s += x[X.buy] + x[X.sell]; k++; } } if(k === 5) v.push(s); } if(v.length < 60) return null; v.sort(function(a, b){ return a - b; }); return v[Math.floor(v.length/2)]; }
  function usd(v){ var a = Math.abs(v); return '$' + (a >= 1e9 ? (a/1e9).toFixed(2) + 'B' : a >= 1e6 ? (a/1e6).toFixed(a >= 1e7 ? 1 : 2) + 'M' : a >= 1e3 ? (a/1e3).toFixed(0) + 'k' : a.toFixed(0)); }
  function price(p){ return p >= 1000 ? p.toLocaleString('en-US', { maximumFractionDigits:1 }) : p >= 10 ? p.toFixed(2) : p >= 1 ? p.toFixed(3) : p.toPrecision(4); }
  function hhmm(t){ return new Date(t).toLocaleTimeString([], { hour:'2-digit', minute:'2-digit' }); }
  var ui = { sym:null, days:7, big:false, msg:'' };
  function pick(){ return ui.sym && cfg.syms.indexOf(ui.sym) > -1 ? ui.sym : cfg.syms[0]; }

  // the last two hours: price above, net buying (up) or selling (down) at market below — two panels, one time axis
  function chart(sym){ var N = 120, R = rowsOf(sym, N), P = R.map(function(x){ return x && x[X.c] > 0 ? x[X.c] : null; }), have = P.filter(function(p){ return p != null; }); if(have.length < 3) return '<p class="hint">The chart starts after three recorded minutes.</p>';
    var W = 380, XR = 330, T0 = 8, B0 = 108, T1 = 124, B1 = 184, lo = Math.min.apply(null, have), hi = Math.max.apply(null, have), pad = (hi - lo)*0.06 || hi*1e-4; lo -= pad; hi += pad; var cw = XR/N;
    var net = R.map(function(x){ return x && !nan(x[X.buy]) ? x[X.buy] - x[X.sell] : null; }), mx = Math.max.apply(null, net.map(function(v){ return Math.abs(v || 0); }).concat([1])), mid = (T1 + B1)/2, s = '', pen = false, path = '';
    P.forEach(function(p, i){ if(p == null){ pen = false; return; } path += (pen ? 'L' : 'M') + ((i + 0.5)*cw).toFixed(1) + ' ' + (T0 + (hi - p)/(hi - lo)*(B0 - T0)).toFixed(1); pen = true; });
    s += '<path d="' + path + '" fill="none" stroke="var(--gold)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><line x1="0" x2="' + XR + '" y1="' + mid + '" y2="' + mid + '" stroke="var(--border)"/>';
    net.forEach(function(v, i){ if(!v) return; var h = Math.max(0.8, Math.abs(v)/mx*(B1 - T1)/2); s += '<rect data-net="1" x="' + (i*cw + 0.4).toFixed(1) + '" y="' + (v > 0 ? mid - h : mid).toFixed(1) + '" width="' + (cw - 0.8).toFixed(1) + '" height="' + h.toFixed(1) + '" fill="var(--' + (v > 0 ? 'bull' : 'bear') + ')"/>'; });
    var end = Math.floor(now()/M)*M; for(var g=0; g<N; g+=30) s += '<text class="tp-ax" x="' + (g*cw).toFixed(0) + '" y="198">' + hhmm(end - (N - 1 - g)*M) + '</text>';
    s += '<text class="tp-ax" x="' + (XR + 4) + '" y="' + (T0 + 7) + '">' + price(hi - pad) + '</text><text class="tp-ax" x="' + (XR + 4) + '" y="' + B0 + '">' + price(lo + pad) + '</text><text class="tp-ax" x="' + (XR + 4) + '" y="' + (T1 + 7) + '">+' + usd(mx) + '</text><text class="tp-ax" x="' + (XR + 4) + '" y="' + B1 + '">-' + usd(mx) + '</text>';
    return '<svg class="tp-chart" id="tapeSvg" viewBox="0 0 ' + W + ' 202" role="img" aria-label="' + esc(MARKETS[sym]) + ': price, and net dollars bought or sold at market, per minute for two hours">' + s + '<line id="tapeCross" x1="-9" x2="-9" y1="' + T0 + '" y2="' + B1 + '" stroke="var(--text-dim)" stroke-width="0.8"/></svg>'; }
  function readAt(sym, i){ var x = rowsOf(sym, 120)[i], t = (Math.floor(now()/M) - 119 + i)*M; if(!x || nan(x[X.src])) return hhmm(t) + ': nothing recorded.'; return hhmm(t) + ': price ' + (x[X.c] > 0 ? price(x[X.c]) : 'no trades') + (nan(x[X.buy]) ? '; buy and sell split not available' : ', bought ' + usd(x[X.buy]) + ', sold ' + usd(x[X.sell]) + ', ' + Math.round(x[X.n]).toLocaleString() + ' trades') + (x[X.src] === 3 ? ' (from the candle)' : '') + '.'; }
  function row(sym){ var L = sumLast(sym, 5), u = usual(sym), R = rowsOf(sym, 60), p = lastPx[sym], big = 0, bs = 0, liq = 0, kept = 0; for(var q = R.length - 1; q >= 0 && !p; q--) if(R[q] && R[q][X.c] > 0) p = R[q][X.c];
    R.forEach(function(x){ if(!x) return; if(x[X.maxB] > big){ big = x[X.maxB]; bs = 1; } if(x[X.maxS] > big){ big = x[X.maxS]; bs = -1; } if(!nan(x[X.liqL])) liq += x[X.liqL] + x[X.liqS]; }); rowsOf(sym, 1440).forEach(function(x){ if(x && !nan(x[X.src]) && x[X.src] !== 5) kept++; });
    var d = L ? L.buy - L.sell : 0;
    return '<div class="tp-row' + (sym === pick() ? ' on' : '') + '" data-tpsym="' + sym + '" role="button" tabindex="0"><div class="tp-top"><span><b>' + esc(MARKETS[sym]) + '</b> ' + (p ? price(p) : '—') + '</span><span>' + (L ? '<span class="' + (d >= 0 ? 'tp-up">▲ ' : 'tp-dn">▼ ') + usd(d) + (d >= 0 ? ' more bought' : ' more sold') + '</span>' : '—') + '</span></div>' +
      '<div class="tp-sub">' + (L ? 'Last ' + L.n + ' min: bought ' + usd(L.buy) + ', sold ' + usd(L.sell) + (u && L.n === 5 ? ', ' + ((L.buy + L.sell)/u).toFixed(1) + '× the usual volume' : '') + '. ' : 'No buy and sell volume yet. ') + (big ? 'Largest order this hour: ' + usd(big) + (bs > 0 ? ' bought' : ' sold') + '. ' : '') + (liq ? 'Forced closes this hour: at least ' + usd(liq) + '. ' : '') + 'Kept: ' + Math.round(kept/14.4) + '% of the last 24 hours.</div></div>'; }
  function status(){ var st = stDay(), s = conn.state === 'live' ? '<span class="tp-up">● Recording</span> from ' + (conn.src === 1 ? 'Binance futures.' : 'OKX (Binance is not answering).') : !cfg.on ? 'Off.' : why ? 'Waiting: ' + esc(why) + '.' : 'Connecting…';
    if(cfg.on || st.bytes) s += ' Data used today: ' + (st.bytes/1048576).toFixed(st.bytes > 1e7 ? 0 : 1) + ' MB.';
    if(st.chkN) s += '<br>Checked against Binance’s own candles today: ' + (100*Math.min(st.live, st.off)/Math.max(st.live, st.off)).toFixed(1) + '% match over ' + st.chkN.toLocaleString() + ' minutes' + (st.fixed ? ', ' + st.fixed + ' corrected' : '') + '.';
    if(dbErr) s += '<br><span class="tp-dn">Storage problem: ' + esc(dbErr) + '.</span>'; return s; }
  function bigList(sym){ var t = Math.floor(now()/DAY), L = []; [t - 1, t].forEach(function(d){ var b = bigs[key(sym, d)]; if(b) L = L.concat(b.rows); }); var r = recs[key(sym, t)], lim = r && r.thr; L = L.filter(function(x){ return x[0] > now() - DAY; });
    return '<p class="tp-sub">' + (lim ? 'Single market orders of ' + usd(lim) + ' or more in ' + esc(MARKETS[sym]) + ', heard live in the last 24 hours: ' + L.length.toLocaleString() + '.' : 'The size that counts as large is not known yet.') + '</p>' + L.slice(-12).reverse().map(function(x){ return '<div class="tp-sub"><span class="' + (x[3] > 0 ? 'tp-up">▲ bought ' : 'tp-dn">▼ sold ') + usd(x[2]) + '</span> at ' + price(x[1]) + ' · ' + hhmm(x[0]) + '</div>'; }).join(''); }
  function active(){ var p = el('page-flow'); return !!(p && p.classList.contains('active')) && !document.hidden; }
  function draw(){ var h = el('tapePanel'); if(!h || !active()) return; if(!el('tapeLive')){
      h.innerHTML = '<p class="hint" style="margin-top:0">Every trade has a buyer and a seller. This records which side was in a hurry: the dollars bought and sold <b>at market</b>, minute by minute, and keeps them on this device.</p>' +
        '<div class="journal-actions" style="margin:0 0 6px"><button class="btn-primary" type="button" id="tapeOn"></button><button class="btn-outline" type="button" id="tapeFill">Fill missing minutes</button></div><p class="tp-sub" id="tapeStat" role="status"></p><div id="tapeLive"></div><div id="tapeChart"></div><p class="tp-read" id="tapeRead"></p>' +
        '<details class="dk-fold"><summary>Large orders</summary><div class="tp-body" id="tapeBig"></div></details>' +
        '<details class="dk-fold"><summary>Markets and data use</summary><div class="tp-body"><div class="tp-opts" id="tapeSyms">' + Object.keys(MARKETS).map(function(s){ return '<label><input type="checkbox" data-tpmk="' + s + '"' + (cfg.syms.indexOf(s) > -1 ? ' checked' : '') + '> ' + MARKETS[s] + '</label>'; }).join('') + '</div><div class="tp-opts"><label><input type="checkbox" id="tapeWifi"' + (cfg.wifi ? ' checked' : '') + '> Listen to live trades on Wi-Fi only</label></div><p class="tp-sub">More markets use more data and battery. Forex pairs are not here because no exchange sees all forex trades, so nobody publishes this for free.</p></div></details>' +
        '<details class="dk-fold"><summary>Save the data</summary><div class="tp-body"><div class="tp-opts"><label>Days <select id="tapeDays" aria-label="Days to save"><option value="1">1</option><option value="7" selected>7</option><option value="30">30</option><option value="90">90</option></select></label></div><div class="journal-actions" style="margin:0"><button class="btn-outline" type="button" id="tapeCsv">Save minutes (CSV)</button><button class="btn-outline" type="button" id="tapeBigCsv">Save large orders (CSV)</button></div><p class="tp-sub" id="tapeMsg" role="status"></p></div></details>' +
        '<p class="hint">Information only. OMEGA’s own tests (E189 to E191) found that this data does not call direction after costs. Blank cells mean not recorded; nothing is estimated.</p>'; wirePanel(); }
    var sym = pick(); el('tapeOn').textContent = cfg.on ? 'Stop recording' : 'Start recording'; el('tapeStat').innerHTML = status() + (busy ? '<br>Filling missing minutes…' : fillMsg ? '<br>' + esc(fillMsg) : ''); el('tapeLive').innerHTML = cfg.syms.map(row).join('');
    el('tapeChart').innerHTML = sym ? '<p class="tp-sub" style="margin-top:8px"><b>' + esc(MARKETS[sym]) + '</b>, last two hours. Line: price. Bars: net bought at market (up) or sold (down), each minute.</p>' + chart(sym) : ''; el('tapeBig').innerHTML = sym ? bigList(sym) : '';
    if(ui.at != null) cross(ui.at); else if(sym) el('tapeRead').textContent = 'Touch the chart to read a minute.'; if(el('tapeMsg')) el('tapeMsg').textContent = ui.msg; }
  function cross(i){ ui.at = i; var c = el('tapeCross'); if(c){ var x = (i + 0.5)*330/120; c.setAttribute('x1', x); c.setAttribute('x2', x); } el('tapeRead').textContent = readAt(pick(), i); }
  function setMarkets(list){ cfg.syms = list.filter(function(s, i){ return MARKETS[s] && list.indexOf(s) === i; }); ctv = null; saveCfg(); close(); wait = 2000; Promise.all(cfg.syms.map(function(s){ var d = Math.floor(now()/DAY); return Promise.all([recA(s, d - 1), recA(s, d)]); })).then(draw); if(cfg.on){ connect(); setTimeout(fill, 1500); } draw(); }
  function wirePanel(){ el('tapeOn').addEventListener('click', function(){ cfg.on ? stop() : start(); }); el('tapeFill').addEventListener('click', function(){ fill(); draw(); });
    function sel(e){ var t = e.target && e.target.closest ? e.target.closest('[data-tpsym]') : null; if(t){ ui.sym = t.getAttribute('data-tpsym'); ui.at = null; draw(); } } el('tapeLive').addEventListener('click', sel); el('tapeLive').addEventListener('keydown', function(e){ if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); sel(e); } });
    el('tapeSyms').addEventListener('change', function(){ setMarkets(Object.keys(MARKETS).filter(function(s){ var c = document.querySelector('[data-tpmk="' + s + '"]'); return c && c.checked; })); }); el('tapeWifi').addEventListener('change', function(e){ cfg.wifi = !!e.target.checked; saveCfg(); watchdog(); });
    function mv(e){ var g = el('tapeSvg'); if(!g) return; var b = g.getBoundingClientRect(), i = Math.floor((e.clientX - b.left)/b.width*380/330*120); if(i >= 0 && i < 120) cross(i); } el('tapeChart').addEventListener('pointermove', mv); el('tapeChart').addEventListener('pointerdown', mv);
    el('tapeDays').addEventListener('change', function(e){ ui.days = +e.target.value || 7; }); el('tapeCsv').addEventListener('click', function(){ save(false); }); el('tapeBigCsv').addEventListener('click', function(){ save(true); }); }

  // ── export ──
  var HEAD = ['utc','market','open','high','low','close','bought_usd','sold_usd','trades','large_bought_usd','large_sold_usd','large_orders','largest_buy_usd','largest_sell_usd','longs_liquidated_usd_min','shorts_liquidated_usd_min','live_seconds','large_order_size_usd','source'].join(',');
  function cell(v, d){ return nan(v) || v == null ? '' : String(d == null ? +v.toPrecision(7) : +v.toFixed(d)); }
  function csvDay(r){ var out = []; for(var m=0; m<1440; m++){ var i = m*NF, a = r.a; if(nan(a[i + X.src])) continue; var x = [new Date(r.day*DAY + m*M).toISOString().slice(0, 16).replace('T', ' '), r.sym]; for(var j=0; j<4; j++) x.push(cell(a[i + j])); for(j=4; j<14; j++) x.push(cell(a[i + j], 0)); x.push(cell(a[i + X.cov], 0), r.thr || '', SRC[a[i + X.src]] || ''); out.push(x.join(',')); } return out.join('\n'); }
  async function build(days, big){ await flush(); var t = Math.floor(now()/DAY), parts = [big ? 'utc,market,side,price,usd,source\n' : HEAD + '\n'], n = 0; for(var s=0; s<cfg.syms.length; s++) for(var d = t - days + 1; d <= t; d++){ var k = key(cfg.syms[s], d), r = recs[k] && loaded[k] ? recs[k] : await idb('min', 'readonly', function(o){ return o.get(k); });
      if(big){ var b = recs[k] && loaded[k] ? bigs[k] : await idb('big', 'readonly', function(o){ return o.get(k); }); if(b && b.rows.length){ parts.push(b.rows.map(function(x){ return [new Date(x[0]).toISOString(), cfg.syms[s], x[3] > 0 ? 'buy' : 'sell', x[1], x[2], SRC[x[4]]].join(','); }).join('\n') + '\n'); n += b.rows.length; } }
      else if(r){ var c = csvDay(r); if(c){ parts.push(c + '\n'); n += c.split('\n').length; } } } return { parts:parts, n:n }; }
  async function save(big){ ui.msg = 'Preparing…'; draw(); try{ var x = await build(ui.days, big); if(!x.n){ ui.msg = 'Nothing recorded for those days yet.'; draw(); return; } var url = URL.createObjectURL(new Blob(x.parts, { type:'text/csv' })), a = document.createElement('a'); a.href = url; a.download = 'omega-' + (big ? 'large-orders' : 'trade-minutes') + '-' + dayStr(Math.floor(now()/DAY)) + '-' + ui.days + 'd.csv'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function(){ URL.revokeObjectURL(url); }, 60e3); ui.msg = x.n.toLocaleString() + ' rows saved to your downloads.'; }catch(e){ ui.msg = 'Not saved: ' + (e && e.message || e); } draw(); }

  // ── the Autopilot sees it as one job ──
  var JOB = { id:'tape', lane:'live', prio:3, label:'Trade recorder', what:'Every half hour: fills the minutes the trade recorder missed and checks the recorded ones against Binance’s own candles. Off until you press Start recording on Live market data.', every:30*M,
    run:async function(){ if(!cfg.on) return { skip:true, text:'off: press Start recording on Live market data', retryIn:30*M }; if(busy) return { skip:true, text:'already filling', retryIn:2*M }; return await fill(); } };
  function register(){ var O = window.OMEGA_OPERATOR; if(!O || !O.jobs) return false; var J = O.jobs(); if(!J.some(function(j){ return j.id === JOB.id; })) J.push(JOB); return true; }
  if(!register()){ var tries = 0, iv = setInterval(function(){ if(register() || ++tries > 20) clearInterval(iv); }, 3000); }
  function boot(){ var d = Math.floor(now()/DAY); cfg.syms.forEach(function(s){ recA(s, d - 1).then(draw); recA(s, d).then(draw); }); ready.then(prune).catch(function(){}); if(cfg.on) setTimeout(function(){ watchdog(); }, 4000);   // after the app has settled
    setInterval(watchdog, 10e3); setInterval(function(){ if(cfg.on){ flush(); lsSet(ST_KEY, stDay()); } }, M); setInterval(function(){ if(cfg.on) draw(); }, 5e3);
    document.addEventListener('visibilitychange', visible); window.addEventListener('pagehide', flush); window.addEventListener('online', function(){ if(cfg.on && !conn.ws){ wait = 2000; watchdog(); } }); try{ navigator.connection && navigator.connection.addEventListener && navigator.connection.addEventListener('change', watchdog); }catch(e){} }
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
  window.OMEGA_TAPE = { start:start, stop:stop, fill:fill, flush:flush, draw:draw, setMarkets:setMarkets, build:build, csvDay:csvDay, rows:rowsOf, sumLast:sumLast, F:F, X:X, SRC:SRC, HEAD:HEAD, JOB:JOB, cfg:function(){ return cfg; }, conn:function(){ return conn; }, stats:stDay, watchdog:watchdog,
    _:{ applyCandle:applyCandle, need:need, blank:blank, mergeRec:mergeRec, recA:recA, recs:recs, bigs:bigs, thr:thr, setPace:function(n){ PACE = n; }, dropped:dropped } };
})();
</script>

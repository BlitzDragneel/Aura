// v6.5.122: the trade recorder against a pretend exchange whose every trade is known, so each stored minute can be checked to
// the dollar; missed minutes, lost trades, an exchange that does not answer, reloads, export, phone load; the two data fixes.
// usage: HARNESS=tools [SHOTS=<dir>] node s122_test.js <build>
const fs = require('fs'), path = require('path'); const FILE = process.argv[2], html = fs.readFileSync(FILE, 'utf8');
let pass = 0, fail = 0; function ok(c, m, x){ if(c){ pass++; console.log('ok   ' + m); } else { fail++; console.log('FAIL ' + m + (x !== undefined ? ' — ' + JSON.stringify(x).slice(0, 600) : '')); } }
ok(/v6\.5\.1(2[2-9]|[3-9]\d) · build/.test(html), 'build v6.5.122 or later');
ok(html.split('id="tapePanel"').length === 2 && html.split('window.OMEGA_TAPE = {').length === 2, 'one Trade recorder card and module');
const M = 60000, T0 = Date.UTC(2026, 11, 22, 23, 50, 0), BASE = { BTCUSDT:48000, XAUUSDT:3600, XAGUSDT:41.5, ETHUSDT:2300 };   // starts 10 minutes before midnight UTC: the day change is covered
function rnd(seed){ let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const cache = {}; let ID = 1;
// every trade of one market in one minute; one order in ten is filled in two pieces at the same instant
function trades(sym, m){ const k = sym + m; if(cache[k]) return cache[k]; const r = rnd(m*31 + sym.charCodeAt(0)*7919 + sym.charCodeAt(1)), out = []; let p = BASE[sym]*(1 + 0.004*Math.sin(m/90));
  for(let i=0; i<40; i++){ const T = m*M + 200 + i*1480, sell = r() < 0.45, big = r() < 0.02; p *= 1 + (r() - 0.5)*2e-4; const usd = big ? 3e5 + r()*2e5 : 50 + r()*4000, n = 1 + Math.floor(r()*3), split = r() < 0.1;
    for(const part of split ? [0.6, 0.4] : [1]){ out.push({ T, p:+p.toFixed(2), q:+(usd*part/p).toFixed(6), sell, f:ID, l:ID + n - 1 }); ID += n; } }
  return cache[k] = out; }
function truth(sym, m){ const t = trades(sym, m); let buy = 0, sell = 0, n = 0; t.forEach(x => { if(x.sell) sell += x.p*x.q; else buy += x.p*x.q; n += x.l - x.f + 1; }); return { o:t[0].p, h:Math.max(...t.map(x => x.p)), l:Math.min(...t.map(x => x.p)), c:t[t.length - 1].p, buy, sell, n }; }
function candle(sym, m){ const x = truth(sym, m); return [m*M, String(x.o), String(x.h), String(x.l), String(x.c), '1', m*M + M - 1, String(x.buy + x.sell), x.n, '1', String(x.buy), '0']; }
const J = (r, b, st) => r.fulfill({ status:st || 200, contentType:'application/json', headers:{ 'access-control-allow-origin':'*' }, body:JSON.stringify(b) });
const near = (a, b, e) => Math.abs(a - b) <= (e || 2e-6)*Math.max(1, Math.abs(b)) + 0.51;

(async () => { const pw = require('playwright'), b = await pw.chromium.launch();
  async function world(o){ const W = Object.assign({ binanceWs:true, binanceRest:true, sock:null, okx:null, req:[], now:T0, sent:{} }, o || {}); W.ctx = await b.newContext({ viewport:{ width:412, height:915 }, isMobile:true, hasTouch:true, acceptDownloads:true });
    await W.ctx.addInitScript(() => { try{ localStorage.setItem('omega_tutorial_v1', '{"done":1}'); if(!localStorage.getItem('omega_tab')) ; }catch(e){} });
    await W.ctx.route('**/*', r => { let u; try{ u = new URL(r.request().url()); }catch(e){ return r.abort(); } if(u.protocol === 'file:') return r.continue(); const q = u.searchParams;
      if(u.hostname === 'fapi.binance.com' && !W.binanceRest) return r.fulfill({ status:451, body:'' });
      if(u.hostname === 'fapi.binance.com' && u.pathname.endsWith('/klines') && q.get('interval') === '1m' && q.get('startTime') && BASE[q.get('symbol')]){ W.req.push(u.search); const a = Math.ceil(+q.get('startTime')/M), z = Math.min(Math.floor(+q.get('endTime')/M), Math.floor(W.now/M)), K = []; for(let m = a; m <= z && K.length < +q.get('limit'); m++) K.push(candle(q.get('symbol'), m)); return J(r, K); }
      if(u.hostname === 'fapi.binance.com' && u.pathname.endsWith('/ticker/24hr') && q.get('symbol')) return J(r, { symbol:q.get('symbol'), quoteVolume:'12000000000', lastPrice:'1', openPrice:'1' });
      if(u.hostname === 'www.okx.com' && u.pathname.endsWith('/public/instruments')){ const id = q.get('instId'), ct = { 'BTC-USDT-SWAP':'0.01', 'XAU-USDT-SWAP':'0.001', 'XAG-USDT-SWAP':'0.01' }[id]; return J(r, { code:'0', data:ct ? [{ instId:id, ctVal:ct, ctMult:'1' }] : [] }); }
      if(u.hostname === 'www.okx.com' && /\/market\/(history-)?candles$/.test(u.pathname)){ const m0 = Math.min(Math.floor(W.now/M), q.get('after') ? Math.ceil(+q.get('after')/M) - 1 : Infinity), lo = q.get('before') ? Math.floor(+q.get('before')/M) + 1 : 0; return J(r, { code:'0', data:Array.from({ length:Math.min(+q.get('limit') || 100, 300) }, (_, i) => m0 - i).filter(m => m >= lo).map(m => [String(m*M), '3600', '3601', '3599', '3600', '10', '0.01', '36', '1']) }); }   // v6.5.123: as OKX does, older spans included
      return J(r, []); });
    await W.ctx.routeWebSocket(/fstream\.binance\.com\/market\/stream/, ws => { W.opens = (W.opens || 0) + 1; W.url = ws.url(); if(!W.binanceWs) return ws.close(); W.sock = ws; });
    await W.ctx.routeWebSocket(/ws\.okx\.com/, ws => { ws.onMessage(m => { W.okxSub = m; W.okx = ws; }); });
    await W.ctx.routeWebSocket(/^wss:\/\/(stream|fstream)\.binance\.com(:9443)?\/(stream|ws|market\/ws)/, () => {});
    W.pg = await W.ctx.newPage(); W.errs = []; W.pg.on('pageerror', e => W.errs.push(String(e).slice(0, 300)));
    await W.pg.clock.install({ time:new Date(T0) });
    W.open = async () => { await W.pg.goto('file://' + path.resolve(FILE)); await W.go(3000); await W.pg.evaluate(() => navigate('flow')); await W.go(500); };
    W.go = async ms => { W.now += ms; await W.pg.clock.runFor(ms); };
    // play whole minutes: sends the trades of each 5-second slice, then moves the clock on
    W.play = async (minutes, syms, drop) => { if(W.now % 5000) await W.go(5000 - W.now % 5000); for(let i=0; i<minutes*12; i++){ const m = Math.floor(W.now/M), a = W.now, z = a + 5000; if(W.sock) for(const s of syms) trades(s, m).filter(x => x.T >= a && x.T < z && !(drop && drop(s, m, x))).forEach(x => { W.sent[s + m] = (W.sent[s + m] || 0) + 1; W.sock.send(JSON.stringify({ stream:s.toLowerCase() + '@aggTrade', data:{ e:'aggTrade', E:x.T, s, a:x.f, p:String(x.p), q:String(x.q), f:x.f, l:x.l, T:x.T, m:x.sell } })); }); await W.pg.waitForTimeout(4); await W.go(5000); } };
    W.row = (s, m) => W.pg.evaluate(([s, m]) => { const T = OMEGA_TAPE, d = Math.floor(m/1440), r = T._.recs[s + '|' + d]; if(!r) return null; const i = (m - d*1440)*T.F.length, o = {}; T.F.forEach((k, j) => { const v = r.a[i + j]; o[k] = v !== v ? null : v; }); return o; }, [s, m]);
    return W; }
  const DEF = ['BTCUSDT', 'XAUUSDT', 'XAGUSDT'], m0 = Math.floor(T0/M);

  // 1. off by default; start; live minutes exact, over midnight
  let W = await world(); await W.open();
  ok(await W.pg.evaluate(() => !OMEGA_TAPE.cfg().on && /Start recording/.test(document.getElementById('tapePanel').innerText)) && !W.opens, 'off until she starts it: no stream opened');
  await W.pg.click('#tapeOn'); await W.pg.waitForTimeout(150); await W.go(2000); for(let i=0; i<8; i++){ await W.pg.waitForTimeout(80); await W.go(500); }
  ok(W.sock && /btcusdt@aggTrade/.test(W.url) && /xauusdt@aggTrade/.test(W.url) && /xagusdt@forceOrder/.test(W.url), 'one stream carries trades and liquidations of Bitcoin, gold and silver', W.url);
  await W.play(1, DEF);                                                         // the partial first minute
  const lost = m0 + 11; await W.play(13, DEF, (s, m, x) => s === 'BTCUSDT' && m === lost && x.T % 3 === 0);
  let bad = [], full = 0; for(const s of DEF) for(let m = m0 + 2; m < m0 + 13; m++){ if(s === 'BTCUSDT' && m === lost) continue; const r = await W.row(s, m), t = truth(s, m); if(!r || r.src !== 1 || !near(r.buy, t.buy) || !near(r.sell, t.sell) || r.n !== t.n || !near(r.o, t.o) || !near(r.h, t.h) || !near(r.l, t.l) || !near(r.c, t.c) || r.cov < 58) bad.push([s, m - m0, r, t]); else full++; }
  ok(!bad.length && full === 32, full + ' recorded minutes equal the exchange’s trades to the dollar, across midnight UTC', bad.slice(0, 1));
  // large orders: pieces of one order counted once
  const wantBig = []; for(let m = m0 + 2; m < m0 + 13; m++){ const g = {}; trades('BTCUSDT', m).forEach(x => { const k = x.T + '|' + x.sell; g[k] = (g[k] || 0) + x.p*x.q; }); Object.values(g).forEach(v => { if(v >= 2e5 && m !== lost) wantBig.push(Math.round(v)); }); }
  const gotBig = await W.pg.evaluate(([a, z, x]) => [].concat(...Object.keys(OMEGA_TAPE._.bigs).filter(k => /^BTC/.test(k)).map(k => OMEGA_TAPE._.bigs[k].rows)).filter(r => { const m = Math.floor(r[0]/60000); return m >= a && m < z && m !== x; }).map(r => r[2]), [m0 + 2, m0 + 13, lost]);
  ok(wantBig.length > 2 && JSON.stringify(gotBig.sort()) === JSON.stringify(wantBig.sort()), wantBig.length + ' large orders found, split fills counted as one order', { gotBig, wantBig });
  // liquidation
  const lm = Math.floor(W.now/M), l0 = await W.row('XAUUSDT', lm); W.sock.send(JSON.stringify({ stream:'xauusdt@forceOrder', data:{ e:'forceOrder', E:W.now, o:{ s:'XAUUSDT', S:'SELL', q:'2', z:'2', p:'3600', ap:'3600', T:W.now } } })); await W.pg.waitForTimeout(50);
  const l1 = await W.row('XAUUSDT', lm); ok(l1 && Math.round(l1.liqL) === 7200 && l1.liqS === 0, 'a forced close of a long is kept in its minute', { l0, l1 });

  // 2. candles: seven days filled, lost trades noticed
  await W.pg.evaluate(() => { OMEGA_TAPE._.setPace(0); return 0; }); const fp = W.pg.evaluate(() => OMEGA_TAPE.fill()); for(let i=0; i<60; i++){ await W.pg.waitForTimeout(25); await W.go(20); } const ft = await fp;
  const r6 = await W.row('BTCUSDT', lost), t6 = truth('BTCUSDT', lost), st = await W.pg.evaluate(() => OMEGA_TAPE.stats());
  ok(r6.src === 3 && near(r6.buy, t6.buy) && near(r6.sell, t6.sell) && st.fixed === 1, 'a minute with lost trades is caught against Binance’s candle and corrected', { r6, t6, st, ft });
  const rp = await W.row('BTCUSDT', m0 - 300), tp = truth('BTCUSDT', m0 - 300); ok(rp && rp.src === 3 && near(rp.buy, tp.buy) && rp.cov === 0 && rp.bigB === null, 'minutes from before she started come from candles, with large orders left blank', rp);
  const hist = await W.pg.evaluate(async () => { let n = 0; const T = OMEGA_TAPE; for(const s of T.cfg().syms) for(let d = Math.floor(Date.now()/864e5) - 7; d <= Math.floor(Date.now()/864e5); d++){ const r = await T._.recA(s, d); for(let m=0; m<1440; m++) if(r.a[m*T.F.length + T.X.src] === 3) n++; } return n; });
  ok(hist > 3*7*1440*0.98, 'seven days of minutes per market filled (' + hist + ')', { ft, req:W.req.length }); ok(W.req.length < 60, 'with ' + W.req.length + ' requests');
  const q0 = W.req.length; const f2 = W.pg.evaluate(() => OMEGA_TAPE.fill()); for(let i=0; i<20; i++){ await W.pg.waitForTimeout(20); await W.go(20); } await f2; const chk = await W.pg.evaluate(() => OMEGA_TAPE.stats().chkN); ok(chk === st.chkN || chk - st.chkN <= 3, 'each minute is checked once in the match figure (' + st.chkN + ' then ' + chk + ')'); ok(W.req.length - q0 <= 6, 'a second pass asks only for the last two hours (' + (W.req.length - q0) + ' requests)');

  // 3. the page
  await W.go(6000); let txt = await W.pg.evaluate(() => document.getElementById('tapePanel').innerText);
  ok(/● Recording from Binance futures/.test(txt) && /match over \d+ minutes, 1 corrected/.test(txt) && /Bitcoin/.test(txt) && /more (bought|sold)/.test(txt) && /usual volume/.test(txt) && /Largest order this hour/.test(txt), 'the card says it is recording, the match with candles, and who is buying', txt);
  ok(!/undefined|NaN|\[object|\$\{/.test(txt), 'no broken text'); ok(await W.pg.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), 'nothing wider than the phone');
  await W.pg.evaluate(() => document.getElementById('tapeSvg').scrollIntoView({ block:'center' })); const bx = await W.pg.locator('#tapeSvg').boundingBox(); await W.pg.mouse.move(bx.x + bx.width*0.8, bx.y + 40); ok(/: price .*bought \$.*sold \$/.test(await W.pg.evaluate(() => document.getElementById('tapeRead').textContent)), 'touching the chart reads that minute');
  await W.pg.click('[data-tpsym="XAUUSDT"]'); ok(/Gold, last two hours/.test(await W.pg.evaluate(() => document.getElementById('tapeChart').innerText)), 'tapping a market shows its chart');
  if(process.env.SHOTS){ await W.pg.evaluate(() => document.getElementById('tapePanel').scrollIntoView()); await W.pg.screenshot({ path:path.join(process.env.SHOTS, 'phone_tape.png') }); await W.pg.evaluate(() => document.querySelectorAll('#tapePanel details').forEach(d => d.open = true)); await W.go(5500); await W.pg.evaluate(() => document.getElementById('tapeChart').scrollIntoView()); await W.pg.screenshot({ path:path.join(process.env.SHOTS, 'phone_tape_open.png') }); }

  // 4. export
  await W.pg.evaluate(() => document.querySelectorAll('#tapePanel details').forEach(d => d.open = true)); const [dl] = await Promise.all([W.pg.waitForEvent('download'), W.pg.click('#tapeCsv')]); const csv = fs.readFileSync(await dl.path(), 'utf8').trim().split('\n'), H = csv[0].split(','), at = m => csv.find(x => x.startsWith(new Date(m*M).toISOString().slice(0, 16).replace('T', ' ') + ',BTCUSDT'));
  const cl = at(m0 + 4).split(','), ct = truth('BTCUSDT', m0 + 4), co = at(m0 - 300).split(','), I = k => H.indexOf(k);
  ok(/^omega-trade-minutes-2026-12-23-7d\.csv$/.test(dl.suggestedFilename()) && csv.every(x => x.split(',').length === H.length) && near(+cl[I('bought_usd')], ct.buy) && cl[I('source')] === 'binance_trades' && co[I('source')] === 'binance_candle' && co[I('large_orders')] === '' && co[I('live_seconds')] === '0', 'the CSV holds the same numbers, blanks where nothing was heard, and the source of each minute (' + csv.length + ' rows)', { cl, co });

  // 5. reload inside a minute: nothing lost, and it starts again by itself
  for(let i=0; i<13 && W.now % M !== 30000; i++) await W.play(1/12, DEF); const half = Math.floor(W.now/M); await W.pg.evaluate(() => OMEGA_TAPE.flush()); W.sock = null; await W.pg.goto('file://' + path.resolve(FILE)); for(let i=0; i<12 && !W.sock; i++){ await W.go(1000); await W.pg.waitForTimeout(60); }
  ok(!!W.sock, 'recording resumes by itself after the app is reopened'); await W.play(3, DEF); const back = await W.row('BTCUSDT', m0 + 4); ok(back && near(back.buy, ct.buy) && back.src === 1, 'earlier minutes are still there after a reload', back);
  const hr = await W.row('BTCUSDT', half), ht = truth('BTCUSDT', half); ok(hr && hr.cov < 58 && hr.buy + hr.sell < ht.buy + ht.sell && hr.buy + hr.sell > 0, 'the minute of the reload is marked as only partly heard (' + (hr && hr.cov.toFixed(0)) + ' s)', hr);
  const f3 = W.pg.evaluate(() => { OMEGA_TAPE._.setPace(0); return OMEGA_TAPE.fill(); }); for(let i=0; i<20; i++){ await W.pg.waitForTimeout(20); await W.go(20); } await f3; const hf = await W.row('BTCUSDT', half); ok(hf.src === 3 && near(hf.buy, ht.buy) && near(hf.sell, ht.sell), 'and then completed from the candle');

  // 6. the stream dies: noticed, reconnected; stop stops
  const o1 = W.opens; W.sock = null; for(let i=0; i<8; i++){ await W.go(10000); await W.pg.waitForTimeout(30); } ok(W.opens > o1, 'a silent stream is replaced within a minute or so');
  await W.pg.evaluate(() => navigate('flow')); await W.go(300); await W.pg.click('#tapeOn'); const o2 = W.opens; await W.go(120000); ok(W.opens === o2 && await W.pg.evaluate(() => !OMEGA_TAPE.conn().ws && /^Showing buying and selling from Binance/.test(document.getElementById('tapeStat').innerText)), 'Stop recording stops it');
  ok(!W.errs.length, 'no page errors', W.errs);

  // 7. a liquidation for a market whose stored record is not loaded must not wipe it
  const dv = await W.pg.evaluate(async () => { const D = OMEGA_DERIV; await D.store({ sym:'ZZZUSDT', fund:[[1, 0.1], [2, 0.2]], oi:[[1, 5, 5]], liq:{} }); delete D.__mem.ZZZUSDT; D.recordLiq('ZZZUSDT', 'SELL', 1000, Date.now()); D.recordLiq('ZZZUSDT', 'SELL', 500, Date.now()); await new Promise(r => { const q = indexedDB.open('omega_deriv'); q.onsuccess = () => { const g = q.result.transaction('series').objectStore('series').getAll(); g.onsuccess = r; }; }); delete D.__mem.x; const m = D.__mem.ZZZUSDT; await D.store(m); const L = Object.values(m.liq)[0]; delete D.__mem.ZZZUSDT; const s = await D.load('ZZZUSDT'); return { fund:s.fund.length, oi:s.oi.length, usd:L && L[0] }; });
  ok(dv.fund === 2 && dv.oi === 1 && dv.usd === 1500, 'positioning history survives a liquidation that arrives first', dv); await W.ctx.close();

  // 8. Binance silent: OKX, sizes in contracts, sources never mixed
  W = await world({ binanceWs:false, binanceRest:false }); await W.open(); await W.pg.click('#tapeOn'); for(let i=0; i<30 && !W.okx; i++){ await W.go(1000); await W.pg.waitForTimeout(40); }
  ok(W.okx && /"trades"/.test(W.okxSub) && /XAU-USDT-SWAP/.test(W.okxSub), 'after two refusals it listens to OKX instead', W.okxSub); const om = Math.floor(W.now/M);
  if(W.okx){ for(let i=0; i<14; i++){ W.okx.send(JSON.stringify({ arg:{ channel:'trades', instId:'BTC-USDT-SWAP' }, data:[{ instId:'BTC-USDT-SWAP', tradeId:String(i), px:'48000', sz:'100', side:i % 2 ? 'sell' : 'buy', ts:String(W.now) }] })); await W.pg.waitForTimeout(10); await W.go(1000); } }
  const os = await W.pg.evaluate(() => { const s = OMEGA_TAPE.sumLast('BTCUSDT', 3); return { s, src:OMEGA_TAPE.conn().src, t:document.getElementById('tapeStat').innerText }; }); ok(os.s && Math.round(os.s.buy) === 7*48000 && Math.round(os.s.sell) === 7*48000 && os.src === 2, '100 contracts of 0.01 BTC count as 48,000 dollars', os);
  await W.go(6000); ok(/OKX \(Binance is not answering\)/.test(await W.pg.evaluate(() => document.getElementById('tapeStat').innerText)), 'and the card says so');
  const gf = await W.pg.evaluate(async () => { const r = await (await fetch('https://fapi.binance.com/fapi/v1/klines?symbol=XAUUSDT&interval=1m&limit=5')).json(); return { tb:+r[0][9], n:r.length }; }); ok(gf.n > 0 && gf.tb !== gf.tb, 'gold candles from the fallback say the buy and sell split is unknown, not zero', gf);
  let m8 = 'Already'; for(let z=0; z<6 && /^Already/.test(m8); z++){ const f8 = W.pg.evaluate(() => { OMEGA_TAPE._.setPace(0); return OMEGA_TAPE.fill(); }); for(let i=0; i<40; i++){ await W.pg.waitForTimeout(25); await W.go(200); } m8 = await f8; } const g8 = await W.row('XAUUSDT', Math.floor(W.now/M) - 30); ok(g8 && g8.src === 4 && g8.buy === null && g8.c > 0 && /without the buy and sell split|Not all filled/.test(m8), 'gold minutes keep the price, leave buy and sell blank, and the gap is reported', { g8, m8 }); ok(!W.errs.length, 'no page errors without Binance', W.errs); await W.ctx.close();

  // 9. mobile data: waits for Wi-Fi
  W = await world(); await W.ctx.addInitScript(() => { Object.defineProperty(navigator, 'connection', { value:{ type:'cellular', addEventListener(){} } }); }); await W.open(); await W.pg.click('#tapeOn'); await W.go(20000); ok(!W.opens && /on mobile data/.test(await W.pg.evaluate(() => document.getElementById('tapeStat').innerText)), 'on mobile data it waits for Wi-Fi'); await W.pg.evaluate(() => { const d = document.querySelectorAll('#tapePanel details')[1]; d.open = true; }); await W.pg.click('#tapeWifi'); for(let i=0; i<6; i++){ await W.go(2000); await W.pg.waitForTimeout(50); } ok(W.opens > 0, 'unless she allows it'); await W.ctx.close();

  // 10. a busy market on a slow phone: 60,000 trades with the processor slowed six times
  W = await world(); await W.open(); await W.pg.click('#tapeOn'); await W.go(1000); const cdp = await W.ctx.newCDPSession(W.pg); await cdp.send('Emulation.setCPUThrottlingRate', { rate:6 });
  const pf = await W.pg.evaluate(() => { const T = OMEGA_TAPE, c = T.conn(), t0 = Date.now(), a = []; for(let i=0; i<60000; i++) a.push(JSON.stringify({ stream:'btcusdt@aggTrade', data:{ e:'aggTrade', E:t0 + i, s:'BTCUSDT', a:i, p:String(48000 + i % 50), q:'0.05', f:i, l:i, T:t0 + i, m:i % 3 === 0 } })); const w = c.ws; const p0 = performance.timeOrigin; const ch = new MessageChannel(); return w ? (() => { const s = window.__realNow ? 0 : 0; const start = new Event('x').timeStamp; a.forEach(x => w.onmessage({ data:x })); const end = new Event('x').timeStamp; return { ms:end - start, live:c.state }; })() : null; });
  ok(pf && pf.ms > 0 && pf.ms/60000 < 0.25, '60,000 trades on a six-times slower processor: ' + (pf ? (pf.ms/60000*1000).toFixed(0) + ' microseconds each' : 'not measured'), pf); await W.ctx.close();
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0); })().catch(e => { console.log('FAIL crashed ' + (e && e.stack || e)); process.exit(1); });

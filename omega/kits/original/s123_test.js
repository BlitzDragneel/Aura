// v6.5.123: bugs found on a pretend market that hangs, fails and answers partly. Each check fails on v6.5.122.
// usage: HARNESS=tools node s123_test.js <build>
const fs = require('fs'), path = require('path'), http = require('http'), crypto = require('crypto'); const FILE = process.argv[2], html = fs.readFileSync(FILE, 'utf8'), APPS = path.join(__dirname, '../../apps');
let pass = 0, fail = 0; function ok(c, m, x){ if(c){ pass++; console.log('ok   ' + m); } else { fail++; console.log('FAIL ' + m + (x !== undefined ? ' — ' + JSON.stringify(x).slice(0, 500) : '')); } }
ok(/v6\.5\.1(2[3-9]|[3-9]\d) · build/.test(html), 'build v6.5.123 or later');
const LIB = path.join(APPS, 'lightweight-charts-5.0.2.js'), lib = fs.existsSync(LIB) ? fs.readFileSync(LIB) : Buffer.from('');
ok('sha384-' + crypto.createHash('sha384').update(lib).digest('base64') === 'sha384-NWTHVp/2n1SsvFhrMDcsRGYu71Cla1UgKADA6+ErV2oklVI3DLjsnXK92nl4Cm+J', 'the chart library shipped with the app is the pinned file');
const T0 = Date.UTC(2026, 11, 23, 12, 0, 0), M = 60000;
const J = (r, b, st) => r.fulfill({ status:st || 200, contentType:'application/json', headers:{ 'access-control-allow-origin':'*' }, body:JSON.stringify(b) }).catch(() => {});
(async () => { const pw = require('playwright'), b = await pw.chromium.launch();
  async function world(rule, o){ o = o || {}; const W = { now:T0, errs:[], ws:[] }; W.ctx = await b.newContext({ viewport:{ width:412, height:915 }, isMobile:true, hasTouch:true });
    await W.ctx.addInitScript(() => { try{ localStorage.setItem('omega_tutorial_v1', '{"done":1}'); }catch(e){} }); if(o.init) await W.ctx.addInitScript(o.init);
    await W.ctx.route('**/*', r => { let u; try{ u = new URL(r.request().url()); }catch(e){ return r.abort(); } if(u.protocol === 'file:') return r.continue(); const z = rule && rule(u, r); if(z) return z; return J(r, []); });
    await W.ctx.routeWebSocket(/.*/, ws => { W.ws.push(ws); });
    W.pg = await W.ctx.newPage(); W.pg.on('pageerror', e => W.errs.push(String(e).slice(0, 300))); if(!o.real) await W.pg.clock.install({ time:new Date(T0) });
    W.go = async (ms, step) => { step = step || ms; for(let t=0; t<ms; t+=step){ W.now += step; await W.pg.clock.runFor(step); await new Promise(r => setTimeout(r, 4)); } };
    W.open = () => W.pg.goto('file://' + path.resolve(FILE)); return W; }

  // 1. a read that is never answered
  { const W = await world((u, r) => u.pathname === '/never' ? true : null); await W.open(); await W.go(2000);
    await W.pg.evaluate(() => { window.__r = null; fetch('https://example.test/never').then(() => { __r = 'answered'; }, e => { __r = e.name; }); window.__p = null; fetch('https://example.test/never', { method:'POST', body:'x' }).then(() => { __p = 'answered'; }, e => { __p = e.name; }); });
    await W.go(50e3, 5000); const early = await W.pg.evaluate(() => __r); await W.go(15e3, 5000); const late = await W.pg.evaluate(() => [__r, __p]);
    ok(early === null && late[0] === 'TimeoutError', 'a read that is never answered fails after 60 seconds, not before', [early, late]); ok(late[1] === null, 'something being sent is not cut off');
    // a job that never ends
    await W.pg.evaluate(() => { const O = OMEGA_OPERATOR; O.jobs().push({ id:'zz', lane:'live', prio:9, label:'never ends', every:36e5, run:() => { window.__z = 1; return new Promise(() => {}); } }); O.tick('zz'); });
    for(let i=0; i<60 && !(await W.pg.evaluate(() => window.__z)); i++) await W.go(20e3, 5000);
    const st = () => W.pg.evaluate(() => [OMEGA_OPERATOR.now().live.job, OMEGA_OPERATOR.state().jobs.zz.result || '']); const a0 = await st(); await W.go(29*M, M); const mid = await st(); await W.go(2*M, 20e3); const end = await st();
    ok(a0[0] === 'zz' && mid[0] === 'zz' && !mid[1] && /^Problem: not finished after 30 minutes/.test(end[1]) && end[0] !== 'zz', 'a job that never ends is reported after 30 minutes and the other jobs run again', [a0, mid, end]);
    ok(!W.errs.length, 'no page errors', W.errs); await W.ctx.close(); }

  // 2. fonts and the outside chart library never answer; the app still opens (real clock)
  { const srv = http.createServer((q, s) => { const p = q.url.split('?')[0], f = p === '/omega-v6_5-47.html' ? FILE : path.join(APPS, p); if(!fs.existsSync(f)){ s.writeHead(404); return s.end(); } s.writeHead(200, { 'content-type':/\.js$/.test(p) ? 'text/javascript' : /\.json$/.test(p) ? 'application/json' : /png$/.test(p) ? 'image/png' : 'text/html; charset=utf-8' }); if(srv.slow && p === '/omega-v6_5-47.html') return srv.held.push(s); s.end(fs.readFileSync(f)); });
    srv.held = []; await new Promise(r => srv.listen(0, r)); const at = 'http://localhost:' + srv.address().port + '/omega-v6_5-47.html';
    const ctx = await b.newContext({ viewport:{ width:412, height:915 }, isMobile:true, hasTouch:true }); await ctx.addInitScript(() => { try{ localStorage.setItem('omega_tutorial_v1', '{"done":1}'); }catch(e){} });
    await ctx.route('**/*', r => { const h = new URL(r.request().url()).hostname; if(h === 'localhost') return r.continue(); if(/googleapis|gstatic|unpkg/.test(h)) return; return J(r, []); });
    const seen = async (pg, ms) => { const t = Date.now(); while(Date.now() - t < ms){ const v = await pg.evaluate(() => { const c = document.getElementById('page-command'); return !!(c && c.offsetHeight > 200 && window.OMEGA_OPERATOR); }).catch(() => false); if(v) return Date.now() - t; await new Promise(r => setTimeout(r, 150)); } return null; };
    const pg = await ctx.newPage(); pg.goto(at).catch(() => {}); const t = await seen(pg, 12000);
    ok(t !== null, 'with Google fonts and unpkg never answering, the app still opens', t); ok(await pg.waitForFunction(() => window.LightweightCharts && LightweightCharts.createChart.__heaven, null, { timeout:8000 }).then(() => true, () => false), 'and its charts work, from its own site');
    // 3. installed app: weak signal, then none
    const sw = await pg.evaluate(async () => { const r = await Promise.race([navigator.serviceWorker.ready, new Promise(r => setTimeout(r, 15000))]); if(!r) return 'none'; const c = await caches.open('omega-shell-v1'); return (await c.keys()).map(k => new URL(k.url).pathname); });
    ok(Array.isArray(sw) && sw.includes('/lightweight-charts-5.0.2.js') && sw.includes('/omega-v6_5-47.html'), 'the app and its charts are kept on the device', sw); await pg.close();
    srv.slow = true; const p2 = await ctx.newPage(); p2.goto(at).catch(() => {}); const t2 = await seen(p2, 20000); ok(t2 !== null && t2 < 15000, 'the site not answering: the kept copy opens within seconds', t2);
    srv.held.forEach(s => s.end(fs.readFileSync(FILE))); srv.slow = false; await p2.close();
    await new Promise(r => { srv.closeAllConnections && srv.closeAllConnections(); srv.close(r); }); const p3 = await ctx.newPage(); p3.goto(at).catch(() => {}); const t3 = await seen(p3, 15000); ok(t3 !== null, 'no connection: it opens', t3);
    ok(await p3.evaluate(() => fetch('/no-such-file.js').then(r => r.status, () => 'failed')) === 'failed', 'a missing file is not answered with the app page'); await ctx.close(); }

  // 4. file opened from the phone's storage: unpkg is the fallback, and arrives late
  { let held = null; const W = await world((u, r) => { if(/unpkg/.test(u.hostname)){ held = r; return true; } return null; }); W.pg.goto('file://' + path.resolve(FILE)).catch(() => {}); await W.pg.waitForFunction(() => window.OMEGA_OPERATOR, null, { timeout:15000 }).catch(() => {}); await new Promise(r => setTimeout(r, 1500)); await W.go(3000); ok(!!held, 'opened as a file without the library beside it, it asks unpkg');
    if(held && lib.length){ await held.fulfill({ status:200, contentType:'text/javascript', headers:{ 'access-control-allow-origin':'*' }, body:lib }).catch(() => {}); await new Promise(r => setTimeout(r, 800)); }
    ok(await W.pg.evaluate(() => !!(window.LightweightCharts && LightweightCharts.createChart.__heaven)), 'and a late library is still taken up, theme included'); await W.ctx.close(); }

  // 5. gold history while Binance is out of reach
  { const okx = [], px = t => 3000 + Math.floor(t/864e5) % 500; const row = t => [String(t), String(px(t)), String(px(t) + 2), String(px(t) - 2), String(px(t) + 1), '10', '0.01', '36', '1'];
    const W = await world((u, r) => { if(/binance/.test(u.hostname)) return r.fulfill({ status:451, body:'' }); if(u.hostname !== 'www.okx.com') return null; const q = u.searchParams, bar = { '1m':M, '15m':15*M, '1H':60*M }[q.get('bar')]; if(!bar) return null; okx.push(u.search);
      const hi = q.get('after') ? Math.min(+q.get('after') - 1, W.now) : W.now, lo = q.get('before') ? +q.get('before') + 1 : 0, L = Math.min(+q.get('limit') || 100, u.pathname.endsWith('history-candles') ? 100 : 300), out = []; for(let t = Math.floor(hi/bar)*bar; t >= lo && out.length < L; t -= bar) out.push(row(t)); return J(r, { code:'0', data:out }); });
    await W.open(); await W.go(3000); const a = Date.UTC(2026, 9, 10), z = a + 249*15*M;
    await W.pg.evaluate(([a, z]) => { window.__k = null; fetch('https://data-api.binance.vision/api/v3/klines?symbol=XAUUSDT&interval=15m&startTime=' + a + '&endTime=' + z + '&limit=1000').then(r => r.json()).then(j => { __k = j; }, e => { __k = String(e); }); }, [a, z]); await W.go(5000, 100);
    const k = await W.pg.evaluate(() => __k); ok(Array.isArray(k) && k.length === 250 && k[0][0] === a && k[249][0] === z && +k[0][1] === px(a) && k.every((x, i) => x[0] === a + i*15*M), 'a request for October gold candles gets October, all 250, in order', Array.isArray(k) ? [k.length, new Date(k[0][0]), new Date(k[k.length - 1][0])] : k);
    await W.pg.evaluate(() => { window.__l = null; fetch('https://data-api.binance.vision/api/v3/klines?symbol=XAUUSDT&interval=1h&limit=200').then(r => r.json()).then(j => { __l = j; }); }); await W.go(3000, 500); const l = await W.pg.evaluate(() => __l); ok(l && l.length === 200 && l[199][0] === T0 && !okx.slice(-1)[0].includes('before'), 'the latest candles still come in one request', l && l.length);
    ok(!W.errs.length, 'no page errors', W.errs); await W.ctx.close(); }

  // 6. the history store: a page with a bad candle in it, and a month that holds other months' bars
  { const a = Date.UTC(2026, 10, 1), z = Date.UTC(2026, 11, 1); let n = 0; const W = await world((u, r) => { const q = u.searchParams; if(!(u.pathname.endsWith('/klines') && q.get('symbol') === 'LTCUSDT' && q.get('interval') === '1m' && q.get('startTime'))) return null; n++; const out = []; for(let t = Math.ceil(+q.get('startTime')/M)*M; t <= Math.min(+q.get('endTime'), z - M) && out.length < 1000; t += M) out.push([t, '90', t === a + 500*M ? '0' : '91', '89', '90.5', '10', t + M - 1, '900', 5, '6', '540', '0']); return J(r, out); });
    await W.open(); await W.go(3000); await W.pg.evaluate(() => { window.__d = null; OMEGA_HISTORY.downloadMonth ? OMEGA_HISTORY.downloadMonth('LTCUSDT', '2026-11').then(x => { __d = x; }, e => { __d = String(e); }) : OMEGA_HISTORY.download(['LTCUSDT'], 2).then(() => { __d = 1; }, e => { __d = String(e); }); });
    for(let i=0; i<80; i++){ await W.go(1500, 300); if(await W.pg.evaluate(() => __d !== null)) break; } const m = await W.pg.evaluate(() => (OMEGA_HISTORY.index().LTCUSDT || { months:{} }).months['2026-11']);
    ok(m && m.n === (z - a)/M - 1, 'one bad candle in the first page no longer cuts the month short', m); await W.ctx.close(); }

  // 7. the price stream goes silent without closing
  { const W = await world(null); await W.open(); await W.go(2000); await W.pg.evaluate(() => OMEGA_WS.tap('crypto', 'BTCUSDT')); await W.go(1500, 500); const find = () => W.ws.filter(w => /stream\?streams=btcusdt@trade/.test(w.url())); const s1 = find().slice(-1)[0], n1 = find().length;
    s1.send(JSON.stringify({ data:{ s:'BTCUSDT', p:'87000', T:W.now } })); await W.go(200); const live = await W.pg.evaluate(() => [OMEGA_WS.status(), OMEGA_WS.tap('crypto', 'BTCUSDT')]); await W.go(70e3, 5000); const quiet = await W.pg.evaluate(() => OMEGA_WS.status()); await W.go(60e3, 5000);
    ok(live[0] === 'live' && live[1] === 87000 && quiet !== 'live', 'a silent stream is no longer called live', [live, quiet]); ok(find().length > n1, 'and it reconnects', [n1, find().length]); await W.ctx.close(); }

  // 8. a write the phone aborts because it is full; 9. the paper account past 300 trades
  { const W = await world(null, { init:() => { if(!localStorage.getItem('omega_auto_account_v1')){ const c = []; for(let i=0; i<360; i++){ const r = i < 60 ? 1 : i % 2 ? 1 : -1; c.push({ id:'t' + i, r:r, pnl:r, closedAt:Date.UTC(2026, 10, 1) + i*36e5, sym:'BTCUSDT', dir:'long' }); } localStorage.setItem('omega_auto_account_v1', JSON.stringify({ open:[], closed:c, declined:[] })); } } }); await W.open(); await W.go(3000);
    const a1 = await W.pg.evaluate(() => { const A = OMEGA_AUTOPILOT, x = A.account(); A.revalidate(); return [x, A.account(), JSON.parse(localStorage.omega_auto_account_v1).closed.length]; }); await W.open(); await W.go(3000); const a2 = await W.pg.evaluate(() => OMEGA_AUTOPILOT.account());
    ok(a1[2] === 300 && a1[1].n === 360 && Math.abs(a1[1].equity - a1[0].equity) < 1e-6 && a1[1].wins === 210 && Math.abs(a2.equity - a1[0].equity) < 1e-6 && Math.abs(a2.maxDD - a1[0].maxDD) < 1e-9, 'past 300 trades the paper account keeps the money of the older ones', [a1, a2]);
    await W.pg.evaluate(() => { window.__s = null; const tx = IDBDatabase.prototype.transaction; IDBDatabase.prototype.transaction = function(){ const t = tx.apply(this, arguments); if(arguments[1] === 'readwrite') Promise.resolve().then(() => { try{ t.abort(); }catch(e){} }); return t; }; OMEGA_DERIV.store({ sym:'ZZ', fund:[], oi:[], liq:{} }).then(() => { __s = 'ended'; }, () => { __s = 'ended'; }); }); await W.go(1000, 200); await new Promise(r => setTimeout(r, 300));
    ok(await W.pg.evaluate(() => __s) === 'ended', 'a save aborted by a full phone ends instead of waiting for ever'); ok(!W.errs.length, 'no page errors', W.errs); await W.ctx.close(); }
  await b.close(); console.log('\n' + pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0); })();

// v6.5.124: live trades when Binance does not answer. usage: HARNESS=<kit>/tools node s124_test.js <build>   (Playwright)
const fs = require('fs'), path = require('path'), FILE = process.argv[2], html = fs.readFileSync(FILE, 'utf8');
let pass = 0, fail = 0; function ok(c, m, x){ if(c){ pass++; console.log('ok   ' + m); } else { fail++; console.log('FAIL ' + m + (x !== undefined ? ' — ' + JSON.stringify(x).slice(0, 500) : '')); } }
const ver = html.match(/v6\.5\.(\d+) · build/); ok(ver && +ver[1] >= 124, 'build v6.5.124 or later', ver && ver[0]);
const T0 = Date.UTC(2026, 11, 23, 12, 0, 0), J = (r, b) => r.fulfill({ status:200, contentType:'application/json', headers:{ 'access-control-allow-origin':'*' }, body:JSON.stringify(b) });
const CT = { 'BTC-USDT-SWAP':'0.01', 'XAU-USDT-SWAP':'0.001', 'XAG-USDT-SWAP':'0.01' }, PX = { 'BTC-USDT-SWAP':48000, 'XAU-USDT-SWAP':3600, 'XAG-USDT-SWAP':41 };

(async () => { const pw = require('playwright'), b = await pw.chromium.launch();
  // bin / okx: 'live' sends trades, 'silent' connects and never says a word (OKX still answers pings), 'refused' closes at once
  async function world(o){ const W = Object.assign({ bin:'live', okx:'live', now:T0, binOpens:[], okxOpens:[], binWs:null, okxWs:null, n:0 }, o); W.ctx = await b.newContext({ viewport:{ width:412, height:915 }, isMobile:true, hasTouch:true });
    await W.ctx.addInitScript(() => { try{ localStorage.setItem('omega_tutorial_v1', '{"done":1}'); }catch(e){} });
    await W.ctx.route('**/*', r => { let u; try{ u = new URL(r.request().url()); }catch(e){ return r.abort(); } if(u.protocol === 'file:') return r.continue(); const q = u.searchParams;
      if(u.hostname === 'fapi.binance.com'){ if(W.bin !== 'live') return; return J(r, u.pathname.endsWith('/ticker/24hr') && q.get('symbol') ? { symbol:q.get('symbol'), quoteVolume:'12000000000', lastPrice:'1', openPrice:'1' } : []); }   // a request that is never answered
      if(u.hostname === 'www.okx.com'){ const id = q.get('instId'); if(u.pathname.endsWith('/public/instruments')) return J(r, { code:'0', data:CT[id] ? [{ instId:id, ctVal:CT[id], ctMult:'1' }] : [] });
        if(u.pathname.endsWith('/market/ticker') && PX[id]) return J(r, { code:'0', data:[{ instId:id, last:String(PX[id]), open24h:String(PX[id]), volCcy24h:String(4e9/PX[id]) }] }); return J(r, { code:'0', data:[] }); }
      return J(r, []); });
    await W.ctx.routeWebSocket(/^wss:\/\/(stream|fstream)\.binance\.com/, () => {});
    await W.ctx.routeWebSocket(/fstream\.binance\.com\/market\/stream/, ws => { W.binOpens.push(W.now); if(W.bin === 'refused') return ws.close(); W.binWs = ws; });
    await W.ctx.routeWebSocket(/ws\.okx\.com/, ws => { W.okxOpens.push(W.now); if(W.okx === 'refused') return ws.close(); ws.onMessage(m => { if(m === 'ping') ws.send('pong'); else if(/subscribe/.test(m)) W.okxWs = ws; }); });
    W.pg = await W.ctx.newPage(); W.errs = []; W.pg.on('pageerror', e => W.errs.push(String(e).slice(0, 300))); await W.pg.clock.install({ time:new Date(T0) });
    // one second at a time; whoever is live sends one Bitcoin trade a second
    W.go = async (sec, step) => { step = step || 1; for(let i=0; i<sec; i+=step){ W.now += step*1000; await W.pg.clock.runFor(step*1000); await W.pg.waitForTimeout(8); const T = W.now, k = ++W.n;
      if(W.bin === 'live' && W.binWs) W.binWs.send(JSON.stringify({ stream:'btcusdt@aggTrade', data:{ e:'aggTrade', s:'BTCUSDT', p:'48000', q:'0.5', T, m:k % 2 === 0, f:k, l:k } }));
      if(W.okx === 'live' && W.okxWs) W.okxWs.send(JSON.stringify({ arg:{ channel:'trades', instId:'BTC-USDT-SWAP' }, data:[{ instId:'BTC-USDT-SWAP', tradeId:String(k), px:'48000', sz:k % 20 ? '100' : '5000', side:k % 2 ? 'buy' : 'sell', ts:String(T) }] })); } };
    W.stat = () => W.pg.evaluate(() => { OMEGA_TAPE.draw(); return document.getElementById('tapeStat').innerText; }); W.conn = () => W.pg.evaluate(() => ({ state:OMEGA_TAPE.conn().state, src:OMEGA_TAPE.conn().src }));
    W.until = async (f, max, step) => { step = step || 1; for(let i=0; i<max; i++){ await W.go(step, step); if(await f()) return (i + 1)*step; } return null; };
    W.start = async () => { await W.pg.goto('file://' + path.resolve(FILE)); await W.go(3); await W.pg.evaluate(() => navigate('flow')); await W.go(1); await W.pg.click('#tapeOn'); }; return W; }
  const onOkx = W => async () => { const c = await W.conn(); return c.state === 'live' && c.src === 2; };

  await Promise.all([
  // 1. Binance connects but never sends anything
  (async () => { let W, t, s;
  W = await world({ bin:'silent' }); await W.start(); t = await W.until(onOkx(W), 240); ok(t && t <= 30, 'Binance silent: OKX is recording after ' + t + ' seconds (30 at most)');
  ok(/Recording from OKX \(Binance is not answering\)/.test(await W.stat()), 'the card says so', await W.stat());
  await W.go(130); const big = await W.pg.evaluate(() => { const s = OMEGA_TAPE.sumLast('BTCUSDT', 2), d = Math.floor((Date.now())/864e5), r = OMEGA_TAPE._.recs['BTCUSDT|' + d]; return { s, thr:r && r.thr }; });
  ok(big.s && big.s.buy > 0 && big.s.sell > 0, 'both sides are recorded from OKX', big); ok(big.thr > 0, 'the size of a large order is worked out from OKX when Binance gives no volume (' + big.thr + ')', big);
  // 2. it does not leave OKX every 15 minutes for a Binance that stays silent
  const n0 = W.binOpens.length; await W.go(60*70, 10); const tries = W.binOpens.length - n0; ok(tries >= 1 && tries <= 3, 'in 70 more minutes Binance is tried again ' + tries + ' times (1 to 3)');
  // 3. Binance comes back: it is used again
  W.bin = 'live'; t = await W.until(async () => { const c = await W.conn(); return c.state === 'live' && c.src === 1; }, 60*13, 20); ok(t, 'when Binance answers again it is used again (after ' + (t ? Math.round(t/60) : '—') + ' minutes)'); ok(!W.errs.length, 'no page errors', W.errs); await W.ctx.close();
  })(),
  // 4. neither answers
  (async () => { let W, t, s;
  W = await world({ bin:'silent', okx:'silent' }); await W.start(); await W.go(75); s = await W.stat(); ok(/Neither Binance nor OKX/i.test(s) && !/^Connecting/.test(s), 'neither answers: the card says that, not only “Connecting…”', s);
  const a = W.binOpens.length + W.okxOpens.length; await W.go(600); const c = W.binOpens.length + W.okxOpens.length - a; ok(c >= 4 && c <= 40, 'and it keeps trying at a calm pace (' + c + ' times in 10 minutes)');
  W.okx = 'live'; t = await W.until(onOkx(W), 200); ok(t, 'and records as soon as one answers (after ' + t + ' seconds)'); ok(!/Neither/.test(await W.stat()), 'and the warning goes'); await W.ctx.close();
  })(),
  // 5. OKX goes quiet on trades but still answers pings
  (async () => { let W, t, s;
  W = await world({ bin:'silent' }); await W.start(); await W.until(onOkx(W), 240); const k0 = W.okxOpens.length, b0 = W.binOpens.length; W.okx = 'silent'; await W.go(120); ok(W.okxOpens.length + W.binOpens.length > k0 + b0, 'a stream that answers pings but sends no trades is replaced'); await W.ctx.close();
  })(),
  // 6. healthy Binance: nothing changes
  (async () => { let W, t, s;
  W = await world({}); await W.start(); t = await W.until(async () => (await W.conn()).state === 'live', 40); await W.go(120); ok(t && (await W.conn()).src === 1 && W.binOpens.length === 1 && !W.okxOpens.length, 'with Binance answering it stays on Binance, one connection', { t, b:W.binOpens.length, o:W.okxOpens.length }); await W.ctx.close();
  })(),
  // 7. Home with one market read
  (async () => { let W, t, s;
  W = await world({}); await W.pg.goto('file://' + path.resolve(FILE)); await W.go(3); const pulse = n => W.pg.evaluate(n => { const K = ['BTCUSDT','ETHUSDT','SOLUSDT','XAUUSDT','XAGUSDT'], o = {}; for(let i=0; i<n; i++) o[K[i]] = { status:'READ', f:{ '1D':{ rsi:60 - i*5 }, '4H':{} } }; OMEGA_INTEL.states = () => o; OMEGA_HUB.render(); return document.getElementById('pulseCard').textContent; }, n);
  const p1 = await pulse(1), p5 = await pulse(5); ok(/Strongest by daily RSI: BTCUSDT 60\./.test(p1) && !/Weakest/.test(p1), 'one market read: no empty “Weakest”', p1); ok(/Strongest by daily RSI: BTCUSDT 60, ETHUSDT 55, SOLUSDT 50\. Weakest: XAGUSDT 40, XAUUSDT 45\./.test(p5), 'five read: both ends are listed', p5);
  await W.ctx.close();
  })(),
  ]);
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0); })();

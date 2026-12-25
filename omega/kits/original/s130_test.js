// v6.5.127: what the walk over the live pages showed (Dec 24). usage: HARNESS=<kit>/tools node s130_test.js <build>   (Playwright, pretend prices)
const fs = require('fs'), path = require('path'), T = process.env.HARNESS || path.join(__dirname, 'tools'), K = require(T + '/market.js'), L = require(T + '/livemock.js'), html = fs.readFileSync(process.argv[2], 'utf8');
let pass = 0, fail = 0; const ok = (c, m, x) => { if(c){ pass++; console.log('ok   ' + m); } else { fail++; console.log('FAIL ' + m + (x !== undefined ? ' — ' + JSON.stringify(x).slice(0, 900) : '')); } };
ok(Buffer.byteLength(html) < 2800000, 'the file stays under its size limit', Buffer.byteLength(html));
const SITE = 'https://omega-production-819457be.up.railway.app';
(async () => { const b = await require('playwright').chromium.launch(), ctx = await b.newContext({ viewport:{ width:360, height:780 }, isMobile:true, hasTouch:true }), errs = []; let spot = null;
  await ctx.addInitScript(() => { try{ localStorage.setItem('omega_tutorial_v1', '{"done":1}'); }catch(e){} }); await ctx.routeWebSocket(/.*/, () => {});
  await ctx.route('**/*', async r => { const u = new URL(r.request().url()), j = (x, s) => r.fulfill({ status:s || 200, contentType:'application/json', headers:{ 'access-control-allow-origin':'*' }, body:JSON.stringify(x) }); if(/^(blob|data):/.test(u.protocol)) return r.continue();
    if(u.origin === SITE){ if(u.pathname.startsWith('/live/')) return L.handle(r); if(u.pathname === '/omega-v6_5-47.html') return r.fulfill({ status:200, contentType:'text/html; charset=utf-8', body:html }); return j({}, 404); }
    if(spot && u.hostname === 'data-api.binance.vision' && /ticker\/price$/.test(u.pathname) && !u.searchParams.get('symbol')) return j(spot);
    const x = K.handle(u, Date.now()); return x === null ? r.abort() : j(x); });
  const pg = await ctx.newPage(); pg.on('pageerror', e => errs.push(String(e).slice(0, 200))); pg.on('dialog', d => d.dismiss().catch(() => {})); await pg.goto(SITE + '/omega-v6_5-47.html'); await pg.waitForTimeout(7000);

  // 1. the trading cost: the app's own order-book reading (saved in basis points) read back as a share of price
  const cost = await pg.evaluate(async () => { const B = OMEGA_BOOK, F = OMEGA_FEES, mk = (mid, bps) => { const h = mid*bps/2e4, bids = [], asks = []; for(let i = 0; i < 400; i++){ bids.push([String(mid - h - i*mid*2e-5), '50']); asks.push([String(mid + h + i*mid*2e-5), '50']); } return { bids, asks }; };
    const c = B.compute(mk(100, 1.6), null, Date.now()), wide = B.compute(mk(1, 30), null, Date.now()); const row = x => ({ t:Date.now(), mid:x.mid, spr:x.spreadBps });
    localStorage.setItem('omega_book_v1', JSON.stringify({ SOLUSDT:[row(c), row(c), row(c)], THINUSDT:[row(wide)] })); const t0 = Date.now; Date.now = () => t0() + 400e3; const m = F.measured('SOLUSDT'), th = F.measured('THINUSDT'), s = F.slipPct('SOLUSDT'), sth = F.slipPct('THINUSDT'), fee = F.feePct('taker'), hash = F.hash(); Date.now = t0;
    return { bps:c.spreadBps, m, th, s, sth, fee, hash, none:F.measured('NOPEUSDT') }; });
  ok(Math.abs(cost.bps - 1.6) < 0.05 && Math.abs(cost.m - 0.016) < 5e-4, 'a 1.6 basis point gap is 0.016% of the price, not 1.6%', cost); ok(cost.s === 0.01, 'half of it is under the usual allowance, so the allowance is used', cost.s);
  ok(Math.abs(cost.sth - 0.15) < 5e-3, 'a coin with a really wide gap (30 basis points) still costs more', cost); ok(2*(cost.fee + cost.s) < 0.15 && cost.none === null, 'Solana, in and out, costs about a tenth of a percent', 2*(cost.fee + cost.s)); ok(/bps/.test(cost.hash), 'results worked out with the old cost are worked out again', cost.hash);

  // 2. positioning nobody could read, and an order book that stops short
  const mr = await pg.evaluate(() => { const X = OMEGA_MREAD._, H = 36e5, NOW = Date.now(), n0 = Math.floor(NOW/H), kl = []; for(let k = 0; k < 500; k++){ const p = 100 + .8*Math.sin(k/9); kl.push([(n0 - 500 + k)*H, String(p), String(p + .3), String(p - .3), String(p + .05), '1000']); } const price = +kl[499][4], bk = step => { const d = { bids:[], asks:[] }; for(let i = 1; i <= 200; i++){ d.bids.push([String(price*(1 - i*step)), '20']); d.asks.push([String(price*(1 + i*step)), '10']); } return d; };
    const prem = f => ({ markPrice:String(price), indexPrice:String(price), lastFundingRate:f }), none = X.analyze('BTCUSDT', { kl }, NOW), calm = X.analyze('BTCUSDT', { kl, prem:prem('0.00005') }, NOW), shallow = X.analyze('BTCUSDT', { kl, prem:prem('0.00005'), depth:bk(1e-5) }, NOW), deep = X.analyze('BTCUSDT', { kl, prem:prem('0.00005'), depth:bk(12e-5) }, NOW);
    const oi = Array.from({ length:25 }, (_, i) => ({ sumOpenInterest:String(1000 + i), sumOpenInterestValue:'1e6' })), half = X.analyze('BTCUSDT', { kl, oi }, NOW), st = OMEGA_MREAD.state(), page = A => { st.reads.BTCUSDT = A; OMEGA_MREAD.render(); return document.getElementById('mreadBody').textContent; }; navigate('mread');
    return { none:none.crowd, calm:calm.crowd, half:half.read.join(' '), sb:shallow.book, sr:shallow.read.join(' '), db:deep.book, dr:deep.read.join(' '), pg:page(shallow) }; });
  ok(mr.none === null && mr.calm === 'balanced' && /Positioning:/.test(mr.half) && !/Neither side/.test(mr.half), 'no answer about positions is not called balanced; a read one still is', [mr.none, mr.calm]);
  ok(Math.abs(mr.sb.reach - .002) < 1e-4 && mr.sb['b0.005'] === null && mr.sb['b0.01'] === null && mr.sb.imb1 > .3 && /Order book within 0\.2%: bids/.test(mr.sr) && !/NaN|null|undefined/.test(mr.sr), 'a book read to 0.2% says 0.2%, and gives no number for 0.5%, 1% or 2%', [mr.sb, mr.sr.match(/Order book[^.]*\.[^.]*/)]);
  ok(mr.db['b0.01'] > 0 && mr.db['b0.02'] > 0 && mr.db['b0.02'] > mr.db['b0.01'] && /Order book within 1%/.test(mr.dr), 'a book read past 2% fills every band', mr.db); ok(/beyond this reading \(it reaches 0\.20%\)/.test(mr.pg), 'the page says where the reading ends', mr.pg.slice(0, 600));

  const cut = await pg.evaluate(() => [...document.querySelectorAll('#mreadBody .mr-tab td:nth-child(2)')].filter(t => /^[\d,.]+$/.test(t.innerText.trim()) && t.offsetWidth).filter(t => { const r = document.createRange(); r.selectNodeContents(t); return new Set([...r.getClientRects()].map(x => Math.round(x.top))).size > 1; }).map(t => t.innerText)); ok(!cut.length, 'no price is cut over two lines on a phone', cut);

  // 3. the bot against Bitcoin: a tie, a win, a loss
  const tr = await pg.evaluate(() => { const T = OMEGA_TRUTH, S = T.state(), base = (bot, btc) => { S.last = { bad:[], badR:[], jobs:[], reads:[], at:Date.now(), base:{ since:Date.now() - 864e5, bot, btc, beats:bot > btc }, stress:null }; T.render(); return document.getElementById('truthRgBody').textContent.match(/Level so far[^<.]*|So far the signals beat[^<.]*|So far simply holding BTC[^<.]*/g); }; return [base(0, 0), base(.02, .01), base(.01, .02)].map(x => (x || []).slice(-1)[0]); });
  ok(/^Level/.test(tr[0]) && /signals beat/.test(tr[1]) && /holding BTC did better/.test(tr[2]), 'level is called level; ahead and behind still read right', tr);

  // 4. the daily check of Binance's list
  const all = await pg.evaluate(() => OMEGA_MARKETS.all('crypto')); spot = all.filter(s => !/^XA[UG]USDT$/.test(s) && s !== 'DOGEUSDT').concat(Array.from({ length:120 }, (_, i) => 'FILL' + i + 'USDT')).map(s => ({ symbol:s, price:'1' }));
  const miss = await pg.evaluate(async () => (await OMEGA_MARKETS.verify(true)).missing); ok(all.includes('XAUUSDT') && miss.length === 1 && miss[0] === 'DOGEUSDT', 'gold and silver are not called retired; a coin that really left still is', miss);

  // 5. the Brain's card on a setup that price has finished
  const br = await pg.evaluate(() => { const C = window.CREED || window.OMEGA_CREED, keep = window.OMEGA_OVER, a = { verdict:'ready', direction:'long', levels:{ entry:100, stop:99, target:103, rr:3 }, gates:[], acceptance:{ at:1 } }, h = () => document.getElementById('creedBrainBody').innerText; let over, live; window.OMEGA_OVER = () => 'price already reached the target'; C.renderBrainVerdict(a); over = h(); window.OMEGA_OVER = () => null; try{ C.renderBrainVerdict(a); live = h(); }catch(e){ live = 'ERR ' + e.message; } window.OMEGA_OVER = keep; return { over, live }; });
  ok(/Nothing to decide: price already reached the target\./.test(br.over) && !/would/.test(br.over), 'a finished setup: the Brain says there is nothing to decide', br); ok(!/Nothing to decide/.test(br.live) && !/^ERR/.test(br.live), 'a live setup still gets its verdict', br.live);
  ok(!errs.length, 'no page errors', errs); await b.close(); console.log('\n' + pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0); })();

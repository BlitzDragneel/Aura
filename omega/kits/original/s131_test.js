// v6.5.128: what the walk over every live page showed (Dec 26). usage: HARNESS=<kit>/tools node s131_test.js <build>   (Playwright, pretend prices)
const fs = require('fs'), path = require('path'), T = process.env.HARNESS || path.join(__dirname, 'tools'), K = require(T + '/market.js'), L = require(T + '/livemock.js'), html = fs.readFileSync(process.argv[2], 'utf8');
let pass = 0, fail = 0; const ok = (c, m, x) => { if(c){ pass++; console.log('ok   ' + m); } else { fail++; console.log('FAIL ' + m + (x !== undefined ? ' — ' + JSON.stringify(x).slice(0, 900) : '')); } };
ok(Buffer.byteLength(html) < 2800000, 'the file stays under its size limit', Buffer.byteLength(html));
const SITE = 'https://omega-production-819457be.up.railway.app', H = 36e5;
(async () => { const b = await require('playwright').chromium.launch(), ctx = await b.newContext({ viewport:{ width:360, height:780 }, isMobile:true, hasTouch:true }), errs = [];
  await ctx.addInitScript(() => { try{ localStorage.setItem('omega_tutorial_v1', '{"done":1}'); }catch(e){} }); await ctx.routeWebSocket(/.*/, () => {});
  const lab = { signals:[{ symbol:'XAUUSD', side:'buy', setup:'S1', status:'closed', logged_ms:Date.now() - H, ref_price:4100, stop:4090, targets:[4110, 4120, 4130], outcome:'TP1', R_ladder:.5 }, { symbol:'BTCUSDT', side:'sell', setup:'S2', status:'running', logged_ms:Date.now() - H, ref_price:9, stop:10, targets:[8] }], tally:{}, contexts:{} };
  await ctx.route('**/*', async r => { const u = new URL(r.request().url()), j = (x, s) => r.fulfill({ status:s || 200, contentType:'application/json', headers:{ 'access-control-allow-origin':'*' }, body:JSON.stringify(x) }); if(/^(blob|data):/.test(u.protocol)) return r.continue();
    if(u.origin === SITE){ if(u.pathname.startsWith('/live/')) return L.handle(r); if(u.pathname === '/omega-v6_5-47.html') return r.fulfill({ status:200, contentType:'text/html; charset=utf-8', body:html }); return j({}, 404); }
    if(/siglab\/signals\.json$/.test(u.pathname)) return j(lab);
    const x = K.handle(u, Date.now()); return x === null ? r.abort() : j(x); });
  const pg = await ctx.newPage(); pg.on('pageerror', e => errs.push(String(e).slice(0, 200))); pg.on('dialog', d => d.dismiss().catch(() => {})); await pg.goto(SITE + '/omega-v6_5-47.html'); await pg.waitForTimeout(6000);

  // 1. the data check: jobs that waited while OMEGA was closed are not late feeds; jobs that wait while it is open are
  const dc = await pg.evaluate(H => { const T = OMEGA_TRUTH._, J = [{ id:'a', every:H }, { id:'b', every:H }, { id:'c', every:H }], now = Date.now(), st = { a:{ last:now - 20*H, result:'ok' }, b:{ last:now - .5*H, result:'ok' }, c:{ last:now - 20*H, result:'Problem: no answer' } }, s = since => T.jobsCheck(J, st, now, since).map(x => x.status); return { just:s(now - 6e4), long:s(now - 3*H), old:s(undefined) }; }, H);
  ok(dc.just.join() === 'catching up,fresh,failing', 'opened a minute ago: a job due while OMEGA was closed is catching up, and one that failed still says so', dc.just);
  ok(dc.long.join() === 'overdue,fresh,failing' && dc.old.join() === 'overdue,fresh,failing', 'open for three hours and still not run: overdue, as before', dc);
  const card = await pg.evaluate(() => { const S = OMEGA_TRUTH.state(), keep = S.last; S.last = { at:Date.now(), jobs:[{ id:'a', label:'A', status:'catching up' }, { id:'b', label:'B', status:'fresh' }], reads:[], bad:[], badR:[], base:null, stress:null }; OMEGA_TRUTH.render(); const t = document.body.textContent.match(/Everything checked is live[^]*?Checked/); S.last = keep; return t && t[0]; });
  ok(/1 catching up: OMEGA was closed when due\./.test(card || '') && !/problem/.test(card || ''), 'the card says so in words, with no problem counted', card);

  // 2. the Signal Lab shows TP1 to TP3, only those there are
  await pg.evaluate(() => navigate('desks')); await pg.waitForTimeout(2500); const sl = await pg.evaluate(() => (document.getElementById('sigLabBody') || {}).innerText || '');
  ok(/stop 4090 · TP1 4110 · TP2 4120 · TP3 4130/.test(sl), 'a Signal Lab trade shows its stop and three targets', sl.slice(0, 900)); ok(/stop 10 · TP1 8/.test(sl) && !/TP5|TP2 (undefined|·|$)/m.test(sl), 'a trade with one target shows one', sl.slice(0, 900));

  // 3. Market Read never names a level twice
  const mp = await pg.evaluate(() => { const X = OMEGA_MREAD._, H = 36e5, NOW = Date.now(), n0 = Math.floor(NOW/H); let bad = [], many = 0; for(let q = 0; q < 24; q++){ const kl = []; for(let k = 0; k < 500; k++){ const p = 100 + (1 + q/9)*Math.sin((k + q*3)/(5 + q)); kl.push([(n0 - 500 + k)*H, String(p), String(p + .3), String(p - .3), String(p + .05), '1000']); } const A = X.analyze('BTCUSDT', { kl }, NOW); A.pools.forEach(p => { if(!p.also || !p.also.length) return; many++; if(p.also.includes(p.label)) bad.push([p.label, p.also]); }); } return { bad, many }; });
  ok(mp.many > 5 && !mp.bad.length, 'joined levels list the other names, never their own', mp);

  // 4. main buttons are big enough for a thumb
  const btn = []; for(const [p, q] of [['flow', '#flowRead'], ['intel', '#intelScan'], ['brain', '#rzGo'], ['radar', '#radarStart'], ['academy', '.ac-buy']]){ await pg.evaluate(p => navigate(p), p); await pg.waitForTimeout(700); btn.push(await pg.evaluate(q => { const e = document.querySelector(q), r = e && e.getBoundingClientRect(); return [q, r && Math.round(r.height), r && Math.round(r.right) <= innerWidth, document.documentElement.scrollWidth <= innerWidth]; }, q)); }
  ok(btn.every(x => x[1] >= 40 && x[2] && x[3]), 'the main buttons are at least 40 px high and on the screen', btn);

  // 5. words
  ok(!/This week’s high-impact releases only/.test(html) && !/configured in the card above/.test(html), 'two wrong sentences are gone');
  ok(!errs.length, 'no page errors', errs); await b.close(); console.log('\n' + pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0); })();

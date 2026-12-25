/* Read-only synthetic audit of the current OMEGA Risk Guard/Growth Bot.
Run from repository root: node edges/lead/astra_rguard_regression_audit.cjs
This intentionally tests reproduction of defects, not a repaired production engine.
No browser localStorage, network, signals, or real trading data is accessed. */
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const versions=['omega/apps/omega-v6_5-47.html','omega/apps/omega-prime.html'];
function extract(s,from,to){const i=s.indexOf(from),j=s.indexOf(to,i+1);assert(i>=0&&j>i,from);return s.slice(i,j)}
function load(file){const s=fs.readFileSync(file,'utf8'),ctx={window:{}};const rules=extract(s,'var RULES = { risk0:','var ui = { msg:');const limits=extract(s,'function day(ms){','function sources(){');const clean=limits.slice(limits.indexOf('function day(ms){'));const step=extract(s,'function step(A, list, nowMs){','function stats(A){');const pre=extract(s,'function preCheck(M, entry, stop, size, nowMs){','function logTrade(M, t){');const usd="function usd(x){return '$'+Math.abs(x).toFixed(2)}";vm.runInNewContext('var H=3600e3;'+rules+usd+clean+step+pre+';window.api={newAcct,step,limits,preCheck,RULES};',ctx);return ctx.window.api}
const zero=1700000000000;
for(const path of versions){const {newAcct,step,preCheck,RULES}=load(path);function fresh(){const a=newAcct(100);return step(a,[],zero)}
 const tight=fresh();step(tight,[{key:'x',src:'plan',sym:'DEMO',side:'long',closed:false,stopPct:.001},{key:'y',src:'plan',sym:'DEMO2',side:'long',closed:false,stopPct:.003}],zero+1000);
 const gross=tight.open.reduce((a,x)=>a+x.notional,0);assert(gross>tight.eq); assert.equal(tight.open.length,2);
 const recovery=fresh();step(recovery,[{key:'late',src:'plan',sym:'DEMO',side:'long',closed:true,R:2}],zero+1000);assert.equal(recovery.closed.length,1);assert.equal(recovery.eq,101);
 const missing=fresh();step(missing,[{key:'lost',src:'plan',sym:'DEMO',side:'long',closed:false,stopPct:.02}],zero+1000);step(missing,[],zero+8*864e5);assert.equal(missing.closed.length,1);assert.equal(missing.closed[0].pnl,0);assert.equal(missing.nClean,1);
 const unreadable=fresh();step(unreadable,[{key:'bad',src:'plan',sym:'DEMO',side:'long',closed:false,stopPct:.02}],zero+1000);step(unreadable,[{key:'bad',src:'plan',sym:'DEMO',side:'long',closed:true,R:'not-a-number'}],zero+2000);assert.equal(unreadable.closed.length,1);assert.equal(unreadable.closed[0].pnl,0);assert.equal(unreadable.nClean,1);
 const side=preCheck(fresh(),100,101,10,zero);assert(side.ok); // wrong-side long stop accepted; direction absent from checker signature
 const cost=preCheck(fresh(),100,99,50,zero);assert(cost.ok);assert(cost.risk+50*RULES.fee>100*RULES.risk0);
 const tolerance=preCheck(fresh(),100,99,52,zero);assert(tolerance.ok);assert(tolerance.risk>100*RULES.risk0);
 console.log(JSON.stringify({path,syntheticOnly:true,combinedNotional:gross,equity:tight.eq,retroactiveClosedProfit:recovery.eq-100,missingSourceBookedPnl:missing.closed[0].pnl,missingSourceCleanTrades:missing.nClean,malformedOutcomeBookedPnl:unreadable.closed[0].pnl,wrongSideLongStopPassed:side.ok,stopRisk:cost.risk,feeAdjustedRisk:cost.risk+50*RULES.fee,riskBudget:100*RULES.risk0,overBudgetButPassed:tolerance.risk}));
}

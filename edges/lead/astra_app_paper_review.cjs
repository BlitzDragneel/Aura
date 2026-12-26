// Independent synthetic review of claude/app-paper-fixes 6702dbdb4c597bcb42ea570a2cccfc318915da3f.
// No live data, no order actions. Run from checkout with exact files of that commit.
const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
const ex=(s,a,b)=>{const i=s.indexOf(a),j=s.indexOf(b,i+1);assert(i>=0&&j>i,a);return s.slice(i,j)};
for(const p of ['omega/apps/omega-v6_5-47.html','omega/apps/omega-prime.html']){
 const s=fs.readFileSync(p,'utf8'),ctx={window:{}};
 vm.runInNewContext('var H=3600e3;'+ex(s,'var RULES = { risk0:','var ui = { msg:')+"function usd(x){return '$'+Math.abs(x).toFixed(2)}"+ex(s,'function day(ms){','function usd(x)')+ex(s,'function newAcct(eq)','function sources(){')+ex(s,'function step(A, list, nowMs){','function runBot()')+ex(s,'function preCheck(M,','function logTrade(M, t){')+';window.api={newAcct,step,stats,preCheck}',ctx);
 const {newAcct,step,stats,preCheck}=ctx.window.api,z=17e11,f=()=>step(newAcct(100),[],z);
 // Unrecognized direction bypasses direction gate; below-minimum result says inside rules.
 const side=preCheck(f(),100,101,10,z,'LONG');assert(side.ok);
 const minimum=preCheck(f(),100,99,1,z,'long');assert(minimum.ok&&minimum.msgs.some(x=>x.startsWith('Inside the rules'))&&minimum.msgs.some(x=>x.includes('minimum order')));
 const infinity=preCheck(f(),Infinity,99,10,z,'long');assert(infinity.ok&&Number.isNaN(infinity.risk));
 for(const R of [' ',false,[]]){const a=f();step(a,[{key:'x',src:'plan',sym:'D',side:'long',closed:false,stopPct:.02}],z+1);step(a,[{key:'x',src:'plan',sym:'D',side:'long',closed:true,R}],z+2);assert(!a.closed[0].unknown&&a.nClean===1&&stats(a).n===1);}
 // Recovery preserves old E17 estimand but weekly grouping uses polling clock, not verified source exit.
 const a=f();step(a,[{key:'late',src:'plan',sym:'D',side:'long',closed:true,R:2,exitAt:z-864e5}],z+1);assert(a.closed[0].late&&a.closed[0].at===z+1);
 console.log(p,'residual input/time cases reproduced');
}
const s=fs.readFileSync('omega/apps/omega-v6_5-47.html','utf8');
const c={};vm.runInNewContext(s.match(/var RULE = \{ k:3, vk:3, lk:0\.6, hold:12,[^\n]+\};/)[0]+ex(s,'function lastIdx(c)','function hourlyPnl(D')+';go=settle;cost=RULE.cost',c);
const d={h0:0,syms:['S'],o:[[100,100,120,null,100]],c:[[100,100,120,null,null]],F:[[0,0,0,0,0]]};
const t=c.go(d,{sym:'S',t:0,e:1,x:3});assert(t.status==='closed'&&t.xs===2&&t.exit===120);
// Missing target hour between two observed hours: exit uses prior observation but labels target hour.
d.c[0][4]=100;const u=c.go(d,{sym:'S',t:0,e:1,x:3});assert(u.status==='closed'&&u.xs===3&&u.exit===120);
console.log('Climax target-hour missing closes early or marks wrong exit hour; unknown versus confirmed delisting not separated.');

// run from the repo root: node omega/tests/paper_accounts.test.cjs
const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
const ex=(s,a,b)=>{const i=s.indexOf(a),j=s.indexOf(b,i+1);assert(i>=0&&j>i,a);return s.slice(i,j)};
for(const p of ['omega/apps/omega-v6_5-47.html','omega/apps/omega-prime.html']){const s=fs.readFileSync(p,'utf8'),ctx={window:{}};
 vm.runInNewContext('var H=3600e3;'+ex(s,'var RULES = { risk0:','var ui = { msg:')+"function usd(x){return '$'+Math.abs(x).toFixed(2)}"+ex(s,'function day(ms){','function usd(x)')+ex(s,'function newAcct(eq)','function sources(){')+ex(s,'function step(A, list, nowMs){','function runBot()')+ex(s,'function preCheck(M,','function logTrade(M, t){')+';window.api={newAcct,step,stats,preCheck}',ctx);
 const {newAcct,step,stats,preCheck}=ctx.window.api,z=17e11,f=()=>step(newAcct(100),[],z),near=(a,b)=>assert(Math.abs(a-b)<1e-9,a+' '+b);
 let a=f();step(a,[{key:'l',src:'plan',sym:'D',side:'long',closed:true,R:2}],z+1);assert(a.closed[0].late===true);near(a.eq,101);assert.equal(stats(a).late,1);
 a=f();step(a,[{key:'x',src:'plan',sym:'D',side:'long',closed:false,stopPct:.02}],z+1);step(a,[],z+6*864e5);assert.equal(a.open.length,1);step(a,[],z+8*864e5);assert(a.closed[0].unknown);assert.equal(a.nClean,0);assert.equal(stats(a).n,0);assert.equal(stats(a).unknown,1);near(a.eq,100);
 for(const R of ['bad',null,undefined,'',NaN]){a=f();step(a,[{key:'b',src:'plan',sym:'D',side:'long',closed:false,stopPct:.02}],z+1);step(a,[{key:'b',src:'plan',sym:'D',side:'long',closed:true,R}],z+2);assert(a.closed[0].unknown);assert.equal(a.nClean,0)}
 a=f();step(a,[{key:'o',src:'plan',sym:'D',side:'long',closed:false,stopPct:.02}],z+1);step(a,[{key:'o',src:'plan',sym:'D',side:'long',closed:true,R:0}],z+2);assert(!a.closed[0].unknown&&!a.closed[0].late);assert.equal(a.nClean,1);
 a=f();step(a,[{key:'c',src:'climax',sym:'D',side:'long',closed:false}],z+1);step(a,[{key:'c',src:'climax',sym:'D',side:'long',closed:true,net:.02}],z+2);near(a.eq,100.1);
 assert(!preCheck(f(),100,101,10,z,'long').ok);assert(!preCheck(f(),100,99,10,z,'short').ok);assert(preCheck(f(),100,99,10,z,'long').ok);assert(preCheck(f(),100,101,10,z,'short').ok);
 assert(!preCheck(f(),100,99,50,z,'long').ok);assert(!preCheck(f(),100,99,52,z,'long').ok);const m=preCheck(f(),100,99,10,z,'long').maxSize;assert(preCheck(f(),100,99,m,z,'long').ok&&m>46&&m<46.3);
 // old journals without the new fields still count as before
 const old=f();old.closed=[{key:'q',src:'plan',sym:'D',side:'long',pnl:1,at:z}];assert.equal(stats(old).n,1);assert.equal(stats(old).unknown,0);console.log(p,'PASS')}
const s=fs.readFileSync('omega/apps/omega-v6_5-47.html','utf8');const mp=s.match(/\.map\((function\(tr\)\{ tr\.t \+= D\.h0;[^}]*\})\)/)[1],bk=s.match(/\.map\((function\(tr\)\{ return Object\.assign\(\{\}, tr, \{ t:tr\.t - D\.h0[^}]*\}\); \})\)/)[1];
const c={D:{h0:500000}};vm.runInNewContext('go=t=>('+bk+')(('+mp+')(t));old='+bk,c);assert.equal(c.go({t:0,e:1,x:3,xs:3}).xs,3);assert.equal(c.go({t:0,e:1,x:3}).xs,null);assert.equal(c.old({t:500000,e:500001,x:500003,xs:3}).xs,null);{const r=s.match(/var RULE = \{ k:3, vk:3, lk:0\.6, hold:12,[^\n]+\};/)[0],b=s.indexOf('function lastIdx(c)'),q={};vm.runInNewContext(r+s.slice(b,s.indexOf('function hourlyPnl(D',b))+';go=settle;cost=RULE.cost',q);
 // bought at 100, 100 then 120 then 96: held it is -4%, the hourly sum says 0; both are kept
 const x=q.go({h0:0,syms:['S'],o:[[100,100,120,96]],c:[[100,100,120,96]],F:[[0,0,0,0]]},{sym:'S',t:0,e:1,x:3});assert(Math.abs(x.netHold+.04+2*q.cost)<1e-12&&Math.abs(x.net+2*q.cost)<1e-12)}
console.log('climax hours PASS');
// every inline script still parses
for(const p of ['omega/apps/omega-v6_5-47.html','omega/apps/omega-prime.html']){let n=0;for(const m of fs.readFileSync(p,'utf8').matchAll(/<script(?![^>]*(?:src=|type=))[^>]*>([\s\S]*?)<\/script>/g)){new vm.Script(m[1]);n++}console.log(p,n,'scripts parse')}

/* Exact source synthetic audit, no market data. Run from Aura repo root. */
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const path='omega/apps/omega-v6_5-47.html',s=fs.readFileSync(path,'utf8');
const begin=s.indexOf('function lastIdx(c)'), end=s.indexOf('function marketPnl(D',begin);assert(begin>=0&&end>begin);
const rule=s.match(/var RULE = \{ k:3, vk:3, lk:0\.6, hold:12,[^\n]+\};/)[0];
const map=s.match(/\.map\(function\(tr\)\{ tr\.t \+= D\.h0; tr\.e \+= D\.h0; tr\.x \+= D\.h0; return tr; \}\)/)[0];
const back=s.match(/\.map\(function\(tr\)\{ return Object\.assign\(\{\}, tr, \{ t:tr\.t - D\.h0, e:tr\.e - D\.h0, x:tr\.x - D\.h0, xs: tr\.xs != null \? tr\.xs - D\.h0 : null \}\); \}\)/)[0];
const ctx={};vm.runInNewContext(rule+'\n'+s.slice(begin,end)+'\nthis.calc={settle,hourlyPnl,RULE};this.absolute=(D,tr)=>[tr]'+map+'[0];this.local=(D,tr)=>[tr]'+back+'[0];',ctx);
const {calc,absolute,local}=ctx;const D={h0:500000,syms:['SYNTH'],o:[[100,100,120,96]],c:[[100,100,120,96]],F:[[0,0,0,0]]};const tr=calc.settle(D,{sym:'SYNTH',t:0,e:1,x:3});assert.equal(tr.status,'closed');const actualHold=tr.exit/tr.entry-1;assert(Math.abs(actualHold+.04)<1e-12);assert(Math.abs(tr.ret)<1e-12);
const mapped=absolute(D,{...tr});assert.equal(mapped.xs,3);assert.equal(mapped.x,500003);const reverted=local(D,mapped);assert.equal(reverted.xs,-499997);
const correct=calc.hourlyPnl(D,[tr],0,10),wrong=calc.hourlyPnl(D,[reverted],0,10);assert(Object.keys(correct).length>Object.keys(wrong).length);
console.log(JSON.stringify({syntheticOnly:true,path,actualFixedUnitHoldGross:actualHold,reportedSumHourlyGross:tr.ret,storedAbsoluteExit:mapped.x,storedExitIndex:mapped.xs,convertedBackExitIndex:reverted.xs,expectedExitIndex:tr.xs,correctHourlyKeys:Object.keys(correct),wrongHourlyKeys:Object.keys(wrong),note:'If an already-closed recovered trade bypasses subsequent settlement loop, xs stays relative; this is separate from any actual-market edge score. Summed hourly returns correspond to a different fixed-notional policy than buy-and-hold fixed units.'}));

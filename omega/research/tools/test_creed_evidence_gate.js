// Run: node omega/research/tools/test_creed_evidence_gate.js [app path]
// Source-extracted actual browser functions, deterministic fixtures, no network.
const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
const src=fs.readFileSync(process.argv[2]||'omega/apps/omega-v6_5-47.html','utf8');
const old=process.env.EXPECT_OLD==='1';
function section(a,b){let i=src.indexOf(a),j=src.indexOf(b,i+a.length);assert(i>=0&&j>i,a);return src.slice(i,j)}
const functions=[
section('  function norm(s){','  function gather(sym){'),
section('  function gather(sym){','  // ═══ v2: epistemic labels'),
section('  function outcome(sym, r, g, au){','  // Confidence in separate parts'),
section('  function botTickInner(){','  function startBot(){'),
...(!old?[section('  function creedEligiblePaperBars(','  function trackSignal(a){')]:[]),
section('  function resolveSignals(){','  function renderSignals(){'),
section('  function resolveRejected(){','  function ')
].join('\n');
const t=Date.UTC(2026,11,20,0,0), step=900000;
let count=0;
function check(label,f){f();count++;console.log('PASS',label)}
function makeContext({dir='long',stage='TRIGGERED',hasSignal=false,hasDesk=true,hasRadar=true,now=t+step*4,placed=t+step+1000,expires=t+step*3,bars=[],ready=false}={}){
  const logs=[], records=[], map=new Map(), levels=dir==='long'?{entry:100,stop:95,target:110,rr:2}:{entry:100,stop:105,target:90,rr:2};
  const a={verdict:stage==='TRIGGERED'?'ready':'armed',direction:dir,levels,acceptance:{at:1}};
  class FixedDate extends Date{static now(){return now;} constructor(...x){super(...(x.length?x:[now]));}}
  const window={OMEGA_OVER:()=>null};
  if(hasRadar)window.OMEGA_RADAR={states:()=>({BTCUSDT:{creed:{direction:dir,levels},level:stage}}),analogues:()=>({n:30,wins:20,R:15,level:'test',tier:'in-sample'})};
  if(hasDesk)window.OMEGA_CREED={slots:()=>[{symbol:'BTCUSDT'}],snapshot:()=>({a,m15:bars})};
  if(hasSignal)window.OMEGA_SIGNALS={active:()=>[{sym:'BTCUSDT',dir:'short',entry:120,stop:130}]};
  const pos={dir,entry:100,stop:levels.stop,target:levels.target,origStop:levels.stop,rr:2,riskDist:5,symbol:'BTCUSDT',ts:placed};
  const c={window, Date:FixedDate, Number, Math, JSON, isFinite, console, localStorage:{getItem:k=>map.get(k),setItem:(k,v)=>map.set(k,v)}, bot:{dayKey:'2026-12-20',dayCount:0,pending:{pos:{...pos},placedBar:t/1000,placedAt:placed,expires},pos:null},
    S:{m15:bars,sym:'BTCUSDT',err:null,a:ready?a:null},botLog:x=>logs.push(x),botStatus:x=>logs.push(x),run:()=>Promise.resolve(),el:()=>null,lsSet:()=>{},BOT_KEY:'bot',renderBotOpen:()=>{},px:String,botManageOpen:()=>true,stopBot:()=>{},notify:()=>{},SFX:'',symbolNow:()=> 'BTCUSDT',
    pendingSignals:[{...pos}],pendingRejected:[{...pos}],SIG_KEY:'sig',REJ_KEY:'rej',pendingFits:()=>true,barsSince:()=>bars,walkExit:()=>null,methodBeAtR:()=>1,tieredR:()=>0,tierRec:()=>({}),renderSignals:()=>{},renderCreedTrades:()=>{},journalEntryIsSane:()=>null,creedJournalAdd:x=>records.push(x),orNull:x=>x,fmt:String,sweptLabel:String};
  vm.createContext(c);vm.runInContext(functions,c);return {c,logs,records}
}
const bar=(n,{l=99,h=105,partial=false}={})=>({time:(t+step*n)/1000,l,h,o:100,c:100,partial});
async function main(){
  for(const d of ['long','short']){
    const {c}=makeContext({dir:d});
    check('duplicate CREED '+d+' scanner/desk/analogue cannot create vote or levels',()=>{
      const g=c.gather('BTCUSDT'),r=c.reason('BTCUSDT'); assert.equal(g.ev.filter(e=>e.dir).length,old?3:0);assert.equal(g.levels!=null,old);assert.equal(r.thesis,old?d:null);assert.equal(r.decision.startsWith('Lean'),old);
      if(!old)assert.equal(c.outcome('BTCUSDT',r,g,{freshFacts:0}).code,'WAIT')
    });
    check('armed CREED '+d+' is research only',()=>{let {c}=makeContext({dir:d,stage:'DEVELOPING'});assert.equal(c.reason('BTCUSDT').thesis,old?d:null)});
  }
  check('one independent OMEGA signal is not overridden by CREED',()=>{let {c}=makeContext({hasSignal:true});let r=c.reason('BTCUSDT'),g=c.gather('BTCUSDT');assert.equal(r.thesis,old?'long':'short');assert.equal(g.levels.from,old?'CREED desk':'OMEGA signal')});
  const b=bar(1); // opened before order creation, despite its timestamp following the previous closed bar
  let {c}=makeContext({bars:[b],now:t+step*3});
  await c.botTickInner();
  check('mid-bar paper limit placement cannot backfill',()=>assert.equal(!!c.bot.pos,old));
  ({c}=makeContext({bars:[bar(3)],now:t+step*5}));
  await c.botTickInner();
  check('expired order cannot fill beyond deadline',()=>assert.equal(!!c.bot.pos,old));
  ({c}=makeContext({bars:[bar(2)],now:t+step*3}));
  await c.botTickInner();
  check('valid fully closed post-order pre-deadline bar fills',()=>{assert(c.bot.pos);if(!old){assert.equal(c.bot.pos.issuedAt,t+step+1000);assert.equal(c.bot.pos.fillBarOpenAt,t+step*2);assert.equal(c.bot.pos.filledAt,t+step*3);assert.match(c.bot.pos.fillTimePrecision,/not exact/)}});
  ({c}=makeContext({bars:[bar(2,{partial:true})],now:t+step*2+5000}));
  await c.botTickInner();
  check('partial/open candle never proves paper fill',()=>assert.equal(!!c.bot.pos,old));
  if(!old)check('missing order clock fails closed',()=>assert.equal(c.creedEligiblePaperBars([bar(2)],null,t+step*3,t+step*3).length,0));
  for(const resolver of ['resolveSignals','resolveRejected']){
    const k=resolver==='resolveSignals'?'pendingSignals':'pendingRejected';
    ({c}=makeContext({bars:[bar(100)],now:t+step*102}));
    c[resolver]();check(resolver+' expired entry cannot backfill',()=>assert.equal(old?!!c[k][0].fillAt:c[k].length===0,true));
    ({c}=makeContext({bars:[bar(2)],now:t+step*3}));
    c[resolver]();check(resolver+' valid prospective fill',()=>{assert(c[k][0]);assert.equal(c[k][0].fillAt,old?t+step*2:t+step*3)});
  }
  console.log(count+' checks passed ('+(old?'expected original counterexamples':'patched')+')');
}
main().catch(e=>{console.error(e);process.exit(1)});

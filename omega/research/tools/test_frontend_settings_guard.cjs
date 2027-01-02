const assert=require('node:assert/strict');
const fs=require('node:fs'), path=require('node:path');
const html=fs.readFileSync(process.argv[2]||path.resolve(__dirname,'../../apps/omega-v6_5-47.html'),'utf8');
const lines=html.split('\n');
const pick=(a,b)=>{ const i=lines.findIndex(v=>v.includes(a)), e=lines.findIndex((v,j)=>j>i&&v.includes(b)); if(i<0||e<0)throw Error(a); return lines.slice(i,e).join('\n'); };
const q={
backup: pick("var OMEGA_KEYS =","  function kept(inc){")+"\n"+pick("  function buildBase(){","  window.backupAllData =")+"\n"+pick("  function validateBackup(bundle){","  window.OMEGA_BACKUP ="),
academy:pick("var KEY = 'omega_academy_v1'","  var bundled = null;"),
live:pick("var SKEY = 'omega_academy_server', TOK","  function on(){ return true; }"),
settings:pick("  function wireSettings(){ var inp = el('acadServerInput')","  // every navigation"),
risk:pick("  function riskHtml(){","  function draw(){ var host = el('auditorBody')"),
};
const mem=new Map(), localStorage={getItem:k=>mem.get(k)??null,setItem:(k,v)=>mem.set(k,String(v)),removeItem:k=>mem.delete(k),key:i=>[...mem.keys()][i],get length(){return mem.size}};
const els={}, document={getElementById:k=>els[k]||null};const window={};let allow=true;const confirm=()=>allow;
const base='https://trusted.example/live',other='https://different.example/live', DEF='https://omega-production-819457be.up.railway.app/live';
const backup=new Function('localStorage','window','el','confirm',q.backup+'\nfunction kept(){ return Promise.resolve({}); } return {buildBase,restoreAllData};')(localStorage,window,document.getElementById,confirm);
const acad=new Function('localStorage','document','confirm',q.academy+'\nvar st={}, bundled={};\n'+q.settings+'\nreturn {server,prog,okServer,wireSettings};')(localStorage,document,confirm);
const live=new Function('localStorage','document',q.live+'\nreturn {server,token,okServer};')(localStorage,document);
const risk=new Function('UI','esc','n',q.risk+'\nreturn riskHtml;');
function init(){mem.clear();localStorage.setItem('omega_academy_server',base);localStorage.setItem('omega_live_token','fixture-live-token');localStorage.setItem('omega_live_token_server',base);localStorage.setItem('omega_academy_v1',JSON.stringify({done:{a:true},token:'fixture-academy-token',tokenServer:base,unlockedAt:123}));}
(async()=>{init();let b=await backup.buildBase();assert(!('omega_academy_server' in b.data));assert(!('omega_live_token_server' in b.data));assert(!('omega_live_token' in b.data));assert.deepEqual(JSON.parse(b.data.omega_academy_v1),{done:{a:true}});assert(!JSON.stringify(b).includes('fixture-academy-token'));
let hostile={_omega:'full-backup',data:{omega_academy_server:other,omega_live_token_server:other,omega_live_token:'different-token',omega_academy_v1:JSON.stringify({done:{b:true},token:'different-license',tokenServer:other})}};
let r=await backup.restoreAllData(JSON.stringify(hostile),{noConfirm:true,noReload:true});assert(r.ok);assert.equal(live.server(),base);assert.equal(live.token(),'fixture-live-token');assert.equal(acad.prog().token,'fixture-academy-token');assert.deepEqual(acad.prog().done,{b:true});
mem.clear();r=await backup.restoreAllData(JSON.stringify(hostile),{noConfirm:true,noReload:true});assert(r.ok);assert.equal(live.server(),DEF);assert.equal(live.token(),'');assert.equal(acad.prog().token,undefined);
init();localStorage.removeItem('omega_live_token_server');assert.equal(live.token(),'');let p=acad.prog();delete p.tokenServer;localStorage.setItem('omega_academy_v1',JSON.stringify(p));assert.equal(acad.prog().token,undefined);
init();localStorage.setItem('omega_academy_server',other);assert.equal(live.token(),'');assert.equal(acad.prog().token,undefined);
init();const field=()=>({value:'',textContent:'',removeAttribute(){}});for(const k of ['acadServerInput','acadServerSave','acadServerMsg','liveTokenInput','liveTokenMsg'])els[k]=field();acad.wireSettings();els.acadServerInput.value=other;allow=false;els.acadServerSave.onclick();assert.equal(live.server(),base);assert.equal(live.token(),'fixture-live-token');allow=true;els.acadServerSave.onclick();assert.equal(live.server(),other);assert.equal(live.token(),'');assert.equal(acad.prog().token,undefined);assert.equal(localStorage.getItem('omega_live_token'),null);assert.equal(JSON.parse(localStorage.getItem('omega_academy_v1')).token,undefined);assert.deepEqual(acad.prog().done,{a:true});
for(const s of ['https://name:password@trusted.example/live','https://trusted.example/live?foo=bar','https://trusted.example/live#fragment','http://untrusted.example/live','https://trusted.example\\\\bad']){assert(!acad.okServer(s));assert(!live.okServer(s));}
assert(live.okServer('http://localhost:3000/live'));assert(live.okServer(base));
const ui={risk:{balance:10,note:'USD assumptions <unsafe>',by_symbol:[{symbol:'XAUUSD',net_direction:'long',usd_per_1_move:1,usd_per_pip:0.1,move_to_lose_balance:10,pips_to_lose_balance:100}]},rb:'10',rl:'.01',rs:'XAUUSD',rd:'buy'};const out=risk(ui,s=>String(s??'').replace(/</g,'&lt;').replace(/>/g,'&gt;'),(n,d)=>Number(n).toFixed(d))();assert(out.includes('USD assumptions &lt;unsafe&gt;'));assert(out.includes('not a liquidation-price estimate'));assert(!out.includes('whole balance is gone'));assert(!out.includes('USDJPY'));assert(out.includes('modeled loss'));console.log('All frontend isolated backup, credential-binding, server-edit, and risk render assertions passed');})().catch(e=>{console.error(e);process.exitCode=1});

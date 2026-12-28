/* Read-only research ledger inventory. Usage:
   node research_ledger_audit.cjs registry.jsonl attempts.jsonl
   Strict malformed numeric values are retained as null + flagged only for counting.
   No test is promoted; ledger counts are not number of independent hypotheses. */
const fs = require('node:fs'), assert = require('node:assert/strict');
const lines=s=>s.trim().split(/\r?\n/).filter(Boolean);
const count=(xs,fn)=>xs.reduce((a,x)=>(a[fn(x)]=(a[fn(x)]??0)+1,a),Object.create(null));
const uniq=xs=>new Set(xs).size;
function parseAttempt(s) {
  try{return {r:JSON.parse(s),invalid:false};}
  catch(original) {
    // Token replacement only outside JSON strings; do not coerce numeric strings or malformed structure.
    const neutral=s.replace(/"(?:\\.|[^"\\])*"|(?<![\w])(?:NaN|-?Infinity)(?![\w])/g, v=>v.startsWith('"')?v:'null');
    if (neutral===s) throw original;
    return {r:JSON.parse(neutral),invalid:true};
  }
}
function audit(registry,attempts) {
  const reg=lines(registry).map(JSON.parse), raw=lines(attempts), a=raw.map(parseAttempt);
  assert(reg.every(r=>typeof r.plan==='string'&&typeof r.md5==='string'));
  assert(a.every(({r})=>typeof r.plan==='string'&&typeof r.name==='string'));
  const hashes=new Set(reg.map(r=>r.md5)), refs=new Set(a.map(x=>x.r.plan));
  const groups=new Map();
  for (const {r} of a) {
    const k=JSON.stringify([r.plan,r.name,r.period??null]);
    if(!groups.has(k))groups.set(k,[]);
    groups.get(k).push(JSON.stringify(r));
  }
  const repeated=[...groups.values()].filter(g=>g.length>1);
  const pass=a.filter(x=>x.r.PASS===true);
  return {
    registry_rows:reg.length,unique_registry_paths:uniq(reg.map(r=>r.plan)),unique_registry_hashes:hashes.size,
    attempt_rows:a.length,invalid_strict_json:a.filter(x=>x.invalid).length,
    unique_exact_attempt_lines:uniq(raw),unique_plan_name_period_tuples:groups.size,
    repeated_tuples:repeated.length,repeated_tuples_distinct_records:repeated.filter(g=>uniq(g)>1).length,
    unmatched_registry_refs:[...refs].filter(r=>!hashes.has(r)),
    unmatched_attempt_rows:a.filter(x=>!hashes.has(x.r.plan)).length,
    matched_registry_hashes:[...refs].filter(r=>hashes.has(r)).length,
    registered_hashes_without_exact_attempt:[...hashes].filter(r=>!refs.has(r)).length,
    period_labels:count(a,x=>String(x.r.period??'(missing)')),
    explicit_pass_values:count(a.filter(x=>Object.hasOwn(x.r,'PASS')),x=>JSON.stringify(x.r.PASS)),
    true_pass_unique_tuples:uniq(pass.map(x=>JSON.stringify([x.r.plan,x.r.name,x.r.period??null]))),
    warning:'Aliases, reruns, diagnostics and overlapping windows do not count as independent trials.'
  };
}
if(process.argv[2]==='test'){
  const reg='{"plan":"p","md5":"a"}\n{"plan":"renamed","md5":"a"}\n{"plan":"q","md5":"b"}';
  const rows='{"plan":"a","name":"x","period":"final","t":NaN,"text":"NaN"}\n{"plan":"a","name":"x","period":"final","t":1}\n{"plan":"E99","name":"y","PASS":true}';
  const r=audit(reg,rows);
  assert.equal(r.registry_rows,3);assert.equal(r.unique_registry_hashes,2);
  assert.equal(r.attempt_rows,3);assert.equal(r.invalid_strict_json,1);
  assert.equal(r.unique_plan_name_period_tuples,2);assert.equal(r.repeated_tuples_distinct_records,1);
  assert.equal(r.unmatched_attempt_rows,1);assert.equal(r.registered_hashes_without_exact_attempt,1);
  assert.equal(parseAttempt(rows.split('\n')[0]).r.text,'NaN');assert.equal(parseAttempt(rows.split('\n')[0]).r.t,null);
  assert.throws(()=>parseAttempt('{"plan":"a","t":}'));
  console.log('11 synthetic assertions passed');
}else{
  console.log(JSON.stringify(audit(fs.readFileSync(process.argv[2],'utf8'),fs.readFileSync(process.argv[3],'utf8')),null,2));
}

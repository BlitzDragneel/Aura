"""Apply explicit pre-outcome peer class rulings as an immutable overlay.
Original source facts and register retained, no ranking or outcome.
"""
import json,hashlib,copy,collections
from pathlib import Path
base=Path('asset_dispositions.json');src=json.loads(base.read_text());j=copy.deepcopy(src)
decisions={'NBT':'retain','BTCST':'retain','PEOPLE':'retain','UST':'exclude','USTC':'exclude'}
for s,v in decisions.items():
 r=j['dispositions'][s];assert r['status']=='pending'
 r['status']=v;r['peer_decision']={'issue_comment_id':8105717401,'published_utc':'2026-12-26T23:02:42Z','scope':'archive-only primary universe, pre-outcome peer ruling','reason':{'NBT':'archive presence counts; venue attribution remains unresolved, no live venue assertion','BTCST':'not fixed value','PEOPLE':'not fixed value','UST':'original dollar-linked coin; separate diagnostic','USTC':'same original dollar-linked coin; separate diagnostic'}[s]}
j['counts']=dict(collections.Counter(v['status'] for v in j['dispositions'].values()))
assert j['counts']=={'retain':588,'exclude':201} and len(j['dispositions'])==789
assert all(j['dispositions'][s]==r for s,r in src['dispositions'].items() if s not in decisions)
j['state']='pre-score peer-reviewed class overlay; not frozen rank';j['base_register_sha256']=hashlib.sha256(base.read_bytes()).hexdigest()
j['peer_reference']='https://github.com/BlitzDragneel/Aura/issues/3#issuecomment-8105717401'
j['additional_scope_rulings']={'premarket':'included in archive-only primary; separate regular-spot diagnostic if reviewed','VEN':'ignore one Oct 2018 record after documented July closure','BCH':'preserve ongoing BCH history through November 2020; do not change separate 2018 fork reset','boundary':'30 positive days prior 90, 00:00-start 5m positive first day; no opening notices required for eligibility, still handle halts/migrations/exit evidence'}
p=Path('asset_dispositions_peer_20261226.json');p.write_text(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
delta={'state':j['state'],'base_sha256':j['base_register_sha256'],'overlay_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'decision_source':j['peer_reference'],'decisions':{s:j['dispositions'][s] for s in decisions},'counts':j['counts'],'scope':j['additional_scope_rulings']}
Path('asset_dispositions_peer_delta_20261226.json').write_text(json.dumps(delta,indent=2,ensure_ascii=False)+'\n')
print(j['counts'],delta['overlay_sha256'])

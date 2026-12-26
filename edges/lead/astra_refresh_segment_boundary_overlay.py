"""Refresh pre-freeze boundary evidence without replacing draft graph/approval.
Reapply the existing checksum-backed Terra closure and LEND partial evidence.
"""
import json, copy
from pathlib import Path
from collections import Counter

def load(p):return json.loads(Path(p).read_text())

def refresh(base,prior,graph):
    b=copy.deepcopy(base)
    rows={r['segment_id']:r for r in b['rows']}
    previous={r['segment_id']:r for r in prior['rows']}
    g={r['segment_id']:r for r in graph['segments']}
    assert len(rows)==len(previous)==len(g)==121 and rows.keys()==previous.keys()==g.keys()
    terra='LUNAUSDT@preexisting_unknown_start'
    t=rows[terra];old=previous[terra]
    assert t['draft_until_utc'] is None and t['end_state']=='no_end_in_draft'
    assert g[terra]['until_utc']==old['draft_until_utc']=='2022-05-13T00:40:00Z'
    e=old['end_lifecycle_evidence']
    assert len(e)==1 and e[0]['archive_state']=='verified' and not e[0]['contradicting_bars']
    assert e[0]['checksums']==[g[terra]['end_candidate_archive_sha256']]
    assert e[0]['source_metadata']['publication_utc']==g[terra]['end_publication_utc_candidate']
    for f in ('draft_until_utc','end_state','end_lifecycle_evidence'):t[f]=copy.deepcopy(old[f])
    lend=[r for r in b['rows'] if r['symbol']=='LENDUSDT'];assert len(lend)==1
    l=lend[0];lp=previous[l['segment_id']]
    assert l['start_state']=='missing_first_pair_source'
    assert lp['start_state']=='archive_first_activity_only_missing_contemporaneous_notice'
    for f in ('start_state','start_listing_evidence'):l[f]=copy.deepcopy(lp[f])
    for r in b['rows']:
        assert r['review_state']=='draft' and r['known_at'] is None and r['mapping_approved'] is False
        if r['segment_id'] not in (terra,l['segment_id']):
            assert r==next(x for x in base['rows'] if x['segment_id']==r['segment_id'])
    b['start_counts']=dict(Counter(r['start_state'] for r in b['rows']))
    b['end_counts']=dict(Counter(r['end_state'] for r in b['rows']))
    b['state']='refreshed draft evidence overlay; old Terra closure and LEND archive-only partial retained; no membership or score'
    return b

if __name__=='__main__':
    p=Path('segment_boundary_readiness_overlay.json')
    result=refresh(load('segment_boundary_readiness.json'),load(p),load('candidate_identity_edges_terra_overlay.json'))
    p.write_text(json.dumps(result,indent=2)+'\n')
    print(result['start_counts'],result['end_counts'])

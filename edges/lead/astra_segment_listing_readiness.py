"""Join only matching first-pair activity evidence to draft identity segments.
No approval, rank, or raw data export. First positive bar is not an executable fill.
"""
import json
from pathlib import Path
from datetime import datetime
def read(p):return json.loads(Path(p).read_text())
def stamp(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def candidate(segment,evidence):
    out={**segment,'listing_evidence_state':'missing','listing_evidence':None}
    e=evidence.get(segment['symbol'])
    if not e:return out
    if e['status']!='verified' or not e.get('publication_utc') or not e.get('first_positive_start'):
        out['listing_evidence_state']='incomplete';return out
    first=stamp(e['first_positive_start']);pub=stamp(e['publication_utc'])
    if segment['from_utc'] is not None and stamp(segment['from_utc'])!=first:
        out['listing_evidence_state']='different_incarnation_or_open_mismatch';return out
    if segment.get('until_utc') and first>=stamp(segment['until_utc']):
        out['listing_evidence_state']='after_segment_end';return out
    if pub>first or e.get('first_positive_vs_announced_seconds') not in (None,0):
        out['listing_evidence_state']='source_clock_conflict';return out
    out.update(listing_evidence_state='current_source_plus_activity_candidate',
      listing_evidence={k:e.get(k) for k in ('source','publication_utc','first_positive_start','checksum','planned_open_utc','first_positive_archive_day','kind','note')})
    return out
def run():
    a={}
    for f in sorted(Path('.').glob('listing_clock_qc*.json')):
        for x in read(f)['rows']:
            if x['symbol'] in a:raise ValueError('duplicate first-pair audit')
            a[x['symbol']]=x
    g=read('candidate_identity_edges.json')
    rows=[candidate(s,a) for s in g['segments']]
    from collections import Counter
    counts=Counter(r['listing_evidence_state'] for r in rows)
    starts=Counter(r['listing_evidence_state'] for r in rows if r['from_utc'] is None)
    d={'state':'draft evidence linkage only, no approved segment/known_at, no rank or score','counts':dict(counts),'unknown_start_counts':dict(starts),'rows':rows}
    Path('segment_listing_readiness.json').write_text(json.dumps(d,indent=2)+'\n')
    print(dict(counts),dict(starts))
def tests():
    s={'symbol':'ABCUSDT','from_utc':None,'until_utc':'2021-02-02T00:00:00Z','known_at':None,'review_state':'draft'}
    e={'symbol':'ABCUSDT','status':'verified','publication_utc':'2021-01-01T00:00:00Z','first_positive_start':'2021-01-02T00:00:00Z','first_positive_vs_announced_seconds':0}
    a={s['symbol']:e}
    assert candidate(s,a)['listing_evidence_state']=='current_source_plus_activity_candidate'
    assert candidate(s,a)['from_utc'] is None and candidate(s,a)['known_at'] is None
    assert candidate(s,{})['listing_evidence_state']=='missing'
    assert candidate({**s,'from_utc':'2021-01-03T00:00:00Z'},a)['listing_evidence_state']=='different_incarnation_or_open_mismatch'
    assert candidate({**s,'until_utc':'2021-01-01T00:00:00Z'},a)['listing_evidence_state']=='after_segment_end'
    assert candidate(s,{'ABCUSDT':{**e,'publication_utc':'2021-01-03T00:00:00Z'}})['listing_evidence_state']=='source_clock_conflict'
    assert candidate(s,{'ABCUSDT':{**e,'status':'unknown'}})['listing_evidence_state']=='incomplete'
    print('PASS 7 synthetic checks')
if __name__=='__main__':tests();run()

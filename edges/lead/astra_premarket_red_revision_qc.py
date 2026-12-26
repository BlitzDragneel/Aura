"""Source-only RED venue transition revision; no archive price, counts or score."""
from identity_publication_qc import fetch
from datetime import datetime
from pathlib import Path
import json,concurrent.futures as cf
codes={'pre_open':'5e1eb05676a0492f889db144b46d439b','pre_end_and_original_regular_open':'8665b792cf804a57bb01b6ea11772746','suspended':'41dee7fdc3fd478691a4180c3d37d132','revised_regular_open':'bae31a13e0834bdfaa5ccb867f11e691'}
with cf.ThreadPoolExecutor(max_workers=4) as ex:src=dict(zip(codes,ex.map(fetch,codes.values())))
assert all(r['state']=='publication_metadata_verified' for r in src.values())
times={'pre_open':'2025-02-28T10:00:00Z','pre_end':'2025-03-06T09:00:00Z','regular_open_original':'2025-03-06T13:00:00Z','regular_open_revised':'2025-03-06T16:00:00Z'}
t=lambda s:datetime.fromisoformat(s.replace('Z','+00:00'))
assert t(src['suspended']['publication_utc'])<t(times['regular_open_original'])
assert t(times['regular_open_original'])<t(src['revised_regular_open']['publication_utc'])<t(times['regular_open_revised'])
p={'state':'source-only revised candidate; actual archive activity not checked, no membership or pricing','symbol':'REDUSDT','times':times,'sources':src,'notice_scope':'Initial restricted pre-market end 09:00 and proposed regular spot open 13:00; suspension notice before 13:00, separate revised 16:00 regular open after original time. Source revision must replace original planned clock without backdating. Same calendar day contains both regimes; partition exact 5m counts and turnover before any applicable day/turnover ranking, and quarantine off-window positive trades. No bridge across halt.',
'price_cap':'Opening pre-market first 72h capped relative to initial price as source described; not equivalent to ordinary spot.',
'archive_pending':True}
Path('premarket_red_revision_qc.json').write_text(json.dumps(p,indent=2)+'\n')
print([(k,v['publication_utc']) for k,v in src.items()])

"""Append separate source revisions to original exact pair metadata.
Re-use already checksum-verified first positive bars; no duplicate archive fetch.
"""
import json,concurrent.futures as cf
from pathlib import Path
from listing_clock_qc import stamp,fetch
revisions={'PEPEUSDT':('d6c343fed9e24988a0815e400ad85501','2023-05-05T18:00:00Z'),
           'SUIUSDT':('926445f1d3ef4fdbb2c505dc1fe4e741','2023-05-03T12:00:00Z')}
def run():
 p=Path('listing_clock_qc_part13.json');j=json.loads(p.read_text())
 if all(r.get('original_article_code') for r in j['rows'] if r['symbol'] in revisions):raise ValueError('already revised; preserve original fields')
 codes=[x[0] for x in revisions.values()]
 with cf.ThreadPoolExecutor(max_workers=2) as pool:ms=dict(zip(codes,pool.map(fetch,codes)))
 for r in j['rows']:
  if r['symbol'] not in revisions:continue
  code,t=revisions[r['symbol']];meta=ms[code];pub=meta['publication_utc'];assert meta['state']=='publication_metadata_verified' and stamp(pub)<stamp(t)
  assert stamp(r['first_positive_start'])==stamp(t)
  assert r['status']=='verified'
  r.update(original_article_code=r['article_code'],original_planned_open_utc=r['planned_open_utc'],first_positive_vs_original_seconds=r['first_positive_vs_announced_seconds'],
           original_publication_utc=r['publication_utc'],source='https://www.binance.com/en/support/announcement/detail/'+code,article_code=code,kind='revised_scheduled',planned_open_utc=t,
           first_positive_vs_announced_seconds=0.0,publication_utc=pub,first_positive_vs_publication_seconds=(stamp(t)-stamp(pub)).total_seconds(),
           note='Separate official release revised opening clock, preserved original discrepancy; current CMS/first archive activity only.')
  j['sources'][code]=meta;print(r['symbol'],r['original_planned_open_utc'],t,pub,r['first_positive_vs_publication_seconds'])
 p.write_text(json.dumps(j,indent=2)+'\n')
if __name__=='__main__':run()

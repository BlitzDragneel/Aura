"""Pre-score metadata only. Never infer zero from missing data."""
from pathlib import Path
from collections import Counter
import hashlib,json,datetime,argparse,re
parser=argparse.ArgumentParser()
parser.add_argument("--since",required=True,help="receipt cutoff, UTC ISO timestamp")
parser.add_argument("--stamp",required=True,help="YYYYMMDD_HH unique output stamp")
args=parser.parse_args()
assert re.fullmatch(r"\d{8}_\d{2}",args.stamp)
since=datetime.datetime.fromisoformat(args.since.replace("Z","+00:00"))
assert since.tzinfo is not None

cache=Path('monthly_5m_private_v4')
paths=sorted(cache.glob('*.json'))
legacy={}
for ld in ('monthly_boundary_smoke_cache','monthly_boundary_work_cache','pending_class_boundary_cache'):
 for p in sorted(Path(ld).glob('*.json')):
  r=json.loads(p.read_text()); k=(r.get('symbol'),r.get('month'))
  if k in legacy and legacy[k].get('first_trade_count')!=r.get('first_trade_count'): raise ValueError('conflicting independent legacy count '+str(k))
  legacy[k]=r
rows=[json.loads(p.read_text()) for p in paths]
for p,r in zip(paths,rows):
 if r.get('archive_integrity_verified'):
  raw=p.with_suffix('.zip')
  assert raw.exists() and raw.stat().st_size==r['bytes'] and hashlib.sha256(raw.read_bytes()).hexdigest()==r['archive_sha256'],str(p)
def count(key): return dict(Counter(r.get(key,'unknown') for r in rows))
pairs=[(r,legacy[(r['symbol'],r['month'])]) for r in rows if (r.get('symbol'),r.get('month')) in legacy and r.get('first_trade_count') is not None and legacy[(r['symbol'],r['month'])].get('first_trade_count') is not None]
summary={'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'count':len(rows),'bytes':sum(r.get('bytes',0) for r in rows),'state_counts':count('state'),'full_month_parity':count('daily_parity'),'first_day_daily_parity':count('first_day_daily_parity'),'first_count_prior_daily_match':dict(Counter(str(r['first_trade_count']==l['first_trade_count']) for r,l in pairs)),'first_count_conflicts':[{ 'symbol':r['symbol'],'month':r['month'],'monthly_count':r['first_trade_count'],'legacy_count':l['first_trade_count']} for r,l in pairs if r['first_trade_count']!=l['first_trade_count']],'irregular_clock_file_count':sum(bool(r.get('irregular_clock_quarantine')) for r in rows),'offgrid_total':sum(r.get('offgrid_rows',0) for r in rows),'state':'pre-rank private raw archive cache; no prices inspected or score','notes':'Raw ZIP integrity independently rechecked. Counts only. Full score blocked until continuity and frozen membership resolved; do not round or bridge.'}
summary['conflict_day_file_counts']=dict(Counter(d for r in rows for d in r.get('daily_count_turnover_conflict_days',[])))
summary['nonstandard_close_day_file_counts']=dict(Counter(d['start_utc'][:10] for r in rows for d in r.get('nonstandard_close_rows',[])))
Path('monthly_5m_prestage_checkpoint.json').write_text(json.dumps(summary,indent=2)+'\n')
# evidence only new records, no raw prices; per-record manifest provenance
new=sorted([r for r in rows if r.get('receipt_utc') and datetime.datetime.fromisoformat(r['receipt_utc'].replace('Z','+00:00'))>=since],key=lambda r:(r['month'],r['symbol']))
fields=['symbol','month','archive_sha256','bytes','daily_archive_sha256','daily_parity','first_day_daily_parity','first_trade_count','state','nonstandard_close_rows','offgrid_rows','first_offgrid_utc','last_offgrid_utc','daily_count_turnover_conflict_days','receipt_utc','request_manifest_sha256','http_status','error','fallback_error']
for i in range(0,len(new),25):
    rr=[]
    for r in new[i:i+25]:
        x={f:r[f] for f in fields if f in r}
        if 'initial_source_attempt' in r:x['initial_s3_status']=r['initial_source_attempt']['http_status'];x['fallback']='https://data.binance.vision/'
        rr.append(x)
    data={'schema':'monthly archive prescore metadata v2','default_source':'https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/','scope':'Official archive checksum verified for successful records; raw prices not shared or inspected. No final rank or score.','part':i//25+1,'records':rr}
    path=Path(f'monthly_5m_{args.stamp}_meta_part{i//25+1}.json')
    path.write_text(json.dumps(data,separators=(',',':'))+'\n')
print(json.dumps(summary,indent=2))
print('new metadata records',len(new))

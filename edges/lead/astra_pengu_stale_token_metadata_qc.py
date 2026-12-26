"""Current official post-event disclosure only, not historical market-cap vintage."""
from identity_publication_qc import fetch
from pathlib import Path
from datetime import datetime
import json
code='d2942143c5e342dc9490eeeca9b75343'
r=fetch(code);assert r['state']=='publication_metadata_verified'
start='2024-12-17T14:00:00Z';end='2024-12-17T14:37:00Z'
t=lambda s:datetime.fromisoformat(s.replace('Z','+00:00'))
assert t(r['publication_utc'])>t(end)>t(start)
out={'state':'documented post-event data quality incident, context only; no trade signal','symbol':'PENGUUSDT','source':'https://www.binance.com/en/support/announcement/detail/'+code,'source_metadata':r,
 'affected_fields':['displayed market capitalization','displayed fully diluted valuation'],'provider_named_by_exchange':'CoinMarketCap',
 'reported_cause':'provider update delay at spot listing','spot_listed_at':start,'goodwill_snapshot_start':start,'goodwill_snapshot_end':end,'goodwill_window_minutes':37,
 'disclosure_after_snapshot_end_seconds':(t(r['publication_utc'])-t(end)).total_seconds(),'actual_data_recovery_timestamp':None,'historical_display_values':None,'intent_to_cause_losses_established':False,
 'notes':'Exchange announced a discretionary retrospective token distribution for eligible buyers; not a trading profit, not an automatic fill, no individual credit proof. Snapshot endpoint is not exact data restoration clock. Do not use the later correction as contemporaneous evidence or infer that delay was intentional. No historical return scoring.',
 'research_rule':'Point-in-time cap/FDV feature must track vendor, reference period, publisher timestamp, receipt timestamp and revision; reject unknown/stale or cross-source disagreement until independently reconciled. Keep tape turnover ranking distinct from third-party market cap.'}
Path('pengu_stale_token_metadata_qc.json').write_text(json.dumps(out,indent=2)+'\n')
print(r['publication_utc'],out['disclosure_after_snapshot_end_seconds'])

import json, pathlib, csv, hashlib
root=pathlib.Path(__file__).resolve().parent
periods=['202506','202508','202510']
sources=[]; allrows=[]; qcs={}
for p in periods:
    r=json.loads((root/p/'suite.json').read_text())
    assert len(r['symbols'])==5
    if (root/p/'source_manifest.json').exists():sources+=json.loads((root/p/'source_manifest.json').read_text())
    qcs[p]={}
    for sym,v in r['symbols'].items():
        qcs[p][sym]={k:x for k,x in v.items() if k!='rows'}
        allrows.extend(dict(period=p,symbol=sym,**z) for z in v['rows'])
sources+=json.loads((root.parent/'source_manifest.json').read_text())
sources+=json.loads((root.parent/'held_202610/source_manifest.json').read_text())
with (root/'all_variants.csv').open('w') as fp:
    w=csv.DictWriter(fp,fieldnames=list(allrows[0]));w.writeheader();w.writerows(allrows)
stress=[z for z in allrows if z['stress_bp_per_side']==1 and z['trades']>0]
k=lambda z:(z['symbol'],z['family'],z['leverage'])
by={p:{k(z):z for z in stress if z['period']==p} for p in periods}
pair=[]
for key in sorted(by['202506'].keys()&by['202508'].keys()):
    a=by['202506'][key];b=by['202508'][key]
    pair.append(dict(symbol=key[0],family=key[1],leverage=key[2],june=a['return_pct'],august=b['return_pct'],june_dd=a['max_drawdown_pct'],august_dd=b['max_drawdown_pct'],trades=a['trades']+b['trades'],liquidations=a['liquidated']+b['liquidated'],missed=a['missed']+b['missed'],both_positive=a['return_pct']>0 and b['return_pct']>0))
rep=[x for x in pair if x['both_positive'] and x['trades']>=10 and x['liquidations']==0 and x['missed']==0]
rep.sort(key=lambda x:min(x['june'],x['august']),reverse=True)
by_market={}
for sym in ['EURUSD','GBPUSD','USDJPY','XAUUSD','XAGUSD']:
    by_market[sym]=[x for x in rep if x['symbol']==sym][:5]
summary={'description':'20 frozen entry rules, five markets, three leverage settings, two friction levels, 2025 June and August comparison. October QC exclusions retained; Sep/Oct 2026 pilot rejected as well. Paper-only; independent runs, not portfolio simulation; no economic promotion.','source_qc':qcs,'archive_manifest':sources,'variants':len(allrows),'setups_by_period':{p:sum(z['trades'] for z in stress if z['period']==p and z['leverage']==5) for p in periods},'counts_by_period':{p:{'runs':sum(z['period']==p for z in allrows),'nonzero_stress':sum(z['period']==p for z in stress),'positive_by_leverage':{str(l):sum(z['period']==p and z['leverage']==l and z['return_pct']>0 for z in stress) for l in (5,10,25)},'liquidation_count':sum(z['liquidated'] for z in stress if z['period']==p),'daily_ge20_runs':sum(z['days_ge20']>0 for z in stress if z['period']==p)} for p in periods},'matched_positive_both_windows':sum(x['both_positive'] for x in pair),'matched_nonzero':len(pair),'replicated_screen_count':len(rep),'replicated_distinct_asset_family_count':len(set((z['symbol'],z['family']) for z in rep)),'replicated_screen_by_market':by_market,'strongest_candidates':rep[:20],'limitations':['Only two scored months; small overlapping trades; many tests; no confidence intervals or independent broker execution; no commission/lot minimum; no overnight, quote spread+fixed 1bp per side stress, isolated-margin approximation; no proof of future returns.'],'sha256':{str(x.relative_to(root.parent)):hashlib.sha256(x.read_bytes()).hexdigest() for x in [root/'suite.py',root.parent/'fx_replay.py',root/'quality_replacement.py',root/'all_variants.csv',*[root/p/'suite.json' for p in periods]]}}
(root/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False))
print(json.dumps({k:v for k,v in summary.items() if k not in ['source_qc','archive_manifest','strongest_candidates','sha256','replicated_screen_by_market']},indent=2))
print('top',json.dumps(rep[:10],indent=2))

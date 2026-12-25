"""Public CFTC futures-only positions, read-only and revision-aware."""
import argparse,collections,datetime as dt,hashlib,json,pathlib,urllib.parse,urllib.request
DATASETS={'72hh-3qpy':({'088691':'GOLD','084691':'SILVER'},('m_money_positions_long_all','m_money_positions_short_all')),
'gpe5-46if':({'133741':'BTC','133742':'MICRO_BTC','096742':'GBP','097741':'JPY','099741':'EUR','13874+':'SP500_CONSOLIDATED','20974+':'NASDAQ_CONSOLIDATED'},('lev_money_positions_long','lev_money_positions_short'))}
FIELDS=('report_date_as_yyyy_mm_dd','cftc_contract_market_code','market_and_exchange_names','open_interest_all','futonly_or_combined')
def capture(rows,dataset,now,sha,ledger):
    codes,legs=DATASETS[dataset]; rows_out={}; dates=collections.defaultdict(set)
    for x in rows:
        if set(x)!=set(FIELDS+legs): raise ValueError('schema mismatch')
        d=dt.date.fromisoformat(x[FIELDS[0]][:10]); c=x[FIELDS[1]]
        if d>=now.date() or c not in codes or x['futonly_or_combined']!='FutOnly':raise ValueError('invalid date or type')
        if (d,c) in rows_out:raise ValueError('duplicate')
        oi,l,s=(int(x[k]) for k in ('open_interest_all',*legs))
        if oi<=0 or not 0<=l<=oi or not 0<=s<=oi:raise ValueError('bad position count')
        rows_out[d,c]={'report_date':str(d),'code':c,'market':x['market_and_exchange_names'],'symbol':codes[c],'open_interest_contracts':oi,'group_long_contracts':l,'group_short_contracts':s,'net_fraction_open_interest':(l-s)/oi}
        dates[d].add(c)
    if not dates:raise ValueError('no rows')
    incomplete=[str(d) for d,cs in dates.items() if cs!=set(codes)]
    if incomplete:raise ValueError('incomplete market sets '+str(incomplete))
    rec=ledger.setdefault('records',{}); new=changed=0
    for (d,c),x in sorted(rows_out.items()):
        versions=rec.setdefault(f'{dataset}|{d}|{c}',[])
        if not versions or versions[-1]['values']!=x:
            new+=not versions;changed+=bool(versions);versions.append({'values':x,'first_seen_utc':now.isoformat(),'actual_publication_utc':None,'sha256':sha})
    return {'rows':len(rows_out),'report_dates':sorted(str(d) for d in dates),'new':new,'revisions':changed}
def test():
    now=dt.datetime(2026,12,25,tzinfo=dt.timezone.utc); ledger={};ds='72hh-3qpy';codes,legs=DATASETS[ds]
    rows=[dict(zip(FIELDS+legs,['2026-12-21T00:00:00',c,k,'100','FutOnly','40','50'])) for c,k in codes.items()]
    assert capture(rows,ds,now,'a',ledger)['new']==2
    assert capture(rows,ds,now,'a',ledger)['new']==0
    ch=[dict(x) for x in rows];ch[0][legs[0]]='60'
    assert capture(ch,ds,now,'b',ledger)['revisions']==1
    assert ledger['records'][ds+'|2026-12-21|088691'][-1]['values']['net_fraction_open_interest']==.1
    for b in [rows[:1],rows+rows[:1],[dict(rows[0],futonly_or_combined='Combined'),rows[1]], [dict(rows[0],open_interest_all='0'),rows[1]]]:
        try: capture(b,ds,now,'c',ledger)
        except ValueError: pass
        else: raise AssertionError('invalid accepted')
    print('8 fixture checks passed')
def main():
    a=argparse.ArgumentParser();a.add_argument('--ledger',default='cot_observations.json');a.add_argument('--self-test',action='store_true');o=a.parse_args()
    if o.self_test:return test()
    path=pathlib.Path(o.ledger);ledger=json.loads(path.read_text()) if path.exists() else {'schema':'cftc-cot-futures-v1'}
    now=dt.datetime.now(dt.timezone.utc);since=now.date()-dt.timedelta(days=35);results={}
    for ds,(codes,legs) in DATASETS.items():
        where="report_date_as_yyyy_mm_dd >= '"+str(since)+"T00:00:00' AND cftc_contract_market_code IN ("+','.join("'"+c+"'" for c in codes)+")"
        params={'$select':','.join(FIELDS+legs),'$where':where,'$order':'report_date_as_yyyy_mm_dd ASC,cftc_contract_market_code ASC','$limit':500}
        url='https://publicreporting.cftc.gov/resource/'+ds+'.json?'+urllib.parse.urlencode(params)
        with urllib.request.urlopen(url,timeout=35) as r:raw=r.read(2_000_001)
        if len(raw)>2_000_000:raise ValueError('response too long')
        rows=json.loads(raw)
        if not isinstance(rows,list) or len(rows)>=500:raise ValueError('bad response/limit')
        seen=dt.datetime.now(dt.timezone.utc)
        results[ds]=capture(rows,ds,seen,hashlib.sha256(raw).hexdigest(),ledger)
    ledger['last_check']={'utc':dt.datetime.now(dt.timezone.utc).isoformat(),'results':results}
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(ledger,indent=2)+'\n');tmp.replace(path);print(json.dumps(ledger['last_check'],indent=2))
if __name__=='__main__':main()

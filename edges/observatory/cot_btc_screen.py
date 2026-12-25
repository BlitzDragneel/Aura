"""Exploratory historical COT BTC screen. Not a causal live profitability test.
Frozen in GitHub issue 3 comments 8077587570, 8077595665 before scores.
"""
import urllib.request,urllib.parse,json,datetime as dt,statistics as st,hashlib,math
D=dt.date.fromisoformat
def get(url,p):
    with urllib.request.urlopen(url+'?'+urllib.parse.urlencode(p),timeout=40) as r: raw=r.read()
    return json.loads(raw),hashlib.sha256(raw).hexdigest()
def excluded(d):
    return any(D(a)<=d<=D(b) for a,b in [('2018-12-24','2019-03-01'),('2023-01-31','2023-03-14'),('2025-09-30','2025-12-23')])
def summary(rows):
    selected=[m for _,s,m in rows if s]; other=[m for _,s,m in rows if not s]
    mean=lambda x: st.mean(x) if x else None
    net=[x-.002 for x in selected]
    t=None
    if len(selected)>1 and len(other)>1:
        den=math.sqrt(st.variance(selected)/len(selected)+st.variance(other)/len(other))
        t=(mean(selected)-mean(other))/den if den else None
    return dict(eligible=len(rows),selected=len(selected),gross_selected=mean(selected),gross_all=mean([r[2] for r in rows]),gross_unselected=mean(other),net_selected=mean(net),net_per_eligible=mean([m-.002 if s else 0 for _,s,m in rows]),wins=sum(x>0 for x in net),t_selected_vs_unselected_naive=t)
def main():
    cot,cs=get('https://publicreporting.cftc.gov/resource/gpe5-46if.json',{'$where':"cftc_contract_market_code='133741' AND report_date_as_yyyy_mm_dd >= '2017-12-01T00:00:00' AND report_date_as_yyyy_mm_dd <= '2026-12-15T00:00:00'",'$select':'report_date_as_yyyy_mm_dd,open_interest_all,lev_money_positions_long,lev_money_positions_short,market_and_exchange_names','$order':'report_date_as_yyyy_mm_dd ASC','$limit':1000})
    assert len(cot)<1000 and all(x['market_and_exchange_names']=='BITCOIN - CHICAGO MERCANTILE EXCHANGE' for x in cot)
    dates=[D(x['report_date_as_yyyy_mm_dd'][:10]) for x in cot];assert len(dates)==len(set(dates))
    p={}; ps=[]; start=D('2019-01-01'); end=D('2026-12-24')
    def millis(d): return int(dt.datetime.combine(d,dt.time(),dt.timezone.utc).timestamp()*1000)
    while start<=end:
        stop=min(start+dt.timedelta(days=999),end)
        data,sha=get('https://data-api.binance.vision/api/v3/klines',{'symbol':'BTCUSDT','interval':'1d','startTime':millis(start),'endTime':millis(stop+dt.timedelta(days=1))-1,'limit':1000})
        ps.append([str(start),str(stop),len(data),sha])
        for x in data:
            assert x[0]%86400000==0 and x[6]==x[0]+86399999
            day=dt.datetime.fromtimestamp(x[0]/1000,dt.timezone.utc).date();assert start<=day<=stop and day not in p
            p[day]=float(x[1]);assert p[day]>0
        start=stop+dt.timedelta(days=1)
    history=[]; rows=[]; missing=[]; excluded_count=0
    for d,x in zip(dates,cot):
        if d.weekday()!=1 or excluded(d): excluded_count+=1;continue
        oi=int(x['open_interest_all']); lng=int(x['lev_money_positions_long']);short=int(x['lev_money_positions_short'])
        assert oi>0 and 0<=lng<=oi and 0<=short<=oi
        v=(lng-short)/oi
        if len(history)>=52 and d.year>=2019:
            entry=d+dt.timedelta(days=7); exit=d+dt.timedelta(days=14)
            if exit>end: pass
            elif entry not in p or exit not in p: missing.append(str(d))
            else: rows.append((d,sum(z<=v for z in history[-52:])<=10,p[exit]/p[entry]-1))
        history.append(v)
    out={'cot_rows':len(cot),'cot_sha256':cs,'price_chunks':ps,'excluded_non_tuesday_or_known_blackout':excluded_count,'missing_prices':missing,'total':summary(rows),'annual':{str(y):summary([r for r in rows if r[0].year==y]) for y in range(2019,2027)},'halves':{'2019-22':summary([r for r in rows if r[0].year<=2022]),'2023-26':summary([r for r in rows if r[0].year>=2023])}}
    print(json.dumps(out,indent=2));open('cot_btc_screen_result.json','w').write(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()

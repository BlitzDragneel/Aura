"""H10 no-direction, no-trade month-end risk-context diagnostic, fixed prereg cb646db."""
from datetime import date,datetime,timedelta,timezone
from decimal import Decimal
from html.parser import HTMLParser
from urllib.request import urlopen
from urllib.parse import urlparse
from pathlib import Path
from statistics import mean,median,stdev
import calendar,csv,io,json,math,hashlib,re
BEGIN=date(2008,12,1);END=date(2026,11,30)
SERIES={'EURUSD':('eu','DEXUSEU','U.S. dollars per EU euro'),'GBPUSD':('uk','DEXUSUK','U.S. dollars per Great British Pound'),'USDJPY':('ja','DEXJPUS','Japanese yen per U.S. dollar')}
BOARD='https://www.federalreserve.gov/Releases/H10/Hist/dat00_{}.htm'
FRED='https://fred.stlouisfed.org/graph/fredgraph.csv?id={}&cosd=2008-12-01&coed=2026-11-30'
def weekdays(start,end):
    for i in range((end-start).days+1):
        d=start+timedelta(days=i)
        if d.weekday()<5:yield d
def acquire(url):
    start=datetime.now(timezone.utc).isoformat()
    with urlopen(url,timeout=30) as r:
        data=r.read(6_000_001)
        if r.status!=200 or len(data)>6_000_000 or urlparse(r.geturl()).hostname!=urlparse(url).hostname:raise ValueError('unexpected source result')
        final=r.geturl()
    return data,{'url':url,'final_url':final,'request_utc':start,'receipt_utc':datetime.now(timezone.utc).isoformat(),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
class Rows(HTMLParser):
    def __init__(self):
        super().__init__();self.row=None;self.cell=None;self.rows=[];self.text=[]
    def handle_starttag(self,t,a):
        if t=='tr':self.row=[]
        if t in ('td','th') and self.row is not None:self.cell=[]
    def handle_data(self,s):
        self.text.append(s)
        if self.cell is not None:self.cell.append(s)
    def handle_endtag(self,t):
        if t in ('td','th') and self.cell is not None:
            self.row.append(' '.join(''.join(self.cell).split()));self.cell=None
        if t=='tr' and self.row is not None:self.rows.append(self.row);self.row=None
def parse_val(x):
    if x.strip().upper() in ('ND','.',''):return None
    v=Decimal(x.replace(',',''))
    if not v.is_finite() or v<=0:raise ValueError('nonpositive or nonfinite rate')
    return v
def add(out,d,v):
    if not BEGIN<=d<=END:return
    if d in out or d.weekday()>=5:raise ValueError('duplicate/weekend '+str(d))
    out[d]=v
def board_rows(data):
    p=Rows();p.feed(data.decode('utf-8',errors='strict'))
    out={}
    for row in p.rows:
        if len(row)==2 and re.fullmatch(r'\d{1,2}-[A-Z]{3}-\d{2}',row[0],re.I):
            d=datetime.strptime(row[0],'%d-%b-%y').date()
            add(out,d,parse_val(row[1]))
    return out,' '.join(' '.join(p.text).split())
def fred_rows(data,series):
    rd=csv.DictReader(io.StringIO(data.decode('utf-8-sig')))
    if rd.fieldnames!=['observation_date',series] and rd.fieldnames!=['DATE',series]:raise ValueError('FRED header mismatch')
    out={}
    for r in rd:add(out,date.fromisoformat(r[rd.fieldnames[0]]),parse_val(r[series]))
    return out
def align(board,fred):
    expect=set(weekdays(BEGIN,END))
    if set(board)!=expect:raise ValueError('Board weekday coverage mismatch: '+str(sorted(expect-set(board))[:10]))
    if set(fred)!=expect:raise ValueError('FRED weekday coverage mismatch: '+str(sorted(expect-set(fred))[:10]))
    mismatch=[str(d) for d in sorted(expect) if board[d]!=fred[d]]
    if mismatch:raise ValueError('Board/FRED mismatch '+str(mismatch[:10]))
    return {'weekdays':len(expect),'numeric':sum(x is not None for x in board.values()),'ND':sum(x is None for x in board.values()),'exact':len(expect)}
def month_rows(rates,start=(2009,1),end=(2026,11)):
    names=list(SERIES)
    keys=[set(rates[n]) for n in names]
    if any(x!=keys[0] for x in keys):raise ValueError('different date roster')
    valid=[sorted(d for d,v in rates[n].items() if v is not None) for n in names]
    if any(x!=valid[0] for x in valid):raise ValueError('different observation calendars')
    valid=valid[0]; prev={d:p for p,d in zip(valid,valid[1:])};vset=set(valid)
    rows=[]
    for y in range(start[0],end[0]+1):
      for m in range(1,13):
        if not start<=(y,m)<=end:continue
        key=f'{y}-{m:02d}';last=date(y,m,calendar.monthrange(y,m)[1])
        obs=[d for d in valid if d.year==y and d.month==m]
        r={'month':key,'status':'skip'}
        if not obs or (last-obs[-1]).days>4:r['reason']='no verified month-end observation';rows.append(r);continue
        d=obs[-1];c=[d-timedelta(days=k) for k in (7,14)];ends=[d]+c
        r['end_dates']=[str(x) for x in ends]
        if any(x.month!=m or x not in vset or x not in prev for x in ends):
            r['reason']='control or prior observation absent/outside month';rows.append(r);continue
        gaps=[(x-prev[x]).days for x in ends];r['calendar_gaps']=gaps
        if len(set(gaps))!=1:r['reason']='different calendar gaps';rows.append(r);continue
        moves={n:[10000*abs(math.log(float(rates[n][x]/rates[n][prev[x]]))) for x in ends] for n in names}
        diffs={n:v[0]-mean(v[1:]) for n,v in moves.items()}
        r.update(status='paired',prior_dates=[str(prev[x]) for x in ends],month_end_abs_bp=mean(v[0] for v in moves.values()),control_abs_bp=mean(mean(v[1:]) for v in moves.values()),paired_difference_bp=mean(diffs.values()),pair_differences_bp=diffs)
        rows.append(r)
    return rows
def mi(m):
    y,n=map(int,m.split('-'));return y*12+n
def stat(rows):
    pairs=[r for r in rows if r['status']=='paired'];n=len(pairs)
    if not n:return {'n':0,'eligible_calendar_months':len(rows),'mean':None,'hac_t':None}
    a=[r['paired_difference_bp'] for r in pairs];mu=mean(a);res={mi(r['month']):r['paired_difference_bp']-mu for r in pairs}
    ss=sum(x*x for x in res.values());nw=ss
    for lag in range(1,4):
        nw+=2*(1-lag/4)*sum(x*res[k-lag] for k,x in res.items() if k-lag in res)
    sd=stdev(a) if n>1 else 0
    return {'n':n,'eligible_calendar_months':len(rows),'positive':sum(x>0 for x in a),'mean':mu,'median':median(a),'ordinary_t':mu/(sd/math.sqrt(n)) if sd else None,'hac_t':mu*n/math.sqrt(nw) if nw>0 else None,'mean_end_abs_bp':mean(r['month_end_abs_bp'] for r in pairs),'mean_control_abs_bp':mean(r['control_abs_bp'] for r in pairs),'pair_means':{k:mean(r['pair_differences_bp'][k] for r in pairs) for k in SERIES}}
def evaluate(rows):
    s=stat(rows);a=stat([r for r in rows if r['month']<'2020-01']);b=stat([r for r in rows if r['month']>='2020-01'])
    paired=[r for r in rows if r['status']=='paired'];top=sorted(paired,key=lambda r:r['paired_difference_bp'],reverse=True)[:2]
    leave=mean(r['paired_difference_bp'] for r in paired if r not in top) if len(paired)>2 else None
    gate=bool(s['n']>=120 and a['n']>=40 and b['n']>=40 and s['mean']>0 and s['hac_t'] is not None and s['hac_t']>=2.5 and a['mean']>0 and b['mean']>0 and leave is not None and leave>0 and sum(x>0 for x in s['pair_means'].values())>=2)
    return {'all':s,'2009_2019':a,'2020_2026':b,'years':{str(y):stat([r for r in rows if r['month'].startswith(str(y)+'-')]) for y in range(2009,2027)},'remove_top2':{'months':[r['month'] for r in top],'mean':leave},'context_gate_passed':gate,'trade_signals':0,'actual_trades':0,'trade_return':None}
def main():
    rates={};src={};qc={}
    for name,(suffix,fid,unit) in SERIES.items():
        b,bmeta=acquire(BOARD.format(suffix));f,fmeta=acquire(FRED.format(fid))
        board,text=board_rows(b)
        if unit.casefold() not in text.casefold():raise ValueError('Board unit label mismatch '+name)
        fred=fred_rows(f,fid)
        qc[name]=align(board,fred);rates[name]=board;src[name]={'Board':bmeta,'FRED':fmeta,'unit':unit,'attribution':'Board of Governors of the Federal Reserve System (US), H.10 Foreign Exchange Rates, via Board and FRED Federal Reserve Bank of St. Louis.'}
        print(name,qc[name],flush=True)
    rows=month_rows(rates);assert len(rows)==215
    res={'prereg_commit':'cb646db2943e65666999fd0af68e693c3b870d15','sources':src,'qc':qc,'rows':rows,'result':evaluate(rows),'limitations':'Retrospective noon buying benchmark, previous-week public releases, no actual receipt or executable quotes, no direction, return or trade; two publication paths of same source not independent quotes; public-domain data attribution requested; only derived summaries and matched interval metadata retained.'}
    Path('h10_context_result_20261228.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res['result'],indent=2))
if __name__=='__main__':main()

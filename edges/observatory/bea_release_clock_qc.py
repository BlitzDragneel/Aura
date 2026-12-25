"""Public BEA source coverage QC; scheduled release != web posting != trader receipt.
No market prices, no account access, no trade scoring.
"""
import datetime as dt, hashlib, json, pathlib, urllib.request
from html.parser import HTMLParser
from market_observatory import now
POST='https://www.bea.gov/web-analytics'
SCHED='https://www.bea.gov/news/schedule/full'
HIST='https://apps.bea.gov/scb/issues/2020/12-december/1220-news-releases-2021.htm'
class Tables(HTMLParser):
    def __init__(self):super().__init__();self.tables=[];self.table=None;self.row=None;self.cell=None
    def handle_starttag(self,t,attrs):
        if t=='table':self.table=[]
        elif self.table is not None and t=='tr':self.row=[]
        elif self.row is not None and t in ('td','th'):self.cell=[]
    def handle_data(self,d):
        if self.cell is not None:self.cell.append(d)
    def handle_endtag(self,t):
        if t in ('td','th') and self.cell is not None:self.row.append(' '.join(' '.join(self.cell).split()));self.cell=None
        elif t=='tr' and self.row is not None:self.table.append(self.row);self.row=None
        elif t=='table' and self.table is not None:self.tables.append(self.table);self.table=None
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'OMEGA Research Observatory'}),timeout=20) as f:
        b=f.read(2_000_001);at=now()
    if len(b)>2_000_000:raise ValueError('unexpected response length')
    p=Tables();p.feed(b.decode('utf-8'))
    return p.tables,at,hashlib.sha256(b).hexdigest()
def analyze(post,schedule,hist):
    a=next(t for t in post if t and t[0][:3]==['News Release','Date','Posting Time'])
    b=next(t for t in schedule if t and t[0][0].startswith('Year ')) 
    rows=[r for r in a[1:] if len(r)>=3 and r[0] and r[1]]
    known=[r for r in rows if r[2]]
    # This is a fixed 2021 source-QC case. Never assume future page years.
    # Original BEA 2021 schedule published December 2020 stated 08:30 a.m. for these four named dates.
    known_dates={'January 7','January 28','January 29','February 5'}
    delay=[]
    for r in known:
        if r[1] not in known_dates:continue
        try:t=dt.datetime.strptime(r[2].replace(' ','').upper(),'%I:%M:%S%p')
        except ValueError:continue
        sec=(t.hour*3600+t.minute*60+t.second)-(8*3600+30*60)
        delay.append({'date_in_2021_source':r[1],'web_post_time_et':r[2],'scheduled_time_et':'08:30:00','posted_minus_scheduled_seconds':sec})
    return {'web_analytics_rows':len(rows),'posting_time_present':len(known),'unknown_posting_time':len(rows)-len(known),
        'schedule_year':b[0][0],'scheduled_rows':len(b)-1,'four_documented_2021_cases':delay,
        'note':'The web analytics source is the 2021 table, not a current full actual posting timestamp series. Four examples use the historic schedule, not an inference that every item is published at 08:30. Web posting is not wire/market receipt.'}
def self_test():
    p=Tables();p.feed('<table><tr><th>News Release</th><th>Date</th><th>Posting Time</th></tr><tr><td>GDP</td><td>January 28</td><td>8:31:03am</td></tr><tr><td>Unknown</td><td>March 5</td><td></td></tr></table>')
    q=Tables();q.feed('<table><tr><th>Year 2026</th><th>Release</th></tr><tr><td>One</td><td>GDP</td></tr></table>')
    x=analyze(p.tables,q.tables,[]);assert x['unknown_posting_time']==1 and x['four_documented_2021_cases'][0]['posted_minus_scheduled_seconds']==63
    print('2 synthetic missing/clock checks passed')
if __name__=='__main__':
    self_test()
    p,pr,ps=get(POST);s,sr,ss=get(SCHED)
    info=analyze(p,s,[])
    info.update(sources=[{'url':POST,'received_at':pr,'sha256':ps},{'url':SCHED,'received_at':sr,'sha256':ss},{'url':HIST,'purpose':'archived 2021 official schedule'}])
    pathlib.Path(__file__).with_name('bea_release_clock_qc_result.json').write_text(json.dumps(info,indent=2)+'\n')
    print(json.dumps(info,indent=2))

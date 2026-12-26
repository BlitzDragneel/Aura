from monthly_5m_prestage_v4 import *
def make(rows):
 b=io.BytesIO()
 with zipfile.ZipFile(b,'w') as z:z.writestr('TESTUSDT-5m-2018-02.csv','\n'.join(','.join(map(str,r)) for r in rows))
 return b.getvalue()
t=1517443200000
def row(t,cl=299999,n=1,q='2'):return [t,0,0,0,0,0,t+cl,q,n,0,0,0]
z=parse(make([row(t),row(t+300000),row(t+599000)]),'TESTUSDT','2018-02')
assert z['first_trade_count']==1 and z['offgrid_rows']==1 and z['daily']['2018-02-01']==['6',3]
z=parse(make([row(t,cl=100),row(t+300000,cl=300999)]),'TESTUSDT','2018-02')
assert z['first_trade_count'] is None and len(z['nonstandard_close_rows'])==2
z=parse(make([row(t,n=0,q='0')]),'TESTUSDT','2018-02');assert z['state']=='inactive_zero_trade'
for rr in ([row(t),row(t)],[row(t,cl=600001)],[row(t,n=0,q='2')],[row(t-300000)]):
 try:parse(make(rr),'TESTUSDT','2018-02')
 except ValueError:pass
 else:raise AssertionError(rr)
print('PASS 7 synthetic monthly archive safeguards')

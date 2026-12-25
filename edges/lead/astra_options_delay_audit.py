"""Synthetic source audit: no market queries, no real trades, no raw account state.
Run from active Aura checkout: PYTHONPATH=. python /path/to/this.py.
Official Deribit 2026-11-10 change delays ALL public OI eight hours.
"""
import datetime as dt
import tempfile
from pathlib import Path
from edges.observer import options_rec as O
NOW=dt.datetime(2026,12,25,7,tzinfo=dt.timezone.utc)
class Resp:
    def __init__(self,d):self.d=d
    def json(self):return self.d
class Client:
    def __init__(self,rows):self.rows=rows
    def get(self,url,params):
        if 'deribit' in url:return Resp({'result':self.rows,'usOut':int(NOW.timestamp()*1e6)})
        return Resp({'data':[[int(NOW.timestamp()*1000),1,1]]})
def r(exp,k,t,oi,u,iv=40,vol=2):
    return {'instrument_name':f'BTC-{exp}-{k}-{t}','open_interest':oi,'volume':vol,'volume_realtime':1,'volume_delayed':1,'mark_iv':iv,'underlying_price':u}
# Same-day expiry, next morning, and near day 14. First underlying is a different expiry.
rows=[r('25DEC26',100,'C',None,100),r('25DEC26',100,'P',8,100),
      r('26DEC26',200,'C',4,201),r('26DEC26',200,'P',6,201),
      r('8JAN27',100,'C',3,200,20),r('8JAN27',100,'P',4,200,22),
      r('8JAN27',200,'C',6,200,40),r('8JAN27',200,'P',6,200,42)]
d=O.deribit(Client(rows),NOW)
# 1. Missing OI is silently imputed zero; denominator incomplete yet emits numeric ratio.
assert d['pc_oi']==round((8+6+4+6)/(4+3+6),4)
print('1: missing OI emitted a numeric put/call ratio (missing call treated as zero)')
# 2. Source provides delayed volume breakdown but recorder stores only mixed aggregate.
assert d['pc_vol']==1. and 'volume_realtime' not in d and 'volume_delayed' not in d
print('2: no volume timing provenance or delayed/realtime breakdown')
# 3. At 07:00 today's 08:00 expiration excluded from near_oi; this measure is NOT expiry signal.
assert d['exp_near']=='2026-12-26' and d['near_oi']==10
print('3: nearest >=24h excludes today’s actual expiry')
# 4. Uses first underlying as moneyness for unrelated expiry, wrong 14d near strikes.
assert d['exp14']=='2027-01-08' and d['under']==100 and d['atm_iv']==21
# nearest chosen expiry underlying 200 means 41 for this fixture.
print('4: first maturity forward price 100 selected ATM IV 21 rather than near-14d forward 200 selecting 41')
# 5. Actual recorder file includes collection minute but not OI observation time (8 hours earlier).
with tempfile.TemporaryDirectory() as tmp:
    O.record(Client(rows),tmp,NOW)
    s=(Path(tmp)/'recorder/options_2026-12-25.csv').read_text()
    assert 'utc,under,pc_oi' in s and '2026-12-25 07:00' in s and 'oi_as_of' not in s and 'exchange_publish' not in s
print('5: collection timestamp only; delayed OI not separately labeled')
print('5 synthetic reporting limitations reproduced.')

import unittest
from hl_l2_01 import *
B=base_ns('20240108',0);T=B+300*NS
def bk(t,I=.6,bid=100,ask=101,depth=10,outer_delay=0):
    return Book(T+int(t*NS),T+int((t+outer_delay)*NS),bid,ask,depth,depth,Decimal(str(I)))
def ev(b):return eval_slot(b,[x.event for x in b],T)
def row(evms,outeroff=0,coin='BTC',bid='100',ask='101',bs='2',az='1'):
    dt=datetime.fromtimestamp(evms/1000+outeroff,timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%f')
    return json.dumps({'ver_num':1,'time':dt,'raw':{'channel':'l2Book','data':{'coin':coin,'time':evms,'levels':[[{'px':bid,'sz':bs,'n':1}],[{'px':ask,'sz':az,'n':1}]]}}}).encode()
class TestHL(unittest.TestCase):
 def test_roster(self):
    r=roster();self.assertEqual((len(r),len(set(r))), (140,140));self.assertEqual(r[:4],[('20240108',0,'BTC'),('20240108',0,'ETH'),('20240122',16,'BTC'),('20240122',16,'ETH')]);self.assertEqual(r[-2:], [('20261122',0,'BTC'),('20261122',0,'ETH')])
 def test_long_quote_and_fee(self):
    z=ev([bk(-11),bk(-10),bk(2),bk(242,bid=103,ask=104)])
    self.assertEqual(z['status'],'scored');self.assertEqual(z['side'],1)
    q=103/101;self.assertAlmostEqual(z['net_bp'],10000*(q-1)-6.5*(1+q));self.assertAlmostEqual(z['stress_net_bp'],10000*(q-1)-10*(1+q))
    q2=104/100;other=10000*(1-q2)-6.5*(1+q2);self.assertAlmostEqual(z['random_expected_net_bp'],(z['net_bp']+other)/2)
 def test_short(self):
    z=ev([bk(-11,-.6),bk(-10,-.7),bk(2),bk(242,bid=97,ask=98)])
    q=98/100;self.assertEqual(z['side'],-1);self.assertAlmostEqual(z['net_bp'],10000*(1-q)-6.5*(1+q))
 def test_exact_threshold(self):
    self.assertEqual(ev([bk(-11,.5),bk(-10,.5),bk(2),bk(242)])['status'],'scored')
 def test_neutral(self):
    self.assertEqual(ev([bk(-11,.6),bk(-10,-.6),bk(2),bk(242)])['status'],'neutral')
 def test_stale_and_no_future(self):
    self.assertEqual(ev([bk(-13),bk(-10),bk(2),bk(242)])['status'],'missing_signal_book')
    self.assertEqual(ev([bk(-11),bk(-9),bk(2),bk(242)])['status'],'missing_signal_book')
    self.assertEqual(ev([bk(-11),bk(-10,outer_delay=11),bk(2),bk(242)])['status'],'missing_signal_book')
 def test_first_quote_no_substitute(self):
    self.assertEqual(ev([bk(-11),bk(-10),bk(2,depth=.1),bk(3),bk(243)])['status'],'nonentry')
    self.assertEqual(ev([bk(-11),bk(-10),bk(2,outer_delay=11),bk(3),bk(243)])['status'],'nonentry')
 def test_missing_entry(self):
    self.assertEqual(ev([bk(-11),bk(-10),bk(4.1),bk(244.1)])['status'],'nonentry')
 def test_unresolved_exit(self):
    self.assertEqual(ev([bk(-11),bk(-10),bk(2),bk(244.1)])['status'],'unresolved')
    self.assertEqual(ev([bk(-11),bk(-10),bk(2),bk(242,depth=.1),bk(243)])['status'],'unresolved')
 def test_horizon_and_no_overlap(self):
    z=ev([bk(-11),bk(-10),bk(4),bk(246)])
    self.assertEqual(z['exit_event_offset_ms'],246000);self.assertLess(z['exit_event_offset_ms'],300000)
 def test_parser_duplicate(self):
    a=B//MS+1000;s=row(a)+b'\n'+row(a,outeroff=.001)
    books,qc=parse_book_rows(s,'20240108',0,'BTC');self.assertEqual(len(books),1);self.assertEqual(qc['duplicate_identical'],1)
    with self.assertRaises(ValueError):parse_book_rows(row(a)+b'\n'+row(a,outeroff=.001,bid='99'),'20240108',0,'BTC')
 def test_parser_bad(self):
    a=B//MS+1000
    for raw in [row(a,coin='ETH'),row(a,bid='101'),row(a)+b'\n'+row(a-1),row(a,outeroff=-2)]:
        with self.assertRaises(ValueError):parse_book_rows(raw,'20240108',0,'BTC')
 def test_event_before_hour(self):
    a=B//MS
    b,q=parse_book_rows(row(a-1000,outeroff=2)+b'\n'+row(a+3000),'20240108',0,'BTC')
    self.assertEqual(q['event_outside_hour'],1)
 def test_missing_day_cluster(self):
    a=[failed_file(*r,'fixture') for r in roster()]
    for f in a[:2]:
        f['status']='valid_file';f['slots']=[{'minute':m,'status':'neutral'} for m in MINUTES]
    z=summary(a);self.assertEqual(z['complete_days'],1);self.assertEqual(z['primary_day_mean_sum_bp'],0);self.assertEqual(z['incomplete_days'],69);self.assertFalse(z['pass'])
 def test_partial_roster_rejected(self):
    with self.assertRaises(ValueError):summary([failed_file(*roster()[0],'fixture')])
 def test_unresolved_gate_and_penalty(self):
    files=[failed_file(*r,'fixture') for r in roster()]
    for f in files:
        f['status']='valid_file';f['slots']=[{'minute':m,'status':'neutral'} for m in MINUTES]
    files[0]['slots'][0]={'minute':5,'status':'unresolved'}
    z=summary(files);self.assertEqual(z['all_scored_mean_with_unresolved_stress_minus500bp'],-500);self.assertFalse(z['gate_results']['no_unresolved']);self.assertEqual(z['complete_days'],69)
if __name__=='__main__':unittest.main()

"""Fixture-only settlement clock guard for frozen research. No prices or fills read.
Indexes are exact UTC five-minute opens. Only proof-backed credit timestamps
can enable a successor sale; a planned or completion notice alone cannot.
"""
from decimal import Decimal
def settle(entry_index,old_open,successor_open,*,halt_index=None,ratio=None,
           credit_actual_index=None,credit_known_index=None,credit_proof=False,
           permitted_successor=False,coverage_complete_through=None):
    # 4h planned hold; 24h grace inclusive.
    start=entry_index+48;deadline=start+288
    e=old_open.get(entry_index)
    def price(v):
        if v is None:return None
        x=Decimal(str(v));return x if x.is_finite() and x>0 else None
    e=price(e)
    if e is None or (halt_index is not None and entry_index>=halt_index):return {'state':'missing_entry'}
    for j in range(start,deadline+1):
        if coverage_complete_through is None or j>coverage_complete_through:
            return {'state':'right_censored','index':None}
        # A missing bar is not a trade; don't use pre-halt last price.
        if halt_index is None or j<halt_index:
            if (x:=price(old_open.get(j))) is not None:return {'state':'old_exit','index':j,'gross_return':x/e-1}
        elif permitted_successor and credit_proof and credit_actual_index is not None and credit_known_index is not None:
            if j>=max(credit_actual_index,credit_known_index) and ratio is not None:
                q=price(ratio)
                if q is None:raise ValueError('ratio must be positive')
                if (x:=price(successor_open.get(j))) is not None:
                    return {'state':'successor_exit','index':j,'gross_return':q*x/e-1}
    if coverage_complete_through is None or coverage_complete_through<deadline:return {'state':'right_censored','index':None}
    return {'state':'mechanical_stress_not_realized_loss','index':None,'gross_return':Decimal(-1)}
def fixtures():
    old={0:100};s=48;d=s+288;count=0
    def ck(v):
        nonlocal count
        assert v;count+=1
    def run(**kw):
        a=dict(halt_index=40,ratio='2',credit_actual_index=60,credit_known_index=62,credit_proof=True,permitted_successor=True,coverage_complete_through=d)
        a.update(kw);return settle(0,old,{48:70,60:60,62:55,d:45},**a)
    x=run();ck(x['state']=='successor_exit' and x['index']==62 and x['gross_return']==Decimal('.1'))
    ck(run(credit_proof=False)['state']=='mechanical_stress_not_realized_loss')
    ck(run(credit_actual_index=None)['state']=='mechanical_stress_not_realized_loss')
    ck(run(credit_known_index=None)['state']=='mechanical_stress_not_realized_loss')
    ck(run(permitted_successor=False)['state']=='mechanical_stress_not_realized_loss')
    ck(run(credit_known_index=d)['index']==d)
    ck(run(credit_known_index=d+1)['state']=='mechanical_stress_not_realized_loss')
    ck(run(credit_known_index=d+1,coverage_complete_through=d-1)['state']=='right_censored')
    ck(settle(0,{0:100,48:90},{},halt_index=49,coverage_complete_through=d)['state']=='old_exit')
    ck(settle(0,{0:100,48:90},{},halt_index=48,coverage_complete_through=d)['state']=='mechanical_stress_not_realized_loss')
    ck(settle(0,{0:100,49:110},{},coverage_complete_through=d)['index']==49)
    ck(settle(0,{0:100},{},coverage_complete_through=d-1)['state']=='right_censored')
    ck(run(halt_index=0)['state']=='missing_entry')
    ck(run(coverage_complete_through=61)['state']=='right_censored')
    ck(run(ratio=None)['state']=='mechanical_stress_not_realized_loss')
    print('PASS',count,'synthetic exit clock assertions; mechanical stress separated, no market score')
if __name__=='__main__':fixtures()

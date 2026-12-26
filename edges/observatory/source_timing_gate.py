"""Research-only source timing gate. No signal/order execution or production integration."""
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional
import math, unittest

@dataclass(frozen=True)
class Observation:
    observation_id:str
    source:str
    instrument:str
    event_at:Optional[str]
    published_at:Optional[str]
    received_at:Optional[str]
    vintage:str   # first_release, revision, market_update
    quality:str  # verified, stale, frozen, unknown, conflict
    original_observation_id:Optional[str]=None
    # An exchange's event timestamp may equal its source-published timestamp ONLY if documented.

def instant(value):
    if not isinstance(value,str):raise ValueError('clock_missing')
    v=datetime.fromisoformat(value)
    if v.tzinfo is None or v.utcoffset() is None:raise ValueError('clock_timezone_missing')
    return v.astimezone(timezone.utc)

def timing_gate(o,decision_at,expected_vintage,max_event_age_s,max_receipt_age_s):
    """A fail-closed eligibility diagnostic, not a prediction.
    Limits must be fixed independently by feature cadence before outcome evaluation.
    Historical vintages without receipt evidence are not intraday-executable.
    """
    issues=[]
    if not all(isinstance(x,str) and x.strip() for x in (o.observation_id,o.source,o.instrument)):issues.append('provenance_missing')
    if o.quality!='verified':issues.append('quality_'+str(o.quality))
    if expected_vintage not in ('first_release','revision','market_update') or o.vintage!=expected_vintage:issues.append('vintage_mismatch')
    if o.vintage=='revision' and (not o.original_observation_id or o.original_observation_id==o.observation_id):issues.append('revision_lineage_missing')
    if o.vintage=='first_release' and o.original_observation_id is not None:issues.append('first_release_with_parent')
    if not all(isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) and v>=0 for v in (max_event_age_s,max_receipt_age_s)):issues.append('age_policy_invalid')
    clocks={}
    for k,v in [('event',o.event_at),('publication',o.published_at),('receipt',o.received_at),('decision',decision_at)]:
        try:clocks[k]=instant(v)
        except (ValueError,TypeError):issues.append(k+'_clock_unknown')
    delays={}
    if len(clocks)==4:
        e,p,r,d=[clocks[k] for k in ('event','publication','receipt','decision')]
        delays={'event_age_s':(d-e).total_seconds(),'publication_delay_s':(p-e).total_seconds(),'delivery_delay_s':(r-p).total_seconds(),'receipt_age_s':(d-r).total_seconds()}
        if not e<=p<=r<=d:issues.append('noncausal_or_clock_inconsistent')
        if 'age_policy_invalid' not in issues:
            if delays['event_age_s']>max_event_age_s:issues.append('event_too_old')
            if delays['receipt_age_s']>max_receipt_age_s:issues.append('receipt_too_old')
    return {'eligible_for_research_feature':not issues,'issues':issues,'delays':delays,'paper_only':True,'trade_signal':False}

class TestGate(unittest.TestCase):
    def setUp(self):
        self.base=dict(observation_id='a',source='source',instrument='BTC/USD',event_at='2026-12-25T12:00:00Z',published_at='2026-12-25T12:00:01Z',received_at='2026-12-25T12:00:02Z',vintage='market_update',quality='verified')
    def gate(self,**changes):
        return timing_gate(Observation(**(self.base|changes)),'2026-12-25T12:00:03Z','market_update',10,2)
    def test_valid(self):self.assertTrue(self.gate()['eligible_for_research_feature'])
    def test_stale_event_fresh_receipt(self):self.assertIn('event_too_old',self.gate(event_at='2026-12-25T11:59:00Z')['issues'])
    def test_stale_receipt(self):self.assertIn('receipt_too_old',self.gate(published_at='2026-12-25T12:00:00Z',received_at='2026-12-25T12:00:00Z')['issues'])
    def test_future_release(self):self.assertIn('noncausal_or_clock_inconsistent',self.gate(published_at='2026-12-25T12:00:04Z')['issues'])
    def test_unknown_receipt(self):self.assertIn('receipt_clock_unknown',self.gate(received_at=None)['issues'])
    def test_no_day_only(self):self.assertIn('event_clock_unknown',self.gate(event_at='2026-12-25')['issues'])
    def test_frozen_quality(self):self.assertIn('quality_frozen',self.gate(quality='frozen')['issues'])
    def test_revision_not_original(self):
        r=self.gate(vintage='revision',original_observation_id='parent')
        self.assertIn('vintage_mismatch',r['issues'])
    def test_revision_lineage(self):
        a=Observation(**(self.base|{'vintage':'revision'}))
        self.assertIn('revision_lineage_missing',timing_gate(a,'2026-12-25T12:00:03Z','revision',10,2)['issues'])
    def test_invalid_policy(self):
        a=Observation(**self.base)
        self.assertIn('age_policy_invalid',timing_gate(a,'2026-12-25T12:00:03Z','market_update',float('nan'),2)['issues'])
    def test_offset_normalization(self):
        self.assertTrue(self.gate(event_at='2026-12-25T08:00:00-04:00')['eligible_for_research_feature'])
if __name__=='__main__':unittest.main()

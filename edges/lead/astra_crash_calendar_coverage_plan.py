"""Synthetic calendar/file-range planner for frozen crash test; no market data.
Not a ranker/scorer, and no actual symbol-month requests until peer list freeze.
Source archive timestamps are five-minute candle opens; features use closes.
"""
from datetime import datetime,timedelta,timezone,date
UTC=timezone.utc;BAR=timedelta(minutes=5);LOOK=timedelta(minutes=15)
def stamp(t):
    if not isinstance(t,datetime) or t.tzinfo is None:raise ValueError('UTC-aware datetime required')
    return t.astimezone(UTC)
def month_start(ym):
    d=date.fromisoformat(ym+'-01')
    return datetime(d.year,d.month,1,tzinfo=UTC)
def next_month(t):
    return datetime(t.year+(t.month==12),t.month%12+1,1,tzinfo=UTC)
def on_look(t):
    return t.second==0 and t.microsecond==0 and t.minute%15==0
def selection_month(look):
    """00:00 first-day look belongs to previous month; new membership first 00:15."""
    t=stamp(look)
    if not on_look(t):raise ValueError('look not on UTC 15-minute grid')
    return (t-LOOK).strftime('%Y-%m') if t.day==1 and t.hour==0 and t.minute==0 else t.strftime('%Y-%m')
def plan_calendar(ym,score_start,score_until_exclusive):
    lo,hi=stamp(score_start),stamp(score_until_exclusive)
    if not on_look(lo) or not on_look(hi) or hi<=lo:raise ValueError('aligned positive scoring interval required')
    m=month_start(ym);n=next_month(m)
    first=max(m+LOOK,lo);end=min(n+LOOK,hi)
    if not first<end:return None
    last=end-LOOK
    # Earliest needed feature close: five previous crash flags + one close
    # lag=12 + 8639 prior hourly-return endpoints + 12-bar previous endpoint
    # + up to three earlier real closes used in carry-forward.
    # Earliest FIVE-MINUTE OPEN one bar before that = 8672 bars before first look.
    earliest_open=first-BAR*(5+12+(8640-1)+12+3+1)
    latest_entry_open=last+BAR
    latest_due_open=latest_entry_open+timedelta(hours=4)
    latest_grace_open=latest_due_open+timedelta(hours=24)
    # Include the full 5m candle starting at the final allowed sale timestamp.
    # This permits validating trade count/coverage without peeking at later prices.
    source_end_exclusive=latest_grace_open+BAR
    months=[];p=datetime(earliest_open.year,earliest_open.month,1,tzinfo=UTC)
    while p<source_end_exclusive:
        months.append(p.strftime('%Y-%m'));p=next_month(p)
    return dict(month=ym,first_look=first.isoformat(),last_look=last.isoformat(),
        warmup_open_start=earliest_open.isoformat(),latest_entry_open=latest_entry_open.isoformat(),
        latest_planned_exit_open=latest_due_open.isoformat(),latest_grace_exit_open=latest_grace_open.isoformat(),
        source_coverage_until_exclusive=source_end_exclusive.isoformat(),candidate_archive_months=months,
        lifetime_observation_count_note='Separate >=8640 prior actual observations rule. If recent exact window has fewer, extend earlier same-identity history until enough or verified listing origin; never assume count and do not bridge reset/halt. Unknown archive coverage stays unknown.',
        scope='Calendar envelope only; segment identity intervals, current frozen membership, holder-credit and exact archive coverage remain separate review gates.')
def test():
    score_start=datetime(2018,1,1,tzinfo=UTC);end=datetime(2026,12,1,tzinfo=UTC)
    p=plan_calendar('2018-01',score_start,end)
    assert p['first_look']=='2018-01-01T00:15:00+00:00'
    assert p['last_look']=='2018-02-01T00:00:00+00:00'
    assert selection_month(datetime(2018,2,1,tzinfo=UTC))=='2018-01'
    assert selection_month(datetime(2018,2,1,0,15,tzinfo=UTC))=='2018-02'
    assert p['warmup_open_start']=='2017-12-01T21:35:00+00:00'
    assert p['candidate_archive_months']==['2017-12','2018-01','2018-02']
    p=plan_calendar('2026-11',score_start,end)
    assert p['last_look']=='2026-11-30T23:45:00+00:00'
    assert p['latest_entry_open']=='2026-11-30T23:50:00+00:00'
    assert p['latest_planned_exit_open']=='2026-12-01T03:50:00+00:00'
    assert p['latest_grace_exit_open']=='2026-12-02T03:50:00+00:00'
    assert p['source_coverage_until_exclusive']=='2026-12-02T03:55:00+00:00'
    assert p['candidate_archive_months']==['2026-10','2026-11','2026-12']
    assert plan_calendar('2027-01',score_start,end) is None
    leap=plan_calendar('2024-02',score_start,end)
    assert leap['last_look']=='2024-03-01T00:00:00+00:00'
    assert leap['candidate_archive_months']==['2024-01','2024-02','2024-03']
    try:selection_month(datetime(2024,1,1,0,5,tzinfo=UTC))
    except ValueError:pass
    else:raise AssertionError('off-grid accepted')
    print('PASS 16 synthetic calendar coverage assertions; no price or rank read')
if __name__=='__main__':test()

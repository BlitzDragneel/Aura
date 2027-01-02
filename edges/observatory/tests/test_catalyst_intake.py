import copy
import pytest
from edges.observatory import catalyst_intake as C
R="2027-01-02T13:00:00Z"
def event():
    return dict(event_id="fixture_1",category="geopolitics_energy",status="confirmed",
                event_at=None,summary="Synthetic port closure",markets=["WTI","BRENT"],
                mechanism="Potential physical supply disruption",market_clock="weekend; not regular futures",
                sources=[dict(publisher="fixture",url="https://example.org/source",published_at="2027-01-02T12:00:00Z")])
def test_dedup_revision_and_no_signal():
    l=C.blank();e=event()
    assert C.ingest(l,e,R)
    assert not C.ingest(l,e,"2027-01-02T13:15:00Z")
    assert C.ingest(l,dict(e,status="resolved"),"2027-01-02T13:30:00Z")
    r=l["events"]["fixture_1"]
    assert r["first_seen_at"]==R and len(r["versions"])==2
    assert all(not x["trade_signal"] and not x["executable_quote"] for x in r["versions"])
@pytest.mark.parametrize("mut",[
    {"status":"buy"}, {"markets":["unknown"]}, {"event_at":"2027-01-03T00:00:00Z"},
    {"sources":[dict(publisher="x",url="http://example.org")]}
])
def test_invalid_claims_fail_closed(mut):
    with pytest.raises(ValueError): C.ingest(C.blank(),dict(event(),**mut),R)
def test_future_publication_is_rejected():
    e=event();e["sources"][0]["published_at"]="2027-01-03T00:00:00Z"
    with pytest.raises(ValueError): C.ingest(C.blank(),e,R)
def test_backward_receipt_rejected():
    l=C.blank();C.ingest(l,event(),R)
    with pytest.raises(ValueError): C.ingest(l,event(),"2027-01-02T12:59:59Z")
def test_coverage_requires_all_categories():
    l=C.blank()
    with pytest.raises(ValueError):C.append_scan(l,{"macro_policy":"checked"},R)
    cov={k:"checked" for k in C.CATEGORIES};C.append_scan(l,cov,R)
    assert l["scan_history"][0]["coverage"]==cov

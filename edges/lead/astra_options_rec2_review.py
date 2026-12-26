"""Independent review using exact Claude options_rec2.py 5be0a5c1bcc264cb0925cb6a70e562a4f25ebc67.
Run from directory with edges/observer/{options_rec.py,options_rec2.py,test_options_rec2.py}.
Synthetic only; no network, no live orders, no writes outside temp.
"""
import datetime as dt
import tempfile
from pathlib import Path
from edges.observer import options_rec2 as r2, test_options_rec2 as peer
NOW=peer.NOW
peer.test_strikes_come_from_the_chosen_expirys_own_forward()
peer.test_missing_open_interest_stays_missing()
peer.test_the_times_and_both_expiries_are_kept()
with tempfile.TemporaryDirectory() as td:
    peer.test_a_failed_read_is_a_row_that_says_so(Path(td))
print("PASS all four actual peer tests with temporary FS")
# An incomplete option family has no put rows; reports 0.0 despite no put coverage.
c=[peer.opt("8JAN27",200,"C",200.0,oi=12.,vol=2.)]
o=r2.summarise(peer.reply(c),NOW,NOW)
assert o["pc_oi"]==0.0 and o["pc_vol"]==0.0 and o["oi_missing"]==0
print("GAP: missing entire put side appears valid zero",o["pc_oi"],o["pc_vol"])
# A negative numeric open interest is malformed but passes _num and enters ratios.
rows=[peer.opt("8JAN27",200,"C",200.0,oi=12.),peer.opt("8JAN27",200,"P",200.0,oi=-2.)]
o=r2.summarise(peer.reply(rows),NOW,NOW)
assert o["pc_oi"]==-0.1667 and o["oi_missing"]==0
print("GAP: negative OI accepted as valid",o["pc_oi"])
# No 10% OTM strikes, both choices are ATM; skew nevertheless present.
o=r2.summarise(peer.reply([peer.opt("8JAN27",200,"C",200.,iv=30.),peer.opt("8JAN27",200,"P",200.,iv=45.)]),NOW,NOW)
assert o["atm_k"]==200. and o["skew10"]==15.0
print("GAP: ATM-only put/call IV difference labeled skew10",o["skew10"])
# Duplicate contract row doubles OI and affects ratio, no duplicate warning.
rows=[peer.opt("8JAN27",200,"C",200.,oi=12.),peer.opt("8JAN27",200,"P",200.,oi=6.)]
a=r2.summarise(peer.reply(rows),NOW,NOW); b=r2.summarise(peer.reply(rows+[rows[0]]),NOW,NOW)
assert a["pc_oi"]==.5 and b["pc_oi"]==.25 and b["n_opts"]==3
print("GAP: duplicate contract halves put/call ratio",a["pc_oi"],b["pc_oi"])
# OI market coverage is based on got, not as-of; expiry falls between the two timestamps.
got=NOW+dt.timedelta(hours=8)
o=r2.summarise(peer.reply(peer.BASE),NOW,got)
assert o["n_opts"]==8 and o["oi_asof_utc"]=="2026-12-25 17:00" and o["exp_next"]=="2027-01-08"
print("QUALIFIER: current unexpired contract cohort with 8h-delayed OI; not full historical OI universe")
# Same expiry forward-index inconsistency: median selects one without warning.
rows=[peer.opt("8JAN27",200,"C",200.,underlying_index="BTC-8JAN27"),peer.opt("8JAN27",200,"P",100.,underlying_index="SYNTHETIC-OTHER")]
o=r2.summarise(peer.reply(rows),NOW,NOW)
assert o["fwd14"]==200. and o["atm_iv"]==50.0
print("GAP: conflicting forward index/price accepted",o["fwd14_name"],o["fwd14"])
# creation timestamp from removed expired rows; no receipt-vs-source ordering gate.
old=int((NOW-dt.timedelta(days=1)).timestamp()*1000)
rows=[dict(peer.BASE[0],creation_timestamp=old)]+peer.BASE[1:]
o=r2.summarise(peer.reply(rows),NOW,got)
assert o["quote_utc"]=="2026-12-25 01:00:00" and o["n_opts"]==8
print("GAP: quote_utc includes removed expired contracts",o["quote_utc"])
print("Official release 10 Nov 2026 https://support.deribit.com/hc/en-us/articles/40275495462301-10-November-2026: delayed block volume creates mixed-time 24h aggregate; save volume_realtime and volume_delayed separately. Approximate asked-8h is not independently timestamped OI event.")

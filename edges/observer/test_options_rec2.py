import csv
import datetime as dt

from edges.observer import options_rec, options_rec2 as r2

NOW = dt.datetime(2026, 12, 26, 1, 0, tzinfo=dt.timezone.utc)


def opt(code, k, t, f, oi=10.0, vol=1.0, iv=50.0, **x):
    return dict(instrument_name=f"BTC-{code}-{k}-{t}", open_interest=oi, volume=vol, mark_iv=iv, underlying_price=f, underlying_index=f"BTC-{code}",
                creation_timestamp=int(NOW.timestamp() * 1000)) | x


def reply(rows):
    return dict(result=rows, usOut=int(NOW.timestamp() * 1e6))


BASE = [opt("26DEC26", 100, "C", 100.0, iv=20), opt("26DEC26", 100, "P", 100.0, iv=22)] + \
       [opt("8JAN27", k, t, 200.0, iv=v) for k, t, v in ((100, "C", 21), (100, "P", 21), (180, "P", 45), (180, "C", 44), (200, "C", 40), (200, "P", 42), (220, "C", 38), (220, "P", 39))]


def test_strikes_come_from_the_chosen_expirys_own_forward():
    o = r2.summarise(reply(BASE), NOW, NOW)
    assert (o["fwd14"], o["fwd14_name"], o["atm_k"], o["atm_iv"], o["skew10"]) == (200.0, "BTC-8JAN27", 200.0, 41.0, 7.0)

    class C:
        def get(self, *a, **k): return type("R", (), dict(json=lambda s: reply(BASE)))()
    assert options_rec.deribit(C(), NOW)["atm_iv"] == 21.0                      # the old recorder's fault, kept for its old column


def test_missing_open_interest_stays_missing():
    o = r2.summarise(reply(BASE + [opt("8JAN27", 240, "C", 200.0, oi=None)]), NOW, NOW)
    assert o["oi_missing"] == 1 and o["pc_oi"] == "" and o["maxpain24"] == "" and o["oi24"] == ""
    assert o["pc_vol"] != "" and o["maxpain_next"] == 100.0
    z = r2.summarise(reply([x | dict(open_interest=0.0) for x in BASE]), NOW, NOW)
    assert z["oi_missing"] == 0 and z["pc_oi"] == "" and z["oi24"] == 0.0        # a real zero is a zero, but no ratio


def test_the_times_and_both_expiries_are_kept():
    o = r2.summarise(reply(BASE), NOW, NOW)
    assert o["oi_asof_utc"] == "2026-12-25 17:00" and o["server_utc"] == o["quote_utc"] == "2026-12-26 01:00:00"
    assert o["exp_next"] == "2026-12-26" and o["hours_to_next"] == 7.0 and o["exp_near24"] == "2027-01-08"
    late = r2.summarise(reply(BASE), NOW, NOW + dt.timedelta(hours=8))
    assert late["exp_next"] == "2027-01-08" and late["n_opts"] == 8                # an expired option is out


def test_a_failed_read_is_a_row_that_says_so(tmp_path):
    class C:
        def get(self, *a, **k): raise OSError
    r2.record(C(), tmp_path, NOW)
    rows = list(csv.DictReader((tmp_path / "recorder/options2_2026-12-26.csv").open()))
    assert rows[0]["source"] == "failed: OSError" and rows[0]["pc_oi"] == "" and list(rows[0]) == r2.COLS

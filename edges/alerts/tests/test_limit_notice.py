from edges.alerts import paper_trades as P


def test_confirmed_limit_is_not_an_entry_instruction():
    t = dict(entry_kind="limit", market="BTW", rule="panic_h1", side="long",
             entry=0.79828596, opened="2026-12-25T03:01:56Z", tf="1h",
             fill_bar="2026-12-25T02:00:00Z", due="2026-12-26T03:00:00Z",
             entry_reach=0.8139, stop=0.399, target=None, entry_late_min=1.9)
    for short in (False, True):
        msg = P.opened_line(t, P.when(t["opened"]), short=short)
        assert "NOT a new signal" in msg and "BUY" not in msg
        assert "0.8139" in msg and "0.7983" in msg
        if not short:
            assert "Fill candle" in msg and "Exact fill time unknown" in msg

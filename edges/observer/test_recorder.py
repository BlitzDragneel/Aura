"""The liquidation count must not stop at OKX's 100 per answer, and must never count one twice."""
import edges.observer.recorder as R

NOW = 1_800_000_000_000


class Fake:
    """an exchange with a known list of liquidations; paged=False ignores the page marker"""
    def __init__(self, ts, paged=True, down_after=None):
        self.d = [dict(ts=str(t), sz="10", bkPx="100", posSide="long" if i % 2 else "short") for i, t in enumerate(sorted(ts, reverse=True))]
        self.paged, self.calls, self.down_after = paged, 0, down_after

    def get(self, url, params=None):
        self.calls += 1; p = params or {}; me = self

        class A:
            status_code = 200 if me.down_after is None or me.calls <= me.down_after else 500

            def json(_):
                x = [d for d in me.d if not (me.paged and "after" in p) or int(d["ts"]) < int(p["after"])]
                return dict(code="0", data=[dict(details=x[:100])])
        return A()


def count(ts, **k):
    f = Fake(ts, **k); r = R.liquidations(f, "BTC-USDT", NOW - 900_000); return (None if r is None else len(r)), f.calls


def test_quiet():
    assert count([NOW - 1000 * i for i in range(30)]) == (30, 1)


def test_busy_is_not_cut_at_100():
    assert count([NOW - 2000 * i for i in range(437)])[0] == 437          # 437 x 2 s = inside 15 minutes


def test_older_than_the_window_left_out():
    assert count([NOW - 5000 * i for i in range(400)])[0] == 181           # 0..900 s inclusive


def test_many_in_the_same_millisecond_across_a_page_edge():
    assert count([NOW - 1000 * i for i in range(95)] + [NOW - 95_000] * 12 + [NOW - 96_000 - i for i in range(50)])[0] == 157


def test_marker_ignored_never_doubles():
    assert count([NOW - 1000 * i for i in range(500)], paged=False)[0] == 100


def test_second_page_down_keeps_the_first():
    assert count([NOW - 1000 * i for i in range(500)], down_after=1)[0] == 100


def test_no_answer_is_blank_not_zero():
    assert count([NOW], down_after=0)[0] is None


def test_none_listed_is_zero():
    assert count([])[0] == 0

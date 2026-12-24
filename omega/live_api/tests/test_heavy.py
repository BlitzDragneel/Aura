"""The low-memory mode answers the same as the usual one, and the service starts without the large libraries."""
import subprocess
import sys

import pytest

from omega_live import heavy
from omega_live.assets import _when
from omega_live.providers import ProviderError


def test_service_starts_without_the_large_libraries():
    code = "import sys, omega_live.app as a; a.create_app(start_background=False); print([m for m in ('pandas','numpy','lightgbm') if m in sys.modules])"
    assert subprocess.run([sys.executable, "-c", code], capture_output=True, text=True).stdout.strip() == "[]"


def test_scouts_are_read_once_per_candle(monkeypatch):
    t, calls = [1_800_000_000.0], []
    monkeypatch.setattr(heavy.time, "time", lambda: t[0])
    s = heavy.HeavyScouts(lambda *a: calls.append(a) or {"n": len(calls)})
    assert s.read("fast", ["btcusdt"]) == s.read("fast", ["BTCUSDT"]) == {"n": 1}
    assert calls == [("scouts", "fast", "BTCUSDT")]
    t[0] += 900
    assert s.read("fast", ["BTCUSDT"]) == {"n": 2}
    with pytest.raises(ValueError):
        s.read("weekly")


def test_a_failed_reading_is_reported_and_not_kept():
    def bad(*a):
        raise ProviderError("down")
    s = heavy.HeavyScouts(bad)
    with pytest.raises(ProviderError):
        s.read("fast")
    s.run = lambda *a: {"ok": 1}
    assert s.read("fast") == {"ok": 1}


def test_helper_process_reports_an_error_as_a_provider_error(monkeypatch):
    class P:
        stdout, stderr = '{"error": "ProviderError: all down"}\n', ""
    monkeypatch.setattr(heavy.subprocess, "run", lambda *a, **k: P)
    with pytest.raises(ProviderError, match="all down"):
        heavy.call("signals")


def test_when_reads_every_way_the_desks_write_the_time():
    want = 1798077600.0
    for x in ("2026-12-24T02:00:00Z", "2026-12-24 02:00:00+00:00", "2026-12-24 02:00:00", "2026-12-24T02:00:00.000000+00:00", "2026-12-24 02:00 UTC"):
        assert _when(x) == want, x


def test_without_a_token_a_public_start_is_locked_not_open():
    code = ("import omega_live.app as a; from fastapi.testclient import TestClient as T; c=T(a.create_app(start_background=False));"
            "print(c.get('/health').json()['auth'], c.get('/crypto/ticker').status_code, c.get('/scouts').status_code)")
    import os
    env = {k: v for k, v in os.environ.items() if k != "OMEGA_API_TOKEN"} | {"OMEGA_API_HOST": "::"}
    run = lambda e: subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=env | e)
    assert run({"OMEGA_API_LOCKED_START": "1"}).stdout.strip() == "True 401 401"
    assert run({}).returncode != 0          # as before: it refuses to start open

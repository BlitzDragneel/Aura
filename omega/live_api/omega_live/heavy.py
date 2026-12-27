"""Runs the two readings that need the large number libraries (the scouts and the tested rules) in a short-lived helper
process, so the service itself stays small. Used when OMEGA_LOW_MEMORY=1 (the Railway copy, which pays for memory).

    python -m omega_live.heavy scouts fast [SYM,SYM]     |     python -m omega_live.heavy signals
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import threading
import time

from .providers import TF_MS, ProviderError
from .release import release

ONE = threading.Lock()       # one helper at a time: memory stays bounded however many ask


def low_memory() -> bool:
    return os.environ.get("OMEGA_LOW_MEMORY") == "1"


def call(*args: str, timeout: float = 150) -> dict:
    try:
        p = subprocess.run([sys.executable, "-m", "omega_live.heavy", *args], capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise ProviderError("the reading took too long; try again")
    finally:
        if low_memory():
            release()
    try:
        out = json.loads(p.stdout.strip().splitlines()[-1])
    except (IndexError, ValueError):
        raise ProviderError("the reading could not be made: " + (p.stderr.strip().splitlines() or ["no answer"])[-1][:200])
    if "error" in out and len(out) == 1:
        raise ProviderError(out["error"])
    return out


class HeavyScouts:
    """Same answers and the same per-candle cache as Scouts.read."""

    def __init__(self, run=call):
        self.run, self._cache = run, {}

    def read(self, speed="fast", symbols=None):
        if speed not in ("fast", "hourly"):
            raise ValueError("speed must be fast or hourly")
        syms = tuple(s.upper() for s in symbols or ())
        with ONE:
            bar = int(time.time() * 1000) // TF_MS["15m" if speed == "fast" else "1h"]
            hit = self._cache.get((speed, syms))
            if hit and hit[0] == bar:
                return hit[1]
            res = self.run("scouts", speed, ",".join(syms))
            if len(self._cache) > 50:
                self._cache.clear()
            self._cache[(speed, syms)] = (bar, res)
            return res


def heavy_signals(run=call) -> dict:
    with ONE:
        return run("signals")


def main(argv: list[str]) -> None:
    from .providers import Crypto, Http
    crypto = Crypto(Http())
    try:
        if argv[0] == "scouts":
            from .scouts import Scouts
            res = Scouts(crypto).read(argv[1], [s for s in (argv[2] if len(argv) > 2 else "").split(",") if s] or None)
        else:
            from .signals import LiveSignals
            res = LiveSignals(crypto).run()
    except Exception as e:  # the parent turns it into the usual 502
        res = {"error": f"{type(e).__name__}: {e}"[:300]}
    print(json.dumps(res))


if __name__ == "__main__":
    main(sys.argv[1:])

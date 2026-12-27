"""Wakes the paper bot when the alarm rings, on the same server and without any key.

The OMEGA site posts the new alarm rows (format: trading-research/watch/ALARM_TO_BOT.md) to /watch/look. This runs the
bot's own look, `python -m edges.bots.alarm`, once, in a short-lived helper process that gets none of this service's
secrets, and hands the finished looks back. PAPER ONLY: the look has no keys and sends no orders.

The door exists only where OMEGA_LOOK=1 (the Railway copy, which has no public address; the site does not pass /watch on).
"""
from __future__ import annotations

import glob
import json
import os
import re
import signal
import subprocess
import sys
import threading

from fastapi import APIRouter, Body, HTTPException

from .heavy import ONE
from .release import release

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
ID = re.compile(r"^\d{8}T\d{4}Z-[A-Z0-9]{1,15}(-late)?$")
SAFE_ENV = ("PATH", "LANG", "LC_ALL", "TZ", "SSL_CERT_FILE", "MALLOC_ARENA_MAX", "LD_LIBRARY_PATH")
MAX_BYTES = 64_000


def enabled() -> bool:
    return os.environ.get("OMEGA_LOOK") == "1"


def tidy(look: dict) -> dict:
    """The look as the bot wrote it, except that one which got no candles at all never reads as "nothing fired"."""
    if len(json.dumps(look)) > MAX_BYTES:
        return dict(did="failed", note="the look was too long to keep")
    saw = look.get("saw")
    if isinstance(saw, dict) and saw and all(isinstance(v, str) and v.startswith("no candles") for v in saw.values()) and look.get("candle_errors"):
        return dict(look, did="failed", note=f"no candles came back, {look['candle_errors']} requests failed")
    return look


def run_look(feed: dict, home: str, timeout: float = 170, root: str = ROOT, warm: bool = False) -> tuple[dict, str]:
    """The finished looks by alarm id, and one line on what went wrong (empty when nothing did).
    warm=True only fills the candle cache, so that a real look needs about ten seconds of pages and not two minutes."""
    cache, bars = os.path.join(home, "cache"), os.path.join(home, "bars")
    for d in (home, cache, bars):
        os.makedirs(d, exist_ok=True)
    path = os.path.join(home, "feed.json")
    with open(path, "w") as f:
        json.dump(feed, f)
    env = {k: os.environ[k] for k in SAFE_ENV if k in os.environ}
    env |= dict(HOME=home, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
    note = ""
    p = subprocess.Popen([sys.executable, "-W", "ignore", "-m", "edges.bots.alarm", "--home", home, "--cache", cache, "--bars", bars, "--feed", path, "--fast", "--no-own", *(["--warm"] if warm else [])], cwd=root, env=env,
                         stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, start_new_session=True)
    try:
        _, err = p.communicate(timeout=timeout)
        if p.returncode:
            note = "the look stopped: " + ((err or "").strip().splitlines() or [f"exit code {p.returncode}"])[-1][:200]
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        p.communicate()
        note = f"the look took longer than {int(timeout)} seconds"
    release(home)
    want, out = {a["id"] for a in feed["alarms"]}, {}
    for f in sorted(glob.glob(os.path.join(home, "looks", "*.json")))[-2:]:
        try:
            data = json.load(open(f))
        except (OSError, ValueError):
            continue
        rows = data.get("looks", data) if isinstance(data, dict) else data
        rows = [dict(v, id=k) if isinstance(v, dict) else {} for k, v in rows.items()] if isinstance(rows, dict) else rows
        for r in rows if isinstance(rows, list) else []:
            if isinstance(r, dict) and r.get("id") in want:
                out[r["id"]] = tidy(r["look"] if isinstance(r.get("look"), dict) else r)
    return out, note


def keep_warm(home: str = "/tmp/omega-look", run=run_look, first: float = 45, every: float = 7200, stop: threading.Event | None = None):
    """Once after the start and every two hours, in a quiet thread of its own."""
    stop = stop or threading.Event()

    def loop():
        wait = first
        while not stop.wait(wait):
            try:
                with ONE:
                    _, note = run(dict(v=1, alarms=[]), home, warm=True)
            except Exception as e:                          # noqa: BLE001  a failed warm-up must never stop the service
                note = f"{type(e).__name__}: {e}"
            print("paper bot candles: " + (note or "ready"), flush=True)
            wait = 600 if note else every
    threading.Thread(target=loop, daemon=True, name="look-warm").start()
    return stop


def router(home: str = "/tmp/omega-look", run=run_look) -> APIRouter:
    r = APIRouter(prefix="/watch")

    @r.post("/look")
    def look(feed: dict = Body(...)):
        rows = feed.get("alarms")
        if feed.get("v") != 1 or not isinstance(rows, list) or not 1 <= len(rows) <= 200 or not all(isinstance(a, dict) and ID.match(str(a.get("id"))) for a in rows):
            raise HTTPException(422, "not an alarm feed")
        with ONE:                                          # one helper at a time: memory stays bounded
            looks, note = run(feed, home)
        return dict(looks=looks, note=note)

    return r

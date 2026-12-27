"""Letting go of the system's file copies changes no file and never stops a look."""
import hashlib
import json
import os

from omega_live import heavy, release, watch


def test_files_stay_the_same_and_odd_ones_are_skipped(tmp_path):
    a = tmp_path / "bars" / "a.bin"
    a.parent.mkdir()
    a.write_bytes(os.urandom(300_000))
    (tmp_path / "gone").symlink_to(tmp_path / "nowhere")
    (tmp_path / "loop").symlink_to(tmp_path)
    os.mkfifo(tmp_path / "pipe")                              # must not hang on it
    was = hashlib.md5(a.read_bytes()).hexdigest()
    assert release.release(str(tmp_path), dirs=[str(tmp_path)]) >= 1
    assert hashlib.md5(a.read_bytes()).hexdigest() == was
    assert release.release(dirs=[str(tmp_path / "missing")]) == 0


def test_helpers_let_go_after_they_end(tmp_path, monkeypatch):
    seen = []
    monkeypatch.setattr(watch, "release", lambda *h: seen.append(h))
    watch.run_look(dict(v=1, alarms=[]), str(tmp_path / "home"), timeout=20, root=str(tmp_path))   # no such module: it fails, quietly
    assert seen == [(str(tmp_path / "home"),)]

    monkeypatch.setattr(heavy, "release", lambda *h: seen.append("heavy"))
    monkeypatch.setattr(heavy.subprocess, "run", lambda *a, **k: type("P", (), dict(stdout=json.dumps(dict(ok=1)), stderr=""))())
    monkeypatch.setenv("OMEGA_LOW_MEMORY", "1")
    assert heavy.call("signals") == dict(ok=1) and seen[-1] == "heavy"
    monkeypatch.setenv("OMEGA_LOW_MEMORY", "0")
    n = len(seen)
    heavy.call("signals")
    assert len(seen) == n                                     # Render's copy is left as it was

"""Gives back the memory that a finished helper leaves behind.

The helpers (heavy.py, watch.py) load large number libraries and write candle files, then end. The system keeps its own
copies of those files in memory, and Railway bills them to this service until somebody lets go of them: about 180 MB
from the first warm-up on, against about 70 MB for the service itself. This only tells the system that the copies are
not needed. No file changes, and the next helper simply reads them from the disk again.
"""
from __future__ import annotations

import os
import sysconfig

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


def places(*homes: str) -> list[str]:
    return [sysconfig.get_paths()["purelib"], sysconfig.get_paths()["stdlib"], os.path.join(ROOT, "edges"), *homes]


def release(*homes: str, dirs: list[str] | None = None) -> int:
    """Lets go of the system's copies of every file under the helpers' folders. Returns how many files it went through."""
    if not hasattr(os, "posix_fadvise"):
        return 0
    n, seen = 0, set()
    fresh = tuple(os.path.realpath(h) for h in homes)
    for top in dirs if dirs is not None else places(*homes):
        for d, subs, files in os.walk(os.path.realpath(top)):
            subs[:] = [s for s in subs if os.path.join(d, s) not in seen]
            seen.add(d)
            for name in files:
                try:
                    fd = os.open(os.path.join(d, name), os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
                except OSError:
                    continue
                try:
                    if d.startswith(fresh):
                        os.fdatasync(fd)                      # a file just written can only be let go once it is on the disk
                    os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED)
                    n += 1
                except OSError:
                    pass
                finally:
                    os.close(fd)
    return n

"""Scheduled FOMC decision days from saved federalreserve.gov pages. Usage: python -m edges.data.fomc_dates <dir with 1994.htm..2020.htm and cal.htm> > edges/data/fomc_dates.csv"""
import re
import sys
from pathlib import Path

import pandas as pd

txt = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h)).strip()


def main(z):
    out = []
    for y in range(1994, 2021):
        for v in map(txt, re.findall(r"<h5[^>]*>(.*?)</h5>", (Path(z) / f"{y}.htm").read_text(errors="ignore"), re.S)):
            m = re.fullmatch(r"([A-Z][a-z]+) (\d+)(?:-(?:([A-Z][a-z]+) )?(\d+))? Meeting - (\d{4})", v)
            if m: out.append(pd.Timestamp(f"{m[3] or m[1]} {m[4] or m[2]} {m[5]}"))
            m = re.fullmatch(r"[A-Z][a-z]+/([A-Z][a-z]+) \d+-(\d+) Meeting - (\d{4})", v)          # "Jan/Feb 31-1 Meeting - 2017"
            if m: out.append(pd.Timestamp(f"{m[1][:3]} {m[2]} {m[3]}"))
    h = (Path(z) / "cal.htm").read_text(errors="ignore"); parts = re.split(r"(20\d\d) FOMC Meetings", h)
    for y, b in zip(parts[1::2], parts[2::2]):
        for mo, da in re.findall(r'fomc-meeting__month[^>]*>(.*?)</div>\s*<div class="fomc-meeting__date[^>]*>(.*?)</div>', b, re.S):
            m = re.fullmatch(r"(\d+)(?:-(\d+))?\*?", txt(da))
            if m: out.append(pd.Timestamp(f"{txt(mo).split('/')[-1][:3]} {m[2] or m[1]} {y}"))
    s = pd.Series(sorted(set(out))); s = s[~((s.shift(-1) - s).dt.days <= 3)]          # Sept 2003 lists a special session the day before the real meeting
    return s


if __name__ == "__main__":
    print("date"); [print(f"{d:%Y-%m-%d}") for d in main(sys.argv[1])]

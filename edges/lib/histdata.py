"""HistData one-minute bid bars on New York time. Files: yearly or monthly M1 ASCII zips in one directory (free download, not to be redistributed).
Stamps are New York time to 2018 and London time minus 5 hours from 2019 (edges/RESULTS.md, E219 correction).   Usage: python -m edges.lib.histdata <zip dir> <out.parquet>"""
import glob, io, sys, zipfile
import pandas as pd


def fix(ix):
    """raw stamps -> New York wall time"""
    new = ix.year >= 2019; ld = (ix + pd.Timedelta(hours=5)).tz_localize("Europe/London", ambiguous="NaT", nonexistent="NaT").tz_convert("America/New_York").tz_localize(None); return ix.where(~new, ld)


def load(folder):
    X = []
    for f in sorted(glob.glob(folder + "/*.zip")):
        z = zipfile.ZipFile(f); n = [a for a in z.namelist() if a.endswith(".csv")][0]; X.append(pd.read_csv(io.BytesIO(z.read(n)), sep=";", header=None, names=list("tohlcv"), dtype={"t": str}))
    x = pd.concat(X); x.index = fix(pd.DatetimeIndex(pd.to_datetime(x.t, format="%Y%m%d %H%M%S"))); x = x.loc[x.index.notna(), list("ohlc")]; return x[~x.index.duplicated()].sort_index()


def sessions(x, need=375):
    """regular sessions 9:30-15:59 as arrays days x 390 (o, h, l, c; gaps carried forward), full days with at least `need` bars only"""
    m = x.index.hour * 60 + x.index.minute - 570; y = x[(m >= 0) & (m < 390) & (x.index.weekday < 5)]; m = y.index.hour * 60 + y.index.minute - 570; D = y.index.normalize(); n = pd.Series(1, D).groupby(level=0).sum()
    ok = n.index[n >= need]; k = D.isin(ok); c = y.c[k].groupby([D[k], m[k]]).last().unstack().reindex(columns=range(390)); f = c.ffill(axis=1)
    get = lambda a: y[a][k].groupby([D[k], m[k]]).last().unstack().reindex(columns=range(390)).fillna(f).bfill(axis=1).values
    return pd.DatetimeIndex(ok), {**{a: get(a) for a in "ohl"}, "c": f.bfill(axis=1).values}


if __name__ == "__main__":
    x = load(sys.argv[1]); x.to_parquet(sys.argv[2]); D, s = sessions(x); q = pd.Series(1, D).groupby(D.year).sum(); print(len(x), "bars; full sessions a year", q.to_dict())
    r = pd.DataFrame(s["h"] / s["l"] - 1, D); g = (pd.Series(D).dt.tz_localize("America/New_York").map(lambda t: t.utcoffset()) - pd.Series(D).dt.tz_localize("Europe/London").map(lambda t: t.utcoffset())).dt.total_seconds().values / 3600 != -5; a = r[g]
    print("sessions in US/Europe clock gap weeks", int(g.sum()), "loudest minute after 9:30 by year", a.groupby(a.index.year).mean().idxmax(axis=1).to_dict())

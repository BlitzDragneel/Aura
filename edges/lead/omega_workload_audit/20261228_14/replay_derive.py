"""Offline source audit only. No Runner import or provider methods; synthetic frames."""
import sys, importlib.util, time, statistics, json
from pathlib import Path
import numpy as np, pandas as pd
from pandas.testing import assert_frame_equal
p=Path(__file__).parent
spec=importlib.util.spec_from_file_location("exact_core",p/"edges/bots/core.py")
core=importlib.util.module_from_spec(spec);sys.modules["exact_core"]=core;spec.loader.exec_module(core)
rng=np.random.default_rng(441)
# Fixed 30 toy instruments, 3,104 15m bins require 9,312 source intervals, matching the broad intraday lookback.
# Preload 9,318 source rows, append 12 complete bins. Include missing/zero-volume rows normalized by exact dense().
N=30; W=9318; STEPS=12
idx=pd.date_range("2026-01-01",periods=W+3*STEPS,freq="5min",tz="UTC")
frames={}
for k in range(N):
    c=100+np.cumsum(rng.normal(.001,.08,len(idx)));v=np.full(len(idx),100.0)
    v[W+4+(k%3)]=0
    d=pd.DataFrame(dict(o=c,h=c+.1,l=c-.1,c=c,v=v,qv=v*c),index=idx)
    if k%2==0: d=d.drop(idx[W+16])
    frames[k]=core.dense(d,"5m")
base={k:core.resample(d.loc[:idx[W-1]],'15m','5m') for k,d in frames.items()}
full_times=[];incremental_times=[]
# Frozen historical rows in this synthetic append-only case. If older rows revise, source changes,
# gaps are repaired, or lookback truncates, invalidate/rebuild; do not substitute this for actual runner.
for j in range(1,STEPS+1):
    end=idx[W+j*3-1]; start=end.floor("15min")
    t=time.perf_counter()
    oracle={k:core.resample(d.loc[:end],"15m","5m") for k,d in frames.items()}
    full_times.append(time.perf_counter()-t)
    t=time.perf_counter()
    candidate={k:pd.concat([base[k].loc[base[k].index<start],core.resample(d.loc[start:end],"15m","5m")]) for k,d in frames.items()}
    incremental_times.append(time.perf_counter()-t)
    for k in range(N):assert_frame_equal(oracle[k],candidate[k],check_freq=False)
    base=candidate
# Explicit check for the exact-boundary ambiguity in the shared wall-clock helper.
b=pd.Timestamp("2026-12-28T14:00:00Z")
boundary={
 'exact_5m':str(core.bar_time(b,"5m")), 'plus_1ms_5m':str(core.bar_time(b+pd.Timedelta(milliseconds=1),"5m")),
 'exact_15m':str(core.bar_time(b,"15m")), 'plus_1ms_15m':str(core.bar_time(b+pd.Timedelta(milliseconds=1),"15m")),
 'exact_1h':str(core.bar_time(b,"1h")), 'plus_1ms_1h':str(core.bar_time(b+pd.Timedelta(milliseconds=1),"1h")),
}
assert core.bar_time(b,"5m")==b
assert core.bar_time(b+pd.Timedelta(milliseconds=1),"5m")==b-pd.Timedelta(minutes=5)
for k in ["15m","1h"]:assert core.bar_time(b,k)==b
# A single row on an exactly-current open index is accepted as current despite missing finalization metadata.
assert core.is_current(pd.DataFrame({"c":[100.]},index=[b]),b,"5m")
# Revision counterexample: immutable append assumption must fail closed.
d=frames[0].loc[:idx[W+3*STEPS-1]].copy()
old=d.index[10];d.loc[old,"h"]+=5
oracle=core.resample(d,"15m","5m")
assert not oracle.equals(base[0])
def times(a):return dict(n=len(a),min_ms=round(min(a)*1000,3),median_ms=round(statistics.median(a)*1000,3),max_ms=round(max(a)*1000,3))
result=dict(paper_only=True,synthetic=True,instruments=N,initial_rows_per_symbol=W,steps=STEPS,parity_comparisons=N*STEPS,exact_source_core_sha="9019 bytes, blob 12bb87d12b4c331aa5c1b9409c23e4e92c5bb38d",full=times(full_times),incremental=times(incremental_times),ratio_median=round(statistics.median(full_times)/statistics.median(incremental_times),3),boundary=boundary,revision_counterexample="changed old complete bin is not reflected by append-only update; full rebuild required",caveat="CPU-only 30 synthetic in-memory frames; not network, disk, source arrival, strategy execution, broker, alert or actual provider ACK. No speed claim for production. Incremental candidate only when prior complete rows immutable and same source; gap corrections, source changes, old revisions and rolling-window semantics require invalidation/calculation parity.")
(p/"fixture_result.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
print(json.dumps(result,indent=2))

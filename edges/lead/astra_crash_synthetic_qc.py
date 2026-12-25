"""Synthetic-only implementation QC of frozen crash breadth. No market inputs."""
import numpy as np

def causal_features(close):
    # Input indexed by candle CLOSE time, at a completed five-minute boundary.
    x=np.asarray(close,dtype=float)
    n=x.size; filled=np.full(n,np.nan); age=np.full(n,np.inf)
    last=-10**9
    for i,v in enumerate(x):
        if np.isfinite(v) and v>0:last=i
        if last>=0:
            age[i]=i-last
            if age[i]<=3:filled[i]=x[last]
    obs=np.cumsum(np.isfinite(x)&(x>0))
    hour=np.full(n,np.nan)
    hour[12:]=np.log(filled[12:]/filled[:-12])
    finite=np.isfinite(hour)
    sq=np.where(finite,hour**2,0)
    cumulative=np.r_[0,np.cumsum(sq)]
    count=np.r_[0,np.cumsum(finite)]
    rms=np.full(n,np.nan); values=np.zeros(n,dtype=int)
    for i in range(12,n):
        hi=i-12+1 # inclusive last hour observation ending one hour ago
        lo=max(0,hi-8640)
        values[i]=count[hi]-count[lo]
        if values[i]>=2000:rms[i]=np.sqrt(max(0,cumulative[hi]-cumulative[lo])/values[i])
    meas=(obs>=8640)&(age<=3)&np.isfinite(rms)&(rms>0)
    shock=np.isfinite(hour)&np.isfinite(rms)&(rms>0)&(hour<=-8*rms)
    recent=np.zeros(n,bool)
    for i in range(n):recent[i]=shock[max(0,i-5):i+1].any()
    return filled,age,hour,rms,meas,shock,recent,values

def signal_at(f,look):
    # Only the measurable members in the pre-frozen monthly list enter denominator.
    members=np.asarray([z[4][look] for z in f]);crashed=members & np.asarray([z[6][look] for z in f])
    return bool(members.sum()>=8 and 5*crashed.sum()>=members.sum()),int(members.sum()),int(crashed.sum())

def schedule_fill(opens,look):
    # Input open indexed by OPEN timestamp. Look at k: buy at k+1, then exit k+49.
    entry=look+1
    if entry>=len(opens) or not np.isfinite(opens[entry]):return None
    planned=entry+48
    # At most 24 hours after scheduled exit (288 additional 5m bars), inclusive.
    for j in range(planned,min(planned+288,len(opens)-1)+1):
        if np.isfinite(opens[j]):return entry,j,float(opens[j]/opens[entry]-1)
    if planned+288>=len(opens):return entry,None,None # right-censored; not fabricate total loss.
    return entry,None,-1.0

def run():
    n=10100;k=9000
    # Deterministic non-flat gentle oscillation, zero dependence on any actual asset.
    x=np.exp(0.0003*np.sin(np.arange(n)/19)+0.0002*np.sin(np.arange(n)/7))
    q=x.copy();q[k:]*=.94
    z=causal_features(q);b=causal_features(x)
    assert max(abs(z[3][:k]-b[3][:k])[np.isfinite(z[3][:k])])==0
    assert z[5][k] and not z[5][k-1]
    assert z[3][k]==b[3][k] and z[3][k+11]==b[3][k+11] and z[3][k+12]>b[3][k+12]
    assert signal_at([z,z]+[b]*8,k)==(True,10,2)
    assert signal_at([z]+[b]*7,k)==(False,8,1)
    assert signal_at([z,z]+[b]*5,k)==(False,7,2)
    gap=x.copy();gap[k:k+4]=np.nan;f=causal_features(gap)
    assert np.isfinite(f[0][k:k+3]).all() and np.isnan(f[0][k+3])
    assert f[4][k+2] and not f[4][k+3]
    halted=x.copy();halted[k-4:]=np.nan;h=causal_features(halted)
    assert signal_at([z,z]+[b]*5+[h],k)==(False,7,2)
    assert not b[4][8638] and b[4][8639]
    # A missing observed bar must not be counted as actual historical candle.
    gap_prior=x.copy();gap_prior[111]=np.nan;m=causal_features(gap_prior)
    assert not m[4][8639] and m[4][8640]
    # Prefix invariance; future suffix deliberately extreme.
    cut=k+1;modified=q.copy();modified[cut:]=q[cut:]*10
    a=causal_features(q[:cut]);c=causal_features(modified)
    for lhs,rhs in zip(a,c):assert np.array_equal(lhs,rhs[:cut],equal_nan=True)
    # Open timestamps distinct from close timestamps; no use of prior close as fill.
    prices=np.full(10300,np.nan);prices[k+1]=100;prices[k+49]=110
    assert schedule_fill(prices,k)==(k+1,k+49,.10000000000000009)
    prices[k+49]=np.nan;prices[k+49+288]=95
    assert schedule_fill(prices,k)==(k+1,k+49+288,-.050000000000000044)
    prices[k+49+288]=np.nan
    assert schedule_fill(prices,k)==(k+1,None,-1.)
    assert schedule_fill(prices[:k+70],k)==(k+1,None,None)
    prices[k+1]=np.nan
    assert schedule_fill(prices,k) is None
    print('PASS: causal RMS lag; 20% threshold; denominator; 3-bar carry; observed-count warmup; prefix invariance; exact delayed entry; planned exit and 24h bound; missing entry and right censor. Synthetic only.')
if __name__=='__main__':run()

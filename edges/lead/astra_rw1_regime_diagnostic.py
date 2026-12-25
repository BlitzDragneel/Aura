import argparse
import pandas as pd,numpy as np,math,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
# Research-only: reads a local FRED NASDAQ100 daily CSV; never places trades.
def signals(c):
 sma=c.rolling(200).mean();s5=c.rolling(5).mean()
 vol=np.log(c).diff().rolling(20).std()*np.sqrt(252)
 threshold=vol.rolling(252,min_periods=252).median().shift(1)
 valid=sma.notna()&threshold.notna()&vol.notna()
 up=c>sma;stress=vol>threshold
 state=pd.Series(np.where(valid,np.where(up,np.where(stress,'up/stress','up/calm'),np.where(stress,'down/stress','down/calm')),'warmup'),index=c.index)
 T=up.astype(int).to_numpy();decl=c.diff()<0;D3=(up&decl&decl.shift(1,fill_value=False)&decl.shift(2,fill_value=False))
 D=np.zeros(len(c),int);entered=None
 for t in range(len(c)):
  if entered is not None:
   if c.iloc[t]>s5.iloc[t] or t-entered>=10:entered=None;D[t]=0;continue
   D[t]=1
  elif D3.iloc[t]:entered=t;D[t]=1
 return state,T,D
def record(c,des,side):
 n=len(c);equity_move=np.full(n,np.nan);fin=np.full(n,np.nan)
 equity_move[:-2]=c.to_numpy()[2:]/c.to_numpy()[1:-1]-1
 fin[:-2]=.065/365*(c.index[2:]-c.index[1:-1]).days.to_numpy()
 turnover=np.abs(np.diff(np.r_[0,des]))
 # aligned with decision t; records become fully realized at t+2, transaction cost incurred t+1.
 r=des*(equity_move-fin)-side*turnover
 return r,turnover
def calc(c):
 state,T,D=signals(c);n=len(c)
 rT,_=record(c,T,.00015);rD,_=record(c,D,.00015)
 A=np.zeros(n,int);choice=np.full(n,'flat',dtype=object);n_train=np.zeros(n,int)
 for t in range(n):
  if t<2 or state.iloc[t]=='warmup':continue
  lo=c.index.searchsorted(c.index[t]-pd.DateOffset(years=3),side='left')
  last=t-2
  if last<lo:continue
  ii=np.arange(lo,last+1);ii=ii[state.iloc[ii].to_numpy()==state.iloc[t]]
  # Both strategies must have finite price/cost observations. All stationary candidate zeros retained.
  ii=ii[np.isfinite(rT[ii])&np.isfinite(rD[ii])]
  n_train[t]=len(ii)
  if len(ii)<60:continue
  best=0.
  for name,r,s in [('T',rT,T),('D',rD,D)]:
   u=r[ii];mu=u.mean();sd=u.std(ddof=1)
   stat=mu*np.sqrt(len(u))/sd if sd>0 else 0.
   if mu>best and stat>=1.:
    best=mu;choice[t]=name;A[t]=s[t]
 # ties flat if positive means exactly identical
 # T and D may be identical for a state, equal scores use flat, not arbitrary priority.
 for t in np.flatnonzero(choice!='flat'):
  lo=c.index.searchsorted(c.index[t]-pd.DateOffset(years=3),side='left')
  ii=np.arange(lo,t-1);ii=ii[state.iloc[ii].to_numpy()==state.iloc[t]]
  ii=ii[np.isfinite(rT[ii])&np.isfinite(rD[ii])]
  if len(ii) and rT[ii].mean()==rD[ii].mean():A[t]=0;choice[t]='flat'
 r={}
 for name,p in [('T',T),('D',D),('A',A),('B',np.ones(n,int))]:
  for cost,s in [('base',.00015),('stress',.0005)]:
   r[name+'_'+cost],_=record(c,p,s)
  r[name+'_desired']=p;r[name+'_turnover']=np.abs(np.diff(np.r_[0,p]))
 frame=pd.DataFrame(r,index=c.index);frame['state']=state;frame['choice']=choice;frame['train_n']=n_train;frame['realized_date']=pd.Series(c.index,index=c.index).shift(-2)
 return frame
def weekly(s):
 w=s.dropna().groupby(s.dropna().index.to_period('W-SUN')).sum()
 return float(w.mean()/(w.std(ddof=1)/np.sqrt(len(w)))) if len(w)>1 and w.std(ddof=1)>0 else 0
def stat(frame,p,cost='base'):
 r=frame[p+'_'+cost].dropna();eq=(1+r).cumprod();peak=eq.cummax().clip(lower=1)
 n=len(r);a=(eq.iloc[-1]**(252/n)-1)*100
 return dict(n_days=n,avg_bp=r.mean()*1e4,cagr_pct=a,dd_pct=(eq/peak-1).min()*100,exposed=int(frame[p+'_desired'].sum()),turnover=int(frame[p+'_turnover'].sum()),weekly_t=weekly(r),positive_days=int((r>0).sum()))
def main(csv_path, out_dir):
 out_dir=Path(out_dir);out_dir.mkdir(parents=True,exist_ok=True)
 raw=pd.read_csv(csv_path);dates=pd.to_datetime(raw.iloc[:,0]);c=pd.Series(pd.to_numeric(raw.NASDAQ100,errors='coerce').values,index=dates).dropna()
 assert c.index.is_monotonic_increasing and not c.index.duplicated().any() and (c>0).all()
 r=calc(c)
 # Prefix invariance of decisions; price data are truncated before future returns.
 short=calc(c.loc[:'2018-12-31'])
 for k in ['T_desired','D_desired','A_desired','choice','state']:
  assert r[k].loc[short.index].equals(short[k]),k
 print('PREFIX INVARIANCE PASSED',len(short),'observations','full',len(c),'dates',c.index[0],c.index[-1])
 frame=r.dropna(subset=['realized_date']).copy().set_index('realized_date')
 frame.index=pd.to_datetime(frame.index)
 test=frame.loc['2005-01-01':'2025-12-31'];res={}
 for label,sub in [('2005–15',test.loc[:'2015-12-31']),('2016–25',test.loc['2016-01-01':]),('all',test)]:
  print('PERIOD',label); stats={}
  for p in ['T','D','A','B']:
   stats[p]={v:stat(sub,p,v) for v in ['base','stress']};print(p,json.dumps(stats[p]))
  best=max(['T','D'],key=lambda p:sub[p+'_stress'].mean())
  diff=sub.A_stress-sub[best+'_stress']
  print('increment vs best fixed after stress',best,'bp/day',diff.mean()*1e4,'weekly t',weekly(diff),'choice counts',sub.choice.value_counts().to_dict(),'state counts',sub.state.value_counts().to_dict())
  res[label]={'policies':stats,'best_after_stress':best,'increment_bp':diff.mean()*1e4,'increment_weekly_t':weekly(diff)}
 print('STATE all')
 for state,b in test.groupby('state'):
  print(state,len(b),'T net bp',b.T_base.mean()*1e4,'D',b.D_base.mean()*1e4,'A',b.A_base.mean()*1e4,'choice',b.choice.value_counts().to_dict())
 print('ANNUAL: year, state counts, choices, annual realized net (not selection hindsight)')
 for y,b in test.groupby(test.index.year):
  print(y,b.state.value_counts().to_dict(),b.choice.value_counts().to_dict(),{p:round(((1+b[p+'_base']).prod()-1)*100,3) for p in ['T','D','A']})
 # 2024/2025 specifically D3 performance difference, diagnose states not tune.
 r[['state','choice','T_desired','D_desired','A_desired','T_base','D_base','A_base','T_stress','D_stress','A_stress','realized_date']].loc['2005-01-01':].to_csv(out_dir/'derived.csv')
 (out_dir/'summary.json').write_text(json.dumps(res,indent=2))
if __name__=='__main__':
 parser=argparse.ArgumentParser(description='RW1 paper-only price-proxy regime diagnostic')
 parser.add_argument('--csv',required=True,help='local FRED NASDAQ100 daily close CSV 1986–2025')
 parser.add_argument('--out-dir',required=True,help='local output directory; no automatic uploads')
 args=parser.parse_args();main(args.csv,args.out_dir)

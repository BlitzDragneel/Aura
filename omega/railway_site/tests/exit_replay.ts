// Offline research only. Run with Bun and paths to Binance 1m XAUUSDT monthly zip files.
// Freeze: compare every edge entry to hold. 0.2R activation. No intrabar hindsight.
// One-minute entry delay, then watch from next full minute, matching watcher convention.
// No funding modeled, only OMEGA's cost model. Partial is theoretical for divisible sizes.
import {days,ctx,scan,dayOf,minOf,tradingDay,follow,cost,RULE,type Bar} from '../gold_core.ts';
import {execFileSync} from 'node:child_process';
const M=60000;
export function compare(B:Bar[],s:number,p:number,r:number,until:number){
 const o={s,entry:p,stop:p-s*r,best:0,worst:0};
 const baseline=follow(o,B,until); if(!baseline)return null;
 const net=(x:number,stop=false)=>s*(x-p)-cost(p,stop);
 const hold=net(baseline.out,baseline.why==='stop');
 let peak=0,opp=0,prev=p,trail:number|undefined,fade:number|undefined,partial:number|undefined,turn:number|undefined,scaled:number|undefined;
 for(let i=0;i<B.length-1;i++){
  const [t,open,h,l,c]=B[i],next=B[i+1];
  if(t>=baseline.t||next[0]>=until)break;
  const v=s*(c-p);
  peak=Math.max(peak,v);
  const fill=next[0]>=baseline.t?hold:net(next[1]);
  opp=s*(c-open)<0&&s*(c-prev)<0?opp+1:0;
  if(peak>=.2*r){
   if(v<=peak/2)trail??=fill;
   if(opp>=2)turn??=fill;
   if(i>=3&&s*(c-B[i-3][4])<=0)fade??=fill;
   partial??=(fill+hold)/2;
  }
  if(v>=r*Math.sqrt(Math.max(0,(until-t-M)/(1440*M))))scaled??=fill;
  prev=c;
 }
 return {hold,trail:trail??hold,turn:turn??hold,fade:fade??hold,partial:partial??hold,scaled:scaled??hold,mfe:o.best};
}
if(import.meta.main){
 const files=process.argv.slice(2).sort(),groups=new Map<number,Bar[]>();
 for(const f of files){
 const lines=execFileSync('unzip',['-p',f],{encoding:'utf8',maxBuffer:30e6}).trim().split('\n');
 for(const line of lines){const b=line.split(',',5).map(Number) as Bar;if(!Number.isFinite(b[0]))continue;
 const k=dayOf(b[0]);if(!tradingDay(k))continue;if(!groups.has(k))groups.set(k,[]);groups.get(k)!.push(b)}
 }
 const valid=[...groups].filter(([k,b])=>b.length===1440&&minOf(b[0][0])===0&&b.every((x,i)=>x[0]===b[0][0]+i*M));
 const D=days(valid.flatMap(x=>x[1]));
 for(const [k,b] of valid){
  const date=new Date(k*864e5).toISOString().slice(0,10);
  const x=ctx(D,k);if(!x||D.filter(d=>d.k<k).at(-20)!.k<k-35)continue;
  const five:Bar[]=[];for(let i=0;i<b.length;i+=5){const a=b.slice(i,i+5);five.push([a[0][0],a[0][1],Math.max(...a.map(z=>z[2])),Math.min(...a.map(z=>z[3])),a[4][4]])}
  const g=scan(five,x).find(z=>z.kind==='edge');
  if(!g){console.log(JSON.stringify({date,skip:true}));continue}
  const entry=b.find(z=>z[0]===g.t+M)!;
  console.log(JSON.stringify({date,entry:entry[0],s:g.s,p:entry[1],...compare(b.filter(z=>z[0]>entry[0]),g.s,entry[1],RULE.stop*x.R,b[0][0]+RULE.out*M)}))
 }
}

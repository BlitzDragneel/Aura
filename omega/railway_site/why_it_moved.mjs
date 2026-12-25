// "Why it moved" card. Pure functions, no network. Names what is on record at a move; never says which way price goes next.
// Every input must have been known at `now`. All times are epoch milliseconds.
const MIN = 60000;
export const CUR = { GOLD: ['USD'], BTC: ['USD'], EURUSD: ['USD', 'EUR'], GBPUSD: ['USD', 'GBP'], US500: ['USD'], US30: ['USD'] };
const GROUP = { GOLD: 'gold', BTC: 'bitcoin', EURUSD: 'the dollar', GBPUSD: 'the dollar', US500: 'US shares', US30: 'US shares' };
const fmt = {};
export function clockAt(t, zone) { // minutes after midnight and weekday in a time zone, daylight saving included
  const f = fmt[zone] ||= new Intl.DateTimeFormat('en-GB', { timeZone: zone, hour: '2-digit', minute: '2-digit', weekday: 'short', hourCycle: 'h23' });
  const p = Object.fromEntries(f.formatToParts(t).map(x => [x.type, x.value])); return { m: +p.hour * 60 + +p.minute, wd: p.weekday };
}
export function median(a) { const b = a.filter(Number.isFinite).sort((x, y) => x - y), n = b.length; return n ? (n % 2 ? b[n >> 1] : (b[n / 2 - 1] + b[n / 2]) / 2) : NaN; }
// times the usual: |move| against the median of the last 20 moves at the same clock time; needs 10
export function timesUsual(move, sameClock) { const h = sameClock.slice(-20).map(Math.abs).filter(Number.isFinite); if (h.length < 10 || !Number.isFinite(move)) return NaN; const u = median(h); return u > 0 ? Math.abs(move) / u : NaN; }
export function clockEvent(t, market) {
  const n = clockAt(t, 'America/New_York'), l = clockAt(t, 'Europe/London'); if (n.wd === 'Sat') return null;
  if (n.wd !== 'Sun' && n.m >= 570 && n.m <= 585) return 'the US share market just opened';
  if (n.wd !== 'Sun' && n.m >= 951 && n.m <= 962) return 'the US share market is closing';
  if (n.wd !== 'Sun' && l.m >= 956 && l.m <= 966) return 'the London 4 PM currency fix';
  if (market !== 'BTC' && n.m >= 1080 && n.m <= 1090 && n.wd !== 'Fri') return 'futures just reopened';
  return null;
}
/* s = { now, market, moves:{MKT:{move, times}}, events:[{t,currency,impact,name}], btc?:{net, netTimes, forcedLong, forcedShort, forcedKnown, forcedLine, depthTimes} }
   net: market buys minus sells in the window, dollars. netTimes: against the median of the last 20 at this clock time.
   forcedLine: the level only 2 in 100 windows of the past week reached. depthTimes: orders waiting within 0.25% each side against usual for the hour. */
export function why(s) {
  const me = s.moves[s.market]; if (!me || !Number.isFinite(me.times)) return { state: 'learning', causes: [], also: [] };
  const big = me.times >= 6, sg = Math.sign(me.move), causes = [];
  const ev = (s.events || []).filter(e => CUR[s.market].includes(e.currency) && e.impact === 'high' && e.t <= s.now);
  const inIt = ev.filter(e => s.now - e.t <= 6 * MIN), hour = ev.filter(e => s.now - e.t > 6 * MIN && s.now - e.t <= 60 * MIN);
  if (inIt.length) causes.push({ id: 'news', sure: 'known', text: `${inIt[0].name || 'A scheduled number'} came out` });
  else if (hour.length && s.market !== 'BTC') causes.push({ id: 'after_news', sure: 'likely', text: `still settling after ${hour[0].name || 'a scheduled number'}` });
  const also = []; const ck = clockEvent(s.now, s.market); if (ck) also.push(ck); // busy time anyway: background, never the reason (it was no commoner at big moves)
  const mates = Object.entries(s.moves).filter(([m, v]) => m !== s.market && v && v.times >= 3), g = new Set(mates.map(([m]) => GROUP[m]).filter(x => x !== GROUP[s.market])), twin = mates.some(([m]) => GROUP[m] === GROUP[s.market]);
  if (g.size >= 2) causes.push({ id: 'everything', sure: 'on record', text: `moving together with ${[...g].join(' and ')}` });
  else if (twin) causes.push({ id: 'own_group', sure: 'on record', text: `${GROUP[s.market]} as a whole is moving, not just this one` });
  if (g.size === 1) also.push(`${[...g][0]} is moving too`); // one other market moving is too common to be a reason
  const b = s.market === 'BTC' && s.btc;
  if (b) {
    if (b.netTimes >= 3 && Math.sign(b.net) === sg) causes.push({ id: 'orders', sure: 'on record', text: sg > 0 ? 'buyers are taking whatever is for sale' : 'sellers are hitting every bid' });
    const f = sg > 0 ? b.forcedShort : b.forcedLong; if (b.forcedKnown && b.forcedLine > 0 && f >= b.forcedLine) causes.push({ id: 'forced', sure: 'on record', text: `${sg > 0 ? 'people betting on a fall' : 'people betting on a rise'} are being forced out` });
    if (b.depthTimes <= .7) causes.push({ id: 'thin', sure: 'on record', text: 'few orders are waiting near the price, so it moves easily' });
  }
  return { state: big ? 'big' : 'ordinary', times: me.times, dir: sg, causes, also, unknown: big && !causes.length, headline: !big ? 'Nothing unusual' : causes.length ? causes[0].text : 'No reason on record', after: big ? 'Expect it to stay busier than usual for about 4 hours. Which way is a coin toss.' : '' };
}

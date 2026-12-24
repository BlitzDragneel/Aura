// v6.5.126 changed seven lines of words in CREED's module: which price source is named, and that no key is asked for.
// This puts the old words back, each exactly once, so the tests can still demand that everything else is byte-identical.
const W = [["    if(!key) throw new Error('No prices for this market.');", "    if(!key) throw new Error('No Twelve Data key. Paste one into the TD key field above \u2014 gold and forex cannot be fetched without it. Crypto needs no key.');"],
  ["S.err || 'CREED runs by itself when you open this page. Pick another market above and press Run CREED to change it.'", "S.err || 'Pick your market above, add a Twelve Data key if it is gold or forex, then run.'"],
  ["(isCrypto()?'Binance':window.OMEGA_LAPI.srcName()) +", "(isCrypto()?'Binance':'Twelve Data') +"], ["(isCrypto() ? 'Binance' : window.OMEGA_LAPI.srcName()) +\n", "(isCrypto() ? 'Binance' : 'Twelve Data') +\n"],
  ["(proxy ? proxy + ' proxy' : window.OMEGA_LAPI.srcName())", "(proxy ? proxy + ' proxy' : 'Twelve Data')"], ["(isCrypto() ? 'Binance' : window.OMEGA_LAPI.srcName()) + ' \u00b7 '", "(isCrypto() ? 'Binance' : 'Twelve Data') + ' \u00b7 '"],
  ["kr.placeholder = 'optional';", "kr.placeholder = (v === 'crypto') ? 'not needed for crypto' : 'Twelve Data key';"]];
module.exports = s => W.reduce((x, [n, o]) => { const c = x.split(n).length - 1; if(c > 1) throw new Error('more than once: ' + n); return x.replace(n, () => o); }, s);

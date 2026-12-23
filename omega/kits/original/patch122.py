"""v6.5.122: Trade recorder on the Live market data page, and two data faults fixed. CREED's engine is byte-identical.
 1. TRADE RECORDER (tape122.js, window.OMEGA_TAPE): one row per minute per market with price, dollars bought and sold at
    market, trades, large orders and liquidations, from Binance USD-M futures' live trades (OKX's perpetual as fallback);
    missed minutes filled from Binance's 1-minute candles, recorded minutes checked against them; kept on the device; CSV
    export. Off until Start recording is pressed; then it resumes whenever the app opens. Free, keyless, information only.
 2. Gold/silver fallback (v6.5.118): candles answered by OKX or the Live API carry no buy/sell split, but were passed on with
    "0" bought at market, which the history store kept as "nobody bought" and the cockpit showed as 0.0% aggressive buying
    with all-red volume. They now say unknown: the store keeps them blank, the cockpit draws plain volume and a dash.
 3. Positioning (OMEGA_DERIV): a liquidation in a market whose stored record was not loaded yet replaced that record with an
    empty one, wiping its funding and open-interest history. The record is now loaded first.
 4. Page markup indentation and style-sheet comments removed (about 25 KB), so the app stays under its own 2.8 MB limit.
usage: python3 patch122.py <v6.5.121> <out>
"""
import sys, re, datetime, pathlib
src, dst = sys.argv[1], sys.argv[2]; s = open(src, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140])
    s = s.replace(a, b)


# 1. the recorder: first card on Live market data
rep('      <section class="lower-grid" style="grid-template-columns:1fr; margin-top:6px;"><div class="card"><h2 style="color:var(--gold);">Scheduled events</h2>',
    '      <section class="lower-grid" style="grid-template-columns:1fr; margin-top:6px;"><div class="card"><h2 style="color:var(--gold);">Trade recorder — who is buying and selling now</h2><div id="tapePanel"></div></div></section>\n'
    '      <section class="lower-grid" style="grid-template-columns:1fr; margin-top:18px;"><div class="card"><h2 style="color:var(--gold);">Scheduled events</h2>')
rep("      drawSafe(p, function(){ if(p === 'flow' && window.OMEGA_FLOW) window.OMEGA_FLOW.render(); });\n",
    "      drawSafe(p, function(){ if(p === 'flow' && window.OMEGA_FLOW) window.OMEGA_FLOW.render(); });\n"
    "      drawSafe(p, function(){ if(p === 'flow' && window.OMEGA_TAPE) window.OMEGA_TAPE.draw(); });\n")
J = (pathlib.Path(__file__).parent / 'tape122.js').read_text(encoding='utf-8')
# the notes stay in tape122.js; the app carries a short header and no indentation (the app's own 2.8 MB limit, s109)
J = re.sub(r"/\* ═══ TRADE RECORDER .*?\*/", "/* ═══ TRADE RECORDER (v6.5.122) ═══ one row per minute: price, dollars bought and sold at market, large orders. Source and notes: omega/kits/original/tape122.js */", J, count=1, flags=re.S)
J = '\n'.join(re.sub(r'(?:^|\s{2,})// .*$', '', re.sub(r'\s{3}/\* [^*]*\*/(?= )', '', x)).strip() for x in J.split('\n'))
J = re.sub(r'\n{2,}', '\n', J)
rep('</body>', J + '</body>')

# 2. unknown is not zero
rep("String(qv), 0, '0', '0', '0']; }", "String(qv), 0, 'NaN', 'NaN', '0']; }   // v6.5.122: these sources give no buy/sell split: unknown, not zero")
rep("buy:v > 0 && tb >= 0 ? Math.min(1, tb/v) : 0.5, qv:+k[7] || 0, qb:+k[10] || 0 };", "buy:v > 0 && tb >= 0 ? Math.min(1, tb/v) : null, qv:+k[7] || 0, qb:+k[10] };")
rep("    B.forEach(function(b, i){ var hTot = (VB - VT)*b.v/vmax, hb = hTot*b.buy, x = XL + i*cw + cw*0.12, w = Math.max(0.8, cw*0.76);\n",
    "    B.forEach(function(b, i){ var hTot = (VB - VT)*b.v/vmax, hb = hTot*b.buy, x = XL + i*cw + cw*0.12, w = Math.max(0.8, cw*0.76);\n"
    "      if(b.buy == null){ s += '<rect data-v=\"1\" x=\"' + x.toFixed(1) + '\" y=\"' + (VB - hTot).toFixed(1) + '\" width=\"' + w.toFixed(1) + '\" height=\"' + hTot.toFixed(1) + '\" fill=\"var(--text-dim)\" fill-opacity=\"0.5\"/>'; return; }   // v6.5.122: split unknown\n")
rep("qv > 0 ? (100*qb/qv).toFixed(1) + '%' : '—'", "qv > 0 && isFinite(qb) ? (100*qb/qv).toFixed(1) + '%' : '—'")

# 3. load before writing
rep("    if(!sym || !isFinite(usd)) return;\n    var rec = mem[sym] || (mem[sym] = blank(sym)),",
    "    if(!sym || !isFinite(usd)) return;\n"
    "    if(!mem[sym]){ (liqWait[sym] = liqWait[sym] || load(sym)).then(function(){ delete liqWait[sym]; recordLiq(sym, side, usd, t); }); return; }   // v6.5.122: never write over a stored record that is not loaded yet\n"
    "    var rec = mem[sym],")
rep("  var ws = null, wsState = 'off';\n  function startLiquidations(){", "  var ws = null, wsState = 'off', liqWait = {};\n  function startLiquidations(){")

# 4. room for it: indentation of the page markup and comments in the style sheets go (nothing a browser shows or runs)
def lighter(t):
    out, keep = [], re.split(r'(<script[^>]*>.*?</script>|<textarea.*?</textarea>)', t, flags=re.S)
    for i, x in enumerate(keep):
        if i % 2: out.append(x); continue
        x = re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m[1] + re.sub(r'/\*.*?\*/', '', m[2], flags=re.S) + m[3], x, flags=re.S)
        out.append(re.sub(r'\n\s*\n+', '\n', re.sub(r'\n[ \t]+', '\n', x)))
    return ''.join(out)


s = lighter(s)

now = datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%d %H:%M')
o = re.search(r'v6\.5\.121 (?:·|\\u00b7) build (\d{4}-\d{2}-\d{2} \d{2}:\d{2}) UTC', s).group(1)
for sep in ['·', '\\u00b7']:
    s = s.replace('v6.5.121 ' + sep + ' build ' + o + ' UTC', 'v6.5.122 ' + sep + ' build ' + now + ' UTC')
assert 'v6.5.122 · build' in s and 'v6.5.121 · build' not in s
open(dst, 'w', encoding='utf-8').write(s); print('wrote', dst, now)

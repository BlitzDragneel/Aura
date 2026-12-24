"""v6.5.125: OMEGA moves from Render to Railway (24 Dec 2026). CREED's engine is byte-identical.
 1. The Live API (forex board, bots feed, Academy, auditor) is asked at the Railway address, /live on the same site as the app.
    A saved server that is the old default is treated as the default, so a restored backup does not bring Render back.
 2. The progress board links go to /board.html on the same site.
 3. On the old address a card at the top guides the move (back up, open the new address); on the new address, opened from that
    card, a card takes the backup file. Both use the app's own backup and restore. Nothing is moved or deleted by itself.
 4. The backup also carries two records kept outside the fast store and not downloadable again: the readings log (omega_live)
    and the positioning history (omega_deriv). Downloaded price history is left out: it fetches itself again.
usage: python3 patch125.py <v6.5.124> <out>
"""
import sys, re, datetime
src, dst = sys.argv[1], sys.argv[2]; s = open(src, encoding='utf-8').read()
SITE = 'https://omega-production-819457be.up.railway.app'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140])
    s = s.replace(a, b)


rep("DEF = 'https://omega-live-api.onrender.com'", "DEF = '" + SITE + "/live'", 2)
rep("u = String(u).trim().replace(/\\/+$/, ''); return okServer(u) ? u : DEF; }", "u = String(u).trim().replace(/\\/+$/, ''); return okServer(u) && !/omega-live-api\\.onrender\\.com$/i.test(u) ? u : DEF; }", 2)
rep('<code>https://omega-live-api.onrender.com</code>', '<code>' + SITE + '/live</code>')
rep('placeholder="https://omega-live-api.onrender.com"', 'placeholder="' + SITE + '/live"')
rep('rel="noopener">omega-board.onrender.com</a>', 'rel="noopener">OMEGA progress board</a>', 2)
rep('https://omega-board.onrender.com', SITE + '/board.html', 10)
assert 'onrender.com' not in s.replace('omega-live-api\\.onrender\\.com', '')

# the backup carries the two records that cannot be downloaded again
rep("  function buildBackup(){\n", """  function kept(inc){ return Promise.all([['omega_live','obs'],['omega_deriv','series']].map(function(d){ return new Promise(function(ok){ try{ var r = indexedDB.open(d[0], 1);
    r.onupgradeneeded = function(){ r.result.createObjectStore(d[1], { keyPath:'sym' }); }; r.onerror = function(){ ok([]); };
    r.onsuccess = function(){ var c = r.result; function end(x){ c.close(); ok(x); } try{ var t = c.transaction(d[1], inc ? 'readwrite' : 'readonly'), o = t.objectStore(d[1]), q; if(inc) (inc[d[0]] || []).forEach(function(x){ if(x && x.sym) o.put(x); }); else q = o.getAll(); t.oncomplete = function(){ end(q ? q.result : []); }; t.onerror = t.onabort = function(){ end([]); }; }catch(e){ end([]); } }; }catch(e){ ok([]); } }); })).then(function(a){ return { omega_live:a[0], omega_deriv:a[1] }; }); }
  function buildBackup(){ return buildBase().then(function(b){ return kept().then(function(k){ b.kept = k; return b; }); }); }
  function buildBase(){
""")
rep("return step1.then(function(archived){\n", "return step1.then(function(a){ return kept(Array.isArray((bundle.kept || {}).omega_live) ? bundle.kept : {}).then(function(){ return a; }); }).then(function(archived){\n")

MOVE = r'''<script>
/* v6.5.125: the move from the old address (Render) to the new one (Railway). Uses the app's own backup and restore. */
(function(){ 'use strict'; var NEW = '@SITE@/omega-v6_5-47.html#bring', h = location.hostname, old = h === 'omega-board.onrender.com', bring = location.hash === '#bring' && !old; if(!old && !bring) return;
  function go(){ var page = document.querySelector('main') || document.body, d = document.createElement('div'); d.className = 'card'; d.id = 'moveCard'; d.style.marginBottom = '14px';
    d.innerHTML = old ? '<h2 style="color:var(--gold);">OMEGA has moved. Bring your journal with you</h2><p class="hint" style="margin:0 0 10px;">Do both steps in this browser, on each phone or computer that you use.</p>' +
      '<div class="journal-actions"><button class="btn" type="button" id="mvSave">1. Save my backup file</button> <a class="btn-ghost" id="mvGo" href="' + NEW + '" target="_blank" rel="noopener">2. Open the new address</a></div><p class="hint" id="mvMsg" style="margin:10px 0 0;">Nothing is deleted here. Keys and tokens are left out of the file for safety, so you type those again.</p>'
      : '<h2 style="color:var(--gold);">Bring your journal and settings</h2><p class="hint" style="margin:0 0 10px;">Choose the file named omega-backup that you saved at the old address. It replaces what is in this browser on this address.</p>' +
      '<div class="journal-actions"><label class="btn" for="restoreAllInput" style="cursor:pointer;">Choose my backup file</label> <button class="btn-ghost" type="button" id="mvSkip">I have nothing to bring</button></div><p class="hint" id="mvMsg" style="margin:10px 0 0;"></p>';
    page.insertBefore(d, page.firstChild); var m = document.getElementById('mvMsg'), st = document.getElementById('backupStatus');
    if(old) document.getElementById('mvSave').onclick = function(){ m.textContent = 'Saving…'; window.backupAllData().then(function(b){ var j = []; try{ j = JSON.parse(b.data.omega_journal_v2 || '[]'); }catch(e){} m.textContent = '✓ Saved with ' + (j.length + b.archive.length) + ' journal rows. Now press 2.' + (b.archiveError ? ' ⚠ ' + b.archiveError : ''); }, function(e){ m.textContent = 'Not saved: ' + (e && e.message || e); }); };
    else { document.getElementById('mvSkip').onclick = function(){ history.replaceState(null, '', location.pathname); d.remove(); };
      if(st && window.MutationObserver) new MutationObserver(function(){ m.textContent = st.textContent; if(/^✓ Restored/.test(st.textContent)) history.replaceState(null, '', location.pathname); }).observe(st, { childList:true, characterData:true, subtree:true }); } }
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();
</script>
'''.replace('@SITE@', SITE)
i = s.rindex('</body>'); s = s[:i] + MOVE + s[i:]

now = datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%d %H:%M')
o = re.search(r'v6\.5\.124 (?:·|\\u00b7) build (\d{4}-\d{2}-\d{2} \d{2}:\d{2}) UTC', s).group(1)
for sep in ['·', '\\u00b7']:
    s = s.replace('v6.5.124 ' + sep + ' build ' + o + ' UTC', 'v6.5.125 ' + sep + ' build ' + now + ' UTC')
assert 'v6.5.125 · build' in s and 'v6.5.124 · build' not in s
n = len(s.encode()); assert n < 2.8e6, n
open(dst, 'w', encoding='utf-8').write(s); print('wrote', dst, now, n)

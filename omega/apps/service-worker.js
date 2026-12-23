/* OMEGA service worker: makes the installed app open offline and on a weak signal.
   The app file and icons are cached; when online, the newest app version is fetched first, so updates arrive on the next
   open. v6.5.123: if the newest version has not fully arrived in 6 seconds, the copy on the device opens and the update,
   once down, is used from the next open. Data requests (prices, the Live API, exchanges) are never cached here. */
const CACHE = 'omega-shell-v1', APP = '/omega-v6_5-47.html', CHARTS = '/lightweight-charts-5.0.2.js', WAIT = 6000;
const SHELL = [APP, CHARTS, '/manifest.json', '/icons/omega-192.png', '/icons/omega-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
async function answer(e, path) {
  const c = await caches.open(CACHE), known = SHELL.includes(path), hit = known ? await c.match(path) : null;
  if (hit && path === CHARTS) return hit;                                       // its name carries its version: it never changes
  if (!hit) {
    try { const r = await fetch(e.request); if (r.ok && known) e.waitUntil(c.put(path, r.clone())); return r; }
    catch (err) { const app = e.request.mode === 'navigate' ? await c.match(APP) : null; if (app) return app; throw err; }   // the app only in place of a page, never of a file
  }
  const fresh = fetch(e.request).then(async r => { if (!r.ok) return null; await c.put(path, r); return c.match(path); }).catch(() => null);   // null: keep the copy
  e.waitUntil(fresh);
  return (await Promise.race([fresh, new Promise(r => setTimeout(r, WAIT))])) || hit;
}
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== self.location.origin) return;   // never touch data from other hosts
  e.respondWith(answer(e, u.pathname));
});

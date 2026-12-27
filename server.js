/* The Scroll — web server for Railway.
   1. Serves the app's files, with security headers.
   2. Sends a daily verse notification to each phone that asked for one,
      at the time that person chose, in their own time zone.
   3. Keeps optional logins, so a reader's own things follow them to another
      device (see accounts.js). Reading never needs one.

   A notification sign-up holds only the browser's push address, the chosen
   time and the time zone. It is never linked to a login.
   Settings (Railway variables):
     VAPID_PUBLIC_KEY, VAPID_PRIVATE_KEY  web-push keys (optional: made and kept in DATA_DIR if absent)
     VAPID_SUBJECT                        https:// or mailto: contact for push services
     DATA_DIR                             where subscriptions are kept (a Railway volume)
     PORT                                 set by Railway */
"use strict";
const http = require("http");
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const webpush = require("web-push");

const ROOT = __dirname;
const PORT = +process.env.PORT || 8080;
const DATA_DIR = process.env.DATA_DIR || path.join(ROOT, ".data");
const SUBS_FILE = path.join(DATA_DIR, "subscriptions.json");
const VERSES = require("./verses.json");
/* Notification keys: from the environment if given, otherwise made once by this
   server and kept on its disk (a Railway volume), so the secret half never leaves it.
   The keys must stay the same between restarts or every phone would need to sign up again. */
try { fs.mkdirSync(DATA_DIR, { recursive: true }); } catch (e) {}
let VAPID = { publicKey: process.env.VAPID_PUBLIC_KEY, privateKey: process.env.VAPID_PRIVATE_KEY };
if (!VAPID.publicKey || !VAPID.privateKey) {
  const kf = path.join(DATA_DIR, "vapid.json");
  try { VAPID = JSON.parse(fs.readFileSync(kf, "utf8")); }
  catch (e) { VAPID = webpush.generateVAPIDKeys(); try { fs.writeFileSync(kf, JSON.stringify(VAPID), { mode: 0o600 }); } catch (err) { console.error("could not keep keys", err.message); } }
}
const PUSH_READY = !!(VAPID && VAPID.publicKey && VAPID.privateKey);
if (PUSH_READY) webpush.setVapidDetails(process.env.VAPID_SUBJECT || "https://the-scroll-production.up.railway.app", VAPID.publicKey, VAPID.privateKey);
const MAX_SUBS = 50000;

/* ---------- static files ---------- */
const FILES = {
  "/": ["index.html", "text/html; charset=utf-8", "no-cache"],
  "/index.html": ["index.html", "text/html; charset=utf-8", "no-cache"],
  "/sw.js": ["sw.js", "text/javascript; charset=utf-8", "no-cache"],
  "/manifest.webmanifest": ["manifest.webmanifest", "application/manifest+json", "no-cache"],
  "/icon-192.png": ["icon-192.png", "image/png", "public, max-age=86400"],
  "/icon-512.png": ["icon-512.png", "image/png", "public, max-age=86400"],
  "/icon-192-maskable.png": ["icon-192-maskable.png", "image/png", "public, max-age=86400"],
  "/icon-512-maskable.png": ["icon-512-maskable.png", "image/png", "public, max-age=86400"],
  "/apple-touch-icon.png": ["apple-touch-icon.png", "image/png", "public, max-age=86400"],
  "/favicon.svg": ["favicon.svg", "image/svg+xml", "public, max-age=86400"],
  "/logo.svg": ["logo.svg", "image/svg+xml", "public, max-age=86400"],
};
const SECURITY = {
  "X-Content-Type-Options": "nosniff",
  "X-Frame-Options": "DENY",
  "Referrer-Policy": "no-referrer",
  "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
  "Permissions-Policy": "camera=(), microphone=(), geolocation=(), payment=(), usb=()",
  "Content-Security-Policy": "default-src 'self' data: blob:; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; media-src 'self' data: blob:; connect-src 'self' https:; worker-src 'self' blob:; manifest-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'",
};
const ACCOUNTS = require("./accounts.js")(DATA_DIR, (res, code, obj) => json(res, code, obj));
const cache = new Map(); // file -> {buf, gz, etag}
function load(file) {
  if (cache.has(file)) return cache.get(file);
  const buf = fs.readFileSync(path.join(ROOT, file));
  const etag = '"' + crypto.createHash("sha1").update(buf).digest("hex").slice(0, 20) + '"';
  const ent = { buf, gz: /\.(html|js|json|webmanifest|svg)$/.test(file) ? require("zlib").gzipSync(buf, { level: 9 }) : null, etag };
  cache.set(file, ent);
  return ent;
}
function serveFile(req, res, pathname) {
  const f = FILES[pathname];
  if (!f) return false;
  const [file, type, cc] = f;
  const ent = load(file);
  const h = { ...SECURITY, "Content-Type": type, "Cache-Control": cc, ETag: ent.etag, Vary: "Accept-Encoding" };
  if (req.headers["if-none-match"] === ent.etag) { res.writeHead(304, h); res.end(); return true; }
  const useGz = ent.gz && /\bgzip\b/.test(req.headers["accept-encoding"] || "");
  const body = useGz ? ent.gz : ent.buf;
  if (useGz) h["Content-Encoding"] = "gzip";
  h["Content-Length"] = body.length;
  res.writeHead(200, h);
  res.end(req.method === "HEAD" ? undefined : body);
  return true;
}

/* ---------- subscriptions ---------- */
let SUBS = {};
try { fs.mkdirSync(DATA_DIR, { recursive: true }); SUBS = JSON.parse(fs.readFileSync(SUBS_FILE, "utf8")) || {}; } catch (e) { SUBS = {}; }
let saveTimer = null;
function save() {
  clearTimeout(saveTimer);
  saveTimer = setTimeout(() => {
    try { const tmp = SUBS_FILE + ".tmp"; fs.writeFileSync(tmp, JSON.stringify(SUBS)); fs.renameSync(tmp, SUBS_FILE); } catch (e) { console.error("save failed", e.message); }
  }, 300);
}
const idOf = (endpoint) => crypto.createHash("sha256").update(endpoint).digest("hex").slice(0, 32);
function validTz(tz) { try { new Intl.DateTimeFormat("en-US", { timeZone: tz }); return true; } catch (e) { return false; } }
function validSub(s) {
  return s && typeof s === "object" && typeof s.endpoint === "string" && /^https:\/\/[^\s]{10,900}$/.test(s.endpoint)
    && s.keys && typeof s.keys.p256dh === "string" && typeof s.keys.auth === "string"
    && s.keys.p256dh.length < 200 && s.keys.auth.length < 100;
}

/* ---------- the day's verse, exactly as the app chooses it ---------- */
function localParts(tz, now) {
  const p = Object.fromEntries(new Intl.DateTimeFormat("en-US", { timeZone: tz, year: "numeric", month: "numeric", day: "numeric", hour: "numeric", minute: "numeric", hourCycle: "h23" })
    .formatToParts(now).filter((x) => x.type !== "literal").map((x) => [x.type, +x.value]));
  return p; // year, month, day, hour, minute
}
function verseFor(tz, now) {
  const p = localParts(tz, now || new Date());
  const day = Math.round((Date.UTC(p.year, p.month - 1, p.day) - Date.UTC(p.year, 0, 0)) / 86400000);
  const n = VERSES.length;
  for (let i = 0; i < n; i++) { const v = VERSES[(day + i) % n]; if (v) return v; }
  return VERSES.find(Boolean);
}
function payloadFor(sub) {
  const v = verseFor(sub.tz);
  return JSON.stringify({ title: v.ref, body: v.text, url: "/#/today", tag: "daily-verse" });
}
async function send(id, sub) {
  try {
    await webpush.sendNotification(sub.s, payloadFor(sub), { TTL: 6 * 3600, urgency: "normal", topic: "daily-verse" });
    return true;
  } catch (e) {
    if (e && [400, 403, 404, 410].includes(e.statusCode)) { delete SUBS[id]; save(); }
    else console.error("push failed", e && e.statusCode, e && e.body && String(e.body).slice(0, 120));
    return false;
  }
}

/* every minute: whoever's chosen time it now is, and who has not had today's verse yet */
async function tick() {
  if (!PUSH_READY) return;
  const now = new Date();
  for (const [id, sub] of Object.entries(SUBS)) {
    try {
      const p = localParts(sub.tz, now);
      const today = `${p.year}-${p.month}-${p.day}`;
      if (sub.last === today) continue;
      const due = p.hour > sub.h || (p.hour === sub.h && p.minute >= sub.m);
      /* only within two hours of the chosen time, so a restart never sends a late-night verse */
      const late = (p.hour * 60 + p.minute) - (sub.h * 60 + sub.m);
      if (!due || late > 120) continue;
      sub.last = today; save();
      await send(id, sub);
    } catch (e) { /* one bad entry never stops the rest */ }
  }
}
setInterval(tick, 60 * 1000);

/* ---------- API ---------- */
const hits = new Map(); // ip -> [timestamps], a small brake on abuse
function limited(req, max) {
  const ip = (req.headers["x-forwarded-for"] || req.socket.remoteAddress || "").split(",")[0].trim();
  const now = Date.now(); const arr = (hits.get(ip) || []).filter((t) => now - t < 3600e3);
  arr.push(now); hits.set(ip, arr);
  return arr.length > max;
}
function readJson(req) {
  return new Promise((resolve) => {
    let size = 0; const chunks = [];
    req.on("data", (c) => { size += c.length; if (size > 8192) { req.destroy(); resolve(null); } else chunks.push(c); });
    req.on("end", () => { try { resolve(JSON.parse(Buffer.concat(chunks).toString("utf8"))); } catch (e) { resolve(null); } });
    req.on("error", () => resolve(null));
  });
}
function json(res, code, obj) {
  const body = JSON.stringify(obj);
  res.writeHead(code, { ...SECURITY, "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", "Content-Length": Buffer.byteLength(body) });
  res.end(body);
}
async function api(req, res, pathname) {
  if (pathname === "/api/push/key" && req.method === "GET") return json(res, PUSH_READY ? 200 : 503, PUSH_READY ? { key: VAPID.publicKey } : { error: "not-configured" });
  if (pathname.startsWith("/api/account/")) return await ACCOUNTS.handle(req, res, pathname);
  if (pathname === "/api/health") return json(res, 200, { ok: true, push: PUSH_READY, subscribers: Object.keys(SUBS).length, logins: ACCOUNTS.count() });
  if (pathname === "/api/verse" && req.method === "GET") {
    const tz = new URL(req.url, "http://x").searchParams.get("tz") || "UTC";
    return json(res, 200, verseFor(validTz(tz) ? tz : "UTC"));
  }
  if (req.method !== "POST") return json(res, 405, { error: "method" });
  if (!PUSH_READY) return json(res, 503, { error: "not-configured" });
  if (limited(req, 60)) return json(res, 429, { error: "slow-down" });
  const b = await readJson(req);
  if (!b || typeof b !== "object") return json(res, 400, { error: "bad-request" });
  if (pathname === "/api/push/subscribe") {
    if (!validSub(b.subscription)) return json(res, 400, { error: "bad-subscription" });
    const h = Math.round(+b.hour), m = Math.round(+b.minute), tz = String(b.tz || "");
    if (!(h >= 0 && h <= 23 && m >= 0 && m <= 59) || !validTz(tz)) return json(res, 400, { error: "bad-time" });
    const id = idOf(b.subscription.endpoint);
    if (!SUBS[id] && Object.keys(SUBS).length >= MAX_SUBS) return json(res, 503, { error: "full" });
    const prev = SUBS[id];
    SUBS[id] = { s: { endpoint: b.subscription.endpoint, keys: { p256dh: b.subscription.keys.p256dh, auth: b.subscription.keys.auth } }, h, m, tz, last: prev ? prev.last : null, at: Date.now() };
    /* changing the time to later today should still deliver today */
    if (prev && !b.keepToday && (prev.h !== h || prev.m !== m)) SUBS[id].last = null;
    save();
    return json(res, 200, { ok: true });
  }
  if (pathname === "/api/push/status") {
    /* does the server still know this phone? (lets the app repair itself after a server reset) */
    if (typeof b.endpoint !== "string") return json(res, 400, { error: "bad-request" });
    const sub = SUBS[idOf(b.endpoint)];
    return json(res, 200, { known: !!sub, h: sub ? sub.h : null, m: sub ? sub.m : null });
  }
  if (pathname === "/api/push/unsubscribe") {
    if (typeof b.endpoint === "string") { delete SUBS[idOf(b.endpoint)]; save(); }
    return json(res, 200, { ok: true });
  }
  if (pathname === "/api/push/test") {
    if (typeof b.endpoint !== "string") return json(res, 400, { error: "bad-request" });
    const id = idOf(b.endpoint), sub = SUBS[id];
    if (!sub) return json(res, 404, { error: "not-subscribed" });
    if (limited({ headers: { "x-forwarded-for": "test:" + id }, socket: {} }, 5)) return json(res, 429, { error: "slow-down" });
    const ok = await send(id, sub);
    return json(res, ok ? 200 : 502, { ok });
  }
  return json(res, 404, { error: "not-found" });
}

const server = http.createServer(async (req, res) => {
  try {
    const pathname = decodeURIComponent(new URL(req.url, "http://x").pathname);
    if (pathname.startsWith("/api/")) return await api(req, res, pathname);
    if ((req.method === "GET" || req.method === "HEAD") && serveFile(req, res, pathname)) return;
    res.writeHead(404, { ...SECURITY, "Content-Type": "text/plain; charset=utf-8" });
    res.end("Not found");
  } catch (e) {
    try { res.writeHead(500, { "Content-Type": "text/plain" }); res.end("Server error"); } catch (_) {}
  }
});
server.listen(PORT, () => console.log(`The Scroll on :${PORT} — notifications ${PUSH_READY ? "on" : "OFF (set VAPID keys)"}, ${Object.keys(SUBS).length} subscribers`));
for (const sig of ["SIGTERM", "SIGINT"]) process.on(sig, () => { try { fs.writeFileSync(SUBS_FILE, JSON.stringify(SUBS)); } catch (e) {} process.exit(0); });

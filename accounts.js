/* The Scroll — readers' logins.
   A login is optional: everything in the app can be read without one.

   What this server keeps for a login:
     - the login name, and the dates it was made and last used
     - what is needed to check the password (never the password itself)
     - one locked bundle with the reader's own things (notes, highlights,
       prayers, plans, settings). It is locked on the reader's own device with
       a key made from their password, so nobody here can open it.
   It keeps no email address, no phone number and no internet address.

   Files live in DATA_DIR/accounts: <id>.json (the login) and <id>.dat (the bundle). */
"use strict";
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");

const MAX_DATA = 3 * 1024 * 1024;          /* one locked bundle, as text */
const MAX_BODY = MAX_DATA + 16 * 1024;
const MAX_TOTAL = 300 * 1024 * 1024;       /* all bundles together; the disk is 500 MB */
const MAX_ACCOUNTS = 20000;
const SESSION_DAYS = 180;
const MAX_SESSIONS = 12;
const COOKIE = "__Host-scroll";

const NAME = /^[a-z0-9](?:[a-z0-9._-]{1,22})[a-z0-9]$/;
const B64 = /^[A-Za-z0-9+/]+={0,2}$/;
const isB64 = (s, min, max) => typeof s === "string" && s.length >= min && s.length <= max && B64.test(s);
const isBox = (b) => b && typeof b === "object" && isB64(b.iv, 16, 16) && isB64(b.ct, 20, 200);
const box = (b) => ({ iv: b.iv, ct: b.ct });
const sha = (s) => crypto.createHash("sha256").update(s).digest("hex");
const today = () => new Date().toISOString().slice(0, 10);
const cleanName = (s) => (typeof s === "string" ? s.trim().toLowerCase() : "");

function same(a, b) {
  const x = Buffer.from(String(a)), y = Buffer.from(String(b));
  return x.length === y.length && crypto.timingSafeEqual(x, y);
}
function scrypt(secret, salt) {
  return new Promise((ok, no) => crypto.scrypt(secret, salt, 32, { N: 16384, r: 8, p: 1 }, (e, k) => (e ? no(e) : ok(k.toString("hex")))));
}
async function lock(secret) { const s = crypto.randomBytes(16).toString("hex"); return { s, h: await scrypt(secret, s) }; }
async function opens(secret, l) { return !!l && same(await scrypt(secret, l.s), l.h); }

module.exports = function accounts(dataDir, reply) {
  const DIR = path.join(dataDir, "accounts");
  let ready = false, count = 0, total = 0, pepper = "";
  try {
    fs.mkdirSync(DIR, { recursive: true, mode: 0o700 });
    const pf = path.join(DIR, "server.key");
    try { pepper = fs.readFileSync(pf, "utf8"); } catch (e) { pepper = crypto.randomBytes(32).toString("hex"); fs.writeFileSync(pf, pepper, { mode: 0o600 }); }
    for (const f of fs.readdirSync(DIR)) {
      if (f.endsWith(".tmp")) { try { fs.unlinkSync(path.join(DIR, f)); } catch (e) {} continue; }
      if (f.endsWith(".json")) count++;
      if (f.endsWith(".dat")) total += fs.statSync(path.join(DIR, f)).size;
    }
    ready = pepper.length === 64;
  } catch (e) { console.error("logins are off:", e.message); }

  const idOf = (name) => sha("scroll-login:" + name).slice(0, 40);
  const metaFile = (id) => path.join(DIR, id + ".json");
  const dataFile = (id) => path.join(DIR, id + ".dat");
  function write(file, text) { const t = file + "." + crypto.randomBytes(4).toString("hex") + ".tmp"; fs.writeFileSync(t, text, { mode: 0o600 }); fs.renameSync(t, file); }
  function get(id) {
    let raw; try { raw = fs.readFileSync(metaFile(id), "utf8"); } catch (e) { if (e.code === "ENOENT") return null; throw e; }
    return JSON.parse(raw);
  }
  const put = (id, a) => write(metaFile(id), JSON.stringify(a));
  function getData(id) { try { return fs.readFileSync(dataFile(id), "utf8"); } catch (e) { if (e.code === "ENOENT") return ""; throw e; } }
  function putData(id, text) {
    let old = 0; try { old = fs.statSync(dataFile(id)).size; } catch (e) {}
    write(dataFile(id), text); total += Buffer.byteLength(text) - old;
  }

  /* ---- brakes: by reader's connection, by login name, and overall. Kept in memory only. ---- */
  const seen = new Map();
  function over(key, max, hours) {
    const now = Date.now(), span = (hours || 1) * 3600e3;
    const e = seen.get(key) || { t: [], span }; e.t = e.t.filter((x) => now - x < span); e.span = span;
    if (e.t.length >= max) { seen.set(key, e); return true; }
    e.t.push(now); seen.set(key, e); return false;
  }
  const clear = (key) => seen.delete(key);
  setInterval(() => { const now = Date.now(); for (const [k, e] of seen) if (!e.t.length || now - e.t[e.t.length - 1] > e.span) seen.delete(k); }, 600e3).unref();
  const from = (req) => String(req.headers["x-real-ip"] || String(req.headers["x-forwarded-for"] || "").split(",").pop() || req.socket.remoteAddress || "").trim().slice(0, 64);

  /* ---- being signed in: a random token in a cookie that scripts cannot read ---- */
  function cookieOf(req) {
    for (const p of String(req.headers.cookie || "").split(";")) { const i = p.indexOf("="); if (i > 0 && p.slice(0, i).trim() === COOKIE) return p.slice(i + 1).trim(); }
    return "";
  }
  const setCookie = (v, days) => `${COOKIE}=${v}; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=${days * 86400}`;
  function openSession(a, id) {
    const tok = crypto.randomBytes(32).toString("base64url");
    a.sessions = (a.sessions || []).filter((s) => fresh(s)).slice(-(MAX_SESSIONS - 1));
    a.sessions.push({ h: sha(tok), d: today() }); a.seen = today();
    return setCookie(id + "." + tok, SESSION_DAYS);
  }
  const fresh = (s) => Date.now() - Date.parse(s.d) < SESSION_DAYS * 86400e3;
  function who(req) {
    const m = /^([0-9a-f]{40})\.([A-Za-z0-9_-]{43})$/.exec(cookieOf(req)); if (!m) return null;
    const a = get(m[1]); if (!a) return null;
    const h = sha(m[2]); const s = (a.sessions || []).find((x) => same(x.h, h));
    return s && fresh(s) ? { id: m[1], a, s, cookie: setCookie(m[1] + "." + m[2], SESSION_DAYS) } : null;
  }

  /* used today: the 180 days start again */
  function keep(w) { if (w.s.d !== today()) { w.s.d = today(); w.a.seen = today(); put(w.id, w.a); } }

  function body(req, max) {
    return new Promise((resolve) => {
      let size = 0, done = false; const chunks = []; const end = (v) => { if (!done) { done = true; resolve(v); } };
      if (+req.headers["content-length"] > max) { req.resume(); return end("big"); }
      req.on("data", (c) => { size += c.length; if (size > max) { chunks.length = 0; end("big"); } else if (!done) chunks.push(c); });
      req.on("end", () => { if (done) return; try { const v = JSON.parse(Buffer.concat(chunks).toString("utf8")); end(v && typeof v === "object" && !Array.isArray(v) ? v : null); } catch (e) { end(null); } });
      req.on("error", () => end(null)); req.on("aborted", () => end(null));
    });
  }
  const NOT = { error: "wrong" };
  const newLock = (b) => isB64(b.salt, 24, 24) && isB64(b.auth, 44, 44) && isBox(b.wrapped);
  const newRec = (b) => isB64(b.recAuth, 44, 44) && isBox(b.recWrapped);

  return {
    count: () => count,
    async handle(req, res, pathname) {
      const go = (code, obj, cookie) => { if (cookie) res.setHeader("Set-Cookie", cookie); return reply(res, code, obj); };
      if (!ready) return go(503, { error: "not-configured" });
      /* only this app's own pages may ask */
      const site = req.headers["sec-fetch-site"];
      if (site && site !== "same-origin") return go(403, { error: "origin" });
      const ip = from(req);

      if (req.method === "GET") {
        if (over("read:" + ip, 1200)) return go(429, { error: "slow-down" });
        if (pathname === "/api/account/me") { const w = who(req); if (!w) return go(200, { name: null }); keep(w); return go(200, { name: w.a.name, rev: w.a.rev }, w.cookie); }
        if (pathname === "/api/account/data") {
          const w = who(req); if (!w) return go(401, { error: "signed-out" });
          keep(w);
          return go(200, { rev: w.a.rev, data: getData(w.id) }, w.cookie);
        }
        return go(404, { error: "not-found" });
      }
      if (req.method !== "POST") return go(405, { error: "method" });
      if (req.headers["x-scroll"] !== "1" || !/^application\/json/i.test(req.headers["content-type"] || "")) { req.resume(); return go(403, { error: "origin" }); }
      const big = pathname === "/api/account/data" || pathname === "/api/account/create";
      if (over("post:" + ip, 900)) { req.resume(); return go(429, { error: "slow-down" }); }
      const b = await body(req, big ? MAX_BODY : 8192);
      if (b === "big") return go(413, { error: "too-big" });
      if (!b) return go(400, { error: "bad-request" });

      switch (pathname) {
        case "/api/account/salt": {
          if (over("salt:" + ip, 120)) return go(429, { error: "slow-down" });
          const name = cleanName(b.name); if (!NAME.test(name)) return go(200, { salt: crypto.createHmac("sha256", pepper).update("x" + name).digest().subarray(0, 16).toString("base64") });
          const a = get(idOf(name));
          /* an unknown name gets a steady, made-up answer */
          return go(200, { salt: a ? a.salt : crypto.createHmac("sha256", pepper).update(name).digest().subarray(0, 16).toString("base64") });
        }
        case "/api/account/create": {
          const name = cleanName(b.name);
          if (!NAME.test(name) || !newLock(b) || !newRec(b) || !(b.data === "" || isB64(b.data, 20, MAX_DATA))) return go(400, { error: "bad-request" });
          const id = idOf(name);
          if (get(id)) return go(409, { error: "taken" });
          if (count >= MAX_ACCOUNTS || total + b.data.length > MAX_TOTAL) return go(503, { error: "full" });
          if (over("new:" + ip, 10) || over("new:all", 400)) return go(429, { error: "slow-down" });
          const a = { v: 1, name, salt: b.salt, auth: await lock(b.auth), wrapped: box(b.wrapped), rec: await lock(b.recAuth), recWrapped: box(b.recWrapped), made: today(), seen: today(), rev: 1, sessions: [] };
          if (get(id)) return go(409, { error: "taken" });
          const c = openSession(a, id); putData(id, b.data); put(id, a); count++;
          return go(200, { name, rev: a.rev }, c);
        }
        case "/api/account/login": {
          const name = cleanName(b.name); if (!isB64(b.auth, 44, 44)) return go(400, { error: "bad-request" });
          const id = idOf(name);
          if (over("in:" + ip, 40) || over("in:" + id + ":" + ip, 10) || over("in:" + id, 60)) return go(429, { error: "slow-down" });
          let a = NAME.test(name) ? get(id) : null;
          const good = await opens(b.auth, a ? a.auth : { s: "0".repeat(32), h: "0".repeat(64) });
          if (!a || !good) return go(401, NOT);
          a = get(id); if (!a) return go(401, NOT);
          clear("in:" + id + ":" + ip);
          const c = openSession(a, id); put(id, a);
          return go(200, { name: a.name, wrapped: a.wrapped, rev: a.rev, data: getData(id) }, c);
        }
        /* forgotten password: the recovery code opens the bundle's key, and a new password locks it again */
        case "/api/account/recover": {
          const name = cleanName(b.name); if (!isB64(b.recAuth, 44, 44)) return go(400, { error: "bad-request" });
          const id = idOf(name);
          if (over("in:" + ip, 40) || over("rec:" + id, 20)) return go(429, { error: "slow-down" });
          let a = NAME.test(name) ? get(id) : null;
          const good = await opens(b.recAuth, a ? a.rec : { s: "0".repeat(32), h: "0".repeat(64) });
          if (!a || !good) return go(401, NOT);
          if (!b.next) return go(200, { recWrapped: a.recWrapped });
          const n = b.next; if (typeof n !== "object" || !newLock(n) || !newRec(n)) return go(400, { error: "bad-request" });
          const l = await lock(n.auth), r = await lock(n.recAuth);
          a = get(id); if (!a || !(await opens(b.recAuth, a.rec))) return go(401, NOT);
          a = get(id); if (!a) return go(401, NOT);
          Object.assign(a, { salt: n.salt, auth: l, wrapped: box(n.wrapped), rec: r, recWrapped: box(n.recWrapped), sessions: [] });
          const c = openSession(a, id); put(id, a);
          return go(200, { name: a.name, rev: a.rev, data: getData(id) }, c);
        }
      }

      /* everything below needs to be signed in */
      const w = who(req); if (!w) return go(401, { error: "signed-out" });
      switch (pathname) {
        case "/api/account/data": {
          if (over("save:" + w.id, 600)) return go(429, { error: "slow-down" });
          if (!Number.isInteger(b.rev) || !isB64(b.data, 20, MAX_DATA)) return go(400, { error: "bad-request" });
          /* someone's other device saved first: hand its copy back to be joined, never overwrite it */
          if (b.rev !== w.a.rev) return go(409, { rev: w.a.rev, data: getData(w.id) });
          if (total + b.data.length > MAX_TOTAL + MAX_DATA) return go(503, { error: "full" });
          putData(w.id, b.data); w.a.rev++; w.a.seen = today(); put(w.id, w.a);
          return go(200, { rev: w.a.rev });
        }
        case "/api/account/password": {
          if (!isB64(b.auth, 44, 44) || !b.next || !newLock(b.next) || !newRec(b.next)) return go(400, { error: "bad-request" });
          if (over("pw:" + w.id, 10)) return go(429, { error: "slow-down" });
          if (!(await opens(b.auth, w.a.auth))) return go(401, NOT);
          const l = await lock(b.next.auth), r = await lock(b.next.recAuth), a = get(w.id); if (!a) return go(401, { error: "signed-out" });
          Object.assign(a, { salt: b.next.salt, auth: l, wrapped: box(b.next.wrapped), rec: r, recWrapped: box(b.next.recWrapped), sessions: [] });
          const c = openSession(a, w.id); put(w.id, a);
          return go(200, { ok: true }, c);
        }
        case "/api/account/check": {   /* the current password, before a change: gives back the locked key */
          if (!isB64(b.auth, 44, 44)) return go(400, { error: "bad-request" });
          if (over("pw:" + w.id, 10)) return go(429, { error: "slow-down" });
          if (!(await opens(b.auth, w.a.auth))) return go(401, NOT);
          return go(200, { wrapped: w.a.wrapped });
        }
        case "/api/account/logout": {
          w.a.sessions = b.all === true ? [] : w.a.sessions.filter((s) => s !== w.s); put(w.id, w.a);
          return go(200, { ok: true }, setCookie("", 0));
        }
        case "/api/account/delete": {
          if (!isB64(b.auth, 44, 44)) return go(400, { error: "bad-request" });
          if (over("pw:" + w.id, 10)) return go(429, { error: "slow-down" });
          if (!(await opens(b.auth, w.a.auth))) return go(401, NOT);
          let size = 0; try { size = fs.statSync(dataFile(w.id)).size; } catch (e) {}
          try { fs.unlinkSync(dataFile(w.id)); total -= size; } catch (e) {}
          try { fs.unlinkSync(metaFile(w.id)); count--; } catch (e) {}
          return go(200, { ok: true }, setCookie("", 0));
        }
      }
      return go(404, { error: "not-found" });
    },
  };
};

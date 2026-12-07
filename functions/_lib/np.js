// Cloudflare Pages version of netlify/lib/np.mjs
// Soundtrack Radio – live now playing, read straight from the Revma stream (no AIIR).
import PRODUCTION from "./production.js";
import { searchMusic } from "./music.js";

export const STREAM = "https://stream.rcs.revma.com/nep4pkyctncwv";
const KEY = "nowplaying";
const KEEP = 3200; // about 7 days, for the playlist search

// Things the playout sends that are not songs (adverts, idents, voice links...)
const JA = /^(a:?d|ads?|advert|this is|you'?re listening|your listening|soundtrack ?radio|soundtrackradio\.(co\.uk|world)|station id|ident|news|weather|travel)$/i;
const JT = /voice ?only|ad ?break|advert|^sweeper|^jingle|^promo$|^ident|^liner|^news$|soundtrack ?radio|you'?re listening|^id$/i;
// Station production (fillers, quizzes, adverts, positioning, trailers...) from John's list of 5 Dec 2026,
// plus anything that looks like one. These never appear as songs.
const pnorm = (x) => String(x || "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
const PROD = PRODUCTION.map(pnorm).filter(Boolean);
const PROD_WORDS = /\b(filler|quiz|screen gaffes|positioning|trailer|promo|demo|adbreak|ias_|news intro|hottakes|this is str|str out of break|str music|soundtrack radio classic|king intro|what ifs|movie magic secrets|recordbreaking|improvised genius|hidden de[a-z]*ils)\b/i;
export function isProduction(artist, title) {
  const whole = pnorm(`${artist} ${title}`), t = pnorm(title), a = pnorm(artist);
  if (PROD_WORDS.test(`${artist} ${title}`)) return true;
  if (/^(ad|cad|filler|str|zl)$/.test(a)) return true;
  return PROD.some((p) => p.length > 3 && (whole === p || t === p || whole.startsWith(p) || p.startsWith(whole) && whole.length > 8));
}
export function isSong(artist, title) {
  if (!artist || !title) return false;
  if (PRESENTERS.test(artist.trim())) return false;
  if (isProduction(artist, title)) return false;
  if (JA.test(artist.trim()) || JT.test(title.trim()) || JT.test(artist.trim())) return false;
  return true;
}

// Cloudflare: state lives in the KV namespace bound as NP.
// State lives in the shared D1 database bound as DB (table kv, key "soundtrack:<name>").
// Workers KV on the free plan allows only 1,000 writes a day for the whole account, and we check every minute.
// Falls back to the KV namespace NP (reads the old list once, and if DB isn't bound).
export function store(env) {
  const key = (k) => "soundtrack:" + k;
  if (env.DB) return {
    get: async (k) => {
      const r = await env.DB.prepare("SELECT v FROM kv WHERE k = ?").bind(key(k)).first();
      if (r) return JSON.parse(r.v);
      if (env.NP) { const v = await env.NP.get(k); return v ? JSON.parse(v) : null; }
      return null;
    },
    setJSON: (k, v) => env.DB.prepare("INSERT INTO kv (k, v) VALUES (?1, ?2) ON CONFLICT(k) DO UPDATE SET v = excluded.v").bind(key(k), JSON.stringify(v)).run(),
  };
  return {
    get: async (k) => { const v = await env.NP.get(k); return v ? JSON.parse(v) : null; },
    setJSON: (k, v) => env.NP.put(k, JSON.stringify(v)),
  };
}

// Read the ICY StreamTitle from the stream (only the first few KB are downloaded).
export async function readIcy() {
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), 9000);
  try {
    const res = await fetch(STREAM, { headers: { "Icy-MetaData": "1", "User-Agent": "SoundtrackRadio-NowPlaying/1.0" }, signal: ctl.signal, redirect: "follow" });
    const metaint = parseInt(res.headers.get("icy-metaint") || "0", 10);
    if (!metaint || !res.body) { ctl.abort(); return { error: "no icy-metaint", status: res.status, ctype: res.headers.get("content-type") }; }
    const reader = res.body.getReader();
    let buf = new Uint8Array(0);
    const need = (n) => buf.length >= n;
    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      const nb = new Uint8Array(buf.length + value.length); nb.set(buf); nb.set(value, buf.length); buf = nb;
      if (need(metaint + 1)) {
        const len = buf[metaint] * 16;
        if (len === 0) { ctl.abort(); return { title: "" }; }
        if (need(metaint + 1 + len)) {
          const meta = new TextDecoder("utf-8").decode(buf.slice(metaint + 1, metaint + 1 + len)).replace(/\0+$/, "");
          ctl.abort();
          const m = meta.match(/StreamTitle='(.*?)';/s);
          return { title: m ? m[1] : "", raw: meta };
        }
      }
      if (buf.length > metaint + 8000) break;
    }
    ctl.abort();
    return { error: "metadata not found" };
  } catch (e) {
    return { error: String(e && e.message || e) };
  } finally { clearTimeout(timer); }
}

// When a presenter is on air the playout sends "Presenter - Title - Composer" (e.g. "Matt - The Breaking of the
// Fellowship from the movie ... - Howard Shore"), otherwise "Composer - Title". The presenter is dropped.
const PRESENTERS = /^(matt|matt jamison|steve|steve orchard|john|john dash)$/i;
export function split(streamTitle) {
  const s = (streamTitle || "").replace(/\s+/g, " ").trim();
  const parts = s.split(" - ");
  if (parts.length >= 3 && PRESENTERS.test(parts[0].trim())) {
    return { artist: parts[parts.length - 1].trim(), title: parts.slice(1, -1).join(" - ").trim(), presenter: parts[0].trim() };
  }
  const i = s.indexOf(" - ");
  if (i < 0) return { artist: "", title: s };
  return { artist: s.slice(0, i).trim(), title: s.slice(i + 3).trim() };
}

const WORDS = { "2": "to", "4": "for", "u": "you", "n": "and", "&": "and", "r": "are" };
const norm0 = (x) => (x || "").toLowerCase().normalize("NFKD").replace(/[.'’]/g, "").replace(/[̀-ͯ]/g, "").replace(/\(.*?\)|\[.*?\]/g, "").replace(/\b(feat|ft)\b\.?.*$/, "").replace(/[^a-z0-9 ]/g, " ").replace(/\s+/g, " ").trim();
// "Hot 2 Go" = "HOT TO GO!", "Nothing Compares 2 U" = "Nothing Compares To You"
const norm = (x) => norm0(String(x || "").replace(/&/g, " and ")).split(" ").map((w) => WORDS[w] || w).join(" ");
const overlap = (a, b) => { const A = new Set(a.split(" ")), B = new Set(b.split(" ")); let n = 0; A.forEach((w) => { if (B.has(w)) n++; }); return n / Math.max(A.size, B.size, 1); };

// Album art + Apple Music link from Apple's public search.
// Soundtrack titles often look like "The Main Theme from the TV series Breaking Bad", so the film / show
// name ("Breaking Bad") is pulled out and used too: a track by the right composer on that film's
// album counts as a match, and if no single track is found the film's soundtrack album cover is used.
const FROM = /\s+from\s+(?:the\s+)?(?:original\s+)?(?:motion picture|movie|film|video game|game|tv series|tv show|television series|series|show|musical|miniseries)?\s*(?:soundtrack\s+)?(?:to\s+)?["“]?(.+?)["”]?\s*$/i;
export function workOf(title) {
  const m = (title || "").match(FROM);
  return m ? m[1].replace(/\(.*?\)/g, "").trim() : "";
}
const plain = (title) => title.replace(FROM, "").replace(/["“”]/g, "").replace(/\(.*?\)/g, "").trim();

export async function lookup(artist, title) {
  const t = plain(title);
  const work = workOf(title);
  const firstArtist = artist.split(/\s+(?:and|&|with|feat\.?|ft\.?|duet with)\s+|,\s*/i)[0].trim();
  const terms = [`${artist} ${t}`, `${artist.replace(/\s+(and|&)\s+/gi, " ")} ${t}`, `${firstArtist} ${t}`];
  if (work) terms.push(`${firstArtist} ${work}`, `${work} ${t}`, `${work} theme`);
  for (const term of [...new Set(terms)]) {
    const r = await lookupOnce(artist, t, term, firstArtist, work);
    if (r.art) return r;
  }
  if (work) {
    const r = await albumOnce(work, firstArtist);
    if (r.art) return r;
  }
  return {};
}

async function search(term, entity) {
  const d = await searchMusic(term, entity);
  return d.results || [];
}

async function lookupOnce(artist, title, term, firstArtist, work) {
  try {
    const na = norm(artist), nt = norm(title), nw = norm(work), nf = norm(firstArtist);
    let best = null, bestScore = -1;
    for (const x of await search(term, "song")) {
      const xa = norm(x.artistName), xt = norm(x.trackName), xc = norm(x.collectionName);
      let sc = 0;
      if (xa === na) sc += 4; else if (xa.includes(na) || na.includes(xa)) sc += 3; else if (nf && xa.includes(nf)) sc += 3; else if (na.split(" ")[0] && xa.includes(na.split(" ")[0])) sc += 1;
      if (xt === nt) sc += 4; else if (nt && (xt.includes(nt) || nt.includes(xt))) sc += 2; else if (overlap(xt, nt) >= 0.6) sc += 2;
      if (nw && (xt.includes(nw) || xc.includes(nw))) sc += 3;
      if (/karaoke|tribute|made famous|in the style|piano version|cover/i.test(x.artistName + " " + x.collectionName)) sc -= 5;
      if (sc > bestScore) { bestScore = sc; best = x; }
    }
    if (!best || bestScore < 5) return {};
    return {
      art: (best.artworkUrl100 || "").replace(/\/\d+x\d+bb\./, "/600x600bb."),
      apple: best.trackViewUrl || "",
      album: best.collectionName || "",
      year: (best.releaseDate || "").slice(0, 4),
    };
  } catch (e) { return {}; }
}

// Last resort: the film / show's soundtrack album cover.
async function albumOnce(work, firstArtist) {
  try {
    const nw = norm(work), nf = norm(firstArtist);
    let best = null, bestScore = -1;
    for (const term of [`${work} soundtrack`, `${firstArtist} ${work}`]) {
      for (const x of await search(term, "album")) {
        const xc = norm(x.collectionName), xa = norm(x.artistName);
        if (!xc.includes(nw)) continue;
        let sc = 1;
        if (nf && xa.includes(nf)) sc += 3;
        if (/soundtrack|score|music from|original|theme/i.test(x.collectionName)) sc += 2;
        if (/karaoke|tribute|piano|cover|lullab/i.test(x.artistName + " " + x.collectionName)) sc -= 5;
        if (sc > bestScore) { bestScore = sc; best = x; }
      }
      if (bestScore >= 3) break;
    }
    if (!best || bestScore < 3) return {};
    return {
      art: (best.artworkUrl100 || "").replace(/\/\d+x\d+bb\./, "/600x600bb."),
      apple: best.collectionViewUrl || "",
      album: best.collectionName || "",
      year: (best.releaseDate || "").slice(0, 4),
    };
  } catch (e) { return {}; }
}

// Check the stream and record a new song if it changed.
export async function poll(env) {
  const st = store(env);
  const state = (await st.get(KEY)) || { recent: [] };
  const icy = await readIcy();
  state.checked = new Date().toISOString();
  if (icy.error) { state.error = icy.error; await st.setJSON(KEY, state); return state; }
  state.error = null;
  state.raw = icy.title;
  const { artist, title } = split(icy.title);
  state.onair = { artist, title, song: isSong(artist, title) };
  if (isSong(artist, title)) {
    const last = state.recent[0];
    if (!last || norm(last.artist) !== norm(artist) || norm(last.title) !== norm(title)) {
      const info = await lookup(artist, title);
      state.recent.unshift({ at: state.checked, artist, title, ...info });
      state.recent = state.recent.slice(0, KEEP);
    }
  }
  // put right songs saved before the presenter fix ("Matt" as the artist)
  for (const x of state.recent) {
    if (PRESENTERS.test((x.artist || "").trim()) && (x.title || "").includes(" - ")) {
      const k = x.title.lastIndexOf(" - ");
      x.artist = x.title.slice(k + 3).trim(); x.title = x.title.slice(0, k).trim();
      delete x.art; delete x.apple; x.tries2 = 0;
    }
  }
  state.recent = state.recent.filter((x) => !PRESENTERS.test((x.artist || "").trim()) && !isProduction(x.artist, x.title));
  // try again for earlier songs that came through without a cover (at most 2 per check)
  let tries = 0;
  for (const s of state.recent) {
    if (!s.art && !s.dz && s.at > new Date(Date.now() - 2 * 86400000).toISOString()) { s.tries2 = 0; s.dz = 1; } // one more go now Deezer is the fallback (7 Dec 2026)
    if (tries >= 3) break;
    if (s.art || (s.tries2 || 0) >= 3) continue;
    tries++;
    const info = await lookup(s.artist, s.title);
    s.tries2 = (s.tries2 || 0) + 1;
    if (info.art) Object.assign(s, info);
  }
  await st.setJSON(KEY, state);
  return state;
}

export async function read(env) {
  const st = (await store(env).get(KEY)) || { recent: [] };
  st.recent = (st.recent || []).filter((x) => isSong(x.artist, x.title));
  return st;
}

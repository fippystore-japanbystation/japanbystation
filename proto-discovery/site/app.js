/* Japan by Station · discovery prototype v2.1 (Hokkaido pilot). Real data only: places, times and "Our Take" come from our
   checked guides; coordinates from OpenStreetMap, checked by hand. Trip, saves and progress live in this browser only. */
const LIVE = "https://japanbystation.com/";
let D, PL = {}, MAP = null;
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const V = () => $("#view");
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const store = { get(k, d) { try { return JSON.parse(localStorage.getItem("jbs_" + k)) ?? d } catch (e) { return d } }, set(k, v) { try { localStorage.setItem("jbs_" + k, JSON.stringify(v)) } catch (e) {} } };
const toast = m => { const t = $("#toast"); t.textContent = m; t.classList.remove("hidden"); clearTimeout(toast.h); toast.h = setTimeout(() => t.classList.add("hidden"), 1800) };
const qs = () => new URLSearchParams(location.hash.split("?")[1] || "");
const WIDE = () => matchMedia("(min-width: 900px)").matches;

// ---------- icons ----------
const SV = (p, s = 18) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`;
const IC = {
  sight: '<path d="M3 6h18M5 6v14M19 6v14M3 10h18"/><path d="M4 3c5 2 11 2 16 0"/>',
  nature: '<path d="M3 20l6-10 4 6 3-4 5 8z"/><circle cx="17" cy="6" r="2"/>',
  onsen: '<path d="M4 17c2.5-2 5.5-2 8 0s5.5 2 8 0"/><path d="M8 12c-1-2 1-3 0-5M12 12c-1-2 1-3 0-5M16 12c-1-2 1-3 0-5"/>',
  food: '<path d="M3 11h18a9 9 0 0 1-18 0z"/><path d="M8 7l2-4M13 7l1-4"/>',
  family: '<circle cx="8" cy="7" r="3"/><circle cx="17" cy="9" r="2"/><path d="M3 21v-3a5 5 0 0 1 10 0v3M14 21v-2a3 3 0 0 1 6 0v2"/>',
  event: '<path d="M12 2v20M4.9 6.9l14.2 10.2M19.1 6.9L4.9 17.1"/><path d="M9 4l3 2 3-2M9 20l3-2 3 2"/>',
  views: '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
  stay: '<path d="M3 18V8M3 14h18v4M21 14v-3a3 3 0 0 0-3-3h-7v6"/><circle cx="7" cy="11" r="2"/>',
  station: '<rect x="6" y="3" width="12" height="13" rx="3"/><path d="M6 11h12M9 20l-2 2M15 20l2 2M9 16v4M15 16v4"/>',
  spark: '<path d="M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/>', pin: '<path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
  map: '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>', cal: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
  warn: '<path d="M12 3l10 18H2z"/><path d="M12 10v4M12 17v.5"/>', bag: '<rect x="4" y="7" width="16" height="13" rx="2"/><path d="M9 7V4h6v3M4 12h16"/>',
  search: '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>', arrow: '<path d="M5 12h14M13 6l6 6-6 6"/>', clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  book: '<path d="M4 4h7a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H4z"/><path d="M20 4h-4a2 2 0 0 0-2 2"/>',
};
const HEARTP = '<path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/>', LISTP = '<path d="M4 6h16M4 12h16M4 18h10"/>';
const TYCOL = { station: "#45505C", experience: "#B23A6B", sight: "#8B5E3C", nature: "#2F7D5B", onsen: "#C0573C", food: "#C27C0E", family: "#3D6FB6", event: "#2C8DB5", views: "#6A4FA0", stay: "#7A6A55" };
const TYNAME = { station: "Station", experience: "Experience", sight: "Sight", nature: "Nature", onsen: "Onsen", food: "Food", family: "Family", event: "Event", views: "View", stay: "Stay", town: "Town" };

// ---------- distance, time ----------
function km(a, b) { const R = 6371, r = x => x * Math.PI / 180; const dLa = r(b[0] - a[0]), dLo = r(b[1] - a[1]); const h = Math.sin(dLa / 2) ** 2 + Math.cos(r(a[0])) * Math.cos(r(b[0])) * Math.sin(dLo / 2) ** 2; return 2 * R * Math.asin(Math.sqrt(h)) }
const fmtKm = d => d < 1 ? Math.round(d * 1000) + " m" : (d < 10 ? d.toFixed(1) : Math.round(d)) + " km";
const fmtMin = m => m < 60 ? m + " min" : (Math.floor(m / 60) + "h" + (m % 60 ? " " + String(m % 60).padStart(2, "0") + "m" : ""));
const gmq = p => "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent([p.n.replace(/\s*\(.*?\)\s*/g, " ").trim(), p.food && p.food.ja, p.food ? p.food.nbh : p.area, (REGIONS[p.region] || RC).name].filter(Boolean).join(" "));
const ORG = () => { const st = trip().st; return st && START[st] ? st : RC.hub };
const isDay = p => p.t && p.t >= 40 && !(RC.cityAreas || []).includes(p.area);
const isDayTrip = p => p.tags.includes("daytrip") || p.tags.includes("beyond") || !!isDay(p) || ((RC.cityAreas || []).length > 0 && p.region === RGN && !RC.cityAreas.includes(p.area) && !/airport|station|ishikari/i.test(p.area));   /* Ling 23 Dec 19:58: day trips must not look like a quick stop */
/* Ling 23 Dec 20:26: time chips = places of THAT length (bands by the place's own visit, midpoint of a range); each place in exactly one band */
const VMIN = v => { const s = String(v || "").toLowerCase(); if (/overnight|1 night|2 days|stay/.test(s) && !/full day or/.test(s)) return 9999; if (/full day|most of a day/.test(s)) return 600; if (/half day|^(about )?half a day|an afternoon/.test(s)) return 240;   /* audit 25 Dec: "Half a day" (uzumasa-kyoto-village) had no time band */
  const m = s.match(/(\d+(?:\.\d+)?)\s*(?:[–-]\s*(\d+(?:\.\d+)?))?\s*(hours?|h\b|min)/); if (m) { const a = +m[1], b = +(m[2] || m[1]), x = (a + b) / 2; return Math.round(m[3] === "min" ? x : x * 60) }
  if (/late afternoon/.test(s)) return 210; if (/evening/.test(s)) return 150; if (/under an hour/.test(s)) return 45; if (/morning/.test(s)) return 180; return 0 };
const BAND = p => { const m = VMIN(p.v); if (m === 9999) return "9999"; const b = !m ? "" : m <= 150 ? "180" : m <= 300 ? "360" : "660"; if (p.tags.includes("beyond") || isDay(p) || isDayTrip(p)) { if (p.t && /with the trip/i.test(p.v || "")) return b || "660"; /* audit 25 Dec: a visit length that already counts the journey is not given the journey twice */ if (p.t) return m && m <= 300 && m + 2 * p.t <= 330 ? "360" : "660"; return !p.tags.includes("beyond") && b === "360" ? "360" : "660" }   /* audit 24 Dec: out of town = visit + return journey; about 5.5 h or less in all is half a day */ return b };
const BANDL = { "180": "Places that take a few hours or less.", "360": "Places that take about half a day.", "660": "Places that take a full day, and day trips out of town.", "9999": "Trips with a night away." };
const VISIT = v => /overnight|stay/i.test(v) ? 9999 : /evening/i.test(v) ? 180 : /half day/i.test(v) ? 180 : /30 min/.test(v) ? 30 : /1–2/.test(v) ? 90 : /2–3/.test(v) ? 150 : /3–4/.test(v) ? 210 : /2 hours/.test(v) ? 120 : /1 hour/.test(v) ? 60 : 120;
const START_HK = { "st-sapporo": "Sapporo", "st-otaru": "Otaru", "st-hakodate": "Hakodate", "st-chitose": "New Chitose Airport" };
const CITY = { "st-sapporo": "Sapporo", "st-otaru": "Otaru", "st-asahikawa": "Asahikawa", "st-hakodate": "Hakodate", "st-chitose": "New Chitose Airport", "st-yoichi": "Yoichi", "st-biei": "Biei", "st-furano": "Furano", "st-noboribetsu": "Noboribetsu", "st-susukino": "Susukino" };
const cityName = id => CITY[id] || stName(id);
const stName = id => (D.stations[id] || {}).n || START[id] || "";
const startLL = id => D.stations[id].ll;
function nearestStation(p) { let b = null; for (const [id, s] of Object.entries(D.stations)) { const d = km(p.ll, s.ll); if (!b || d < b[1]) b = [id, d] } return b }
// checked one-way minutes from a station, or null when our guides don't give one
function timeFrom(p, st) { if (st === RC.hub) return p.t ? [p.t, p.tt || ""] : null; const f = (D.fromt[st] || {})[p.id]; return f || null }

// ---------- dates ----------
const pad = n => String(n).padStart(2, "0");
const iso = d => d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
const day0 = s => new Date(s + "T00:00:00");
const TODAY = new Date(); TODAY.setHours(0, 0, 0, 0);
const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const fmtD = d => d.getDate() + " " + MON[d.getMonth()];
function fmtRange(a, b) { if (!b || +a === +b) return fmtD(a); return a.getMonth() === b.getMonth() ? a.getDate() + "–" + fmtD(b) : fmtD(a) + " – " + fmtD(b) }
// ---------- availability: ONE source (p.av) for every page ----------
// av.kind: place | experience | event | stay | station. Events at a place (av.events) never change whether the place is open.
// Day status, from most to least certain:
//  closed  confirmed closed (official or our checked guide)      likely  closed last season, this season not published
//  open    confirmed open (official schedule read for that date, or an event on its organiser's dates)
//  usual   usually open (regular hours checked, nothing specific for that date)
//  check   check before visiting (New Year window 28 Dec–5 Jan and no New Year schedule found)
//  unknown opening information unverified        na  opening hours don't apply (street, park, station, town, hotel)
// A missing closure NEVER makes a day "open": that needs a checked schedule.
const inHolWin = d => (d.getMonth() === 11 && d.getDate() >= 28) || (d.getMonth() === 0 && d.getDate() <= 5);
const isOff = s => s === "closed" || s === "likely";
const isAvail = s => s === "open" || s === "usual" || s === "na";
function dayStatus(p, d) {
  // Ling 17 Dec 08:23: no holiday spoon-feeding. A day is "closed" only when the place publishes it (closing dates, weekly day off,
  // season); otherwise it shows the usual hours and the reader checks holidays themselves.
  const a = p.av; if (!a) return "open";
  for (const c of a.closed || []) { if (c[2] === "likely") continue; const ca = day0(c[0]), cb = c[1] ? day0(c[1]) : new Date(8.64e15); if (d >= ca && d <= cb) return "closed" }
  for (const w of a.weekly || []) { if (d.getDay() === w[0] && (!w[1] || d >= day0(w[1])) && (!w[2] || d <= day0(w[2]))) return "closed" }
  if (a.open && !a.open.some(o => d >= day0(o[0]) && d <= day0(o[1]))) return a.outside === "closed" ? "closed" : "open";
  if (a.na) return "na";
  return "open";
}
const DS_LABEL = { closed: "Closed", likely: "Closed", open: "Open", usual: "Open", check: "Open", unknown: "Open", na: "Open" };
const MAXD = 62;
function availR(p, R) {
  // st: on | part | partchk | off | chk | unv | free (na) ; sub for on: conf | usual
  if (!R) return { st: "none" };
  const days = []; for (let d = new Date(R[0]), n = 0; d <= R[1] && n < MAXD; d.setDate(d.getDate() + 1), n++) days.push([new Date(d), dayStatus(p, d)]);
  const n = days.length, av = days.filter(x => isAvail(x[1])).length, cl = days.filter(x => isOff(x[1])).length, chk = days.filter(x => x[1] === "check").length;
  const runs = []; let cur = null; for (const [d, s] of days) { if (isAvail(s)) { if (!cur) cur = [d, d]; else cur[1] = d } else if (cur) { runs.push(cur); cur = null } } if (cur) runs.push(cur);
  const chkDays = days.filter(x => x[1] === "check").map(x => x[0]);
  const likely = days.some(x => x[1] === "likely");
  if (cl === n) return { st: "off", open: [], likely };
  if (av === n) { if (days.every(x => x[1] === "na")) return { st: "free", open: runs }; return { st: "on", sub: days.every(x => x[1] === "open" || x[1] === "na") ? "conf" : "usual", open: runs } }
  if (cl && av) return { st: "part", open: runs, chk: chkDays, likely };
  if (cl) return { st: "partchk", open: [], chk: chkDays, likely };
  if (chk) return { st: "chk", open: runs, chk: chkDays };
  return { st: "unv", open: runs };
}
const runTxt = runs => runs.map(r => fmtRange(r[0], r[1])).join(", ");
// Ling 24 Dec 09:38: an event whose last day has passed is hidden from every list (its own page still opens, with a note)
const pastEv = p => { const e = evInfo(p); return !!(e && e.isEvent && e.st === "past") };
// the main event of a place (or the place itself when it is an event), for date badges and seasons
function evInfo(p) {
  const a = p.av || {}; let name = "", d = null, approx = false, also = null;
  if (a.kind === "event" && a.open) { const G = []; for (const o of a.open) { const l = G[G.length - 1]; if (l && (day0(o[0]) - day0(l[1])) / 864e5 <= 7) l[1] = o[1]; else G.push([o[0], o[1]]) } const gi = Math.max(0, G.findIndex(o => day0(o[1]) >= TODAY)); d = G[gi < 0 ? G.length - 1 : gi]; if (G[gi + 1]) also = G[gi + 1][0] }   /* audit 24 Dec S12: days more than a week apart are separate dates, not one range */
  else if (a.kind === "experience" && a.open) { const o = a.open.find(o => day0(o[1]) >= TODAY) || a.open[a.open.length - 1]; d = [o[0], o[1]]; name = "Season" }   /* audit 25 Dec S124: first season range that is not over */
  else { const ev = (a.events || []).filter(e => day0(e.d[1]) >= TODAY).sort((x, y) => day0(x.d[0]) - day0(y.d[0]))[0];
    if (ev) { d = ev.d; name = ev.name; approx = ev.approx }
    else if (a.open) { const o = a.open.find(o => day0(o[1]) >= TODAY); if (!o) return null; d = o; name = "Open" }
    else return null }
  const A0 = day0(d[0]), B = day0(d[1]); const same = A0.getFullYear() === B.getFullYear();
  const txt = (+A0 === +B ? A0.getDate() + " " + MON[A0.getMonth()] : A0.getMonth() === B.getMonth() && same ? A0.getDate() + "–" + B.getDate() + " " + MON[A0.getMonth()] : A0.getDate() + " " + MON[A0.getMonth()] + (same ? "" : " " + A0.getFullYear()) + " – " + B.getDate() + " " + MON[B.getMonth()]) + " " + B.getFullYear();
  const days = (A0 - TODAY) / 864e5; const st = B < TODAY ? "past" : A0 <= TODAY ? "now" : days <= 62 ? "soon" : "ahead";
  const alsoT = also ? " · also " + day0(also).getDate() + " " + MON[day0(also).getMonth()] : "";
  return { a: A0, b: B, txt: (approx ? "About " : "") + txt + alsoT, st, name, isEvent: a.kind === "event" };
}
const ST_LABEL = { now: "On now", soon: "Coming soon", ahead: "Plan ahead", past: "Finished" };
function availBadge(p, R) {
  if (!R) return "";
  const r = availR(p, R); const B = (c, ic, t) => `<span class="date ${c}">${SV(IC[ic], 13)} ${t}</span>`;
  if (r.st === "on") return p.av && p.av.kind === "event" ? B("now", "cal", "On during your dates") : "";
  if (r.st === "part") return B("soon", "warn", `Open ${esc(runTxt(r.open))} only`);
  if (r.st === "off") return B("off", "warn", "Closed on your dates");
  return "";
}
function dateBadge(p, R) {
  if (R) { const b = availBadge(p, R); if (b) return b }
  const e = evInfo(p); if (!e) return "";
  if (!e.isEvent && e.name && e.name !== "Season" && e.name !== "Open" && e.st !== "now") return "";   /* audit 24 Dec: no "Soon" pill of another event on a normal place */
  return `<span class="date ${e.st}">${SV(IC.cal, 13)} ${e.name ? esc(e.name) + " · " : ""}${esc(e.txt)}${e.st === "now" ? " · On now" : e.st === "soon" ? " · Soon" : ""}</span>`;
}
// date range from a "when" value: today | tomorrow | weekend | trip | d:YYYY-MM-DD | flex
function whenRange(w) {
  const t = new Date(TODAY);
  if (w === "today") return [t, t];
  if (w === "tomorrow") { const x = new Date(t); x.setDate(x.getDate() + 1); return [x, x] }
  if (w === "weekend") { const x = new Date(t); const g = (6 - x.getDay() + 7) % 7; if (x.getDay() !== 0) x.setDate(x.getDate() + g); const y = new Date(x); if (x.getDay() === 6) y.setDate(y.getDate() + 1); return [x, y] }
  if (w && w.startsWith("d:")) { const x = day0(w.slice(2)); return [x, x] }
  if (w === "trip") { const T = trip(); if (T.d1) return [day0(T.d1), day0(T.d2 || T.d1)] }
  return null;
}
function whenLabel(w) { const R = whenRange(w); if (!R) return "Any date"; const n = { today: "Today", tomorrow: "Tomorrow", weekend: "This weekend", trip: "Your dates" }[w] || ""; return (n ? n + " · " : "") + fmtRange(R[0], R[1]) }
const avail = (p, R) => { const r = availR(p, R); return r.st === "none" ? "open" : r.st };
const tripR = () => { const T = trip(); return T.d1 ? [day0(T.d1), day0(T.d2 || T.d1)] : null };
// family ranking: suitable first, adult-oriented later; never excluded
const ADULT = ["nikka-yoichi", "beer-museum", "beer-garden", "isezushi", "masazushi", "susukino", "ramen-yokocho", "daruma", "park-hyatt-niseko"];
function prefScore(p) { const T = trip(); let s = 0; if (T.with === "family") { if (p.tags.includes("kids")) s -= 30; if (ADULT.includes(p.id)) s += 30 } if (T.with === "couple" && p.tags.includes("romantic")) s -= 15; if (T.car === "nocar" && p.car) s += 40; return s }

// ---------- your trip (shared by every page) ----------
const trip = () => store.get("trip", {});
const setTrip = o => { const t = Object.assign(trip(), o); Object.keys(t).forEach(k => { if (t[k] === "" || t[k] == null) delete t[k] }); store.set("trip", t); tripBtn(); ev("discover_trip_set", { fields: Object.keys(o).join(",") }) };
const WITH = { solo: "Solo", couple: "Couple", family: "Family with kids", friends: "Friends" };
function tripSummary(T = trip()) { const a = []; if (T.st) a.push("Staying in " + cityName(T.st)); if (T.d1) a.push(fmtRange(day0(T.d1), day0(T.d2 || T.d1))); if (T.car) a.push(T.car === "nocar" ? "No car" : "With a car"); if (T.with) a.push(WITH[T.with]); return a.join(" · ") }
function tripBtn() { const T = trip(), n = Object.keys(T).length; const b = $("#tripBtn"); if (!b) return; b.classList.toggle("set", n > 0); b.innerHTML = SV(IC.bag, 17) + `<span>${n ? "My trip" : "Your trip"}</span>` }
function tripBar() { const T = trip(); if (!Object.keys(T).length) return ""; return `<a class="tripbar" href="#/trip">${SV(IC.bag, 16)}<span><b>Your trip</b> ${esc(tripSummary(T)) || RC.name}</span><em>Edit</em></a>` }

// ---------- saving ----------
const saved = () => store.get("saved", { places: [], guides: [] });
function isSaved(kind, id) { return saved()[kind].includes(id) }
const heartSvg = on => `<svg width="18" height="18" viewBox="0 0 24 24" fill="${on ? "currentColor" : "none"}" stroke="currentColor" stroke-width="2" aria-hidden="true">${HEARTP}</svg>`;
function toggleSave(kind, id, quiet) { const s = saved(); const i = s[kind].indexOf(id); if (i >= 0) { s[kind].splice(i, 1); quiet || toast("Removed from My Japan") } else { s[kind].unshift(id); quiet || toast("Saved to My Japan") } store.set("saved", s); savedBar(); ev(i < 0 ? "discover_save" : "discover_unsave", { kind, item: id }); $$(`[data-save="${kind}:${id}"]`).forEach(b => { b.classList.toggle("on", i < 0); b.innerHTML = heartSvg(i < 0) + (b.dataset.lbl ? " " + (i < 0 ? "Saved" : "Save") : "") }) }
const heart = (kind, id, cls = "heart", lbl) => { const on = isSaved(kind, id); return `<button class="${cls} ${on ? "on" : ""}" data-save="${kind}:${id}" ${lbl ? 'data-lbl="1"' : ""} aria-label="Save">${heartSvg(on)}${lbl ? " " + (on ? "Saved" : "Save") : ""}</button>` };
function recent(id) { const r = store.get("recent", []).filter(x => x !== id); r.unshift(id); store.set("recent", r.slice(0, 12)) }
document.addEventListener("click", e => { const b = e.target.closest("[data-save]"); if (b) { e.preventDefault(); e.stopPropagation(); const [k, id] = b.dataset.save.split(":"); toggleSave(k, id) } });

// ---------- collections ----------
const COLS_HK = [
  { id: "snow-no-ski", t: "Snow Without Skiing", kick: "Winter in Japan", s: "Snow parks, penguins in the snow and ice festivals", f: p => p.tags.includes("snowplay") || p.tags.includes("animals") || p.tags.includes("festival"), img: "shikotsu-ice" },
  { id: "unreal", t: "Japan That Feels Unreal", kick: "Beyond the ordinary", s: "Places that don't look real in winter", f: p => p.tags.includes("unreal"), img: "blue-pond" },
  { id: "nocar", t: "No Car? No Problem.", kick: "Hokkaido by train & bus", s: "Day trips from Sapporo by train and bus", f: p => p.tags.includes("nocar") && isDay(p), img: "otaru-canal" },
  { id: "relax", t: "Relax & Unwind", s: "Onsen towns and steaming valleys", f: p => p.tags.includes("onsen") || p.tags.includes("relax"), img: "jozankei" },
  { id: "eat", t: "Eat Like a Local", s: "Markets, seafood bowls and lamb barbecue", f: p => p.ty === "food", img: "sankaku-market" },
  { id: "views", t: "Find Beautiful Views", s: "Night views, lights and photo spots", f: p => p.tags.includes("views") || p.tags.includes("photo"), img: "moiwa" },
  { id: "kids", t: "Travel with Kids", s: "Penguins, snow play and cookies", f: p => p.tags.includes("kids"), img: "teine" },
  { id: "nature", t: "Escape to Nature", s: "Ponds, waterfalls, valleys and drift ice", f: p => p.tags.includes("nature"), img: "abashiri-aurora" },
  { id: "beyond", t: "Worth the Journey", kick: "Been to Japan before?", s: "Further from Sapporo, and worth it", f: p => p.tags.includes("beyond") || (p.t && p.t >= 140), img: "sounkyo-ice" },
  { id: "oneday", t: "Only Have One Day?", s: "Day trips from Sapporo Station that fit comfortably", f: p => isDay(p) && p.t * 2 + VISIT(p.v) + 60 <= 660, img: "jigokudani" },
  { id: "special", t: "Stay Somewhere Special", s: "When the hotel is the trip", f: p => p.tags.includes("stay") || p.tags.includes("special"), img: "park-hyatt-niseko" },
  { id: "reel-snow", t: "Don't ski? 3 ways to play in Sapporo's snow", reel: "6.9k views · 287 saves", s: "The places from our Reel", f: p => ["dome-snow", "takino", "teine"].includes(p.id), img: "dome-snow" },
  { id: "reel-otaru", t: "Going to Otaru this winter?", reel: "16.9k views · 568 saves", s: "The places from our Reel", f: p => p.area === "Otaru" || p.id === "nikka-yoichi", img: "otaru-canal" },
  { id: "extra-day", t: "One extra day from Sapporo: Otaru, Jozankei or Asahiyama Zoo?", s: "The three options from our guide", f: p => ["otaru-canal", "jozankei", "asahiyama-zoo"].includes(p.id), img: "asahiyama-zoo" },
  { id: "reel-zoo", t: "Going to Asahiyama Zoo this winter?", reel: "8.7k views · 204 saves", s: "The places from our Reel, plus what's nearby", f: p => ["asahiyama-zoo", "blue-pond", "shirahige-falls", "sounkyo-ice"].includes(p.id), img: "asahiyama-zoo" },
];
const SUBS_HK = [["snowplay", "Snow play"], ["animals", "Winter animals"], ["illumination", "Lights"], ["festival", "Ice festivals"], ["onsen", "Snowy onsen"], ["views", "Views"], ["food", "Food"], ["kids", "With kids"], ["nocar", "No car"], ["free", "Free"], ["romantic", "Romantic"]];
const colPlaces = c => D.places.filter(p => c.f(p) && (!evInfo(p) || evInfo(p).st !== "past"));
const COL = id => COLS.find(c => c.id === id);
const withImg = ps => ps.filter(p => p.img);

// ---------- cards ----------
const phImg = p => p.img ? `<img loading="lazy" src="${esc(p.img)}" alt="" onerror="this.style.visibility='hidden'">` : `<div class="noimg" style="background:${TYCOL[p.ty]}">${SV(IC[p.ty] || IC.pin, 30)}</div>`;   /* audit 20 Dec: no internal "No photo yet" text for visitors */
function travelFact(p, from) { from = from || ORG(); const t = timeFrom(p, from); if (t) return ["From " + cityName(from), fmtMin(t[0]) + (p.walk ? " + walk" : "")]; if (p.t && from !== RC.hub) return ["From " + RC.city + " (not your base)", fmtMin(p.t)]; if (!p.ll) return ["Where", p.area]; const d = km(startLL(from), p.ll); return d <= 6 ? ["Straight line from " + cityName(from), fmtKm(d)] : ["Where", p.area] }
function card(p, from, inMap, R, dh) {
  const dt = isDayTrip(p);
  return `<article class="pc" data-id="${p.id}"><a class="ph" href="#/place/${p.id}">${phImg(p)}<span class="ty" style="--c:${TYCOL[p.ty]}">${SV(IC[p.ty] || IC.pin, 12)} ${TYNAME[p.ty] || "Place"}</span></a>${heart("places", p.id)}
  <div class="bd">${dateBadge(p, R)}<h3><a href="#/place/${p.id}">${esc(p.xt || p.n)}</a></h3><div class="loc">${p.xt ? esc(p.n) + " · " : ""}${esc(p.area)}, ${esc((REGIONS[p.region] || RC).name)}</div>
  <div class="facts f2"><div class="fv"><b>Visit</b>${esc(p.v)}</div><div><b>Access</b>${p.car ? "Car needed" : "No car"}</div>${dt ? `<div class="fdt"><b>${BAND(p) === "9999" ? "Overnight" : "Day trip"}</b>Out of town</div>` : ""}${dh != null ? `<div class="fnb"><b>From here</b>${dh < 0.05 ? "A minute away" : fmtKm(dh)}</div>` : ""}</div>
  <p class="why">${esc(p.why)}</p>
  <div class="cta"><a class="pri" href="#/place/${p.id}">Details</a>${inMap ? `<a href="https://www.google.com/maps/dir/?api=1&destination=${p.ll[0]},${p.ll[1]}&travelmode=transit" target="_blank" rel="noopener">Directions</a>` : p.ll ? `<a href="#/map?p=${p.id}">On the map</a>` : `<a href="${gmq(p)}" target="_blank" rel="noopener">Find on Google Maps</a>`}</div></div></article>`;
}
function lrow(p, sub, R) { return `<a class="lrow" href="#/place/${p.id}"><div class="li">${phImg(p)}</div><div class="lt"><b>${esc(p.xt || p.n)}</b><small>${p.xt ? esc(p.n) + " · " : ""}${esc(sub || (p.area + " · " + p.v))}</small>${dateBadge(p, R)}</div>${heart("places", p.id, "hbtn sm")}</a>` }
window.imgNext = im => { let a = (im.dataset.alt || "").split("|").filter(Boolean); const box = im.closest(".catgrid"); if (box && a.length > 1) { const used = new Set([...box.querySelectorAll("img")].filter(x => x !== im).map(x => x.getAttribute("src"))); const k = a.findIndex(u => !used.has(u)); if (k > 0) a = a.slice(k) }   /* audit 25 Dec S130: a tile whose photo fails does not fall back to the photo of the tile beside it */
  if (a.length) { im.dataset.alt = a.slice(1).join("|"); im.src = a[0] } else im.style.visibility = "hidden" };
window.mcErr = im => { const c = im.closest(".mc"), g = c && c.parentElement; if (g && g.classList.contains("mgrid") && g.querySelectorAll(".mc").length > 6) c.remove(); else im.style.visibility = "hidden" };
function mcard(p, R) { return `<article class="mc"><a href="#/place/${p.id}"><div class="mi"><img loading="lazy" src="${esc(p.img)}" alt="" onerror="mcErr(this)"></div><h3>${esc(p.n)}</h3><small>${esc(p.area)}${isDayTrip(p) && BAND(p) !== "9999" ? " · Day trip" : ""} · ${esc(p.v)}</small>${R || (evInfo(p) && evInfo(p).st !== "now") ? dateBadge(p, R) : ""}</a>${heart("places", p.id)}</article>` }
function savedBar() { let b = $("#savebar"); if (!b) { b = document.createElement("a"); b.id = "savebar"; b.href = "#/saved"; document.body.appendChild(b) } const n = saved().places.length, h = location.hash || "#/"; const hide = !n || h.startsWith("#/saved") || h.startsWith("#/map") || h.startsWith("#/inspire") || h.startsWith("#/trip"); b.classList.toggle("hidden", hide); document.body.classList.toggle("hasbar", !hide); b.innerHTML = `<span>${heartSvg(true)} ${n} ${n === 1 ? "place" : "places"} saved</span><em>See my list ${SV(IC.arrow, 14)}</em>` }
const visual = ps => ({ cards: withImg(ps), rest: ps.filter(p => !p.img) });
let TILE_USED = null;   /* audit 25 Dec S130: on the home, two tiles side by side never show the same photo */
function tile(c) { let p = PL[c.img]; if (!p || !p.img) p = withImg(colPlaces(c))[0]; if (TILE_USED && p && TILE_USED.has(p.img)) { const q = withImg(colPlaces(c)).find(x => !TILE_USED.has(x.img)); if (q) p = q } if (TILE_USED && p) TILE_USED.add(p.img); const alt = withImg(colPlaces(c)).filter(x => x !== p).slice(0, 4).map(x => x.img).join("|"); return `<a class="tile" href="#/c/${c.id}">${p ? `<img loading="lazy" src="${esc(p.img)}" alt="" data-alt="${esc(alt)}" onerror="imgNext(this)">` : ""}<span>${c.reel ? `<em>${esc(c.reel)}</em>` : ""}${esc(c.t)}<small>${colPlaces(c).length} places</small></span></a>` }
const shortT = s => { const t = (D.guides[s] || {}).t || s; return t.split(/[:?]/)[0] };
const gurl = (s, sid) => LIVE + s + "?from=discover" + (sid ? "#" + sid : "");
function glink(s, sid, sec) { const g = D.guides[s] || {}; return `<a class="gl" href="${gurl(s, sid)}">${g.img ? `<img loading="lazy" src="${esc(g.img)}" alt="">` : `<div class="gi">${SV(IC.book, 22)}</div>`}<div><div class="gt">${esc(g.t || s)}</div><div class="gs">${sec && sec !== "Top" ? "Jumps to: " + esc(sec) : esc((g.c || "").slice(0, 110))}</div></div></a>` }
function answerCard(s) { const g = D.guides[s] || {}; return `<a class="answer" href="${gurl(s)}">${g.img ? `<img src="${esc(g.img)}" alt="">` : ""}<div><span class="kick">Best answer · ${esc(g.cat || "Guide")}</span><h3>${esc(g.t)}</h3><p>${esc(g.c || "")}</p><em>Read the answer ${SV(IC.arrow, 15)}</em></div></a>` }
const row = (html, cls = "") => `<div class="row ${cls}">${html}</div>`;

// ---------- HOME ----------
function regionPick() { /* Ling 23 Dec 19:39: big, obviously tappable region picker on the home */
  const cnt = k => ALLP.filter(p => p.region === k && p.kind !== "station" && p.kind !== "stay" && p.kind !== "foodgroup" && !p.rest && (!evInfo(p) || evInfo(p).st !== "past")).length;
  return `<section class="rpick" aria-label="Where are you going?"><h2>Where are you going?</h2><p class="hsub">Pick a region. Everything below changes to match.</p><nav class="rcards">${Object.entries(REGIONS).filter(([, r]) => !r.hidden).map(([k, r]) => `<a class="rcard${k === RGN ? " on" : ""}" href="#/r/${k}" ${k === RGN ? 'aria-current="true"' : ""} onclick="ev('discover_region',{region:'${k}'})"><img src="${esc((r.hero && (r.hero.imgM || r.hero.img)) || "")}" alt="" onerror="this.style.visibility='hidden'"><span><b>${esc(r.name)}</b><small>${cnt(k)} things to do</small></span></a>`).join("")}</nav></section>` }
function regionTabs() { return `<nav class="rtabs" aria-label="Region">${Object.entries(REGIONS).filter(([, r]) => !r.hidden).map(([k, r]) => `<a class="${k === RGN ? "on" : ""}" href="#/r/${k}" onclick="ev('discover_region',{region:'${k}'})">${esc(r.name)}${r.beta ? "" : ""}</a>`).join("")}</nav>` }
const gimg = s => (D.guides[s] || {}).img || "";
const pimg = (pid, g) => (PL[pid] && PL[pid].img) || gimg(g);
const ESS = [["when", "When to visit", /in-(january|february|march|april|may|june|july|august|september|october|november|december)|when-to|best-time|season|cherry|autumn|winter-|summer|snow-festival/],
  ["stay", "Where to stay", /where-to-stay|hotel|stay-|ryokan|-stay|hostel|sleep/],
  ["around", "Getting around", /station|which-exit|subway|bus|train|getting-around|metro|luggage|lockers|vs-|which-namba|which-station/],
  ["airport", "Airport transport", /airport|narita|haneda|kansai|chitose|landing/],
  ["pass", "Rail passes and IC cards", /pass|ic-card|suica|icoca|jr-/],
  ["book", "What to book in advance", /book|tickets|reserv/],
  ["first", "First-time tips", /first|wish-i-knew|things-i|mistakes|tips|etiquette|what-to-wear/],
  ["kids", "Travelling with kids", /kids|family|families|toddler|children|stroller|parents/],
  ["days", "Sample itineraries", /days|one-day|itinerary|extra-day|half-day|free-day|-in-a-day|3-5-or-7/]];
function regGuides() { return Object.entries(D.guides).filter(([, g]) => g.city === RC.name) }
function guidesPage() {
  const gs = regGuides(); const used = new Set();
  const topics = ESS.map(([k, t, re]) => { const l = gs.filter(([sl]) => re.test(sl)).map(([sl]) => sl); return [k, t, l] }).filter(x => x[2].length);
  const byCat = {}; gs.forEach(([sl, g]) => (byCat[g.cat || "More"] = byCat[g.cat || "More"] || []).push(sl));
  V().innerHTML = `${regionTabs()}<div class="pad narrow"><span class="kick red">${esc(RC.name)}</span><h1>Guides and travel essentials</h1><p class="sub">${gs.length} checked guides. Read what you need, in any order.</p>
  <div class="chips wrap">${topics.map(([k, t]) => `<a href="#/guides" onclick="event.preventDefault();document.getElementById('e-${k}').scrollIntoView({behavior:'smooth'})">${esc(t)}</a>`).join("")}</div></div>
  <div class="narrow">${topics.map(([k, t, l]) => `<section class="sec" id="e-${k}"><div class="sh2"><h2>${esc(t)}</h2></div><div class="glist">${l.slice(0, 5).map(sl => glink(sl)).join("")}</div>${l.length > 5 ? `<details class="all"><summary>${l.length - 5} more</summary><div class="glist">${l.slice(5).map(sl => glink(sl)).join("")}</div></details>` : ""}</section>`).join("")}
  <section class="sec"><div class="sh2"><h2>All ${esc(RC.name)} guides by topic</h2></div>${Object.entries(byCat).sort((x, y) => y[1].length - x[1].length).map(([c, l]) => `<details class="all"><summary>${esc(c)} (${l.length})</summary><div class="glist">${l.map(sl => glink(sl)).join("")}</div></details>`).join("")}</section>
  <section class="sec"><a class="plancta" href="#/trip"><div><span class="kick">Optional</span><b>My trip settings</b><span>Dates, where you're staying, car or not, who's coming. Discover uses them to sort what you see.</span></div><em>Set ${SV(IC.arrow, 16)}</em></a></section></div>`;
}
function home() {
  const T = trip(); const used = new Set(); const take = (ps, n) => { const out = []; for (const p of ps) { if (out.length >= n) break; if (!used.has(p.id)) { used.add(p.id); out.push(p) } } return out };
  const mo = new Date().getMonth() + 1;
  const live = s => { if (s.months && !s.months.includes(mo)) return false; const c = COL(s.c); if (!c) return false; const ps = colPlaces(c); if (s.events) return ps.filter(p => { const e = evInfo(p); return e && (e.st === "now" || e.st === "soon") }).length >= 3; return ps.length >= 3 };
  const stories = RC.stories.filter(live).map(s => ({ ...s, href: "#/c/" + s.c, s: typeof s.s === "function" ? s.s() : s.s, img: (s.g && gimg(s.g)) || pimg(s.p) })).filter(s => s.img);
  const H0 = RC.hero; stories.unshift({ href: "#/dest/" + RGN, kick: "Discover Japan · " + RC.name, t: H0.t, s: H0.s, more: H0.cta, img: H0.img, imgM: H0.imgM, credit: H0.credit, pos: H0.pos, posM: H0.posM, hero: 1 });
  let feelIds = RC.feel.slice(); if (T.with === "family") feelIds = ["kids", ...feelIds.filter(x => x !== "kids")];
  const feel = feelIds.map(COL).filter(c => c && colPlaces(c).length >= 3);
  const R = T.d1 ? whenRange("trip") : null;
  const worthAll = (RC.worth || []).map(i => PL[i]).filter(p => p && p.region === RGN && (!evInfo(p) || evInfo(p).st !== "past")); const worth = take(worthAll, 4);  /* audit 20 Dec (Ling 22:19): 4 per home section, then See all */
  const sevAll = D.places.filter(p => { if (R) return p.ot && p.ot.ev && avail(p, R) === "on"; const e = evInfo(p); return e && (e.st === "now" || e.st === "soon") }).sort((a, b) => evInfo(a).a - evInfo(b).a);
  const sev = take(sevAll, 4);
  const beyondC = COL(RGN === "hokkaido" ? "nocar" : "daytrip"); const beyond = beyondC ? take(withImg(colPlaces(beyondC)), 4) : [];
  const reels = COLS.filter(c => c.reel);
  const ess = ESS.map(([k, t, re]) => [k, t, regGuides().filter(([sl]) => re.test(sl)).length]).filter(x => x[2]);
  const sv = saved().places.map(i => PL[i]).filter(Boolean).slice(0, 8);
  const sec = (h, sub, inner, more) => inner ? `<section class="sec hsec"><div class="sh2"><h2>${h}</h2>${sub ? `<p class="sub">${sub}</p>` : ""}</div>${inner}${more ? `<p class="note"><a class="lnk" href="${more[0]}">${more[1]} ${SV(IC.arrow, 14)}</a></p>` : ""}</section>` : "";
  /* V1.5 home (Ling 23 Dec: "首页太长…去哪里、兴趣、多少时间应该在中上的位置"): hero → search → what to explore + how much time → 6 things to do → seasonal → not sure? → Instagram → guides. Moved off home, not deleted: "Where are you staying" = Explore's "starting from" + times; essentials = Guides tab; other destinations = region tabs; saved = the saved bar. */
  const hero = stories[0], more = stories.slice(1);
  const okP = p => p.img && p.kind !== "station" && p.kind !== "stay" && p.kind !== "foodgroup" && !p.rest && p.ty !== "food" && (!evInfo(p) || evInfo(p).st !== "past");
  const allTodo = D.places.filter(p => p.kind !== "station" && p.kind !== "stay" && p.kind !== "foodgroup" && !p.rest && (!evInfo(p) || evInfo(p).st !== "past"));
  used.clear(); const todo6 = take([...worthAll, ...withImg(colPlaces(COL(feelIds[0]) || feel[0]))].filter(okP).concat(D.places.filter(okP)), 10);
  const sev2 = sevAll.filter(p => p.img && !used.has(p.id)).slice(0, 6);
  const feel8 = feel.slice(0, 10);
  /* Ling 24 Dec 14:53 job 3(d): one "Popular to book" row of places that carry a booking box (own Klook product first, then most-mentioned) */
  const bkAll = D.places.filter(p => okP(p) && (!p.region || p.region === RGN) && bookFor([p.bk, p.g].filter(Boolean))).sort((a, b) => (+(b.bk || "").startsWith("pb-") - +(a.bk || "").startsWith("pb-")) || ((b.nment || 0) - (a.nment || 0)));
  const bk6 = (bkAll.filter(p => !used.has(p.id)).length >= 4 ? bkAll.filter(p => !used.has(p.id)) : bkAll).slice(0, 6);
  V().innerHTML = `${regionPick()}${tripBar()}
  <section class="story one" id="story"><a class="slide hero0" href="#/explore?go=1">${hero.imgM ? `<picture><source media="(max-width:700px)" srcset="${esc(hero.imgM)}"><img src="${esc(hero.img)}" alt="" style="--pos:${hero.pos || "50% 50%"};--posm:${hero.posM || hero.pos || "50% 50%"}"></picture>` : `<img src="${esc(hero.img)}" alt="">`}<div class="cap"><h1>${esc(hero.t)}</h1><p>Find things to do. Save what you love.</p><span class="more">Explore all ${allTodo.length} things to do ${SV(IC.arrow, 16)}</span></div>${hero.credit ? `<small class="hcred">${esc(hero.credit)}</small>` : ""}</a></section>
  <form class="hsearch" onsubmit="event.preventDefault();location.hash='#/search?q='+encodeURIComponent(this.q.value)">${SV(IC.search || IC.pin, 18)}<input name="q" placeholder="${innerWidth < 500 ? "Search " + esc(RC.name) : "What do you want to do in " + esc(RC.name) + "?"}" aria-label="Search"><button>Search</button></form>
  <section class="sec hsec h15"><div class="sh2"><h2>What would you like to explore?</h2><p class="hsub">Pick what you like and we show the places that match.</p></div><div class="catgrid">${(TILE_USED = new Set(), feel8.map(c => tile(c)).join(""))}${(TILE_USED = null, "")}</div>
   <h3 class="h3s">How much time do you have?</h3><p class="hsub h3sub">Tell us how long you have: we show places of that length.</p><div class="timechips sm">${[["180", "A few hours"], ["360", "Half a day"], ["660", "A full day"], ["9999", "A night away"]].filter(([v]) => bandHas(v)).map(([v, l]) => `<a href="#/explore?time=${v}&go=1">${l}</a>`).join("")}</div></section>
  <section class="sec hsec h15 band"><div class="sh2"><h2>Things to do in ${esc(RC.name)}</h2><p class="hsub">The places most visitors to ${esc(RC.name)} pick first. Tap ♡ to save one for later.</p></div><div class="mgrid">${todo6.map(p => mcard(p, R)).join("")}</div>
   <a class="bigbtn" href="#/explore?go=1">View all ${allTodo.length} things to do ${SV(IC.arrow, 15)}</a></section>
  <div class="hstrip">${shopBanner({ id: "home-" + RC.name }, "home")}</div>
  ${bk6.length >= 4 ? `<section class="sec hsec h15"><div class="sh2"><h2>Popular to book in ${esc(RC.name)}</h2><p class="hsub">Tickets, passes and tours you can sort before you go. Tap one to see what it is and how to book.</p></div><div class="mgrid">${bk6.map(p => mcard(p, R)).join("")}</div></section>` : ""}
  ${sev2.length ? `<section class="sec hsec h15"><div class="sh2"><h2>${R ? "On during your visit" : "Seasonal events"}</h2><p class="hsub">${R ? "Events on during your dates. Tap one to see times and how to get there." : "On for a short time this winter. Tap one to see dates and how to go."}</p></div>${row(sev2.map(p => mcard(p, R)).join(""), "mrow")}</section>` : ""}
  ${more.length ? `<section class="sec hsec h15 band"><div class="sh2"><h2>Not sure what to choose?</h2><p class="hsub">Ready-made sets of places if you'd rather not choose one by one.</p></div>${row(more.map(s => `<a class="tile big" href="${s.href}"><img loading="lazy" src="${esc(s.img)}" alt="" onerror="this.style.visibility='hidden'"><span>${esc(s.t)}<small>${esc(s.s || "")}</small></span></a>`).join(""), "tiles")}<a class="bigbtn soft" href="#/inspire">Inspire me ${SV(IC.arrow, 15)}</a></section>` : ""}
  ${reels.length ? `<section class="sec hsec h15"><div class="sh2"><h2>Seen on Instagram</h2><p class="hsub">Places from our Reels, all in one set.</p></div>${row(reels.map(c => tile(c)).join(""), "tiles")}</section>` : ""}
  <section class="sec hsec h15"><div class="sh2"><h2>Guides &amp; essentials</h2><p class="hsub">Trains, passes, airport transfers and where to stay, all checked.</p></div><a class="gline" href="#/guides">${SV(IC.book, 18)}<span><b>Guides and travel essentials</b><small>Where to stay, getting around, airport, passes, what to book</small></span>${SV(IC.arrow, 16)}</a></section>`;
  $$(".esslist a").forEach(a => a.onclick = e => { e.preventDefault(); location.hash = "#/guides"; setTimeout(() => { const t = document.getElementById("e-" + a.dataset.e); t && t.scrollIntoView() }, 120) });
  let stSel = (T.st && START[T.st]) ? T.st : RC.hub, mSel = 60;
  const others = () => { const areas = {}; D.places.forEach(p => { if (p.kind !== "station" && !Object.values(START).includes(p.area)) areas[p.area] = (areas[p.area] || 0) + 1 }); const top = Object.entries(areas).filter(x => x[1] >= 2).sort((a, b) => b[1] - a[1]).slice(0, 14);
    return `<p class="note">Staying somewhere else? Search for your town, or pick an area we cover.</p><form class="hsearch in" onsubmit="event.preventDefault();location.hash='#/search?q='+encodeURIComponent(this.q.value)"><input name="q" placeholder="Your town or hotel area"><button>Search</button></form><div class="chips wrap">${top.map(([a, n]) => `<a href="#/search?q=${encodeURIComponent(a)}">${esc(a)} <small>${n}</small></a>`).join("")}</div><div class="btns pad0"><a class="pri" href="#/dest/${RGN}">Browse all of ${esc(RC.name)} ${SV(IC.arrow, 15)}</a><a href="#/map">${SV(IC.map, 15)} Map</a></div>` };
  const stFill = () => {
    $$("#stChips button").forEach(b => b.classList.toggle("on", b.dataset.st === stSel)); $$("#minTabs button").forEach(b => b.classList.toggle("on", +b.dataset.m === mSel));
    $("#minTabs").style.display = stSel === "other" ? "none" : "";
    if (stSel === "other") { $("#stRes").innerHTML = others(); return }
    const R = tripR(); const ok = p => !pastEv(p) && (!R || avail(p, R) !== "off");
    const ck = D.places.filter(p => p.ll && p.kind !== "station" && p.kind !== "stay" && ok(p)).map(p => [p, timeFrom(p, stSel)]).filter(x => x[1] && x[1][0] <= mSel && x[1][0] >= 0).sort((a, b) => (a[1][0] + prefScore(a[0]) / 3) - (b[1][0] + prefScore(b[0]) / 3));
    const wk = RC.walkKm || 2.5;
    const near = D.places.filter(p => p.ll && !timeFrom(p, stSel) && p.kind !== "station" && p.kind !== "stay" && km(startLL(stSel), p.ll) <= wk && ok(p)).sort((a, b) => km(startLL(stSel), a.ll) - km(startLL(stSel), b.ll));
    const city = cityName(stSel);
    let h = ck.length ? `<p class="note">Within reach of ${esc(city)}, as checked in our guides. Travel time is on each place page.</p>${row(ck.slice(0, 4).map(([p]) => card(p, stSel, false, R)).join(""))}` : "";
    if (near.length && ck.length < 4) h += `<div class="grp">Around ${esc(city)}</div><p class="note">Straight-line distance from ${esc(city)} station; walking time not checked.</p>${row(withImg(near).slice(0, 4).map(p => card(p, stSel, false, R)).join(""))}`;
    if (!ck.length) h = `<p class="note">We haven't checked travel times from ${esc(city)} to other areas yet, so here's what's around ${esc(city)}.</p>` + (near.length ? h : `<div class="empty">Nothing from our guides around ${esc(city)} yet.</div>`);
    const hk = Object.entries(HUBS).find(([k, H]) => H.st === stSel);
    h += `<div class="btns pad0"><a class="pri" href="#/explore?from=${stSel}&go=1">Everything from ${esc(city)} ${SV(IC.arrow, 15)}</a>${hk ? `<a href="#/dest/${hk[0]}">${esc(hk[1].city)} guide</a>` : ""}<a href="#/map?from=${stSel}">${SV(IC.map, 15)} Map</a></div>`;
    $("#stRes").innerHTML = h;
  };
  if ($("#stRes")) { $$("#stChips button").forEach(b => b.onclick = () => { stSel = b.dataset.st; if (stSel !== "other") { setTrip({ st: stSel }); toast("Staying in " + cityName(stSel) + " · saved to your trip") } stFill() });
  $$("#minTabs button").forEach(b => b.onclick = () => { mSel = +b.dataset.m; stFill() }); stFill() }
  const sc = $("#story"); window.slide = d => sc.scrollBy({ left: d * sc.clientWidth, behavior: "smooth" });
  if ($("#dots")) sc.onscroll = () => { const i = Math.round(sc.scrollLeft / sc.clientWidth); $$("#dots i").forEach((d, j) => d.classList.toggle("on", i === j)) };
}
function recentBlock() { const r = store.get("recent", []).map(i => PL[i]).filter(Boolean); if (!r.length) return ""; return `<section class="sec"><div class="sh2"><h2>Continue exploring</h2><p class="sub">Recently viewed on this device.</p></div>${row(r.map(p => card(p)).join(""))}</section>` }

// ---------- YOUR TRIP ----------
function tripPage() {
  const T = trip(); const ch = (k, v, n) => `<button class="${T[k] === v ? "on" : ""}" onclick="setTrip({${k}:'${T[k] === v ? "" : v}'});route()">${n}</button>`;
  const nx = n => { const x = new Date(TODAY); x.setDate(x.getDate() + n); return iso(x) };
  V().innerHTML = `<div class="pad narrow"><span class="kick red">Your trip</span><h1>Tell us about your trip</h1><p class="loc">Every page uses this: Discover, Explore, Map, Saved, Plan and Search. Skip anything. It stays on this device.</p></div>
  <div class="q narrow">
   <h3>Where are you going?</h3><div class="chips wrap">${Object.entries(REGIONS).filter(([, r]) => !r.hidden).map(([k, r]) => `<button class="${RGN === k ? "on" : ""}" onclick="setRegion('${k}');setTrip({dest:'${k}',st:''});route()">${esc(r.name)}</button>`).join("")}</div>
   <h3>Which city are you staying in?</h3><div class="chips wrap">${Object.entries(START).map(([k, n]) => ch("st", k, n)).join("")}</div>
   <h3>When are you there?</h3><div class="dates"><label>From<input type="date" id="d1" value="${T.d1 || ""}" min="${iso(TODAY)}"></label><label>To<input type="date" id="d2" value="${T.d2 || ""}" min="${iso(TODAY)}"></label></div>
   <div class="chips wrap"><button onclick="setTrip({d1:'${nx(0)}',d2:'${nx(0)}'});route()">Just today</button><button onclick="setTrip({d1:'${nx(1)}',d2:'${nx(1)}'});route()">Tomorrow</button><button onclick="setTrip({d1:'',d2:''});route()">Flexible / not sure</button></div>
   <h3>Who's travelling?</h3><div class="chips wrap">${Object.entries(WITH).map(([k, n]) => ch("with", k, n)).join("")}</div>
   <h3>Getting around</h3><div class="chips wrap">${ch("car", "nocar", "No car, train and bus")}${ch("car", "car", "With a car")}</div></div>
  <div class="btns narrow pad0"><a class="pri" href="#/">Done ${SV(IC.arrow, 15)}</a><button onclick="store.set('trip',{});tripBtn();route()">Clear my trip</button></div>
  ${Object.keys(T).length ? `<p class="note narrow">Now: ${esc(tripSummary(T) || RC.name)}</p>` : ""}`;
  const upd = () => { const a = $("#d1").value, b = $("#d2").value; setTrip({ d1: a, d2: b && b >= a ? b : a }); route() };
  $("#d1").onchange = upd; $("#d2").onchange = upd;
}

// ---------- INSPIRE ME (curated, not random) ----------
function inspireOrder() {
  const seen = store.get("seenInspire", []);
  const pool = D.places.filter(p => p.img && p.ph >= 2 && (!evInfo(p) || evInfo(p).st !== "past"));
  const score = p => { const e = evInfo(p); return p.ph * 3 + (e ? { now: 4, soon: 3, ahead: -2 }[e.st] || 0 : 1) + (p.tags.includes("unreal") ? 2 : 0) + (p.tags.includes("beyond") ? 1 : 0) + (seen.includes(p.id) ? -12 : 0) + Math.random() * 2.5 };
  const left = pool.map(p => [p, score(p)]).sort((a, b) => b[1] - a[1]); const out = [];
  while (left.length) { const prev = out[out.length - 1]; let i = left.findIndex(([p]) => !prev || (p.ty !== prev.ty && p.area !== prev.area)); if (i < 0) i = 0; out.push(left.splice(i, 1)[0][0]) }
  return out;
}
function inspire() {
  const pool = inspireOrder(); const seen = store.get("seenInspire", []);
  V().innerHTML = `<div class="feed" id="feed">${pool.map((p, i) => { const ot = p.ot || {}; const t = timeFrom(p, ORG()); return `<section class="fs"><img src="${esc(p.img)}" alt="" ${i > 1 ? 'loading="lazy"' : ""}><div class="fcap"><div class="fmeta">${dateBadge(p)}<span class="floc">${SV(IC.pin, 14)} ${esc(p.area)}, ${esc(RC.name)}${isDayTrip(p) ? " · Day trip" : ""}</span></div>
   <h2>${esc(p.xt || p.hook || p.n)}</h2><div class="fname">${esc(p.n)}</div>${ot.best ? `<p><b>Best time:</b> ${esc(ot.best)}</p>` : ""}<div class="fbtn">${heart("places", p.id, "hbtn", 1)}<a href="#/place/${p.id}">Details</a><button onclick="nextFs()">Show me another ↓</button></div></div>${p.credit ? `<span class="fcred">${esc(p.credit)}</span>` : ""}</section>` }).join("")}
   <section class="fs end"><div class="fcap"><h2>That's all ${pool.length} for now.</h2><p>We add places as we check them.</p><div class="fbtn"><a href="#/saved">See what you saved</a><a href="#/map">Open the map</a></div></div></section></div>`;
  const f = $("#feed"); window.nextFs = () => f.scrollBy({ top: f.clientHeight, behavior: "smooth" });
  f.onscroll = () => { const i = Math.round(f.scrollTop / f.clientHeight); const p = pool[i]; if (p && !seen.includes(p.id)) { seen.push(p.id); store.set("seenInspire", seen.slice(-40)) } };
}

// ---------- COLLECTION ----------
function collection(id) {
  const c = COL(id); if (!c) return notFound();
  const sub = qs().get("s"); const all = colPlaces(c);
  const subs = SUBS.filter(([k]) => { const n = all.filter(p => p.tags.includes(k) || p.ty === k).length; return n >= 2 && n < all.length });
  const ps = sub ? all.filter(p => p.tags.includes(sub) || p.ty === sub) : all; const { cards, rest } = visual(ps);
  const gs = [...new Set(all.map(p => p.g))]; const hp = PL[c.img] && PL[c.img].img ? PL[c.img] : withImg(all)[0];
  V().innerHTML = `<div class="hub">${hp ? `<img src="${esc(hp.img)}" alt="">` : ""}<div class="hubin">${c.reel ? `<span class="kick">Seen on Instagram · ${esc(c.reel)}</span>` : c.kick ? `<span class="kick">${esc(c.kick)}</span>` : ""}<h1>${esc(c.t)}</h1><div class="hs">${esc(c.s)}</div></div></div>
  ${subs.length ? `<div class="chips"><a href="#/c/${id}" class="${!sub ? "on" : ""}">All ${all.length}</a>${subs.map(([k, n]) => `<a href="#/c/${id}?s=${k}" class="${sub === k ? "on" : ""}">${n}</a>`).join("")}</div>` : ""}
  <div class="btns pad0"><a class="pri" href="#/map?c=${id}${sub ? "&s=" + sub : ""}">${SV(IC.map, 16)} View all on the map</a><button onclick="saveAll('${id}')">${heartSvg(false)} Save all</button></div>
  <div class="grp">Places</div><div class="list">${withStrips(cards.map(p => card(p)), "c-" + id)}</div>${rest.length ? `<div class="grp">More places</div>${rest.map(p => lrow(p)).join("")}` : ""}
  <div class="grp">Read more in our guides</div><div class="glist">${gs.map(s => glink(s)).join("")}</div>
  <section class="sec"><div class="sh2"><h2>More like this</h2></div>${row(COLS.filter(x => x.id !== id && !x.reel && colPlaces(x).length >= 3).slice(0, 6).map(x => tile(x)).join(""), "tiles")}</section>`;
}
window.saveAll = id => { const s = saved(); colPlaces(COL(id)).forEach(p => { if (!s.places.includes(p.id)) s.places.unshift(p.id) }); store.set("saved", s); toast("All places saved"); route() };

// ---------- PLACE ----------
function groupMentions(p) {
  const start = (p.ot && p.ot.src) || p.g; const G = { start: [], get: [], day: [], more: [] };
  for (const m of p.mentions) { const g = D.guides[m[0]] || {}; if (m[0] === start && !G.start.length) G.start.push(m); else if (g.k === "transport") G.get.push(m); else if (g.k === "daytrip") G.day.push(m); else G.more.push(m) }
  return G;
}
const WD = ["Sundays", "Mondays", "Tuesdays", "Wednesdays", "Thursdays", "Fridays", "Saturdays"];
// ---------- BOOKING (Ling 17 Dec 09:51): the same booking options our DMs use, shown after the useful part, never at the top ----------
const partnerOf = u => /expedia/.test(u) ? "Expedia" : /agoda/.test(u) ? "Agoda" : /trip\.com/.test(u) ? "Trip.com" : "Klook";
function bookFor(slugs) { for (const s of slugs) { if (s === "-") return null; const b = (D.books || {})[s]; if (b) return [s, b] } return null }
function bookBox(slugs, title, from) {
  const hit = bookFor(slugs); if (!hit) return ""; const [s, b] = hit;
  const isPass = /subway ticket|amazing pass|freepass|area pass|rail pass/i.test(b.t); if (isPass && title === "Book before you go") title = "A pass that can help here";   /* audit 24 Dec */
  const opts = b.opts.map(([l, u]) => `<a class="bk" href="${esc(u)}" target="_blank" rel="sponsored noopener" onclick="ev('discover_affiliate_click',{partner:'${partnerOf(u)}',guide:'${s}',from:'${from}'})"><b>${esc(l === "Book it" ? (isPass ? "See the pass on " : "See it on ") + partnerOf(u) : l)}</b><span>${partnerOf(u)} ${SV(IC.arrow, 13)}</span></a>`).join("");
  return `<section class="bookbox"><div class="th">${esc(title || "Book before you go")}</div><p>${esc(b.t)}</p>${opts}<p class="bkn">Booking through these links helps keep our guides free. Same price for you.</p></section>`;
}
// Ling 20 Dec 21:57: every place page should lead somewhere useful. When this place has nothing real to book, suggest
// 2 nearby Discover places that do (stays inside Discover, soft wording, no "book on Klook" line here).
function alsoLike(p) {
  if (!p.ll) return "";
  const c = ALLP.filter(q => q.id !== p.id && q.region === p.region && !q.rest && q.ll && q.kind !== "foodgroup" && q.kind !== "station" && q.kind !== "stay" && bookFor([q.bk, q.g].filter(Boolean)))
    .map(q => [km(p.ll, q.ll), q]).sort((a, b) => a[0] - b[0]).slice(0, 2).map(x => x[1]);
  if (!c.length) return "";
  return `<section class="alsolike"><div class="th">You might also like</div><p>Close to here, if you have time for one more.</p>${row(c.map(q => card(q)).join(""))}</section>`;
}
/* audit 24 Dec (Ling: no "read on ... / in our guide" lines for visitors): keep only the sentences of a note that are a fact for the visitor */
const NOTE_US = /\bread on\b|\bfrom our\b|\bin our\b[^.]*\bguides?\b|Official pages read|\(checked 20|listed there|given there|published there|aren't given|isn't listed|Yahoo! Transit|when we checked|Source in our/i;
const noteV = n => String(n || "").replace(/([.!?])\s+(?=[A-Z0-9"'(])/g, "$1\u0001").split("\u0001").filter(s => s.trim() && !NOTE_US.test(s)).join(" ").trim();
function availBlock(p) {
  const a0 = p.av; if (!a0) return ""; const a = Object.assign({}, a0, { note: noteV(a0.note), closed: (a0.closed || []).filter(c => !c[1] || day0(c[1]) >= TODAY) });
  const R = tripR(); const rows = []; const F = p.food;
  if (F) { if (F.cuisine || F.ja) rows.push(["Food", esc(F.cuisine || "") + (F.ja ? ` <span class="ja">${esc(F.ja)}</span>` : "")]); if (p.rest) rows.push(["Good for", F.meals.split("").map(m => MEALW[m]).join(", ")]); if (F.where) rows.push(["Where", esc(F.where)]); if (F.lo) rows.push(["Last order", esc(F.lo)]); if (F.pay) rows.push(["Payment", esc(F.pay)]); if (F.fam) rows.push(["Families", esc(F.fam)]) }
  if (a.hours) rows.push(["Hours", esc(a.hours)]);
  if (a.price) rows.push(["Price", esc(a.price)]);
  if (a.open) rows.push([a.kind === "event" ? "Dates" : "Season", a.open.map(o => fmtRange(day0(o[0]), day0(o[1]))).join(", ") + (a.kind !== "event" && a.outside === "closed" ? " · closed outside" : "")]);
  if ((a.closed || []).length) if (a.closed.some(c => c[2] !== "likely")) rows.push(["Closed", a.closed.filter(c => c[2] !== "likely").map(c => (c[1] ? fmtRange(day0(c[0]), day0(c[1])) : "from " + fmtD(day0(c[0])))).join(" · ")]);
  if ((a.weekly || []).length) { const wk = a.weekly, plain = wk.every(w => !w[1]), opn = [1, 2, 3, 4, 5, 6, 0].filter(d => !wk.some(w => w[0] === d));   /* audit 25 Dec: 4+ closed weekdays read as the open days ("Fridays and Saturdays only"), not five "Closed …" */
    if (plain && wk.length >= 4 && opn.length) rows.push(["Open", opn.map(d => WD[d]).join(opn.length === 2 ? " and " : ", ") + " only"]);
    else rows.push(["Weekly", wk.map(w => "Closed " + WD[w[0]] + (w[1] ? " (" + fmtRange(day0(w[1]), day0(w[2])) + ")" : "")).join(", ")]) }
  if (a.reserve) rows.push([a.reserve === "required" ? "Booking needed" : "Book ahead", esc(a.rnote || (a.reserve === "required" ? "You need a booking to go." : "Booking ahead is a good idea."))]);
  else if (a.rnote) rows.push(["Booking", esc(a.rnote)]);
  (a.events || []).forEach(e => rows.push([esc(e.name), (e.approx ? "About " : "") + fmtRange(day0(e.d[0]), day0(e.d[1])) + (e.note ? " · " + esc(e.note) : "")]));
  let mine = "";
  if (R && !a.na) { const r = availR(p, R); if (r.st === "off") mine = `<div class="avmine off">Closed for your whole trip (${fmtRange(R[0], R[1])})</div>`; else if (r.st === "part") mine = `<div class="avmine part">Open on ${runTxt(r.open)} of your trip only</div>`; else if (a.kind === "event") mine = `<div class="avmine on">On during your trip dates</div>` }
  const stl = "";
  if (!rows.length && !a.note && !mine) return "";   /* S11: no empty card */
  return `<section class="avcard"><div class="th">${a.kind === "event" ? "Dates and times" : "Opening and dates"}</div>${mine}${rows.map(r => `<div class="tr"><b>${r[0]}</b><span>${r[1]}</span></div>`).join("")}${a.note ? `<p class="avnote">${esc(a.note)}</p>` : ""}${a.na || a.kind === "event" || !a.hours ? "" : `<p class="avnote">These are the usual hours. Holidays and New Year can change them, so check with the place before you go.</p>`}<div class="tsrc"><span class="st ${a.status}">${stl}</span>${a.checked ? " · checked " + fmtD(day0(a.checked)) + " " + a.checked.slice(0, 4) : ""}${a.src_url ? ` · <a href="${esc(a.src_url)}" target="_blank" rel="noopener">official source</a>` : ""}${a.src ? ` · <a href="${gurl(a.src)}">source guide</a>` : ""}</div></section>`;
}
function glance(p) {
  const a = p.av || {}; const t = []; const st = ORG();
  const mt = timeFrom(p, st);
  const hubOK = st !== RC.hub || !p.tt || !/\b(from|via) [A-Z]|→/.test(p.tt) || new RegExp("\\b" + RC.city.split(" ")[0] + "\\b", "i").test(p.tt);   /* S10: p.t is measured from the station named in p.tt, which is not always the hub */
  const ttm = st === RC.hub && /^(\d+) min\b/.exec(p.tt || "");
  if (mt) { if (hubOK) t.push(["From " + cityName(st), fmtMin(ttm ? +ttm[1] : mt[0]) + (p.walk ? " + walk" : "")]) } else if (p.t && p.kind !== "station" && st === RC.hub) t.push(["From " + RC.city, fmtMin(p.t)]);
  if (p.walk) t.push([t.length ? "Then walk" : "From the station", p.walk]);
  t.push(["Visit", p.v]);
  if (a.price) t.push(["Price", a.price.split(" · ")[0]]);
  if (a.hours) { const hp = a.hours.split(" · "); t.push(["Hours", hp[0].split(" (")[0] + (hp.length > 1 ? ", more below" : "")]) }  /* audit 25 Dec: the tile showed only the first part ("Mon–Tue 9:00–20:00") as if those were all the hours */
  if (!a.hours && !a.price && p.season && p.season !== "All year") t.push(["When", p.season]);
  t.push(["Access", p.car ? "Car or tour" : "No car needed"]);
  return `<div class="glance">${t.slice(0, 5).map(x => `<div><b>${esc(x[0])}</b><span>${esc(x[1])}</span></div>`).join("")}</div>`;
}
// Ling 23 Dec 20:39 + 20:46 + 20:48: place page order = explanation → slot 2 (booking: Klook match → a fitting general
// affiliate, rotated → free shopping guide card) → slot 3 (full guide button + shopping guide line) → nearby last.
/* Phase 1 sprint run 1 (Ling 23 Dec 22:24 "expedia then"): Expedia city lines only. Agoda ("@tokyo-hotel" etc., and "@otaru-hotel" for Otaru) comes back when Ling says so. */
const HOTELS = { tokyo: [["tokyo-where-to-stay-first-trip", "Tokyo"]], osaka: [["osaka-hotels-by-budget", "Osaka"]], kyoto: [["kyoto-where-to-stay-first-trip", "Kyoto"]], hokkaido: [["sapporo-where-to-stay-first-trip", "Sapporo"]] };
// "@slug" = tracked Agoda city link (/go/agoda/<slug>, functions/go map); Ling 23 Dec 22:04/22:14: alternate Expedia and Agoda by place-id hash.
const hashS = s => { let h = 7; for (const c of s) h = (h * 31 + c.charCodeAt(0)) | 0; return Math.abs(h) };
const outOfTown = p => p.tags.includes("daytrip") || p.tags.includes("beyond") || !!isDay(p) || (((REGIONS[p.region] || {}).cityAreas || []).length > 0 && !REGIONS[p.region].cityAreas.includes(p.area) && !/airport|station|ishikari/i.test(p.area));
function hotelBox(s, city, p) {
  if (s[0] === "@") { const u = LIVE + "go/agoda/" + s.slice(1); return `<section class="bookbox"><div class="th">Staying in ${esc(city)}?</div><p>If you still need a room, you can compare hotels in ${esc(city)} for your dates in one search.</p><a class="bk" href="${esc(u)}" target="_blank" rel="sponsored noopener" onclick="ev('discover_affiliate_click',{partner:'Agoda',guide:'${s.slice(1)}',from:'place_hotel',place:'${p.id}'})"><b>Compare rooms in ${esc(city)}</b><span>Agoda ${SV(IC.arrow, 13)}</span></a><p class="bkn">Booking through these links helps keep our guides free. Same price for you.</p></section>` }
  const b = (D.books || {})[s]; if (!b) return ""; const u = b.opts[0][1];
  return `<section class="bookbox"><div class="th">Staying in ${esc(city)}?</div><p>If you still need a room, you can compare hotels in ${esc(city)} for your dates in one search. Our guide <a href="${gurl(s)}">${esc(shortT(s))}</a> helps you pick the area first.</p><a class="bk" href="${esc(u)}" target="_blank" rel="sponsored noopener" onclick="ev('discover_affiliate_click',{partner:'${partnerOf(u)}',guide:'${s}',from:'place_hotel',place:'${p.id}'})"><b>Compare rooms in ${esc(city)}</b><span>${partnerOf(u)} ${SV(IC.arrow, 13)}</span></a><p class="bkn">Booking through these links helps keep our guides free. Same price for you.</p></section>`;
}
function shopCard(p) {
  return `<section class="shopcard"><div class="th">Shopping while you're in Japan?</div><p>See what's really cheaper here, and what isn't, before you buy. Free guide, no email.</p><a class="bk" href="${LIVE}shopping-guide/?from=discover" onclick="ev('shop_entry',{from:'discover',place:'${p.id}'})"><b>Open the free shopping guide</b><span>${SV(IC.arrow, 13)}</span></a></section>`;
}
// a strip after every 8th card in long lists (Ling 22:04/22:14)
const withStrips = (arr, key) => arr.map((h, i) => h + ((i + 1) % (window.innerWidth >= 700 ? 12 : 8) === 0 && i < arr.length - 1 ? shopBanner({ id: key + i }, "list") : "")).join("");
// Ling 23 Dec 21:58 + 22:04/22:08/22:10: Klook box AND hotel box together (either may be missing), then a slim
// shopping-guide strip on EVERY place page (5 strips rotated by place id, never the same one twice in a row), then the full guide.
const SGS = [["s1", "Not everything is <b>cheaper in Japan</b>", "Free guide"], ["s2", "We did <b>the research</b>. You just shop.", "Free guide"], ["s3", "<b>Free</b> Japan shopping guide. No email.", "Download"], ["s4", "What's <b>really worth buying</b> in Japan?", "Free guide"], ["s5", "We shortlisted what's <b>worth buying</b> in Japan", "Free guide"]];
function shopBanner(p, from) {
  let i = hashS(p.id) % SGS.length;
  try { const last = sessionStorage.getItem("jbs_sgs"); if (last === SGS[i][0]) i = (i + 1) % SGS.length; sessionStorage.setItem("jbs_sgs", SGS[i][0]) } catch (e) { }
  const b = SGS[i];
  return `<a class="sgs ${b[0]}" href="${LIVE}shopping-guide/?from=discover" onclick="ev('shop_entry',{from:'discover',place:'${from || p.id}',banner:'${b[0]}'})"><span class="sgt"><span class="sgb">by Japan by Station</span><span class="sgh">${b[1]}</span></span><span class="sgo">${b[2]}</span></a>`;
}
// Ling 24 Dec 11:20: under the booking box, "you might also be interested": other things in the same region that have their OWN tracked Klook line.
// Links stay inside Discover (each opens its place page, which carries the booking box). Nearest first; one place per product.
function moreBook(p, cur) {
  if (p.rest || p.kind === "foodgroup") return "";
  const seen = new Set(cur ? [cur] : []), c = [];
  D.places.filter(q => q.id !== p.id && q.region === p.region && !q.rest && q.bk && q.bk !== "-" && q.kind !== "station" && q.kind !== "stay" && q.kind !== "foodgroup")
    .map(q => { const h = bookFor([q.bk]); const e = evInfo(q); return (h && /klook/.test(h[1].opts[0][1]) && !(e && e.isEvent && e.st !== "now")) ? [p.ll && q.ll ? km(p.ll, q.ll) : 999 - (q.nment || 0) / 100, q, h[1].opts[0][1]] : null })
    .filter(Boolean).sort((x, y) => x[0] - y[0])
    .forEach(([d, q, u]) => { if (c.length < 3 && !seen.has(u)) { seen.add(u); c.push(q) } });
  if (c.length < 2) return "";
  return `<section class="bookbox morebk"><div class="th">You might also be interested in</div><p>More activities ${outOfTown(p) && p.region !== "hokkaido" ? "in and around" : "in"} ${esc((REGIONS[p.region] || RC).name)} from our guides. Tap one to see what it is and how to book.</p>${c.map(q => `<a class="bk" href="#/place/${q.id}" onclick="ev('discover_more_book',{place:'${p.id}',to:'${q.id}'})"><b>${esc(q.xt || q.n)}</b><span>${esc((q.v || "").replace(/\s*\(.*$/, ""))} ${SV(IC.arrow, 13)}</span></a>`).join("")}</section>`;
}
function slot2(p) {
  if (p.kind === "station") return { h: "", shop: false };
  if (p.kind === "stay") return { h: p.bk && p.bk !== "-" ? bookBox([p.bk], "Check rooms for your dates", "place") : "", shop: false };   /* audit 25 Dec: a stay page shows its OWN hotel's tracked line (place_books), never the guide's tour line */
  const b = bookBox([p.bk, p.g].filter(Boolean), "Book before you go", "place");
  let L = [];
  if (/hakone/i.test(p.area + " " + p.n) && D.books["hakone-base-yumoto-gora-lake-ashi"]) L = [["hakone-base-yumoto-gora-lake-ashi", "Hakone"]];
  else if (!outOfTown(p)) L = (HOTELS[p.region] || []).filter(x => x[0][0] === "@" || D.books[x[0]]);
  const x = L.length ? L[hashS(p.id) % L.length] : null;
  const cur = bookFor([p.bk, p.g].filter(Boolean));
  return { h: (b || "") + moreBook(p, cur ? cur[1].opts[0][1] : null) + (x ? hotelBox(x[0], x[1], p) : ""), shop: false };
}
function slot3(p, gsrc, shop) {
  const g = gsrc && D.guides[gsrc] ? `<a class="fullbtn" id="fullg" href="${gurl(gsrc)}" onclick="ev('discover_deep_guide',{place:'${p.id}',guide:'${gsrc}'})"><span>${p.gg ? "More for your trip:" : "Read the full guide:"} <b>${esc(shortT(gsrc))}</b></span>${SV(IC.arrow, 16)}</a>` : "";
  return `<div class="slot3">${shopBanner(p)}${g}</div>`;
}
// Ling 23 Dec 20:02: ONE nearby block per place page (no duplicates), clean sidebar facts, guide fed into the page.
function nearbyBlock(p, R) {
  const notPast = x => { const e = evInfo(x); return !(e && e.isEvent && e.st === "past") };   /* Phase 1: an event that is over is never suggested */
  let list = [];
  if (p.ll) list = D.places.filter(x => x.id !== p.id && x.ll && !x.rest && notPast(x) && !["food", "stay", "station"].includes(x.ty) && x.kind !== "station" && x.kind !== "stay" && x.kind !== "foodgroup")
    .map(x => [x, km(p.ll, x.ll)]).filter(x => x[1] <= 15).sort((a, b) => a[1] - b[1]);
  const seen = new Set(); const pick = [];
  for (const [x, d] of list) { const k = (x.xt || x.n).toLowerCase(); if (seen.has(k) || (d < 0.03 && x.n === p.n)) continue; seen.add(k); pick.push([x, d]); if (pick.length >= 4) break }
  const okA = x => x.id !== p.id && !x.rest && notPast(x) && !["food", "stay", "station"].includes(x.ty) && x.kind !== "station" && x.kind !== "stay" && x.kind !== "foodgroup" && x.region === p.region && x.area === p.area;
  if (!pick.length && !p.ll) D.places.filter(okA).sort((a, b) => (b.img ? 1 : 0) - (a.img ? 1 : 0) || (b.nment || 0) - (a.nment || 0)).forEach(x => { const k = (x.xt || x.n).toLowerCase(); if (pick.length < 4 && !seen.has(k)) { seen.add(k); pick.push([x, null]) } });   /* audit 25 Dec (S108): no map pin -> places of the SAME area first, never another town's */
  const sameArea = !p.ll && pick.length > 0;
  if (!pick.length) D.places.filter(x => x.id !== p.id && x.img && notPast(x) && !["food", "stay", "station"].includes(x.ty) && x.kind !== "station" && x.region === p.region && x.tags.filter(t => p.tags.includes(t)).length >= 2).slice(0, 4).forEach(x => pick.push([x, null]));
  const okN = x => x.id !== p.id && x.img && !x.rest && notPast(x) && !["food", "stay", "station"].includes(x.ty) && x.kind !== "station" && x.kind !== "stay" && x.kind !== "foodgroup" && x.region === p.region;
  /* Phase 1: places without a pin still end with ONE block: same area first, then the region's best-known places (heading says "You might also like", S13) */
  if (!pick.length) { const seenF = new Set(); D.places.filter(x => okN(x) && x.area === p.area).concat(D.places.filter(okN).sort((a, b) => (b.nment || 0) - (a.nment || 0))).forEach(x => { const k = (x.xt || x.n).toLowerCase(); if (pick.length < 4 && !seenF.has(k)) { seenF.add(k); pick.push([x, null]) } }) }
  if (!pick.length) return "";
  const near = !!(p.ll && pick[0][1] !== null && pick[0][1] <= 3);   /* audit 24 Dec: "Nearby" only when the closest one is within 3 km */
  const food = p.ll ? D.places.filter(x => x.id !== p.id && x.n !== p.n && x.ty === "food" && x.ll && km(p.ll, x.ll) <= 1.5).slice(0, 4) : [];
  return `<section class="sec nearby"><div class="sh2"><h2>${near ? "Nearby, if you have time for one more" : "You might also like"}</h2><p class="sub">${near ? "Closest to here first, with how long each visit takes." : "More places in " + esc(sameArea ? p.area : (REGIONS[p.region] || RC).name) + " from our guides."}</p></div>${row(pick.map(([x, d]) => card(x, null, false, R, d)).join(""))}${food.length ? `<p class="nbfood"><a href="#/map?p=${p.id}&ty=food">Food nearby:</a> ${food.map(x => esc(x.n)).join(" · ")}</p>` : ""}</section>`;
}
/* Phase 1: a place without written key points shows the checked facts we hold (hours, price, way there, when), never new text */
function keyPts(p) {
  if ((p.hl || []).length) return p.hl; const a = p.av || {}, o = [];
  if (a.hours) o.push("Hours: " + a.hours); if (a.price) o.push("Price: " + a.price);
  if (p.tt && p.kind !== "station") o.push("Getting there: " + p.tt);
  if (p.season && p.season !== "All year" && !a.hours) o.push("When: " + p.season);
  if (a.rnote) o.push(a.rnote);
  return o.length >= 2 ? o.slice(0, 4) : [];
}
// Phase 1 (24 Dec): a place without a sourced "tt" line shows its own way-there key point (named station + minutes / on foot) in the Getting there row.
const WAYRE = /(Station|\bJR\b|\bLine\b|\bExit\b|[Ss]ubway|Metro\b|Hankyu|Hanshin|Keihan|Kintetsu|Nankai|Odakyu|Keio\b|Tobu|Seibu|Tokyu|Shinkansen|Monorail|streetcar|tram\b)/;
function getThere(p) {
  if (p.tt) return p.tt;
  const h = (p.hl || []).find(x => WAYRE.test(x) && /\bmin\b|minutes?|on foot|walk|stops? from/i.test(x) && x.length < 140);
  return h || "";
}
function place(id) {
  const p = PL[id]; if (!p) return notFound(); recent(id);
  const ot = p.ot || {}; const acc = ot.acc; const accSt0 = acc && acc[0] ? cityName(acc[0]) : null; const accB = String(accSt0 || "").replace(/\s*(Station|Airport)$/, "").toLowerCase(); const accSt = accSt0 && (String(acc[1]).toLowerCase().includes(accB) || String(p.area || "").toLowerCase().includes(accB)) ? accSt0 : null; /* audit 25 Dec: no bold station name the line itself does not use ("Susukino · Odori subway station is right underneath") */ const R = tripR();
  const rowsOT = [["worth", "Worth it?"], ["best", "Best time"], ["long", "How long"], ["combo", "Combine with"], ["watch", "Watch out for"]].filter(([k]) => ot[k]);
  const nearAll = p.ll ? D.places.filter(x => x.id !== id && x.ll).map(x => [x, km(p.ll, x.ll)]).sort((a, b) => a[1] - b[1]) : [];
  const gt = getThere(p); const useAcc = acc && !(p.tt && !WAYRE.test(acc[1]) && WAYRE.test(p.tt)); /* Phase 1 run 3: a sourced line that names the station wins over a hand note that names none */ const gsrc = (ot.src) || p.g; const e = evInfo(p); const S2 = slot2(p);
  V().innerHTML = `<div class="phero2${p.img ? "" : " short"}">${p.img ? `<img src="${esc(p.img)}" alt="" onerror="this.style.display='none'">` : `<div class="noimg" style="background:${TYCOL[p.ty]}">${SV(IC[p.ty] || IC.pin, 44)}</div>`}${heart("places", id)}
   <div class="pcap"><div class="badges"><span class="badge" style="color:${TYCOL[p.ty]}">${SV(IC[p.ty] || IC.pin, 13)} ${TYNAME[p.ty] || "Place"}</span>${dateBadge(p, R)}</div>${p.xt ? `<div class="pxt">${esc(p.xt)}</div>` : ""}<h1>${esc(p.n)}</h1><div class="ploc">${SV(IC.pin, 14)} ${esc(p.area)}, ${esc((REGIONS[p.region] || RC).name)}${p.approx ? " · map pin approximate" : ""}</div></div></div>
  ${p.credit ? `<div class="credit">${esc(p.credit)}</div>` : ""}
  ${glance(p)}
  <div class="pgrid"><div class="pmain">
  ${pastEv(p) ? `<div class="avmine off">This event is over for this season (it ended ${esc(fmtD(e.b))}). It no longer shows in lists, search or the map.</div>` : ""}
  <p class="lead">${esc(p.intro || p.why)}</p>
  ${keyPts(p).length ? `<ul class="hl">${keyPts(p).map(h => `<li>${SV('<path d="M5 12l5 5L20 7"/>', 16)}<span>${esc(h)}</span></li>`).join("")}</ul>` : ""}
  ${rowsOT.length ? `<div class="take"><div class="th">Our Take</div>${rowsOT.map(([k, n]) => `<div class="tr"><b>${n}</b><span>${esc(ot[k])}</span></div>`).join("")}<div class="tsrc">Our editorial view, built on facts from our guide <a href="${gurl(ot.src)}">${esc(shortT(ot.src))}</a>${ot.checked ? " · checked " + esc(ot.checked) : ""}</div></div>` : ""}
  <div id="pdeep" class="pdeep" data-id="${esc(id)}"></div>
  ${availBlock(p)}
  <div id="pbook">${S2.h}</div>
  ${slot3(p, gsrc, S2.shop)}
  </div><aside class="paside">
  <div class="btns">${heart("places", id, "pri", 1)}${p.ll ? `<a href="https://www.google.com/maps/dir/?api=1&destination=${p.ll[0]},${p.ll[1]}&travelmode=transit" target="_blank" rel="noopener">Directions</a><a href="#/map?p=${id}">${SV(IC.map, 15)} Map</a>` : `<a href="${gmq(p)}" target="_blank" rel="noopener">Find on Google Maps</a>`}${p.kind === "foodgroup" ? `<a class="pri2" href="${LIVE + p.g}">View food guide</a>` : ""}</div>
  <div class="kv">${useAcc ? `<div><b>Getting there</b><span>${accSt ? `<strong>${esc(accSt)}</strong> · ` : ""}${esc(acc[1])}</span></div>` : gt && p.kind !== "station" ? `<div><b>Getting there</b><span>${esc(gt)}</span></div>` : ""}
   ${p.walk && p.kind !== "station" && !(gt && /foot|walk/i.test(gt)) && !sameWords(p.walk, useAcc ? acc[1] : gt) ? `<div><b>From the station</b><span>${esc(p.walk)}</span></div>` : ""}
   <div><b>Visit</b><span>${esc(p.v)}</span></div>
   <div><b>Access</b><span>${p.car ? "Car or tour needed" : "Train / bus / walk, no car needed"}</span></div>
   </div>
  ${p.ll ? `<div class="mini side"><div id="pMap" class="fill"></div></div>` : ""}
  </aside></div>
  ${nearbyBlock(p, R)}`;
  if (p.ll) miniMap("pMap", [p].concat(nearAll.filter(x => x[1] <= 3 && x[0].kind !== "station").slice(0, 8).map(x => x[0])));
  deepLoad(p);
}
/* audit 24 Dec: "From the station" is not printed when "Getting there" already says the same words */
function sameWords(a, b) { const W = s => (String(s || "").replace(/<[^>]+>/g, " ").toLowerCase().match(/[a-z0-9]+/g) || []); const w = W(a), g = new Set(W(b)); return w.length > 0 && w.filter(x => g.has(x)).length / w.length >= 0.8 }
// Guide text split into plain blocks by the guide's own bold lead-ins ("<b>From the ticket gate:</b>" → How to get there).
const GBK = [["get", "How to get there", /get there|getting|from the|station|by train|by bus|access|route|way in|ticket gate|transfer|exit/i], ["price", "Prices and tickets", /price|ticket|cost|fee|pay|entry|admission|cash|yen|¥/i],
  ["when", "When to go", /when|hours|open|dates?|season|time to go|best time|timing|crowd/i], ["know", "Good to know", /catch|tip|good to know|note|watch|careful|bring|wear|skip|don't|rule|warning|kids|famil/i]];
function splitGuide(html) {
  const out = { like: [], price: [], get: [], when: [], know: [] };
  const box = document.createElement("div"); box.innerHTML = html;
  [...box.children].forEach(el => {
    const b = el.tagName === "P" && el.firstElementChild && /^(B|STRONG)$/.test(el.firstElementChild.tagName) && el.innerHTML.trim().startsWith("<" + el.firstElementChild.tagName.toLowerCase()) ? el.firstElementChild.textContent : "";
    const lab = b && /:\s*$|:$/.test(b.trim()) ? b : "";
    const k = lab ? (GBK.find(g => g[2].test(lab)) || [null])[0] : null;
    (out[k || "like"]).push(el.outerHTML);
  });
  return out;
}
const DEEPV = "16";
function deepLoad(p) {
  const el = document.getElementById("pdeep"); if (!el) return;
  fetch("pl/" + encodeURIComponent(p.id) + ".json?v=" + DEEPV).then(r => r.ok ? r.json() : null).then(r => {
    const el2 = document.getElementById("pdeep"); if (!r || !el2 || el2.dataset.id !== p.id) return;
    const ttl = t => esc(String(t || "").replace(/^\s*\d+\s*[·.)-]\s*/, ""));
    const part = (x, h) => x ? `<h2 class="dh">${h}</h2>${x.t ? `<div class="dsub">${ttl(x.t)}</div>` : ""}<div class="dbody">${x.html.replace(/<table/g, '<div class="tw"><table').replace(/<\/table>/g, "</table></div>")}</div>` : "";
    const src = (r.about || r.how || {}).g || p.g;
    const ph = r.ph || [];
    const fig = x => x ? `<figure class="dph"><img src="${esc(x.u)}" alt="${esc(x.a || p.n)}" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>${esc(x.c || "")}</figcaption></figure>` : "";
    const sum = (r.sum || []).length ? `<h2 class="dh">About ${esc(p.n)}</h2><div class="dbody dsum"><p>${esc(r.sum[0])}</p>${fig(ph[0])}${r.sum.slice(1).map(t => `<p>${esc(t)}</p>`).join("")}</div>` : fig(ph[0]);
    if ((r.sum || []).length >= 2) { const le = document.querySelector(".pmain > p.lead"), t = le && le.textContent;   /* audit 25 Dec (S86): a 500+ character intro that "About" repeats right below shows its opening sentences only */
      if (t && t.length > 420) { const ss = t.match(/[^.!?]+[.!?]+(?:\s+|$)/g) || []; let out = "", hold = "";
        for (const x of ss) { hold += x; if (/\b(?:Mt|St|Dr|No|Mr|Mrs|approx|vs|e\.g|i\.e|[A-Z])\.\s*$/.test(hold) || /\d\.\s*$/.test(hold) && /^\d/.test(t.slice((out + hold).length))) continue; if (out && (out + hold).length > 300) break; out += hold; hold = ""; if (out.length > 180) break }
        if (out.trim().length >= 60 && out.length < t.length - 40) le.textContent = out.trim() } }
    const bk = "";
    const fix = h => h.replace(/<table/g, '<div class="tw"><table').replace(/<\/table>/g, "</table></div>");
    const A = r.about ? splitGuide(r.about.html) : { like: [], price: [], get: [], when: [], know: [] };
    if (r.how) { const H = splitGuide(r.how.html); const hk = /get there|getting|how to get|by train|by bus|which way|ways|route|station/i.test(r.how.t || "") ? "get" : "how"; A.how = []; ["price", "when", "know"].forEach(k => A[k] = A[k].concat(H[k])); A[hk] = (A[hk] || []).concat(H.like, H.get) }
    const blk = [["like", "What it's like", r.about && r.about.t], ["price", "Prices and tickets"], ["get", "How to get there", r.how && /get|train|bus|way|route|station/i.test(r.how.t || "") ? r.how.t : ""], ["how", "How to do it", r.how && r.how.t], ["when", "When to go"], ["know", "Good to know"]].filter(([k]) => (A[k] || []).length);
    let body = ""; let first = true; let bkDone = !bk;
    blk.forEach(([k, h, sub]) => {
      body += `<details class="gblk"${first ? " open" : ""} ontoggle="if(this.open)ev('discover_place_block',{place:'${p.id}',block:'${k}'})"><summary><h2 class="dh">${h}</h2></summary>${sub ? `<div class="dsub">${ttl(sub)}</div>` : ""}<div class="dbody">${fix(A[k].join("\n"))}</div>${k === "like" ? fig(ph[1]) : ""}</details>`;
      first = false;
      if (!bkDone && (k === "price" || (k === "like" && !A.price.length))) { body += bk; bkDone = true }
    });
    if (!bkDone) body += bk;
    el2.innerHTML = sum + body + (blk.length ? "" : fig(ph[1]));
    if (r.about || r.how) { const x = r.about || r.how, fg = document.getElementById("fullg"), src2 = x.g; if (src2 && D.guides[src2]) { if (fg) { if (fg.getAttribute("href").split("?")[0] === LIVE + src2 && x.a) fg.href = gurl(src2, x.a) } else { const sl = document.querySelector(".pmain"); if (sl) { const a = document.createElement("a"); a.className = "fullbtn"; a.id = "fullg"; a.href = gurl(src2, x.a); a.innerHTML = `<span>Read the full guide: <b>${esc(shortT(src2))}</b></span>${SV(IC.arrow, 16)}`; a.onclick = () => ev("discover_deep_guide", { place: p.id, guide: src2 }); let s3 = sl.querySelector(".slot3"); if (!s3) { s3 = document.createElement("div"); s3.className = "slot3"; sl.appendChild(s3) } s3.appendChild(a) } } } }
    el2.querySelectorAll('.dbody a[rel~="sponsored"]').forEach(a => a.addEventListener("click", () => ev("discover_affiliate_click", { partner: partnerOf(a.href), guide: src, from: "place_deep" })));
  }).catch(() => {});
}

// ---------- EXPLORE ----------
const AREAS_HK = { "": "All of Hokkaido", sapporo: "Sapporo", otaru: "Otaru & Yoichi", furano: "Biei & Furano", asahikawa: "Asahikawa & Sounkyo", south: "Onsen south of Sapporo", hakodate: "Hakodate & the south", far: "Tomamu, Niseko & the east" };
const AREA_OF_HK = p => ({ Sapporo: "sapporo", Otaru: "otaru", Yoichi: "otaru", Biei: "furano", Furano: "furano", Asahikawa: "asahikawa", Sounkyo: "asahikawa", Noboribetsu: "south", Jozankei: "south", "Lake Shikotsu": "south", Hakodate: "hakodate", Matsumae: "hakodate" }[p.area] || "far");
const TL = { "180": "A few hours", "360": "Half day", "660": "Full day", "9999": "Overnight" }, HL = { walk: "Walking", transit: "Train & bus", drive: "Driving" };
function exOpts(q) { const T = trip(); return { from: q.get("from") || T.st || "", time: q.get("time") || "", how: q.get("how") || (T.car === "nocar" ? "transit" : ""), area: q.get("area") || "", i: (q.get("i") || "").split(",").filter(Boolean), when: q.get("when") || (T.d1 ? "trip" : "flex") } }
/* audit 25 Dec: the home shows a time chip only when that length has at least one place to show today (Kyoto "A night away" opened an empty page) */
function bandHas(v) { return D.places.some(p => { if (!p.ll || p.kind === "station" || p.kind === "stay") return false; const e = evInfo(p); if (e && e.isEvent && e.st === "past") return false; if (avail(p, null) === "off") return false; if (p.av && (p.av.kind === "event" || p.av.kind === "experience") && p.av.open && isOff(dayStatus(p, TODAY))) return false; return BAND(p) === v }) }
function exploreResults(o) {
  const from = o.from || RC.hub, av = o.time ? +o.time : 0, R = whenRange(o.when); const res = { ok: [], tight: [], day: [], near: [], unv: [], no: [], off: [] };
  for (const p of D.places) {
    if (!p.ll || p.kind === "station" || p.kind === "stay") continue;
    const e = evInfo(p); if (e && e.isEvent && e.st === "past") continue;
    if (o.area && AREA_OF(p) !== o.area) continue;
    if (o.i.length && !o.i.some(i => p.tags.includes(i) || p.ty === i)) continue;
    if (o.how === "transit" && p.car) continue;
    const a = avail(p, R); if (a === "off") { res.off.push([p, 0]); continue }
    if (!R && p.av && (p.av.kind === "event" || p.av.kind === "experience") && p.av.open && isOff(dayStatus(p, TODAY))) { res.off.push([p, 0]); continue }
    const d = km(startLL(from), p.ll), vis = VISIT(p.v), day = isDayTrip(p);
    if (o.how === "walk" && d > 2.5) continue;
    /* Ling 23 Dec 20:26: a time chip shows places of THAT length only (BAND); places with no visit length only in the unfiltered list */
    if (!av) { (day ? res.day : res.ok).push([p, d]); continue }
    if (BAND(p) !== String(av)) continue;
    (day ? res.day : res.ok).push([p, d, (p.nment || 0)]);
  }
  const vr = p => { const a = R ? avail(p, R) : ""; return (a === "unv" ? 25 : a === "chk" || a === "partchk" ? 18 : a === "part" ? 10 : a === "on" && availR(p, R).sub === "usual" ? 3 : 0) + prefScore(p) };
  const byT = (a, b) => ((timeFrom(a[0], from) || [999])[0] + vr(a[0])) - ((timeFrom(b[0], from) || [999])[0] + vr(b[0]));
  const byV = (a, b) => (b[2] || 0) - (a[2] || 0) + (prefScore(a[0]) - prefScore(b[0])) / 10 || byT(a, b);
  if (av) { res.ok.sort(byV); res.day.sort(byV) } else { res.ok.sort(byT); res.day.sort(byT) } res.near.sort((a, b) => a[1] * 10 + vr(a[0]) - b[1] * 10 - vr(b[0])); res.unv.sort((a, b) => a[1] + vr(a[0]) - b[1] - vr(b[0]));
  return res;
}
const exSummary = o => [RC.name, whenLabel(o.when), TL[o.time] || "Any length", HL[o.how] || "Any transport", o.area ? AREAS[o.area] : "", o.i.length ? o.i.length + (o.i.length === 1 ? " interest" : " interests") : ""].filter(Boolean).join(" · ");
function explore() {
  const q = qs(); const o = exOpts(q); const view = q.get("v") || "cards", go = q.get("go");
  window.__set = (k, v) => { const n = qs(); if (v) n.set(k, v); else n.delete(k); if (k === "from" && v) setTrip({ st: v }); location.hash = "#/explore?" + n.toString() };
  const INT = [["nature", "Nature"], ["food", "Food"], ["onsen", "Onsen"], ["snowplay", "Snow"], ["kids", "Kids"], ["views", "Views"], ["free", "Free"], ["unreal", "Unreal places"]];
  const chip = (k, v, lab, on) => `<button class="${on ? "on" : ""}" onclick="__set('${k}','${on ? "" : v}')">${lab}</button>`;
  if (go) {
    const res = exploreResults(o); const from = o.from || RC.hub; const av = +o.time || 0; const R = whenRange(o.when);
    let html = `<div class="narrow"><div class="sumbar"><span>${SV(IC.pin, 15)} ${esc(exSummary(o))}</span><button onclick="__set('go','')">Edit</button></div>
    <div class="seg">${["cards", "list", "map"].map(v => `<button class="${view === v ? "on" : ""}" onclick="${v === "map" ? `location.hash='#/map?ex='+encodeURIComponent(qs().toString())` : `__set('v','${v}')`}">${v === "cards" ? "Cards" : v === "list" ? "List" : "Map"}</button>`).join("")}</div></div>`;
    const plain = s => s.replace(/<[^>]+>/g, "").trim();
    const sec = (title, arr, note, mk) => arr.length ? `<div class="grp">${title} (${arr.length})</div>${note ? `<p class="note">${note}</p>` : ""}${view === "list" ? arr.map(x => lrow(x[0], plain(mk(x)), R)).join("") : `<div class="list">${withStrips(arr.filter(x => x[0].img).map(x => card(x[0], from, false, R)), "x-" + title)}</div>${arr.filter(x => !x[0].img).map(x => lrow(x[0], plain(mk(x)), R)).join("")}`}` : "";
    const vtx = x => x[0].area + " · " + x[0].v;
    const fit = !!av, BT = { "180": "A few hours", "360": "About half a day", "660": "A full day", "9999": "A night away" };
    html += sec(fit ? (BT[o.time] || "Places") : `In and around ${esc(RC.city)}`, res.ok, fit ? `${BANDL[o.time] || ""} Best known first. Travel time is on each place page.` : `How long you spend at each place is on the card. Travel time is on each place page.`, vtx);
    html += sec(o.time === "9999" ? `Trips with a night away` : `Day trips`, res.day, `Out of town: plan the journey as well. Train or bus times are on each place page.`, x => x[0].area + (o.time === "9999" ? " · " : " · Day trip · ") + x[0].v);
    if (fit) html += `<p class="note">Other lengths: ${Object.entries(BT).filter(([k]) => k !== o.time).map(([k, n]) => `<a href="javascript:__set('time','${k}')">${n}</a>`).join(" · ")}</p>`;
    if (res.off.length) html += `<details class="all"><summary>${R ? "Not on your dates" : "Later in the season"} (${res.off.length})</summary>${res.off.map(x => lrow(x[0], x[0].area + " · " + x[0].v, R)).join("")}</details>`;
    if (R) html += `<p class="note">Every place uses the same opening data: seasons, closed days and weekly closures from our guides. “Opening not verified” means our guide doesn't list its days yet.</p>`;
    if (!res.ok.length && !res.day.length) html += `<div class="empty">Nothing matches all of that. Try more time, another date, or remove an interest.</div>`;
    V().innerHTML = html; return;
  }
  const W = { flex: "Flexible", today: "Today", tomorrow: "Tomorrow", weekend: "This weekend" }; if (trip().d1) W.trip = "My trip dates";
  V().innerHTML = `<div class="pad narrow"><h1>Explore</h1><p class="loc">Answer what you like, skip the rest.${trip().st ? " Filled in from your trip." : ""}</p></div>
  <div class="q narrow"><h3>Which city are you starting from?</h3><div class="chips wrap">${Object.entries(START).map(([k, n]) => chip("from", k, n, o.from === k)).join("")}</div>
  <h3>When are you visiting?</h3><div class="chips wrap">${Object.entries(W).map(([v, n]) => chip("when", v, n, o.when === v)).join("")}<label class="dpick ${o.when.startsWith("d:") ? "on" : ""}">${SV(IC.cal, 14)} <input type="date" min="${iso(TODAY)}" value="${o.when.startsWith("d:") ? o.when.slice(2) : ""}" onchange="__set('when','d:'+this.value)"></label></div>
  <h3>How much time do you have in total?</h3><div class="chips wrap">${Object.entries(TL).map(([v, n]) => chip("time", v, n, o.time === v)).join("")}</div>
  <h3>How are you travelling?</h3><div class="chips wrap">${Object.entries(HL).map(([v, n]) => chip("how", v, n, o.how === v)).join("")}</div>
  <h3>Where do you want to go?</h3><div class="chips wrap">${Object.entries(AREAS).map(([k, n]) => chip("area", k, n, o.area === k)).join("")}<a href="#/dest">Other destinations</a></div>
  <h3>What interests you?</h3><div class="chips wrap">${INT.map(([k, n]) => { const on = o.i.includes(k); const nx = on ? o.i.filter(x => x !== k) : [...o.i, k]; return `<button class="${on ? "on" : ""}" onclick="__set('i','${nx.join(",")}')">${n}</button>` }).join("")}</div></div>
  <button class="go narrow" onclick="__set('go','1')">Show me places ${SV(IC.arrow, 16)}</button>`;
}

// ---------- SEARCH (intent first) ----------
const REG = [["Hokkaido", /\b(hokkaido|sapporo|otaru|hakodate|biei|furano|asahikawa|niseko|noboribetsu|jozankei|chitose|tomamu|sounkyo|abashiri|yoichi|shikotsu|teine|moiwa|susukino|odori)\b/], ["Tokyo", /\b(tokyo|shibuya|shinjuku|asakusa|ueno|ginza|akihabara|narita|haneda)\b/], ["Osaka", /\b(osaka|namba|umeda|dotonbori|shinsaibashi|kansai|usj)\b/], ["Kyoto", /\b(kyoto|arashiyama|gion|fushimi|uji|kiyomizu|kinkaku-?ji|ginkaku-?ji|nishiki|ohara|kurama|kibune|amanohashidate)\b/], ["Fukuoka", /\b(fukuoka|hakata|tenjin)\b/], ["Nara", /\bnara\b/], ["Hiroshima", /\b(hiroshima|miyajima)\b/], ["Nagoya", /\bnagoya\b/], ["Okinawa", /\b(okinawa|naha)\b/], ["Kobe", /\bkobe\b/]];
const AREA_WORDS = { gion: "Gion", arashiyama: "Arashiyama", uji: "Uji", fushimi: "Fushimi", ohara: "Ohara", kurama: "Kurama", higashiyama: "Higashiyama", namba: "Namba", dotonbori: "Namba", umeda: "Umeda", tennoji: "Tennoji", shinsekai: "Tennoji", tenma: "Tenma", minoh: "Minoh", shibuya: "Shibuya", shinjuku: "Shinjuku", asakusa: "Asakusa", ueno: "Ueno", harajuku: "Harajuku", kamakura: "Kamakura", hakone: "Hakone", nikko: "Nikko", sapporo: "Sapporo", otaru: "Otaru", yoichi: "Yoichi", biei: "Biei", furano: "Furano", asahikawa: "Asahikawa", sounkyo: "Sounkyo", noboribetsu: "Noboribetsu", jozankei: "Jozankei", hakodate: "Hakodate", niseko: "Niseko", tomamu: "Tomamu", abashiri: "Abashiri", shikotsu: "Lake Shikotsu", matsumae: "Matsumae", susukino: "Sapporo" };
const ORIGIN = { kyoto: "st-kyoto", "kyoto station": "st-kyoto", kawaramachi: "st-kawaramachi", gion: "st-kawaramachi", karasuma: "st-karasuma", tokyo: "st-tokyo", "tokyo station": "st-tokyo", osaka: "st-osaka", "osaka station": "st-osaka", namba: "st-namba", umeda: "st-osaka", "shin-osaka": "st-shinosaka", tennoji: "st-tennoji", shibuya: "st-shibuya", shinjuku: "st-shinjuku", ueno: "st-ueno", asakusa: "st-asakusa", ikebukuro: "st-ikebukuro", sapporo: "st-sapporo", otaru: "st-otaru", asahikawa: "st-asahikawa", hakodate: "st-hakodate", chitose: "st-chitose", airport: "st-chitose", yoichi: "st-yoichi", susukino: "st-susukino", biei: "st-biei", furano: "st-furano", noboribetsu: "st-noboribetsu" };
// verified one-direction route facts from our guides; reverse directions are NOT inferred
const LOC = { airport: "chitose", "new chitose": "chitose", "new chitose airport": "chitose", chitose: "chitose", "the airport": "chitose", sapporo: "sapporo", "sapporo station": "sapporo", otaru: "otaru", "otaru station": "otaru", hakodate: "hakodate", asahikawa: "asahikawa", furano: "furano", jozankei: "jozankei", noboribetsu: "noboribetsu", niseko: "niseko", yoichi: "yoichi", "hell valley": "noboribetsu" };
const LOCN = { chitose: "New Chitose Airport", sapporo: "Sapporo", otaru: "Otaru", hakodate: "Hakodate", asahikawa: "Asahikawa", furano: "Furano", jozankei: "Jozankei", noboribetsu: "Noboribetsu", niseko: "Niseko", yoichi: "Yoichi" };
const ROUTES = [
  { a: "chitose", b: "sapporo", facts: ["JR Rapid Airport to Sapporo, about 37 minutes, ¥1,230; car 4 is the reserved u-seat (+¥1,000)", "Airport bus: no reservations; pay when you get off", "Late arrivals: the airport onsen is open all night"], g: "new-chitose-airport-to-sapporo", sid: "h-get" },
  { a: "sapporo", b: "chitose", facts: ["Airport train from Sapporo Station: 33 minutes at the fastest, six an hour 9:00–16:00", "Suica accepted; reserved seats in car 4 only"], g: "sapporo-where-to-stay-first-trip", sid: "h-a", also: ["new-chitose-airport-before-your-flight-home", "sapporo-station-which-exit"] },
  { a: "sapporo", b: "otaru", facts: ["JR Rapid Airport about 41 minutes, a local about 46, both ¥800", "Sit on the right for Ishikari Bay", "Highway bus Kosoku Otaru from Sapporo Ekimae stop 1: ¥730, about an hour"], g: "otaru-from-sapporo-half-day-or-overnight", sid: "h-get" },
  { a: "otaru", b: "sapporo", facts: ["JR back to Sapporo, ¥800: 21:16 → 22:03 on our Saturday 6 Feb 2027 sample", "Last train 23:08 → 23:53 on that sample", "Coming back, sit on the left for the bay"], g: "otaru-snow-light-path-2027", sid: "h-numbers", also: ["otaru-from-sapporo-half-day-or-overnight"], place: "otaru-station" },
  { a: "hakodate", b: "sapporo", facts: ["Last Hokuto back: 18:43 from Hakodate, into Sapporo 22:41", "¥9,770 at the station, from ¥6,830 booked online (Eki-net)", "Every seat reserved: get your seat ticket before boarding", "Stay the night if you want the Mount Hakodate view: it's best about 30 min after sunset"], g: "sapporo-to-hakodate-hokuto", sid: "", place: "hakodate-station" },
  { a: "sapporo", b: "hakodate", facts: ["Limited express Hokuto: 3 hours 29 at best, ¥9,770, every seat reserved"], g: "sapporo-to-hakodate-hokuto", sid: "h-train" },
  { a: "sapporo", b: "asahikawa", facts: ["Lilac or Kamui limited express about 85 minutes, ¥5,440 with a reserved seat", "Kosoku Asahikawa highway bus about 2h05, ¥2,500"], g: "sapporo-extra-day-otaru-jozankei-asahikawa", sid: "h-asa" },
  { a: "sapporo", b: "jozankei", facts: ["Kappa Liner bus about 1 hour; reservations close at 17:00 the day before"], g: "sapporo-station-to-jozankei-onsen-bus", sid: "h-kappa" },
  { a: "sapporo", b: "noboribetsu", facts: ["JR Hokuto + Donan bus: 08:43 → about 10:39 in our sample", "Highway bus Onsen-go: online reservation only, ¥3,800 each way December–March"], g: "noboribetsu-onsen-from-sapporo-day-trip-or-night", sid: "h-train" },
  { a: "otaru", b: "yoichi", facts: ["JR Hakodate Main Line local, about 30 minutes", "Backup bus from Otaru Ekimae, about 40 minutes", "Few trains: look up your return first"], g: "yoichi-whisky-distillery-from-otaru", sid: "h-train", place: "yoichi-station" },
  { a: "chitose", b: "furano", facts: ["Bus Gori Liner direct, about 2h30, ¥5,000", "Train with two changes: about 3h30, ¥5,660"], g: "new-chitose-airport-to-furano-winter", sid: "h-bus" },
  { a: "chitose", b: "niseko", facts: ["Reserved ski bus to Hirafu, about 3½ hours, ¥6,000, 12 Dec–22 Mar", "The English booking form closes at noon the day before"], g: "niseko-first-ski-trip-from-new-chitose", sid: "h-bus" },
];
function parseRoute(l) {
  const keys = Object.keys(LOC).sort((a, b) => b.length - a.length).map(k => k.replace(/ /g, "\\s+")).join("|");
  const m = l.match(new RegExp("(?:from\\s+)?\\b(" + keys + ")\\b(?:\\s+station)?\\s+(?:to|→|->)\\s+(?:the\\s+)?\\b(" + keys + ")\\b"));
  if (m) return [LOC[m[1].replace(/\s+/g, " ")], LOC[m[2].replace(/\s+/g, " ")]];
  return null;
}
function parseQ(q) {
  const l = " " + q.toLowerCase().replace(/[’']/g, "'").replace(/\s+/g, " ") + " "; const c = { region: null, area: null, from: null, it: new Set(), cond: [], place: null, near: null, route: parseRoute(l) };
  for (const [r, re] of REG) if (re.test(l)) { c.region = r; break }
  if (c.route) { c.it.add("transport"); c.region = c.region || "Hokkaido"; return c }
  const aw = Object.keys(AREA_WORDS).filter(w => new RegExp("\\b" + w + "\\b").test(l));
  let best = null; for (const p of D.places) { if (pastEv(p)) continue; for (const a of [p.n, ...(p.al || [])]) { const x = a.toLowerCase().replace(/ \(.*\)/, ""); if ((x.length > 3 ? l.includes(x) : (/^[A-Z0-9]{3}$/.test(a) && l.includes(" " + x + " "))) && (!best || x.length > best[1])) best = [p, x.length] } }
  const nm = l.match(/\b(?:near|around|nearby|close to|walking distance (?:of|from)|walk from)\s+(?:the\s+)?([a-z' -]+?)(?:\s+station)?\s*$/) || l.match(/\b(?:near|around|close to)\s+(?:the\s+)?([a-z' -]+?)(?:\s+station)?\s+(?:with|for|without|in)\b/);
  if (nm) { const w = nm[1].trim(); const st = ORIGIN[w]; if (st) c.near = { ll: startLL(st), name: stName(st), st } ; else { const p = D.places.find(p => p.ll && [p.n, ...(p.al || [])].some(a => a.toLowerCase() === w || a.toLowerCase().startsWith(w + " ") || w.startsWith(a.toLowerCase()))); if (p) c.near = { ll: p.ll, name: p.n, pid: p.id } } }
  if (c.near && best && c.near.pid === best[0].id) best = null;
  if (c.near && best && best[0].kind === "station") best = null;
  if (best && best[0].kind === "station" && /\b(days?|nights?|itinerary|things to do|what to do)\b/.test(l)) best = null;   /* audit 24 Dec: "one day in kyoto" is a plan question, not Kyoto Station */
  c.place = best && best[0];
  const GENERIC = /^(food|market|markets|onsen|kids|snow|park|parks|museum|night|view|views|trip|days|hotel|hotels|winter|summer|things|places|activities|free|lights|festival|without|breakfast|lunch|dinner|near|station|temple|temples|shrine|shrines|castle|castles|garden|gardens|tower|towers|museums|aquarium|observation|observatory|deck|tickets|ticket|bell|shopping|shop|shops)$/;   /* audit 24 Dec: "temple" lists the temples, it does not open the first place with that word */
  if (!c.place && !c.near) { const planQ = /\b(days?|nights?|itinerary|things to do|what to do)\b/.test(l); const toks = l.trim().split(/\s+/).filter(t => t.length > 3 && !AREA_WORDS[t] && !GENERIC.test(t) && !(planQ && REGIONS[t])); if (toks.length && toks.length <= 2) for (const p of D.places) { const n = p.n.toLowerCase(); if (toks.every(t => n.includes(t))) { c.place = p; break } } }
  if (/\b(airport|how to get|get to|getting (to|from|around)|train|bus|jr|subway|transfer|ferry|shinkansen|limousine|taxi|ic card|suica|luggage)\b/.test(l)) c.it.add("transport");
  if (/(where to stay|stay in|staying in|hotel|hotels|ryokan|accommodation|where should i stay|area to stay)/.test(l)) c.it.add("stay");
  if ((/\b\d+\s*(?:-|to|or)?\s*\d*\s*(day|days|night|nights)\b/.test(l) && !/day trip/.test(l)) || /itinerary|how many days|route|\b(one|two|three|four|five) (days?|nights?) in\b/.test(l)) c.it.add("itinerary");
  if (/(worth it|worth\b|\bvs\b|versus|which (one|pass|ticket)|\bpass\b|or not)/.test(l)) c.it.add("compare");
  if (/(day trip|day-trip|half day|one day|1 day)/.test(l)) c.it.add("daytrip");
  if (c.near || /\b(near|around|nearby|close to|things to do)\b/.test(l)) c.it.add("nearby");
  const fromM = l.match(/\bfrom (sapporo|otaru|asahikawa|hakodate|chitose|the airport|airport|osaka|umeda|namba|shin-osaka|tennoji|tokyo|shinjuku|shibuya|ueno|asakusa|ikebukuro|kyoto station|kyoto|kawaramachi|gion|karasuma)\b/) || l.match(/\b(sapporo|otaru|asahikawa|hakodate) (?=day trip|half day)/);
  if (/\b(free day|one day in|day in) (tokyo|osaka|sapporo|kyoto)\b/.test(l)) c.it.delete("daytrip");
  if (fromM && !c.it.has("transport")) c.from = ORIGIN[fromM[1].replace("the ", "")] || (REGIONS[fromM[1]] ? REGIONS[fromM[1]].hub : null);
  if (c.it.has("daytrip") && !c.from && !c.near && !aw.length) c.from = ORG();
  if (!c.from && !c.near && c.it.has("daytrip") && (c.region || RC.name) === RC.name && trip().st && !aw.length) c.from = trip().st;
  if (aw.length && !c.from && !c.near) c.area = AREA_WORDS[aw[0]];
  if (/(without (a )?car|no car|car[- ]free|by train|public transport)/.test(l)) c.cond.push(["nocar", "No car"]);
  if (/(kid|child|family|families)/.test(l)) c.cond.push(["kids", "With kids"]);
  if (/(onsen|hot spring)/.test(l)) c.cond.push(["onsen", "Onsen"]);
  if (/(snow|sled|tubing)/.test(l)) c.cond.push(["snowplay", "Snow"]);
  if (/\b(rain|rainy|raining|indoor|indoors|wet)\b/.test(l)) c.cond.push(["rainy", "Rainy day"]);
  if (/(food|eat|market|seafood|breakfast|ramen|lamb|sushi|dinner|lunch|sweets|cafe|coffee)/.test(l)) { c.cond.push(["food", "Food"]); c.it.add("food") }
  if (/\bbreakfast\b/.test(l)) c.breakfast = true;
  if (/\bfree\b/.test(l) && !/(tax|duty)[- ]?free|shopping|shop\b/.test(l)) c.cond.push(["free", "Free"]);   /* audit 24 Dec: "tax free shopping" is not the Free filter */
  /* audit 20 Dec (3): hard requirements are never met by loose matches */
  if (/\bprivate\b/.test(l)) c.cond.push(["private", "Private"]);
  if (/tattoo/.test(l)) c.cond.push(["tattoo", "Tattoo-friendly"]);
  if (/\b(at night|after dark|night ?views?|nightlife)\b/.test(l)) c.cond.push(["night", "At night"]);
  if (c.cond.some(x => ["kids", "onsen", "snowplay", "free"].includes(x[0]))) c.it.add("activity");
  if (c.place && !c.it.has("transport") && !c.it.has("stay")) c.it.add("place");
  return c;
}
const GK_FOR = { transport: "transport", stay: "stay", daytrip: "daytrip", food: "food", itinerary: "plan", activity: "todo", nearby: "todo" };
function routeAnswer(rt) {
  const [a, b] = rt; const exact = ROUTES.find(r => r.a === a && r.b === b), rev = ROUTES.find(r => r.a === b && r.b === a);
  let h = "";
  if (exact) {
    const g = D.guides[exact.g] || {};
    h += `<a class="answer route" href="${gurl(exact.g, exact.sid)}" target="_blank" rel="noopener">${g.img ? `<img src="${esc(g.img)}" alt="">` : ""}<div><span class="kick">${esc(LOCN[a])} → ${esc(LOCN[b])} · checked in our guide</span><h3>${esc(LOCN[a])} to ${esc(LOCN[b])}</h3><ul>${exact.facts.map(f => `<li>${esc(f)}</li>`).join("")}</ul><em>From: ${esc(shortT(exact.g))} ${SV(IC.arrow, 15)}</em></div></a>`;
    if (exact.place && PL[exact.place]) h += `<div class="grp">Where you start</div>${lrow(PL[exact.place], PL[exact.place].why)}`;
    const more = (exact.also || []).filter(s => D.guides[s]); if (more.length) h += `<div class="grp">More on this route</div><div class="glist">${more.map(s => glink(s)).join("")}</div>`;
    if (rev) h += `<div class="grp">Going the other way</div><div class="glist">${glink(rev.g, rev.sid, "Getting there")}</div>`;
  } else if (rev) {
    h += `<div class="notice">${SV(IC.warn, 16)} <span>We've checked <b>${esc(LOCN[b])} → ${esc(LOCN[a])}</b>, not ${esc(LOCN[a])} → ${esc(LOCN[b])}. It's usually the same line in reverse, but times and fares for your direction aren't in our guide yet, so check the timetable.</span></div><div class="glist">${glink(rev.g, rev.sid, "Getting there")}</div>`;
  }
  return h;
}
// ---------- FOOD FINDER: only verified matches for specific requirements ----------
const CZW = [["soup curry", /soup ?curry/], ["ramen", /\bramen|noodle/], ["seafood", /seafood|kaisen|fish\b|crab/], ["sushi", /sushi/], ["jingisukan", /jingisukan|genghis|\blamb\b|mutton/], ["gyoza", /gyoza|dumpling/], ["soba", /\bsoba\b/], ["coffee", /coffee|\bcafe|kissaten/], ["bakery", /bakery|bread|pastr/], ["dessert", /dessert|sweets|ice cream|soft serve|parfait/], ["zangi", /zangi|fried chicken|karaage/], ["izakaya", /izakaya|\bbar\b|drinks/], ["uni", /\buni\b|sea urchin/], ["squid", /squid|ika\b/], ["yakitori", /yakitori|skewer/], ["seafood bowl", /seafood bowl|kaisendon|donburi/], ["udon", /udon/], ["okonomiyaki", /okonomiyaki|negiyaki|monja/], ["takoyaki", /takoyaki/], ["kushikatsu", /kushikatsu|kushi-katsu/], ["curry", /\bcurry/], ["tonkatsu", /tonkatsu|katsu\b|cutlet/], ["beef", /\bbeef|wagyu|yakiniku|sukiyaki|gyukatsu|steak/], ["tempura", /tempura|tendon/], ["onigiri", /onigiri|rice ball/], ["eel", /\beel\b|unagi/]];
const FLOC = [["sapporo station", /sapporo (station|eki)|near the station|station area/, p => (p.food && p.food.nbh.startsWith("Sapporo Station")) || (p.ll && km(p.ll, startLL("st-sapporo")) <= 0.8)],
  ["Odori", /odori/, p => (p.food && p.food.nbh === "Odori") || (p.ll && PL["odori-park"] && km(p.ll, PL["odori-park"].ll) <= 0.7)],
  ["Susukino", /susukino/, p => (p.food && p.food.nbh === "Susukino") || (p.ll && PL["susukino"] && km(p.ll, PL["susukino"].ll) <= 0.7)],
  ["Kotoni", /kotoni/, p => p.food && p.food.nbh === "Kotoni"], ["the Curb Market", /curb market|jogai/, p => p.food && p.food.nbh === "Curb Market"],
  ["Hakodate Station", /hakodate (station|morning market|asaichi)/, p => p.area === "Hakodate" && p.ll && PL["hakodate-station"] && PL["hakodate-station"].ll && km(p.ll, PL["hakodate-station"].ll) <= 0.8],
  ["Hakodate", /hakodate/, p => p.area === "Hakodate"], ["Otaru", /otaru/, p => p.area === "Otaru"], ["Sapporo", /sapporo/, p => p.area === "Sapporo"],
  ["Namba", /namba|dotonbori|minami|shinsaibashi/, p => p.area === "Namba"], ["Umeda", /umeda|osaka station|kita-shinchi/, p => p.area === "Umeda"], ["Shin-Osaka", /shin-?osaka/, p => p.area === "Shin-Osaka"], ["Shinsekai and Tennoji", /shinsekai|tennoji/, p => p.area === "Tennoji"], ["Tenma", /tenma|temma|tenjinbashi/, p => p.area === "Tenma"],
  ["Shibuya", /shibuya/, p => p.area === "Shibuya"], ["Shinjuku", /shinjuku/, p => p.area === "Shinjuku"], ["Tokyo Station", /tokyo station|marunouchi|yaesu/, p => p.area === "Tokyo Station"], ["Ueno", /ueno|ameyoko/, p => p.area === "Ueno"], ["Asakusa", /asakusa/, p => p.area === "Asakusa"],
  ["Gion", /\bgion\b|hanamikoji/, p => p.area === "Gion"], ["Arashiyama", /arashiyama|sagano/, p => p.area === "Arashiyama"], ["Higashiyama", /higashiyama/, p => p.area === "Higashiyama"], ["Uji", /\buji\b/, p => p.area === "Uji"]];
function foodQ(q) {
  const l = " " + q.toLowerCase().replace(/[’']/g, "'") + " ";
  const meal = /breakfast|morning/.test(l) ? "b" : /\blunch/.test(l) ? "l" : /late[- ]?night|after (10|22|midnight)|midnight|open late|1 ?am/.test(l) ? "n" : /dinner|tonight|evening/.test(l) ? "d" : null;
  const cz = CZW.filter(([k, re]) => re.test(l)).map(x => x[0]);
  const fam = /famil|kids|child/.test(l); const diet = /vegan/.test(l) ? "vegan" : /vegetarian/.test(l) ? "vegetarian" : /halal|no pork|pork[- ]free|muslim/.test(l) ? "pork-free" : null;
  let date = null, dlab = "";
  if (/new year'?s? eve|31 dec|dec(ember)? 31/.test(l)) { date = day0("2026-12-31"); dlab = "31 December" } else if (/new year|1 jan|jan(uary)? 1\b|1st jan/.test(l)) { date = day0("2027-01-01"); dlab = "New Year's Day (1 January)" } else if (/\btoday|tonight|right now|open now\b/.test(l)) { date = TODAY; dlab = "today" }
  const foodish = meal || cz.length || diet || /\b(food|eat|eating|restaurant|restaurants|where to eat|meal)\b/.test(l);
  if (!foodish) return null;
  const loc = FLOC.find(([n, re]) => re.test(l)) || null;
  if (!loc && !date && !fam && !meal) return null;
  if (!loc && !date && !fam && !cz.length && !/sapporo|hakodate/.test(l)) return null;
  return { meal, cz, fam, date, dlab, loc, diet };
}
const MEALW = { b: "breakfast", l: "lunch", d: "dinner", n: "late night (after 22:00)" };
function fdMeal(p, m) { if (p.food) return p.food.meals.includes(m); if (m === "b") return p.tags.includes("breakfast") || /^\D*([5-8]):\d\d/.test((p.av && p.av.hours) || "") ? true : null; return null }
function fdCz(p, k) { if (p.food) return p.food.cz.includes(k); const t = (p.n + " " + p.why + " " + p.tags.join(" ")).toLowerCase(); return t.includes(k) ? true : null }
function foodAnswer(f, R) {
  const all = D.places.concat(D.rest || []).filter(p => p.ty === "food" && p.kind !== "stay" && p.kind !== "event");
  const crit = [];
  if (f.loc) crit.push(["near " + f.loc[0], p => f.loc[2](p) ? true : false]);
  if (f.meal) crit.push([MEALW[f.meal], p => fdMeal(p, f.meal)]);
  f.cz.forEach(k => crit.push([k, p => fdCz(p, k)]));
  if (f.diet) crit.push([f.diet === "pork-free" ? "pork-free option (no halal certification listed)" : f.diet + " option", p => p.tags.includes((f.diet === "vegetarian" ? "vegan" : f.diet) + " option") ? true : null]);
  if (f.fam) crit.push(["family-friendly (stated in our guide)", p => p.food ? !!p.food.fam : (p.tags.includes("kids") ? true : null)]);
  const full = all.filter(p => crit.every(c => c[1](p) === true));
  const sub = p => [p.food ? p.food.cuisine : TYNAME[p.ty], p.food ? p.food.nbh : p.area, p.av && p.av.hours ? p.av.hours : "hours not in our guide", p.av && p.av.price ? p.av.price : "", p.food && p.food.pay ? p.food.pay : "", f.fam && p.food && p.food.fam ? "👪 " + p.food.fam : ""].filter(Boolean).join(" · ");
  const D1 = f.date ? [f.date, f.date] : R;
  let h = `<div class="answer food"><div><span class="kick">Food finder · only places that verifiably match</span><h3>${esc(crit.map(c => c[0]).join(" · ") || "Food")}${f.date ? " · open " + esc(f.dlab) : ""}</h3><p class="note">Facts from our checked food guides. We never fill in a missing detail: a place only counts when every requirement is stated.</p></div></div>`;
  if (f.date) {
    const st = p => dayStatus(p, f.date);
    const ok = full.filter(p => st(p) === "open"), chk = full.filter(p => ["usual", "check", "unknown"].includes(st(p))), cl = full.filter(p => isOff(st(p)));
    h += ok.length ? `<div class="grp">No published closure on ${esc(f.dlab)} (${ok.length})</div><p class="note p0">Usual hours shown. Holiday hours can differ, so check with the place.</p>${ok.map(p => lrow(p, sub(p), [f.date, f.date])).join("")}` : `<div class="notice">${SV(IC.warn, 16)} <span>Every match publishes a closure on ${esc(f.dlab)}.</span></div>`;
    if (chk.length) h += `<details class="all" open><summary>Not confirmed for ${esc(f.dlab)}: check before going (${chk.length})</summary>${chk.map(p => lrow(p, sub(p), [f.date, f.date])).join("")}</details>`;
    if (cl.length) h += `<details class="all"><summary>Closed on ${esc(f.dlab)} (${cl.length})</summary>${cl.map(p => lrow(p, sub(p), [f.date, f.date])).join("")}</details>`;
  } else if (full.length) {
    const ord = full.sort((a, b) => (D1 ? ({ on: 0, free: 0, chk: 2, unv: 3, part: 4, partchk: 5, off: 9 }[avail(a, D1)] || 0) - ({ on: 0, free: 0, chk: 2, unv: 3, part: 4, partchk: 5, off: 9 }[avail(b, D1)] || 0) : 0) || (+!a.food - +!b.food));
    h += `<div class="grp">${full.length} verified match${full.length > 1 ? "es" : ""}</div>${ord.slice(0, 12).map(p => lrow(p, sub(p), D1)).join("")}${ord.length > 12 ? `<details class="all"><summary>${ord.length - 12} more</summary>${ord.slice(12).map(p => lrow(p, sub(p), D1)).join("")}</details>` : ""}`;
  } else {
    h += `<div class="notice">${SV(IC.warn, 16)} <span>No place in our guides verifiably matches all of: <b>${esc(crit.map(c => c[0]).join(", "))}</b>.</span></div>`;
    // nearest: drop one requirement at a time, say which
    for (let i = crit.length - 1; i >= 0 && crit.length > 1; i--) { const rest = crit.filter((_, j) => j !== i); const m = all.filter(p => rest.every(c => c[1](p) === true)); if (m.length) { h += `<div class="grp">Not a full match: ${esc(rest.map(c => c[0]).join(" · "))}, but not verified for ${esc(crit[i][0])} (${m.length})</div>${m.slice(0, 8).map(p => lrow(p, sub(p), D1)).join("")}`; break } }
  }
  const unk = all.filter(p => !full.includes(p) && crit.some(c => c[1](p) === null) && crit.every(c => c[1](p) !== false));
  if (unk.length && !f.date) h += `<p class="note">${unk.length} other place${unk.length > 1 ? "s" : ""} in our guides might fit but our guide doesn't state ${esc(crit.filter(c => unk.some(p => c[1](p) === null)).map(c => c[0]).join(" / "))}, so they're left out.</p>`;
  return h;
}
function hardTxt(p, re) { return re.test([p.n, p.why, p.intro || "", (p.hl || []).join(" "), p.av ? (p.av.rnote || "") + " " + (p.av.note || "") : ""].join(" ")) }
function search() {
  const q = decodeURIComponent((location.hash.split("q=")[1] || "").split("&")[0]).trim(); { const qb = q.toLowerCase().replace(/^discover\s+/, "").replace(/[^a-z ]/g, "").trim(); if (REGIONS[qb] && !REGIONS[qb].hidden) { location.hash = "#/r/" + qb; return } }  /* audit 20 Dec: a bare region name opens the region, not a station */ let c = parseQ(q); if (c.region && REGIONS[c.region.toLowerCase()] && c.region.toLowerCase() !== RGN) { setRegion(c.region.toLowerCase()); c = parseQ(q) } const qsr = qs();
  const STOP = ["the", "to", "in", "a", "an", "of", "and", "for", "from", "with", "what", "where", "how", "can", "do", "is", "my", "without", "no", "car", "day", "days", "trip", "near", "best", "things", "worth", "it", "get", "stay", "go", "station"];
  const toks = q.toLowerCase().split(/[^\w']+/).filter(t => t.length > 1 && !STOP.includes(t));
  const sc = (txt, title) => { txt = txt.toLowerCase(); title = (title || "").toLowerCase(); let s = 0; /* audit 25 Dec: a word matches from its start ("tea" no longer finds "steam train") */ const has = (x, t) => new RegExp("(^|[^a-z0-9])" + t.replace(/[^\w']/g, "")).test(x); for (const t of toks) { if (has(title, t)) s += 5; else if (has(txt, t)) s += 2; else s -= 3 } return s };
  const R = tripR();
  /* audit 24 Dec: topic words find the places of that kind ("observation deck" = every view deck, "temple" = every temple), not only names that hold the exact word */
  const TOPIC = [[/\b(observation|observatory|observatories|decks?|skyline|viewpoints?|lookouts?|city views?)\b/, p => p.ty === "views"], [/\b(temples?|shrines?)\b/, p => p.tags.includes("temple") || p.tags.includes("shrine")], [/\bmuseums?\b/, p => p.tags.includes("museum")], [/\bgardens?\b/, p => p.tags.includes("garden")], /* Ling 25 Dec 14:20: "tickets / book / tours" list the places that have a booking box; "pass" the places with a pass */ [/\b(tickets?|book|booking|bookable|tours?)\b/, p => { const h = p.kind !== "stay" && bookFor([p.bk, p.g].filter(Boolean)); return !!h && /\/go\/klook\//.test(JSON.stringify(h[1].opts)) }], [/\b(pass|passes)\b/, p => { const h = p.kind !== "stay" && bookFor([p.bk, p.g].filter(Boolean)); return !!h && /subway ticket|amazing pass|freepass|area pass|rail pass/i.test(h[1].t) }]];
  const topicF = TOPIC.filter(x => x[0].test(" " + q.toLowerCase() + " ")).map(x => x[1]); const isTopic = p => topicF.some(f => f(p));
  let html = `<div class="narrow"><form class="search-in" onsubmit="location.hash='#/search?q='+encodeURIComponent(this.q.value);return false">${SV(IC.search, 18)}<input name="q" value="${esc(q)}" placeholder="Try: ${esc(RC.tryQ[0])}" ${q ? "" : "autofocus"}><button class="addb">Search</button></form>`;
  if (!q) { /* audit 28 Dec (W23): search covers every city, so the ideas do too: this city's first, then one from each other city */ const oth = Object.keys(REGIONS).filter(r => r !== RGN && (REGIONS[r].tryQ || []).length).map(r => REGIONS[r].tryQ[0]); const tq = L => L.map(x => `<a href="#/search?q=${encodeURIComponent(x)}">${x}</a>`).join(""); html += `<div class="grp">Try in ${esc(RC.name)}</div><div class="intent">${tq(RC.tryQ)}</div>` + (oth.length ? `<div class="grp">Or another city</div><div class="intent">${tq(oth)}</div>` : "") + `</div>`; V().innerHTML = html; return }
  const condTags = c.cond.map(x => x[0]); const it = c.it;
  const chips = [];
  if (c.route) chips.push(SV(IC.arrow, 13) + " " + LOCN[c.route[0]] + " → " + LOCN[c.route[1]]);
  else if (c.near) chips.push(SV(IC.pin, 13) + " Near " + c.near.name); else if (c.from) chips.push(SV(IC.pin, 13) + " From " + cityName(c.from)); else if (c.area) chips.push(SV(IC.pin, 13) + " " + c.area); else if (c.region) chips.push(SV(IC.pin, 13) + " " + c.region);
  const IT = { transport: "Getting there", stay: "Where to stay", itinerary: "Trip length", compare: "Is it worth it", daytrip: "Day trip", place: "Place" };
  [...it].filter(x => IT[x] && !(c.route && x === "transport")).forEach(x => chips.push(IT[x])); c.cond.forEach(x => chips.push(x[1]));
  if (trip().with === "family" && !condTags.includes("kids")) chips.push("Family-first (your trip)");
  if (chips.length) html += `<div class="chips">${chips.map(x => `<span class="cchip">${x}</span>`).join("")}</div>`;
  if (/shop|tax[- ]?free|duty[- ]?free|souvenir|what to buy|cheaper/i.test(q)) html += `<div style="margin:12px 16px 4px">${shopBanner({ id: "search" }, "search")}</div>`;   /* audit 24 Dec: a shopping search gets the free shopping guide first */
  html += `</div>`;
  // ---- guides
  const regRe = c.region ? REG.find(r => r[0] === c.region)[1] : null;
  const inReg = (s, g) => !c.region || g.city === c.region || regRe.test(s.replace(/-/g, " "));
  const want = new Set([...it].map(x => GK_FOR[x]).filter(Boolean)); if (it.has("compare")) want.add("transport");
  const gscore = (s, g) => { let v = sc([g.t, g.c, g.city, g.cat, s.replace(/-/g, " ")].join(" "), g.t + " " + s.replace(/-/g, " ")); if (want.has(g.k)) v += 8; if (it.has("itinerary") && /days|day-plan|one-day/.test(s)) v += 8; if (it.has("compare") && /worth|which|pays|or-|vs/.test(s)) v += 7; if (c.from) { const w = c.from.replace("st-", ""); if (s.includes("from-" + w)) v += 8; else if (s.includes(w)) v += 2 } if (condTags.includes("nocar") && /without-a-car|train|bus/.test(s)) v += 3; if (condTags.includes("kids") && /kids|family|families/.test(s)) v += 4; if (c.area && s.includes(c.area.toLowerCase().split(" ").pop())) v += 2; if (it.has("transport") && /airport/.test(q.toLowerCase()) && /airport/.test(s)) v += 6; if (it.has("stay") && (/where-to-stay/.test(s) || /^where to stay/i.test(g.t || ""))) v += 7; if (it.has("daytrip") && /day-trip|one-day|half-day|extra-day/.test(s)) v += 5; if (it.has("daytrip") && c.region && s.includes("from-" + c.region.toLowerCase())) v += 4; if (!c.region && v > 0 && g.city === RC.name) v += 6; /* audit 24 Dec: the chosen region's guides first */ return v };
  const noX = (s, g) => !/christmas/i.test((g.t || "") + " " + s); /* audit 30 Dec: Christmas guides are over, keep them out of search (Ling 27 Dec: no Christmas in Discover) */
  const gall = Object.entries(D.guides).filter(([s, g]) => inReg(s, g) && noX(s, g)).map(([s, g]) => [s, g, gscore(s, g)]).filter(x => x[2] > 0).sort((a, b) => b[2] - a[2]);
  const top = gall.length ? gall[0][2] : 0; const gIn = gall.filter(x => x[2] >= Math.min(top - 9, 6) || x[2] >= 10);
  const gOut = c.region ? Object.entries(D.guides).filter(([s, g]) => !inReg(s, g) && noX(s, g)).map(([s, g]) => [s, g, gscore(s, g)]).filter(x => x[2] >= 8).sort((a, b) => b[2] - a[2]) : [];
  const gBlock = (skip = 0, title) => gIn.length > skip ? `<div class="grp">${title || "Guides" + (c.region ? " for " + c.region : "")} (${gIn.length - skip})</div><div class="glist">${gIn.slice(skip, skip + 6).map(([s]) => glink(s)).join("")}</div>${gIn.length > skip + 6 ? `<details class="all"><summary>Show ${gIn.length - skip - 6} more guides</summary><div class="glist">${gIn.slice(skip + 6, skip + 40).map(([s]) => glink(s)).join("")}</div></details>` : ""}` : "";
  // ---- places
  const candBase = () => { let cand = D.places.filter(p => (!evInfo(p) || evInfo(p).st !== "past" || !p.av || p.av.kind !== "event")); for (const t of condTags) cand = cand.filter(p => t === "nocar" ? !p.car : t === "food" ? (p.ty === "food" || p.tags.includes("food")) : t === "rainy" ? (p.tags.includes("rainy") || p.tags.includes("indoor")) : t === "private" ? hardTxt(p, /\bprivate\b/i) : t === "tattoo" ? hardTxt(p, /tattoos? (are )?(ok|allowed|welcome|friendly)|tattoo[- ]friendly/i) : (p.tags.includes(t) || p.ty === t)); if (c.breakfast) cand = cand.filter(p => p.tags.includes("breakfast") || /\b([5-7]:\d\d|from about 7:00)/.test((p.av && p.av.hours || "") + " " + p.why)); return cand.filter(p => !["station"].includes(p.kind) && (it.has("stay") || p.kind !== "stay")) };
  const sub = (p, from) => { if (from) return p.area + (isDayTrip(p) ? " · Day trip" : "") + " · " + p.v; return p.area + " · " + (TYNAME[p.ty] || "") + " · " + p.v };
  const avOrder = p => (R ? { on: 0, part: 8, unv: 15, off: 60 }[avail(p, R)] || 0 : 0);
  let body = ""; const fq = c.route ? null : foodQ(q);
  /* audit 20 Dec: months and seasons. "Hokkaido in July" puts our guide for that time first (never invents seasonal facts) */
  if (!fq && !c.route) {
    const MON = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"], ql = " " + q.toLowerCase() + " ";
    const mi = MON.findIndex((m, i) => new RegExp("\\b(" + m + (i === 4 ? "" : "|" + m.slice(0, 3) + (i === 8 ? "|sept" : "")) + ")\\b").test(ql));
    const SEAS = { winter: [11, 0, 1], spring: [2, 3, 4], summer: [5, 6, 7], autumn: [8, 9, 10], fall: [8, 9, 10] };
    const qlS = ql.replace(/hot[- ]springs?/g, " "); let season = Object.keys(SEAS).find(s => new RegExp("\\b" + s + "\\b").test(qlS));   /* audit 24 Dec: "hot spring day trip" answered with a cherry-blossom guide */ if (!season && mi >= 0) season = Object.keys(SEAS).find(s => SEAS[s].includes(mi));
    if (season === "fall") season = "autumn";
    if (mi >= 0 || season) {
      const words = [mi >= 0 ? MON[mi] : null, season, season === "autumn" ? "fall" : null, season === "spring" && (mi < 0 || mi === 3) ? "cherry blossom" : null].filter(Boolean);
      const hit = Object.entries(D.guides).filter(([s, g]) => inReg(s, g)).map(([s, g]) => { const sl = " " + s.replace(/-/g, " ") + " ", ti = g.t.toLowerCase(); let v = 0; for (const w of words) { if (sl.includes(" " + w)) v += (w === MON[mi] ? 6 : 3); else if (ti.includes(w)) v += 1 } if (mi >= 0 && !sl.includes(MON[mi]) && MON.some((m, i) => i !== mi && sl.includes(" " + m))) v -= 3; return [s, v] }).filter(x => x[1] > 0).sort((a, b) => b[1] - a[1]);
      if (hit.length) body += `<div class="grp">For ${esc((mi >= 0 ? MON[mi] : season).replace(/^./, x => x.toUpperCase()))}</div>` + answerCard(hit[0][0]);
    }
  }
  if (q && q !== _lastQ) { _lastQ = q; const _k = fq ? "food" : c.route ? "route" : "general"; setTimeout(() => { const n = $$("#view .pc, #view .lrow").length, g = $$("#view .glist a").length; ev("discover_search", { search_term: q.slice(0, 80), kind: _k, results: n, guide_results: g, no_results: n + g ? 0 : 1 }) }, 400) }
  if (fq) {
    body += foodAnswer(fq, R);
    if (gIn.length) body += gBlock(0, "Food guides");
  } else if (c.route) {
    body += routeAnswer(c.route) || (gIn.length ? answerCard(gIn[0][0]) : "");
    if (gIn.length) body += gBlock(0, "Other transport guides");
  } else if (c.near) {
    // nearby: honest radius, never filled with distant places
    const def = (condTags.includes("food") || c.breakfast) ? 1 : 2; const r = +(qsr.get("r") || def);
    const cand = candBase().filter(p => p.ll && (!c.place || p !== c.place) && (condTags.includes("food") || c.breakfast || !['food', 'stay'].includes(p.ty))).map(p => [p, km(c.near.ll, p.ll)]).sort((a, b) => (a[1] + prefScore(a[0]) / 60 + avOrder(a[0]) / 20) - (b[1] + prefScore(b[0]) / 60 + avOrder(b[0]) / 20));
    const inR = cand.filter(x => x[1] <= r), further = cand.filter(x => x[1] > r && x[1] <= Math.max(r * 4, 8));
    const base = "#/search?q=" + encodeURIComponent(q);
    body += `<div class="radius"><span>${SV(IC.pin, 14)} Within <b>${r < 1 ? r * 1000 + " m" : r + " km"}</b> of ${esc(c.near.name)} · straight line</span><div class="chips">${[0.5, 1, 2, 5, 10].map(x => `<a class="${x === r ? "on" : ""}" href="${base}&r=${x}">${x < 1 ? "500 m" : x + " km"}</a>`).join("")}</div></div>`;
    body += inR.length ? `<div class="grp">${inR.length === 1 ? "The one place within " + (r < 1 ? r * 1000 + " m" : r + " km") : inR.length + " places within " + (r < 1 ? r * 1000 + " m" : r + " km")}</div>${inR.map(([p, d]) => lrow(p, fmtKm(d) + " away · " + p.v + (p.av && p.av.hours ? " · " + p.av.hours.split(" (")[0] : ""), R)).join("")}` : `<div class="empty">Nothing from our guides within ${r < 1 ? r * 1000 + " m" : r + " km"} yet.</div>`;
    if (further.length) body += `<details class="all"><summary>Further away (${further.length}), not walking distance</summary>${further.map(([p, d]) => lrow(p, fmtKm(d) + " away · " + p.v, R)).join("")}</details>`;
    body += `<div class="btns pad0"><a href="#/map?p=${c.near.pid || ""}${c.near.st ? "&from=" + c.near.st : ""}">${SV(IC.map, 15)} See it on the map</a></div>`;
    if (gIn.length) body += gBlock(0, "Guides that help here");
  } else if (c.place && !(it.has("transport") || it.has("stay") || it.has("itinerary") || it.has("compare")) && !condTags.length && !it.has("daytrip")) {
    const p = c.place; const near = D.places.filter(x => x !== p && x.ll && p.ll && x.kind !== "station" && km(x.ll, p.ll) <= 2).sort((a, b) => km(a.ll, p.ll) - km(b.ll, p.ll));
    body += `<div class="grp">Best match</div><div class="list one">${card(p, null, false, R)}</div><div class="grp">In our guides</div><div class="glist">${p.mentions.slice(0, 4).map(m => glink(...m)).join("")}</div>${near.length ? `<div class="grp">Within 2 km of ${esc(p.n)}</div>${near.slice(0, 8).map(x => lrow(x, fmtKm(km(x.ll, p.ll)) + " away · " + x.v, R)).join("")}` : ""}`;
  } else if (it.has("transport") || it.has("stay") || it.has("itinerary") || it.has("compare")) {
    if (gIn.length) body += answerCard(gIn[0][0]) + gBlock(1, "More guides on this");
  } else if (!c.region || c.region.toLowerCase() === RGN) {
    const from = c.from; let cand = candBase();
    if (c.area) { const sl = (D.stations["st-" + c.area.toLowerCase()] || {}).ll; cand = cand.filter(p => p.area === c.area || (sl && p.ll && km(p.ll, sl) <= 8)) }
    if (it.has("daytrip") && from) cand = cand.filter(p => p.ll && p.kind !== "station" && (p.tags.includes("daytrip") || isDay(p) || km(startLL(from), p.ll) > 12) && (timeFrom(p, from) ? timeFrom(p, from)[0] <= 150 : km(startLL(from), p.ll) <= 130));
    if (condTags.length === 1 && condTags[0] === "food" && !c.area && !from && !it.has("daytrip") && /\b(ramen|sushi|curry|lamb|jingisukan|udon|soba|takoyaki|okonomiyaki|crab|seafood|sweets|coffee|cafe|breakfast|market|beer|sake|whisky|wine|cheese|chocolate)\b/.test(" " + q.toLowerCase() + " ")) { const hit = cand.filter(p => toks.some(t => [p.n, (p.al || []).join(" "), p.why, p.tags.join(" ")].join(" ").toLowerCase().includes(t))); if (hit.length) cand = hit }   /* audit 24 Dec: "ramen" listed a winery and a cheese factory */
    if (!condTags.length && !c.area && !from && !it.has("daytrip")) cand = cand.filter(p => isTopic(p) || sc([p.n, (p.al || []).join(" "), p.area, p.why, p.tags.join(" ")].join(" "), p.n + " " + p.area) > 0);
    const key = p => { let k = (RC.worth || []).includes(p.id) ? -25 : 0; if (condTags.includes("kids")) k += (p.ty === "family" ? -60 : 0) + (p.tags.includes("animals") || p.tags.includes("theme park") || p.tags.includes("snowplay") ? -30 : 0) + (p.av && p.av.kind === "event" ? 40 : 0) + (p.ty === "sight" ? 15 : 0); if (it.has("daytrip")) k += (p.tags.includes("daytrip") || isDay(p) ? -80 : 0) + (p.av && p.av.kind === "event" ? 30 : 0); if (condTags.includes("food")) k += p.ty === "food" ? 0 : 500; if (from) { const t = timeFrom(p, from); k += t ? t[0] : (p.ll ? 200 + km(startLL(from), p.ll) : 900) } else if (c.area) { const sl = (D.stations["st-" + c.area.toLowerCase()] || {}).ll; k += sl && p.ll ? km(p.ll, sl) * 3 : 0 } else k += -sc([p.n, p.area, p.why, p.tags.join(" ")].join(" "), p.n) - (isTopic(p) ? 14 : 0); return k + prefScore(p) + avOrder(p) * 3 };
    let pls = cand.sort((a, b) => key(a) - key(b)); let fx = [];
    if (condTags.includes("food")) { fx = pls.filter(p => p.ty !== "food"); pls = pls.filter(p => p.ty === "food") }
    let title = from ? (it.has("daytrip") ? `Day trips from ${cityName(from)}` : `From ${cityName(from)}`) : c.area ? (condTags.includes("food") ? "Food in " : "Places in and around ") + c.area : "Recommended places";
    const note = from ? "Nearest first. How long you spend is on each card; train or bus times are on each place page." : "";
    if (it.has("daytrip") && COL("daytrip")) body += `<div class="grp">Collection</div>${row(tile(COL("daytrip")), "tiles")}` + gBlock(0, "Day-trip guides");
    if (!pls.length && !fx.length && c.cond.length) { const rel = D.places.filter(p => p.kind !== "station" && p.kind !== "stay" && p.ty !== "food").map(p => [p, sc([p.n, p.area, p.why, p.tags.join(" ")].join(" "), p.n + " " + p.area) + 3 * c.cond.length]).filter(x => x[1] > 0).sort((a, b) => b[1] - a[1]).slice(0, 6).map(x => x[0]);
      body += `<div class="notice">${SV(IC.warn, 16)} <span>We haven't checked any place for <b>${esc(c.cond.map(x => x[1]).join(" + "))}</b>${c.area ? " in " + esc(c.area) : ""} yet, so nothing is shown as a match.</span></div>` + (rel.length ? `<div class="grp">Related</div><p class="note">Not checked for that requirement.</p>${rel.map(p => lrow(p, sub(p, from), R)).join("")}` : "") }
    if (pls.length) body += `<div class="grp">${esc(title)} (${pls.length})</div>${note ? `<p class="note">${esc(note)}</p>` : ""}${pls.slice(0, 8).map(p => lrow(p, sub(p, from), R)).join("")}${pls.length > 8 ? `<details class="all"><summary>${pls.length - 8} more</summary>${pls.slice(8).map(p => lrow(p, sub(p, from), R)).join("")}</details>` : ""}`;
    if (fx.length) body += `<div class="grp">Food and drink experiences (${fx.length})</div>${fx.map(p => lrow(p, sub(p, from), R)).join("")}`;
    const cls = COLS.filter(x => !x.reel).map(x => [x, condTags.filter(t => ({ nocar: "nocar", kids: "kids", onsen: "relax", food: "eat", snowplay: "snow-no-ski" })[t] === x.id).length * 6 + (it.has("daytrip") && !from && ["nocar", "oneday"].includes(x.id) ? 6 : 0)]).filter(x => x[1] > 0).sort((a, b) => b[1] - a[1]);
    if (cls.length) body += `<div class="grp">Collections</div>${row(cls.slice(0, 4).map(([x]) => tile(x)).join(""), "tiles")}`;
    if (!it.has("daytrip")) body += gBlock();
  } else body += gBlock();
  if (gOut.length && !c.route && !c.near) body += `<details class="all"><summary>Similar in other regions (${gOut.length})</summary><div class="glist">${gOut.slice(0, 8).map(([s]) => glink(s)).join("")}</div></details>`;
  /* Ling 27 Dec (audit W1): search covers every city, not only the one picked; the picked city comes first */
  if (!c.route && !c.near && !c.from && !c.area && toks.length) { const oth = ALLP.filter(p => p.region !== RGN && REGIONS[p.region] && !REGIONS[p.region].hidden && !p.rest && p.kind !== "foodgroup" && p.kind !== "station" && p.kind !== "stay" && !(p.av && p.av.kind === "event" && evInfo(p) && evInfo(p).st === "past")).map(p => [p, sc([p.n, (p.al || []).join(" "), p.area, p.why, p.tags.join(" ")].join(" "), p.n + " " + p.area) + (isTopic(p) ? 6 : 0)]).filter(x => x[1] > 0).sort((a, b) => b[1] - a[1]).map(x => x[0]); const orow = p => lrow(p, REGIONS[p.region].name + " · " + p.area + " · " + p.v, R);
    if (oth.length) body += `<div class="grp">In other cities (${oth.length})</div>${oth.slice(0, 8).map(orow).join("")}${oth.length > 8 ? `<details class="all"><summary>${Math.min(oth.length, 40) - 8} more</summary>${oth.slice(8, 40).map(orow).join("")}</details>` : ""}` }
  if (!body.trim()) body = `<div class="empty">Nothing matches “${esc(q)}” yet. Try fewer words, or <a class="lnk" href="#/explore">explore by interest</a>.</div>`;
  html += `<div class="narrow">${body}<p class="note">Searching ${Object.keys(D.guides).length} guides and ${ALLP.filter(p => !p.rest && p.kind !== "foodgroup").length} places in every city. ${esc(RC.name)} comes first.</p></div>`;
  V().innerHTML = html;
}

// ---------- QUICK PLANS (hand-built from our guides, not generated) ----------
const OTG = "otaru-from-sapporo-half-day-or-overnight";
const QPLANS = {
  "otaru-2h": { city: "otaru", t: "Otaru in 2 hours", sub: "Between trains: market, canal, glass", g: [OTG], timed: "Our suggested timings, compressed from the half-day route in our guide.",
    s: [["0:00", "otaru-station", "", "Cross the road (1 min)"], ["0:01", "sankaku-market", "45 min", "Walk about 10 minutes downhill"], ["0:55", "otaru-canal", "25 min", "Walk on to Sakaimachi street"], ["1:25", "kitaichi-glass", "30 min", "Walk back up to the station (time not in our guide: leave 15–20 min)"]] },
  "otaru-half": { city: "otaru", t: "Otaru half day (winter)", sub: "Leave Sapporo after lunch, finish by lamplight", g: [OTG], timed: "Times exactly as in our guide's winter half day.",
    s: [["12:00", "otaru-station", "41 min train", "Rapid Airport from Sapporo, right-hand seat for the bay"], ["12:45", "sankaku-market", "1 hour", "Seafood bowl; Takinami takes its last guests before 17:00", "takinami"], ["13:45", "otaru-canal", "45 min", "About 10 min downhill; the path is 1,140 m"], ["14:30", "kitaichi-glass", "45 min", "Then on along Sakaimachi street", "sakaimachi"], ["15:15", "music-box-museum", "45 min", "Free entry, 9:00–18:00"], ["16:00", "otaru-canal", "30 min", "The 63 gas lamps come on at dusk"], ["16:30", "canal-cruise", "40 min", "Night cruise ¥2,000, departures to 18:30"], ["17:30", "masazushi", "1 hour", "Sushi on Sushi-ya-dori (Masazushi and Isezushi close on Wednesdays), then the train back", "isezushi"]] },
  "otaru-full": { city: "otaru", t: "Otaru full day with Yoichi", sub: "Whisky in the morning, the canal at dusk", g: ["yoichi-whisky-distillery-from-otaru", OTG], timed: "Order from our Yoichi guide ('Yoichi in the morning, Otaru at dusk'); clock times are our suggestion.",
    s: [["Morning", "yoichi-station", "30 min train", "Local train from Otaru, about 30 min. Few trains run: look up your return first"], ["9:30–11:00", "nikka-yoichi", "70 min tour", "Free tour, booking only (up to 4 weeks ahead). Lunch at Rita's Kitchen or back in Otaru"], ["Early afternoon", "sankaku-market", "45 min", "Back in Otaru by train (or bus about 40 min)"], ["14:30", "sakaimachi", "1 hour", "Kitaichi Glass and the Music Box Museum", "kitaichi-glass"], ["16:00", "otaru-canal", "30 min", "Lamps come on at dusk"], ["16:30", "canal-cruise", "40 min", "Night cruise"], ["17:30", "masazushi", "1 hour", "Sushi, then the train back to Sapporo"]] },
  "otaru-kids": { city: "otaru", t: "Otaru with kids", sub: "Penguins on the snow, then the canal before dark", g: ["otaru-aquarium-in-winter-with-kids", OTG], timed: "The aquarium part is our guide's timed family plan; the afternoon is our suggestion.",
    s: [["10:20", "otaru-station", "20 min bus", "Bus 10 from stop 3, about 20 min, ¥240"], ["10:45", "otaru-aquarium", "2½ hours", "11:00 dolphin and sea lion show (indoors) → 11:30 penguin walk → lunch inside → main building → 13:30 penguin walk again"], ["14:00", "music-box-museum", "45 min", "Bus back to Otaru, then the Märchen crossroads (free entry)"], ["15:30", "otaru-canal", "30 min", "See the lamps come on before the kids get cold"]] },
  "otaru-night": { city: "otaru", t: "Otaru after sunset", sub: "Lamps, the canal by boat, sushi and the night view", g: [OTG], timed: "From our guide's evening timings and the Tenguyama details in it.",
    s: [["16:00", "otaru-canal", "30 min", "Gas lamps lit at dusk (about 16:00 in December)"], ["16:30", "canal-cruise", "40 min", "Night cruise ¥2,000, departures to 18:30"], ["17:30", "masazushi", "1 hour", "Sushi on Sushi-ya-dori", "isezushi"], ["19:00", "tenguyama", "1 hour", "Ropeway bus from the station about 20 min; last car up 19:48, ¥2,000 return"]] },
  "otaru-rain": { city: "otaru", t: "Otaru on a rainy or snowy day", sub: "Indoors all the way", g: [OTG], timed: "Order and durations are our suggestion; every stop is indoors.",
    s: [["10:00", "boj-otaru", "45 min", "Free. Closed Wednesdays and 29 Dec–5 Jan"], ["11:00", "sankaku-market", "45 min", "Covered market next to the station"], ["12:15", "kitaichi-glass", "40 min", "167 oil lamps inside an old warehouse"], ["13:00", "letao", "40 min", "Cake and coffee at the Märchen crossroads"], ["13:45", "music-box-museum", "45 min", "Free entry, next door"]] },
};
function qplanCards(city) { return Object.entries(QPLANS).filter(([k, v]) => v.city === city).map(([k, v]) => `<a class="qp" href="#/route/${k}"><b>${esc(v.t)}</b><small>${esc(v.sub)}</small><span>${v.s.length} stops ${SV(IC.arrow, 13)}</span></a>`).join("") }
function qplan(id) {
  const P = QPLANS[id]; if (!P) return notFound();
  const q = qs(); const dsel = q.get("d") || (trip().d1 || iso(TODAY)); const D0 = day0(dsel);
  const steps = P.s.map(x => ({ time: x[0], p: PL[x[1]], dur: x[2], how: x[3], alt: x[4] && PL[x[4]] })).filter(x => x.p);
  const prob = []; 
  const rows = steps.map((x, i) => { const st = dayStatus(x.p, D0); const lab = DS_LABEL[st]; if (isOff(st) || st === "check" || st === "unknown") prob.push([x.p, st]);
    const cls = isOff(st) ? "off" : st === "open" ? "now" : st === "usual" ? "usual" : st === "na" ? "" : st === "check" ? "chk" : "unv";
    return `<li class="qs ${isOff(st) ? "bad" : ""}"><div class="qt">${esc(x.time)}</div><div class="qn">${i + 1}</div><div class="qb"><a href="#/place/${x.p.id}"><b>${esc(x.p.n)}</b></a>${x.dur ? ` <small>· ${esc(x.dur)}</small>` : ""}${isOff(st) ? ` <span class="date off">Closed</span>` : ""}<p>${esc(x.how)}</p>${x.p.av && x.p.av.hours ? `<small class="hrs">${esc(x.p.av.hours)}</small>` : ""}${!P.g.includes(x.p.g) && bookFor([x.p.g]) ? (() => { const [bs, bb] = bookFor([x.p.g]); const [l, u] = bb.opts[0]; return `<a class="bkin" href="${esc(u)}" target="_blank" rel="sponsored noopener" onclick="ev('discover_affiliate_click',{partner:'${partnerOf(u)}',guide:'${bs}',from:'plan-stop'})">${esc(l === "Book it" ? "Book on " + partnerOf(u) : l)} ${SV(IC.arrow, 12)}</a>` })() : ""}${x.alt && !isOff(dayStatus(x.alt, D0)) ? `<small class="hrs">Alternative: <a class="lnk" href="#/place/${x.alt.id}">${esc(x.alt.n)}</a></small>` : ""}</div></li>` }).join("");
  V().innerHTML = `<div class="narrow"><a class="back" href="#/dest/${P.city}">${SV(IC.back || IC.arrow, 14)} ${esc(HUBS[P.city].city)}</a><h1 class="ph1">${esc(P.t)}</h1><p class="lead">${esc(P.sub)}.</p>
   <div class="qdate"><label>Your date <input type="date" value="${iso(D0)}" onchange="location.hash='#/route/${id}?d='+this.value"></label></div>
   ${prob.length ? `<div class="notice">${SV(IC.warn, 16)} <span>On ${fmtD(D0)}: ${prob.map(([p, st]) => `<b>${esc(p.n)}</b> ${isOff(st) ? "is closed" : st === "check" ? "has no New Year schedule (check before going)" : "has unverified opening"}`).join("; ")}.</span></div>` : `<div class="notice ok">${SV(IC.cal, 16)} <span>No stop has a published closure on ${fmtD(D0)}. Usual hours shown; check holiday hours with each place.</span></div>`}
   <ol class="qsteps">${rows}</ol>${bookBox(P.g, "Rather have the day done for you?", "plan")}<div id="qmap" class="mini side"></div>
   <p class="note">${esc(P.timed)} Walking and transport times only where our guides give them.</p><div class="grp">From our guides</div><div class="glist">${P.g.map(g => glink(g)).join("")}</div></div>`;
  const ps = steps.map(x => x.p).filter((p, i, a) => p.ll && a.indexOf(p) === i);
  if (window.maplibregl && ps.length) { const m = miniMap("qmap", ps); m.on("load", () => { m.addSource("qline", { type: "geojson", data: { type: "Feature", geometry: { type: "LineString", coordinates: steps.filter(x => x.p.ll).map(x => [x.p.ll[1], x.p.ll[0]]) } } }); m.addLayer({ id: "qline", type: "line", source: "qline", paint: { "line-color": "#C2410C", "line-width": 3, "line-dasharray": [2, 1.5] } }) }) }
}
// ---------- DESTINATIONS ----------
const HUBS_HK = {
  otaru: { city: "Otaru", st: "st-otaru", hero: "otaru-canal", back: ["otaru", "sapporo"], also: [["sapporo", "otaru"], ["otaru", "yoichi"]], intro: "41 minutes from Sapporo by train. Travel times and distances below are measured from Otaru Station (straight line, not door to door), using the same opening data as the rest of the site." },
  hakodate: { city: "Hakodate", st: "st-hakodate", hero: "hakodate-xmas", back: ["hakodate", "sapporo"], also: [["sapporo", "hakodate"]], intro: "3½ hours from Sapporo on the Hokuto, so plan a night. Travel times and distances below are measured from Hakodate Station (straight line, not door to door)." },
  sapporo: { city: "Sapporo", st: "st-sapporo", hero: "odori-park", back: ["sapporo", "chitose"], also: [["chitose", "sapporo"], ["sapporo", "otaru"]], intro: "Hokkaido's capital and the base for most day trips. Travel times are measured from Sapporo Station; distances are straight-line, not door to door." },
};
function cityHub(key) {
  const H = HUBS[key]; const q = qs(); const inCityR = H.r || 4; const dsel = q.get("d") || iso(TODAY); const D0 = day0(dsel); const R1 = [D0, D0];
  const st = startLL(H.st); const inCity = p => p.ll && (p.area === H.city || km(p.ll, st) <= inCityR);
  const ps = D.places.filter(p => inCity(p) && p.kind !== "station" && !pastEv(p));
  const dist = p => p.ll ? km(p.ll, st) : 0; const FD = (D.rest || []).filter(p => p.stref === H.st || (p.ll && km(p.ll, st) <= 1.5)); const wtxt = p => p.ll ? fmtKm(km(p.ll, st)) : (p.food && p.food.where ? p.food.where : "Near " + H.city + " Station"); const open = p => !isOff(dayStatus(p, D0)) && !(p.av && p.av.kind === "event" && dayStatus(p, D0) !== "open");
  const L = (arr, f) => arr.length ? arr.map(p => lrow(p, f ? f(p) : fmtKm(dist(p)) + " from the station · " + p.v, R1)).join("") : `<div class="empty">Nothing in our guides for this yet. <span class="gap">Content gap</span></div>`;
  const hrs = p => (p.av && p.av.hours ? p.av.hours.split(" (")[0] : "Hours not verified");
  const bfastAll = ps.concat(FD).filter(p => p.ty === "food" && (/\b([5-8]:\d\d)/.test((p.av && p.av.hours || "").split("–")[0]) || p.tags.includes("breakfast")) && dist(p) <= 1.5); const bfast = bfastAll.filter(open);
  const walk = ps.filter(p => !["food", "stay"].includes(p.ty) && p.kind !== "event" && dist(p) <= 1.6 && open(p)).sort((a, b) => dist(a) - dist(b));
  const kids = D.places.filter(p => p.ll && p.tags.includes("kids") && open(p) && (inCity(p) || timeFrom(p, H.st))).sort((a, b) => (timeFrom(a, H.st) || [dist(a) * 12])[0] - (timeFrom(b, H.st) || [dist(b) * 12])[0]);
  const night = ps.filter(p => open(p) && (p.tags.includes("night") || p.tags.includes("romantic") || p.tags.includes("illumination")) && p.kind !== "stay");
  const closed = ps.filter(p => p.av && isOff(dayStatus(p, D0)) && !["stay", "event"].includes(p.kind));
  const unv = ps.filter(p => p.av && p.av.status === "unverified" && p.kind !== "stay");
  const resv = ps.filter(p => p.av && p.av.reserve).concat(D.places.filter(p => p.av && p.av.reserve && !inCity(p) && timeFrom(p, H.st))).filter((p, i, a) => a.indexOf(p) === i);
  const combine = D.places.filter(p => p.ll && !inCity(p) && p.kind !== "station" && timeFrom(p, H.st)).sort((a, b) => timeFrom(a, H.st)[0] - timeFrom(b, H.st)[0]);
  const eat = ps.concat(FD).filter(p => p.ty === "food" && open(p)).sort((a, b) => dist(a) - dist(b));
  const stays = ps.filter(p => p.kind === "stay");
  const evs = ps.filter(p => { const e = evInfo(p); return e && e.st !== "past" });
  const Qs = [
    ["breakfast", "Where can I have breakfast nearby?", bfast.length ? L(bfast, p => wtxt(p) + ((hrs(p).match(/\b\d{1,2}:\d{2}/) || [])[0] ? " · opens " + hrs(p).match(/\b\d{1,2}:\d{2}/)[0] : "")) : bfastAll.length ? `<div class="notice">${SV(IC.warn, 16)} <span>The breakfast places we've checked are closed on ${fmtD(D0)}: ${bfastAll.map(p => esc(p.n)).join(", ")}.</span></div>` : L([])],
    ["walk", "What can I visit within walking distance?", L(walk) + `<p class="note">Straight-line distance from the station; walking times aren't in our guides yet.</p>`],
    ["kids", "What can I do with children?", L(kids, p => p.area + " · " + p.v)],
    ["afternoon", "What's worth it this afternoon?", L(walk.filter(p => p.ph >= 2 || p.tags.includes("photo")).concat(eat.filter(p => p.tags.includes("sweets"))).slice(0, 6), p => hrs(p) + " · " + p.v) + `<p class="note">In winter it's dark by about 16:00: save the canal and the lamps for last.</p>`],
    ["night", "What's worth staying for after sunset?", L(night, p => hrs(p) + " · " + p.v)],
    ["closed", `Which places are closed on ${fmtD(D0)}?`, (closed.length ? L(closed, p => { const a = p.av; const c = (a.closed || []).find(c => D0 >= day0(c[0]) && (!c[1] || D0 <= day0(c[1]))); return c ? "Closed " + (c[1] ? fmtRange(day0(c[0]), day0(c[1])) : "from " + fmtD(day0(c[0]))) : (a.weekly || []).some(w => w[0] === D0.getDay()) ? "Closed " + WD[D0.getDay()] : a.open ? "Out of season (open " + a.open.map(o => fmtRange(day0(o[0]), day0(o[1]))).join(", ") + ")" : "Closed" }) : `<div class="empty">Nothing we've checked is closed on ${fmtD(D0)}.</div>`) + (unv.length ? `<p class="note">Not verified yet: ${unv.map(p => esc(p.n)).join(", ")}.</p>` : "")],
    ["book", "What needs booking ahead?", L(resv, p => (p.av.reserve === "required" ? "Booking needed: " : "Book ahead: ") + (p.av.rnote || ""))],
    H.back ? ["back", key !== "sapporo" ? "How do I get back to Sapporo?" : "How do I get to the airport?", routeAnswer(H.back)] : null,
    ["combine", "What can I combine it with?", L(combine, p => p.area + (isDayTrip(p) ? " · Day trip" : "") + " · " + p.v) + (H.also || []).map(r => routeAnswer(r) ? `<details class="all"><summary>${LOCN[r[0]]} → ${LOCN[r[1]]}</summary>${routeAnswer(r)}</details>` : "").join("")],
  ].filter(Boolean);
  const hp = PL[H.hero];
  V().innerHTML = `<div class="hub">${hp && hp.img ? `<img src="${esc(hp.img)}" alt="">` : ""}<div class="hubin"><span class="kick">Destination · ${esc(RC.name)}</span><h1>${H.city}</h1><div class="hs">${esc(H.intro)}</div></div></div>
  <div class="narrow">${tripBar()}<div class="sumbar"><span>${SV(IC.cal, 15)} Showing ${fmtD(D0)}${dsel === iso(TODAY) ? " (today)" : ""}</span><label class="dpick">${SV(IC.cal, 14)} <input type="date" value="${dsel}" min="${iso(TODAY)}" onchange="location.hash='#/dest/${key}?d='+this.value"></label></div>
  ${qplanCards(key) ? `<div class="grp">Quick plans for ${H.city}</div><div class="qps">${qplanCards(key)}</div>` : ""}
  <div class="grp">Just arrived in ${H.city}?</div><div class="qnav">${Qs.map(([k, t]) => `<a href="javascript:void(0)" onclick="document.getElementById('q-${k}').scrollIntoView({behavior:'smooth'})">${esc(t)}</a>`).join("")}</div>
  ${Qs.map(([k, t, h]) => `<section class="qsec" id="q-${k}"><h3>${esc(t)}</h3>${h}</section>`).join("")}
  ${evs.length ? `<section class="qsec"><h3>Events in ${H.city}</h3>${L(evs, p => evInfo(p).txt + (evInfo(p).name ? " · " + evInfo(p).name : ""))}</section>` : ""}
  ${eat.length ? `<section class="qsec"><h3>Where to eat</h3>${L(eat, p => fmtKm(dist(p)) + " · " + hrs(p))}</section>` : ""}
  ${stays.length ? `<section class="qsec"><h3>Where to stay</h3>${L(stays, p => p.why)}</section>` : ""}
  ${(D.gaps || {})[key] ? `<section class="qsec"><h3>Not in our guides yet</h3><p class="note">We'd rather say so than guess. These are on our list for ${H.city}:</p><ul class="gaps">${D.gaps[key].map(g => `<li><b>${esc(g[0])}</b>: ${esc(g[1])}</li>`).join("")}</ul></section>` : ""}
  <div class="btns pad0"><a class="pri" href="#/map?from=${H.st}">${SV(IC.map, 15)} ${H.city} on the map</a><a href="#/explore?from=${H.st}&go=1">What fits my time</a></div></div>`;
}
function hub(slug) {
  for (const [k, r] of Object.entries(REGIONS)) if (r.HUBS[slug] && k !== RGN) setRegion(k);
  if (HUBS[slug]) return cityHub(slug);
  if (REGIONS[slug] && !REGIONS[slug].hidden && slug !== RGN) setRegion(slug);
  if (REGIONS[slug] && !REGIONS[slug].hidden && slug !== "hokkaido") return regionHub(slug);
  if (slug !== "hokkaido") return cityLite(slug);
  const hk = Object.entries(D.guides).filter(([, g]) => g.city === "Hokkaido");
  const firstG = ["sapporo-winter-things-i-wish-i-knew", "hokkaido-winter-3-5-or-7-days", "new-chitose-airport-to-sapporo", "sapporo-where-to-stay-first-trip", "hokkaido-without-a-car-in-winter"].filter(s => D.guides[s]);
  const day = withImg(D.places.filter(p => isDay(p) && !pastEv(p))).sort((a, b) => a.t - b.t);
  const by = k => hk.filter(([s, g]) => g.k === k).map(([s]) => s);
  const S = [["first", "First time"], ["cities", "Cities"], ["season", "This winter"], ["day", "Day trips"], ["kids", "Kids"], ["eat", "Food"], ["stay", "Stay"], ["move", "Getting around"]];
  V().innerHTML = `${regionTabs()}<div class="hub"><img src="${esc(PL["otaru-canal"].img)}" alt=""><div class="hubin"><span class="kick">Destination</span><h1>Hokkaido</h1><div class="hs">${hk.length} guides · ${D.places.length} places on the map</div></div></div>
  <div class="chips">${S.map(([a, n]) => `<button onclick="document.getElementById('${a}').scrollIntoView({behavior:'smooth'})">${n}</button>`).join("")}<a href="#/map">${SV(IC.map, 14)} Map</a></div>
  <section class="sec" id="first"><div class="sh2"><h2>First time in Hokkaido</h2><p class="sub">Start with these.</p></div><div class="glist">${firstG.map(s => glink(s)).join("")}</div></section>
  <section class="sec" id="cities"><div class="sh2"><h2>City guides</h2><p class="sub">Arrived? Breakfast, what's walkable, what's closed today and how to get back.</p></div>${row(Object.entries(HUBS).map(([k, H]) => `<a class="tile dcard" href="#/dest/${k}"><img src="${esc(PL[H.hero].img)}" alt=""><span>${H.city}<small>${D.places.filter(p => p.area === H.city).length} places</small></span></a>`).join(""), "tiles")}</section>
  <section class="sec" id="season"><div class="sh2"><h2>Hokkaido this winter</h2></div>${row(withImg(D.places.filter(p => { const e = evInfo(p); return e && (e.st === "now" || e.st === "soon") })).map(p => card(p)).join(""))}</section>
  <section class="sec" id="day"><div class="sh2"><h2>Day trips from Sapporo</h2><p class="sub">Sorted by checked travel time from Sapporo.</p></div>${row(day.map(p => card(p, "st-sapporo")).join(""))}</section>
  <section class="sec" id="kids"><div class="sh2"><h2>With kids</h2></div>${row(withImg(colPlaces(COL("kids"))).map(p => card(p)).join(""))}</section>
  <section class="sec" id="eat"><div class="sh2"><h2>Eat like a local</h2></div><div class="list">${colPlaces(COL("eat")).filter(p => p.img).map(p => card(p)).join("")}</div>${colPlaces(COL("eat")).filter(p => !p.img).map(p => lrow(p)).join("")}</section>
  <section class="sec" id="stay"><div class="sh2"><h2>Where to stay</h2></div><div class="glist">${by("stay").map(s => glink(s)).join("")}</div></section>
  <section class="sec" id="move"><div class="sh2"><h2>Getting around</h2></div><div class="glist">${by("transport").slice(0, 8).map(s => glink(s)).join("")}</div></section>
  <section class="sec"><div class="sh2"><h2>All Hokkaido guides</h2></div><details class="all"><summary>Show all ${hk.length}</summary><div class="glist">${hk.map(([s]) => glink(s)).join("")}</div></details></section>`;
}
function regionHub(slug) {
  const r = REGIONS[slug]; const gsAll = Object.entries(D.guides).filter(([, g]) => g.city === r.name);
  const by = k => gsAll.filter(([s, g]) => g.k === k).map(([s]) => s);
  const day = withImg(D.places.filter(p => (p.tags.includes("daytrip") || isDay(p)) && !pastEv(p)));
  const S = [["first", "First time"], ["areas", "Areas"], ["season", "This season"], ["day", "Day trips"], ["kids", "Kids"], ["eat", "Food experiences"], ["stay", "Stay"], ["move", "Getting around"]];
  V().innerHTML = `${regionTabs()}<div class="hub"><img src="${esc(gimg(r.heroG))}" alt=""><div class="hubin"><span class="kick">Destination</span><h1>${esc(r.name)}</h1><div class="hs">${gsAll.length} guides · ${D.places.length} places on the map</div></div></div>
  <div class="chips">${S.map(([a, n]) => `<button onclick="document.getElementById('${a}').scrollIntoView({behavior:'smooth'})">${n}</button>`).join("")}<a href="#/map">${SV(IC.map, 14)} Map</a></div>
  <section class="sec" id="first"><div class="sh2"><h2>First time in ${esc(r.name)}</h2><p class="sub">Start with these.</p></div><div class="glist">${r.first.filter(s => D.guides[s]).map(s => glink(s)).join("")}</div></section>
  <section class="sec" id="areas"><div class="sh2"><h2>Just arrived?</h2><p class="sub">Breakfast nearby, what's walkable, what's closed today.</p></div>${row(Object.entries(HUBS).map(([k, H]) => `<a class="tile dcard" href="#/dest/${k}"><img src="${esc(pimg(H.hero, H.heroG))}" alt=""><span>${H.city}<small>${D.places.filter(p => p.area === H.city).length} places</small></span></a>`).join(""), "tiles")}</section>
  <section class="sec" id="season"><div class="sh2"><h2>${esc(r.name)} this season</h2></div>${row(D.places.filter(p => { const e = evInfo(p); return e && (e.st === "now" || e.st === "soon") }).map(p => card(p)).join("")) || '<div class="empty">Nothing on right now in our guides.</div>'}</section>
  <section class="sec" id="day"><div class="sh2"><h2>Day trips from ${esc(r.city)}</h2></div>${row(day.map(p => card(p)).join(""))}</section>
  <section class="sec" id="kids"><div class="sh2"><h2>With kids</h2></div>${row(colPlaces(COL("kids")).map(p => card(p)).join(""))}</section>
  <section class="sec" id="eat"><div class="sh2"><h2>Food experiences</h2><p class="sub">Markets, food streets and dishes worth the trip. Restaurant picks live in our station food guides.</p></div>${row(colPlaces(COL("eat")).map(p => card(p)).join(""))}<div class="glist">${(D.fg || []).map(f => glink(f.g)).join("")}</div></section>
  <section class="sec" id="stay"><div class="sh2"><h2>Where to stay</h2></div><div class="glist">${by("stay").map(s => glink(s)).join("")}</div></section>
  <section class="sec" id="move"><div class="sh2"><h2>Getting around</h2></div><div class="glist">${by("transport").slice(0, 8).map(s => glink(s)).join("")}</div></section>
  <section class="sec"><div class="sh2"><h2>All ${esc(r.name)} guides</h2></div><details class="all"><summary>Show all ${gsAll.length}</summary><div class="glist">${gsAll.map(([s]) => glink(s)).join("")}</div></details></section>`;
}
function cityLite(slug) {
  const city = slug[0].toUpperCase() + slug.slice(1); const gs = Object.entries(D.guides).filter(([, g]) => g.city === city);
  const cats = {}; gs.forEach(([s, g]) => (cats[g.cat || "Guides"] = cats[g.cat || "Guides"] || []).push(s));
  V().innerHTML = `<div class="pad narrow"><span class="badge">Coming next in the pilot</span><h1>${esc(city)}</h1><p class="loc">${gs.length} guides. Places and the map come after Hokkaido.</p></div>
  ${Object.entries(cats).sort((a, b) => b[1].length - a[1].length).map(([c, l]) => `<section class="sec"><div class="sh2"><h2>${esc(c)}</h2><p class="sub">${l.length} guides</p></div><div class="glist">${l.slice(0, 4).map(s => glink(s)).join("")}</div>${l.length > 4 ? `<details class="all"><summary>All ${l.length}</summary><div class="glist">${l.slice(4).map(s => glink(s)).join("")}</div></details>` : ""}</section>`).join("")}`;
}
function dests() {
  const cnt = c => Object.values(D.guides).filter(g => g.city === c).length;
  const others = ["Fukuoka", "Hiroshima", "Nara", "Nagoya", "Kobe", "Okinawa", "Kanazawa"];
  V().innerHTML = `<div class="pad narrow"><h1>Destinations</h1></div>${row(Object.entries(REGIONS).filter(([, r]) => !r.hidden).map(([k, r]) => `<a class="tile dcard" href="#/dest/${k}"><img src="${esc(gimg(r.heroG))}" alt=""><span>${esc(r.name)}<small>${cnt(r.name)} guides · ${ALLP.filter(p => p.region === k).length} places</small></span></a>`).join(""), "tiles")}
  <div class="grp">Guides only, places coming next</div><div class="glist">${others.filter(cnt).map(c => `<a class="gl" href="#/dest/${c.toLowerCase()}"><div class="gi">${SV(IC.pin, 22)}</div><div><div class="gt">${c}</div><div class="gs">${cnt(c)} guides</div></div></a>`).join("")}</div>`;
}

// ---------- PLAN ----------
const STEPS_HK = [
  ["when", "When should I go?", "Winter is snow, lights and festivals; cherry blossom comes late April to May.", ["sapporo-winter-things-i-wish-i-knew", "sapporo-snow-festival-2027", "hokkaido-cherry-blossom-may-goryokaku-matsumae"]],
  ["days", "How many days do I need?", "", ["hokkaido-winter-3-5-or-7-days", "sapporo-extra-day-otaru-jozankei-asahikawa"], "oneday"],
  ["stay", "Where should I stay?", "", ["sapporo-where-to-stay-first-trip", "hokkaido-luxury-hotels-winter"]],
  ["air", "How do I get from the airport?", "", ["new-chitose-airport-to-sapporo", "new-chitose-airport-to-furano-winter", "niseko-first-ski-trip-from-new-chitose"]],
  ["car", "Do I need a car?", "", ["hokkaido-without-a-car-in-winter"], "nocar"],
  ["pass", "Which transport pass?", "", ["hokkaido-rail-pass-which-one-pays", "suica-in-hokkaido-where-it-works"]],
  ["book", "What should I book ahead?", "", ["sapporo-winter-day-trips-to-book", "yoichi-whisky-distillery-from-otaru"]],
  ["plan", "Ready-made day plans", "", ["otaru-from-sapporo-half-day-or-overnight", "asahiyama-zoo-in-winter-from-sapporo", "noboribetsu-onsen-from-sapporo-day-trip-or-night"]],
];
function plan() {
  const T = trip(); const d = qs().get("d") || T.dest; const done = store.get("planDone", []);
  if (!d) { V().innerHTML = `<div class="pad narrow"><h1>Let's plan your Japan trip</h1><p class="loc">Where are you going?</p></div><div class="destpick narrow">${Object.entries(REGIONS).filter(([, r]) => !r.hidden).map(([k, r]) => `<a href="#/plan?d=${k}"><img src="${esc(gimg(r.heroG))}" alt=""><span>${esc(r.name)}<small>Step-by-step plan</small></span></a>`).join("")}<a href="#/" class="ns"><span>Not sure yet?<small>Get inspired first</small></span></a></div>`; return }
  if (!REGIONS[d]) { location.replace("#/dest/" + d); return }
  if (d !== RGN) setRegion(d); if (T.dest !== d) setTrip({ dest: d });
  const R = T.d1 ? whenRange("trip") : null; const evs = R ? D.places.filter(p => p.ot && p.ot.ev && avail(p, R) === "on") : [];
  V().innerHTML = `<div class="pad narrow"><span class="kick red">${esc(RC.name)}</span><h1>Plan your ${esc(RC.name)} trip</h1><p class="loc">${done.length} of ${STEPS.length} done · tick each step when it's sorted</p><div class="prog"><i style="width:${done.length / STEPS.length * 100}%"></i></div></div>
  <div class="narrow">${tripBar() || `<a class="tripbar empty" href="#/trip">${SV(IC.bag, 16)}<span><b>Add your dates and station</b> so every step fits your trip</span><em>Add</em></a>`}
  ${STEPS.map(([k, t, ans, gs, col], i) => `<section class="step ${done.includes(k) ? "done" : ""}"><div class="sh"><span class="n">${String(i + 1).padStart(2, "0")}</span><h3>${t}</h3><button onclick="tick('${k}')">${done.includes(k) ? "Done ✓" : "Mark done"}</button></div>
   ${k === "when" && R ? `<p class="ans mine">Your dates: <b>${fmtRange(R[0], R[1])}</b>. ${evs.length ? "On then: " + evs.map(p => `<a class="lnk" href="#/place/${p.id}">${esc(p.n)}</a>`).join(", ") + "." : "None of the events in our guides run on those dates."}${(() => { const sv = saved().places.map(i => PL[i]).filter(Boolean); const off = sv.filter(p => avail(p, R) === "off"), part = sv.filter(p => avail(p, R) === "part"); return off.length || part.length ? `<br>${off.length ? "<b>Saved but closed then:</b> " + off.map(p => `<a class="lnk" href="#/place/${p.id}">${esc(p.n)}</a>`).join(", ") + ". " : ""}${part.length ? "<b>Open only part of your trip:</b> " + part.map(p => esc(p.n) + " (" + runTxt(availR(p, R).open) + ")").join(", ") + "." : ""}` : "" })()}</p>` : ""}
   <p class="ans">${esc(ans || (D.guides[gs[0]] || {}).c || "")}</p><div class="glist">${gs.filter(s => D.guides[s]).map(s => glink(s)).join("")}</div>${col && COL(col) ? `<a class="lnk sm" href="#/c/${col}">See the places: ${esc(COL(col).t)} ${SV(IC.arrow, 13)}</a>` : ""}</section>`).join("")}</div>`;
}
window.tick = k => { const d = store.get("planDone", []); const i = d.indexOf(k); i >= 0 ? d.splice(i, 1) : d.push(k); store.set("planDone", d); route() };

// ---------- MY JAPAN ----------
function savedPage() {
  const s = saved(); const ps = s.places.map(i => PL[i]).filter(Boolean); const tab = qs().get("t") || "places"; const T = trip(); const st = T.st || RC.hub;
  const cols = store.get("cols", {});
  const near = D.places.filter(p => p.ll && p.kind !== "station" && !s.places.includes(p.id) && ps.some(x => x.ll && km(x.ll, p.ll) <= 10));
  const tagc = {}; ps.forEach(p => p.tags.forEach(t => tagc[t] = (tagc[t] || 0) + 1)); const topT = Object.entries(tagc).sort((a, b) => b[1] - a[1]).slice(0, 2).map(x => x[0]);
  const like = D.places.filter(p => !s.places.includes(p.id) && !near.includes(p) && topT.some(t => p.tags.includes(t)));
  const tsub = p => p.v + " · " + p.area + (isDayTrip(p) ? " · Day trip" : "");
  let html = `<div class="pad narrow"><h1>My Japan</h1><p class="loc">Saved on this device · no account needed${T.st ? " · times from " + esc(cityName(st)) : ""}</p></div>
  <div class="narrow"><div class="seg">${[["places", "Places " + ps.length], ["lists", "My lists"], ["recent", "Recent"]].map(([k, n]) => `<button class="${tab === k ? "on" : ""}" onclick="location.hash='#/saved?t=${k}'">${n}</button>`).join("")}</div>`;
  if (tab === "places") {
    if (!ps.length) html += `<div class="empty">Tap the heart on any place to keep it here. <a class="lnk" href="#/inspire">Get inspired</a></div>`;
    else {
      const RR = tripR(); if (RR) { const off = ps.filter(p => avail(p, RR) === "off"), part = ps.filter(p => avail(p, RR) === "part"); if (off.length || part.length) html += `<div class="notice">${SV(IC.warn, 16)} <span>${off.length ? `<b>Closed for your whole trip:</b> ${off.map(p => esc(p.n)).join(", ")}. ` : ""}${part.length ? `<b>Open only some days:</b> ${part.map(p => esc(p.n) + " (" + runTxt(availR(p, RR).open) + ")").join(", ")}.` : ""} They stay saved.</span></div>` }
      html += `<div class="btns pad0"><a class="pri" href="#/map?saved=1">${SV(IC.map, 16)} My places on the map</a></div>`;
      const by = {}; ps.forEach(p => (by[p.area] = by[p.area] || []).push(p));
      for (const [a, l] of Object.entries(by)) html += `<div class="grp">${esc(a)} · ${l.length}</div>${l.map(p => lrow(p, tsub(p), T.d1 ? whenRange("trip") : null)).join("")}`;
      const first = ps.find(x => x.ll) || ps[0]; const fn = first.ll ? D.places.filter(x => x.id !== first.id && x.ll && x.kind !== "station" && km(first.ll, x.ll) <= 3) : [];
      if (fn.length) html += `<section class="sec"><div class="sh2"><h2>Build around ${esc(first.n)}</h2><p class="sub">Close by, from our guides.</p></div>${fn.sort((x, y) => km(first.ll, x.ll) - km(first.ll, y.ll)).slice(0, 8).map(x => lrow(x, TYNAME[x.ty] + " · " + x.v)).join("")}<a class="lnk sm" href="#/place/${first.id}">How to get there and Our Take ${SV(IC.arrow, 13)}</a></section>`;
    }
  } else if (tab === "lists") {
    html += `<form class="search-in" onsubmit="newList(this.n.value);return false"><input name="n" placeholder="New list, e.g. Hokkaido Feb 2027"><button class="addb">Add</button></form>`;
    const names = Object.keys(cols);
    if (!names.length) html += `<div class="empty">Make lists like “Hokkaido with kids” and add your saved places to them.</div>`;
    for (const n of names) html += `<div class="grp">${esc(n)} · ${cols[n].length}</div>${cols[n].map(i => PL[i]).filter(Boolean).map(p => lrow(p)).join("") || `<p class="note">Empty. Add from your saved places:</p>`}<div class="chips wrap">${ps.filter(p => !cols[n].includes(p.id)).map(p => `<button onclick="addTo('${esc(n)}','${p.id}')">+ ${esc(p.n)}</button>`).join("")}</div>`;
  } else { const r = store.get("recent", []).map(i => PL[i]).filter(Boolean); html += r.length ? r.map(p => lrow(p)).join("") : `<div class="empty">Places you open will show up here.</div>` }
  html += `</div>`;
  if (tab === "places" && ps.length) { if (withImg(near).length) html += `<section class="sec"><div class="sh2"><h2>Near your saved places</h2><p class="sub">Close to the places you saved, not saved yet.</p></div>${row(withImg(near).map(p => card(p)).join(""))}</section>`; if (withImg(like).length) html += `<section class="sec"><div class="sh2"><h2>More like what you saved</h2></div>${row(withImg(like).slice(0, 8).map(p => card(p)).join(""))}</section>` }
  V().innerHTML = html;
}
window.newList = n => { n = (n || "").trim(); if (!n) return; const c = store.get("cols", {}); c[n] = c[n] || []; store.set("cols", c); route() };
window.addTo = (n, id) => { const c = store.get("cols", {}); (c[n] = c[n] || []).push(id); store.set("cols", c); toast("Added to " + n); route() };

// ---------- GUIDE (modules around an existing article) ----------
function guide(slug) {
  const g = D.guides[slug]; if (!g) return notFound();
  const ps = D.places.filter(p => p.mentions.some(m => m[0] === slug)); const main = ps.find(p => p.g === slug) || ps[0];
  const nxt = main ? withImg(D.places.filter(p => !ps.includes(p) && p.tags.filter(t => main.tags.includes(t)).length >= 2)).slice(0, 6) : [];
  V().innerHTML = `<div class="phero"><div class="ph2"><img src="${esc(g.img || "")}" alt="${esc(g.alt)}">${heart("guides", slug)}</div></div>
  <div class="pad narrow"><span class="badge">${esc(g.cat || "")}</span><h1>${esc(g.t)}</h1><p class="big">${esc(g.c)}</p><div class="btns">${heart("guides", slug, "pri", 1)}<a href="${gurl(slug)}" target="_blank" rel="noopener">Read the full guide ↗</a></div></div>
  ${ps.length ? `<div class="narrow"><div class="grp">Places in this guide (${ps.length})</div><div class="mini"><div id="gMap" class="fill"></div></div>${ps.map(p => lrow(p, p.v + " · " + TYNAME[p.ty])).join("")}<div class="btns pad0"><a href="#/map?g=${slug}">${SV(IC.map, 16)} Open on the big map</a></div></div>` : ""}
  ${nxt.length ? `<section class="sec"><div class="sh2"><h2>What to do next</h2></div>${row(nxt.map(p => card(p)).join(""))}</section>` : ""}`;
  if (ps.length) miniMap("gMap", ps);
}
// ---------- DATA REPORT (live numbers for reviewers) ----------
let REP = null;
async function dataPage() {
  if (!REP) REP = await fetch("report.json?v=15").then(r => r.json());
  const P = D.places, n = f => P.filter(f).length;
  const kinds = {}; P.forEach(p => kinds[p.kind] = (kinds[p.kind] || 0) + 1);
  const resolved = REP.cands.filter(c => c.cls === "existing alias" || c.cls === "added this round" || c.cls === "part of an existing place").length;
  const M = [
    ["Hokkaido guides analysed", REP.guides],
    ["Raw name mentions extracted", REP.raw],
    ["Extraction sources", Object.entries(REP.sources).map(([k, v]) => k + " " + v).join(" · ") + " · Google Maps links 0 (none in our guides)"],
    ["Unique candidate names", REP.cands.length],
    ["Names resolved to a listed place (aliases, parts, duplicates merged)", resolved],
    ["Rejected as noise", REP.counts.noise + " (" + Object.entries(REP.noise).map(([k, v]) => k + " " + v).join(", ") + ")"],
    ["Places on the platform now", P.length + " (" + Object.entries(kinds).map(([k, v]) => v + " " + k + (v > 1 ? "s" : "")).join(", ") + ")"],
    ["Verified coordinates", n(p => p.ll && !p.approx) + " exact · " + n(p => p.ll && p.approx) + " approximate · " + n(p => !p.ll) + " still to verify"],
    ["Licensed photos", n(p => p.img) + " of " + P.length],
    ["Opening info", n(p => p.av && p.av.status === "verified") + " verified · " + n(p => p.av && p.av.status === "partial") + " partly · " + n(p => !p.av || p.av.status === "unverified") + " not yet"],
    ["Transport info", n(p => p.t || (p.ot && p.ot.acc) || Object.values(D.fromt).some(f => f[p.id]) || p.kind === "station") + " with checked times or access"],
    ["Searchable", P.length + " (every place, alias and event)"],
    ["On the map", n(p => p.ll)],
    ["Queue: places, food, stays, events (next batch)", REP.queues ? REP.queues.next + " (" + ["food place", "place or experience", "accommodation", "seasonal event"].map(k => (REP.counts[k] || 0) + " " + k).join(" · ") + ")" : ""],
    ["Queue: stations and transport (managed separately, not counted above)", REP.queues ? REP.queues.transport : ""],
    ["Our Take written", REP.ourtake ? REP.ourtake.with_ + " of " + REP.ourtake.total + " places (the rest show facts only, marked as such)" : ""],
  ];
  const tbl = (rows, cols) => `<div class="tblw"><table class="tbl"><tr>${cols.map(c => `<th>${c}</th>`).join("")}</tr>${rows.join("")}</table></div>`;
  const oldRows = REP.old.map(o => `<tr><td>${esc(o.name)}</td><td><span class="cls ${o.cls.replace(/\W/g, "")}">${esc(o.cls)}</span></td><td>${esc(o.note || "")}</td><td>${o.guides}</td><td>${o.mentions}</td></tr>`);
  const queue = REP.cands.filter(c => ["food place", "place or experience", "seasonal event", "accommodation"].includes(c.cls)).sort((a, b) => b.guides - a.guides || b.mentions - a.mentions);
  const gaps = [
    ["Breakfast nearby", "Only 2 places (Sankaku Market 6:00, Takinami 7:00). No café or bakery checked near Otaru Station."],
    ["Walking distance", "Distances are straight lines; walking times from the station aren't in our guides (only “about 10 minutes downhill to the canal”)."],
    ["Children", "Aquarium, Music Box Museum and LeTAO only. No indoor play area or snow play inside Otaru checked."],
    ["This afternoon", "Good coverage for winter; summer timings are only a note (“shift everything two to three hours later”)."],
    ["After sunset", "Canal, cruise and Tenguyama are covered; Tenguyama access from the station (bus) isn't in our guide."],
    ["Closed today", `Exact for ${P.filter(p => p.area === "Otaru" && p.av && p.av.status === "verified").length} of ${P.filter(p => p.area === "Otaru").length} Otaru places. Not verified: ${P.filter(p => p.area === "Otaru" && p.av && p.av.status === "unverified").map(p => p.n).join(", ") || "none"}; locations still to verify: ${P.filter(p => p.area === "Otaru" && !p.ll).map(p => p.n).join(", ") || "none"}.`],
    ["Booking", "Canal cruise, Nikka tour and Isezushi covered. Canal cruise New Year closure start date not given."],
    ["Back to Sapporo", "Sample evening times and last train are covered; a regular daytime frequency isn't."],
    ["Combine", "Yoichi (30 min) and the aquarium (20 min) have checked times; Shakotan and Niseko from Otaru don't."],
    ["Stays", "3 hotels with location only; no prices or check-in details."],
  ];
  V().innerHTML = `<div class="pad narrow"><span class="kick red">Live data report</span><h1>Hokkaido place database</h1><p class="loc">Generated from the same data the site uses. Updated ${fmtD(TODAY)} ${TODAY.getFullYear()}.</p></div>
  <div class="narrow">${tbl(M.map(([k, v]) => `<tr><td>${esc(k)}</td><td><b>${esc(String(v))}</b></td></tr>`), ["Measure", "Now"])}
  ${REP.hol ? `<div class="grp">New Year audit (${fmtD(day0(REP.hol.window[0]))} – ${fmtD(day0(REP.hol.window[1]))}), checked ${fmtD(day0(REP.hol.checked))}</div><p class="note p0"><b>Why BOJ Otaru was missed:</b> ${esc(REP.hol.rootcause)}</p>
  <div class="legend">${["open", "usual", "check", "closed", "likely", "unknown", "na"].map(k => `<span class="date ${{ open: "now", usual: "usual", check: "chk", closed: "off", likely: "off", unknown: "unv", na: "" }[k]}">${DS_LABEL[k]}</span>`).join("")}</div>
  ${tbl(Object.entries(REP.hol.by).sort((a, b) => b[1] - a[1]).map(([k, v]) => `<tr><td>${esc(k)}</td><td><b>${v}</b></td></tr>`).concat([`<tr><td>Opening hours don't apply (streets, parks, stations, towns, hotels)</td><td><b>${REP.hol.na}</b></td></tr>`, `<tr><td>Events (organiser's dates)</td><td><b>${REP.hol.events}</b></td></tr>`]), ["Facilities (" + REP.hol.facilities + ")", "Count"])}
  <details class="all"><summary>Every facility and what we found</summary>${tbl(REP.hol.rows.map(r => `<tr><td><a class="lnk" href="#/place/${r[0]}">${esc(r[1])}</a></td><td>${esc(r[2])}</td><td>${esc(r[3])}</td><td>${esc(r[4])}</td></tr>`), ["Place", "Area", "Status", "What we found"])}</details>
  <p class="note p0">Official pages read this round: ${REP.hol.official.map(o => `<a class="lnk" href="${esc(o[2])}" target="_blank" rel="noopener">${esc(o[1])}</a>`).join(" · ")}</p>` : ""}
  ${REP.food ? `<div class="grp">Restaurant records (${REP.food.n}: ${REP.food.sapporo} Sapporo, ${REP.food.hakodate} Hakodate)</div><p class="note p0">How many records have each attribute. Missing ones are left empty, never guessed.</p>${tbl(REP.food.fields.map(([k, v]) => `<tr><td>${esc(k)}</td><td><b>${v}</b> / ${REP.food.n}</td></tr>`), ["Attribute", "Records"])}<p class="note p0">Try: <a class="lnk" href="#/search?q=breakfast%20near%20Sapporo%20Station">breakfast near Sapporo Station</a> · <a class="lnk" href="#/search?q=late-night%20ramen%20in%20Susukino">late-night ramen in Susukino</a> · <a class="lnk" href="#/search?q=restaurants%20open%20on%20New%20Year's%20Day">open on New Year's Day</a> · <a class="lnk" href="#/search?q=family-friendly%20restaurants">family-friendly restaurants</a></p>` : ""}
  ${REP.hakodate ? `<div class="grp">Hakodate (${REP.hakodate.n} places, ${REP.hakodate.new} new)</div>${tbl(REP.hakodate.gaps.map(g => `<tr><td>${esc(g[0])}</td><td>${esc(g[1])}</td></tr>`), ["Gap", "What's missing"])}<p class="note p0"><a class="lnk" href="#/dest/hakodate">Hakodate city guide</a></p>` : ""}
  ${REP.audit ? `<div class="grp">Noise audit: ${REP.audit.n} of ${REP.audit.of} rejected names (~10%) re-checked by hand</div><p class="note p0"><b>${REP.audit.fn.length} false negatives</b> (${Math.round(REP.audit.fn.length / REP.audit.n * 100)}%). Causes: ${esc(REP.audit.causes.join(" · "))}. Fix: ${esc(REP.audit.fix)}</p>${tbl(REP.audit.fn.map(f => `<tr><td>${esc(f[0])}</td><td>${esc(f[1])}</td><td>${esc(f[2])}</td></tr>`), ["Name", "Rejected as", "Should be"])}<details class="all"><summary>The ${REP.audit.ok.length} correctly rejected</summary>${tbl(REP.audit.ok.map(f => `<tr><td>${esc(f[0])}</td><td>${esc(f[1])}</td></tr>`), ["Name", "Reason"])}</details>` : ""}
  <div class="grp">Classification of all ${REP.cands.length} extracted names</div>${tbl(Object.entries(REP.counts).sort((a, b) => b[1] - a[1]).map(([k, v]) => `<tr><td>${esc(k)}</td><td><b>${v}</b></td></tr>`), ["Class", "Names"])}
  <div class="grp">The 103 candidates from the V2.1 audit</div><p class="note p0">${Object.entries(REP.oldcounts).map(([k, v]) => v + " " + k).join(" · ")}</p>
  <details class="all"><summary>Show all 103 with their class</summary>${tbl(oldRows, ["Name", "Class", "Note", "Guides", "Mentions"])}</details>
  <div class="grp">Otaru test: what a visitor at Otaru Station can answer</div>${tbl(gaps.map(g => `<tr><td>${esc(g[0])}</td><td>${esc(g[1])}</td></tr>`), ["Question", "Gap"])}
  <p class="note p0">See it working: <a class="lnk" href="#/dest/otaru">Otaru city guide</a></p>
  <div class="grp">Next batch to verify (${queue.length}), most mentioned first</div><p class="note p0">Why ${queue.length} and not ${queue.length + (REP.counts["station or transport"] || 0)}: the ${REP.counts["station or transport"] || 0} station and transport names are a separate queue (below).</p><details class="all"><summary>Show the queue</summary>${tbl(queue.map(c => `<tr><td>${esc(c.name)}</td><td>${esc(c.cls)}</td><td>${c.guides}</td><td>${esc(c.g)}</td></tr>`), ["Name", "Class", "Guides", "First guide"])}</details>
  <div class="grp">Stations and transport queue (${REP.counts["station or transport"] || 0})</div><details class="all"><summary>Show the transport queue</summary>${tbl(REP.cands.filter(c => c.cls === "station or transport").sort((a, b) => b.guides - a.guides).map(c => `<tr><td>${esc(c.name)}</td><td>${c.guides}</td><td>${esc(c.g)}</td></tr>`), ["Name", "Guides", "First guide"])}</details></div>`;
}
function notFound() {   /* audit 25 Dec (S138): a mistyped place link no longer dead-ends: search box + the region's best-known places */
  const RC = REGIONS[RGN] || {}; const ps = (RC.worth || []).map(i => PL[i]).filter(p => p && p.img && p.region === RGN && (!evInfo(p) || evInfo(p).st !== "past")).slice(0, 6);
  V().innerHTML = `<div><div class="empty">We couldn't find that page. <a class="lnk" href="#/">Back to Discover</a></div>
  <form class="hsearch" onsubmit="event.preventDefault();location.hash='#/search?q='+encodeURIComponent(this.q.value)">${SV(IC.search || IC.pin, 18)}<input name="q" placeholder="Search ${esc(RC.name || "Japan")}" aria-label="Search"><button>Search</button></form>
  ${ps.length ? `<section class="sec hsec h15"><div class="sh2"><h2>Things to do in ${esc(RC.name)}</h2><p class="hsub">The places most visitors to ${esc(RC.name)} pick first. Tap one to read about it.</p></div><div class="mgrid">${ps.map(p => mcard(p)).join("")}</div></section>` : ""}</div>` }

// ---------- MAPS: clustered points; MapLibre places the labels so they never collide ----------
const STYLE = "https://tiles.openfreemap.org/styles/liberty";
const FONT = ["Noto Sans Bold"], FONT_R = ["Noto Sans Regular"];
function pinLabel(p, from) { if (!from) return p.t ? fmtMin(p.t) + " from " + RC.city : ""; const t = timeFrom(p, from); return t ? fmtMin(t[0]) + " away" : fmtKm(km(startLL(from), p.ll)) + " away" }
const fc = (ps, from) => ({ type: "FeatureCollection", features: ps.filter(p => p.ll).map((p, i) => ({ type: "Feature", id: i + 1, geometry: { type: "Point", coordinates: [p.ll[1], p.ll[0]] }, properties: { id: p.id, n: p.n.replace(/ \(.*\)/, ""), lab: pinLabel(p, from), c: TYCOL[p.ty], sv: isSaved("places", p.id) ? 1 : 0 } })) });
function addPlaceLayers(map, ps, opts = {}) {
  map.addSource("pl", { type: "geojson", data: fc(ps, opts.from), cluster: true, clusterRadius: 46, clusterMaxZoom: 12 });
  map.addSource("sel", { type: "geojson", data: fc([], opts.from) });
  map.addLayer({ id: "cl", type: "circle", source: "pl", filter: ["has", "point_count"], paint: { "circle-color": "#17202A", "circle-radius": ["step", ["get", "point_count"], 15, 5, 19, 10, 23], "circle-stroke-color": "#fff", "circle-stroke-width": 3 } });
  map.addLayer({ id: "cl-n", type: "symbol", source: "pl", filter: ["has", "point_count"], layout: { "text-field": ["get", "point_count_abbreviated"], "text-font": FONT, "text-size": 13, "text-allow-overlap": true }, paint: { "text-color": "#fff" } });
  map.addLayer({ id: "pt", type: "circle", source: "pl", filter: ["!", ["has", "point_count"]], paint: { "circle-color": ["get", "c"], "circle-radius": 8, "circle-stroke-color": ["case", ["==", ["get", "sv"], 1], "#E0A100", "#fff"], "circle-stroke-width": ["case", ["==", ["get", "sv"], 1], 3.5, 2.5] } });
  map.addLayer({ id: "pt-l", type: "symbol", source: "pl", filter: ["!", ["has", "point_count"]], layout: { "text-field": ["format", ["get", "n"], { "font-scale": 1 }, "\n", {}, ["get", "lab"], { "font-scale": 0.84, "text-font": ["literal", FONT_R] }], "text-font": FONT, "text-size": 12.5, "text-variable-anchor": ["left", "right", "top", "bottom"], "text-radial-offset": 0.95, "text-justify": "auto", "text-max-width": 11, "text-padding": 3, "text-optional": true }, paint: { "text-color": "#17202A", "text-halo-color": "#fff", "text-halo-width": 1.8 } });
  map.addLayer({ id: "sel-c", type: "circle", source: "sel", paint: { "circle-color": ["get", "c"], "circle-radius": 12, "circle-stroke-color": "#C8102E", "circle-stroke-width": 4 } });
  map.addLayer({ id: "sel-l", type: "symbol", source: "sel", layout: { "text-field": ["get", "n"], "text-font": FONT, "text-size": 14.5, "text-variable-anchor": ["left", "right", "top", "bottom"], "text-radial-offset": 1.3, "text-allow-overlap": true, "text-ignore-placement": true, "text-max-width": 12 }, paint: { "text-color": "#C8102E", "text-halo-color": "#fff", "text-halo-width": 2.4 } });
  map.on("click", "cl", async e => { const f = e.features[0]; const z = await map.getSource("pl").getClusterExpansionZoom(f.properties.cluster_id); map.easeTo({ center: f.geometry.coordinates, zoom: z + 0.3 }) });
  const pickF = e => { const id = e.features[0].properties.id; opts.onPick ? opts.onPick(PL[id]) : (location.hash = "#/place/" + id) };
  map.on("click", "pt", pickF); map.on("click", "pt-l", pickF); map.on("click", "sel-c", pickF);
  ["cl", "pt", "pt-l", "sel-c"].forEach(l => { map.on("mouseenter", l, () => map.getCanvas().style.cursor = "pointer"); map.on("mouseleave", l, () => map.getCanvas().style.cursor = "") });
}
const selectOn = (map, p, from) => { const s = map.getSource("sel"); s && s.setData(fc(p ? [p] : [], from)) };
function fit(map, ps, from, pad) { const pts = ps.filter(p => p.ll).map(p => p.ll); if (from) pts.push(startLL(from)); if (!pts.length) return; const b = new maplibregl.LngLatBounds(); pts.forEach(l => b.extend([l[1], l[0]])); map.fitBounds(b, { padding: pad || 50, maxZoom: 13, duration: 0 }) }
function stationPin(map, id) { const el = document.createElement("div"); el.className = "stpin"; el.innerHTML = `${SV(IC.station, 14)}<span>${esc(cityName(id))}</span>`; new maplibregl.Marker({ element: el, anchor: "bottom" }).setLngLat([startLL(id)[1], startLL(id)[0]]).addTo(map) }
function miniMap(elId, ps, from) {
  const el = document.getElementById(elId); if (!el || !window.maplibregl) return;
  const m = new maplibregl.Map({ container: el, style: STYLE, center: [141.35, 43.06], zoom: 6, interactive: false, attributionControl: { compact: true } });
  m.on("load", () => { addPlaceLayers(m, ps, { from }); if (from) stationPin(m, from); fit(m, ps, from, 30) });
  return m;
}
function circle(c, r) { const pts = []; for (let i = 0; i <= 64; i++) { const a = i / 64 * 2 * Math.PI; pts.push([c[1] + r / (111.32 * Math.cos(c[0] * Math.PI / 180)) * Math.cos(a), c[0] + r / 110.57 * Math.sin(a)]) } return { type: "Feature", geometry: { type: "Polygon", coordinates: [pts] } } }
function mapPage() {
  const q = qs(); const T = trip(); let ctx = D.places.concat(D.fg || [], q.get("ty") === "food" ? (D.rest || []).filter(p => p.ll) : []).filter(p => p.ll && p.kind !== "station" && !(p.av && p.av.kind === "event" && evInfo(p) && evInfo(p).st === "past")), extra = [], title = "All places", center = null, from = q.get("from") || null, summary = "", fitTo = null;
  if (q.get("c")) { const c = COL(q.get("c")); ctx = colPlaces(c); if (q.get("s")) ctx = ctx.filter(p => p.tags.includes(q.get("s")) || p.ty === q.get("s")); title = c.t }
  else if (q.get("saved")) { ctx = saved().places.map(i => PL[i]).filter(p => p && p.ll); title = "My saved places" }
  else if (q.get("g")) { ctx = D.places.filter(p => p.mentions.some(m => m[0] === q.get("g"))); title = shortT(q.get("g")) }
  else if (q.get("ex")) { const e = new URLSearchParams(q.get("ex")); const o = exOpts(e); const res = exploreResults(o); ctx = [...res.ok, ...res.day].map(x => x[0]); extra = []; from = o.from || RC.hub; summary = exSummary(o); title = ctx.length ? "Fits your time" : "Nothing fits yet"; if (!ctx.length) { ctx = res.near.map(x => x[0]); title = "Close to " + cityName(from) + " · time not checked" } }
  else if (!q.get("p") && (from || T.st)) { from = from || T.st; const near = ctx.filter(p => km(startLL(from), p.ll) <= 60); fitTo = near.length >= 2 ? near : null; title = "Around " + cityName(from) }
  if (q.get("p")) { center = PL[q.get("p")]; title = "Around " + center.n }
  const ty = q.get("ty") || ""; const showU = q.get("u") === "1";
  const list0 = (showU ? ctx.concat(extra) : ctx); const list = ty ? list0.filter(p => p.ty === ty) : list0;
  V().innerHTML = `<div class="mapwrap"><div id="map"></div><div class="mapbar" id="mapbar">${summary ? `<div class="sumbar onmap"><span>${SV(IC.pin, 15)} ${esc(summary)}</span><a href="#/explore?${esc(q.get("ex"))}">Edit</a></div>` : ""}<div class="chips"><span class="ctitle">${esc(title)}</span>${Object.keys(TYNAME).filter(t => list0.some(p => p.ty === t)).map(t => `<button data-ty="${t}" class="${ty === t ? "on" : ""}"><i class="dot" style="background:${TYCOL[t]}"></i>${TYNAME[t]}</button>`).join("")}${extra.length ? `<button class="${showU ? "on" : ""}" data-u="1">${showU ? "Hide" : "Show"} ${extra.length} with unverified times</button>` : ""}</div></div>
   <button class="areabtn hidden" id="area">Search this area</button><div class="mapcards" id="mc"><button class="handle" id="handle" aria-label="Show or hide the list"><i></i></button><div class="mclist" id="mcards"></div></div></div>`;
  $$("[data-ty]").forEach(b => b.onclick = () => { const n = qs(); if (b.dataset.ty === ty) n.delete("ty"); else n.set("ty", b.dataset.ty); location.hash = "#/map?" + n.toString() });
  $$("[data-u]").forEach(b => b.onclick = () => { const n = qs(); showU ? n.delete("u") : n.set("u", "1"); location.hash = "#/map?" + n.toString() });
  $("#handle").onclick = () => $("#mc").classList.toggle("down");
  MAP && MAP.remove(); const map = MAP = new maplibregl.Map({ container: "map", style: STYLE, center: [141.6, 43.2], zoom: 6.3, attributionControl: { compact: true } });
  map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");
  const pick = (p, fly) => { selectOn(map, p, from); $$(".mclist .pc").forEach(e => e.classList.toggle("hl", e.dataset.id === p.id)); $("#mc").classList.remove("down"); const c = document.getElementById("mc-" + p.id); c && c.scrollIntoView({ behavior: "smooth", inline: "start", block: "nearest" }); if (fly) map.flyTo({ center: [p.ll[1], p.ll[0]], zoom: Math.max(map.getZoom(), 12) }) };
  const showCards = ps => { $("#mcards").innerHTML = ps.map(p => `<div id="mc-${p.id}" class="mcw">${card(p, from, true)}</div>`).join("") || `<div class="pc empty">Nothing from our guides in this area yet.</div>`; ps.forEach(p => { const e = document.getElementById("mc-" + p.id); e && (e.onclick = ev => { if (ev.target.closest("a,button")) return; pick(p, true) }) }) };
  const pad = () => { const mb = $("#mapbar").offsetHeight; return WIDE() ? { top: mb + 40, bottom: 50, left: 60, right: 170 } : { top: mb + 30, bottom: 280, left: 40, right: 110 } };
  $("#area").style.top = ($("#mapbar").offsetHeight + 18) + "px";
  map.on("load", () => {
    const all = center ? D.places.filter(p => p.ll && p.kind !== "station") : list; addPlaceLayers(map, all, { onPick: p => pick(p), from }); if (from) stationPin(map, from);
    if (center) {
      const draw = r => { const src = map.getSource("rad"); const f = circle(center.ll, r); src ? src.setData(f) : (map.addSource("rad", { type: "geojson", data: f }), map.addLayer({ id: "rad", type: "fill", source: "rad", paint: { "fill-color": "#C8102E", "fill-opacity": .06 } }, "cl"), map.addLayer({ id: "radl", type: "line", source: "rad", paint: { "line-color": "#C8102E", "line-width": 1.5, "line-dasharray": [2, 2] } }, "cl"));
        const inR = D.places.filter(p => p.ll && p.kind !== "station" && km(center.ll, p.ll) <= r && (!ty || p.ty === ty)).sort((a, b) => km(center.ll, a.ll) - km(center.ll, b.ll)); showCards(inR);
        const b = new maplibregl.LngLatBounds(); f.geometry.coordinates[0].forEach(c => b.extend(c)); map.fitBounds(b, { padding: pad(), duration: 400 }); $$("[data-r]").forEach(x => x.classList.toggle("on", +x.dataset.r === r)) };
      $(".mapbar .chips").innerHTML = `<span class="ctitle">What's around ${esc(center.n)}?</span>` + [0.5, 1, 3, 5, 10].map(r => `<button data-r="${r}">${r < 1 ? "500 m" : r + " km"}</button>`).join("") + `<span class="ctitle soft">straight line</span>`;
      $$("[data-r]").forEach(x => x.onclick = () => draw(+x.dataset.r)); draw(ty ? 3 : 5); selectOn(map, center, from);
    } else { fit(map, fitTo || list, from, pad()); showCards(fitTo ? fitTo.concat(list.filter(p => !fitTo.includes(p))) : list) }
    setTimeout(() => map.on("moveend", () => $("#area").classList.remove("hidden")), 600);
  });
  $("#area").onclick = () => { const b = map.getBounds(); const vis = (center ? D.places.filter(p => p.ll) : list).filter(p => b.contains([p.ll[1], p.ll[0]])); showCards(vis); $("#area").classList.add("hidden"); toast(vis.length + " places in this area") };
}

// ---------- navigation ----------
const NAVS = { A: [["#/", IC.spark, "Discover"], ["#/dest", '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>', "Destinations"], ["#/explore", IC.pin, "Explore"], ["#/plan", LISTP, "Plan"], ["#/saved", HEARTP, "Saved"]],
  B: [["#/", IC.spark, "Discover"], ["#/explore", IC.pin, "Explore"], ["#/map", IC.map, "Map"], ["#/saved", HEARTP, "Saved"], ["#/guides", LISTP, "Guides"]] };
function nav() { const v = store.get("nav2", "B"); const h = location.hash || "#/"; const on = u => (u === "#/" ? h === "#/" || h === "" : h.startsWith(u)); $("#bottom").innerHTML = NAVS[v].map(([u, i, n]) => `<a href="${u}" class="${on(u) ? "on" : ""}">${SV(i, 21)}${n}</a>`).join(""); $("#topnav").innerHTML = NAVS.B.map(([u, i, n]) => `<a href="${u}" class="${on(u) ? "on" : ""}">${n}</a>`).join("") }
$("#tripBtn").onclick = () => location.hash = "#/trip";
$("#openSearch").onclick = () => location.hash = "#/search";
$("#demoBtn").onclick = () => { const d = $("#demo"); d.classList.toggle("hidden"); d.innerHTML = `<h3>Try the journeys (v2.1)</h3>
 <a class="j" href="#/trip" onclick="hideDemo()"><b>0 · Tell us your trip</b>Station, dates, who, car: every page then follows it</a>
 <a class="j" href="#/" onclick="hideDemo()"><b>A · No destination in mind</b>Story at the top, Inspire me, Where are you staying?</a>
 <a class="j" href="#/explore?from=st-sapporo&time=360&how=transit&when=today&go=1" onclick="hideDemo()"><b>B · Sapporo Station, today, half a day, no car</b>Comfortable / tight / not checked, then Map</a>
 <a class="j" href="#/c/reel-otaru" onclick="hideDemo()"><b>C · From an Instagram Reel</b>Otaru Reel → map → what's around</a>
 <a class="j" href="#/saved" onclick="hideDemo()"><b>D · Coming back</b>My Japan → map → Build around a place</a>
 <a class="j" href="#/search" onclick="hideDemo()"><b>E · Search</b>Try the examples: airport, food, day trips from Otaru</a>
 <a class="j" href="#/plan?d=hokkaido" onclick="hideDemo()"><b>Plan as an adviser</b>Hokkaido, step by step</a>
 <p class="note p0">Bottom navigation: version ${store.get("nav2", "B")} · <a class="lnk" href="javascript:void(0)" onclick="store.set('nav2',store.get('nav2','B')==='A'?'B':'A');nav();hideDemo();toast('Navigation version '+store.get('nav2','B'))">switch to ${store.get("nav2", "B") === "A" ? "B" : "A"}</a></p>
 <button class="go" onclick="hideDemo()">Close</button>` };
window.hideDemo = () => $("#demo").classList.add("hidden");

// ---------- ANALYTICS (GA4 tag is added by the site build; team visits excluded via ?team=1) ----------

// ---------- REGIONS (v3, 17 Dec 2026): Hokkaido, Osaka, Tokyo; Kyoto added 18 Dec ----------
const TAGF = (...t) => p => t.some(x => p.tags.includes(x));
const COLS_OS = [
  { id: "lights", t: "Winter Lights", kick: "Osaka this winter", s: "Free light-ups and the castle after dark", f: TAGF("illumination", "xmas"), img: "nakanoshima-lights" },
  { id: "eat", t: "Food Experiences", s: "Markets, food streets and a guided food night", f: p => p.ty === "food" || p.tags.includes("food") && p.ty !== "station", img: "kuromon" },
  { id: "local", t: "Osaka Beyond Dotonbori", s: "Markets, shopping streets and shrines where Osaka actually lives", f: p => p.id !== "dotonbori" && (p.tags.includes("local") || p.tags.includes("market") || ["Tenma", "Kitahama", "Sumiyoshi"].includes(p.area)) && p.ty !== "station", img: "tenjinbashisuji" },
  { id: "views", t: "Views & Night", s: "Rooftops, towers and the city lit up", f: TAGF("views"), img: "umeda-sky" },
  { id: "kids", t: "Travel with Kids", s: "Aquariums, cup noodles and planes", f: TAGF("kids"), img: "kaiyukan" },
  { id: "rainy", t: "Rainy-Day Osaka", s: "Indoors and still worth it", f: TAGF("rainy", "indoor"), img: "cup-noodles" },
  { id: "free", t: "Free Things to Do", s: "Parks, shrines, markets and lights", f: TAGF("free"), img: "osaka-castle" },
  { id: "markets", t: "Markets & Shopping Streets", s: "Where Osaka shops for dinner", f: TAGF("market", "shopping"), img: "kizu-market" },
  { id: "daytrip", t: "Escape the City", kick: "Half a day out", s: "Waterfalls, valleys and castles by train", f: p => p.tags.includes("daytrip") || isDay(p), img: "minoh-falls" },
  { id: "sakura", t: "Cherry Blossom", s: "Where to go in early April", f: TAGF("sakura"), img: "kema-sakura" },
];
const COLS_TK = [
  { id: "lights", t: "Winter Lights", kick: "Tokyo this winter", s: "Free light-ups on winter evenings", f: TAGF("illumination", "xmas"), img: "ao-no-dokutsu" },
  { id: "eat", t: "Food Experiences", s: "Markets, monjayaki, old Edo dishes and sweets", f: p => p.ty === "food" || p.tags.includes("food") && p.ty !== "station", img: "tsukiji" },
  { id: "local", t: "A Different Side of Tokyo", s: "Old shopping streets, temple markets and quiet gardens", f: p => p.tags.includes("local") || ["Yanaka", "Kiyosumi", "Monzen-Nakacho", "Ningyocho", "Togoshi", "Tsukishima", "Ryogoku"].includes(p.area), img: "yanaka-ginza" },
  { id: "views", t: "Views & Night", s: "Towers, rooftops and the crossing", f: TAGF("views"), img: "shibuya-sky" },
  { id: "temples", t: "Temples & Shrines", s: "Old Tokyo, morning and night", f: TAGF("temple"), img: "sensoji" },
  { id: "kids", t: "Travel with Kids", s: "Zoo, dinosaurs, aquariums and digital art", f: TAGF("kids"), img: "ueno-zoo" },
  { id: "rainy", t: "Rainy-Day Tokyo", s: "Indoors and still worth it", f: TAGF("rainy", "indoor"), img: "teamlab-borderless" },
  { id: "free", t: "Free Things to Do", s: "Shrines, gardens, views and lights", f: TAGF("free"), img: "meiji-jingu" },
  { id: "daytrip", t: "Day Trips from Tokyo", kick: "One more day", s: "Fuji, Kamakura, Hakone, Nikko and more", f: p => p.tags.includes("daytrip") || isDay(p), img: "chureito" },
  { id: "sakura", t: "Cherry Blossom", s: "Where to go in late March", f: TAGF("sakura"), img: "chidorigafuchi" },
];
const COLS_KY = [
  { id: "temples", t: "Temples & Gardens", s: "Golden and silver pavilions, Zen gardens and the torii mountain", f: TAGF("temple", "garden"), img: "kinkakuji" },
  { id: "quiet", t: "Kyoto Without the Crowds", kick: "Go early, go north", s: "Villa gardens, rock gardens and hill temples", f: TAGF("quiet"), img: "okochi-sanso" },
  { id: "eat", t: "Food & Tea Experiences", s: "Sake tasting, gyokuro you eat and Nishiki Market", f: p => p.ty === "food" || p.tags.includes("food") || p.tags.includes("tea"), img: "nishiki-market" },
  { id: "local", t: "Local Kyoto", s: "Temple markets, Gion's streets and the food market", f: TAGF("local", "market"), img: "gion" },
  { id: "kids", t: "Travel with Kids", s: "Easy temple walks and a show with children's tickets", f: TAGF("kids"), img: "byodoin" },
  { id: "rainy", t: "Rainy-Day Kyoto", s: "Palace corridors, sake and tea, under a roof", f: TAGF("rainy", "indoor"), img: "nijo-castle" },
  { id: "free", t: "Free Things to Do", s: "Torii, bamboo, canal walks and markets", f: TAGF("free"), img: "fushimi-inari" },
  { id: "dec", t: "Kyoto This Winter", kick: "Kyoto this winter", s: "The year's last markets, temple bells and snowy shrine steps", f: p => ["toji-market", "kitano-tenmangu", "joya-no-kane", "kurama-kibune"].includes(p.id), img: "kitano-tenmangu" },
  { id: "daytrip", t: "Day Trips from Kyoto", kick: "Half a day out", s: "Uji's tea, Ohara, Kurama to Kibune and Amanohashidate", f: p => p.tags.includes("daytrip") || isDay(p), img: "byodoin" },
  { id: "sakura", t: "Cherry Blossom", s: "Late March to mid April, by station", f: TAGF("sakura"), img: "philosophers-path" },
  { id: "autumn", t: "Autumn Leaves", s: "Mid-November to early December", f: TAGF("autumn"), img: "komyo-ji" },
];
const COLS_FK = [
  { id: "eat", t: "Food Experiences", s: "Yatai street stalls and seaside oyster huts", f: p => p.ty === "food" || p.tags.includes("food"), img: "fukuoka-yatai" },
  { id: "daytrip", t: "Day Trips from Fukuoka", kick: "A day out", s: "Dazaifu, Yanagawa, Nagasaki, Yufuin and Beppu", f: p => p.tags.includes("daytrip") || isDay(p), img: "dazaifu-tenmangu" },
  { id: "onsen", t: "Hot Springs", s: "Yufuin and Beppu", f: TAGF("onsen"), img: "beppu-hells" },
  { id: "kids", t: "Travel with Kids", s: "teamLab, Marine World and an island park", f: TAGF("kids", "family"), img: "teamlab-forest-fukuoka" },
  { id: "rainy", t: "Rainy-Day Fukuoka", s: "Museums, crafts, teamLab and an aquarium", f: TAGF("rainy", "indoor"), img: "kyushu-national-museum" },
  { id: "free", t: "Free Things to Do", s: "Shrines and town walks", f: TAGF("free"), img: "dazaifu-tenmangu" },
];
const COLS_OK = [
  { id: "sea", t: "Islands, Boats and Whales", s: "The Kerama Islands and winter whale watching", f: TAGF("island", "boat", "whales"), img: "kerama-islands" },
  { id: "daytrip", t: "Day Trips from Naha", kick: "A day out", s: "Churaumi Aquarium, the south and the islands", f: p => p.tags.includes("daytrip") || isDay(p), img: "churaumi-aquarium" },
  { id: "history", t: "Ryukyu History", s: "Shuri Castle and the Battle of Okinawa memorials", f: TAGF("castle", "history", "memorial"), img: "shuri-castle" },
  { id: "kids", t: "Travel with Kids", s: "Whale sharks and a cave", f: TAGF("kids", "family"), img: "churaumi-aquarium" },
  { id: "rainy", t: "Rainy-Day Okinawa", s: "Things to do under a roof", f: TAGF("rainy", "indoor"), img: "churaumi-aquarium" },
  { id: "eat", t: "Food Experiences", s: "Naha's market and Okinawan food", f: p => p.ty === "food" || p.tags.includes("food"), img: "makishi-market" },
];
const COLS_NG = [
  { id: "kids", t: "Travel with Kids", s: "Ghibli Park, LEGOLAND, an orca and real trains", f: TAGF("kids", "family"), img: "ghibli-park" },
  { id: "history", t: "Castles and History", s: "Nagoya Castle, Atsuta Shrine and Inuyama's original keep", f: TAGF("castle", "history"), img: "nagoya-castle" },
  { id: "rainy", t: "Rainy-Day Nagoya", s: "Toyota museums, trains, an aquarium and covered arcades", f: TAGF("rainy", "indoor"), img: "nagoya-castle" },
  { id: "daytrip", t: "Day Trips from Nagoya", kick: "A day out", s: "Ghibli Park, Takayama, Inuyama Castle and Nabana no Sato's lights", f: p => p.tags.includes("daytrip") || isDay(p), img: "takayama-day-trip" },
  { id: "eat", t: "Food Experiences", s: "Morning service, Osu's snack stalls and the station food hall", f: p => p.ty === "food" || p.tags.includes("food"), img: "nagoya-morning-service" },
];
const REGIONS = {
  hokkaido: { name: "Hokkaido", city: "Sapporo", hub: "st-sapporo", heroG: "otaru-from-sapporo-half-day-or-overnight", cityAreas: ["Sapporo"], walkKm: 2.5,
    get START() { return START_HK }, get AREAS() { return AREAS_HK }, get AREA_OF() { return AREA_OF_HK }, get COLS() { return COLS_HK }, get SUBS() { return SUBS_HK }, get STEPS() { return STEPS_HK }, get HUBS() { return HUBS_HK },
    hero: { t: "Discover Hokkaido", s: "Snowy canal towns, steaming onsen valleys, drift ice and flower hills in summer.", cta: "Explore Hokkaido", img: "img/hero-hokkaido.jpg", imgM: "img/hero-hokkaido-m.jpg", credit: "Photo: Pexels (snow on Otaru Canal)", pos: "50% 55%" },
    stories: [{ c: "nocar", kick: "Hokkaido by train", t: "Hokkaido Without a Car", s: () => `${colPlaces(COL("nocar")).length} day trips from Sapporo by train and bus.`, p: "otaru-canal" },
      { c: "snow-no-ski", kick: "This winter", t: "Snow Without Skiing", s: () => `${colPlaces(COL("snow-no-ski")).length} winter experiences beyond the slopes.`, p: "asahiyama-zoo", months: [12, 1, 2, 3] },
      { c: "unreal", kick: "Beyond the ordinary", t: "Japan That Feels Unreal", s: () => `${colPlaces(COL("unreal")).length} places that don't look real.`, p: "blue-pond" }],
    feel: ["relax", "snow-no-ski", "nature", "eat", "views", "kids", "special"], beyond: ["beyond", "unreal"],
    intents: [["#/guides", "First time in Hokkaido"], ["#/c/nocar", "Without a car"], ["#/c/oneday", "Only one day"], ["#/explore?time=180&when=today", "A few hours free today"]],
    stSub: "Pick your city and see what's within 30, 60 or 120 minutes.", planSub: "When to go · How many days · Where to stay · From the airport · Car or not · Which pass · What to book",
    worth: ["abashiri-aurora","jigokudani","otaru-snow-light","blue-pond","tomamu-ice","snowmobile-land","shikotsu-ice","nikka-yoichi","sounkyo-ice","taisetsu-dam-lake","wakasagi-barato","airport-onsen"], tryQ: ["snow experiences without skiing", "Hokkaido without a car", "day trips from Sapporo", "onsen towns", "drift ice", "Hokkaido with kids", "half day from Otaru", "seafood breakfast near Sapporo Station"],
    first: ["sapporo-winter-things-i-wish-i-knew", "hokkaido-winter-3-5-or-7-days", "new-chitose-airport-to-sapporo", "sapporo-where-to-stay-first-trip", "hokkaido-without-a-car-in-winter"] },
  osaka: { name: "Osaka", city: "Osaka Station", hub: "st-osaka", heroG: "osaka-castle-inside-or-just-the-park", cityAreas: [], walkKm: 2, beta: true,
    START: { "st-osaka": "Osaka / Umeda", "st-namba": "Namba", "st-shinosaka": "Shin-Osaka", "st-tennoji": "Tennoji" },
    AREAS: { "": "All of Osaka", kita: "Umeda & Kita", minami: "Namba & Minami", castle: "Castle, Tenma & Kitahama", south: "Tennoji & south", bay: "Bay area & USJ", out: "Day trips" },
    AREA_OF: p => ({ Umeda: "kita", "Shin-Osaka": "kita", Nakanoshima: "kita", Namba: "minami", "Osaka Castle": "castle", Tenma: "castle", Kitahama: "castle", Tennoji: "south", Sumiyoshi: "south", "Bay Area": "bay" })[p.area] || "out",
    COLS: COLS_OS, SUBS: [["illumination", "Lights"], ["food", "Food"], ["views", "Views"], ["kids", "With kids"], ["rainy", "Rainy day"], ["free", "Free"], ["market", "Markets"], ["daytrip", "Day trips"]],
    STEPS: [["when", "When should I go?", "Winter is lights and markets; cherry blossom peaks in early April.", ["osaka-in-january-2027", "osaka-winter-lights-2026", "osaka-cherry-blossom-spots-by-station"]],
      ["days", "How many days do I need?", "", ["osaka-one-extra-day-kobe-nara-kyoto-himeji", "osaka-half-day-free-4-escapes"], "daytrip"],
      ["stay", "Where should I stay?", "", ["osaka-hotels-by-budget", "namba-or-tennoji-30000-yen", "nakazakicho-vs-umeda-hotel", "osaka-night-owls"]],
      ["air", "How do I get from the airport?", "", ["namba-station-which-namba", "osaka-station-vs-umeda", "kansai-airport-8am-flight-where-to-sleep"]],
      ["move", "Which station is which?", "", ["osaka-station-vs-umeda", "shin-osaka-vs-osaka-station", "namba-station-which-namba"]],
      ["pass", "Which pass?", "", ["osaka-amazing-pass-worth-it"]],
      ["book", "What should I book ahead?", "", ["usj-tickets-what-to-book", "osaka-winter-unique-things-to-book"]],
      ["plan", "Ready-made day plans", "", ["osaka-castle-inside-or-just-the-park", "kaiyukan-dinner-after-the-aquarium", "minoh-falls-autumn-afternoon"]]],
    HUBS: { namba: { city: "Namba", st: "st-namba", hero: "dotonbori", heroG: "namba-station-exit-for-dotonbori", r: 1.6, intro: "Dotonbori, Kuromon and the trains to Kansai Airport and Nara. Distances below are straight-line from Namba Station, not door to door." },
      umeda: { city: "Umeda", st: "st-osaka", hero: "umeda-sky", heroG: "osaka-station-vs-umeda", r: 1.6, intro: "Osaka Station and the Umeda stations around it. Distances below are straight-line from Osaka Station, not door to door." } },
    hero: { t: "Discover Osaka", s: "Vibrant streets, historic neighbourhoods and unforgettable escapes beyond the city.", cta: "Explore Osaka", img: "img/hero-osaka.jpg", imgM: "img/hero-osaka-m.jpg", credit: "Photo: Jeremy de Blok, Pexels (Shinsekai)", pos: "50% 24%" },
    stories: [{ c: "daytrip", kick: "Half a day out", t: "Beyond Osaka", s: () => `${colPlaces(COL("daytrip")).length} waterfalls, valleys, castles and crafts by train.`, p: "minoh-falls", g: "minoh-falls-autumn-afternoon" },
      { c: "lights", kick: "Osaka this winter", t: "Winter Lights", s: () => `${colPlaces(COL("lights")).length} free light-ups from our guides.`, p: "nakanoshima-lights", g: "osaka-winter-lights-2026", months: [11, 12, 1, 2], events: 1 },
      { c: "sakura", kick: "Osaka in spring", t: "Cherry Blossom", s: () => `${colPlaces(COL("sakura")).length} spots, by station.`, p: "kema-sakura", g: "osaka-cherry-blossom-spots-by-station", months: [3, 4] },
      { c: "local", kick: "Where Osaka lives", t: "Osaka Beyond Dotonbori", s: () => `${colPlaces(COL("local")).length} markets, shopping streets and shrines.`, p: "tenjinbashisuji", g: "tenma-tenjinbashisuji-local-guide" }],
    feel: ["local", "eat", "views", "kids", "rainy", "free", "lights", "markets"], beyond: ["daytrip"], beyondT: "Half a day out of the city", beyondS: "Waterfalls, valleys and castles by train.",
    intents: [["#/guides?d=osaka", "First time in Osaka"], ["#/c/daytrip", "Half a day out of the city"], ["#/c/rainy", "It's raining"], ["#/explore?time=180&when=today", "A few hours free today"]],
    stSub: "Pick your base and see what's around it, open on your dates.", planSub: "When to go · Where to stay · Which station · From the airport · Which pass · What to book",
    worth: ["cup-noodles","minoh-falls","sumo-show","bunraku","settsukyo","sakai-crafts","itami-sky-park","umeda-sky","kishiwada-castle","katsuoji"], tryQ: ["day trips from Osaka", "Osaka with kids", "half day from Namba", "rainy day", "waterfall walk", "free things to do", "lights", "Kuromon Market"],
    first: ["osaka-station-vs-umeda", "namba-station-which-namba", "osaka-hotels-by-budget", "osaka-castle-inside-or-just-the-park", "food-near-namba-station"] },
  tokyo: { name: "Tokyo", city: "Tokyo Station", hub: "st-tokyo", heroG: "sensoji-morning-or-evening", cityAreas: [], walkKm: 2, beta: true,
    START: { "st-tokyo": "Tokyo Station", "st-shinjuku": "Shinjuku", "st-shibuya": "Shibuya", "st-ueno": "Ueno", "st-asakusa": "Asakusa", "st-ikebukuro": "Ikebukuro" },
    AREAS: { "": "All of Tokyo", west: "Shinjuku, Shibuya & Harajuku", central: "Tokyo Station, Marunouchi & Tsukiji", east: "Asakusa, Ueno & Yanaka", river: "Kiyosumi, Ryogoku & Tsukishima", south: "Roppongi, Shiba & Toyosu", out: "Day trips" },
    AREA_OF: p => ({ Shinjuku: "west", Shibuya: "west", Harajuku: "west", Setagaya: "west", "Naka-Meguro": "west", "Tokyo Station": "central", Marunouchi: "central", Tsukiji: "central", Kudanshita: "central", Ningyocho: "central", Yotsuya: "central", Suidobashi: "central", Asakusa: "east", Ueno: "east", Yanaka: "east", Komagome: "east", Oshiage: "east", Kiyosumi: "river", "Monzen-Nakacho": "river", Ryogoku: "river", Tsukishima: "river", Roppongi: "south", Shiba: "south", Toyosu: "south", Azabudai: "south", "Tokyo Bay": "south", Togoshi: "south" })[p.area] || "out",
    COLS: COLS_TK, SUBS: [["illumination", "Lights"], ["food", "Food"], ["views", "Views"], ["temple", "Temples"], ["kids", "With kids"], ["rainy", "Rainy day"], ["free", "Free"], ["daytrip", "Day trips"]],
    STEPS: [["when", "When should I go?", "Winter is clear skies, lights and Fuji views; cherry blossom peaks in late March.", ["tokyo-in-january-2027", "tokyo-winter-illuminations-2026", "tokyo-cherry-blossom-spots-by-station"]],
      ["days", "How many days do I need?", "", ["tokyo-one-extra-day-nikko-hakone-fuji-kamakura", "tokyo-half-day-kamakura-yokohama-kawagoe-odaiba"], "daytrip"],
      ["stay", "Where should I stay?", "", ["tokyo-where-to-stay-first-trip", "shinjuku-which-station", "tokyo-last-train-times-and-where-to-stay"]],
      ["air", "How do I get from the airport?", "", ["tokyo-airport-which-train", "haneda-late-arrival-first-night", "asakusa-which-station-from-narita"]],
      ["pass", "IC card or subway pass?", "", ["tokyo-ic-card-or-subway-pass"]],
      ["move", "Which exit?", "", ["tokyo-station-which-exit", "shinjuku-station-which-exit", "shibuya-station-which-exit"]],
      ["book", "What should I book ahead?", "", ["shibuya-sky-tickets-sunset", "teamlab-planets-or-borderless", "tokyo-winter-unique-things-to-book"]],
      ["plan", "Ready-made day plans", "", ["sensoji-morning-or-evening", "mt-fuji-lake-kawaguchi-one-day-from-tokyo", "kamakura-from-noon-temples-or-sunset"]]],
    HUBS: { shibuya: { city: "Shibuya", st: "st-shibuya", hero: "shibuya-crossing", heroG: "shibuya-station-which-exit", r: 1.5, intro: "The crossing, Shibuya Sky and food until morning. Distances below are straight-line from Shibuya Station, not door to door." },
      shinjuku: { city: "Shinjuku", st: "st-shinjuku", hero: "tocho", heroG: "shinjuku-station-which-exit", r: 1.5, intro: "The free observatory, Shinjuku Gyoen and the lanes of Omoide Yokocho. Distances below are straight-line from Shinjuku Station." },
      "tokyo-station": { city: "Tokyo Station", st: "st-tokyo", hero: "marunouchi-lights", heroG: "tokyo-station-which-exit", r: 1.5, intro: "Ekiben, Ramen Street and the Marunouchi lights. Distances below are straight-line from Tokyo Station." },
      ueno: { city: "Ueno", st: "st-ueno", hero: "ueno-zoo", heroG: "ueno-station-which-exit", r: 1.5, intro: "The park, the museums, the zoo and Ameyoko. Distances below are straight-line from Ueno Station." },
      asakusa: { city: "Asakusa", st: "st-asakusa", hero: "sensoji", heroG: "sensoji-morning-or-evening", r: 1.5, intro: "Senso-ji morning or night, old Edo food and the river. Distances below are straight-line from Asakusa Station." } },
    hero: { t: "Discover Tokyo", s: "Iconic skylines, hidden neighbourhoods and remarkable day trips beyond the city.", cta: "Explore Tokyo", img: "img/hero-tokyo.jpg", imgM: "img/hero-tokyo-m.jpg", credit: "Photo: Phil Evenden, Pexels (Tokyo)", pos: "50% 50%", posM: "40% 50%" },
    stories: [{ c: "daytrip", kick: "One more day", t: "Beyond Tokyo", s: () => `${colPlaces(COL("daytrip")).length} day trips: Fuji, Kamakura, Hakone, Nikko and more.`, p: "chureito", g: "mt-fuji-lake-kawaguchi-one-day-from-tokyo" },
      { c: "lights", kick: "Tokyo this winter", t: "Winter Lights", s: () => `${colPlaces(COL("lights")).length} light-ups from our guides.`, p: "ao-no-dokutsu", g: "tokyo-winter-illuminations-2026", months: [11, 12, 1, 2], events: 1 },
      { c: "sakura", kick: "Tokyo in spring", t: "Cherry Blossom", s: () => `${colPlaces(COL("sakura")).length} spots, by station.`, p: "chidorigafuchi", g: "tokyo-cherry-blossom-spots-by-station", months: [3, 4] },
      { c: "local", kick: "Old Tokyo", t: "A Different Side of Tokyo", s: () => `${colPlaces(COL("local")).length} old shopping streets, temple markets and gardens.`, p: "yanaka-ginza", g: "yanaka-ginza-which-direction" }],
    feel: ["local", "temples", "views", "eat", "kids", "rainy", "free", "lights"], beyond: ["daytrip"], beyondT: "One more day out of Tokyo", beyondS: "Fuji, Kamakura, Hakone and Nikko.",
    intents: [["#/guides?d=tokyo", "First time in Tokyo"], ["#/c/daytrip", "One day out of Tokyo"], ["#/c/rainy", "It's raining"], ["#/explore?time=180&when=today", "A few hours free today"]],
    stSub: "Pick your base and see what's around it, open on your dates.", planSub: "When to go · Where to stay · From the airport · IC card or pass · Which exit · What to book",
    worth: ["teamlab-planets","yakatabune","sumo-ryogoku","chureito","fukagawa-fudoson","shibuya-sky","owakudani","kamakura","takao","monja-street"], tryQ: ["one free day in Tokyo", "Tokyo on a rainy day", "near Shinjuku with kids", "day trip to Mt Fuji", "Kamakura", "free views", "lights", "Tsukiji breakfast"],
    first: ["tokyo-where-to-stay-first-trip", "tokyo-airport-which-train", "tokyo-ic-card-or-subway-pass", "sensoji-morning-or-evening", "food-near-tokyo-station"] },
  kyoto: { name: "Kyoto", city: "Kyoto Station", hub: "st-kyoto", heroG: "fushimi-inari-dawn-day-or-after-dark", cityAreas: [], walkKm: 2, beta: true,
    START: { "st-kyoto": "Kyoto Station", "st-kawaramachi": "Kawaramachi / Gion", "st-karasuma": "Karasuma / Shijo" },
    AREAS: { "": "All of Kyoto", central: "Kyoto Station, Downtown & Nijo", east: "Gion & Higashiyama", west: "Arashiyama", north: "Kinkaku-ji & Kitano", south: "Fushimi", out: "Day trips" },
    AREA_OF: p => ({ "Kyoto Station": "central", Downtown: "central", Nijo: "central", Gion: "east", Higashiyama: "east", Okazaki: "east", Arashiyama: "west", Kitayama: "north", Kitano: "north", Fushimi: "south" })[p.area] || "out",
    COLS: COLS_KY, SUBS: [["temple", "Temples"], ["sakura", "Cherry blossom"], ["food", "Food & tea"], ["rainy", "Rainy day"], ["free", "Free"], ["market", "Markets"], ["daytrip", "Day trips"]],
    STEPS: [["when", "When should I go?", "Winter is quiet temples and the year-end markets; cherry blossom peaked on 30 March in 2026.", ["kyoto-in-december-2026", "kyoto-cherry-blossom-spots-by-station"]],
      ["days", "How many days do I need?", "", ["kyoto-half-day-uji-fushimi-ohara-kurama", "amanohashidate-day-trip-from-osaka-how-much-time"], "daytrip"],
      ["stay", "Where should I stay?", "", ["kyoto-where-to-stay-first-trip", "arashiyama-overnight-for-first-light"]],
      ["air", "How do I get from the airport?", "", ["kansai-airport-to-kyoto"]],
      ["move", "Kyoto Station: exits, lifts and lockers", "", ["kyoto-station-which-exit", "kyoto-station-step-free-lifts", "kyoto-station-coin-lockers"]],
      ["pass", "Bus pass or IC card?", "", ["kyoto-bus-pass-which-ticket"]],
      ["plan", "Ready-made day plans", "", ["arashiyama-without-the-crowds", "fushimi-inari-dawn-day-or-after-dark", "ginkakuji-philosophers-path-winter"]]],
    HUBS: { gion: { city: "Gion", st: "st-kawaramachi", hero: "gion", heroG: "gion-kyoto-rules-where-to-walk", r: 1.5, intro: "Gion's public streets, Yasaka Shrine and the walk up to Kiyomizu-dera. Distances below are straight-line from Kyoto-Kawaramachi, not door to door." } },
    hero: { t: "Discover Kyoto", s: "Torii paths at dawn, Zen gardens, tea in Uji and quiet mountain temples beyond the city.", cta: "Explore Kyoto", img: "img/hero-kyoto.jpg", imgM: "img/hero-kyoto-m.jpg", credit: "Photo: Pexels (torii at Fushimi Inari)", pos: "50% 45%" },
    stories: [{ c: "daytrip", kick: "Half a day out", t: "Beyond Kyoto", s: () => `${colPlaces(COL("daytrip")).length} escapes: Uji's tea, Ohara, Kurama to Kibune and the sea.`, p: "byodoin", g: "kyoto-half-day-uji-fushimi-ohara-kurama" },
      { c: "dec", kick: "Kyoto this winter", t: "Markets, Bells & Snowy Steps", s: () => `${colPlaces(COL("dec")).length} things on this winter, from our guides.`, p: "kitano-tenmangu", g: "kyoto-in-december-2026", months: [12, 1, 2], events: 1 },
      { c: "sakura", kick: "Kyoto in spring", t: "Cherry Blossom", s: () => `${colPlaces(COL("sakura")).length} spots, by station.`, p: "philosophers-path", g: "kyoto-cherry-blossom-spots-by-station", months: [3, 4] },
      { c: "quiet", kick: "Go early, go north", t: "Kyoto Without the Crowds", s: () => `${colPlaces(COL("quiet")).length} gardens and temples most visitors miss.`, p: "okochi-sanso", g: "arashiyama-without-the-crowds" }],
    feel: ["temples", "quiet", "eat", "local", "rainy", "free", "kids"], beyond: ["daytrip"], beyondT: "Half a day out of Kyoto", beyondS: "Uji, Ohara, Kurama and the sea at Amanohashidate.",
    intents: [["#/guides?d=kyoto", "First time in Kyoto"], ["#/c/daytrip", "Half a day out of Kyoto"], ["#/c/quiet", "Kyoto without the crowds"], ["#/c/rainy", "It's raining"]],
    stSub: "Pick your base and see what's around it, open on your dates.", planSub: "When to go · Where to stay · From the airport · Kyoto Station · Bus pass · Day plans",
    worth: ["fushimi-inari","okochi-sanso","gion-corner","uji-gyokuro","byodoin","kurama-kibune","gekkeikan","amanohashidate","joya-no-kane","sanzen-in"], tryQ: ["day trips from Kyoto", "Kyoto without the crowds", "rainy day in Kyoto", "tea in Uji", "sake tasting", "cherry blossom", "Gion evening", "temple markets"],
    first: ["kyoto-where-to-stay-first-trip", "kyoto-station-which-exit", "kansai-airport-to-kyoto", "osaka-to-kyoto-which-train", "fushimi-inari-dawn-day-or-after-dark"] },
  fukuoka: { name: "Fukuoka", city: "Hakata Station", hub: "st-hakata", heroG: "fukuoka-first-trip-how-many-days-how-to-get-there", cityAreas: [], walkKm: 2,
    START: { "st-hakata": "Hakata Station", "st-tenjin": "Tenjin" },
    AREAS: { "": "All of Fukuoka", city: "Hakata, Tenjin & Nakasu", bay: "Momochi & the bay", out: "Day trips" },
    AREA_OF: p => ({ Hakata: "city", Tenjin: "city", "Nakasu / Tenjin": "city", Momochi: "bay", Jigyohama: "bay" })[p.area] || "out",
    COLS: COLS_FK, SUBS: [["food", "Food"], ["daytrip", "Day trips"], ["onsen", "Onsen"], ["rainy", "Rainy day"], ["free", "Free"]],
    STEPS: [["days", "How many days do I need?", "", ["fukuoka-first-trip-how-many-days-how-to-get-there"]],
      ["stay", "Where should I stay?", "", ["fukuoka-where-to-stay-first-trip"]],
      ["air", "How do I get from the airport?", "", ["hakata-station-to-fukuoka-airport"]],
      ["move", "Hakata Station: exits, lifts and lockers", "", ["hakata-station-which-exit", "hakata-station-step-free-lifts", "hakata-station-coin-lockers"]],
      ["plan", "Half a day or a day out", "", ["fukuoka-half-day-dazaifu-yanagawa-itoshima", "yufuin-day-trip-from-fukuoka-train-bus-or-tour", "hakata-to-beppu-sonic-or-bus"], "daytrip"]],
    HUBS: {},
    hero: { t: "Discover Fukuoka", s: "Street-food stalls by the river, the shrine of the god of learning, canal boats and hot-spring towns a train ride away.", cta: "Explore Fukuoka", img: "https://images.pexels.com/photos/39396659/pexels-photo-39396659.jpeg?auto=compress&cs=tinysrgb&w=1600", imgM: "https://images.pexels.com/photos/39396659/pexels-photo-39396659.jpeg?auto=compress&cs=tinysrgb&w=900", credit: "Photo: Pexels (Fukuoka across Hakata Bay)", pos: "50% 50%" },
    stories: [{ c: "daytrip", kick: "A day out", t: "Beyond Fukuoka", s: () => `${colPlaces(COL("daytrip")).length} escapes: Dazaifu, Yanagawa, Yufuin and Beppu.`, p: "dazaifu-tenmangu", g: "fukuoka-half-day-dazaifu-yanagawa-itoshima" }],
    feel: ["eat", "kids", "rainy", "free", "onsen"], beyond: ["daytrip"], beyondT: "A day out of Fukuoka", beyondS: "Dazaifu, Yanagawa, Itoshima, Yufuin and Beppu.",
    intents: [["#/guides?d=fukuoka", "First time in Fukuoka"], ["#/c/daytrip", "A day out of Fukuoka"], ["#/c/eat", "Yatai and food"], ["#/c/rainy", "It's raining"]],
    stSub: "Pick your base and see what's around it.", planSub: "How many days · Where to stay · From the airport · Hakata Station · Day trips",
    worth: ["fukuoka-yatai", "dazaifu-tenmangu", "fukuoka-tower", "yanagawa-boat", "teamlab-forest-fukuoka", "beppu-hells"], tryQ: ["yatai", "day trips from Fukuoka", "Dazaifu", "rainy day in Fukuoka", "onsen"],
    first: ["fukuoka-first-trip-how-many-days-how-to-get-there", "fukuoka-where-to-stay-first-trip", "hakata-station-which-exit", "hakata-station-to-fukuoka-airport", "fukuoka-yatai-how-they-work"] },
  okinawa: { name: "Okinawa", city: "Naha", hub: "st-kenchomae", heroG: "okinawa-first-trip-how-many-days-naha-or-a-resort-how-to-get-there", cityAreas: [], walkKm: 2,
    START: { "st-kenchomae": "Kokusai-dori (Kenchomae)", "st-naha-airport": "Naha Airport" },
    AREAS: { "": "All of Okinawa", naha: "Naha", south: "The south", central: "Chatan and central Okinawa", north: "The north", islands: "Islands" },
    AREA_OF: p => ({ "Kokusai-dori (Naha)": "naha", "Shuri (Naha)": "naha", "Naha Airport": "naha", Nanjo: "south", Itoman: "south", Motobu: "north", Naha: "naha", "Omoromachi (Naha)": "naha", "Senaga Island": "south", Chatan: "central", Nakagusuku: "central", "Okinawa City": "central", Onna: "central", "Northern Okinawa": "north", "Motobu Peninsula": "north", "Kerama Islands": "islands", Zamami: "islands" })[p.area] || "out",
    COLS: COLS_OK, SUBS: [["sea", "Islands & whales"], ["daytrip", "Day trips"], ["history", "History"], ["rainy", "Rainy day"], ["eat", "Food"]],
    STEPS: [["days", "How many days do I need?", "", ["okinawa-first-trip-how-many-days-naha-or-a-resort-how-to-get-there"]],
      ["stay", "Where should I stay, and do I need a car?", "", ["naha-where-to-stay-do-you-need-a-car"]],
      ["air", "How do I get from the airport?", "", ["naha-airport-to-kokusai-dori-yui-rail"]],
      ["season", "Is Okinawa worth it in winter?", "", ["naha-okinawa-in-winter"]],
      ["plan", "A day out", "", ["churaumi-aquarium-from-naha-without-a-car", "kerama-islands-day-trip-from-naha-tokashiki-or-zamami", "northern-okinawa-in-one-day-bus-tour-or-rental-car"], "daytrip"]],
    HUBS: {},
    hero: { t: "Discover Okinawa", s: "Whale sharks, white-sand islands a boat ride from Naha, the red palace of the Ryukyu kings and humpback whales in winter.", cta: "Explore Okinawa", img: "https://images.pexels.com/photos/26612928/pexels-photo-26612928.jpeg?auto=compress&cs=tinysrgb&w=1600", imgM: "https://images.pexels.com/photos/26612928/pexels-photo-26612928.jpeg?auto=compress&cs=tinysrgb&w=900", credit: "Photo: Pexels (a beach in Naha)", pos: "50% 50%" },
    stories: [{ c: "sea", kick: "Winter", t: "Islands and whales", s: () => `${colPlaces(COL("sea")).length} ways out onto the sea from Naha.`, p: "kerama-islands", g: "kerama-islands-day-trip-from-naha-tokashiki-or-zamami" }],
    feel: ["sea", "history", "kids", "rainy", "eat"], beyond: ["daytrip"], beyondT: "A day out of Naha", beyondS: "Churaumi Aquarium, the south and the Kerama Islands.",
    intents: [["#/guides?d=okinawa", "First time in Okinawa"], ["#/c/daytrip", "A day out of Naha"], ["#/c/sea", "Islands and whales"], ["#/c/rainy", "It's raining"]],
    stSub: "Pick your base and see what's around it.", planSub: "How many days · Where to stay · From the airport · Winter · Day trips",
    worth: ["churaumi-aquarium", "shuri-castle", "kerama-islands", "zamami-whale-watching", "okinawa-world", "kokusai-dori", "makishi-market", "kouri-manzamo"], tryQ: ["Churaumi", "whale watching", "Shuri Castle", "rainy day in Okinawa", "Kerama"],
    first: ["okinawa-first-trip-how-many-days-naha-or-a-resort-how-to-get-there", "naha-where-to-stay-do-you-need-a-car", "naha-airport-to-kokusai-dori-yui-rail", "naha-okinawa-in-winter"] },
  nagoya: { name: "Nagoya", city: "Nagoya Station", hub: "st-nagoya", heroG: "nagoya-first-trip-how-many-days-how-to-get-there", cityAreas: [], walkKm: 2,
    START: { "st-nagoya": "Nagoya Station", "st-sakae": "Sakae" },
    AREAS: { "": "All of Nagoya", city: "Central Nagoya", bay: "The port and Kinjo-futo", out: "Out of town" },
    AREA_OF: p => ({ "Nagoya Castle": "city", Sakae: "city", Meieki: "city", Osu: "city", "Nagoyako (Garden Pier)": "bay", "Kinjo-futo": "bay" })[p.area] || "out",
    COLS: COLS_NG, SUBS: [["kids", "With kids"], ["history", "History"], ["rainy", "Rainy day"], ["daytrip", "Day trips"]],
    STEPS: [["days", "How many days do I need?", "", ["nagoya-first-trip-how-many-days-how-to-get-there"]],
      ["stay", "Where should I stay: Meieki or Sakae?", "", ["nagoya-worth-a-night-meieki-or-sakae"]],
      ["move", "Nagoya Station: which exit?", "", ["nagoya-station-which-exit"]],
      ["plan", "Half a day or a day out", "", ["nagoya-castle-and-osu-half-day", "nagoya-to-ghibli-park-linimo-or-bus", "takayama-day-trip-from-nagoya-train-or-bus"], "daytrip"]],
    HUBS: {},
    hero: { t: "Discover Nagoya", s: "A castle palace, Ghibli Park, LEGOLAND, an orca and belugas, and the trains of the Shinkansen line.", cta: "Explore Nagoya", img: "https://images.pexels.com/photos/39117477/pexels-photo-39117477.jpeg?auto=compress&cs=tinysrgb&w=1600", imgM: "https://images.pexels.com/photos/39117477/pexels-photo-39117477.jpeg?auto=compress&cs=tinysrgb&w=900", credit: "Photo: Pexels (Nagoya Castle)", pos: "50% 50%" },
    stories: [{ c: "kids", kick: "Family", t: "Nagoya with kids", s: () => `${colPlaces(COL("kids")).length} family days out from Nagoya Station.`, p: "ghibli-park", g: "legoland-japan-nagoya-tickets-prices-how-to-get-there" }],
    feel: ["kids", "history", "rainy"], beyond: ["daytrip"], beyondT: "A day out of Nagoya", beyondS: "Ghibli Park and more.",
    intents: [["#/guides?d=nagoya", "First time in Nagoya"], ["#/c/kids", "Nagoya with kids"], ["#/c/rainy", "It's raining"]],
    stSub: "Pick your base and see what's around it.", planSub: "How many days · Where to stay · Nagoya Station · Day trips",
    worth: ["nagoya-castle", "ghibli-park", "atsuta-shrine", "osu", "toyota-commemorative-museum", "takayama-day-trip", "nabana-no-sato", "legoland-japan"], tryQ: ["Ghibli Park", "LEGOLAND", "Nagoya Castle", "Takayama", "Nabana no Sato", "rainy day in Nagoya"],
    first: ["nagoya-first-trip-how-many-days-how-to-get-there", "nagoya-worth-a-night-meieki-or-sakae", "nagoya-station-which-exit", "nagoya-castle-and-osu-half-day"] },
};
let ALLP = [], RGN = "hokkaido", RC = REGIONS.hokkaido, START = {}, AREAS = {}, AREA_OF = p => "", COLS = [], SUBS = [], STEPS = [], HUBS = {};
function setRegion(r) {
  if (!REGIONS[r]) r = "hokkaido"; RGN = r; RC = REGIONS[r];
  START = RC.START; AREAS = RC.AREAS; AREA_OF = RC.AREA_OF; COLS = RC.COLS; SUBS = RC.SUBS; STEPS = RC.STEPS; HUBS = RC.HUBS;
  if (D) { const rp = ALLP.filter(p => p.region === r); D.places = rp.filter(p => !p.rest && p.kind !== "foodgroup"); D.rest = rp.filter(p => p.rest); D.fg = rp.filter(p => p.kind === "foodgroup") }
  store.set("rgn", r); document.body.dataset.region = r;
  const b = $("#rgnBtn"); if (b) b.textContent = RC.name;
}

const ev = (n, p) => { try { if (window.gtag) gtag("event", n, Object.assign({ section: "discover", region: typeof RGN === "string" ? RGN : "" }, p || {})) } catch (e) {} };
let _pv = 0, _lastQ = "";
document.addEventListener("click", e => { const a = e.target.closest && e.target.closest("a[href]"); if (!a) return; const u = a.getAttribute("href");
  if (u.includes("google.com/maps")) ev("discover_directions", {});
  else if (u.startsWith(LIVE)) { try { sessionStorage.setItem("jbs_disc_back", location.href) } catch (e) {} ; ev("discover_guide_click", { link_url: u.slice(0, 150), from_view: (location.hash || "#/").split("?")[0] }) }
  else if (/^https?:/.test(u)) ev("discover_outbound", { link_url: u.slice(0, 150), from_view: (location.hash || "#/").split("?")[0] });
}, true);
function route() {
  document.documentElement.style.setProperty("--toph", $(".top").offsetHeight + "px");
  const h = location.hash || "#/"; const p = h.slice(2).split("?")[0].split("/");
  if (MAP && p[0] !== "map") { MAP.remove(); MAP = null }
  document.body.classList.toggle("feedmode", p[0] === "inspire"); document.body.classList.toggle("mapmode", p[0] === "map");
  window.scrollTo(0, 0); nav(); tripBtn(); savedBar();
  { /* 22 Dec (Ling 21 Dec "capture Discover"): one GA4 row per Discover page: /discover/place/<id>, title "<Place> · Discover <Region>" */
    const path = h.slice(2).split("?")[0].replace(/\/+$/, ""), pl = p[0] === "place" && PL[p[1]], rg = pl ? pl.region : RGN, rn = (REGIONS[rg] && REGIONS[rg].name) || "Japan";
    const what = pl ? pl.n : p[0] === "guide" && p[1] ? p[1].replace(/-/g, " ") : p[0] === "c" && p[1] ? p[1] + " collection" : p[0] === "search" ? "search: " + (qs().get("q") || "") : p[0] ? p[0] + (p[1] ? " " + decodeURIComponent(p[1]) : "") : "home";
    const title = what + " · Discover " + rn; try { document.title = title + " · Japan by Station" } catch (e) {}
    if (_pv++ || path) { const pp = "/discover/" + path + (path ? "/" : ""); ev("page_view", { page_location: location.origin + pp, page_path: pp, page_title: title }) } }
  ev("discover_view", { view: p[0] || "home", item: (p[1] || "").slice(0, 60) });
  if (p[0] === "r") { setRegion(p[1]); const T0 = trip(); if (T0.dest || (T0.st && !START[T0.st])) setTrip({ dest: "", st: (T0.st && START[T0.st]) ? T0.st : "" }); location.replace("#/"); return }
  if (p[0] === "place" && PL[p[1]] && PL[p[1]].region !== RGN) setRegion(PL[p[1]].region);
  if (p[0] === "route" && QPLANS[p[1]] && RGN !== "hokkaido") setRegion("hokkaido");
  if (p[0] === "guides" || p[0] === "essentials") { const d = qs().get("d"); if (d && REGIONS[d] && d !== RGN) setRegion(d); return guidesPage() }
  if (p[0] === "plan" && !qs().get("old")) { const d = qs().get("d"); if (d && REGIONS[d] && d !== RGN) setRegion(d); return guidesPage() }
  if (p[0] === "" || h === "#/") return home();
  const RT = { c: () => collection(p[1]), place: () => place(p[1]), explore, map: mapPage, search, dest: () => p[1] ? hub(p[1]) : dests(), plan, saved: savedPage, guide: () => guide(p[1]), inspire, trip: tripPage, data: dataPage, route: () => qplan(p[1]) };
  (RT[p[0]] || notFound)();
}
fetch("data.json?v=70").then(r => r.json()).then(d => { D = d; ALLP = D.places.filter(p => !p.hidden); /* Ling 27 Dec: Christmas events are out */ ALLP.forEach(p => { p.region = p.region || "hokkaido"; PL[p.id] = p; if (p.tt && /in our sample/.test(p.tt)) p.tt = p.tt.replace(/~(\d+)h (\d+)m in our sample/, "about $1 h $2 min").replace(/\s+in our sample/, "") }); D.fromt = D.fromt || {};
  const u = new URLSearchParams(location.search).get("r"); setRegion((u && REGIONS[u]) ? u : (REGIONS[trip().dest] ? trip().dest : store.get("rgn", "hokkaido")));
  window.addEventListener("hashchange", route); route() });

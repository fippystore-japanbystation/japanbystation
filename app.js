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
const TYCOL = { sight: "#8B5E3C", nature: "#2F7D5B", onsen: "#C0573C", food: "#C27C0E", family: "#3D6FB6", event: "#2C8DB5", views: "#6A4FA0", stay: "#7A6A55" };
const TYNAME = { sight: "Sight", nature: "Nature", onsen: "Onsen", food: "Food", family: "Family", event: "Winter event", views: "View", stay: "Stay" };

// ---------- distance, time ----------
function km(a, b) { const R = 6371, r = x => x * Math.PI / 180; const dLa = r(b[0] - a[0]), dLo = r(b[1] - a[1]); const h = Math.sin(dLa / 2) ** 2 + Math.cos(r(a[0])) * Math.cos(r(b[0])) * Math.sin(dLo / 2) ** 2; return 2 * R * Math.asin(Math.sqrt(h)) }
const fmtKm = d => d < 1 ? Math.round(d * 1000) + " m" : (d < 10 ? d.toFixed(1) : Math.round(d)) + " km";
const fmtMin = m => m < 60 ? m + " min" : (Math.floor(m / 60) + "h" + (m % 60 ? " " + String(m % 60).padStart(2, "0") + "m" : ""));
const isDay = p => p.t && p.t >= 40 && p.area !== "Sapporo";
const VISIT = v => /overnight|stay/i.test(v) ? 9999 : /evening/i.test(v) ? 180 : /half day/i.test(v) ? 180 : /30 min/.test(v) ? 30 : /1–2/.test(v) ? 90 : /2–3/.test(v) ? 150 : /3–4/.test(v) ? 210 : /2 hours/.test(v) ? 120 : /1 hour/.test(v) ? 60 : 120;
const START = { "st-sapporo": "Sapporo Station", "st-otaru": "Otaru Station", "st-asahikawa": "Asahikawa Station", "st-hakodate": "Hakodate Station", "st-chitose": "New Chitose Airport" };
const stName = id => (D.stations[id] || {}).n || START[id] || "";
const startLL = id => D.stations[id].ll;
function nearestStation(p) { let b = null; for (const [id, s] of Object.entries(D.stations)) { const d = km(p.ll, s.ll); if (!b || d < b[1]) b = [id, d] } return b }
// checked one-way minutes from a station, or null when our guides don't give one
function timeFrom(p, st) { if (st === "st-sapporo") return p.t ? [p.t, p.tt || ""] : null; const f = (D.fromt[st] || {})[p.id]; return f || null }

// ---------- dates ----------
const pad = n => String(n).padStart(2, "0");
const iso = d => d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
const day0 = s => new Date(s + "T00:00:00");
const TODAY = new Date(); TODAY.setHours(0, 0, 0, 0);
const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const fmtD = d => d.getDate() + " " + MON[d.getMonth()];
function fmtRange(a, b) { if (!b || +a === +b) return fmtD(a); return a.getMonth() === b.getMonth() ? a.getDate() + "–" + fmtD(b) : fmtD(a) + " – " + fmtD(b) }
function evInfo(p) {
  const e = p.ot && p.ot.ev; if (!e) return null;
  const a = day0(e[0]), b = day0(e[1]); const same = a.getFullYear() === b.getFullYear();
  const txt = (a.getMonth() === b.getMonth() && same ? a.getDate() + "–" + b.getDate() + " " + MON[a.getMonth()] : a.getDate() + " " + MON[a.getMonth()] + (same ? "" : " " + a.getFullYear()) + " – " + b.getDate() + " " + MON[b.getMonth()]) + " " + b.getFullYear();
  const days = (a - TODAY) / 864e5; const st = b < TODAY ? "past" : a <= TODAY ? "now" : days <= 62 ? "soon" : "ahead";
  return { a, b, txt: (p.ot.evapprox ? "About " : "") + txt, st, name: p.ot.evname || "" };
}
const ST_LABEL = { now: "On now", soon: "Coming soon", ahead: "Plan ahead", past: "Finished" };
function dateBadge(p, R) {
  const e = evInfo(p); if (!e) return "";
  if (R) { const a = avail(p, R); if (a === "off") return `<span class="date off">${SV(IC.cal, 13)} Not on your dates · ${esc(e.txt)}</span>`; if (a === "on") return `<span class="date now">${SV(IC.cal, 13)} On during your dates · ${esc(e.txt)}</span>` }
  return `<span class="date ${e.st}">${SV(IC.cal, 13)} ${e.name ? esc(e.name) + " · " : ""}${esc(e.txt)} · ${ST_LABEL[e.st]}</span>`;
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
// "on" event running on the dates, "off" not running / closed all of it, "part" closed some days, "open" not an event (opening days not checked)
function avail(p, R) {
  if (!R) return "open"; const [a, b] = R; const e = p.ot && p.ot.ev;
  if (e && (day0(e[1]) < a || day0(e[0]) > b)) return "off";
  for (const c of p.closed || []) { const ca = day0(c[0]), cb = day0(c[1]); if (ca <= a && cb >= b) return "off"; if (!(cb < a || ca > b)) return "part" }
  return e ? "on" : "open";
}

// ---------- your trip (shared by every page) ----------
const trip = () => store.get("trip", {});
const setTrip = o => { const t = Object.assign(trip(), o); Object.keys(t).forEach(k => { if (t[k] === "" || t[k] == null) delete t[k] }); store.set("trip", t); tripBtn() };
const WITH = { solo: "Solo", couple: "Couple", family: "Family with kids", friends: "Friends" };
function tripSummary(T = trip()) { const a = []; if (T.st) a.push(stName(T.st)); if (T.d1) a.push(fmtRange(day0(T.d1), day0(T.d2 || T.d1))); if (T.car) a.push(T.car === "nocar" ? "No car" : "With a car"); if (T.with) a.push(WITH[T.with]); return a.join(" · ") }
function tripBtn() { const T = trip(), n = Object.keys(T).length; const b = $("#tripBtn"); if (!b) return; b.classList.toggle("set", n > 0); b.innerHTML = SV(IC.bag, 17) + `<span>${n ? "My trip" : "Your trip"}</span>` }
function tripBar() { const T = trip(); if (!Object.keys(T).length) return ""; return `<a class="tripbar" href="#/trip">${SV(IC.bag, 16)}<span><b>Your trip</b> ${esc(tripSummary(T)) || "Hokkaido"}</span><em>Edit</em></a>` }

// ---------- saving ----------
const saved = () => store.get("saved", { places: [], guides: [] });
function isSaved(kind, id) { return saved()[kind].includes(id) }
const heartSvg = on => `<svg width="18" height="18" viewBox="0 0 24 24" fill="${on ? "currentColor" : "none"}" stroke="currentColor" stroke-width="2" aria-hidden="true">${HEARTP}</svg>`;
function toggleSave(kind, id, quiet) { const s = saved(); const i = s[kind].indexOf(id); if (i >= 0) { s[kind].splice(i, 1); quiet || toast("Removed from My Japan") } else { s[kind].unshift(id); quiet || toast("Saved to My Japan") } store.set("saved", s); $$(`[data-save="${kind}:${id}"]`).forEach(b => { b.classList.toggle("on", i < 0); b.innerHTML = heartSvg(i < 0) + (b.dataset.lbl ? " " + (i < 0 ? "Saved" : "Save") : "") }) }
const heart = (kind, id, cls = "heart", lbl) => { const on = isSaved(kind, id); return `<button class="${cls} ${on ? "on" : ""}" data-save="${kind}:${id}" ${lbl ? 'data-lbl="1"' : ""} aria-label="Save">${heartSvg(on)}${lbl ? " " + (on ? "Saved" : "Save") : ""}</button>` };
function recent(id) { const r = store.get("recent", []).filter(x => x !== id); r.unshift(id); store.set("recent", r.slice(0, 12)) }
document.addEventListener("click", e => { const b = e.target.closest("[data-save]"); if (b) { e.preventDefault(); e.stopPropagation(); const [k, id] = b.dataset.save.split(":"); toggleSave(k, id) } });

// ---------- collections ----------
const COLS = [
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
  { id: "reel-zoo", t: "Going to Asahiyama Zoo this winter?", reel: "8.7k views · 204 saves", s: "The places from our Reel, plus what's nearby", f: p => ["asahiyama-zoo", "blue-pond", "shirahige-falls", "sounkyo-ice"].includes(p.id), img: "asahiyama-zoo" },
];
const SUBS = [["snowplay", "Snow play"], ["animals", "Winter animals"], ["illumination", "Lights"], ["festival", "Ice festivals"], ["onsen", "Snowy onsen"], ["views", "Views"], ["food", "Food"], ["kids", "With kids"], ["nocar", "No car"], ["free", "Free"], ["romantic", "Romantic"]];
const colPlaces = c => D.places.filter(p => c.f(p) && (!evInfo(p) || evInfo(p).st !== "past"));
const COL = id => COLS.find(c => c.id === id);
const withImg = ps => ps.filter(p => p.img);

// ---------- cards ----------
const phImg = p => p.img ? `<img loading="lazy" src="${esc(p.img)}" alt="" onerror="this.style.visibility='hidden'">` : `<div class="noimg" style="background:${TYCOL[p.ty]}">${SV(IC[p.ty], 30)}<small>No photo yet</small></div>`;
function travelFact(p, from) { from = from || trip().st || "st-sapporo"; const t = timeFrom(p, from); if (t) return [from === "st-sapporo" ? "From Sapporo" : "From " + stName(from).replace(" Station", ""), fmtMin(t[0])]; return ["Straight line", fmtKm(km(startLL(from), p.ll))] }
function card(p, from, inMap, R) {
  const [tl, tv] = travelFact(p, from);
  return `<article class="pc" data-id="${p.id}"><a class="ph" href="#/place/${p.id}">${phImg(p)}<span class="ty" style="--c:${TYCOL[p.ty]}">${SV(IC[p.ty], 12)} ${TYNAME[p.ty]}</span></a>${heart("places", p.id)}
  <div class="bd">${dateBadge(p, R)}<h3><a href="#/place/${p.id}">${esc(p.n)}</a></h3><div class="loc">${esc(p.area)}, Hokkaido</div>
  <div class="facts"><div><b>${tl}</b>${tv}</div><div><b>Visit</b>${esc(p.v)}</div><div><b>Access</b>${p.car ? "Car needed" : "No car"}</div></div>
  <p class="why">${esc(p.why)}</p>
  <div class="cta"><a class="pri" href="#/place/${p.id}">Details</a>${inMap ? `<a href="https://www.google.com/maps/dir/?api=1&destination=${p.ll[0]},${p.ll[1]}&travelmode=transit" target="_blank" rel="noopener">Directions</a>` : `<a href="#/map?p=${p.id}">On the map</a>`}</div></div></article>`;
}
function lrow(p, sub, R) { return `<a class="lrow" href="#/place/${p.id}"><div class="li">${phImg(p)}</div><div class="lt"><b>${esc(p.n)}</b><small>${esc(sub || (p.area + " · " + p.v))}</small>${dateBadge(p, R)}</div>${heart("places", p.id, "hbtn sm")}</a>` }
const visual = ps => ({ cards: withImg(ps), rest: ps.filter(p => !p.img) });
function tile(c) { let p = PL[c.img]; if (!p || !p.img) p = withImg(colPlaces(c))[0]; return `<a class="tile" href="#/c/${c.id}">${p ? `<img loading="lazy" src="${esc(p.img)}" alt="">` : ""}<span>${c.reel ? `<em>${esc(c.reel)}</em>` : ""}${esc(c.t)}<small>${colPlaces(c).length} places</small></span></a>` }
const shortT = s => { const t = (D.guides[s] || {}).t || s; return t.split(/[:?]/)[0] };
const gurl = (s, sid) => LIVE + s + (sid ? "#" + sid : "");
function glink(s, sid, sec) { const g = D.guides[s] || {}; return `<a class="gl" href="${gurl(s, sid)}" target="_blank" rel="noopener">${g.img ? `<img loading="lazy" src="${esc(g.img)}" alt="">` : `<div class="gi">${SV(IC.book, 22)}</div>`}<div><div class="gt">${esc(g.t || s)}</div><div class="gs">${sec && sec !== "Top" ? "Jumps to: " + esc(sec) : esc((g.c || "").slice(0, 110))}</div></div></a>` }
function answerCard(s) { const g = D.guides[s] || {}; return `<a class="answer" href="${gurl(s)}" target="_blank" rel="noopener">${g.img ? `<img src="${esc(g.img)}" alt="">` : ""}<div><span class="kick">Best answer · ${esc(g.cat || "Guide")}</span><h3>${esc(g.t)}</h3><p>${esc(g.c || "")}</p><em>Read the answer ${SV(IC.arrow, 15)}</em></div></a>` }
const row = (html, cls = "") => `<div class="row ${cls}">${html}</div>`;

// ---------- HOME ----------
function home() {
  const T = trip();
  const stories = [
    { c: "snow-no-ski", kick: "Winter in Japan", t: "Snow Without Skiing", s: `${colPlaces(COL("snow-no-ski")).length} winter experiences beyond the slopes.`, p: "asahiyama-zoo" },
    { c: "unreal", kick: "Beyond the ordinary", t: "Japan That Feels Unreal", s: `${colPlaces(COL("unreal")).length} places that don't look real in winter.`, p: "blue-pond" },
    { c: "nocar", kick: "Hokkaido by train", t: "No Car? No Problem.", s: `${colPlaces(COL("nocar")).length} day trips from Sapporo by train and bus.`, p: "otaru-canal" },
  ];
  let feelIds = ["relax", "snow-no-ski", "nature", "eat", "views", "kids", "special"]; if (T.with === "family") feelIds = ["kids", ...feelIds.filter(x => x !== "kids")];
  const feel = feelIds.map(COL).filter(c => colPlaces(c).length >= 3);
  const cnt = c => Object.values(D.guides).filter(g => g.city === c).length;
  const R = T.d1 ? whenRange("trip") : null;
  V().innerHTML = `${tripBar()}
  <section class="story" id="story">${stories.map((s, i) => `<a class="slide" href="#/c/${s.c}"><img src="${esc(PL[s.p].img)}" alt="" ${i ? 'loading="lazy"' : ""}><div class="cap"><span class="kick">${esc(s.kick)}</span><h1>${esc(s.t)}</h1><p>${esc(s.s)}</p><span class="more">Explore the collection ${SV(IC.arrow, 16)}</span></div></a>`).join("")}
   <button class="sarrow l" aria-label="Previous" onclick="slide(-1)">‹</button><button class="sarrow r" aria-label="Next" onclick="slide(1)">›</button></section>
  <div class="dots" id="dots">${stories.map((_, i) => `<i class="${i ? "" : "on"}"></i>`).join("")}</div>
  <div class="quick"><a href="#/inspire">${SV(IC.spark)} <span>Inspire me<small>Swipe through places</small></span></a><a href="#/explore">${SV(IC.pin)} <span>Explore nearby<small>What fits your time</small></span></a><a href="#/map">${SV(IC.map)} <span>Open map<small>Every place we've checked</small></span></a></div>
  <section class="sec station-sec"><div class="stbox"><div class="sthead"><span class="kick red">Japan by Station</span><h2>Where are you staying?</h2><p class="sub">Pick your station and see what's within 30, 60 or 120 minutes.</p></div>
   <div class="chips" id="stChips">${Object.entries(START).map(([k, n]) => `<button data-st="${k}">${SV(IC.station, 14)} ${n}</button>`).join("")}</div>
   <div class="tabs" id="minTabs">${[30, 60, 120].map(m => `<button data-m="${m}">${m} min</button>`).join("")}</div><div id="stRes"></div></div></section>
  <section class="sec"><div class="sh2"><h2>What do you feel like?</h2></div>${row(feel.map(c => tile(c)).join(""), "tiles")}
   <div class="intent"><a href="#/plan">First time in Japan</a><a href="#/c/nocar">Without a car</a><a href="#/c/oneday">Only one day</a><a href="#/explore?time=180&when=today">A few hours free today</a></div></section>
  <section class="sec"><div class="sh2"><h2>${R ? "On your dates" : "This season"}</h2></div><div class="tabs" id="seasonTabs">${R ? `<button data-s="trip">Your dates</button>` : ""}<button data-s="now">On now</button><button data-s="soon">Coming soon</button><button data-s="ahead">Plan ahead</button></div><div id="seasonRow"></div></section>
  <section class="sec"><div class="sh2"><h2>Seen on Instagram</h2><p class="sub">The places from our most-watched Reels.</p></div>${row(COLS.filter(c => c.reel).map(c => tile(c)).join(""), "tiles")}</section>
  <section class="sec"><div class="sh2"><h2>Beyond the usual</h2><p class="sub">Been to Japan before? Go further.</p></div>${row(withImg(colPlaces(COL("beyond")).concat(colPlaces(COL("unreal")))).filter((p, i, a) => a.indexOf(p) === i).map(p => card(p)).join(""))}</section>
  <section class="sec"><div class="sh2"><h2>Explore by destination</h2></div>${row(`<a class="tile dcard" href="#/dest/hokkaido"><img src="${esc(PL["otaru-canal"].img)}" alt=""><span>Hokkaido<small>${cnt("Hokkaido")} guides · ${D.places.length} places</small></span></a>` + ["Tokyo", "Osaka", "Kyoto", "Fukuoka"].map(c => `<a class="tile dcard soft" href="#/dest/${c.toLowerCase()}"><span>${c}<small>${cnt(c)} guides</small></span></a>`).join(""), "tiles")}<p class="note"><a href="#/dest" class="lnk">All destinations ${SV(IC.arrow, 14)}</a></p></section>
  <section class="sec"><a class="plancta" href="#/plan?d=hokkaido"><div><span class="kick">Plan</span><b>Let's plan your Hokkaido trip</b><span>When to go · How many days · Where to stay · From the airport · Car or not · Which pass · What to book</span></div><em>Start ${SV(IC.arrow, 16)}</em></a></section>
  ${recentBlock()}`;
  const fill = st => { let ps; if (st === "trip") ps = D.places.filter(p => p.ot && p.ot.ev && avail(p, R) === "on"); else ps = D.places.filter(p => { const e = evInfo(p); return e && e.st === st }); ps.sort((a, b) => evInfo(a).a - evInfo(b).a); $("#seasonRow").innerHTML = ps.length ? row(ps.map(p => card(p, null, false, st === "trip" ? R : null)).join("")) : `<div class="empty">No events from our guides ${st === "trip" ? "on your dates" : "here"} yet.</div>`; $$("#seasonTabs button").forEach(b => b.classList.toggle("on", b.dataset.s === st)) };
  $$("#seasonTabs button").forEach(b => b.onclick = () => fill(b.dataset.s)); fill(R ? "trip" : "now");
  let stSel = T.st || "st-sapporo", mSel = 60;
  const stFill = () => {
    $$("#stChips button").forEach(b => b.classList.toggle("on", b.dataset.st === stSel)); $$("#minTabs button").forEach(b => b.classList.toggle("on", +b.dataset.m === mSel));
    const ck = D.places.map(p => [p, timeFrom(p, stSel)]).filter(x => x[1] && x[1][0] <= mSel).sort((a, b) => a[1][0] - b[1][0]);
    const near = D.places.filter(p => !timeFrom(p, stSel) && km(startLL(stSel), p.ll) <= 3);
    let h = ck.length ? `<p class="note">Checked one-way times from ${esc(stName(stSel))}, from our guides.</p>${row(ck.map(([p, t]) => `<div class="tw"><div class="tot">${SV(IC.clock, 13)} ${fmtMin(t[0])} one way</div>${card(p, stSel)}</div>`).join(""))}` : `<div class="empty">We haven't checked travel times from ${esc(stName(stSel))} for ${mSel} minutes yet.</div>`;
    if (near.length) h += `<div class="grp">Also close to the station · straight line</div>${near.slice(0, 5).map(p => lrow(p, fmtKm(km(startLL(stSel), p.ll)) + " away · " + p.v)).join("")}`;
    h += `<div class="btns pad0"><a class="pri" href="#/explore?from=${stSel}&go=1">Everything from ${esc(stName(stSel))} ${SV(IC.arrow, 15)}</a><a href="#/map?from=${stSel}">${SV(IC.map, 15)} Map</a></div>`;
    $("#stRes").innerHTML = h;
  };
  $$("#stChips button").forEach(b => b.onclick = () => { stSel = b.dataset.st; setTrip({ st: stSel, dest: "hokkaido" }); toast("Staying near " + stName(stSel) + " · saved to your trip"); stFill() });
  $$("#minTabs button").forEach(b => b.onclick = () => { mSel = +b.dataset.m; stFill() }); stFill();
  const sc = $("#story"); window.slide = d => sc.scrollBy({ left: d * sc.clientWidth, behavior: "smooth" });
  sc.onscroll = () => { const i = Math.round(sc.scrollLeft / sc.clientWidth); $$("#dots i").forEach((d, j) => d.classList.toggle("on", i === j)) };
}
function recentBlock() { const r = store.get("recent", []).map(i => PL[i]).filter(Boolean); if (!r.length) return ""; return `<section class="sec"><div class="sh2"><h2>Continue exploring</h2><p class="sub">Recently viewed on this device.</p></div>${row(r.map(p => card(p)).join(""))}</section>` }

// ---------- YOUR TRIP ----------
function tripPage() {
  const T = trip(); const ch = (k, v, n) => `<button class="${T[k] === v ? "on" : ""}" onclick="setTrip({${k}:'${T[k] === v ? "" : v}'});route()">${n}</button>`;
  const nx = n => { const x = new Date(TODAY); x.setDate(x.getDate() + n); return iso(x) };
  V().innerHTML = `<div class="pad narrow"><span class="kick red">Your trip</span><h1>Tell us about your trip</h1><p class="loc">Every page uses this: Discover, Explore, Map, Saved, Plan and Search. Skip anything. It stays on this device.</p></div>
  <div class="q narrow">
   <h3>Where are you going?</h3><div class="chips wrap">${ch("dest", "hokkaido", "Hokkaido")}<span class="chip-off">Tokyo, Osaka, Kyoto: places coming next</span></div>
   <h3>Where are you staying?</h3><div class="chips wrap">${Object.entries(START).map(([k, n]) => ch("st", k, n)).join("")}</div>
   <h3>When are you there?</h3><div class="dates"><label>From<input type="date" id="d1" value="${T.d1 || ""}" min="${iso(TODAY)}"></label><label>To<input type="date" id="d2" value="${T.d2 || ""}" min="${iso(TODAY)}"></label></div>
   <div class="chips wrap"><button onclick="setTrip({d1:'${nx(0)}',d2:'${nx(0)}'});route()">Just today</button><button onclick="setTrip({d1:'${nx(1)}',d2:'${nx(1)}'});route()">Tomorrow</button><button onclick="setTrip({d1:'',d2:''});route()">Flexible / not sure</button></div>
   <h3>Who's travelling?</h3><div class="chips wrap">${Object.entries(WITH).map(([k, n]) => ch("with", k, n)).join("")}</div>
   <h3>Getting around</h3><div class="chips wrap">${ch("car", "nocar", "No car, train and bus")}${ch("car", "car", "With a car")}</div></div>
  <div class="btns narrow pad0"><a class="pri" href="#/">Done ${SV(IC.arrow, 15)}</a><button onclick="store.set('trip',{});tripBtn();route()">Clear my trip</button></div>
  ${Object.keys(T).length ? `<p class="note narrow">Now: ${esc(tripSummary(T) || "Hokkaido")}</p>` : ""}`;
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
  V().innerHTML = `<div class="feed" id="feed">${pool.map((p, i) => { const ot = p.ot || {}; const t = timeFrom(p, "st-sapporo"); return `<section class="fs"><img src="${esc(p.img)}" alt="" ${i > 1 ? 'loading="lazy"' : ""}><div class="fcap"><div class="fmeta">${dateBadge(p)}<span class="floc">${SV(IC.pin, 14)} ${esc(p.area)}, Hokkaido${t ? " · " + fmtMin(t[0]) + " from Sapporo" : ""}</span></div>
   <h2>${esc(p.hook || p.n)}</h2><div class="fname">${esc(p.n)}</div>${ot.best ? `<p><b>Best time:</b> ${esc(ot.best)}</p>` : ""}<div class="fbtn">${heart("places", p.id, "hbtn", 1)}<a href="#/place/${p.id}">Details</a><button onclick="nextFs()">Show me another ↓</button></div></div>${p.credit ? `<span class="fcred">${esc(p.credit)}</span>` : ""}</section>` }).join("")}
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
  <div class="grp">Places</div><div class="list">${cards.map(p => card(p)).join("")}</div>${rest.length ? `<div class="grp">More, photos coming</div>${rest.map(p => lrow(p)).join("")}` : ""}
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
function place(id) {
  const p = PL[id]; if (!p) return notFound(); recent(id);
  const ot = p.ot || {}; const ns = nearestStation(p); const acc = ot.acc; const accSt = acc && acc[0] ? stName(acc[0]) : null; const T = trip();
  const sim = D.places.filter(x => x.id !== id && x.tags.filter(t => p.tags.includes(t)).length >= 2).slice(0, 8);
  const G = groupMentions(p);
  const rowsOT = [["worth", "Worth it?"], ["best", "Best time"], ["long", "How long"], ["combo", "Combine with"], ["watch", "Watch out for"]].filter(([k]) => ot[k]);
  const nearFood = D.places.filter(x => x.id !== id && x.ty === "food" && km(p.ll, x.ll) <= 3), nearSee = D.places.filter(x => x.id !== id && x.ty !== "food" && km(p.ll, x.ll) <= 3);
  const getG = G.get[0] || null; const R = T.d1 ? whenRange("trip") : null;
  const myT = T.st && T.st !== "st-sapporo" ? timeFrom(p, T.st) : null;
  V().innerHTML = `<div class="phero"><div class="ph2">${phImg(p)}${heart("places", id)}</div>${p.credit ? `<div class="credit">${esc(p.credit)}${/credited in our guide/.test(p.credit) ? ` · <a href="${gurl(p.g)}" target="_blank" rel="noopener">see guide</a>` : ""}</div>` : ""}</div>
  <div class="pgrid"><div class="pmain">
  <div class="pad"><div class="badges"><span class="badge" style="color:${TYCOL[p.ty]}">${SV(IC[p.ty], 13)} ${TYNAME[p.ty]}</span>${dateBadge(p, R)}</div><h1>${esc(p.n)}</h1><div class="loc">${esc(p.area)}, Hokkaido${p.approx ? " · map pin is approximate" : ""}</div>
  <p class="big">${esc(p.why)}</p>
  ${rowsOT.length ? `<div class="take"><div class="th">Our Take</div>${rowsOT.map(([k, n]) => `<div class="tr"><b>${n}</b><span>${esc(ot[k])}</span></div>`).join("")}<div class="tsrc">From our guide <a href="${gurl(ot.src)}" target="_blank" rel="noopener">${esc(shortT(ot.src))}</a>${ot.checked ? " · checked " + esc(ot.checked) : ""}</div></div>` : ""}</div>
  <div class="grp">In our guides</div>
  ${G.start.length ? `<div class="sub2">Start here</div><div class="glist">${G.start.map(m => glink(...m)).join("")}</div>` : ""}
  ${G.get.length ? `<div class="sub2">How to get there</div><div class="glist">${G.get.slice(0, 2).map(m => glink(...m)).join("")}</div>` : ""}
  ${G.day.length ? `<div class="sub2">Make it a day</div><div class="glist">${G.day.slice(0, 2).map(m => glink(...m)).join("")}</div>` : ""}
  ${p.mentions.length > 3 ? `<details class="all"><summary>View all ${p.mentions.length} guides that mention it</summary><div class="glist">${p.mentions.map(m => glink(...m)).join("")}</div></details>` : ""}
  </div><aside class="paside">
  <div class="kv">${acc ? `<div><b>Getting there</b><span>${accSt ? `<strong>${esc(accSt)}</strong> · ` : ""}${esc(acc[1])}</span></div>` : ""}
   ${myT ? `<div><b>From ${esc(stName(T.st))}</b><span>${fmtMin(myT[0])} one way · ${esc(myT[1])}</span></div>` : ""}
   ${p.t ? `<div><b>From Sapporo</b><span>${fmtMin(p.t)} one way · ${esc(p.tt || "")}</span></div>` : ""}
   <div><b>Visit</b><span>${esc(p.v)}</span></div><div><b>When</b><span>${esc(p.season)}</span></div>${(p.closed || []).map(c => `<div><b>Closed</b><span>${fmtRange(day0(c[0]), day0(c[1]))}</span></div>`).join("")}<div><b>Access</b><span>${p.car ? "Car needed" : "Train / bus, no car needed"}</span></div></div>
  <p class="note p0">Closest station on the map: ${esc(stName(ns[0]))}, ${fmtKm(ns[1])} in a straight line${acc && acc[0] && acc[0] !== ns[0] ? " (not the one to use)" : ""}.</p>
  <div class="btns">${heart("places", id, "pri", 1)}<a href="https://www.google.com/maps/dir/?api=1&destination=${p.ll[0]},${p.ll[1]}&travelmode=transit" target="_blank" rel="noopener">Directions</a><a href="#/map?p=${id}">${SV(IC.map, 15)} Map</a></div>
  ${(nearFood.length || nearSee.length || getG) ? `<div class="grp">Build around this place</div><div class="build">
   ${getG ? `<a href="${gurl(getG[0], getG[1])}" target="_blank" rel="noopener"><b>How to get there</b><span>${esc(shortT(getG[0]))}</span></a>` : ""}
   ${nearFood.length ? `<a href="#/map?p=${id}&ty=food"><b>Food nearby</b><span>${nearFood.map(x => esc(x.n)).join(" · ")}</span></a>` : ""}
   ${nearSee.length ? `<a href="#/map?p=${id}"><b>Also within 3 km</b><span>${nearSee.map(x => esc(x.n)).join(" · ")}</span></a>` : ""}</div>` : ""}
  <div class="grp">What's around here?</div><div class="chips" id="rad">${[0.5, 1, 3, 5, 10, 30].map(r => `<button data-r="${r}" class="${r === 5 ? "on" : ""}">${r < 1 ? "500 m" : r + " km"}</button>`).join("")}</div><div id="near"></div>
  <p class="note">Straight-line distances, not walking or driving routes.</p></aside></div>
  ${withImg(sim).length ? `<section class="sec"><div class="sh2"><h2>Similar places</h2></div>${row(withImg(sim).map(x => card(x)).join(""))}</section>` : ""}`;
  const near = r => { const n = D.places.filter(x => x.id !== id).map(x => [x, km(p.ll, x.ll)]).filter(x => x[1] <= r).sort((a, b) => a[1] - b[1]); $("#near").innerHTML = n.length ? n.map(([x, d]) => lrow(x, (d < 0.06 ? "Same place" : fmtKm(d) + " away") + " · " + x.v)).join("") : `<div class="empty">Nothing else from our guides within ${r < 1 ? "500 m" : r + " km"} yet.</div>`; $$("#rad button").forEach(b => b.classList.toggle("on", +b.dataset.r === r)) };
  $$("#rad button").forEach(b => b.onclick = () => near(+b.dataset.r)); near(5);
}

// ---------- EXPLORE ----------
const AREAS = { "": "All of Hokkaido", sapporo: "Sapporo", otaru: "Otaru & Yoichi", furano: "Biei & Furano", asahikawa: "Asahikawa & Sounkyo", south: "Onsen south of Sapporo", hakodate: "Hakodate & the south", far: "Tomamu, Niseko & the east" };
const AREA_OF = p => ({ Sapporo: "sapporo", Otaru: "otaru", Yoichi: "otaru", Biei: "furano", Furano: "furano", Asahikawa: "asahikawa", Sounkyo: "asahikawa", Noboribetsu: "south", Jozankei: "south", "Lake Shikotsu": "south", Hakodate: "hakodate", Matsumae: "hakodate" }[p.area] || "far");
const TL = { "180": "A few hours", "360": "Half day", "660": "Full day", "9999": "Overnight" }, HL = { walk: "Walking", transit: "Train & bus", drive: "Driving" };
function exOpts(q) { const T = trip(); return { from: q.get("from") || T.st || "", time: q.get("time") || "", how: q.get("how") || (T.car === "nocar" ? "transit" : ""), area: q.get("area") || "", i: (q.get("i") || "").split(",").filter(Boolean), when: q.get("when") || (T.d1 ? "trip" : "flex") } }
function exploreResults(o) {
  const from = o.from || "st-sapporo", av = o.time ? +o.time : 0, R = whenRange(o.when); const res = { ok: [], tight: [], near: [], unv: [], no: [], off: [] };
  for (const p of D.places) {
    const e = evInfo(p); if (e && e.st === "past") continue;
    if (o.area && AREA_OF(p) !== o.area) continue;
    if (o.i.length && !o.i.some(i => p.tags.includes(i) || p.ty === i)) continue;
    if (o.how === "transit" && p.car) continue;
    const a = avail(p, R); if (a === "off") { res.off.push([p, 0]); continue }
    if (!R && e && e.st === "ahead") { res.off.push([p, 0]); continue }
    const d = km(startLL(from), p.ll), vis = VISIT(p.v), t = timeFrom(p, from);
    if (o.how === "walk" && d > 2.5) continue;
    if (!av || av === 9999) { (t ? res.ok : d < 3 ? res.near : res.unv).push([p, d]); continue }
    if (vis >= 9999) { res.no.push([p, d]); continue }
    if (t && o.how !== "drive" && o.how !== "walk") { const tot = 2 * t[0] + vis; if (tot + 60 <= av) res.ok.push([p, d, tot]); else if (tot <= av) res.tight.push([p, d, tot]); else res.no.push([p, d, tot]) }
    else if (d < 3) res.near.push([p, d]);
    else if (2 * (d / 80 * 60) + vis > av) res.no.push([p, d]);
    else res.unv.push([p, d]);
  }
  const byT = (a, b) => ((timeFrom(a[0], from) || [999])[0]) - ((timeFrom(b[0], from) || [999])[0]);
  res.ok.sort(byT); res.tight.sort(byT); res.near.sort((a, b) => a[1] - b[1]); res.unv.sort((a, b) => a[1] - b[1]);
  return res;
}
const exSummary = o => [o.from ? START[o.from] : "Sapporo Station", whenLabel(o.when), TL[o.time] || "Any length", HL[o.how] || "Any transport", o.area ? AREAS[o.area] : "", o.i.length ? o.i.length + " interests" : ""].filter(Boolean).join(" · ");
function explore() {
  const q = qs(); const o = exOpts(q); const view = q.get("v") || "cards", go = q.get("go");
  window.__set = (k, v) => { const n = qs(); if (v) n.set(k, v); else n.delete(k); if (k === "from" && v) setTrip({ st: v }); location.hash = "#/explore?" + n.toString() };
  const INT = [["nature", "Nature"], ["food", "Food"], ["onsen", "Onsen"], ["snowplay", "Snow"], ["kids", "Kids"], ["views", "Views"], ["free", "Free"], ["unreal", "Unreal places"]];
  const chip = (k, v, lab, on) => `<button class="${on ? "on" : ""}" onclick="__set('${k}','${on ? "" : v}')">${lab}</button>`;
  if (go) {
    const res = exploreResults(o); const from = o.from || "st-sapporo"; const av = +o.time || 0; const R = whenRange(o.when);
    let html = `<div class="narrow"><div class="sumbar"><span>${SV(IC.pin, 15)} ${esc(exSummary(o))}</span><button onclick="__set('go','')">Edit</button></div>
    <div class="seg">${["cards", "list", "map"].map(v => `<button class="${view === v ? "on" : ""}" onclick="${v === "map" ? `location.hash='#/map?ex='+encodeURIComponent(qs().toString())` : `__set('v','${v}')`}">${v === "cards" ? "Cards" : v === "list" ? "List" : "Map"}</button>`).join("")}</div></div>`;
    const totTxt = x => { const t = timeFrom(x[0], from); return x[2] ? `${fmtMin(t[0])} each way · ${fmtMin(x[2])} in total` : (t ? fmtMin(t[0]) + " one way" : "") };
    const plain = s => s.replace(/<[^>]+>/g, "").trim();
    const sec = (title, arr, note, mk) => arr.length ? `<div class="grp">${title} (${arr.length})</div>${note ? `<p class="note">${note}</p>` : ""}${view === "list" ? arr.map(x => lrow(x[0], plain(mk(x)), R)).join("") : `<div class="list">${arr.filter(x => x[0].img).map(x => `<div class="tw">${mk(x) ? `<div class="tot">${mk(x)}</div>` : ""}${card(x[0], from, false, R)}</div>`).join("")}</div>${arr.filter(x => !x[0].img).map(x => lrow(x[0], plain(mk(x)), R)).join("")}`}` : "";
    html += sec(`<span class="lvl g"></span>Comfortable`, res.ok, av && av < 9999 ? `Fits ${fmtMin(av)} with at least an hour to spare for waiting and changes.` : `Checked travel times from ${esc(stName(from))}.`, totTxt);
    html += sec(`<span class="lvl o"></span>Possible but tight`, res.tight, `Fits on paper, with under an hour to spare: plan around the timetable.`, x => `${SV(IC.warn, 13)} ${totTxt(x)} · tight for ${fmtMin(av)}`);
    html += sec(`Close to ${esc(stName(from))}`, res.near, `Within 3 km in a straight line. Walking time not checked.`, x => fmtKm(x[1]) + " straight line · " + x[0].v);
    html += sec(`<span class="lvl w"></span>Travel time not checked`, res.unv, `No checked journey time from ${esc(stName(from))} yet${o.how === "drive" ? " (driving times aren't in our guides yet)" : ""}. Shown by straight-line distance.`, x => fmtKm(x[1]) + " straight line · " + x[0].v);
    if (res.no.length) html += `<details class="all"><summary>Doesn't fit this time (${res.no.length})</summary><p class="note p0">Checked travel times, or too far even at 80 km/h in a straight line.</p>${res.no.map(x => lrow(x[0], (timeFrom(x[0], from) ? fmtMin(timeFrom(x[0], from)[0]) + " each way · " : fmtKm(x[1]) + " away · ") + x[0].v)).join("")}</details>`;
    if (res.off.length) html += `<details class="all"><summary>${R ? "Not on your dates" : "Later in the season"} (${res.off.length})</summary>${res.off.map(x => lrow(x[0], x[0].area + " · " + x[0].v, R)).join("")}</details>`;
    if (R) html += `<p class="note">Dates are checked for events and for closures our guides list. Other places: check opening days before you go.</p>`;
    if (!res.ok.length && !res.tight.length && !res.near.length && !res.unv.length) html += `<div class="empty">Nothing matches all of that. Try more time, another date, or remove an interest.</div>`;
    V().innerHTML = html; return;
  }
  const W = { flex: "Flexible", today: "Today", tomorrow: "Tomorrow", weekend: "This weekend" }; if (trip().d1) W.trip = "My trip dates";
  V().innerHTML = `<div class="pad narrow"><h1>Explore</h1><p class="loc">Answer what you like, skip the rest.${trip().st ? " Filled in from your trip." : ""}</p></div>
  <div class="q narrow"><h3>Where are you starting from?</h3><div class="chips wrap">${Object.entries(START).map(([k, n]) => chip("from", k, n, o.from === k)).join("")}</div>
  <h3>When are you visiting?</h3><div class="chips wrap">${Object.entries(W).map(([v, n]) => chip("when", v, n, o.when === v)).join("")}<label class="dpick ${o.when.startsWith("d:") ? "on" : ""}">${SV(IC.cal, 14)} <input type="date" min="${iso(TODAY)}" value="${o.when.startsWith("d:") ? o.when.slice(2) : ""}" onchange="__set('when','d:'+this.value)"></label></div>
  <h3>How much time do you have in total?</h3><div class="chips wrap">${Object.entries(TL).map(([v, n]) => chip("time", v, n, o.time === v)).join("")}</div>
  <h3>How are you travelling?</h3><div class="chips wrap">${Object.entries(HL).map(([v, n]) => chip("how", v, n, o.how === v)).join("")}</div>
  <h3>Where do you want to go?</h3><div class="chips wrap">${Object.entries(AREAS).map(([k, n]) => chip("area", k, n, o.area === k)).join("")}<a href="#/dest">Other destinations</a></div>
  <h3>What interests you?</h3><div class="chips wrap">${INT.map(([k, n]) => { const on = o.i.includes(k); const nx = on ? o.i.filter(x => x !== k) : [...o.i, k]; return `<button class="${on ? "on" : ""}" onclick="__set('i','${nx.join(",")}')">${n}</button>` }).join("")}</div></div>
  <button class="go narrow" onclick="__set('go','1')">Show me places ${SV(IC.arrow, 16)}</button>`;
}

// ---------- SEARCH (intent first) ----------
const REG = [["Hokkaido", /\b(hokkaido|sapporo|otaru|hakodate|biei|furano|asahikawa|niseko|noboribetsu|jozankei|chitose|tomamu|sounkyo|abashiri|yoichi|shikotsu|teine|moiwa|susukino|odori)\b/], ["Tokyo", /\b(tokyo|shibuya|shinjuku|asakusa|ueno|ginza|akihabara|narita|haneda)\b/], ["Osaka", /\b(osaka|namba|umeda|dotonbori|shinsaibashi|kansai|usj)\b/], ["Kyoto", /\b(kyoto|arashiyama|gion|fushimi)\b/], ["Fukuoka", /\b(fukuoka|hakata|tenjin)\b/], ["Nara", /\bnara\b/], ["Hiroshima", /\b(hiroshima|miyajima)\b/], ["Nagoya", /\bnagoya\b/], ["Okinawa", /\b(okinawa|naha)\b/], ["Kobe", /\bkobe\b/]];
const AREA_WORDS = { sapporo: "Sapporo", otaru: "Otaru", yoichi: "Yoichi", biei: "Biei", furano: "Furano", asahikawa: "Asahikawa", sounkyo: "Sounkyo", noboribetsu: "Noboribetsu", jozankei: "Jozankei", hakodate: "Hakodate", niseko: "Niseko", tomamu: "Tomamu", abashiri: "Abashiri", shikotsu: "Lake Shikotsu", matsumae: "Matsumae" };
const ORIGIN = { sapporo: "st-sapporo", otaru: "st-otaru", asahikawa: "st-asahikawa", hakodate: "st-hakodate", chitose: "st-chitose", airport: "st-chitose" };
function parseQ(q) {
  const l = " " + q.toLowerCase().replace(/[’']/g, "'") + " "; const c = { region: null, area: null, from: null, it: new Set(), cond: [], place: null };
  for (const [r, re] of REG) if (re.test(l)) { c.region = r; break }
  const aw = Object.keys(AREA_WORDS).filter(w => new RegExp("\\b" + w + "\\b").test(l));
  let best = null; for (const p of D.places) { for (const a of [p.n, ...(p.al || [])]) { const x = a.toLowerCase().replace(/ \(.*\)/, ""); if (x.length > 3 && l.includes(x) && (!best || x.length > best[1])) best = [p, x.length] } } c.place = best && best[0];
  const GENERIC = /^(food|market|markets|onsen|kids|snow|park|parks|museum|night|view|views|trip|days|hotel|hotels|winter|summer|things|places|activities|free|lights|festival|without)$/;
  if (!c.place) { const toks = l.trim().split(/\s+/).filter(t => t.length > 3 && !AREA_WORDS[t] && !GENERIC.test(t)); if (toks.length && toks.length <= 2) for (const p of D.places) { const n = p.n.toLowerCase(); if (toks.every(t => n.includes(t))) { c.place = p; break } } }
  if (/\b(airport|how to get|get to|getting (to|from|around)|train|bus|jr|subway|transfer|ferry|shinkansen|limousine|taxi|ic card|suica|luggage)\b/.test(l) || (/\b\w+ to \w+\b/.test(l) && /\bto (sapporo|otaru|hakodate|asahikawa|furano|niseko|tokyo|osaka|kyoto)\b/.test(l))) c.it.add("transport");
  if (/(where to stay|stay in|staying in|hotel|hotels|ryokan|accommodation|where should i stay|area to stay)/.test(l)) c.it.add("stay");
  if ((/\b\d+\s*(?:-|to|or)?\s*\d*\s*(day|days|night|nights)\b/.test(l) && !/day trip/.test(l)) || /itinerary|how many days|route/.test(l)) c.it.add("itinerary");
  if (/(worth it|worth\b|\bvs\b|versus|which (one|pass|ticket)|\bpass\b|or not)/.test(l)) c.it.add("compare");
  if (/(day trip|day-trip|half day|one day|1 day)/.test(l)) c.it.add("daytrip");
  if (/\b(near|around|nearby|close to|things to do)\b/.test(l)) c.it.add("nearby");
  const fromM = l.match(/\bfrom (sapporo|otaru|asahikawa|hakodate|chitose|the airport|airport)\b/) || l.match(/\b(sapporo|otaru|asahikawa|hakodate) (?=day trip|half day)/) || (c.it.has("nearby") && l.match(/\b(?:near|around) (sapporo|otaru|asahikawa|hakodate)\b/));
  if (fromM && !c.it.has("transport")) c.from = ORIGIN[fromM[1].replace("the ", "")];
  if (!c.from && (c.it.has("daytrip") || c.it.has("nearby")) && c.region === "Hokkaido" && trip().st && !aw.length) c.from = trip().st;
  if (aw.length && !c.from) c.area = AREA_WORDS[aw[0]];
  if (/(without (a )?car|no car|car[- ]free|by train|public transport)/.test(l)) c.cond.push(["nocar", "No car"]);
  if (/(kid|child|family|families)/.test(l)) c.cond.push(["kids", "With kids"]);
  if (/(onsen|hot spring)/.test(l)) c.cond.push(["onsen", "Onsen"]);
  if (/(snow|sled|tubing)/.test(l)) c.cond.push(["snowplay", "Snow"]);
  if (/(food|eat|market|seafood|breakfast|ramen|lamb|sushi|dinner|lunch)/.test(l)) { c.cond.push(["food", "Food"]); c.it.add("food") }
  if (/\bfree\b/.test(l)) c.cond.push(["free", "Free"]);
  if (c.cond.some(x => ["kids", "onsen", "snowplay", "free"].includes(x[0]))) c.it.add("activity");
  if (c.place && !c.it.has("transport") && !c.it.has("stay")) c.it.add("place");
  return c;
}
const GK_FOR = { transport: "transport", stay: "stay", daytrip: "daytrip", food: "food", itinerary: "plan", activity: "todo", nearby: "todo" };
function search() {
  const q = decodeURIComponent((location.hash.split("q=")[1] || "")).trim(); const c = parseQ(q);
  const STOP = ["the", "to", "in", "a", "an", "of", "and", "for", "from", "with", "what", "where", "how", "can", "do", "is", "my", "without", "no", "car", "day", "days", "trip", "near", "best", "things", "worth", "it", "get", "stay", "go"];
  const toks = q.toLowerCase().split(/[^\w']+/).filter(t => t.length > 1 && !STOP.includes(t));
  const sc = (txt, title) => { txt = txt.toLowerCase(); title = (title || "").toLowerCase(); let s = 0; for (const t of toks) { if (title.includes(t)) s += 5; else if (txt.includes(t)) s += 2; else s -= 3 } return s };
  let html = `<div class="narrow"><form class="search-in" onsubmit="location.hash='#/search?q='+encodeURIComponent(this.q.value);return false">${SV(IC.search, 18)}<input name="q" value="${esc(q)}" placeholder="Try: airport to Sapporo" ${q ? "" : "autofocus"}><button class="addb">Search</button></form>`;
  if (!q) { html += `<div class="grp">Try</div><div class="intent">${["airport to Sapporo", "Sapporo food", "Sapporo day trip without car", "day trips from Otaru without a car", "Otaru Canal", "snow activities for kids", "Hokkaido 5 days", "Hokkaido rail pass worth it", "where to stay in Sapporo", "Osaka day trips"].map(x => `<a href="#/search?q=${encodeURIComponent(x)}">${x}</a>`).join("")}</div></div>`; V().innerHTML = html; return }
  const condTags = c.cond.map(x => x[0]); const it = c.it;
  const chips = []; if (c.from) chips.push(SV(IC.station, 13) + " From " + stName(c.from)); else if (c.area) chips.push(SV(IC.pin, 13) + " " + c.area); else if (c.region) chips.push(SV(IC.pin, 13) + " " + c.region);
  const IT = { transport: "Getting there", stay: "Where to stay", itinerary: "Trip length", compare: "Is it worth it", daytrip: "Day trip", place: "Place", nearby: "Nearby" };
  [...it].filter(x => IT[x]).forEach(x => chips.push(IT[x])); c.cond.forEach(x => chips.push(x[1]));
  if (chips.length) html += `<div class="chips">${chips.map(x => `<span class="cchip">${x}</span>`).join("")}</div>`;
  html += `</div>`;
  const regRe = c.region ? REG.find(r => r[0] === c.region)[1] : null;
  const inReg = (s, g) => !c.region || g.city === c.region || regRe.test(s.replace(/-/g, " "));
  const want = new Set([...it].map(x => GK_FOR[x]).filter(Boolean)); if (it.has("compare")) want.add("transport");
  const gscore = (s, g) => { let v = sc([g.t, g.c, g.city, g.cat, s.replace(/-/g, " ")].join(" "), g.t + " " + s.replace(/-/g, " ")); if (want.has(g.k)) v += 8; if (it.has("itinerary") && /days|day-plan|one-day/.test(s)) v += 8; if (it.has("compare") && /worth|which|pays|or-|vs/.test(s)) v += 7; if (c.from) { const w = c.from.replace("st-", ""); if (s.includes("from-" + w)) v += 8; else if (s.includes(w)) v += 2 } if (condTags.includes("nocar") && /without-a-car|train|bus/.test(s)) v += 3; if (condTags.includes("kids") && /kids|family|families/.test(s)) v += 4; if (c.area && s.includes(c.area.toLowerCase().split(" ").pop())) v += 2; if (it.has("transport") && /airport/.test(q.toLowerCase()) && /airport/.test(s)) v += 6; if (it.has("stay") && (/where-to-stay/.test(s) || /^where to stay/i.test(g.t || ""))) v += 7; if (it.has("daytrip") && /day-trip|one-day|half-day|extra-day/.test(s)) v += 5; if (it.has("daytrip") && c.region && s.includes("from-" + c.region.toLowerCase())) v += 4; return v };
  const gall = Object.entries(D.guides).filter(([s, g]) => inReg(s, g)).map(([s, g]) => [s, g, gscore(s, g)]).filter(x => x[2] > 0).sort((a, b) => b[2] - a[2]);
  const top = gall.length ? gall[0][2] : 0; const gIn = gall.filter(x => x[2] >= Math.min(top - 9, 6) || x[2] >= 10);
  const gOut = c.region ? Object.entries(D.guides).filter(([s, g]) => !inReg(s, g)).map(([s, g]) => [s, g, gscore(s, g)]).filter(x => x[2] >= 8).sort((a, b) => b[2] - a[2]) : [];
  let pls = [], foodX = [], plTitle = "Recommended places", plNote = "";
  const answerIntent = it.has("transport") || it.has("stay") || it.has("itinerary") || it.has("compare");
  if ((!c.region || c.region === "Hokkaido") && (!answerIntent || c.place)) {
    const from = c.from;
    let cand = D.places.filter(p => (!evInfo(p) || evInfo(p).st !== "past"));
    if (c.area) { const sl = (D.stations["st-" + c.area.toLowerCase()] || {}).ll; cand = cand.filter(p => p.area === c.area || (sl && km(p.ll, sl) <= 12)) }
    for (const t of condTags) cand = cand.filter(p => t === "nocar" ? !p.car : t === "food" ? (p.ty === "food" || p.tags.includes("food")) : (p.tags.includes(t) || p.ty === t));
    if (it.has("daytrip") && from) cand = cand.filter(p => km(startLL(from), p.ll) > 3 && (timeFrom(p, from) ? timeFrom(p, from)[0] <= 150 : km(startLL(from), p.ll) <= 130));
    if (!condTags.length && !c.area && !from && !it.has("daytrip") && !it.has("nearby")) cand = cand.filter(p => sc([p.n, p.area, p.why, p.tags.join(" ")].join(" "), p.n + " " + p.area) > 0);
    if (c.place && !condTags.length && !it.has("daytrip")) cand = cand.filter(p => p !== c.place && km(p.ll, c.place.ll) <= 3);
    const key = p => { let k = 0; if (condTags.includes("food")) k += p.ty === "food" ? 0 : 500; if (from) { const t = timeFrom(p, from); k += t ? t[0] : 200 + km(startLL(from), p.ll) } else if (c.area) { const sl = (D.stations["st-" + c.area.toLowerCase()] || {}).ll; k += sl ? km(p.ll, sl) : 0 } else k += -sc([p.n, p.area, p.why, p.tags.join(" ")].join(" "), p.n); if (trip().with === "family" && p.tags.includes("kids")) k -= 5; return k };
    pls = cand.sort((a, b) => key(a) - key(b));
    if (condTags.includes("food")) { foodX = pls.filter(p => p.ty !== "food"); pls = pls.filter(p => p.ty === "food") }
    if (from) { plTitle = it.has("daytrip") ? `Day trips from ${stName(from)}` : `From ${stName(from)}`; plNote = from === "st-sapporo" ? "Checked one-way times from Sapporo Station." : `Times shown only where our guides give them from ${stName(from)}; the rest by straight-line distance.` }
    else if (c.area) plTitle = (condTags.includes("food") ? "Food in " : "Places in and around ") + c.area;
    if (c.place) plTitle = "Also within 3 km";
  }
  const sub = p => { const from = c.from; if (from) { const t = timeFrom(p, from); const sn = stName(from).replace(" Station", ""); return (t ? fmtMin(t[0]) + " from " + sn : fmtKm(km(startLL(from), p.ll)) + " from " + sn + " · time not checked") + " · " + p.v } return p.area + " · " + TYNAME[p.ty] + " · " + p.v };
  const plBlock = () => pls.length ? `<div class="grp">${esc(plTitle)} (${pls.length})</div>${plNote ? `<p class="note">${esc(plNote)}</p>` : ""}${pls.slice(0, 8).map(p => lrow(p, sub(p))).join("")}${pls.length > 8 ? `<details class="all"><summary>${pls.length - 8} more</summary>${pls.slice(8).map(p => lrow(p, sub(p))).join("")}</details>` : ""}` : "";
  const fxBlock = () => foodX.length ? `<div class="grp">Food and drink experiences (${foodX.length})</div>${foodX.map(p => lrow(p, sub(p))).join("")}` : "";
  const gBlock = (skip = 0, title) => gIn.length > skip ? `<div class="grp">${title || "Guides" + (c.region ? " for " + c.region : "")} (${gIn.length - skip})</div><div class="glist">${gIn.slice(skip, skip + 6).map(([s]) => glink(s)).join("")}</div>${gIn.length > skip + 6 ? `<details class="all"><summary>Show ${gIn.length - skip - 6} more guides</summary><div class="glist">${gIn.slice(skip + 6, skip + 40).map(([s]) => glink(s)).join("")}</div></details>` : ""}` : "";
  const cls = (!c.region || c.region === "Hokkaido") ? COLS.filter(x => !x.reel).map(x => [x, condTags.filter(t => ({ nocar: "nocar", kids: "kids", onsen: "relax", food: "eat", snowplay: "snow-no-ski" })[t] === x.id).length * 6 + (it.has("daytrip") && !c.from && ["nocar", "oneday"].includes(x.id) ? 6 : 0)]).filter(x => x[1] > 0).sort((a, b) => b[1] - a[1]) : [];
  const clBlock = () => cls.length ? `<div class="grp">Collections</div>${row(cls.slice(0, 4).map(([x]) => tile(x)).join(""), "tiles")}` : "";
  let body = "";
  if (c.place && !answerIntent && !condTags.length && !it.has("daytrip")) {
    const p = c.place; body += `<div class="grp">Best match</div><div class="list one">${card(p)}</div><div class="grp">In our guides</div><div class="glist">${p.mentions.slice(0, 4).map(m => glink(...m)).join("")}</div>` + plBlock();
  } else if (answerIntent) {
    if (gIn.length) body += answerCard(gIn[0][0]) + gBlock(1, "More guides on this");
    if (pls.length && c.place) body += plBlock();
  } else {
    body += plBlock() + fxBlock() + clBlock() + gBlock();
  }
  if (gOut.length) body += `<details class="all"><summary>Similar in other regions (${gOut.length})</summary><div class="glist">${gOut.slice(0, 8).map(([s]) => glink(s)).join("")}</div></details>`;
  if (!body.trim()) body = `<div class="empty">Nothing matches “${esc(q)}” yet. Try fewer words, or <a class="lnk" href="#/explore">explore by interest</a>.</div>`;
  html += `<div class="narrow">${body}<p class="note">Searching ${Object.keys(D.guides).length} guides and ${D.places.length} Hokkaido places (other regions: guides only, for now).</p></div>`;
  V().innerHTML = html;
}

// ---------- DESTINATIONS ----------
function hub(slug) {
  if (slug !== "hokkaido") return cityLite(slug);
  const hk = Object.entries(D.guides).filter(([, g]) => g.city === "Hokkaido");
  const firstG = ["sapporo-winter-things-i-wish-i-knew", "hokkaido-winter-3-5-or-7-days", "new-chitose-airport-to-sapporo", "sapporo-where-to-stay-first-trip", "hokkaido-without-a-car-in-winter"].filter(s => D.guides[s]);
  const day = withImg(D.places.filter(isDay)).sort((a, b) => a.t - b.t);
  const by = k => hk.filter(([s, g]) => g.k === k).map(([s]) => s);
  const S = [["first", "First time"], ["season", "This winter"], ["day", "Day trips"], ["nocar", "No car"], ["kids", "Kids"], ["eat", "Food"], ["stay", "Stay"], ["move", "Getting around"]];
  V().innerHTML = `<div class="hub"><img src="${esc(PL["otaru-canal"].img)}" alt=""><div class="hubin"><span class="kick">Destination</span><h1>Hokkaido</h1><div class="hs">${hk.length} guides · ${D.places.length} places on the map</div></div></div>
  <div class="chips">${S.map(([a, n]) => `<button onclick="document.getElementById('${a}').scrollIntoView({behavior:'smooth'})">${n}</button>`).join("")}<a href="#/map">${SV(IC.map, 14)} Map</a></div>
  <section class="sec" id="first"><div class="sh2"><h2>First time in Hokkaido</h2><p class="sub">Start with these.</p></div><div class="glist">${firstG.map(s => glink(s)).join("")}</div></section>
  <section class="sec" id="season"><div class="sh2"><h2>Hokkaido this winter</h2></div>${row(withImg(D.places.filter(p => { const e = evInfo(p); return e && (e.st === "now" || e.st === "soon") })).map(p => card(p)).join(""))}</section>
  <section class="sec" id="day"><div class="sh2"><h2>Day trips from Sapporo</h2><p class="sub">Sorted by checked travel time from Sapporo Station.</p></div>${row(day.map(p => card(p, "st-sapporo")).join(""))}</section>
  <section class="sec" id="nocar"><div class="sh2"><h2>No car? No problem.</h2></div>${row(withImg(colPlaces(COL("nocar"))).map(p => card(p)).join(""))}</section>
  <section class="sec" id="kids"><div class="sh2"><h2>With kids</h2></div>${row(withImg(colPlaces(COL("kids"))).map(p => card(p)).join(""))}</section>
  <section class="sec" id="eat"><div class="sh2"><h2>Eat like a local</h2></div><div class="list">${colPlaces(COL("eat")).filter(p => p.img).map(p => card(p)).join("")}</div>${colPlaces(COL("eat")).filter(p => !p.img).map(p => lrow(p)).join("")}</section>
  <section class="sec" id="stay"><div class="sh2"><h2>Where to stay</h2></div><div class="glist">${by("stay").map(s => glink(s)).join("")}</div></section>
  <section class="sec" id="move"><div class="sh2"><h2>Getting around</h2></div><div class="glist">${by("transport").slice(0, 8).map(s => glink(s)).join("")}</div></section>
  <section class="sec"><div class="sh2"><h2>All Hokkaido guides</h2></div><details class="all"><summary>Show all ${hk.length}</summary><div class="glist">${hk.map(([s]) => glink(s)).join("")}</div></details></section>`;
}
function cityLite(slug) {
  const city = slug[0].toUpperCase() + slug.slice(1); const gs = Object.entries(D.guides).filter(([, g]) => g.city === city);
  const cats = {}; gs.forEach(([s, g]) => (cats[g.cat || "Guides"] = cats[g.cat || "Guides"] || []).push(s));
  V().innerHTML = `<div class="pad narrow"><span class="badge">Coming next in the pilot</span><h1>${esc(city)}</h1><p class="loc">${gs.length} guides. Places and the map come after Hokkaido.</p></div>
  ${Object.entries(cats).sort((a, b) => b[1].length - a[1].length).map(([c, l]) => `<section class="sec"><div class="sh2"><h2>${esc(c)}</h2><p class="sub">${l.length} guides</p></div><div class="glist">${l.slice(0, 4).map(s => glink(s)).join("")}</div>${l.length > 4 ? `<details class="all"><summary>All ${l.length}</summary><div class="glist">${l.slice(4).map(s => glink(s)).join("")}</div></details>` : ""}</section>`).join("")}`;
}
function dests() {
  const cnt = c => Object.values(D.guides).filter(g => g.city === c).length;
  const others = ["Tokyo", "Osaka", "Kyoto", "Fukuoka", "Hiroshima", "Nara", "Nagoya", "Kobe", "Okinawa", "Kanazawa"];
  V().innerHTML = `<div class="pad narrow"><h1>Destinations</h1></div>${row(`<a class="tile dcard" href="#/dest/hokkaido"><img src="${esc(PL["otaru-canal"].img)}" alt=""><span>Hokkaido<small>${cnt("Hokkaido")} guides · ${D.places.length} places</small></span></a>`, "tiles")}
  <div class="grp">Guides only, places coming next</div><div class="glist">${others.filter(cnt).map(c => `<a class="gl" href="#/dest/${c.toLowerCase()}"><div class="gi">${SV(IC.pin, 22)}</div><div><div class="gt">${c}</div><div class="gs">${cnt(c)} guides</div></div></a>`).join("")}</div>`;
}

// ---------- PLAN ----------
const STEPS = [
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
  if (!d) { V().innerHTML = `<div class="pad narrow"><h1>Let's plan your Japan trip</h1><p class="loc">Where are you going?</p></div><div class="destpick narrow">${[["hokkaido", "Hokkaido", "otaru-canal"], ["tokyo", "Tokyo"], ["osaka", "Osaka"], ["kyoto", "Kyoto"]].map(([k, n, im]) => `<a href="#/plan?d=${k}">${im ? `<img src="${esc(PL[im].img)}" alt="">` : ""}<span>${n}${im ? "<small>Step-by-step plan</small>" : "<small>Guides by topic</small>"}</span></a>`).join("")}<a href="#/" class="ns"><span>Not sure yet?<small>Get inspired first</small></span></a></div>`; return }
  if (d !== "hokkaido") { location.replace("#/dest/" + d); return }
  if (T.dest !== "hokkaido") setTrip({ dest: "hokkaido" });
  const R = T.d1 ? whenRange("trip") : null; const evs = R ? D.places.filter(p => p.ot && p.ot.ev && avail(p, R) === "on") : [];
  V().innerHTML = `<div class="pad narrow"><span class="kick red">Hokkaido</span><h1>Plan your Hokkaido trip</h1><p class="loc">${done.length} of ${STEPS.length} done · tick each step when it's sorted</p><div class="prog"><i style="width:${done.length / STEPS.length * 100}%"></i></div></div>
  <div class="narrow">${tripBar() || `<a class="tripbar empty" href="#/trip">${SV(IC.bag, 16)}<span><b>Add your dates and station</b> so every step fits your trip</span><em>Add</em></a>`}
  ${STEPS.map(([k, t, ans, gs, col], i) => `<section class="step ${done.includes(k) ? "done" : ""}"><div class="sh"><span class="n">${String(i + 1).padStart(2, "0")}</span><h3>${t}</h3><button onclick="tick('${k}')">${done.includes(k) ? "Done ✓" : "Mark done"}</button></div>
   ${k === "when" && R ? `<p class="ans mine">Your dates: <b>${fmtRange(R[0], R[1])}</b>. ${evs.length ? "On then: " + evs.map(p => `<a class="lnk" href="#/place/${p.id}">${esc(p.n)}</a>`).join(", ") + "." : "None of the events in our guides run on those dates."}</p>` : ""}
   <p class="ans">${esc(ans || (D.guides[gs[0]] || {}).c || "")}</p><div class="glist">${gs.filter(s => D.guides[s]).map(s => glink(s)).join("")}</div>${col ? `<a class="lnk sm" href="#/c/${col}">See the places: ${esc(COL(col).t)} ${SV(IC.arrow, 13)}</a>` : ""}</section>`).join("")}</div>`;
}
window.tick = k => { const d = store.get("planDone", []); const i = d.indexOf(k); i >= 0 ? d.splice(i, 1) : d.push(k); store.set("planDone", d); route() };

// ---------- MY JAPAN ----------
function savedPage() {
  const s = saved(); const ps = s.places.map(i => PL[i]).filter(Boolean); const tab = qs().get("t") || "places"; const T = trip(); const st = T.st || "st-sapporo";
  const cols = store.get("cols", {});
  const near = D.places.filter(p => !s.places.includes(p.id) && ps.some(x => km(x.ll, p.ll) <= 10));
  const tagc = {}; ps.forEach(p => p.tags.forEach(t => tagc[t] = (tagc[t] || 0) + 1)); const topT = Object.entries(tagc).sort((a, b) => b[1] - a[1]).slice(0, 2).map(x => x[0]);
  const like = D.places.filter(p => !s.places.includes(p.id) && !near.includes(p) && topT.some(t => p.tags.includes(t)));
  const tsub = p => { const t = timeFrom(p, st); const sn = stName(st).replace(" Station", ""); return p.v + " · " + (t ? fmtMin(t[0]) + " from " + sn : fmtKm(km(startLL(st), p.ll)) + " from " + sn) };
  let html = `<div class="pad narrow"><h1>My Japan</h1><p class="loc">Saved on this device · no account needed${T.st ? " · times from " + esc(stName(st)) : ""}</p></div>
  <div class="narrow"><div class="seg">${[["places", "Places " + ps.length], ["lists", "My lists"], ["recent", "Recent"]].map(([k, n]) => `<button class="${tab === k ? "on" : ""}" onclick="location.hash='#/saved?t=${k}'">${n}</button>`).join("")}</div>`;
  if (tab === "places") {
    if (!ps.length) html += `<div class="empty">Tap the heart on any place to keep it here. <a class="lnk" href="#/inspire">Get inspired</a></div>`;
    else {
      html += `<div class="btns pad0"><a class="pri" href="#/map?saved=1">${SV(IC.map, 16)} My places on the map</a></div>`;
      const by = {}; ps.forEach(p => (by[p.area] = by[p.area] || []).push(p));
      for (const [a, l] of Object.entries(by)) html += `<div class="grp">${esc(a)} · ${l.length}</div>${l.map(p => lrow(p, tsub(p), T.d1 ? whenRange("trip") : null)).join("")}`;
      const first = ps[0]; const fn = D.places.filter(x => x.id !== first.id && km(first.ll, x.ll) <= 3);
      if (fn.length) html += `<section class="sec"><div class="sh2"><h2>Build around ${esc(first.n)}</h2><p class="sub">Within 3 km, from our guides.</p></div>${fn.map(x => lrow(x, fmtKm(km(first.ll, x.ll)) + " · " + TYNAME[x.ty] + " · " + x.v)).join("")}<a class="lnk sm" href="#/place/${first.id}">How to get there and Our Take ${SV(IC.arrow, 13)}</a></section>`;
    }
  } else if (tab === "lists") {
    html += `<form class="search-in" onsubmit="newList(this.n.value);return false"><input name="n" placeholder="New list, e.g. Hokkaido Feb 2027"><button class="addb">Add</button></form>`;
    const names = Object.keys(cols);
    if (!names.length) html += `<div class="empty">Make lists like “Hokkaido with kids” and add your saved places to them.</div>`;
    for (const n of names) html += `<div class="grp">${esc(n)} · ${cols[n].length}</div>${cols[n].map(i => PL[i]).filter(Boolean).map(p => lrow(p)).join("") || `<p class="note">Empty. Add from your saved places:</p>`}<div class="chips wrap">${ps.filter(p => !cols[n].includes(p.id)).map(p => `<button onclick="addTo('${esc(n)}','${p.id}')">+ ${esc(p.n)}</button>`).join("")}</div>`;
  } else { const r = store.get("recent", []).map(i => PL[i]).filter(Boolean); html += r.length ? r.map(p => lrow(p)).join("") : `<div class="empty">Places you open will show up here.</div>` }
  html += `</div>`;
  if (tab === "places" && ps.length) { if (withImg(near).length) html += `<section class="sec"><div class="sh2"><h2>Near your saved places</h2><p class="sub">Within 10 km in a straight line, not saved yet.</p></div>${row(withImg(near).map(p => card(p)).join(""))}</section>`; if (withImg(like).length) html += `<section class="sec"><div class="sh2"><h2>More like what you saved</h2></div>${row(withImg(like).slice(0, 8).map(p => card(p)).join(""))}</section>` }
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
function notFound() { V().innerHTML = `<div class="empty">Not found. <a class="lnk" href="#/">Back to Discover</a></div>` }

// ---------- MAPS: clustered points; MapLibre places the labels so they never collide ----------
const STYLE = "https://tiles.openfreemap.org/styles/liberty";
const FONT = ["Noto Sans Bold"], FONT_R = ["Noto Sans Regular"];
function pinLabel(p, from) { if (!from) return p.t ? fmtMin(p.t) + " from Sapporo" : ""; const t = timeFrom(p, from); return t ? fmtMin(t[0]) + " away" : fmtKm(km(startLL(from), p.ll)) + " away" }
const fc = (ps, from) => ({ type: "FeatureCollection", features: ps.map((p, i) => ({ type: "Feature", id: i + 1, geometry: { type: "Point", coordinates: [p.ll[1], p.ll[0]] }, properties: { id: p.id, n: p.n.replace(/ \(.*\)/, ""), lab: pinLabel(p, from), c: TYCOL[p.ty], sv: isSaved("places", p.id) ? 1 : 0 } })) });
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
function fit(map, ps, from, pad) { const pts = ps.map(p => p.ll); if (from) pts.push(startLL(from)); if (!pts.length) return; const b = new maplibregl.LngLatBounds(); pts.forEach(l => b.extend([l[1], l[0]])); map.fitBounds(b, { padding: pad || 50, maxZoom: 13, duration: 0 }) }
function stationPin(map, id) { const el = document.createElement("div"); el.className = "stpin"; el.innerHTML = `${SV(IC.station, 14)}<span>${esc(stName(id))}</span>`; new maplibregl.Marker({ element: el, anchor: "bottom" }).setLngLat([startLL(id)[1], startLL(id)[0]]).addTo(map) }
function miniMap(elId, ps, from) {
  const el = document.getElementById(elId); if (!el || !window.maplibregl) return;
  const m = new maplibregl.Map({ container: el, style: STYLE, center: [141.35, 43.06], zoom: 6, interactive: false, attributionControl: { compact: true } });
  m.on("load", () => { addPlaceLayers(m, ps, { from }); if (from) stationPin(m, from); fit(m, ps, from, 30) });
}
function circle(c, r) { const pts = []; for (let i = 0; i <= 64; i++) { const a = i / 64 * 2 * Math.PI; pts.push([c[1] + r / (111.32 * Math.cos(c[0] * Math.PI / 180)) * Math.cos(a), c[0] + r / 110.57 * Math.sin(a)]) } return { type: "Feature", geometry: { type: "Polygon", coordinates: [pts] } } }
function mapPage() {
  const q = qs(); const T = trip(); let ctx = D.places.filter(p => { const e = evInfo(p); return !e || e.st !== "past" }), extra = [], title = "All places", center = null, from = q.get("from") || null, summary = "", fitTo = null;
  if (q.get("c")) { const c = COL(q.get("c")); ctx = colPlaces(c); if (q.get("s")) ctx = ctx.filter(p => p.tags.includes(q.get("s")) || p.ty === q.get("s")); title = c.t }
  else if (q.get("saved")) { ctx = saved().places.map(i => PL[i]).filter(Boolean); title = "My saved places" }
  else if (q.get("g")) { ctx = D.places.filter(p => p.mentions.some(m => m[0] === q.get("g"))); title = shortT(q.get("g")) }
  else if (q.get("ex")) { const e = new URLSearchParams(q.get("ex")); const o = exOpts(e); const res = exploreResults(o); ctx = [...res.ok, ...res.tight, ...res.near].map(x => x[0]); extra = res.unv.map(x => x[0]); from = o.from || "st-sapporo"; summary = exSummary(o); title = "Fits your time" }
  else if (!q.get("p") && (from || T.st)) { from = from || T.st; const near = ctx.filter(p => km(startLL(from), p.ll) <= 60); fitTo = near.length >= 2 ? near : null; title = "Around " + stName(from) }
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
    const all = center ? D.places : list; addPlaceLayers(map, all, { onPick: p => pick(p), from }); if (from) stationPin(map, from);
    if (center) {
      const draw = r => { const src = map.getSource("rad"); const f = circle(center.ll, r); src ? src.setData(f) : (map.addSource("rad", { type: "geojson", data: f }), map.addLayer({ id: "rad", type: "fill", source: "rad", paint: { "fill-color": "#C8102E", "fill-opacity": .06 } }, "cl"), map.addLayer({ id: "radl", type: "line", source: "rad", paint: { "line-color": "#C8102E", "line-width": 1.5, "line-dasharray": [2, 2] } }, "cl"));
        const inR = D.places.filter(p => km(center.ll, p.ll) <= r && (!ty || p.ty === ty)).sort((a, b) => km(center.ll, a.ll) - km(center.ll, b.ll)); showCards(inR);
        const b = new maplibregl.LngLatBounds(); f.geometry.coordinates[0].forEach(c => b.extend(c)); map.fitBounds(b, { padding: pad(), duration: 400 }); $$("[data-r]").forEach(x => x.classList.toggle("on", +x.dataset.r === r)) };
      $(".mapbar .chips").innerHTML = `<span class="ctitle">What's around ${esc(center.n)}?</span>` + [0.5, 1, 3, 5, 10].map(r => `<button data-r="${r}">${r < 1 ? "500 m" : r + " km"}</button>`).join("") + `<span class="ctitle soft">straight line</span>`;
      $$("[data-r]").forEach(x => x.onclick = () => draw(+x.dataset.r)); draw(ty ? 3 : 5); selectOn(map, center, from);
    } else { fit(map, fitTo || list, from, pad()); showCards(fitTo ? fitTo.concat(list.filter(p => !fitTo.includes(p))) : list) }
    setTimeout(() => map.on("moveend", () => $("#area").classList.remove("hidden")), 600);
  });
  $("#area").onclick = () => { const b = map.getBounds(); const vis = (center ? D.places : list).filter(p => b.contains([p.ll[1], p.ll[0]])); showCards(vis); $("#area").classList.add("hidden"); toast(vis.length + " places in this area") };
}

// ---------- navigation ----------
const NAVS = { A: [["#/", IC.spark, "Discover"], ["#/dest", '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>', "Destinations"], ["#/explore", IC.pin, "Explore"], ["#/plan", LISTP, "Plan"], ["#/saved", HEARTP, "Saved"]],
  B: [["#/", IC.spark, "Discover"], ["#/explore", IC.pin, "Explore"], ["#/map", IC.map, "Map"], ["#/saved", HEARTP, "Saved"], ["#/plan", LISTP, "Plan"]] };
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

function route() {
  document.documentElement.style.setProperty("--toph", $(".top").offsetHeight + "px");
  const h = location.hash || "#/"; const p = h.slice(2).split("?")[0].split("/");
  if (MAP && p[0] !== "map") { MAP.remove(); MAP = null }
  document.body.classList.toggle("feedmode", p[0] === "inspire"); document.body.classList.toggle("mapmode", p[0] === "map");
  window.scrollTo(0, 0); nav(); tripBtn();
  if (p[0] === "" || h === "#/") return home();
  const RT = { c: () => collection(p[1]), place: () => place(p[1]), explore, map: mapPage, search, dest: () => p[1] ? hub(p[1]) : dests(), plan, saved: savedPage, guide: () => guide(p[1]), inspire, trip: tripPage };
  (RT[p[0]] || notFound)();
}
fetch("data.json?v=6").then(r => r.json()).then(d => { D = d; D.places.forEach(p => PL[p.id] = p); D.fromt = D.fromt || {}; window.addEventListener("hashchange", route); route() });

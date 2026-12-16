/* Japan by Station · discovery prototype (Hokkaido pilot). Real data only: places, times and facts come from our guides;
   coordinates from OpenStreetMap (Nominatim) and checked by hand. Saved items live in this browser only. */
const LIVE = "https://japanbystation.com/";
let D, PL = {}, MAP = null;
const $ = s => document.querySelector(s);
const V = () => $("#view");
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const store = { get(k, d) { try { return JSON.parse(localStorage.getItem("jbs_" + k)) ?? d } catch (e) { return d } }, set(k, v) { try { localStorage.setItem("jbs_" + k, JSON.stringify(v)) } catch (e) {} } };
const toast = m => { const t = $("#toast"); t.textContent = m; t.classList.remove("hidden"); clearTimeout(toast.h); toast.h = setTimeout(() => t.classList.add("hidden"), 1600) };

const ICON = { sight: "⛩️", nature: "🌿", onsen: "♨️", food: "🍜", family: "🧸", event: "❄️", views: "🌃", stay: "🏨", station: "🚉" };
const TYCOL = { sight: "#8B5E3C", nature: "#2F7D5B", onsen: "#B5543A", food: "#C27C0E", family: "#3D6FB6", event: "#4C8FB8", views: "#5B4B8A", stay: "#7A6A55" };
const TYNAME = { sight: "Sight", nature: "Nature", onsen: "Onsen", food: "Food", family: "Family", event: "Winter event", views: "View", stay: "Stay" };

// ---------- distance + time helpers (straight line is always labelled as such) ----------
function km(a, b) { const R = 6371, r = x => x * Math.PI / 180; const dLa = r(b[0] - a[0]), dLo = r(b[1] - a[1]); const h = Math.sin(dLa / 2) ** 2 + Math.cos(r(a[0])) * Math.cos(r(b[0])) * Math.sin(dLo / 2) ** 2; return 2 * R * Math.asin(Math.sqrt(h)) }
const fmtKm = d => d < 1 ? Math.round(d * 1000) + " m" : (d < 10 ? d.toFixed(1) : Math.round(d)) + " km";
const fmtMin = m => m < 60 ? m + " min" : (Math.floor(m / 60) + " h" + (m % 60 ? " " + (m % 60) : ""));
const VISIT = v => /overnight|stay/i.test(v) ? 9999 : /evening/i.test(v) ? 180 : /half day/i.test(v) ? 180 : /30 min/.test(v) ? 30 : /1–2/.test(v) ? 90 : /2–3/.test(v) ? 150 : /3–4/.test(v) ? 210 : /2 hours/.test(v) ? 120 : /1 hour/.test(v) ? 60 : 120;
const START = { "st-sapporo": "Sapporo Station", "st-otaru": "Otaru Station", "st-asahikawa": "Asahikawa Station", "st-chitose": "New Chitose Airport", "st-hakodate": "Hakodate Station" };
const startLL = id => D.stations[id].ll;
function nearestStation(p) { let b = null; for (const [id, s] of Object.entries(D.stations)) { const d = km(p.ll, s.ll); if (!b || d < b[1]) b = [id, d] } return b }

// ---------- saving ----------
const saved = () => store.get("saved", { places: [], guides: [] });
function isSaved(kind, id) { return saved()[kind].includes(id) }
function toggleSave(kind, id) { const s = saved(); const i = s[kind].indexOf(id); if (i >= 0) { s[kind].splice(i, 1); toast("Removed from My Japan") } else { s[kind].unshift(id); toast("Saved to My Japan ♥") } store.set("saved", s); document.querySelectorAll(`[data-save="${kind}:${id}"]`).forEach(b => { b.classList.toggle("on", i < 0); b.textContent = i < 0 ? "♥" : "♡" }) }
function recent(id) { const r = store.get("recent", []).filter(x => x !== id); r.unshift(id); store.set("recent", r.slice(0, 12)) }
document.addEventListener("click", e => { const b = e.target.closest("[data-save]"); if (b) { e.preventDefault(); e.stopPropagation(); const [k, id] = b.dataset.save.split(":"); toggleSave(k, id) } });

// ---------- collections built from real tags (only shown when they have 3+ places) ----------
const COLS = [
  { id: "snow-no-ski", t: "Snow Without Skiing", s: "Snow parks, penguins in the snow and ice festivals", f: p => p.tags.includes("snowplay") || p.tags.includes("animals") || p.tags.includes("festival"), img: "dome-snow" },
  { id: "unreal", t: "Japan That Feels Unreal", s: "Places that don't look real in winter", f: p => p.tags.includes("unreal"), img: "blue-pond" },
  { id: "nocar", t: "No Car? No Problem.", s: "Day trips from Sapporo by train and bus", f: p => p.tags.includes("nocar") && p.t && p.t >= 20, img: "otaru-canal" },
  { id: "relax", t: "Relax & Unwind", s: "Onsen towns and steaming valleys", f: p => p.tags.includes("onsen") || p.tags.includes("relax"), img: "jozankei" },
  { id: "eat", t: "Eat Like a Local", s: "Markets, seafood bowls and lamb barbecue", f: p => p.ty === "food", img: "hakodate-asaichi" },
  { id: "views", t: "Find Beautiful Views", s: "Night views, lights and photo spots", f: p => p.tags.includes("views") || p.tags.includes("photo"), img: "moiwa" },
  { id: "kids", t: "Travel with Kids", s: "Penguins, snow play and cookies", f: p => p.tags.includes("kids"), img: "otaru-aquarium" },
  { id: "nature", t: "Escape to Nature", s: "Ponds, waterfalls, valleys and drift ice", f: p => p.tags.includes("nature"), img: "abashiri-aurora" },
  { id: "beyond", t: "Worth the Journey", s: "Further from Sapporo, and worth it", f: p => p.tags.includes("beyond") || (p.t && p.t >= 140), img: "sounkyo-ice" },
  { id: "oneday", t: "Only Have One Day?", s: "Fits in a day from Sapporo Station", f: p => p.t && p.t * 2 + VISIT(p.v) <= 600, img: "jigokudani" },
  { id: "special", t: "Stay Somewhere Special", s: "When the hotel is the trip", f: p => p.tags.includes("stay") || p.tags.includes("special"), img: "park-hyatt-niseko" },
  { id: "this-month", t: "December in Hokkaido", s: "Lights and winter openings this month", f: p => p.tags.includes("illumination") || /Dec/.test(p.season), img: "shiroi-koibito" },
  { id: "coming", t: "January & February", s: "Ice festivals, snow lights and drift ice", f: p => p.tags.includes("plan-jan") || p.tags.includes("plan-feb") || /Feb|Jan/.test(p.season), img: "shikotsu-ice" },
  { id: "ahead", t: "Spring: Cherry Blossoms", s: "Hokkaido blooms in late April and May", f: p => p.tags.includes("sakura"), img: "goryokaku" },
  { id: "reel-snow", t: "Seen on Instagram: Don't ski?", s: "The places from our Reel “Don't ski? 3 ways to play in Sapporo's snow” (6.9k views)", f: p => ["dome-snow", "takino", "teine"].includes(p.id), img: "dome-snow", reel: true },
  { id: "reel-otaru", t: "Seen on Instagram: Otaru", s: "From our Reel “Going to Otaru this winter? Three tips first.” (16.9k views)", f: p => p.area === "Otaru" || p.id === "nikka-yoichi", img: "otaru-canal", reel: true },
  { id: "reel-zoo", t: "Seen on Instagram: Asahiyama Zoo", s: "From our Reel “Going to Asahiyama Zoo this winter?” (8.7k views)", f: p => ["asahiyama-zoo", "blue-pond", "shirahige-falls", "sounkyo-ice"].includes(p.id), img: "asahiyama-zoo", reel: true },
];
const SUBS = [["snowplay", "Snow play"], ["animals", "Winter animals"], ["illumination", "Lights"], ["festival", "Ice festivals"], ["onsen", "Snowy onsen"], ["views", "Views"], ["food", "Food"], ["kids", "With kids"], ["nocar", "No car"], ["free", "Free"], ["romantic", "Romantic"]];
const colPlaces = c => D.places.filter(c.f);
const COL = id => COLS.find(c => c.id === id);

// ---------- cards ----------
function phImg(p, cls = "") {
  if (p.img) return `<img loading="lazy" src="${esc(p.img)}" alt="${esc(p.n)}" ${cls}>`;
  return `<div class="noimg" style="background:${TYCOL[p.ty] || "#777"}"><i>${ICON[p.ty] || "📍"}</i>${esc(p.n)}<small style="font-weight:500;font-size:11px;opacity:.85;margin-top:4px">Photo coming</small></div>`;
}
function travelFact(p, from) {
  from = from || "st-sapporo";
  if (from === "st-sapporo" && p.t) return [`From Sapporo`, fmtMin(p.t)];
  return [`Straight line`, fmtKm(km(startLL(from), p.ll))];
}
function card(p, from) {
  const [tl, tv] = travelFact(p, from); const sv = isSaved("places", p.id);
  return `<div class="pc"><a class="ph" href="#/place/${p.id}">${phImg(p)}</a>
  <button class="heart ${sv ? "on" : ""}" data-save="places:${p.id}" aria-label="Save">${sv ? "♥" : "♡"}</button>
  <div class="bd"><h3>${esc(p.n)}</h3><div class="loc">📍 ${esc(p.area)}, Hokkaido · ${TYNAME[p.ty] || ""}</div>
  <div class="facts"><div><b>${tl}</b>${tv}</div><div><b>Visit</b>${esc(p.v)}</div><div><b>Access</b>${p.car ? "Car needed" : "No car"}</div></div>
  <p class="why">${esc(p.why)}</p>
  <div class="cta"><a class="pri" href="#/place/${p.id}">Details</a><a href="#/map?p=${p.id}">Map</a><button data-save="places:${p.id}" class="${sv ? "on" : ""}">${sv ? "♥" : "♡"}</button></div></div></div>`;
}
function lrow(p, sub) { return `<a class="lrow" href="#/place/${p.id}"><div class="li">${phImg(p)}</div><div class="lt"><b>${esc(p.n)}</b><small>${esc(sub || (p.area + " · " + p.v))}</small></div><button class="heart ${isSaved("places", p.id) ? "on" : ""}" style="position:static" data-save="places:${p.id}">${isSaved("places", p.id) ? "♥" : "♡"}</button></a>` }
function tile(c) { let p = PL[c.img]; if (!p || !p.img) p = colPlaces(c).find(x => x.img); return `<a class="tile" href="#/c/${c.id}">${p && p.img ? `<img loading="lazy" src="${esc(p.img)}" alt="">` : ""}<span>${esc(c.t)}<small>${colPlaces(c).length} places</small></span></a>` }
const gimg = s => D.guides[s] && D.guides[s].img;
const shortT = s => { const t = (D.guides[s] || {}).t || s; return t.split(/[:?]/)[0] };
function glink(s, sid, sec) { const g = D.guides[s] || {}; return `<a href="${LIVE}${s}${sid ? "#" + sid : ""}" target="_blank" rel="noopener">${g.img ? `<img loading="lazy" src="${esc(g.img)}" alt="">` : `<div class="gi"></div>`}<div><div class="gt">${esc(g.t || s)}</div><div class="gs">${sec ? "Section: " + esc(sec === "Top" ? "Intro" : sec) : esc((g.c || "").slice(0, 90))}</div></div></a>` }

// ---------- pages ----------
function home() {
  const hero = PL["blue-pond"];
  const feel = ["relax", "snow-no-ski", "nature", "eat", "views", "kids", "special"].map(COL).filter(c => colPlaces(c).length >= 3);
  V().innerHTML = `
  <section class="hero"><img src="${esc(hero.img)}" alt="Biei Blue Pond"><h1>Where will Japan take you?</h1><p>Discover places, experiences and escapes, starting in Hokkaido.</p>
   <form class="hsearch" onsubmit="location.hash='#/search?q='+encodeURIComponent(this.q.value);return false"><input name="q" placeholder="Search places, experiences or questions…"><button>Search</button></form></section>
  <div class="actions"><a href="#/inspire"><i>✨</i>Inspire Me</a><a href="#/explore"><i>📍</i>Explore Nearby</a><a href="#/map"><i>🗺️</i>Open Map</a><a href="#/search"><i>🔍</i>Search</a></div>
  <section class="sec"><h2>What do you feel like doing?</h2><p class="sub">No destination needed.</p><div class="row">${feel.map(tile).join("")}</div></section>
  <section class="sec"><h2>Make Japan yours</h2><p class="sub">Start from your situation.</p><div class="intent">
   <a href="#/plan">First time in Japan</a><a href="#/c/nocar">Japan without a car</a><a href="#/c/oneday">Only have one day?</a><a href="#/c/beyond">Been before? Go further</a><a href="#/c/kids">Travel with kids</a><a href="#/c/snow-no-ski">Snow without skiing</a><a href="#/explore?time=180">I have a few hours</a></div></section>
  <section class="sec"><h2>This season in Japan</h2><div class="tabs" id="seasonTabs"><button data-c="this-month" class="on">This month</button><button data-c="coming">Coming soon</button><button data-c="ahead">Plan ahead</button></div><div class="row" id="seasonRow"></div></section>
  <section class="sec"><h2>Seen on Instagram</h2><p class="sub">The places from our most-watched Reels.</p><div class="row">${COLS.filter(c => c.reel).map(c => tile(c)).join("")}</div></section>
  <section class="sec"><h2>Collections</h2><div class="row">${["unreal", "nocar", "beyond", "oneday"].map(COL).map(tile).join("")}</div></section>
  <section class="sec"><h2>Explore Hokkaido on the map</h2><p class="sub">${D.places.length} places from ${Object.values(D.guides).filter(g => g.city === "Hokkaido").length} of our Hokkaido guides.</p><a class="mini" href="#/map" style="display:block"><div id="miniMap" style="position:absolute;inset:0"></div></a></section>
  <section class="sec"><h2>Plan your trip</h2><div class="intent"><a href="#/plan#air">Airport transfers</a><a href="#/plan#move">Getting around</a><a href="#/plan#stay">Where to stay</a><a href="#/plan#station">Station guides</a><a href="#/plan#when">When to go</a></div></section>
  ${recentBlock()}`;
  const fill = id => { $("#seasonRow").innerHTML = colPlaces(COL(id)).map(p => card(p)).join(""); document.querySelectorAll("#seasonTabs button").forEach(b => b.classList.toggle("on", b.dataset.c === id)) };
  document.querySelectorAll("#seasonTabs button").forEach(b => b.onclick = () => fill(b.dataset.c)); fill("this-month");
  miniMap("miniMap", D.places);
}
function recentBlock() { const r = store.get("recent", []).map(i => PL[i]).filter(Boolean); if (!r.length) return ""; return `<section class="sec"><h2>Continue exploring</h2><p class="sub">Recently viewed on this phone.</p><div class="row">${r.map(p => card(p)).join("")}</div></section>` }

function collection(id) {
  const c = COL(id); if (!c) return notFound();
  let sub = new URLSearchParams(location.hash.split("?")[1] || "").get("s");
  const all = colPlaces(c); const subs = SUBS.filter(([k]) => all.filter(p => p.tags.includes(k) || p.ty === k).length >= 2 && all.filter(p => p.tags.includes(k) || p.ty === k).length < all.length);
  const ps = sub ? all.filter(p => p.tags.includes(sub) || p.ty === sub) : all;
  const gs = [...new Set(all.map(p => p.g))];
  const hp = (PL[c.img] && PL[c.img].img) ? PL[c.img] : all.find(p => p.img);
  V().innerHTML = `<div class="hub">${hp && hp.img ? `<img src="${esc(hp.img)}" alt="">` : ""}<div><h1>${esc(c.t)}</h1><div style="opacity:.9">${esc(c.s)}</div></div></div>
  ${subs.length ? `<div class="grp">What kind?</div><div class="chips"><a href="#/c/${id}" class="${!sub ? "on" : ""}">All ${all.length}</a>${subs.map(([k, n]) => `<a href="#/c/${id}?s=${k}" class="${sub === k ? "on" : ""}">${n}</a>`).join("")}</div>` : ""}
  <div class="btns" style="padding:4px 16px 12px"><a class="pri" href="#/map?c=${id}${sub ? "&s=" + sub : ""}">🗺️ View all on map</a><button onclick="saveAll('${id}')">♡ Save all</button></div>
  <div class="grp">Places</div><div class="list">${ps.map(p => card(p)).join("")}</div>
  <div class="grp">The guides behind these places</div><div class="glist">${gs.map(s => glink(s)).join("")}</div>
  <section class="sec"><h2>More like this</h2><div class="row">${COLS.filter(x => x.id !== id && !x.reel && colPlaces(x).length >= 3).slice(0, 6).map(tile).join("")}</div></section>`;
}
window.saveAll = id => { const s = saved(); colPlaces(COL(id)).forEach(p => { if (!s.places.includes(p.id)) s.places.unshift(p.id) }); store.set("saved", s); toast("All places saved ♥"); route() };

function place(id) {
  const p = PL[id]; if (!p) return notFound(); recent(id);
  const ns = nearestStation(p); const sv = isSaved("places", id);
  const sim = D.places.filter(x => x.id !== id && x.tags.filter(t => p.tags.includes(t)).length >= 2).slice(0, 8);
  V().innerHTML = `<div class="ph2">${phImg(p)}<button class="heart ${sv ? "on" : ""}" data-save="places:${id}">${sv ? "♥" : "♡"}</button></div>
  <div class="pad"><span class="badge">${ICON[p.ty]} ${TYNAME[p.ty]}</span><h1>${esc(p.n)}</h1><div class="loc">📍 ${esc(p.area)}, Hokkaido${p.approx ? " · pin is approximate" : ""}</div>
  <p class="big">${esc(p.why)}</p>
  <div class="kv">${p.t ? `<div><b>From Sapporo</b><span>${fmtMin(p.t)} · ${esc(p.tt || "")}<br><small style="color:var(--mute)">From our checked guide, one way</small></span></div>` : (p.tt ? `<div><b>Getting there</b><span>${esc(p.tt)}</span></div>` : "")}
   <div><b>Visit</b><span>${esc(p.v)}</span></div><div><b>When</b><span>${esc(p.season)}</span></div><div><b>Access</b><span>${p.car ? "Car needed" : "Train / bus, no car needed"}</span></div>
   <div><b>Nearest station</b><span>${esc(D.stations[ns[0]].n)} · ${fmtKm(ns[1])} straight line</span></div></div>
  <div class="btns"><button class="pri" data-save="places:${id}">${sv ? "♥ Saved" : "♡ Save"}</button><a href="https://www.google.com/maps/search/?api=1&query=${p.ll[0]},${p.ll[1]}" target="_blank" rel="noopener">Open in Google Maps</a><a href="https://www.google.com/maps/dir/?api=1&destination=${p.ll[0]},${p.ll[1]}&travelmode=transit" target="_blank" rel="noopener">Directions</a></div></div>
  <div class="grp">What's around here?</div><div class="chips" id="rad">${[1, 3, 5, 10, 30].map(r => `<button data-r="${r}" class="${r === 5 ? "on" : ""}">${r} km</button>`).join("")}<a href="#/map?p=${id}">🗺️ Map</a></div><div id="near"></div>
  <p class="note">Distances here are straight lines on the map, not walking or driving routes.</p>
  <div class="grp">In our guides (${p.nment} mentions)</div><div class="glist">${p.mentions.map(m => glink(m[0], m[1], m[2])).join("")}</div>
  ${sim.length ? `<section class="sec"><h2>Similar places</h2><div class="row">${sim.map(x => card(x)).join("")}</div></section>` : ""}`;
  const near = r => { const n = D.places.filter(x => x.id !== id).map(x => [x, km(p.ll, x.ll)]).filter(x => x[1] <= r).sort((a, b) => a[1] - b[1]); $("#near").innerHTML = n.length ? n.map(([x, d]) => lrow(x, fmtKm(d) + " straight line · " + x.v)).join("") : `<div class="empty">Nothing else from our guides within ${r} km yet. Try a wider circle.</div>`; document.querySelectorAll("#rad button").forEach(b => b.classList.toggle("on", +b.dataset.r === r)) };
  document.querySelectorAll("#rad button").forEach(b => b.onclick = () => near(+b.dataset.r)); near(5);
}

function explore() {
  const q = new URLSearchParams(location.hash.split("?")[1] || "");
  const st = q.get("from") || "", time = q.get("time") || "", how = q.get("how") || "", ints = (q.get("i") || "").split(",").filter(Boolean), view = q.get("v") || "cards", go = q.get("go");
  const set = (k, v) => { const n = new URLSearchParams(location.hash.split("?")[1] || ""); if (v) n.set(k, v); else n.delete(k); location.hash = "#/explore?" + n.toString() };
  window.__set = set;
  const INT = [["nature", "Nature"], ["food", "Food"], ["onsen", "Onsen"], ["snowplay", "Snow"], ["kids", "Kids"], ["views", "Views"], ["free", "Free"], ["unreal", "Hidden & unreal"]];
  const chip = (k, v, lab, on) => `<button class="${on ? "on" : ""}" onclick="__set('${k}', '${on ? "" : v}')">${lab}</button>`;
  let html = `<div class="pad" style="padding-bottom:0"><h1>Explore</h1><p class="loc">Answer what you like, skip the rest.</p></div>
  <div class="q"><h3>Where are you starting from?</h3><div class="chips">${Object.entries(START).map(([k, n]) => chip("from", k, "📍 " + n, st === k)).join("")}</div>
  <h3>How much time do you have in total?</h3><div class="chips">${[["180", "A few hours"], ["360", "Half day"], ["660", "Full day"], ["9999", "Overnight"]].map(([v, n]) => chip("time", v, n, time === v)).join("")}</div>
  <h3>How are you travelling?</h3><div class="chips">${[["walk", "🚶 Walking"], ["transit", "🚆 Train & bus"], ["drive", "🚗 Driving"]].map(([v, n]) => chip("how", v, n, how === v)).join("")}</div>
  <h3>What interests you?</h3><div class="chips">${INT.map(([k, n]) => { const on = ints.includes(k); const nx = on ? ints.filter(x => x !== k) : [...ints, k]; return `<button class="${on ? "on" : ""}" onclick="__set('i','${nx.join(",")}')">${n}</button>` }).join("")}</div></div>
  ${go ? "" : `<button class="go" onclick="__set('go','1')">Show me places</button>`}`;
  if (go || st || time || how || ints.length) {
    const from = st || "st-sapporo"; const avail = time ? +time : 0;
    let fits = [], check = [], out = [];
    for (const p of D.places) {
      if (ints.length && !ints.some(i => p.tags.includes(i) || p.ty === i)) continue;
      if (how === "walk" && km(startLL(from), p.ll) > 2.5) continue;
      if (how === "transit" && p.car) continue;
      if (!avail) { fits.push([p, null]); continue }
      const vis = VISIT(p.v);
      if (avail === 9999) { fits.push([p, null]); continue }
      if (vis >= 9999) { out.push(p); continue }
      if (from === "st-sapporo" && p.t && how !== "drive") { const need = 2 * p.t + vis; if (need <= avail) fits.push([p, `${fmtMin(p.t)} each way + ${p.v}`]); else out.push(p) }
      else { const d = km(startLL(from), p.ll); if (d < 3 && vis <= avail) fits.push([p, `${fmtKm(d)} away (straight line) + ${p.v}`]); else check.push([p, d]) }
    }
    const isTrip = x => x[0].t && x[0].t >= 20; fits = fits.filter(isTrip).sort((a, b) => a[0].t - b[0].t).concat(fits.filter(x => !isTrip(x)));
    html += `<div class="seg">${["cards", "list", "map"].map(v => `<button class="${view === v ? "on" : ""}" onclick="__set('v','${v}')">${v === "cards" ? "Cards" : v === "list" ? "List" : "Map"}</button>`).join("")}</div>`;
    html += `<p class="note">Starting from <b>${esc(D.stations[from].n)}</b>${avail && avail < 9999 ? `, ${fmtMin(avail)} in total, including the trip back` : ""}${how === "drive" ? ". Driving times aren't in our guides yet, so we show straight-line distance" : ""}.</p>`;
    if (view === "map") { html += `<div class="mini" style="height:60vh;margin-top:10px"><div id="exMap" style="position:absolute;inset:0"></div></div>` }
    else {
      const R = (arr, sub) => view === "list" ? arr.map(([p, s]) => lrow(p, s || sub)).join("") : `<div class="list">${arr.map(([p]) => card(p, from)).join("")}</div>`;
      html += `<div class="grp">Fits your time (${fits.length})</div>${fits.length ? R(fits) : `<div class="empty">Nothing we've checked fits yet. Try more time, or drop an interest.</div>`}`;
      if (check.length) html += `<div class="grp">Travel time not checked from here (${check.length})</div><p class="note">We don't have a checked journey time from ${esc(D.stations[from].n)} to these yet, so we show the straight-line distance.</p>${R(check.sort((a, b) => a[1] - b[1]).map(([p, d]) => [p, fmtKm(d) + " straight line"]))}`;
      if (out.length) html += `<details class="all" style="margin-top:12px"><summary>Doesn't fit this time (${out.length})</summary>${out.map(p => lrow(p, (p.t ? fmtMin(p.t) + " each way · " : "") + p.v)).join("")}</details>`;
    }
    V().innerHTML = html;
    if (view === "map") { const pts = fits.map(x => x[0]).concat(check.map(x => x[0])); miniMap("exMap", pts, from, true) }
    return;
  }
  V().innerHTML = html;
}

function search() {
  const q = decodeURIComponent((location.hash.split("q=")[1] || "")).trim();
  const SYN = { kids: "family kids children", children: "kids family", family: "kids family", car: "nocar car", onsen: "onsen hot spring bath", "hot": "onsen", spring: "onsen sakura cherry", airport: "airport chitose", train: "train rail jr", penguin: "penguin zoo aquarium animals", snow: "snow winter snowplay", food: "food eat market seafood", cherry: "sakura cherry blossom", sakura: "sakura cherry blossom" };
  const toks = q.toLowerCase().split(/[^\w']+/).filter(t => t.length > 1 && !["the", "to", "in", "a", "of", "and", "for", "from", "with", "what", "where", "how", "can", "do", "is", "my"].includes(t));
  const exp = toks.flatMap(t => [t, ...(SYN[t] || "").split(" ").filter(Boolean)]);
  const sc = (txt, title) => { txt = txt.toLowerCase(); title = (title || "").toLowerCase(); let s = 0; for (const t of toks) { if (title.includes(t)) s += 5; else if (txt.includes(t)) s += 2; else if ((SYN[t] || "").split(" ").some(x => x && txt.includes(x))) s += 1; else s -= 6 } return s };
  let html = `<form class="search-in" onsubmit="location.hash='#/search?q='+encodeURIComponent(this.q.value);return false"><input name="q" value="${esc(q)}" placeholder="Try: airport to Sapporo, onsen, penguins" autofocus></form>`;
  if (!toks.length) { html += `<div class="grp">Try</div><div class="intent">${["airport to Sapporo", "onsen day trip", "penguins", "seafood breakfast", "Blue Pond last bus", "kids snow", "Hakodate"].map(x => `<a href="#/search?q=${encodeURIComponent(x)}">${x}</a>`).join("")}</div>`; V().innerHTML = html; return }
  const pls = D.places.map(p => [p, sc([p.n, p.area, p.why, p.tags.join(" "), TYNAME[p.ty], p.tt].join(" "), p.n + " " + p.area)]).filter(x => x[1] > 0).sort((a, b) => b[1] - a[1]);
  const gds = Object.entries(D.guides).map(([s, g]) => [s, sc([g.t, g.c, g.city, g.cat, s.replace(/-/g, " ")].join(" "), g.t + " " + s.replace(/-/g, " "))]).filter(x => x[1] > 0).sort((a, b) => b[1] - a[1]);
  const cls = COLS.map(c => [c, sc(c.t + " " + c.s, c.t)]).filter(x => x[1] > 0).sort((a, b) => b[1] - a[1]);
  html += `<p class="note">Searching all ${Object.keys(D.guides).length} guides and ${D.places.length} Hokkaido places (more regions are being added).</p>`;
  if (pls.length) html += `<div class="grp">Places (${pls.length})</div>${pls.slice(0, 6).map(([p]) => lrow(p, p.area + " · " + TYNAME[p.ty])).join("")}`;
  if (cls.length) html += `<div class="grp">Collections</div><div class="row">${cls.slice(0, 5).map(([c]) => tile(c)).join("")}</div>`;
  if (gds.length) html += `<div class="grp">Guides (${gds.length})</div><div class="glist">${gds.slice(0, 8).map(([s]) => glink(s)).join("")}</div>`;
  if (!pls.length && !gds.length && !cls.length) html += `<div class="empty">Nothing matches “${esc(q)}” yet. Try fewer words, or <a href="#/explore" style="color:var(--red)">explore by interest</a>.</div>`;
  V().innerHTML = html;
}

function hub() {
  const hk = Object.entries(D.guides).filter(([, g]) => g.city === "Hokkaido");
  const firstG = ["sapporo-winter-things-i-wish-i-knew", "new-chitose-airport-to-sapporo", "sapporo-where-to-stay-first-trip", "hokkaido-without-a-car-in-winter"];
  const day = D.places.filter(p => p.t && p.t >= 20).sort((a, b) => a.t - b.t);
  const by = re => hk.filter(([s, g]) => re.test(g.cat || "")).map(([s]) => s);
  V().innerHTML = `<div class="hub"><img src="${esc(PL["otaru-canal"].img)}" alt=""><div><h1>Hokkaido</h1><div style="opacity:.9">${hk.length} guides · ${D.places.length} places on the map</div></div></div>
  <div class="chips" style="padding-top:12px">${[["first", "First time"], ["season", "This winter"], ["day", "Day trips"], ["nocar", "Without a car"], ["kids", "With kids"], ["eat", "Food"], ["stay", "Where to stay"], ["move", "Getting around"]].map(([a, n]) => `<a href="#/dest/hokkaido" onclick="document.getElementById('${a}').scrollIntoView({behavior:'smooth'});return false">${n}</a>`).join("")}<a href="#/map">🗺️ Map</a></div>
  <section class="sec" id="first"><h2>First time in Hokkaido</h2><p class="sub">Start with these four.</p><div class="glist">${firstG.map(s => glink(s)).join("")}</div></section>
  <section class="sec" id="season"><h2>Hokkaido this winter</h2><div class="row">${colPlaces(COL("this-month")).concat(colPlaces(COL("coming"))).filter((p, i, a) => a.indexOf(p) === i).map(p => card(p)).join("")}</div></section>
  <section class="sec" id="day"><h2>Day trips from Sapporo</h2><p class="sub">Sorted by checked travel time from Sapporo Station.</p><div class="row">${day.map(p => card(p)).join("")}</div></section>
  <section class="sec" id="nocar"><h2>No car? No problem.</h2><div class="row">${colPlaces(COL("nocar")).map(p => card(p)).join("")}</div></section>
  <section class="sec" id="kids"><h2>With kids</h2><div class="row">${colPlaces(COL("kids")).map(p => card(p)).join("")}</div></section>
  <section class="sec" id="eat"><h2>Eat like a local</h2><div class="row">${colPlaces(COL("eat")).map(p => card(p)).join("")}</div></section>
  <section class="sec" id="stay"><h2>Where to stay</h2><div class="glist">${by(/stay/i).map(s => glink(s)).join("")}</div></section>
  <section class="sec" id="move"><h2>Getting around</h2><div class="glist">${by(/getting/i).slice(0, 8).map(s => glink(s)).join("")}</div></section>
  <section class="sec"><h2>All Hokkaido guides</h2><details class="all"><summary>Show all ${hk.length}</summary><div class="glist" style="padding:10px 0 0">${hk.map(([s]) => glink(s)).join("")}</div></details></section>`;
}
function dests() {
  const cnt = c => Object.values(D.guides).filter(g => g.city === c).length;
  const others = ["Tokyo", "Osaka", "Kyoto", "Fukuoka", "Hiroshima", "Nara", "Nagoya", "Okinawa"];
  V().innerHTML = `<div class="pad"><h1>Destinations</h1></div><div class="row"><a class="tile dcard" href="#/dest/hokkaido"><img src="${esc(PL["otaru-canal"].img)}" alt=""><span>Hokkaido<small>${cnt("Hokkaido")} guides · pilot</small></span></a></div>
  <div class="grp">Next in the pilot</div><div class="glist">${others.map(c => `<a href="${LIVE}${c.toLowerCase()}" target="_blank"><div class="gi"></div><div><div class="gt">${c}</div><div class="gs">${cnt(c)} guides · opens the current hub page</div></div></a>`).join("")}</div>`;
}

function plan() {
  const G = Object.entries(D.guides); const pick = re => G.filter(([s, g]) => re.test(s) || re.test(g.t || "")).map(([s]) => s);
  const S = [["first", "First time in Japan", /first-trip|things-i-wish|wear|esim|suica|ic-card/i], ["air", "Airport transfers", /airport/i], ["move", "Getting around & passes", /rail-pass|pass-|suica|ic-card|which-train|shinkansen|bus-or|plane-or-train|without-a-car/i], ["stay", "Where to stay", /where-to-stay|hotel|stay-|ryokan/i], ["station", "Station guides", /which-exit|coin-lockers|step-free|luggage/i], ["when", "When to go", /cherry|sakura|in-december|in-winter|festival-2027|2026-2027/i], ["day", "One-day plans", /one-day|extra-day|day-trip|half-day/i]];
  V().innerHTML = `<div class="pad"><h1>Plan your trip</h1><p class="loc">Practical answers from ${G.length} checked guides.</p></div>
  <div class="chips">${S.map(([a, n]) => `<a href="#/plan" onclick="document.getElementById('${a}').scrollIntoView({behavior:'smooth'});return false">${n}</a>`).join("")}</div>
  ${S.map(([a, n, re]) => { const l = pick(re); return `<section class="sec" id="${a}"><h2>${n}</h2><p class="sub">${l.length} guides</p><div class="glist">${l.slice(0, 5).map(s => glink(s)).join("")}</div>${l.length > 5 ? `<details class="all" style="margin-top:8px"><summary>All ${l.length}</summary><div class="glist" style="padding:8px 0 0">${l.slice(5).map(s => glink(s)).join("")}</div></details>` : ""}</section>` }).join("")}`;
  if (location.hash.includes("#", 2)) { const a = location.hash.split("#")[2]; setTimeout(() => { const e = document.getElementById(a); e && e.scrollIntoView() }, 50) }
}

function savedPage() {
  const s = saved(); const ps = s.places.map(i => PL[i]).filter(Boolean); const tab = (location.hash.split("t=")[1] || "places");
  const cols = store.get("cols", {});
  const near = D.places.filter(p => !s.places.includes(p.id) && ps.some(x => km(x.ll, p.ll) <= 10)).slice(0, 8);
  const tagc = {}; ps.forEach(p => p.tags.forEach(t => tagc[t] = (tagc[t] || 0) + 1)); const topT = Object.entries(tagc).sort((a, b) => b[1] - a[1]).slice(0, 2).map(x => x[0]);
  const like = D.places.filter(p => !s.places.includes(p.id) && topT.some(t => p.tags.includes(t))).slice(0, 8);
  let html = `<div class="pad"><h1>My Japan</h1><p class="loc">Saved on this phone · no account needed</p></div>
  <div class="seg">${[["places", "Places " + ps.length], ["lists", "My lists"], ["recent", "Recent"]].map(([k, n]) => `<button class="${tab === k ? "on" : ""}" onclick="location.hash='#/saved?t=${k}'">${n}</button>`).join("")}</div>`;
  if (tab === "places") {
    if (!ps.length) html += `<div class="empty">Tap ♡ on any place to keep it here. <a href="#/" style="color:var(--red)">Start discovering</a></div>`;
    else {
      html += `<div class="btns" style="padding:0 16px 6px"><a class="pri" href="#/map?saved=1">🗺️ See my places on the map</a></div>`;
      const by = {}; ps.forEach(p => (by[p.area] = by[p.area] || []).push(p));
      for (const [a, l] of Object.entries(by)) html += `<div class="grp">${esc(a)} · ${l.length}</div>${l.map(p => lrow(p, p.v + (p.t ? " · " + fmtMin(p.t) + " from Sapporo" : ""))).join("")}`;
      if (near.length) html += `<section class="sec"><h2>Near your saved places</h2><p class="sub">Within 10 km (straight line), not saved yet.</p><div class="row">${near.map(p => card(p)).join("")}</div></section>`;
      if (like.length) html += `<section class="sec"><h2>More like what you saved</h2><div class="row">${like.map(p => card(p)).join("")}</div></section>`;
    }
  } else if (tab === "lists") {
    html += `<form class="search-in" onsubmit="newList(this.n.value);return false"><input name="n" placeholder="New list, e.g. Hokkaido Feb 2027"><button class="btns pri" style="border:0;background:var(--red);color:#fff;border-radius:12px;padding:0 14px;font-weight:700">Add</button></form>`;
    const names = Object.keys(cols);
    if (!names.length) html += `<div class="empty">Make lists like “Hokkaido with kids” and add your saved places to them.</div>`;
    for (const n of names) html += `<div class="grp">${esc(n)} · ${cols[n].length}</div>${cols[n].map(i => PL[i]).filter(Boolean).map(p => lrow(p)).join("") || `<p class="note">Empty. Add from your saved places below.</p>`}
      <div class="chips">${ps.filter(p => !cols[n].includes(p.id)).map(p => `<button onclick="addTo('${esc(n)}','${p.id}')">+ ${esc(p.n)}</button>`).join("")}</div>`;
  } else {
    const r = store.get("recent", []).map(i => PL[i]).filter(Boolean);
    html += r.length ? r.map(p => lrow(p)).join("") : `<div class="empty">Places you open will show up here.</div>`;
  }
  V().innerHTML = html;
}
window.newList = n => { n = (n || "").trim(); if (!n) return; const c = store.get("cols", {}); c[n] = c[n] || []; store.set("cols", c); route() };
window.addTo = (n, id) => { const c = store.get("cols", {}); (c[n] = c[n] || []).push(id); store.set("cols", c); toast("Added to " + n); route() };

function guide(slug) {
  const g = D.guides[slug]; if (!g) return notFound();
  const ps = D.places.filter(p => p.mentions.some(m => m[0] === slug));
  const main = ps.find(p => p.g === slug) || ps[0];
  const nxt = main ? D.places.filter(p => !ps.includes(p) && p.tags.filter(t => main.tags.includes(t)).length >= 2).slice(0, 6) : [];
  const cols = main ? COLS.filter(c => !c.reel && c.f(main)).slice(0, 4) : [];
  const sv = isSaved("guides", slug);
  V().innerHTML = `<div class="ph2"><img src="${esc(g.img || "")}" alt="${esc(g.alt)}"><button class="heart ${sv ? "on" : ""}" data-save="guides:${slug}">${sv ? "♥" : "♡"}</button></div>
  <div class="pad"><span class="badge">${esc(g.cat || "")}</span><h1>${esc(g.t)}</h1>${main && main.t ? `<div class="loc">From Sapporo · ${fmtMin(main.t)} · ${esc(main.v)} · ${main.car ? "Car" : "No car"}</div>` : ""}
  <p class="big">${esc(g.c)}</p>
  <div class="btns"><button class="pri" data-save="guides:${slug}">${sv ? "♥ Saved" : "♡ Save guide"}</button><button onclick="navigator.share?navigator.share({title:document.title,url:'${LIVE}${slug}'}):toast('Link copied')">Share</button><a href="${LIVE}${slug}" target="_blank">Read the full guide ↗</a></div></div>
  ${ps.length ? `<div class="grp">Places in this guide (${ps.length})</div><div class="mini"><div id="gMap" style="position:absolute;inset:0"></div></div>
   <div style="height:10px"></div>${ps.map(p => lrow(p, p.v + " · " + TYNAME[p.ty])).join("")}
   <div class="btns" style="padding:4px 16px"><a href="#/map?g=${slug}">🗺️ Open these on the big map</a><button onclick="${ps.map(p => `isSaved('places','${p.id}')||toggleSave('places','${p.id}')`).join(";")};route()">♡ Save all places</button></div>` : ""}
  <p class="note" style="margin-top:12px">↑ New modules. The article itself stays the same, at the same address.</p>
  ${nxt.length ? `<section class="sec"><h2>What to do next</h2><div class="row">${nxt.map(p => card(p)).join("")}</div></section>` : ""}
  ${cols.length ? `<section class="sec"><h2>In these collections</h2><div class="row">${cols.map(tile).join("")}</div></section>` : ""}
  <section class="sec"><h2>Plan it</h2><div class="glist">${["new-chitose-airport-to-sapporo", "hokkaido-without-a-car-in-winter", "sapporo-where-to-stay-first-trip"].filter(s => s !== slug).map(s => glink(s)).join("")}</div></section>`;
  if (ps.length) miniMap("gMap", ps);
}

function inspire() { const pool = colPlaces(COL("this-month")).concat(colPlaces(COL("unreal"))).filter(p => p.img); const p = pool[Math.floor(Math.random() * pool.length)]; location.replace("#/place/" + p.id) }
function notFound() { V().innerHTML = `<div class="empty">Not found. <a href="#/">Back to Discover</a></div>` }

// ---------- maps (MapLibre + OpenFreeMap, free, attribution shown by MapLibre) ----------
const STYLE = "https://tiles.openfreemap.org/styles/liberty";
function addPins(map, ps, opts = {}) {
  const mk = [];
  for (const p of ps) {
    const el = document.createElement("div"); const sv = isSaved("places", p.id);
    el.className = "pin" + (sv ? " saved" : "") + (opts.small ? " small" : ""); el.innerHTML = `<i>${ICON[p.ty] || "📍"}</i><span>${esc(p.n.replace(/ \(.*\)/, ""))}</span>`; el.dataset.id = p.id;
    el.onclick = e => { e.stopPropagation(); opts.onPick ? opts.onPick(p) : (location.hash = "#/place/" + p.id) };
    mk.push(new maplibregl.Marker({ element: el, anchor: "left" }).setLngLat([p.ll[1], p.ll[0]]).addTo(map));
  }
  return mk;
}
function fit(map, ps, from, pad) { const pts = ps.map(p => p.ll); if (from) pts.push(startLL(from)); if (!pts.length) return; const b = new maplibregl.LngLatBounds(); pts.forEach(l => b.extend([l[1], l[0]])); map.fitBounds(b, { padding: pad || 50, maxZoom: 13, duration: 0 }) }
const MPAD = { top: 80, bottom: 300, left: 40, right: 110 };
function stationPin(map, id) { const el = document.createElement("div"); el.className = "pin st"; el.innerHTML = `<i>🚉</i><span>${esc(D.stations[id].n)}</span>`; new maplibregl.Marker({ element: el, anchor: "left" }).setLngLat([startLL(id)[1], startLL(id)[0]]).addTo(map) }
function miniMap(elId, ps, from, interactive) {
  const el = document.getElementById(elId); if (!el || !window.maplibregl) return;
  const m = new maplibregl.Map({ container: el, style: STYLE, center: [141.35, 43.06], zoom: 6, interactive: !!interactive, attributionControl: { compact: true } });
  m.on("load", () => { addPins(m, ps, { small: ps.length > 12 }); if (from) stationPin(m, from); fit(m, ps, from) });
}
function circle(c, r) { const pts = []; for (let i = 0; i <= 64; i++) { const a = i / 64 * 2 * Math.PI; pts.push([c[1] + r / (111.32 * Math.cos(c[0] * Math.PI / 180)) * Math.cos(a), c[0] + r / 110.57 * Math.sin(a)]) } return { type: "Feature", geometry: { type: "Polygon", coordinates: [pts] } } }
function mapPage() {
  const q = new URLSearchParams(location.hash.split("?")[1] || "");
  let ctx = D.places, title = "All Hokkaido places", center = null;
  if (q.get("c")) { const c = COL(q.get("c")); ctx = colPlaces(c); if (q.get("s")) ctx = ctx.filter(p => p.tags.includes(q.get("s")) || p.ty === q.get("s")); title = c.t }
  if (q.get("saved")) { ctx = saved().places.map(i => PL[i]).filter(Boolean); title = "My saved places" }
  if (q.get("g")) { ctx = D.places.filter(p => p.mentions.some(m => m[0] === q.get("g"))); title = shortT(q.get("g")) }
  if (q.get("p")) { center = PL[q.get("p")]; title = "Around " + center.n }
  const ty = q.get("ty") || "";
  V().innerHTML = `<div class="mapwrap"><div id="map"></div><div class="mapbar"><div class="chips"><button class="on" style="background:var(--ink);border-color:var(--ink)">${esc(title)}</button>${Object.keys(TYNAME).filter(t => ctx.some(p => p.ty === t)).map(t => `<button data-ty="${t}" class="${ty === t ? "on" : ""}">${ICON[t]} ${TYNAME[t]}</button>`).join("")}</div></div>
   <button class="areabtn hidden" id="area">Search this area</button><div class="mapcards"><div class="row" id="mcards"></div></div></div>`;
  let list = ty ? ctx.filter(p => p.ty === ty) : ctx;
  document.querySelectorAll("[data-ty]").forEach(b => b.onclick = () => { const n = new URLSearchParams(location.hash.split("?")[1] || ""); if (b.dataset.ty === ty) n.delete("ty"); else n.set("ty", b.dataset.ty); location.hash = "#/map?" + n.toString() });
  MAP && MAP.remove();
  const map = MAP = new maplibregl.Map({ container: "map", style: STYLE, center: [141.6, 43.2], zoom: 6.3, attributionControl: { compact: true } });
  map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");
  const pick = p => { document.querySelectorAll(".pin").forEach(e => e.classList.toggle("hl", e.dataset.id === p.id)); const c = document.getElementById("mc-" + p.id); c && c.scrollIntoView({ behavior: "smooth", inline: "start", block: "nearest" }) };
  const showCards = ps => { $("#mcards").innerHTML = ps.map(p => `<div id="mc-${p.id}">${card(p)}</div>`).join("") || `<div class="pc" style="padding:12px">Nothing from our guides in this area yet.</div>`; ps.forEach(p => { const e = document.getElementById("mc-" + p.id); e && (e.onclick = ev => { if (ev.target.closest("a,button")) return; map.flyTo({ center: [p.ll[1], p.ll[0]], zoom: Math.max(map.getZoom(), 11) }); pick(p) }) }) };
  map.on("load", () => {
    const all = center ? D.places : list;
    addPins(map, all, { onPick: p => { pick(p) }, small: !center && all.length > 25 && map.getZoom() < 8 });
    if (center) {
      const draw = r => { const src = map.getSource("rad"); const f = circle(center.ll, r); src ? src.setData(f) : (map.addSource("rad", { type: "geojson", data: f }), map.addLayer({ id: "rad", type: "fill", source: "rad", paint: { "fill-color": "#C8102E", "fill-opacity": .08 } }), map.addLayer({ id: "radl", type: "line", source: "rad", paint: { "line-color": "#C8102E", "line-width": 1.5, "line-dasharray": [2, 2] } }));
        const inR = D.places.filter(p => km(center.ll, p.ll) <= r).sort((a, b) => km(center.ll, a.ll) - km(center.ll, b.ll)); showCards(inR);
        const b = new maplibregl.LngLatBounds(); f.geometry.coordinates[0].forEach(c => b.extend(c)); map.fitBounds(b, { padding: MPAD, duration: 400 });
        document.querySelectorAll("[data-r]").forEach(x => x.classList.toggle("on", +x.dataset.r === r)) };
      $(".mapbar .chips").innerHTML = `<button class="on" style="background:var(--ink);border-color:var(--ink)">What's around ${esc(center.n)}?</button>` + [0.5, 1, 3, 5, 10].map(r => `<button data-r="${r}">${r < 1 ? "500 m" : r + " km"}</button>`).join("") + `<button disabled style="opacity:.7">straight line</button>`;
      document.querySelectorAll("[data-r]").forEach(x => x.onclick = () => draw(+x.dataset.r)); draw(5); pick(center);
    } else { fit(map, list, null, MPAD); showCards(list) }
    map.on("moveend", () => $("#area").classList.remove("hidden"));
  });
  $("#area").onclick = () => { const b = map.getBounds(); const vis = (center ? D.places : list).filter(p => b.contains([p.ll[1], p.ll[0]])); showCards(vis); $("#area").classList.add("hidden"); toast(vis.length + " places in this area") };
}

// ---------- navigation A / B ----------
const NAVS = { A: [["#/", "◎", "Discover"], ["#/dest", "▦", "Destinations"], ["#/explore", "⌕", "Explore"], ["#/plan", "☰", "Plan"], ["#/saved", "♡", "Saved"]], B: [["#/", "◎", "Discover"], ["#/explore", "⌕", "Explore"], ["#/map", "⌖", "Map"], ["#/saved", "♡", "Saved"], ["#/plan", "☰", "Plan"]] };
function nav() { const v = store.get("nav", "A"); $("#navab").textContent = v; const h = location.hash || "#/"; $("#bottom").innerHTML = NAVS[v].map(([u, i, n]) => `<a href="${u}" class="${(u === "#/" ? h === "#/" || h === "" : h.startsWith(u)) ? "on" : ""}"><b>${i}</b>${n}</a>`).join("") }
$("#navab").onclick = () => { const v = store.get("nav", "A") === "A" ? "B" : "A"; store.set("nav", v); nav(); toast("Navigation version " + v + (v === "B" ? ": Destinations is inside Discover and Explore" : "")) };
$("#openSearch").onclick = () => location.hash = "#/search";

// ---------- journeys panel ----------
$("#demoBtn").onclick = () => { const d = $("#demo"); d.classList.toggle("hidden"); d.innerHTML = `<h3>Try the five journeys</h3>
 <a class="j" href="#/" onclick="hideDemo()"><b>A · No destination in mind</b>Discover → a feeling (e.g. Japan That Feels Unreal) → a place → Similar places → save a few ♡</a>
 <a class="j" href="#/explore?from=st-sapporo&time=360&how=transit&go=1" onclick="hideDemo()"><b>B · Near Sapporo Station, half a day, no car</b>Explore with the four questions filled in</a>
 <a class="j" href="#/c/reel-snow" onclick="hideDemo()"><b>C · From an Instagram Reel</b>The “Don't ski?” Reel's places → View all on map → What's around here</a>
 <a class="j" href="#/saved" onclick="hideDemo()"><b>D · Coming back</b>My Japan → saved places on a map → make a list</a>
 <a class="j" href="#/search?q=airport%20to%20Sapporo" onclick="hideDemo()"><b>E · A clear transport answer</b>Search “airport to Sapporo”</a>
 <a class="j" href="#/guide/otaru-from-sapporo-half-day-or-overnight" onclick="hideDemo()"><b>Redesigned guide page</b>Otaru: places in this guide, map, what next</a>
 <p class="note" style="padding:0">Tap the round <b>A/B</b> button at the top to switch the bottom navigation. Prototype: only Hokkaido places are in it so far; all ${Object.keys(D.guides).length} guides are searchable. Saved items stay on this phone.</p>
 <button class="go" style="margin:8px 0 0;width:100%" onclick="hideDemo()">Close</button>` };
window.hideDemo = () => $("#demo").classList.add("hidden");

// ---------- router ----------
function route() {
  const h = location.hash || "#/"; const p = h.slice(2).split("?")[0].split("/");
  if (MAP && p[0] !== "map") { MAP.remove(); MAP = null }
  window.scrollTo(0, 0); nav();
  if (p[0] === "" || h === "#/") return home();
  if (p[0] === "c") return collection(p[1]);
  if (p[0] === "place") return place(p[1]);
  if (p[0] === "explore") return explore();
  if (p[0] === "map") return mapPage();
  if (p[0] === "search") return search();
  if (p[0] === "dest") return p[1] ? hub() : dests();
  if (p[0] === "plan") return plan();
  if (p[0] === "saved") return savedPage();
  if (p[0] === "guide") return guide(p[1]);
  if (p[0] === "inspire") return inspire();
  notFound();
}
fetch("data.json?v=1").then(r => r.json()).then(d => { D = d; D.places.forEach(p => PL[p.id] = p); window.addEventListener("hashchange", route); route() });

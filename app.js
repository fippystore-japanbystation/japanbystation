/* Japan by Station · discovery prototype v2 (Hokkaido pilot). Real data only: places, times and "Our Take" come from our
   checked guides; coordinates from OpenStreetMap, checked by hand. Saved items live in this browser only. */
const LIVE = "https://japanbystation.com/";
let D, PL = {}, MAP = null;
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const V = () => $("#view");
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const store = { get(k, d) { try { return JSON.parse(localStorage.getItem("jbs_" + k)) ?? d } catch (e) { return d } }, set(k, v) { try { localStorage.setItem("jbs_" + k, JSON.stringify(v)) } catch (e) {} } };
const toast = m => { const t = $("#toast"); t.textContent = m; t.classList.remove("hidden"); clearTimeout(toast.h); toast.h = setTimeout(() => t.classList.add("hidden"), 1700) };
const qs = () => new URLSearchParams(location.hash.split("?")[1] || "");

const SV = (p, s = 18) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">${p}</svg>`;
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
  warn: '<path d="M12 3l10 18H2z"/><path d="M12 10v4M12 17v.5"/>',
};
const TYCOL = { sight: "#8B5E3C", nature: "#2F7D5B", onsen: "#B5543A", food: "#B7740C", family: "#3D6FB6", event: "#4C8FB8", views: "#5B4B8A", stay: "#7A6A55" };
const TYNAME = { sight: "Sight", nature: "Nature", onsen: "Onsen", food: "Food", family: "Family", event: "Winter event", views: "View", stay: "Stay" };

function km(a, b) { const R = 6371, r = x => x * Math.PI / 180; const dLa = r(b[0] - a[0]), dLo = r(b[1] - a[1]); const h = Math.sin(dLa / 2) ** 2 + Math.cos(r(a[0])) * Math.cos(r(b[0])) * Math.sin(dLo / 2) ** 2; return 2 * R * Math.asin(Math.sqrt(h)) }
const fmtKm = d => d < 1 ? Math.round(d * 1000) + " m" : (d < 10 ? d.toFixed(1) : Math.round(d)) + " km";
const fmtMin = m => m < 60 ? m + " min" : (Math.floor(m / 60) + "h" + (m % 60 ? " " + String(m % 60).padStart(2, "0") + "m" : ""));
const isDay = p => p.t && p.t >= 40 && p.area !== "Sapporo";
const VISIT = v => /overnight|stay/i.test(v) ? 9999 : /evening/i.test(v) ? 180 : /half day/i.test(v) ? 180 : /30 min/.test(v) ? 30 : /1–2/.test(v) ? 90 : /2–3/.test(v) ? 150 : /3–4/.test(v) ? 210 : /2 hours/.test(v) ? 120 : /1 hour/.test(v) ? 60 : 120;
const START = { "st-sapporo": "Sapporo Station", "st-otaru": "Otaru Station", "st-asahikawa": "Asahikawa Station", "st-chitose": "New Chitose Airport", "st-hakodate": "Hakodate Station" };
const startLL = id => D.stations[id].ll;
function nearestStation(p) { let b = null; for (const [id, s] of Object.entries(D.stations)) { const d = km(p.ll, s.ll); if (!b || d < b[1]) b = [id, d] } return b }
const TODAY = new Date(); TODAY.setHours(0, 0, 0, 0);
const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
function evInfo(p) {
  const e = p.ot && p.ot.ev; if (!e) return null;
  const a = new Date(e[0] + "T00:00:00"), b = new Date(e[1] + "T00:00:00"); const same = a.getFullYear() === b.getFullYear();
  const txt = (a.getMonth() === b.getMonth() && same ? a.getDate() + "–" + b.getDate() + " " + MON[a.getMonth()] : a.getDate() + " " + MON[a.getMonth()] + (same ? "" : " " + a.getFullYear()) + " – " + b.getDate() + " " + MON[b.getMonth()]) + " " + b.getFullYear();
  const days = (a - TODAY) / 864e5; const st = b < TODAY ? "past" : a <= TODAY ? "now" : days <= 62 ? "soon" : "ahead";
  return { a, b, txt: (p.ot.evapprox ? "About " : "") + txt, st, name: p.ot.evname || "" };
}
const ST_LABEL = { now: "On now", soon: "Coming soon", ahead: "Plan ahead", past: "Finished" };
function dateBadge(p) { const e = evInfo(p); if (!e) return ""; return `<span class="date ${e.st}">${SV(IC.cal, 13)} ${e.name ? esc(e.name) + " · " : ""}${esc(e.txt)} · ${ST_LABEL[e.st]}</span>` }

const saved = () => store.get("saved", { places: [], guides: [] });
function isSaved(kind, id) { return saved()[kind].includes(id) }
const heartSvg = on => `<svg width="18" height="18" viewBox="0 0 24 24" fill="${on ? "currentColor" : "none"}" stroke="currentColor" stroke-width="2"><path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/></svg>`;
function toggleSave(kind, id, quiet) { const s = saved(); const i = s[kind].indexOf(id); if (i >= 0) { s[kind].splice(i, 1); quiet || toast("Removed from My Japan") } else { s[kind].unshift(id); quiet || toast("Saved to My Japan") } store.set("saved", s); $$(`[data-save="${kind}:${id}"]`).forEach(b => { b.classList.toggle("on", i < 0); b.innerHTML = heartSvg(i < 0) + (b.dataset.lbl ? " " + (i < 0 ? "Saved" : "Save") : "") }) }
const heart = (kind, id, cls = "heart", lbl) => { const on = isSaved(kind, id); return `<button class="${cls} ${on ? "on" : ""}" data-save="${kind}:${id}" ${lbl ? 'data-lbl="1"' : ""} aria-label="Save">${heartSvg(on)}${lbl ? " " + (on ? "Saved" : "Save") : ""}</button>` };
function recent(id) { const r = store.get("recent", []).filter(x => x !== id); r.unshift(id); store.set("recent", r.slice(0, 12)) }
document.addEventListener("click", e => { const b = e.target.closest("[data-save]"); if (b) { e.preventDefault(); e.stopPropagation(); const [k, id] = b.dataset.save.split(":"); toggleSave(k, id) } });

const COLS = [
  { id: "snow-no-ski", t: "Snow Without Skiing", kick: "Winter in Japan", s: "Snow parks, penguins in the snow and ice festivals", f: p => p.tags.includes("snowplay") || p.tags.includes("animals") || p.tags.includes("festival"), img: "tomamu-ice" },
  { id: "unreal", t: "Japan That Feels Unreal", kick: "Beyond the ordinary", s: "Places that don't look real in winter", f: p => p.tags.includes("unreal"), img: "blue-pond" },
  { id: "nocar", t: "No Car? No Problem.", kick: "Hokkaido by train & bus", s: "Day trips from Sapporo by train and bus", f: p => p.tags.includes("nocar") && isDay(p), img: "otaru-canal" },
  { id: "relax", t: "Relax & Unwind", s: "Onsen towns and steaming valleys", f: p => p.tags.includes("onsen") || p.tags.includes("relax"), img: "jozankei" },
  { id: "eat", t: "Eat Like a Local", s: "Markets, seafood bowls and lamb barbecue", f: p => p.ty === "food", img: "hakodate-asaichi" },
  { id: "views", t: "Find Beautiful Views", s: "Night views, lights and photo spots", f: p => p.tags.includes("views") || p.tags.includes("photo"), img: "moiwa" },
  { id: "kids", t: "Travel with Kids", s: "Penguins, snow play and cookies", f: p => p.tags.includes("kids"), img: "otaru-aquarium" },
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

const phImg = p => p.img ? `<img loading="lazy" src="${esc(p.img)}" alt="${esc(p.n)}">` : `<div class="noimg" style="background:${TYCOL[p.ty]}">${SV(IC[p.ty], 30)}</div>`;
function travelFact(p, from) { from = from || "st-sapporo"; if (from === "st-sapporo" && p.t) return [`From Sapporo`, fmtMin(p.t)]; return [`Straight line`, fmtKm(km(startLL(from), p.ll))] }
function card(p, from, inMap) {
  const [tl, tv] = travelFact(p, from);
  return `<div class="pc"><a class="ph" href="#/place/${p.id}">${phImg(p)}</a>${heart("places", p.id)}
  <div class="bd">${dateBadge(p)}<h3>${esc(p.n)}</h3><div class="loc">${esc(p.area)}, Hokkaido · ${TYNAME[p.ty]}</div>
  <div class="facts"><div><b>${tl}</b>${tv}</div><div><b>Visit</b>${esc(p.v)}</div><div><b>Access</b>${p.car ? "Car needed" : "No car"}</div></div>
  <p class="why">${esc(p.why)}</p>
  <div class="cta"><a class="pri" href="#/place/${p.id}">Details</a>${inMap ? `<a href="https://www.google.com/maps/dir/?api=1&destination=${p.ll[0]},${p.ll[1]}&travelmode=transit" target="_blank" rel="noopener">Directions</a>` : `<a href="#/map?p=${p.id}">Map</a>`}${heart("places", p.id, "hbtn")}</div></div></div>`;
}
function lrow(p, sub) { return `<a class="lrow" href="#/place/${p.id}"><div class="li">${phImg(p)}</div><div class="lt"><b>${esc(p.n)}</b><small>${esc(sub || (p.area + " · " + p.v))}</small>${dateBadge(p)}</div>${heart("places", p.id, "hbtn sm")}</a>` }
const visual = ps => ({ cards: withImg(ps), rest: ps.filter(p => !p.img) });
function tile(c) { let p = PL[c.img]; if (!p || !p.img) p = withImg(colPlaces(c))[0]; return `<a class="tile" href="#/c/${c.id}">${p ? `<img loading="lazy" src="${esc(p.img)}" alt="">` : ""}<span>${c.reel ? `<em>${esc(c.reel)}</em>` : ""}${esc(c.t)}<small>${colPlaces(c).length} places</small></span></a>` }
const shortT = s => { const t = (D.guides[s] || {}).t || s; return t.split(/[:?]/)[0] };
function glink(s, sid, sec) { const g = D.guides[s] || {}; return `<a href="${LIVE}${s}${sid ? "#" + sid : ""}" target="_blank" rel="noopener">${g.img ? `<img loading="lazy" src="${esc(g.img)}" alt="">` : `<div class="gi"></div>`}<div><div class="gt">${esc(g.t || s)}</div><div class="gs">${sec && sec !== "Top" ? "Jumps to: " + esc(sec) : esc((g.c || "").slice(0, 96))}</div></div></a>` }

function home() {
  const stories = [
    { c: "snow-no-ski", kick: "Winter in Japan", t: "Snow Without Skiing", s: `${colPlaces(COL("snow-no-ski")).length} winter experiences beyond the slopes.`, p: "asahiyama-zoo" },
    { c: "unreal", kick: "Beyond the ordinary", t: "Japan That Feels Unreal", s: `Discover ${colPlaces(COL("unreal")).length} places you never knew existed.`, p: "blue-pond" },
    { c: "nocar", kick: "Hokkaido by train", t: "No Car? No Problem.", s: `${colPlaces(COL("nocar")).length} day trips from Sapporo by train and bus.`, p: "otaru-canal" },
  ];
  const feel = ["relax", "snow-no-ski", "nature", "eat", "views", "kids", "special"].map(COL).filter(c => colPlaces(c).length >= 3);
  const cnt = c => Object.values(D.guides).filter(g => g.city === c).length;
  V().innerHTML = `
  <section class="story" id="story">${stories.map((s, i) => `<a class="slide" href="#/c/${s.c}"><img src="${esc(PL[s.p].img)}" alt="" ${i ? 'loading="lazy"' : ""}><div class="cap"><span class="kick">${esc(s.kick)}</span><h1>${esc(s.t)}</h1><p>${esc(s.s)}</p><span class="more">Explore the collection →</span></div></a>`).join("")}</section>
  <div class="dots" id="dots">${stories.map((_, i) => `<i class="${i ? "" : "on"}"></i>`).join("")}</div>
  <div class="quick"><a href="#/inspire">${SV(IC.spark)} Inspire me</a><a href="#/explore">${SV(IC.pin)} Explore nearby</a><a href="#/map">${SV(IC.map)} Open map</a></div>
  <section class="sec"><h2>What do you feel like?</h2><div class="row">${feel.map(c => tile(c)).join("")}</div>
   <div class="intent"><a href="#/plan">First time in Japan</a><a href="#/c/nocar">Without a car</a><a href="#/c/oneday">Only one day</a><a href="#/explore?time=180">A few hours free</a></div></section>
  <section class="sec"><h2>Explore by destination</h2><div class="row"><a class="tile dcard" href="#/dest/hokkaido"><img src="${esc(PL["otaru-canal"].img)}" alt=""><span>Hokkaido<small>${cnt("Hokkaido")} guides · ${D.places.length} places</small></span></a>
   ${["Tokyo", "Osaka", "Kyoto", "Fukuoka"].map(c => `<a class="tile dcard soft" href="#/dest/${c.toLowerCase()}"><span>${c}<small>${cnt(c)} guides</small></span></a>`).join("")}</div><p class="note"><a href="#/dest" class="lnk">All destinations →</a></p></section>
  <section class="sec"><h2>Seen on Instagram</h2><p class="sub">The places from our most-watched Reels.</p><div class="row">${COLS.filter(c => c.reel).map(c => tile(c)).join("")}</div></section>
  <section class="sec"><h2>This season</h2><div class="tabs" id="seasonTabs"><button data-s="now" class="on">On now</button><button data-s="soon">Coming soon</button><button data-s="ahead">Plan ahead</button></div><div class="row" id="seasonRow"></div></section>
  <section class="sec"><h2>Beyond the usual</h2><p class="sub">Been to Japan before? Go further.</p><div class="row">${withImg(colPlaces(COL("beyond")).concat(colPlaces(COL("unreal")))).filter((p, i, a) => a.indexOf(p) === i).map(p => card(p)).join("")}</div></section>
  <section class="sec"><h2>Explore from your station</h2><a class="stationcta" href="#/explore?from=st-sapporo"><div class="mini sm"><div id="miniMap" style="position:absolute;inset:0"></div></div><div><b>Staying near Sapporo Station?</b><span>See what fits in a few hours, half a day or a full day, without a car.</span></div></a></section>
  <section class="sec"><h2>Plan your trip</h2><a class="plancta" href="#/plan?d=hokkaido"><b>Let's plan your Hokkaido trip</b><span>When to go · Where to stay · From the airport · Car or not · Which pass · What to book</span><em>Start →</em></a></section>
  ${recentBlock()}`;
  const fill = st => { const ps = D.places.filter(p => { const e = evInfo(p); return e && e.st === st }).sort((a, b) => evInfo(a).a - evInfo(b).a); $("#seasonRow").innerHTML = ps.map(p => card(p)).join("") || `<div class="empty">Nothing in our guides yet.</div>`; $$("#seasonTabs button").forEach(b => b.classList.toggle("on", b.dataset.s === st)) };
  $$("#seasonTabs button").forEach(b => b.onclick = () => fill(b.dataset.s)); fill("now");
  const sc = $("#story"); sc.onscroll = () => { const i = Math.round(sc.scrollLeft / sc.clientWidth); $$("#dots i").forEach((d, j) => d.classList.toggle("on", i === j)) };
  miniMap("miniMap", D.places.filter(p => p.t && p.t < 70), "st-sapporo");
}
function recentBlock() { const r = store.get("recent", []).map(i => PL[i]).filter(Boolean); if (!r.length) return ""; return `<section class="sec"><h2>Continue exploring</h2><p class="sub">Recently viewed on this phone.</p><div class="row">${r.map(p => card(p)).join("")}</div></section>` }

function inspire() {
  const pool = withImg(D.places).filter(p => { const e = evInfo(p); return !e || e.st !== "past" });
  const seen = store.get("seenInspire", []); pool.sort(() => Math.random() - .5); pool.sort((a, b) => seen.includes(a.id) - seen.includes(b.id));
  V().innerHTML = `<div class="feed" id="feed">${pool.map(p => { const ot = p.ot || {}; return `<section class="fs"><img src="${esc(p.img)}" alt="" loading="lazy"><div class="fcap">${dateBadge(p)}<h2>${esc(p.n)}</h2><div class="floc">${SV(IC.pin, 14)} ${esc(p.area)}, Hokkaido${p.t ? " · " + fmtMin(p.t) + " from Sapporo" : ""}</div>
   <p>${esc(ot.best || p.why)}</p><div class="fbtn">${heart("places", p.id, "hbtn", 1)}<a href="#/place/${p.id}">Details</a><button onclick="document.getElementById('feed').scrollBy({top:innerHeight,behavior:'smooth'})">Show me another ↓</button></div></div></section>` }).join("")}</div>`;
  const f = $("#feed"); f.onscroll = () => { const i = Math.round(f.scrollTop / f.clientHeight); const p = pool[i]; if (p && !seen.includes(p.id)) { seen.push(p.id); store.set("seenInspire", seen.slice(-40)) } };
}

function collection(id) {
  const c = COL(id); if (!c) return notFound();
  const sub = qs().get("s"); const all = colPlaces(c);
  const subs = SUBS.filter(([k]) => { const n = all.filter(p => p.tags.includes(k) || p.ty === k).length; return n >= 2 && n < all.length });
  const ps = sub ? all.filter(p => p.tags.includes(sub) || p.ty === sub) : all; const { cards, rest } = visual(ps);
  const gs = [...new Set(all.map(p => p.g))]; const hp = PL[c.img] && PL[c.img].img ? PL[c.img] : withImg(all)[0];
  V().innerHTML = `<div class="hub">${hp ? `<img src="${esc(hp.img)}" alt="">` : ""}<div>${c.reel ? `<span class="kick">Seen on Instagram · ${esc(c.reel)}</span>` : c.kick ? `<span class="kick">${esc(c.kick)}</span>` : ""}<h1>${esc(c.t)}</h1><div style="opacity:.92">${esc(c.s)}</div></div></div>
  ${subs.length ? `<div class="grp">What kind?</div><div class="chips"><a href="#/c/${id}" class="${!sub ? "on" : ""}">All ${all.length}</a>${subs.map(([k, n]) => `<a href="#/c/${id}?s=${k}" class="${sub === k ? "on" : ""}">${n}</a>`).join("")}</div>` : ""}
  <div class="btns" style="padding:6px 16px 4px"><a class="pri" href="#/map?c=${id}${sub ? "&s=" + sub : ""}">${SV(IC.map, 16)} View all on map</a><button onclick="saveAll('${id}')">${heartSvg(false)} Save all</button></div>
  <div class="grp">Places</div><div class="list">${cards.map(p => card(p)).join("")}</div>${rest.length ? `<div style="height:8px"></div>${rest.map(p => lrow(p)).join("")}` : ""}
  <div class="grp">Read more in our guides</div><div class="glist">${gs.map(s => glink(s)).join("")}</div>
  <section class="sec"><h2>More like this</h2><div class="row">${COLS.filter(x => x.id !== id && !x.reel && colPlaces(x).length >= 3).slice(0, 6).map(x => tile(x)).join("")}</div></section>`;
}
window.saveAll = id => { const s = saved(); colPlaces(COL(id)).forEach(p => { if (!s.places.includes(p.id)) s.places.unshift(p.id) }); store.set("saved", s); toast("All places saved"); route() };

function groupMentions(p) {
  const start = (p.ot && p.ot.src) || p.g; const G = { start: [], get: [], day: [], more: [] };
  for (const m of p.mentions) { const g = D.guides[m[0]] || {}; if (m[0] === start && !G.start.length) G.start.push(m); else if (/getting/i.test(g.cat || "")) G.get.push(m); else if (/day trip/i.test(g.cat || "")) G.day.push(m); else G.more.push(m) }
  return G;
}
function place(id) {
  const p = PL[id]; if (!p) return notFound(); recent(id);
  const ot = p.ot || {}; const ns = nearestStation(p); const acc = ot.acc; const accSt = acc && acc[0] ? D.stations[acc[0]].n : null;
  const sim = D.places.filter(x => x.id !== id && x.tags.filter(t => p.tags.includes(t)).length >= 2).slice(0, 8);
  const G = groupMentions(p);
  const rowsOT = [["worth", "Worth it?"], ["best", "Best time"], ["long", "How long"], ["combo", "Combine with"], ["watch", "Watch out for"]].filter(([k]) => ot[k]);
  const nearFood = D.places.filter(x => x.id !== id && x.ty === "food" && km(p.ll, x.ll) <= 3), nearSee = D.places.filter(x => x.id !== id && x.ty !== "food" && km(p.ll, x.ll) <= 3);
  const getG = G.get[0] || null;
  V().innerHTML = `<div class="ph2">${phImg(p)}${heart("places", id)}</div>${p.credit ? `<div class="credit">${esc(p.credit)}${/credited in our guide/.test(p.credit) ? ` · <a href="${LIVE}${p.g}" target="_blank">see guide</a>` : ""}</div>` : ""}
  <div class="pad"><span class="badge" style="color:${TYCOL[p.ty]}">${SV(IC[p.ty], 13)} ${TYNAME[p.ty]}</span>${dateBadge(p)}<h1>${esc(p.n)}</h1><div class="loc">${esc(p.area)}, Hokkaido${p.approx ? " · map pin is approximate" : ""}</div>
  <p class="big">${esc(p.why)}</p>
  ${rowsOT.length ? `<div class="take"><div class="th">Our Take</div>${rowsOT.map(([k, n]) => `<div class="tr"><b>${n}</b><span>${esc(ot[k])}</span></div>`).join("")}<div class="tsrc">From our guide <a href="${LIVE}${ot.src}" target="_blank">${esc(shortT(ot.src))}</a>${ot.checked ? " · checked " + esc(ot.checked) : ""}</div></div>` : ""}
  <div class="kv">${acc ? `<div><b>Getting there</b><span>${accSt ? `<strong>${esc(accSt)}</strong> · ` : ""}${esc(acc[1])}</span></div>` : ""}
   ${p.t ? `<div><b>From Sapporo</b><span>${fmtMin(p.t)} one way · ${esc(p.tt || "")}</span></div>` : ""}
   <div><b>Visit</b><span>${esc(p.v)}</span></div><div><b>When</b><span>${esc(p.season)}</span></div><div><b>Access</b><span>${p.car ? "Car needed" : "Train / bus, no car needed"}</span></div></div>
  <p class="note" style="padding:0">Closest station on the map: ${esc(D.stations[ns[0]].n)}, ${fmtKm(ns[1])} in a straight line${acc && acc[0] && acc[0] !== ns[0] ? " (not the one to use)" : ""}.</p>
  <div class="btns" style="margin-top:12px">${heart("places", id, "pri", 1)}<a href="https://www.google.com/maps/dir/?api=1&destination=${p.ll[0]},${p.ll[1]}&travelmode=transit" target="_blank" rel="noopener">Directions</a><a href="https://www.google.com/maps/search/?api=1&query=${p.ll[0]},${p.ll[1]}" target="_blank" rel="noopener">Google Maps</a></div></div>
  ${(nearFood.length || nearSee.length || getG) ? `<div class="grp">Build around this place</div><div class="build">
   ${getG ? `<a href="${LIVE}${getG[0]}${getG[1] ? "#" + getG[1] : ""}" target="_blank"><b>How to get there</b><span>${esc(shortT(getG[0]))}</span></a>` : ""}
   ${nearFood.length ? `<a href="#/map?p=${id}&ty=food"><b>Food nearby</b><span>${nearFood.map(x => esc(x.n)).join(" · ")}</span></a>` : ""}
   ${nearSee.length ? `<a href="#/map?p=${id}"><b>Also within 3 km</b><span>${nearSee.map(x => esc(x.n)).join(" · ")}</span></a>` : ""}</div>` : ""}
  <div class="grp">What's around here?</div><div class="chips" id="rad">${[0.5, 1, 3, 5, 10, 30].map(r => `<button data-r="${r}" class="${r === 5 ? "on" : ""}">${r < 1 ? "500 m" : r + " km"}</button>`).join("")}<a href="#/map?p=${id}">${SV(IC.map, 14)} Map</a></div><div id="near"></div>
  <p class="note">Straight-line distances, not walking or driving routes.</p>
  <div class="grp">In our guides</div>
  ${G.start.length ? `<div class="sub2">Start here</div><div class="glist">${G.start.map(m => glink(...m)).join("")}</div>` : ""}
  ${G.get.length ? `<div class="sub2">How to get there</div><div class="glist">${G.get.slice(0, 2).map(m => glink(...m)).join("")}</div>` : ""}
  ${G.day.length ? `<div class="sub2">Make it a day</div><div class="glist">${G.day.slice(0, 2).map(m => glink(...m)).join("")}</div>` : ""}
  ${p.mentions.length > 3 ? `<details class="all" style="margin-top:10px"><summary>View all ${p.mentions.length} guides that mention it</summary><div class="glist" style="padding:8px 0 0">${p.mentions.map(m => glink(...m)).join("")}</div></details>` : ""}
  ${withImg(sim).length ? `<section class="sec"><h2>Similar places</h2><div class="row">${withImg(sim).map(x => card(x)).join("")}</div></section>` : ""}`;
  const near = r => { const n = D.places.filter(x => x.id !== id).map(x => [x, km(p.ll, x.ll)]).filter(x => x[1] <= r).sort((a, b) => a[1] - b[1]); $("#near").innerHTML = n.length ? n.map(([x, d]) => lrow(x, (d < 0.06 ? "Same place" : fmtKm(d) + " away") + " · " + x.v)).join("") : `<div class="empty">Nothing else from our guides within ${r < 1 ? "500 m" : r + " km"} yet.</div>`; $$("#rad button").forEach(b => b.classList.toggle("on", +b.dataset.r === r)) };
  $$("#rad button").forEach(b => b.onclick = () => near(+b.dataset.r)); near(5);
}

const AREAS = { "": "All of Hokkaido", sapporo: "Sapporo", otaru: "Otaru & Yoichi", furano: "Biei & Furano", asahikawa: "Asahikawa & Sounkyo", south: "Onsen south of Sapporo", hakodate: "Hakodate & the south", far: "Tomamu, Niseko & the east" };
const AREA_OF = p => ({ Sapporo: "sapporo", Otaru: "otaru", Yoichi: "otaru", Biei: "furano", Furano: "furano", Asahikawa: "asahikawa", Sounkyo: "asahikawa", Noboribetsu: "south", Jozankei: "south", "Lake Shikotsu": "south", Hakodate: "hakodate", Matsumae: "hakodate" }[p.area] || "far");
const TL = { "180": "A few hours", "360": "Half day", "660": "Full day", "9999": "Overnight" }, HL = { walk: "Walking", transit: "Train & bus", drive: "Driving" };
function exploreResults(o) {
  const from = o.from || "st-sapporo", avail = o.time ? +o.time : 0; const R = { ok: [], tight: [], near: [], unv: [], no: [] };
  for (const p of D.places) {
    const e = evInfo(p); if (e && (e.st === "past" || e.st === "ahead")) continue;
    if (o.area && AREA_OF(p) !== o.area) continue;
    if (o.i.length && !o.i.some(i => p.tags.includes(i) || p.ty === i)) continue;
    if (o.how === "transit" && p.car) continue;
    const d = km(startLL(from), p.ll), vis = VISIT(p.v);
    if (o.how === "walk" && d > 2.5) continue;
    if (!avail || avail === 9999) { (from === "st-sapporo" && p.t ? R.ok : d < 3 ? R.near : R.unv).push([p, d]); continue }
    if (vis >= 9999) { R.no.push([p, d]); continue }
    if (from === "st-sapporo" && p.t && p.t >= 20 && o.how !== "drive" && o.how !== "walk") { const tot = 2 * p.t + vis; if (tot + 60 <= avail) R.ok.push([p, d, tot]); else if (tot <= avail) R.tight.push([p, d, tot]); else R.no.push([p, d, tot]) }
    else if (d < 3) R.near.push([p, d]);
    else if (2 * (d / 80 * 60) + vis > avail) R.no.push([p, d]);
    else R.unv.push([p, d]);
  }
  const byT = (a, b) => (a[0].t || 999) - (b[0].t || 999); R.ok.sort(byT); R.tight.sort(byT); R.near.sort((a, b) => a[1] - b[1]); R.unv.sort((a, b) => a[1] - b[1]);
  return R;
}
function explore() {
  const q = qs(); const o = { from: q.get("from") || "", time: q.get("time") || "", how: q.get("how") || "", area: q.get("area") || "", i: (q.get("i") || "").split(",").filter(Boolean) }; const view = q.get("v") || "cards", go = q.get("go");
  window.__set = (k, v) => { const n = qs(); if (v) n.set(k, v); else n.delete(k); location.hash = "#/explore?" + n.toString() };
  const INT = [["nature", "Nature"], ["food", "Food"], ["onsen", "Onsen"], ["snowplay", "Snow"], ["kids", "Kids"], ["views", "Views"], ["free", "Free"], ["unreal", "Unreal places"]];
  const chip = (k, v, lab, on) => `<button class="${on ? "on" : ""}" onclick="__set('${k}','${on ? "" : v}')">${lab}</button>`;
  if (go) {
    const sum = [o.from ? START[o.from] : "Sapporo Station", TL[o.time] || "Any time", HL[o.how] || "Any transport", o.area ? AREAS[o.area] : "", o.i.length ? o.i.length + " interests" : ""].filter(Boolean).join(" · ");
    const R = exploreResults(o); const from = o.from || "st-sapporo"; const avail = +o.time || 0;
    let html = `<div class="sumbar"><span>${SV(IC.pin, 15)} ${esc(sum)}</span><button onclick="__set('go','')">Edit</button></div>
    <div class="seg">${["cards", "list", "map"].map(v => `<button class="${view === v ? "on" : ""}" onclick="${v === "map" ? `location.hash='#/map?ex='+encodeURIComponent(qs().toString())` : `__set('v','${v}')`}">${v === "cards" ? "Cards" : v === "list" ? "List" : "Map"}</button>`).join("")}</div>`;
    const totTxt = x => x[2] ? `${fmtMin(x[0].t)} each way · ${fmtMin(x[2])} in total` : "";
    const sec = (title, arr, note, mk) => arr.length ? `<div class="grp">${title} (${arr.length})</div>${note ? `<p class="note">${note}</p>` : ""}${view === "list" ? arr.map(x => lrow(x[0], mk(x).replace(/<[^>]+>/g, "").trim())).join("") : `<div class="list">${withImg(arr.map(x => x[0])).map(p => { const x = arr.find(y => y[0] === p); return `<div>${mk(x) ? `<div class="tot">${mk(x)}</div>` : ""}${card(p, from)}</div>` }).join("")}</div>${arr.filter(x => !x[0].img).map(x => lrow(x[0], mk(x).replace(/<[^>]+>/g, "").trim())).join("")}`}` : "";
    html += sec(`<span class="lvl g"></span>Comfortable`, R.ok, avail && avail < 9999 ? `Fits ${fmtMin(avail)} with at least an hour to spare for waiting and changes.` : "", totTxt);
    html += sec(`<span class="lvl o"></span>Possible but tight`, R.tight, `Fits on paper, with under an hour to spare: plan around the timetable.`, x => `${SV(IC.warn, 13)} ${totTxt(x)} · tight for ${fmtMin(avail)}`);
    html += sec(`Close to ${esc(D.stations[from].n)}`, R.near, `Within 3 km in a straight line. Walking time not checked.`, x => fmtKm(x[1]) + " straight line · " + x[0].v);
    html += sec(`<span class="lvl w"></span>Travel time not checked`, R.unv, `No checked journey time from ${esc(D.stations[from].n)} yet${o.how === "drive" ? " (driving times aren't in our guides yet)" : ""}. Shown by straight-line distance.`, x => fmtKm(x[1]) + " straight line · " + x[0].v);
    if (R.no.length) html += `<details class="all" style="margin-top:14px"><summary>Doesn't fit this time (${R.no.length})</summary><p class="note" style="padding:6px 0">Checked travel times, or too far even at 80 km/h in a straight line.</p>${R.no.map(x => lrow(x[0], (x[0].t ? fmtMin(x[0].t) + " each way · " : "") + x[0].v)).join("")}</details>`;
    if (!R.ok.length && !R.tight.length && !R.near.length && !R.unv.length) html += `<div class="empty">Nothing matches all of that. Try more time, or remove an interest.</div>`;
    V().innerHTML = html; return;
  }
  V().innerHTML = `<div class="pad" style="padding-bottom:0"><h1>Explore</h1><p class="loc">Answer what you like, skip the rest.</p></div>
  <div class="q"><h3>Where are you starting from?</h3><div class="chips">${Object.entries(START).map(([k, n]) => chip("from", k, n, o.from === k)).join("")}</div>
  <h3>Where do you want to go?</h3><div class="chips">${Object.entries(AREAS).map(([k, n]) => chip("area", k, n, o.area === k)).join("")}<a href="#/dest">Other destinations</a></div>
  <h3>How much time do you have in total?</h3><div class="chips">${Object.entries(TL).map(([v, n]) => chip("time", v, n, o.time === v)).join("")}</div>
  <h3>How are you travelling?</h3><div class="chips">${Object.entries(HL).map(([v, n]) => chip("how", v, n, o.how === v)).join("")}</div>
  <h3>What interests you?</h3><div class="chips">${INT.map(([k, n]) => { const on = o.i.includes(k); const nx = on ? o.i.filter(x => x !== k) : [...o.i, k]; return `<button class="${on ? "on" : ""}" onclick="__set('i','${nx.join(",")}')">${n}</button>` }).join("")}</div></div>
  <button class="go" onclick="__set('go','1')">Show me places</button>`;
}

const REG = [["Hokkaido", /\b(hokkaido|sapporo|otaru|hakodate|biei|furano|asahikawa|niseko|noboribetsu|jozankei|chitose|tomamu|sounkyo|abashiri|yoichi|shikotsu|teine|moiwa|susukino|odori)\b/], ["Tokyo", /\b(tokyo|shibuya|shinjuku|asakusa|ueno|ginza|akihabara|narita|haneda)\b/], ["Osaka", /\b(osaka|namba|umeda|dotonbori|shinsaibashi|kansai|usj)\b/], ["Kyoto", /\b(kyoto|arashiyama|gion|fushimi)\b/], ["Fukuoka", /\b(fukuoka|hakata|tenjin)\b/], ["Nara", /\bnara\b/], ["Hiroshima", /\b(hiroshima|miyajima)\b/], ["Nagoya", /\bnagoya\b/], ["Okinawa", /\b(okinawa|naha)\b/]];
function parseQ(q) {
  const l = q.toLowerCase(); const c = { region: null, from: null, cond: [] };
  for (const [r, re] of REG) if (re.test(l)) { c.region = r; break }
  const fm = l.match(/\b(sapporo|otaru|asahikawa|hakodate)\b/); if (c.region === "Hokkaido" && fm && /(day trip|from|near|without|no car|half day|hours)/.test(l)) c.from = fm[1];
  if (/(without (a )?car|no car|car[- ]free|by train|public transport)/.test(l)) c.cond.push(["nocar", "No car"]);
  if (/(day trip|one day|1 day)/.test(l)) c.cond.push(["daytrip", "Day trip"]);
  if (/(kid|child|family)/.test(l)) c.cond.push(["kids", "With kids"]);
  if (/(onsen|hot spring)/.test(l)) c.cond.push(["onsen", "Onsen"]);
  if (/(snow|sled|ski)/.test(l)) c.cond.push(["snowplay", "Snow"]);
  if (/(food|eat|market|seafood|breakfast|ramen|lamb)/.test(l)) c.cond.push(["food", "Food"]);
  if (/\bfree\b/.test(l)) c.cond.push(["free", "Free"]);
  return c;
}
function search() {
  const q = decodeURIComponent((location.hash.split("q=")[1] || "")).trim(); const c = parseQ(q);
  const STOP = ["the", "to", "in", "a", "of", "and", "for", "from", "with", "what", "where", "how", "can", "do", "is", "my", "without", "no", "car", "day", "trip", "near", "best", "things"];
  const toks = q.toLowerCase().split(/[^\w']+/).filter(t => t.length > 1 && !STOP.includes(t));
  const sc = (txt, title) => { txt = txt.toLowerCase(); title = (title || "").toLowerCase(); let s = 0; for (const t of toks) { if (title.includes(t)) s += 5; else if (txt.includes(t)) s += 2; else s -= 4 } return s };
  let html = `<form class="search-in" onsubmit="location.hash='#/search?q='+encodeURIComponent(this.q.value);return false"><input name="q" value="${esc(q)}" placeholder="Try: Sapporo day trip without car" autofocus></form>`;
  if (!q) { html += `<div class="grp">Try</div><div class="intent">${["Sapporo day trip without car", "airport to Sapporo", "onsen near Sapporo", "penguins", "seafood breakfast", "Blue Pond last bus", "Namba"].map(x => `<a href="#/search?q=${encodeURIComponent(x)}">${x}</a>`).join("")}</div>`; V().innerHTML = html; return }
  const condTags = c.cond.map(x => x[0]);
  if (c.region || c.cond.length) html += `<div class="chips">${c.region ? `<span class="cchip">${SV(IC.pin, 13)} ${c.from ? "From " + c.from[0].toUpperCase() + c.from.slice(1) : c.region}</span>` : ""}${c.cond.map(x => `<span class="cchip">${x[1]}</span>`).join("")}</div>`;
  let pls = [];
  if (!c.region || c.region === "Hokkaido") {
    pls = D.places.map(p => { let s = sc([p.n, p.area, p.why, p.tags.join(" "), TYNAME[p.ty]].join(" "), p.n + " " + p.area); const hit = condTags.filter(t => t === "daytrip" ? isDay(p) : t === "nocar" ? !p.car : (p.tags.includes(t) || p.ty === t)).length; if (condTags.length) { if (hit < condTags.length) return [p, -99]; s = Math.max(s, 0) + 10 * hit } return [p, s] }).filter(x => x[1] > 0);
    if (c.from === "sapporo" && condTags.includes("daytrip")) pls.sort((a, b) => (a[0].t || 999) - (b[0].t || 999)); else pls.sort((a, b) => b[1] - a[1]);
  }
  const regRe = c.region ? REG.find(r => r[0] === c.region)[1] : null;
  const inReg = (s, g) => !c.region || g.city === c.region || regRe.test(s.replace(/-/g, " "));
  const bonus = s => (condTags.includes("nocar") && /without-a-car|train|bus/.test(s) ? 4 : 0) + (condTags.includes("daytrip") && /day-trip|extra-day|one-day|half-day|from-sapporo/.test(s) ? 4 : 0);
  const gall = Object.entries(D.guides).map(([s, g]) => [s, g, sc([g.t, g.c, g.city, g.cat, s.replace(/-/g, " ")].join(" "), g.t + " " + s.replace(/-/g, " ")) + bonus(s)]);
  const gIn = gall.filter(x => inReg(x[0], x[1]) && (x[2] > 0 || (c.region && condTags.length && bonus(x[0]) > 0))).sort((a, b) => b[2] - a[2]);
  const gOut = c.region ? gall.filter(x => !inReg(x[0], x[1]) && x[2] > 0).sort((a, b) => b[2] - a[2]) : [];
  const cls = COLS.filter(x => !x.reel).map(x => [x, (condTags.length ? condTags.filter(t => t === "daytrip" ? ["nocar", "oneday"].includes(x.id) : t === "nocar" ? x.id === "nocar" : t === "kids" ? x.id === "kids" : t === "onsen" ? x.id === "relax" : t === "food" ? x.id === "eat" : t === "snowplay" ? x.id === "snow-no-ski" : false).length * 6 : 0) + Math.max(sc(x.t + " " + x.s, x.t), condTags.length ? 0 : -1)]).filter(x => x[1] > 0 && (!c.region || c.region === "Hokkaido")).sort((a, b) => b[1] - a[1]);
  html += `<p class="note">Searching ${Object.keys(D.guides).length} guides and ${D.places.length} Hokkaido places (other regions: guides only, for now).</p>`;
  if (pls.length) html += `<div class="grp">Recommended places (${pls.length})</div>${pls.slice(0, 8).map(([p]) => lrow(p, (p.t ? fmtMin(p.t) + " from Sapporo · " : "") + p.area + " · " + p.v)).join("")}`;
  if (cls.length) html += `<div class="grp">Collections</div><div class="row">${cls.slice(0, 4).map(([x]) => tile(x)).join("")}</div>`;
  if (gIn.length) html += `<div class="grp">Guides${c.region ? " for " + c.region : ""} (${gIn.length})</div><div class="glist">${gIn.slice(0, 8).map(([s]) => glink(s)).join("")}</div>`;
  if (gOut.length) html += `<details class="all" style="margin-top:12px"><summary>Similar in other regions (${gOut.length})</summary><div class="glist" style="padding:8px 0 0">${gOut.slice(0, 8).map(([s]) => glink(s)).join("")}</div></details>`;
  if (!pls.length && !gIn.length && !cls.length) html += `<div class="empty">Nothing matches “${esc(q)}” yet. Try fewer words, or <a class="lnk" href="#/explore">explore by interest</a>.</div>`;
  V().innerHTML = html;
}

function hub(slug) {
  if (slug !== "hokkaido") return cityLite(slug);
  const hk = Object.entries(D.guides).filter(([, g]) => g.city === "Hokkaido");
  const firstG = ["sapporo-winter-things-i-wish-i-knew", "new-chitose-airport-to-sapporo", "sapporo-where-to-stay-first-trip", "hokkaido-without-a-car-in-winter"];
  const day = withImg(D.places.filter(isDay)).sort((a, b) => a.t - b.t);
  const by = re => hk.filter(([s, g]) => re.test(g.cat || "")).map(([s]) => s);
  const S = [["first", "First time"], ["season", "This winter"], ["day", "Day trips"], ["nocar", "No car"], ["kids", "Kids"], ["eat", "Food"], ["stay", "Stay"], ["move", "Getting around"]];
  V().innerHTML = `<div class="hub"><img src="${esc(PL["otaru-canal"].img)}" alt=""><div><h1>Hokkaido</h1><div style="opacity:.92">${hk.length} guides · ${D.places.length} places on the map</div></div></div>
  <div class="chips" style="padding-top:12px">${S.map(([a, n]) => `<button onclick="document.getElementById('${a}').scrollIntoView({behavior:'smooth'})">${n}</button>`).join("")}<a href="#/map">${SV(IC.map, 14)} Map</a></div>
  <section class="sec" id="first"><h2>First time in Hokkaido</h2><p class="sub">Start with these four.</p><div class="glist">${firstG.map(s => glink(s)).join("")}</div></section>
  <section class="sec" id="season"><h2>Hokkaido this winter</h2><div class="row">${withImg(D.places.filter(p => { const e = evInfo(p); return e && (e.st === "now" || e.st === "soon") })).map(p => card(p)).join("")}</div></section>
  <section class="sec" id="day"><h2>Day trips from Sapporo</h2><p class="sub">Sorted by checked travel time from Sapporo Station.</p><div class="row">${day.map(p => card(p)).join("")}</div></section>
  <section class="sec" id="nocar"><h2>No car? No problem.</h2><div class="row">${withImg(colPlaces(COL("nocar"))).map(p => card(p)).join("")}</div></section>
  <section class="sec" id="kids"><h2>With kids</h2><div class="row">${withImg(colPlaces(COL("kids"))).map(p => card(p)).join("")}</div></section>
  <section class="sec" id="eat"><h2>Eat like a local</h2>${colPlaces(COL("eat")).map(p => lrow(p)).join("")}</section>
  <section class="sec" id="stay"><h2>Where to stay</h2><div class="glist">${by(/stay/i).map(s => glink(s)).join("")}</div></section>
  <section class="sec" id="move"><h2>Getting around</h2><div class="glist">${by(/getting/i).slice(0, 8).map(s => glink(s)).join("")}</div></section>
  <section class="sec"><h2>All Hokkaido guides</h2><details class="all"><summary>Show all ${hk.length}</summary><div class="glist" style="padding:10px 0 0">${hk.map(([s]) => glink(s)).join("")}</div></details></section>`;
}
function cityLite(slug) {
  const city = slug[0].toUpperCase() + slug.slice(1); const gs = Object.entries(D.guides).filter(([, g]) => g.city === city);
  const cats = {}; gs.forEach(([s, g]) => (cats[g.cat || "Guides"] = cats[g.cat || "Guides"] || []).push(s));
  V().innerHTML = `<div class="pad"><span class="badge">Coming next in the pilot</span><h1>${esc(city)}</h1><p class="loc">${gs.length} guides. Places and the map come after Hokkaido.</p></div>
  ${Object.entries(cats).sort((a, b) => b[1].length - a[1].length).map(([c, l]) => `<section class="sec"><h2>${esc(c)}</h2><p class="sub">${l.length} guides</p><div class="glist">${l.slice(0, 4).map(s => glink(s)).join("")}</div>${l.length > 4 ? `<details class="all" style="margin-top:8px"><summary>All ${l.length}</summary><div class="glist" style="padding:8px 0 0">${l.slice(4).map(s => glink(s)).join("")}</div></details>` : ""}</section>`).join("")}`;
}
function dests() {
  const cnt = c => Object.values(D.guides).filter(g => g.city === c).length;
  const others = ["Tokyo", "Osaka", "Kyoto", "Fukuoka", "Hiroshima", "Nara", "Nagoya", "Okinawa"];
  V().innerHTML = `<div class="pad"><h1>Destinations</h1></div><div class="row"><a class="tile dcard" href="#/dest/hokkaido"><img src="${esc(PL["otaru-canal"].img)}" alt=""><span>Hokkaido<small>${cnt("Hokkaido")} guides · ${D.places.length} places</small></span></a></div>
  <div class="grp">Guides only, places coming next</div><div class="glist">${others.map(c => `<a href="#/dest/${c.toLowerCase()}"><div class="gi"></div><div><div class="gt">${c}</div><div class="gs">${cnt(c)} guides</div></div></a>`).join("")}</div>`;
}

const STEPS = [
  ["when", "When should I go?", "Winter is snow, lights and festivals; cherry blossom comes late April to May.", ["sapporo-winter-things-i-wish-i-knew", "sapporo-snow-festival-2027", "hokkaido-cherry-blossom-may-goryokaku-matsumae"]],
  ["days", "How many days do I need?", "We don't have a single answer page yet. Each day trip below is a full day from Sapporo, so count the ones you want and add your arrival day.", ["sapporo-extra-day-otaru-jozankei-asahikawa", "sapporo-winter-day-trips-to-book"], "oneday"],
  ["stay", "Where should I stay?", "", ["sapporo-where-to-stay-first-trip", "hokkaido-luxury-hotels-winter"]],
  ["air", "How do I get from the airport?", "", ["new-chitose-airport-to-sapporo", "new-chitose-airport-to-furano-winter", "niseko-first-ski-trip-from-new-chitose"]],
  ["car", "Do I need a car?", "", ["hokkaido-without-a-car-in-winter"], "nocar"],
  ["pass", "Which transport pass?", "", ["hokkaido-rail-pass-which-one-pays", "suica-in-hokkaido-where-it-works"]],
  ["book", "What should I book ahead?", "", ["sapporo-winter-day-trips-to-book", "yoichi-whisky-distillery-from-otaru"]],
  ["plan", "Ready-made day plans", "", ["otaru-from-sapporo-half-day-or-overnight", "asahiyama-zoo-in-winter-from-sapporo", "noboribetsu-onsen-from-sapporo-day-trip-or-night"]],
];
function plan() {
  const d = qs().get("d"); const done = store.get("planDone", []);
  if (!d) { V().innerHTML = `<div class="pad"><h1>Let's plan your Japan trip</h1><p class="loc">Where are you going?</p></div><div class="destpick">${[["hokkaido", "Hokkaido", "otaru-canal"], ["tokyo", "Tokyo"], ["osaka", "Osaka"], ["kyoto", "Kyoto"]].map(([k, n, im]) => `<a href="#/plan?d=${k}">${im ? `<img src="${esc(PL[im].img)}" alt="">` : ""}<span>${n}${im ? "" : "<small>Guides by topic</small>"}</span></a>`).join("")}<a href="#/" class="ns"><span>Not sure yet?<small>Get inspired first</small></span></a></div>`; return }
  if (d !== "hokkaido") { location.replace("#/dest/" + d); return }
  V().innerHTML = `<div class="pad"><span class="badge">Hokkaido</span><h1>Plan your Hokkaido trip</h1><p class="loc">${done.length} of ${STEPS.length} done · tick each step when it's sorted</p><div class="prog"><i style="width:${done.length / STEPS.length * 100}%"></i></div></div>
  ${STEPS.map(([k, t, ans, gs, col], i) => `<section class="step ${done.includes(k) ? "done" : ""}"><div class="sh"><span class="n">${String(i + 1).padStart(2, "0")}</span><h3>${t}</h3><button onclick="tick('${k}')">${done.includes(k) ? "Done ✓" : "Mark done"}</button></div>
   <p class="ans">${esc(ans || (D.guides[gs[0]] || {}).c || "")}</p><div class="glist">${gs.filter(s => D.guides[s]).map(s => glink(s)).join("")}</div>${col ? `<a class="lnk" style="display:block;margin:8px 16px 0" href="#/c/${col}">See the places: ${esc(COL(col).t)} →</a>` : ""}</section>`).join("")}`;
}
window.tick = k => { const d = store.get("planDone", []); const i = d.indexOf(k); i >= 0 ? d.splice(i, 1) : d.push(k); store.set("planDone", d); route() };

function savedPage() {
  const s = saved(); const ps = s.places.map(i => PL[i]).filter(Boolean); const tab = qs().get("t") || "places";
  const cols = store.get("cols", {});
  const near = D.places.filter(p => !s.places.includes(p.id) && ps.some(x => km(x.ll, p.ll) <= 10));
  const tagc = {}; ps.forEach(p => p.tags.forEach(t => tagc[t] = (tagc[t] || 0) + 1)); const topT = Object.entries(tagc).sort((a, b) => b[1] - a[1]).slice(0, 2).map(x => x[0]);
  const like = D.places.filter(p => !s.places.includes(p.id) && !near.includes(p) && topT.some(t => p.tags.includes(t)));
  let html = `<div class="pad"><h1>My Japan</h1><p class="loc">Saved on this phone · no account needed</p></div>
  <div class="seg">${[["places", "Places " + ps.length], ["lists", "My lists"], ["recent", "Recent"]].map(([k, n]) => `<button class="${tab === k ? "on" : ""}" onclick="location.hash='#/saved?t=${k}'">${n}</button>`).join("")}</div>`;
  if (tab === "places") {
    if (!ps.length) html += `<div class="empty">Tap the heart on any place to keep it here. <a class="lnk" href="#/inspire">Get inspired</a></div>`;
    else {
      html += `<div class="btns" style="padding:0 16px 6px"><a class="pri" href="#/map?saved=1">${SV(IC.map, 16)} My places on the map</a></div>`;
      const by = {}; ps.forEach(p => (by[p.area] = by[p.area] || []).push(p));
      for (const [a, l] of Object.entries(by)) html += `<div class="grp">${esc(a)} · ${l.length}</div>${l.map(p => lrow(p, p.v + (p.t ? " · " + fmtMin(p.t) + " from Sapporo" : ""))).join("")}`;
      const first = ps[0]; const fn = D.places.filter(x => x.id !== first.id && km(first.ll, x.ll) <= 3);
      if (fn.length) html += `<section class="sec"><h2>Build around ${esc(first.n)}</h2><p class="sub">Within 3 km, from our guides.</p>${fn.map(x => lrow(x, fmtKm(km(first.ll, x.ll)) + " · " + TYNAME[x.ty] + " · " + x.v)).join("")}<a class="lnk" style="display:block;margin:6px 16px" href="#/place/${first.id}">How to get there and Our Take →</a></section>`;
      if (withImg(near).length) html += `<section class="sec"><h2>Near your saved places</h2><p class="sub">Within 10 km in a straight line, not saved yet.</p><div class="row">${withImg(near).map(p => card(p)).join("")}</div></section>`;
      if (withImg(like).length) html += `<section class="sec"><h2>More like what you saved</h2><div class="row">${withImg(like).slice(0, 8).map(p => card(p)).join("")}</div></section>`;
    }
  } else if (tab === "lists") {
    html += `<form class="search-in" onsubmit="newList(this.n.value);return false"><input name="n" placeholder="New list, e.g. Hokkaido Feb 2027"><button class="addb">Add</button></form>`;
    const names = Object.keys(cols);
    if (!names.length) html += `<div class="empty">Make lists like “Hokkaido with kids” and add your saved places to them.</div>`;
    for (const n of names) html += `<div class="grp">${esc(n)} · ${cols[n].length}</div>${cols[n].map(i => PL[i]).filter(Boolean).map(p => lrow(p)).join("") || `<p class="note">Empty. Add from your saved places:</p>`}<div class="chips">${ps.filter(p => !cols[n].includes(p.id)).map(p => `<button onclick="addTo('${esc(n)}','${p.id}')">+ ${esc(p.n)}</button>`).join("")}</div>`;
  } else { const r = store.get("recent", []).map(i => PL[i]).filter(Boolean); html += r.length ? r.map(p => lrow(p)).join("") : `<div class="empty">Places you open will show up here.</div>` }
  V().innerHTML = html;
}
window.newList = n => { n = (n || "").trim(); if (!n) return; const c = store.get("cols", {}); c[n] = c[n] || []; store.set("cols", c); route() };
window.addTo = (n, id) => { const c = store.get("cols", {}); (c[n] = c[n] || []).push(id); store.set("cols", c); toast("Added to " + n); route() };

function guide(slug) {
  const g = D.guides[slug]; if (!g) return notFound();
  const ps = D.places.filter(p => p.mentions.some(m => m[0] === slug)); const main = ps.find(p => p.g === slug) || ps[0];
  const nxt = main ? withImg(D.places.filter(p => !ps.includes(p) && p.tags.filter(t => main.tags.includes(t)).length >= 2)).slice(0, 6) : [];
  const cols = main ? COLS.filter(c => !c.reel && c.f(main)).slice(0, 4) : [];
  V().innerHTML = `<div class="ph2"><img src="${esc(g.img || "")}" alt="${esc(g.alt)}">${heart("guides", slug)}</div>
  <div class="pad"><span class="badge">${esc(g.cat || "")}</span><h1>${esc(g.t)}</h1>${main && main.t ? `<div class="loc">From Sapporo ${fmtMin(main.t)} · ${esc(main.v)} · ${main.car ? "Car" : "No car"}</div>` : ""}
  <p class="big">${esc(g.c)}</p><div class="btns">${heart("guides", slug, "pri", 1)}<a href="${LIVE}${slug}" target="_blank">Read the full guide ↗</a></div></div>
  ${ps.length ? `<div class="grp">Places in this guide (${ps.length})</div><div class="mini"><div id="gMap" style="position:absolute;inset:0"></div></div><div style="height:10px"></div>${ps.map(p => lrow(p, p.v + " · " + TYNAME[p.ty])).join("")}
   <div class="btns" style="padding:4px 16px"><a href="#/map?g=${slug}">${SV(IC.map, 16)} Open on the big map</a><button onclick="${ps.map(p => `isSaved('places','${p.id}')||toggleSave('places','${p.id}',1)`).join(";")};toast('All places saved');route()">${heartSvg(false)} Save all places</button></div>` : ""}
  <p class="note" style="margin-top:12px">These modules sit around the article. The article itself stays the same, at the same address.</p>
  ${nxt.length ? `<section class="sec"><h2>What to do next</h2><div class="row">${nxt.map(p => card(p)).join("")}</div></section>` : ""}
  ${cols.length ? `<section class="sec"><h2>In these collections</h2><div class="row">${cols.map(c => tile(c)).join("")}</div></section>` : ""}
  <section class="sec"><h2>Plan it</h2><a class="plancta" href="#/plan?d=hokkaido"><b>Plan your Hokkaido trip, step by step</b><em>Start →</em></a></section>`;
  if (ps.length) miniMap("gMap", ps);
}
function notFound() { V().innerHTML = `<div class="empty">Not found. <a class="lnk" href="#/">Back to Discover</a></div>` }

const STYLE = "https://tiles.openfreemap.org/styles/liberty";
function groupClose(ps) { const g = []; for (const p of ps) { const h = g.find(x => km(x[0].ll, p.ll) < 0.08); h ? h.push(p) : g.push([p]) } return g }
function pinLabel(p, from) { if (from === "st-sapporo" && p.t) return fmtMin(p.t) + " from Sapporo"; if (from) return fmtKm(km(startLL(from), p.ll)) + " away"; return "" }
function addPins(map, ps, opts = {}) {
  const groups = groupClose(ps);
  for (const grp of groups) {
    const p = grp[0]; const sv = grp.some(x => isSaved("places", x.id)); const el = document.createElement("div"); const lab = pinLabel(p, opts.from);
    el.className = "pin" + (sv ? " saved" : ""); el.style.setProperty("--c", TYCOL[p.ty]);
    el.innerHTML = `<i>${SV(IC[p.ty], 13)}</i><span><b>${esc(p.n.replace(/ \(.*\)/, ""))}${grp.length > 1 ? ` +${grp.length - 1}` : ""}</b>${lab ? `<small>${esc(lab)}</small>` : ""}</span>`; el.dataset.id = p.id;
    el.onclick = e => { e.stopPropagation(); opts.onPick ? opts.onPick(p, grp) : (location.hash = "#/place/" + p.id) };
    new maplibregl.Marker({ element: el, anchor: "left" }).setLngLat([p.ll[1], p.ll[0]]).addTo(map);
  }
  const lab = () => map.getContainer().classList.toggle("zfar", map.getZoom() < 8.2 && groups.length > 6); map.on("zoom", lab); lab();
}
function fit(map, ps, from, pad) { const pts = ps.map(p => p.ll); if (from) pts.push(startLL(from)); if (!pts.length) return; const b = new maplibregl.LngLatBounds(); pts.forEach(l => b.extend([l[1], l[0]])); map.fitBounds(b, { padding: pad || 50, maxZoom: 13, duration: 0 }) }
function stationPin(map, id) { const el = document.createElement("div"); el.className = "pin st"; el.innerHTML = `<i>${SV(IC.station, 13)}</i><span><b>${esc(D.stations[id].n)}</b><small>your start</small></span>`; new maplibregl.Marker({ element: el, anchor: "left" }).setLngLat([startLL(id)[1], startLL(id)[0]]).addTo(map) }
function miniMap(elId, ps, from, interactive) {
  const el = document.getElementById(elId); if (!el || !window.maplibregl) return;
  const m = new maplibregl.Map({ container: el, style: STYLE, center: [141.35, 43.06], zoom: 6, interactive: !!interactive, attributionControl: { compact: true } });
  m.on("load", () => { addPins(m, ps, { from }); if (from) stationPin(m, from); fit(m, ps, from, 30) });
}
function circle(c, r) { const pts = []; for (let i = 0; i <= 64; i++) { const a = i / 64 * 2 * Math.PI; pts.push([c[1] + r / (111.32 * Math.cos(c[0] * Math.PI / 180)) * Math.cos(a), c[0] + r / 110.57 * Math.sin(a)]) } return { type: "Feature", geometry: { type: "Polygon", coordinates: [pts] } } }
function mapPage() {
  const q = qs(); let ctx = D.places.filter(p => { const e = evInfo(p); return !e || e.st !== "past" }), title = "All places", center = null, from = null, summary = "";
  if (q.get("c")) { const c = COL(q.get("c")); ctx = colPlaces(c); if (q.get("s")) ctx = ctx.filter(p => p.tags.includes(q.get("s")) || p.ty === q.get("s")); title = c.t }
  if (q.get("saved")) { ctx = saved().places.map(i => PL[i]).filter(Boolean); title = "My saved places" }
  if (q.get("g")) { ctx = D.places.filter(p => p.mentions.some(m => m[0] === q.get("g"))); title = shortT(q.get("g")) }
  if (q.get("p")) { center = PL[q.get("p")]; title = "Around " + center.n }
  if (q.get("ex")) { const e = new URLSearchParams(q.get("ex")); const o = { from: e.get("from") || "", time: e.get("time") || "", how: e.get("how") || "", area: e.get("area") || "", i: (e.get("i") || "").split(",").filter(Boolean) }; const R = exploreResults(o); ctx = [...R.ok, ...R.tight, ...R.near, ...R.unv].map(x => x[0]); from = o.from || "st-sapporo"; summary = [START[from], TL[o.time], HL[o.how]].filter(Boolean).join(" · ") }
  const ty = q.get("ty") || "";
  V().innerHTML = `<div class="mapwrap"><div id="map"></div><div class="mapbar">${summary ? `<div class="sumbar onmap"><span>${SV(IC.pin, 15)} ${esc(summary)}</span><a href="#/explore?${esc(q.get("ex"))}">Edit</a></div>` : ""}<div class="chips"><span class="ctitle">${esc(title)}</span>${Object.keys(TYNAME).filter(t => ctx.some(p => p.ty === t)).map(t => `<button data-ty="${t}" class="${ty === t ? "on" : ""}">${TYNAME[t]}</button>`).join("")}</div></div>
   <button class="areabtn hidden" id="area">Search this area</button><div class="mapcards" id="mc"><button class="handle" id="handle" aria-label="Show or hide cards"><i></i></button><div class="row" id="mcards"></div></div></div>`;
  let list = ty ? ctx.filter(p => p.ty === ty) : ctx;
  $$("[data-ty]").forEach(b => b.onclick = () => { const n = qs(); if (b.dataset.ty === ty) n.delete("ty"); else n.set("ty", b.dataset.ty); location.hash = "#/map?" + n.toString() });
  $("#handle").onclick = () => $("#mc").classList.toggle("down");
  MAP && MAP.remove(); const map = MAP = new maplibregl.Map({ container: "map", style: STYLE, center: [141.6, 43.2], zoom: 6.3, attributionControl: { compact: true } });
  map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "top-right");
  const pick = p => { $$(".pin").forEach(e => e.classList.toggle("hl", e.dataset.id === p.id)); $("#mc").classList.remove("down"); const c = document.getElementById("mc-" + p.id); c && c.scrollIntoView({ behavior: "smooth", inline: "start", block: "nearest" }) };
  const showCards = ps => { $("#mcards").innerHTML = ps.map(p => `<div id="mc-${p.id}">${card(p, from, true)}</div>`).join("") || `<div class="pc" style="padding:12px">Nothing from our guides in this area yet.</div>`; ps.forEach(p => { const e = document.getElementById("mc-" + p.id); e && (e.onclick = ev => { if (ev.target.closest("a,button")) return; map.flyTo({ center: [p.ll[1], p.ll[0]], zoom: Math.max(map.getZoom(), 11) }); pick(p) }) }) };
  const PAD = { top: summary ? 120 : 80, bottom: 250, left: 30, right: 150 };
  map.on("load", () => {
    const all = center ? D.places : list; addPins(map, all, { onPick: pick, from }); if (from) stationPin(map, from);
    if (center) {
      const draw = r => { const src = map.getSource("rad"); const f = circle(center.ll, r); src ? src.setData(f) : (map.addSource("rad", { type: "geojson", data: f }), map.addLayer({ id: "rad", type: "fill", source: "rad", paint: { "fill-color": "#C8102E", "fill-opacity": .07 } }), map.addLayer({ id: "radl", type: "line", source: "rad", paint: { "line-color": "#C8102E", "line-width": 1.5, "line-dasharray": [2, 2] } }));
        const inR = D.places.filter(p => km(center.ll, p.ll) <= r && (!ty || p.ty === ty)).sort((a, b) => km(center.ll, a.ll) - km(center.ll, b.ll)); showCards(inR);
        const b = new maplibregl.LngLatBounds(); f.geometry.coordinates[0].forEach(c => b.extend(c)); map.fitBounds(b, { padding: PAD, duration: 400 }); $$("[data-r]").forEach(x => x.classList.toggle("on", +x.dataset.r === r)) };
      $(".mapbar .chips").innerHTML = `<span class="ctitle">What's around ${esc(center.n)}?</span>` + [0.5, 1, 3, 5, 10].map(r => `<button data-r="${r}">${r < 1 ? "500 m" : r + " km"}</button>`).join("") + `<span class="ctitle soft">straight line</span>`;
      $$("[data-r]").forEach(x => x.onclick = () => draw(+x.dataset.r)); draw(ty ? 3 : 5); pick(center);
    } else { fit(map, list, from, PAD); showCards(list) }
    map.on("moveend", () => $("#area").classList.remove("hidden"));
  });
  $("#area").onclick = () => { const b = map.getBounds(); const vis = (center ? D.places : list).filter(p => b.contains([p.ll[1], p.ll[0]])); showCards(vis); $("#area").classList.add("hidden"); toast(vis.length + " places in this area") };
}

const HEARTP = '<path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/>', LISTP = '<path d="M4 6h16M4 12h16M4 18h10"/>';
const NAVS = { A: [["#/", IC.spark, "Discover"], ["#/dest", '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>', "Destinations"], ["#/explore", IC.pin, "Explore"], ["#/plan", LISTP, "Plan"], ["#/saved", HEARTP, "Saved"]],
  B: [["#/", IC.spark, "Discover"], ["#/explore", IC.pin, "Explore"], ["#/map", IC.map, "Map"], ["#/saved", HEARTP, "Saved"], ["#/plan", LISTP, "Plan"]] };
function nav() { const v = store.get("nav2", "B"); $("#navab").textContent = v; const h = location.hash || "#/"; $("#bottom").innerHTML = NAVS[v].map(([u, i, n]) => `<a href="${u}" class="${(u === "#/" ? h === "#/" || h === "" : h.startsWith(u)) ? "on" : ""}">${SV(i, 21)}${n}</a>`).join("") }
$("#navab").onclick = () => { const v = store.get("nav2", "B") === "A" ? "B" : "A"; store.set("nav2", v); nav(); toast("Navigation version " + v) };
$("#openSearch").onclick = () => location.hash = "#/search";
$("#demoBtn").onclick = () => { const d = $("#demo"); d.classList.toggle("hidden"); d.innerHTML = `<h3>Try the journeys (v2)</h3>
 <a class="j" href="#/" onclick="hideDemo()"><b>A · No destination in mind</b>Swipe the story at the top, or Inspire me → swipe places → save a few</a>
 <a class="j" href="#/explore?from=st-sapporo&time=360&how=transit&go=1" onclick="hideDemo()"><b>B · Sapporo Station, half a day, no car</b>Comfortable / tight / not checked, then Map</a>
 <a class="j" href="#/c/reel-otaru" onclick="hideDemo()"><b>C · From an Instagram Reel</b>Otaru Reel → View all on map → what's around</a>
 <a class="j" href="#/saved" onclick="hideDemo()"><b>D · Coming back</b>My Japan → map → Build around a place</a>
 <a class="j" href="#/search?q=Sapporo%20day%20trip%20without%20car" onclick="hideDemo()"><b>E · Search</b>“Sapporo day trip without car”</a>
 <a class="j" href="#/place/otaru-canal" onclick="hideDemo()"><b>Place page with Our Take</b>Otaru Canal</a>
 <a class="j" href="#/plan?d=hokkaido" onclick="hideDemo()"><b>Plan as an adviser</b>Hokkaido, step by step</a>
 <p class="note" style="padding:0">The round button at the top switches navigation A/B (B is now the default). Only Hokkaido has places so far; all guides are searchable. Saved items stay on this phone.</p>
 <button class="go" style="margin:8px 0 0;width:100%" onclick="hideDemo()">Close</button>` };
window.hideDemo = () => $("#demo").classList.add("hidden");

function route() {
  document.documentElement.style.setProperty("--toph", $(".top").offsetHeight + "px");
  const h = location.hash || "#/"; const p = h.slice(2).split("?")[0].split("/");
  if (MAP && p[0] !== "map") { MAP.remove(); MAP = null }
  document.body.classList.toggle("feedmode", p[0] === "inspire");
  window.scrollTo(0, 0); nav();
  if (p[0] === "" || h === "#/") return home();
  const R = { c: () => collection(p[1]), place: () => place(p[1]), explore, map: mapPage, search, dest: () => p[1] ? hub(p[1]) : dests(), plan, saved: savedPage, guide: () => guide(p[1]), inspire };
  (R[p[0]] || notFound)();
}
fetch("data.json?v=5").then(r => r.json()).then(d => { D = d; D.places.forEach(p => PL[p.id] = p); window.addEventListener("hashchange", route); route() });

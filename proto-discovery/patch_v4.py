# v4 (17 Dec 19:04, Ling + ChatGPT test round): origin consistency, search intent, 10-section home,
# experience-first titles, Guides tab + Travel Essentials, honest travel facts.
import shutil
F = "/home/claude/proto/site/app.js"; shutil.copy(F, F + ".v31.bak"); s = open(F).read()
def rep(a, b, cnt=1):
    global s
    assert a in s, "missing: " + a[:100]; s = s.replace(a, b, cnt)

# ---- 1. origins: the user's base everywhere; other origins only labelled as such
rep('const START_HK = { "st-sapporo": "Sapporo", "st-otaru": "Otaru", "st-asahikawa": "Asahikawa", "st-hakodate": "Hakodate", "st-chitose": "New Chitose Airport" };',
    'const START_HK = { "st-sapporo": "Sapporo", "st-otaru": "Otaru", "st-hakodate": "Hakodate", "st-chitose": "New Chitose Airport" };')
rep('const isDay = p =>', 'const ORG = () => { const st = trip().st; return st && START[st] ? st : RC.hub };\nconst isDay = p =>')
rep('function travelFact(p, from) { from = from || trip().st || RC.hub; const t = timeFrom(p, from); if (t) return ["From " + cityName(from), fmtMin(t[0])]; if (p.t && from !== "st-sapporo") return ["From Sapporo", fmtMin(p.t)]; if (!p.ll) return ["Where", p.area]; const d = km(startLL(from), p.ll); return d <= 6 ? ["From " + cityName(from), fmtKm(d)] : ["Where", p.area] }',
    'function travelFact(p, from) { from = from || ORG(); const t = timeFrom(p, from); if (t) return ["From " + cityName(from), fmtMin(t[0]) + (p.walk ? " + walk" : "")]; if (p.t && from !== RC.hub) return ["From " + RC.city + " (not your base)", fmtMin(p.t)]; if (!p.ll) return ["Where", p.area]; const d = km(startLL(from), p.ll); return d <= 6 ? ["Straight line from " + cityName(from), fmtKm(d)] : ["Where", p.area] }')
rep('const t = timeFrom(p, RC.hub); return `<section class="fs">', 'const t = timeFrom(p, ORG()); return `<section class="fs">')
rep('${esc(p.area)}, ${esc(RC.name)}${t ? " · " + fmtMin(t[0]) + " from " + esc(RC.city) : ""}', '${esc(p.area)}, ${esc(RC.name)}${t ? " · " + fmtMin(t[0]) + " from " + esc(cityName(ORG())) : ""}')
rep('<h2>${esc(p.hook || p.n)}</h2><div class="fname">${esc(p.n)}</div>', '<h2>${esc(p.xt || p.hook || p.n)}</h2><div class="fname">${esc(p.n)}</div>')
rep('const a = p.av || {}; const T = trip(); const t = []; const st = T.st && T.st !== RC.hub ? T.st : null;\n  const mt = st ? timeFrom(p, st) : null;\n  if (mt) t.push(["From " + cityName(st), fmtMin(mt[0])]); else if (p.t && p.kind !== "station") t.push(["From " + RC.city, fmtMin(p.t)]);',
    'const a = p.av || {}; const t = []; const st = ORG();\n  const mt = timeFrom(p, st);\n  if (mt) t.push(["From " + cityName(st), fmtMin(mt[0]) + (p.walk ? " + walk" : "")]); else if (p.t && p.kind !== "station") t.push(["From " + RC.city + (st !== RC.hub ? " (not your base)" : ""), fmtMin(p.t)]);\n  if (p.walk) t.push(["Then walk", p.walk]);')
rep('${p.t && p.kind !== "station" ? `<div><b>From ${esc(RC.city)}</b><span>${fmtMin(p.t)} one way · ${esc(p.tt || "")}</span></div>` : ""}',
    '${p.t && p.kind !== "station" ? `<div><b>From ${esc(RC.city)}${ORG() !== RC.hub ? " (not your base)" : ""}</b><span>${fmtMin(p.t)} one way${p.walk ? ", then " + esc(p.walk) + " on foot" : ""} · ${esc(p.tt || "")}</span></div>` : ""}')
# map from Explore: only checked times "fit"; the rest is labelled
rep('ctx = [...res.ok, ...res.tight, ...res.near].map(x => x[0]); extra = res.unv.map(x => x[0]); from = o.from || "st-sapporo"; summary = exSummary(o); title = "Fits your time" }',
    'ctx = [...res.ok, ...res.tight].map(x => x[0]); extra = res.near.concat(res.unv).map(x => x[0]); from = o.from || RC.hub; summary = exSummary(o); title = ctx.length ? "Fits your time (checked)" : "Nothing with a checked time yet"; if (!ctx.length) { ctx = res.near.map(x => x[0]); title = "Close to " + cityName(from) + " · time not checked" } }')

# ---- 2. search intent
rep('const fromM = l.match(/\\bfrom (sapporo|otaru|asahikawa|hakodate|chitose|the airport|airport)\\b/) || l.match(/\\b(sapporo|otaru|asahikawa|hakodate) (?=day trip|half day)/);',
    'const fromM = l.match(/\\bfrom (sapporo|otaru|asahikawa|hakodate|chitose|the airport|airport|osaka|umeda|namba|shin-osaka|tennoji|tokyo|shinjuku|shibuya|ueno|asakusa|ikebukuro)\\b/) || l.match(/\\b(sapporo|otaru|asahikawa|hakodate) (?=day trip|half day)/);\n  if (/\\b(free day|one day in|day in) (tokyo|osaka|sapporo)\\b/.test(l)) c.it.delete("daytrip");')
rep('if (fromM && !c.it.has("transport")) c.from = ORIGIN[fromM[1].replace("the ", "")];',
    'if (fromM && !c.it.has("transport")) c.from = ORIGIN[fromM[1].replace("the ", "")] || (REGIONS[fromM[1]] ? REGIONS[fromM[1]].hub : null);\n  if (c.it.has("daytrip") && !c.from && !c.near && !aw.length) c.from = ORG();')
rep('if (/(snow|sled|tubing)/.test(l)) c.cond.push(["snowplay", "Snow"]);', 'if (/(snow|sled|tubing)/.test(l)) c.cond.push(["snowplay", "Snow"]);\n  if (/\\b(rain|rainy|raining|indoor|indoors|wet)\\b/.test(l)) c.cond.push(["rainy", "Rainy day"]);')
rep("for (const t of condTags) cand = cand.filter(p => t === \"nocar\" ? !p.car : t === \"food\" ? (p.ty === \"food\" || p.tags.includes(\"food\")) : (p.tags.includes(t) || p.ty === t));",
    "for (const t of condTags) cand = cand.filter(p => t === \"nocar\" ? !p.car : t === \"food\" ? (p.ty === \"food\" || p.tags.includes(\"food\")) : t === \"rainy\" ? (p.tags.includes(\"rainy\") || p.tags.includes(\"indoor\")) : (p.tags.includes(t) || p.ty === t));")
rep('if (it.has("daytrip") && from) cand = cand.filter(p => p.ll && km(startLL(from), p.ll) > 3 && (timeFrom(p, from) ? timeFrom(p, from)[0] <= 150 : km(startLL(from), p.ll) <= 130));',
    'if (it.has("daytrip") && from) cand = cand.filter(p => p.ll && p.kind !== "station" && (p.tags.includes("daytrip") || isDay(p) || km(startLL(from), p.ll) > 12) && (timeFrom(p, from) ? timeFrom(p, from)[0] <= 150 : km(startLL(from), p.ll) <= 130));')
# kids: real kids places first, events and generic sights after
rep('const key = p => { let k = 0;', 'const key = p => { let k = 0; if (condTags.includes("kids")) k += (p.ty === "family" ? -60 : 0) + (p.tags.includes("animals") || p.tags.includes("theme park") || p.tags.includes("snowplay") ? -30 : 0) + (p.av && p.av.kind === "event" ? 40 : 0) + (p.ty === "sight" ? 15 : 0); if (it.has("daytrip")) k += (p.tags.includes("daytrip") || isDay(p) ? -80 : 0) + (p.av && p.av.kind === "event" ? 30 : 0);')
# day trips: collection and guides first, then places
rep('    if (pls.length) body += `<div class="grp">${esc(title)} (${pls.length})</div>',
    '    if (it.has("daytrip") && COL("daytrip")) body += `<div class="grp">Collection</div>${row(tile(COL("daytrip")), "tiles")}` + gBlock(0, "Day-trip guides");\n    if (pls.length) body += `<div class="grp">${esc(title)} (${pls.length})</div>')
rep('    body += gBlock();\n  } else body += gBlock();', '    if (!it.has("daytrip")) body += gBlock();\n  } else body += gBlock();')

# ---- 3. experience-first titles on cards and place pages
rep('<h3><a href="#/place/${p.id}">${esc(p.n)}</a></h3><div class="loc">${esc(p.area)}, ${esc((REGIONS[p.region] || RC).name)}</div>',
    '<h3><a href="#/place/${p.id}">${esc(p.xt || p.n)}</a></h3><div class="loc">${p.xt ? esc(p.n) + " · " : ""}${esc(p.area)}, ${esc((REGIONS[p.region] || RC).name)}</div>')

# ---- 4. navigation: Plan -> Guides (Travel Essentials)
rep('B: [["#/", IC.spark, "Discover"], ["#/explore", IC.pin, "Explore"], ["#/map", IC.map, "Map"], ["#/saved", HEARTP, "Saved"], ["#/plan", LISTP, "Plan"]] };',
    'B: [["#/", IC.spark, "Discover"], ["#/explore", IC.pin, "Explore"], ["#/map", IC.map, "Map"], ["#/saved", HEARTP, "Saved"], ["#/guides", LISTP, "Guides"]] };')
rep('  if (p[0] === "" || h === "#/") return home();', '  if (p[0] === "guides" || p[0] === "essentials") return guidesPage();\n  if (p[0] === "plan" && !qs().get("old")) { const d = qs().get("d"); if (d && REGIONS[d] && d !== RGN) setRegion(d); return guidesPage() }\n  if (p[0] === "" || h === "#/") return home();')

# ---- 5. home: the 10 sections, no repeats
a = s.index("function home() {"); b = s.index("function recentBlock()")
s = s[:a] + r'''const ESS = [["when", "When to visit", /in-(january|february|march|april|may|june|july|august|september|october|november|december)|when-to|best-time|season|cherry|autumn|winter-|summer|snow-festival/],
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
  const worth = take((RC.worth || []).map(i => PL[i]).filter(p => p && p.region === RGN && (!evInfo(p) || evInfo(p).st !== "past")), 8);
  const sevAll = D.places.filter(p => { if (R) return p.ot && p.ot.ev && avail(p, R) === "on"; const e = evInfo(p); return e && (e.st === "now" || e.st === "soon") }).sort((a, b) => evInfo(a).a - evInfo(b).a);
  const sev = take(sevAll, 8);
  const beyondC = COL(RGN === "hokkaido" ? "nocar" : "daytrip"); const beyond = beyondC ? take(withImg(colPlaces(beyondC)), 8) : [];
  const reels = COLS.filter(c => c.reel);
  const ess = ESS.map(([k, t, re]) => [k, t, regGuides().filter(([sl]) => re.test(sl)).length]).filter(x => x[2]);
  const sv = saved().places.map(i => PL[i]).filter(Boolean).slice(0, 8);
  const sec = (h, sub, inner, more) => inner ? `<section class="sec"><div class="sh2"><h2>${h}</h2>${sub ? `<p class="sub">${sub}</p>` : ""}</div>${inner}${more ? `<p class="note"><a class="lnk" href="${more[0]}">${more[1]} ${SV(IC.arrow, 14)}</a></p>` : ""}</section>` : "";
  V().innerHTML = `${regionTabs()}${tripBar()}
  <section class="story" id="story">${stories.map((s, i) => `<a class="slide${s.hero ? " hero0" : ""}" href="${s.href}">${s.imgM ? `<picture><source media="(max-width:700px)" srcset="${esc(s.imgM)}"><img src="${esc(s.img)}" alt="" style="--pos:${s.pos || "50% 50%"};--posm:${s.posM || s.pos || "50% 50%"}"></picture>` : `<img src="${esc(s.img)}" alt="" ${i ? 'loading="lazy"' : ""}>`}<div class="cap"><span class="kick">${esc(s.kick)}</span><h1>${esc(s.t)}</h1><p>${esc(s.s)}</p><span class="more">${esc(s.more || "Explore the collection")} ${SV(IC.arrow, 16)}</span></div>${s.credit ? `<small class="hcred">${esc(s.credit)}</small>` : ""}</a>`).join("")}
   <button class="sarrow l" aria-label="Previous" onclick="slide(-1)">‹</button><button class="sarrow r" aria-label="Next" onclick="slide(1)">›</button></section>
  <div class="dots" id="dots">${stories.map((_, i) => `<i class="${i ? "" : "on"}"></i>`).join("")}</div>
  <form class="hsearch" onsubmit="event.preventDefault();location.hash='#/search?q='+encodeURIComponent(this.q.value)">${SV(IC.search || IC.pin, 18)}<input name="q" placeholder="What do you want to do in ${esc(RC.name)}?" aria-label="Search"><button>Search</button></form>
  ${sec("What do you feel like doing?", "", row(feel.map(c => tile(c)).join(""), "tiles") + `<div class="intent">${RC.intents.map(([h, t]) => `<a href="${h}">${esc(t)}</a>`).join("")}</div>`)}
  ${sec("Experiences worth travelling for", "Things you can only do here, checked in our guides.", worth.length ? row(worth.map(p => card(p, null, false, R)).join("")) : "")}
  ${sec("How much time do you have?", "We only call it a fit when our guides give the travel time.", `<div class="timechips">${[["180", "A few hours"], ["360", "Half a day"], ["660", "A full day"], ["9999", "A night away"]].map(([v, l]) => `<a href="#/explore?time=${v}&go=1">${l}</a>`).join("")}</div>`)}
  ${sec(R ? "What's on during your visit" : "What's happening soon", R ? "Events and seasonal things on your dates." : "Set your dates in My trip to see only what's on for you.", sev.length ? row(sev.map(p => card(p, null, false, R)).join("")) : "", sevAll.length > sev.length ? ["#/c/" + (COL("lights") ? "lights" : "snow-no-ski"), "See all"] : null)}
  <section class="sec station-sec"><div class="stbox"><div class="sthead"><h2>Where are you staying?</h2><p class="sub">${esc(RC.stSub)}</p></div>
   <div class="chips" id="stChips">${Object.entries(START).map(([k, n]) => `<button data-st="${k}">${SV(IC.pin, 14)} ${n}</button>`).join("")}<button data-st="other">Somewhere else</button></div>
   <div class="tabs" id="minTabs">${[30, 60, 120].map(m => `<button data-m="${m}">${m} min</button>`).join("")}</div><div id="stRes"></div></div></section>
  ${sec(RGN === "hokkaido" ? "Explore Hokkaido without a car" : "Beyond " + esc(RC.name), beyondC ? esc(beyondC.s) : "", beyond.length ? row(beyond.map(p => card(p, null, false, R)).join("")) : "", beyondC ? ["#/c/" + beyondC.id, "See all " + colPlaces(beyondC).length] : null)}
  ${reels.length ? sec("Seen on Instagram", "The places from our most-watched Reels.", row(reels.map(c => tile(c)).join(""), "tiles")) : ""}
  ${sec("Travel essentials", "", `<div class="esslist">${ess.map(([k, t, n]) => `<a href="#/guides" data-e="${k}">${esc(t)}<small>${n} guides</small></a>`).join("")}</div>`, ["#/guides", "All " + esc(RC.name) + " guides"])}
  ${sv.length ? sec("Saved", "On this device.", row(sv.map(p => card(p)).join("")), ["#/saved", "All saved"]) : ""}
  ${recentBlock()}
  <section class="sec"><div class="sh2"><h2>Other destinations</h2></div>${row(Object.entries(REGIONS).filter(([k]) => k !== RGN).map(([k, r]) => `<a class="tile dcard" href="#/r/${k}"><img src="${esc(r.hero.imgM || gimg(r.heroG))}" alt=""><span>${esc(r.name)}<small>${ALLP.filter(p => p.region === k && !p.rest && p.kind !== "foodgroup").length} places</small></span></a>`).join(""), "tiles")}</section>`;
  $$(".esslist a").forEach(a => a.onclick = e => { e.preventDefault(); location.hash = "#/guides"; setTimeout(() => { const t = document.getElementById("e-" + a.dataset.e); t && t.scrollIntoView() }, 120) });
  let stSel = (T.st && START[T.st]) ? T.st : RC.hub, mSel = 60;
  const others = () => { const areas = {}; D.places.forEach(p => { if (p.kind !== "station" && !Object.values(START).includes(p.area)) areas[p.area] = (areas[p.area] || 0) + 1 }); const top = Object.entries(areas).filter(x => x[1] >= 2).sort((a, b) => b[1] - a[1]).slice(0, 14);
    return `<p class="note">Staying somewhere else? Search for your town, or pick an area we cover.</p><form class="hsearch in" onsubmit="event.preventDefault();location.hash='#/search?q='+encodeURIComponent(this.q.value)"><input name="q" placeholder="Your town or hotel area"><button>Search</button></form><div class="chips wrap">${top.map(([a, n]) => `<a href="#/search?q=${encodeURIComponent(a)}">${esc(a)} <small>${n}</small></a>`).join("")}</div><div class="btns pad0"><a class="pri" href="#/dest/${RGN}">Browse all of ${esc(RC.name)} ${SV(IC.arrow, 15)}</a><a href="#/map">${SV(IC.map, 15)} Map</a></div>` };
  const stFill = () => {
    $$("#stChips button").forEach(b => b.classList.toggle("on", b.dataset.st === stSel)); $$("#minTabs button").forEach(b => b.classList.toggle("on", +b.dataset.m === mSel));
    $("#minTabs").style.display = stSel === "other" ? "none" : "";
    if (stSel === "other") { $("#stRes").innerHTML = others(); return }
    const R = tripR(); const ok = p => !R || avail(p, R) !== "off";
    const ck = D.places.filter(p => p.ll && p.kind !== "station" && p.kind !== "stay" && ok(p)).map(p => [p, timeFrom(p, stSel)]).filter(x => x[1] && x[1][0] <= mSel && x[1][0] >= 0).sort((a, b) => (a[1][0] + prefScore(a[0]) / 3) - (b[1][0] + prefScore(b[0]) / 3));
    const wk = RC.walkKm || 2.5;
    const near = D.places.filter(p => p.ll && !timeFrom(p, stSel) && p.kind !== "station" && p.kind !== "stay" && km(startLL(stSel), p.ll) <= wk && ok(p)).sort((a, b) => km(startLL(stSel), a.ll) - km(startLL(stSel), b.ll));
    const city = cityName(stSel);
    let h = ck.length ? `<p class="note">One-way times from ${esc(city)}, as checked in our guides.</p>${row(ck.slice(0, 12).map(([p, t]) => `<div class="tw"><div class="tot">${SV(IC.clock, 13)} ${fmtMin(t[0])} one way</div>${card(p, stSel, false, R)}</div>`).join(""))}` : "";
    if (near.length) h += `<div class="grp">Around ${esc(city)}</div><p class="note">Straight-line distance from ${esc(city)} station; walking time not checked.</p>${row(withImg(near).slice(0, 10).map(p => card(p, stSel, false, R)).join(""))}${near.filter(p => !p.img).slice(0, 6).map(p => lrow(p, fmtKm(km(startLL(stSel), p.ll)) + " straight line · " + p.v, R)).join("")}`;
    if (!ck.length) h = `<p class="note">We haven't checked travel times from ${esc(city)} to other areas yet, so here's what's around ${esc(city)}.</p>` + (near.length ? h : `<div class="empty">Nothing from our guides around ${esc(city)} yet.</div>`);
    const hk = Object.entries(HUBS).find(([k, H]) => H.st === stSel);
    h += `<div class="btns pad0"><a class="pri" href="#/explore?from=${stSel}&go=1">Everything from ${esc(city)} ${SV(IC.arrow, 15)}</a>${hk ? `<a href="#/dest/${hk[0]}">${esc(hk[1].city)} guide</a>` : ""}<a href="#/map?from=${stSel}">${SV(IC.map, 15)} Map</a></div>`;
    $("#stRes").innerHTML = h;
  };
  $$("#stChips button").forEach(b => b.onclick = () => { stSel = b.dataset.st; if (stSel !== "other") { setTrip({ st: stSel }); toast("Staying in " + cityName(stSel) + " · saved to your trip") } stFill() });
  $$("#minTabs button").forEach(b => b.onclick = () => { mSel = +b.dataset.m; stFill() }); stFill();
  const sc = $("#story"); window.slide = d => sc.scrollBy({ left: d * sc.clientWidth, behavior: "smooth" });
  sc.onscroll = () => { const i = Math.round(sc.scrollLeft / sc.clientWidth); $$("#dots i").forEach((d, j) => d.classList.toggle("on", i === j)) };
}
''' + s[b:]
open(F, "w").write(s); print("ok")

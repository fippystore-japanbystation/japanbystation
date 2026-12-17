# Turns the Hokkaido-only Discover app into a region app (Hokkaido / Osaka / Tokyo). Run once on site/app.js (keeps a .bak).
import re, shutil
F = "/home/claude/proto/site/app.js"
shutil.copy(F, F + ".v11.bak")
s = open(F).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) >= 1, "missing: " + a[:80]
    s = s.replace(a, b) if n == 0 else s.replace(a, b, n)

# 1. region-aware globals
rep('const START = { "st-sapporo"', 'const START_HK = { "st-sapporo"')
rep('const isDay = p => p.t && p.t >= 40 && p.area !== "Sapporo";', 'const isDay = p => p.t && p.t >= 40 && !(RC.cityAreas || []).includes(p.area);')
rep('function timeFrom(p, st) { if (st === "st-sapporo")', 'function timeFrom(p, st) { if (st === RC.hub)')
rep('const COLS = [', 'const COLS_HK = [')
rep('const SUBS = [', 'const SUBS_HK = [')
rep('const AREAS = { "": "All of Hokkaido"', 'const AREAS_HK = { "": "All of Hokkaido"')
rep('const AREA_OF = p => ({ Sapporo:', 'const AREA_OF_HK = p => ({ Sapporo:')
rep('const HUBS = {', 'const HUBS_HK = {')
rep('const STEPS = [', 'const STEPS_HK = [')
# defaults that meant "the region's hub"
rep('function travelFact(p, from) { from = from || trip().st || "st-sapporo";', 'function travelFact(p, from) { from = from || trip().st || RC.hub;')
rep('${esc(p.area)}, Hokkaido</div>', '${esc(p.area)}, ${esc((REGIONS[p.region] || RC).name)}</div>')
rep('const t = timeFrom(p, "st-sapporo"); return `<section class="fs">', 'const t = timeFrom(p, RC.hub); return `<section class="fs">')
rep('const st = T.st && T.st !== "st-sapporo" ? T.st : null;', 'const st = T.st && T.st !== RC.hub ? T.st : null;')
rep('else if (p.t && p.kind !== "station") t.push(["From Sapporo", fmtMin(p.t)]);', 'else if (p.t && p.kind !== "station") t.push(["From " + RC.city, fmtMin(p.t)]);')
rep('${p.t && p.kind !== "station" ? `<div><b>From Sapporo</b>', '${p.t && p.kind !== "station" ? `<div><b>From ${esc(RC.city)}</b>')
rep('const from = o.from || "st-sapporo", av = o.time', 'const from = o.from || RC.hub, av = o.time')
rep('const exSummary = o => ["From " + (o.from ? START[o.from] : "Sapporo")', 'const exSummary = o => ["From " + (o.from ? START[o.from] : RC.city)')
rep('const res = exploreResults(o); const from = o.from || "st-sapporo";', 'const res = exploreResults(o); const from = o.from || RC.hub;')
rep('if (!c.from && !c.near && c.it.has("daytrip") && c.region === "Hokkaido" && trip().st', 'if (!c.from && !c.near && c.it.has("daytrip") && (c.region || RC.name) === RC.name && trip().st')
rep('} else if (!c.region || c.region === "Hokkaido") {', '} else if (!c.region || c.region.toLowerCase() === RGN) {')
rep('const note = from ? (from === "st-sapporo" ? "Checked one-way times from Sapporo."', 'const note = from ? (from === RC.hub ? "Checked one-way times from " + RC.city + "."')
rep('${D.places.length} Hokkaido places, events and stations (other regions: guides only, for now).', '${D.places.length} ${esc(RC.name)} places, events and stations. Switch region at the top of Discover.')
rep('const T = trip(); const st = T.st || "st-sapporo";', 'const T = trip(); const st = T.st || RC.hub;')
rep('function pinLabel(p, from) { if (!from) return p.t ? fmtMin(p.t) + " from Sapporo" : "";', 'function pinLabel(p, from) { if (!from) return p.t ? fmtMin(p.t) + " from " + RC.city : "";')
# search: switch region when the query names another one; region-specific "try" list
rep('const q = decodeURIComponent((location.hash.split("q=")[1] || "").split("&")[0]).trim(); const c = parseQ(q); const qsr = qs();',
    'const q = decodeURIComponent((location.hash.split("q=")[1] || "").split("&")[0]).trim(); let c = parseQ(q); if (c.region && REGIONS[c.region.toLowerCase()] && c.region.toLowerCase() !== RGN) { setRegion(c.region.toLowerCase()); c = parseQ(q) } const qsr = qs();')
s = re.sub(r'if \(!q\) \{ html \+= `<div class="grp">Try</div><div class="intent">\$\{\[[^\]]*\]', 'if (!q) { html += `<div class="grp">Try</div><div class="intent">${RC.tryQ', s, count=1)
rep('placeholder="Try: food near Otaru Station"', 'placeholder="Try: ${esc(RC.tryQ[0])}"')
# more cuisines and food areas for Osaka and Tokyo
rep('["seafood bowl", /seafood bowl|kaisendon|donburi/]];', '["seafood bowl", /seafood bowl|kaisendon|donburi/], ["udon", /udon/], ["okonomiyaki", /okonomiyaki|negiyaki|monja/], ["takoyaki", /takoyaki/], ["kushikatsu", /kushikatsu|kushi-katsu/], ["curry", /\\bcurry/], ["tonkatsu", /tonkatsu|katsu\\b|cutlet/], ["beef", /\\bbeef|wagyu|yakiniku|sukiyaki|gyukatsu|steak/], ["tempura", /tempura|tendon/], ["onigiri", /onigiri|rice ball/], ["eel", /\\beel\\b|unagi/]];')
rep('["Hakodate", /hakodate/, p => p.area === "Hakodate"], ["Otaru", /otaru/, p => p.area === "Otaru"], ["Sapporo", /sapporo/, p => p.area === "Sapporo"]];',
    '["Hakodate", /hakodate/, p => p.area === "Hakodate"], ["Otaru", /otaru/, p => p.area === "Otaru"], ["Sapporo", /sapporo/, p => p.area === "Sapporo"],\n'
    '  ["Namba", /namba|dotonbori|minami|shinsaibashi/, p => p.area === "Namba"], ["Umeda", /umeda|osaka station|kita-shinchi/, p => p.area === "Umeda"], ["Shin-Osaka", /shin-?osaka/, p => p.area === "Shin-Osaka"], ["Shinsekai and Tennoji", /shinsekai|tennoji/, p => p.area === "Tennoji"], ["Tenma", /tenma|temma|tenjinbashi/, p => p.area === "Tenma"],\n'
    '  ["Shibuya", /shibuya/, p => p.area === "Shibuya"], ["Shinjuku", /shinjuku/, p => p.area === "Shinjuku"], ["Tokyo Station", /tokyo station|marunouchi|yaesu/, p => p.area === "Tokyo Station"], ["Ueno", /ueno|ameyoko/, p => p.area === "Ueno"], ["Asakusa", /asakusa/, p => p.area === "Asakusa"]];')
rep('const AREA_WORDS = { sapporo: "Sapporo",', 'const AREA_WORDS = { namba: "Namba", dotonbori: "Namba", umeda: "Umeda", tennoji: "Tennoji", shinsekai: "Tennoji", tenma: "Tenma", minoh: "Minoh", shibuya: "Shibuya", shinjuku: "Shinjuku", asakusa: "Asakusa", ueno: "Ueno", harajuku: "Harajuku", kamakura: "Kamakura", hakone: "Hakone", nikko: "Nikko", sapporo: "Sapporo",')
rep('const ORIGIN = { sapporo: "st-sapporo",', 'const ORIGIN = { namba: "st-namba", umeda: "st-osaka", "shin-osaka": "st-shinosaka", tennoji: "st-tennoji", shibuya: "st-shibuya", shinjuku: "st-shinjuku", ueno: "st-ueno", asakusa: "st-asakusa", ikebukuro: "st-ikebukuro", sapporo: "st-sapporo",')

# 2. home page: generic for every region
a = s.index("function home() {"); b = s.index("function recentBlock()")
s = s[:a] + r'''function regionTabs() { return `<nav class="rtabs" aria-label="Region">${Object.entries(REGIONS).map(([k, r]) => `<a class="${k === RGN ? "on" : ""}" href="#/r/${k}" onclick="ev('discover_region',{region:'${k}'})">${esc(r.name)}${r.beta ? "" : ""}</a>`).join("")}</nav>` }
const gimg = s => (D.guides[s] || {}).img || "";
const pimg = (pid, g) => (PL[pid] && PL[pid].img) || gimg(g);
function home() {
  const T = trip();
  const stories = RC.stories.map(s => ({ ...s, s: typeof s.s === "function" ? s.s() : s.s, img: pimg(s.p, s.g) })).filter(s => s.img);
  let feelIds = RC.feel.slice(); if (T.with === "family") feelIds = ["kids", ...feelIds.filter(x => x !== "kids")];
  const feel = feelIds.map(COL).filter(c => c && colPlaces(c).length >= 3);
  const cnt = c => Object.values(D.guides).filter(g => g.city === c).length;
  const R = T.d1 ? whenRange("trip") : null;
  const reels = COLS.filter(c => c.reel);
  const beyond = (RC.beyond || []).map(COL).filter(Boolean); const bps = withImg(beyond.flatMap(c => colPlaces(c))).filter((p, i, a) => a.indexOf(p) === i);
  V().innerHTML = `${regionTabs()}${tripBar()}
  <section class="story" id="story">${stories.map((s, i) => `<a class="slide" href="#/c/${s.c}"><img src="${esc(s.img)}" alt="" ${i ? 'loading="lazy"' : ""}><div class="cap"><span class="kick">${esc(s.kick)}</span><h1>${esc(s.t)}</h1><p>${esc(s.s)}</p><span class="more">Explore the collection ${SV(IC.arrow, 16)}</span></div></a>`).join("")}
   <button class="sarrow l" aria-label="Previous" onclick="slide(-1)">‹</button><button class="sarrow r" aria-label="Next" onclick="slide(1)">›</button></section>
  <div class="dots" id="dots">${stories.map((_, i) => `<i class="${i ? "" : "on"}"></i>`).join("")}</div>
  <div class="quick"><a href="#/inspire">${SV(IC.spark)} <span>Inspire me<small>Swipe through places</small></span></a><a href="#/explore">${SV(IC.pin)} <span>Explore nearby<small>What fits your time</small></span></a><a href="#/map">${SV(IC.map)} <span>Open map<small>Every place we've checked</small></span></a></div>
  <section class="sec station-sec"><div class="stbox"><div class="sthead"><h2>Where are you staying?</h2><p class="sub">${esc(RC.stSub)}</p></div>
   <div class="chips" id="stChips">${Object.entries(START).map(([k, n]) => `<button data-st="${k}">${SV(IC.pin, 14)} ${n}</button>`).join("")}</div>
   <div class="tabs" id="minTabs">${[30, 60, 120].map(m => `<button data-m="${m}">${m} min</button>`).join("")}</div><div id="stRes"></div></div></section>
  <section class="sec"><div class="sh2"><h2>What do you feel like?</h2></div>${row(feel.map(c => tile(c)).join(""), "tiles")}
   <div class="intent">${RC.intents.map(([h, t]) => `<a href="${h}">${esc(t)}</a>`).join("")}</div></section>
  <section class="sec"><div class="sh2"><h2>${R ? "On your dates" : "This season"}</h2></div><div class="tabs" id="seasonTabs">${R ? `<button data-s="trip">Your dates</button>` : ""}<button data-s="now">On now</button><button data-s="soon">Coming soon</button><button data-s="ahead">Plan ahead</button></div><div id="seasonRow"></div></section>
  ${reels.length ? `<section class="sec"><div class="sh2"><h2>Seen on Instagram</h2><p class="sub">The places from our most-watched Reels.</p></div>${row(reels.map(c => tile(c)).join(""), "tiles")}</section>` : ""}
  ${bps.length ? `<section class="sec"><div class="sh2"><h2>${esc(RC.beyondT || "Beyond the usual")}</h2><p class="sub">${esc(RC.beyondS || "Been to Japan before? Go further.")}</p></div>${row(bps.map(p => card(p)).join(""))}</section>` : ""}
  <section class="sec"><div class="sh2"><h2>Explore by destination</h2></div>${row(Object.entries(REGIONS).map(([k, r]) => `<a class="tile dcard" href="#/dest/${k}"><img src="${esc(gimg(r.heroG))}" alt=""><span>${esc(r.name)}<small>${cnt(r.name)} guides · ${ALLP.filter(p => p.region === k).length} places</small></span></a>`).join("") + ["Kyoto", "Fukuoka", "Hiroshima"].map(c => `<a class="tile dcard soft" href="#/dest/${c.toLowerCase()}"><span>${c}<small>${cnt(c)} guides</small></span></a>`).join(""), "tiles")}<p class="note"><a href="#/dest" class="lnk">All destinations ${SV(IC.arrow, 14)}</a></p></section>
  <section class="sec"><a class="plancta" href="#/plan?d=${RGN}"><div><span class="kick">Plan</span><b>Let's plan your ${esc(RC.name)} trip</b><span>${esc(RC.planSub)}</span></div><em>Start ${SV(IC.arrow, 16)}</em></a></section>
  ${recentBlock()}`;
  const fill = st => { let ps; if (st === "trip") ps = D.places.filter(p => p.ot && p.ot.ev && avail(p, R) === "on"); else ps = D.places.filter(p => { const e = evInfo(p); return e && e.st === st }); ps.sort((a, b) => evInfo(a).a - evInfo(b).a); $("#seasonRow").innerHTML = ps.length ? row(ps.map(p => card(p, null, false, st === "trip" ? R : null)).join("")) : `<div class="empty">No events from our guides ${st === "trip" ? "on your dates" : "here"} yet.</div>`; $$("#seasonTabs button").forEach(b => b.classList.toggle("on", b.dataset.s === st)) };
  $$("#seasonTabs button").forEach(b => b.onclick = () => fill(b.dataset.s)); fill(R ? "trip" : "now");
  let stSel = (T.st && START[T.st]) ? T.st : RC.hub, mSel = 60;
  const stFill = () => {
    $$("#stChips button").forEach(b => b.classList.toggle("on", b.dataset.st === stSel)); $$("#minTabs button").forEach(b => b.classList.toggle("on", +b.dataset.m === mSel));
    const R = tripR(); const ok = p => !R || avail(p, R) !== "off";
    const ck = D.places.filter(p => p.ll && p.kind !== "station" && p.kind !== "stay" && ok(p)).map(p => [p, timeFrom(p, stSel)]).filter(x => x[1] && x[1][0] <= mSel && x[1][0] >= 0).sort((a, b) => (a[1][0] + prefScore(a[0]) / 3) - (b[1][0] + prefScore(b[0]) / 3));
    const wk = RC.walkKm || 2.5;
    const near = D.places.filter(p => p.ll && !timeFrom(p, stSel) && p.kind !== "station" && p.kind !== "stay" && km(startLL(stSel), p.ll) <= wk && ok(p)).sort((a, b) => km(startLL(stSel), a.ll) - km(startLL(stSel), b.ll));
    const city = cityName(stSel);
    let h = ck.length ? `<p class="note">One-way times from ${esc(city)}, as checked in our guides.</p>${row(ck.map(([p, t]) => `<div class="tw"><div class="tot">${SV(IC.clock, 13)} ${fmtMin(t[0])} one way</div>${card(p, stSel, false, R)}</div>`).join(""))}` : "";
    if (near.length) h += `<div class="grp">Around ${esc(city)}</div><p class="note">Straight-line distance from ${esc(city)} station; walking time not checked. Restaurants are pinned at their station.</p>${row(withImg(near).slice(0, 10).map(p => card(p, stSel, false, R)).join(""))}${near.filter(p => !p.img).slice(0, 6).map(p => lrow(p, fmtKm(km(startLL(stSel), p.ll)) + " · " + p.v, R)).join("")}`;
    if (!ck.length) h = `<p class="note">We haven't checked travel times from ${esc(city)} to other areas yet, so here's what's around ${esc(city)}.</p>` + (near.length ? h : `<div class="empty">Nothing from our guides around ${esc(city)} yet.</div>`);
    const hk = Object.entries(HUBS).find(([k, H]) => H.st === stSel);
    h += `<div class="btns pad0"><a class="pri" href="#/explore?from=${stSel}&go=1">Everything from ${esc(city)} ${SV(IC.arrow, 15)}</a>${hk ? `<a href="#/dest/${hk[0]}">${esc(hk[1].city)} guide</a>` : ""}<a href="#/map?from=${stSel}">${SV(IC.map, 15)} Map</a></div>`;
    $("#stRes").innerHTML = h;
  };
  $$("#stChips button").forEach(b => b.onclick = () => { stSel = b.dataset.st; setTrip({ st: stSel, dest: RGN }); toast("Staying in " + cityName(stSel) + " · saved to your trip"); stFill() });
  $$("#minTabs button").forEach(b => b.onclick = () => { mSel = +b.dataset.m; stFill() }); stFill();
  const sc = $("#story"); window.slide = d => sc.scrollBy({ left: d * sc.clientWidth, behavior: "smooth" });
  sc.onscroll = () => { const i = Math.round(sc.scrollLeft / sc.clientWidth); $$("#dots i").forEach((d, j) => d.classList.toggle("on", i === j)) };
}
''' + s[b:]

# 3. trip page: pick the region
rep('<h3>Where are you going?</h3><div class="chips wrap">${ch("dest", "hokkaido", "Hokkaido")}<span class="chip-off">Tokyo, Osaka, Kyoto: places coming next</span></div>',
    '<h3>Where are you going?</h3><div class="chips wrap">${Object.entries(REGIONS).map(([k, r]) => `<button class="${RGN === k ? "on" : ""}" onclick="setRegion(\'${k}\');setTrip({dest:\'${k}\',st:\'\'});route()">${esc(r.name)}</button>`).join("")}<span class="chip-off">Kyoto and more: guides only for now</span></div>')
rep('<p class="note narrow">Now: ${esc(tripSummary(T) || "Hokkaido")}</p>', '<p class="note narrow">Now: ${esc(tripSummary(T) || RC.name)}</p>')

# 4. city hubs: work without Hokkaido routes
rep('["back", key !== "sapporo" ? "How do I get back to Sapporo?" : "How do I get to the airport?", routeAnswer(H.back)],', 'H.back ? ["back", key !== "sapporo" ? "How do I get back to Sapporo?" : "How do I get to the airport?", routeAnswer(H.back)] : null,')
rep('["combine", "What can I combine it with?", L(combine, p => fmtMin(timeFrom(p, H.st)[0]) + " from " + H.city + " · " + p.v) + H.also.map(', '["combine", "What can I combine it with?", L(combine, p => fmtMin(timeFrom(p, H.st)[0]) + " from " + H.city + " · " + p.v) + (H.also || []).map(')
rep('  ];\n  const hp = PL[H.hero];', '  ].filter(Boolean);\n  const hp = PL[H.hero];')
rep('<span class="kick">Destination · Hokkaido</span><h1>${H.city}</h1>', '<span class="kick">Destination · ${esc(RC.name)}</span><h1>${H.city}</h1>')
rep('const H = HUBS[key]; const q = qs();', 'const H = HUBS[key]; const q = qs(); const inCityR = H.r || 4;')
rep('const inCity = p => p.ll && (p.area === H.city || km(p.ll, st) <= 4);', 'const inCity = p => p.ll && (p.area === H.city || km(p.ll, st) <= inCityR);')

# 5. destinations: region hubs for Osaka and Tokyo
rep('function hub(slug) {\n  if (HUBS[slug]) return cityHub(slug);\n  if (slug !== "hokkaido") return cityLite(slug);',
    'function hub(slug) {\n  for (const [k, r] of Object.entries(REGIONS)) if (r.HUBS[slug] && k !== RGN) setRegion(k);\n  if (HUBS[slug]) return cityHub(slug);\n  if (REGIONS[slug] && slug !== RGN) setRegion(slug);\n  if (REGIONS[slug] && slug !== "hokkaido") return regionHub(slug);\n  if (slug !== "hokkaido") return cityLite(slug);')
rep('function cityLite(slug) {', r'''function regionHub(slug) {
  const r = REGIONS[slug]; const gsAll = Object.entries(D.guides).filter(([, g]) => g.city === r.name);
  const by = k => gsAll.filter(([s, g]) => g.k === k).map(([s]) => s);
  const day = withImg(D.places.filter(p => p.tags.includes("daytrip") || isDay(p)));
  const S = [["first", "First time"], ["areas", "Areas"], ["season", "This season"], ["day", "Day trips"], ["kids", "Kids"], ["eat", "Food"], ["stay", "Stay"], ["move", "Getting around"]];
  V().innerHTML = `${regionTabs()}<div class="hub"><img src="${esc(gimg(r.heroG))}" alt=""><div class="hubin"><span class="kick">Destination · Beta</span><h1>${esc(r.name)}</h1><div class="hs">${gsAll.length} guides · ${D.places.length} places on the map</div></div></div>
  <div class="chips">${S.map(([a, n]) => `<button onclick="document.getElementById('${a}').scrollIntoView({behavior:'smooth'})">${n}</button>`).join("")}<a href="#/map">${SV(IC.map, 14)} Map</a></div>
  <section class="sec" id="first"><div class="sh2"><h2>First time in ${esc(r.name)}</h2><p class="sub">Start with these.</p></div><div class="glist">${r.first.filter(s => D.guides[s]).map(s => glink(s)).join("")}</div></section>
  <section class="sec" id="areas"><div class="sh2"><h2>Just arrived?</h2><p class="sub">Breakfast nearby, what's walkable, what's closed today.</p></div>${row(Object.entries(HUBS).map(([k, H]) => `<a class="tile dcard" href="#/dest/${k}"><img src="${esc(pimg(H.hero, H.heroG))}" alt=""><span>${H.city}<small>${D.places.filter(p => p.area === H.city).length} places</small></span></a>`).join(""), "tiles")}</section>
  <section class="sec" id="season"><div class="sh2"><h2>${esc(r.name)} this season</h2></div>${row(D.places.filter(p => { const e = evInfo(p); return e && (e.st === "now" || e.st === "soon") }).map(p => card(p)).join("")) || '<div class="empty">Nothing on right now in our guides.</div>'}</section>
  <section class="sec" id="day"><div class="sh2"><h2>Day trips from ${esc(r.city)}</h2></div>${row(day.map(p => card(p)).join(""))}</section>
  <section class="sec" id="kids"><div class="sh2"><h2>With kids</h2></div>${row(colPlaces(COL("kids")).map(p => card(p)).join(""))}</section>
  <section class="sec" id="eat"><div class="sh2"><h2>Eat like a local</h2><p class="sub">${colPlaces(COL("eat")).length} places from our food guides. Try the food finder in Search.</p></div><div class="list">${withImg(colPlaces(COL("eat"))).slice(0, 12).map(p => card(p)).join("")}</div><a class="lnk sm" href="#/c/eat">All ${colPlaces(COL("eat")).length} ${SV(IC.arrow, 13)}</a></section>
  <section class="sec" id="stay"><div class="sh2"><h2>Where to stay</h2></div><div class="glist">${by("stay").map(s => glink(s)).join("")}</div></section>
  <section class="sec" id="move"><div class="sh2"><h2>Getting around</h2></div><div class="glist">${by("transport").slice(0, 8).map(s => glink(s)).join("")}</div></section>
  <section class="sec"><div class="sh2"><h2>All ${esc(r.name)} guides</h2></div><details class="all"><summary>Show all ${gsAll.length}</summary><div class="glist">${gsAll.map(([s]) => glink(s)).join("")}</div></details></section>`;
}
function cityLite(slug) {''')
rep('''V().innerHTML = `<div class="pad narrow"><h1>Destinations</h1></div>${row(`<a class="tile dcard" href="#/dest/hokkaido"><img src="${esc(PL["otaru-canal"].img)}" alt=""><span>Hokkaido<small>${cnt("Hokkaido")} guides · ${D.places.length} places</small></span></a>`, "tiles")}''',
    '''V().innerHTML = `<div class="pad narrow"><h1>Destinations</h1></div>${row(Object.entries(REGIONS).map(([k, r]) => `<a class="tile dcard" href="#/dest/${k}"><img src="${esc(gimg(r.heroG))}" alt=""><span>${esc(r.name)}<small>${cnt(r.name)} guides · ${ALLP.filter(p => p.region === k).length} places</small></span></a>`).join(""), "tiles")}''')
rep('const others = ["Tokyo", "Osaka", "Kyoto", "Fukuoka",', 'const others = ["Kyoto", "Fukuoka",')

# 6. plan: any region
rep('''${[["hokkaido", "Hokkaido", "otaru-canal"], ["tokyo", "Tokyo"], ["osaka", "Osaka"], ["kyoto", "Kyoto"]].map(([k, n, im]) => `<a href="#/plan?d=${k}">${im ? `<img src="${esc(PL[im].img)}" alt="">` : ""}<span>${n}${im ? "<small>Step-by-step plan</small>" : "<small>Guides by topic</small>"}</span></a>`).join("")}''',
    '''${Object.entries(REGIONS).map(([k, r]) => `<a href="#/plan?d=${k}"><img src="${esc(gimg(r.heroG))}" alt=""><span>${esc(r.name)}<small>Step-by-step plan</small></span></a>`).join("")}<a href="#/dest/kyoto"><span>Kyoto<small>Guides by topic</small></span></a>''')
rep('''  if (d !== "hokkaido") { location.replace("#/dest/" + d); return }
  if (T.dest !== "hokkaido") setTrip({ dest: "hokkaido" });''', '''  if (!REGIONS[d]) { location.replace("#/dest/" + d); return }
  if (d !== RGN) setRegion(d); if (T.dest !== d) setTrip({ dest: d });''')
rep('<span class="kick red">Hokkaido</span><h1>Plan your Hokkaido trip</h1>', '<span class="kick red">${esc(RC.name)}</span><h1>Plan your ${esc(RC.name)} trip</h1>')
rep('${col ? `<a class="lnk sm" href="#/c/${col}">', '${col && COL(col) ? `<a class="lnk sm" href="#/c/${col}">')

# 7. router: /r/<region>, places switch region, start region
rep('''  if (p[0] === "" || h === "#/") return home();''', '''  if (p[0] === "r") { setRegion(p[1]); setTrip({ dest: RGN, st: "" }); location.replace("#/"); return }
  if (p[0] === "place" && PL[p[1]] && PL[p[1]].region !== RGN) setRegion(PL[p[1]].region);
  if (p[0] === "" || h === "#/") return home();''')
rep('''fetch("data.json?v=11").then(r => r.json()).then(d => { D = d; D.places.forEach(p => PL[p.id] = p); D.fromt = D.fromt || {}; window.addEventListener("hashchange", route); route() });''',
    '''fetch("data.json?v=12").then(r => r.json()).then(d => { D = d; ALLP = D.places; ALLP.forEach(p => { p.region = p.region || "hokkaido"; PL[p.id] = p }); D.fromt = D.fromt || {};
  const u = new URLSearchParams(location.search).get("r"); setRegion((u && REGIONS[u]) ? u : (REGIONS[trip().dest] ? trip().dest : store.get("rgn", "hokkaido")));
  window.addEventListener("hashchange", route); route() });''')
rep('if (!REP) REP = await fetch("report.json?v=11")', 'if (!REP) REP = await fetch("report.json?v=12")')
open(F, "w").write(s)
print("patched", len(s))

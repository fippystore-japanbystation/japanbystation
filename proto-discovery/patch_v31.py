# v3.1 (17 Dec 18:18, Ling + ChatGPT review): evergreen hero slide per region, restaurants out of discovery,
# no fake restaurant pins/distances, station food-guide pins, "opens Mon" fix.
import shutil
F = "/home/claude/proto/site/app.js"; shutil.copy(F, F + ".v30.bak"); s = open(F).read()
def rep(a, b):
    global s
    assert a in s, "missing: " + a[:90]; s = s.replace(a, b, 1)

# --- region data: restaurants kept apart; station food-guide pins kept apart
rep('if (D) D.places = ALLP.filter(p => p.region === r);',
    'if (D) { const rp = ALLP.filter(p => p.region === r); D.places = rp.filter(p => !p.rest && p.kind !== "foodgroup"); D.rest = rp.filter(p => p.rest); D.fg = rp.filter(p => p.kind === "foodgroup") }')
# Google Maps search for places we can't pin exactly
rep('const isDay = p =>', 'const gmq = p => "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent([p.n.replace(/\\s*\\(.*?\\)\\s*/g, " ").trim(), p.food && p.food.ja, p.food ? p.food.nbh : p.area, (REGIONS[p.region] || RC).name].filter(Boolean).join(" "));\nconst isDay = p =>')
rep(''': `<a href="#/map?p=${p.id}">On the map</a>`}</div></div></article>`;''',
    ''': p.ll ? `<a href="#/map?p=${p.id}">On the map</a>` : `<a href="${gmq(p)}" target="_blank" rel="noopener">Find on Google Maps</a>`}</div></div></article>`;''')
rep('''<a href="#/map?p=${id}">${SV(IC.map, 15)} Map</a>` : ""}</div>''',
    '''<a href="#/map?p=${id}">${SV(IC.map, 15)} Map</a>` : `<a href="${gmq(p)}" target="_blank" rel="noopener">Find on Google Maps</a>`}${p.kind === "foodgroup" ? `<a class="pri2" href="${LIVE + p.g}">View food guide</a>` : ""}</div>''')
# food finder still searches every restaurant
rep('const all = D.places.filter(p => p.ty === "food" && p.kind !== "stay" && p.kind !== "event");', 'const all = D.places.concat(D.rest || []).filter(p => p.ty === "food" && p.kind !== "stay" && p.kind !== "event");')
# city hubs: breakfast / eat come from restaurants at that station, described by the guide's walking line, never a computed distance
rep('const dist = p => km(p.ll, st);', 'const dist = p => p.ll ? km(p.ll, st) : 0; const FD = (D.rest || []).filter(p => p.stref === H.st || (p.ll && km(p.ll, st) <= 1.5)); const wtxt = p => p.ll ? fmtKm(km(p.ll, st)) : (p.food && p.food.where ? p.food.where : "Near " + H.city + " Station");')
rep('const bfastAll = ps.filter(p => p.ty === "food" &&', 'const bfastAll = ps.concat(FD).filter(p => p.ty === "food" &&')
rep('L(bfast, p => fmtKm(dist(p)) + " · opens " + hrs(p).split("–")[0])', 'L(bfast, p => wtxt(p) + ((hrs(p).match(/\\b\\d{1,2}:\\d{2}/) || [])[0] ? " · opens " + hrs(p).match(/\\b\\d{1,2}:\\d{2}/)[0] : ""))')
rep('const eat = ps.filter(p => p.ty === "food" && open(p)).sort((a, b) => dist(a) - dist(b));', 'const eat = ps.concat(FD).filter(p => p.ty === "food" && open(p)).sort((a, b) => dist(a) - dist(b));')
# map: station food-guide pins by default; restaurants with exact pins only in the Food layer
rep('const q = qs(); const T = trip(); let ctx = D.places.filter(p => p.ll && p.kind !== "station" && !(p.av && p.av.kind === "event" && evInfo(p) && evInfo(p).st === "past")),',
    'const q = qs(); const T = trip(); let ctx = D.places.concat(D.fg || [], q.get("ty") === "food" ? (D.rest || []).filter(p => p.ll) : []).filter(p => p.ll && p.kind !== "station" && !(p.av && p.av.kind === "event" && evInfo(p) && evInfo(p).st === "past")),')

# --- hero carousel: slide 1 = evergreen destination, then the region's own slides (seasonal ones only while live)
rep('const stories = RC.stories.map(s => ({ ...s, s: typeof s.s === "function" ? s.s() : s.s, img: (s.g && gimg(s.g)) || pimg(s.p) })).filter(s => s.img);',
    '''const mo = new Date().getMonth() + 1;
  const live = s => { if (s.months && !s.months.includes(mo)) return false; const c = COL(s.c); if (!c) return false; const ps = colPlaces(c); if (s.events) return ps.filter(p => { const e = evInfo(p); return e && (e.st === "now" || e.st === "soon") }).length >= 3; return ps.length >= 3 };
  const stories = RC.stories.filter(live).map(s => ({ ...s, href: "#/c/" + s.c, s: typeof s.s === "function" ? s.s() : s.s, img: (s.g && gimg(s.g)) || pimg(s.p) })).filter(s => s.img);
  const H0 = RC.hero; stories.unshift({ href: "#/dest/" + RGN, kick: "Discover Japan · " + RC.name, t: H0.t, s: H0.s, more: H0.cta, img: H0.img, imgM: H0.imgM, credit: H0.credit, pos: H0.pos, hero: 1 });''')
rep('''<section class="story" id="story">${stories.map((s, i) => `<a class="slide" href="#/c/${s.c}"><img src="${esc(s.img)}" alt="" ${i ? 'loading="lazy"' : ""}><div class="cap"><span class="kick">${esc(s.kick)}</span><h1>${esc(s.t)}</h1><p>${esc(s.s)}</p><span class="more">Explore the collection ${SV(IC.arrow, 16)}</span></div></a>`).join("")}''',
    '''<section class="story" id="story">${stories.map((s, i) => `<a class="slide${s.hero ? " hero0" : ""}" href="${s.href}">${s.imgM ? `<picture><source media="(max-width:700px)" srcset="${esc(s.imgM)}"><img src="${esc(s.img)}" alt="" style="object-position:${s.pos || "50% 50%"}"></picture>` : `<img src="${esc(s.img)}" alt="" ${i ? 'loading="lazy"' : ""}>`}<div class="cap"><span class="kick">${esc(s.kick)}</span><h1>${esc(s.t)}</h1><p>${esc(s.s)}</p><span class="more">${esc(s.more || "Explore the collection")} ${SV(IC.arrow, 16)}</span></div>${s.credit ? `<small class="hcred">${esc(s.credit)}</small>` : ""}</a>`).join("")}''')
# region hub: food experiences, not restaurant lists
rep('''<section class="sec" id="eat"><div class="sh2"><h2>Eat like a local</h2><p class="sub">${colPlaces(COL("eat")).length} places from our food guides. Try the food finder in Search.</p></div><div class="list">${withImg(colPlaces(COL("eat"))).slice(0, 12).map(p => card(p)).join("")}</div><a class="lnk sm" href="#/c/eat">All ${colPlaces(COL("eat")).length} ${SV(IC.arrow, 13)}</a></section>''',
    '''<section class="sec" id="eat"><div class="sh2"><h2>Food experiences</h2><p class="sub">Markets, food streets and dishes worth the trip. Restaurant picks live in our station food guides.</p></div>${row(colPlaces(COL("eat")).map(p => card(p)).join(""))}<div class="glist">${(D.fg || []).map(f => glink(f.g)).join("")}</div></section>''')
rep('const S = [["first", "First time"], ["areas", "Areas"], ["season", "This season"], ["day", "Day trips"], ["kids", "Kids"], ["eat", "Food"],', 'const S = [["first", "First time"], ["areas", "Areas"], ["season", "This season"], ["day", "Day trips"], ["kids", "Kids"], ["eat", "Food experiences"],')
open(F, "w").write(s); print("ok")

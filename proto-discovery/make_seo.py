# Static, crawlable pages for the Hokkaido Beta (Ling 17 Dec 07:40: "直接干脆早做", let Google capture it).
# Hash pages (#/place/x) can't be indexed, so every page here is real HTML at a real URL, built from the same data.json.
# Quality gate: city pages, quick plans and the New Year page are always indexable; a place page is indexable only when it
# carries enough real content (SCORE_MIN characters of intro/highlights/Our Take/opening facts). Thinner places get a page
# with noindex,follow until they are enriched, so we don't add thin pages to Google.
import json, os, re, html, datetime, math
SRC = "/home/claude/proto/site/data.json"; OUT = "/home/claude/jbs-studio/site/discover/hokkaido"
SITE = "https://japanbystation.com"; BASE = "/discover/hokkaido"; SCORE_MIN = 500
D = json.load(open(SRC)); P = {p["id"]: p for p in D["places"]}; G = D["guides"]
TODAY = datetime.date.today().isoformat()
E = lambda s: html.escape(str(s or ""), quote=True)
TYN = {"sight": "Sight", "views": "Views", "food": "Food", "family": "With kids", "nature": "Nature", "onsen": "Onsen", "event": "Event", "snow": "Snow", "shopping": "Shopping", "station": "Station", "stay": "Stay", "experience": "Experience"}
CITIES = {"otaru": ("Otaru", "Otaru", "41 minutes from Sapporo by train: the canal, the market, glass and sushi."),
          "sapporo": ("Sapporo", "Sapporo", "Hokkaido's capital and the base for most day trips: Odori, Susukino, ramen, seafood and snow."),
          "hakodate": ("Hakodate", "Hakodate", "3½ hours from Sapporo on the Hokuto: the morning market, Goryokaku and the bay.")}
WIN = ("2026-12-28", "2027-01-05")

def km(a, b):
    R = 6371; la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))
def score(p):
    a = p.get("av") or {}; ot = p.get("ot") or {}
    return len(p.get("intro") or "") + sum(len(x) for x in p.get("hl") or []) + sum(len(str(ot.get(k, ""))) for k in ("worth", "best", "long", "combo", "watch")) + len(a.get("holnote") or "") + len(a.get("hours") or "") + len(a.get("note") or "")
def page_ok(p): return p["ty"] != "station" and p.get("kind") != "stay"
def indexable(p): return page_ok(p) and bool(p.get("ll")) and score(p) >= SCORE_MIN
def purl(p): return f"{BASE}/{p['id']}/"
def gurl(slug): return f"/{slug}"
def fd(s): d = datetime.date.fromisoformat(s); return f"{d.day} {d.strftime('%b')}"
def fr(a, b): return fd(a) if a == b else f"{fd(a)} – {fd(b)}"

def ny(p):
    """New Year status in plain words, same rules as the app (a missing closure never means 'open')."""
    a = p.get("av") or {}
    if not a or a.get("na"): return ("na", "Opening hours don't apply")
    if a.get("kind") == "event": return ("ev", "Event: see its dates")
    cl = [c for c in a.get("closed", []) if c[0] <= WIN[1] and (c[1] or "9999") >= WIN[0]]
    txt = "; ".join(("Likely closed " if len(c) > 2 and c[2] == "likely" else "Closed ") + fr(max(c[0], WIN[0]), min(c[1] or WIN[1], WIN[1])) for c in cl)
    if a.get("hol"): return ("ok", (txt + "; open the other days" if txt else "Open every day of the period") + " (schedule checked)")
    if a.get("status") == "unverified": return ("unv", "Opening not verified")
    return ("chk", (txt + "; " if txt else "") + "no New Year schedule found: check before visiting")

CSS = """*{box-sizing:border-box}body{margin:0;font:400 16.5px/1.6 Inter,system-ui,-apple-system,sans-serif;color:#1d1b18;background:#FAF7F2;-webkit-font-smoothing:antialiased}
a{color:#B4321F}.top{position:sticky;top:0;background:#FAF7F2ee;backdrop-filter:blur(8px);border-bottom:1px solid #EEE6DA;z-index:5}.topin{max-width:1060px;margin:0 auto;padding:10px 18px;display:flex;gap:10px;align-items:center}
.brand{display:flex;gap:8px;align-items:center;text-decoration:none;color:#1d1b18;font-weight:800}.logo{background:#C8102E;color:#fff;border-radius:9px;font-size:12px;padding:7px 6px}.brand em{color:#C8102E;font-style:normal}
.beta{font:700 11px/1 Inter,sans-serif;text-transform:uppercase;letter-spacing:.04em;color:#9A4A00;background:#FFE9D6;border-radius:99px;padding:5px 8px}.sp{flex:1}.cta{background:#1d1b18;color:#fff!important;text-decoration:none;border-radius:99px;padding:9px 14px;font-weight:700;font-size:14px;white-space:nowrap}
main{max-width:1060px;margin:0 auto;padding:18px 18px 60px}.crumb{font-size:13px;color:#6b6257}.crumb a{color:#6b6257}h1{font-size:34px;line-height:1.15;margin:8px 0 10px;letter-spacing:-.01em}h2{font-size:22px;margin:30px 0 10px}h3{font-size:17px;margin:0 0 4px}
.lead{font-size:18.5px;color:#3a352f;max-width:760px}.hero{width:100%;max-height:420px;object-fit:cover;border-radius:20px;display:block;margin:12px 0}.cred{font-size:12px;color:#8a8075;margin-top:-6px}
.grid{display:grid;grid-template-columns:1.6fr 1fr;gap:28px}@media(max-width:820px){.grid{grid-template-columns:1fr}h1{font-size:28px}}
.box{background:#fff;border:1px solid #EAE2D6;border-radius:16px;padding:16px 18px;margin:14px 0}.box h2{margin:0 0 8px;font-size:15px;text-transform:uppercase;letter-spacing:.06em;color:#B4321F}
.kv{display:grid;grid-template-columns:130px 1fr;gap:6px 12px;font-size:15px}.kv dt{color:#6b6257;font-weight:600}.kv dd{margin:0}
ul.hl{padding-left:20px}ul.hl li{margin:4px 0}.card{display:block;background:#fff;border:1px solid #EAE2D6;border-radius:14px;padding:12px 14px;margin:8px 0;color:#1d1b18;text-decoration:none}.card small{display:block;color:#6b6257;font-size:13.5px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}.tag{display:inline-block;font-size:12px;font-weight:700;border-radius:99px;padding:2px 8px;margin-left:6px;vertical-align:2px}
.ok{background:#E6F4EA;color:#1E6B3A}.chk{background:#FFE9D6;color:#9A4A00}.cl{background:#FBE4E4;color:#9B1C1C}.unv,.na,.ev{background:#EEF1F4;color:#4a5560}
table{border-collapse:collapse;width:100%;font-size:14.5px;background:#fff;border-radius:12px;overflow:hidden}th,td{text-align:left;padding:8px 10px;border-bottom:1px solid #EEE6DA;vertical-align:top}th{background:#F3EDE4;font-size:13px}
ol.steps{padding:0;list-style:none}ol.steps li{display:grid;grid-template-columns:90px 1fr;gap:10px;padding:10px 0;border-bottom:1px solid #EEE6DA}ol.steps .t{font-weight:800;color:#6b6257}
.note{font-size:13.5px;color:#6b6257}.btns{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}.btn{border:1.5px solid #1d1b18;border-radius:99px;padding:8px 14px;text-decoration:none;color:#1d1b18;font-weight:700;font-size:14px}.btn.pri{background:#C8102E;border-color:#C8102E;color:#fff}
@media(max-width:600px){.brand{font-size:15px;white-space:nowrap}.brand .logo{display:none}.cta{padding:8px 11px;font-size:13px}table,tbody,tr,td{display:block;width:100%}th{display:none}tr{border-bottom:1px solid #EEE6DA;padding:8px 2px}td{border:none;padding:2px 10px}.tag{margin-left:0}}
footer{max-width:1060px;margin:0 auto;padding:20px 18px 40px;font-size:13px;color:#6b6257}"""

def shell(title, desc, path, body, index=True, ld=None, img=None):
    meta = '<meta name="robots" content="index, follow, max-image-preview:large">' if index else '<meta name="robots" content="noindex, follow">'
    ldj = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    og = f'<meta property="og:image" content="{E(img)}">' if img else ""
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">{meta}<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{SITE}{path}">{og}
<link rel="icon" href="/icons/favicon-96.png?v=2"><style>{CSS}</style>{ldj}</head><body>
<header class="top"><div class="topin"><a class="brand" href="{BASE}/"><span class="logo">JbS</span><span>Japan <em>by Station</em></span></a><span class="beta">Beta</span><span class="sp"></span><a class="cta" href="/discover/#/dest/hokkaido" onclick="try{{gtag('event','discover_open_app',{{from:location.pathname}})}}catch(e){{}}">Open the map</a></div></header>
<main>{body}</main><footer>Facts come from our checked guides and the official pages named on each page, with the check date. Opening hours change: confirm before you go. <a href="/">All Japan by Station guides</a> · <a href="{BASE}/">Hokkaido</a> · <a href="{BASE}/new-year-2026-27/">New Year opening 2026–27</a></footer></body></html>"""

def crumb(*items): return '<div class="crumb">' + " › ".join(f'<a href="{u}">{E(n)}</a>' if u else E(n) for n, u in items) + "</div>"
def bc_ld(items): return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items) if u]}
def cityof(p): return {"Otaru": "otaru", "Sapporo": "sapporo", "Hakodate": "hakodate"}.get(p["area"])
def link(p): return f'<a href="{purl(p)}">{E(p["n"])}</a>' if page_ok(p) else E(p["n"])

written, urls = 0, []
def write(path, htmltxt, index):
    global written
    fp = os.path.join(OUT, path.replace(BASE + "/", "", 1), "index.html"); os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(htmltxt); written += 1
    if index: urls.append(SITE + path)

# ---------------- place pages ----------------
for p in D["places"]:
    if not page_ok(p): continue
    a = p.get("av") or {}; ot = p.get("ot") or {}; F = p.get("food") or {}
    idx = indexable(p); c = cityof(p); path = purl(p)
    kv = []
    if F: kv += [("Food", E(F.get("cuisine")) + (f' <span class="note">{E(F.get("ja"))}</span>' if F.get("ja") else "")), ("Good for", ", ".join({"b": "breakfast", "l": "lunch", "d": "dinner", "n": "late night"}[m] for m in F.get("meals", ""))), ("Where", E(F.get("where")))]
    if a.get("hours"): kv.append(("Hours", E(a["hours"])))
    if F.get("lo"): kv.append(("Last order", E(F["lo"])))
    if a.get("price"): kv.append(("Price", E(a["price"])))
    if F.get("pay"): kv.append(("Payment", E(F["pay"])))
    wk = ["Mondays", "Tuesdays", "Wednesdays", "Thursdays", "Fridays", "Saturdays", "Sundays"]
    if a.get("weekly"): kv.append(("Closed weekly", ", ".join(wk[(w[0] + 6) % 7] + (f" ({fd(w[1])} – {fd(w[2])})" if w[1] else "") for w in a["weekly"])))
    if a.get("closed"): kv.append(("Closed", "; ".join((fr(x[0], x[1]) if x[1] else "from " + fd(x[0])) + (" (likely, last season's dates)" if len(x) > 2 and x[2] == "likely" else "") for x in a["closed"])))
    for s in a.get("special") or []: kv.append(("Changed hours", f"{fr(s[0], s[1])}: {E(s[2])}"))
    st, nyt = ny(p); kv.append(("New Year 2026–27", f'<span class="tag {"cl" if "Closed" in nyt and st != "ok" else st}">{E(nyt)}</span>' + (f'<br><span class="note">{E(a["holnote"])}</span>' if a.get("holnote") else "")))
    if a.get("rnote"): kv.append(("Booking", E(a["rnote"])))
    if p.get("tt"): kv.append(("From Sapporo", E(p["tt"])))
    srcs = []
    if a.get("src_url"): srcs.append(f'<a href="{E(a["src_url"])}" rel="noopener" target="_blank">official page</a>')
    chk = a.get("checked") or (F.get("chk") if F else "")
    take = "".join(f"<dt>{n}</dt><dd>{E(ot[k])}</dd>" for k, n in (("worth", "Worth it?"), ("best", "Best time"), ("long", "How long"), ("combo", "Combine with"), ("watch", "Watch out for")) if ot.get(k))
    gl = []
    for m in p.get("mentions") or []:
        g = G.get(m[0])
        if g and m[0] not in [x[0] for x in gl]: gl.append((m[0], g))
    near = sorted([q for q in D["places"] if q is not p and q.get("ll") and p.get("ll") and page_ok(q) and km(p["ll"], q["ll"]) <= 2.5], key=lambda q: km(p["ll"], q["ll"]))[:6]
    title = f'{p["n"]}: hours, New Year opening and tips' if not F else f'{p["n"]}: hours, prices and what to order'
    if len(title) > 68: title = f'{p["n"]}: hours and tips'
    desc = (p.get("why") or p.get("hook") or "")[:150]
    hero = f'<img class="hero" src="{E(p["img"])}" alt="{E(p["n"])}" loading="eager">' + (f'<div class="cred">{E(p.get("credit"))}</div>' if p.get("credit") else "") if p.get("img") else ""
    body = (crumb(("Hokkaido", BASE + "/"), (CITIES[c][0], f"{BASE}/{c}/") if c else (p["area"], None), (p["n"], None))
        + f'<h1>{E(p["n"])}</h1><p class="lead">{E(p.get("intro") or p.get("why"))}</p>{hero}'
        + f'<div class="btns"><a class="btn pri" href="/discover/#/place/{p["id"]}">See it on the map with your dates</a>'
        + (f'<a class="btn" href="https://www.google.com/maps/dir/?api=1&destination={p["ll"][0]},{p["ll"][1]}&travelmode=transit" target="_blank" rel="noopener">Directions</a>' if p.get("ll") else "") + "</div>"
        + '<div class="grid"><div>'
        + (f'<h2>Highlights</h2><ul class="hl">{"".join(f"<li>{E(h)}</li>" for h in p.get("hl") or [])}</ul>' if p.get("hl") else "")
        + (f'<div class="box"><h2>Our take</h2><dl class="kv">{take}</dl><p class="note">Our editorial view, built on facts from our guide{(" · checked " + E(ot.get("checked"))) if ot.get("checked") else ""}.</p></div>' if take else "")
        + f'<div class="box"><h2>Opening and dates</h2><dl class="kv">{"".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in kv)}</dl><p class="note">{"Opening info checked" if a.get("status") == "verified" else "Partly checked" if a.get("status") == "partial" else "Opening info not fully verified yet"}{(" · " + E(chk)) if chk else ""}{(" · " + " · ".join(srcs)) if srcs else ""}</p></div>'
        + '</div><div>'
        + (f'<h2>Read it in our guides</h2>' + "".join(f'<a class="card" href="{gurl(s)}"><b>{E(g["t"])}</b><small>{E(g.get("c", "")[:120])}</small></a>' for s, g in gl[:5]) if gl else "")
        + (f'<h2>Nearby</h2>' + "".join(f'<a class="card" href="{purl(q)}"><b>{E(q["n"])}</b><small>{TYN.get(q["ty"], "")} · {km(p["ll"], q["ll"]):.1f} km (straight line)</small></a>' for q in near) if near else "")
        + "</div></div>")
    ld = [bc_ld([("Hokkaido", BASE + "/")] + ([(CITIES[c][0], f"{BASE}/{c}/")] if c else []) + [(p["n"], path)])]
    ent = {"@context": "https://schema.org", "@type": "Restaurant" if p["ty"] == "food" and F else "TouristAttraction", "name": p["n"], "description": p.get("why") or "", "url": SITE + path}
    if p.get("ll"): ent["geo"] = {"@type": "GeoCoordinates", "latitude": p["ll"][0], "longitude": p["ll"][1]}
    if p.get("img"): ent["image"] = p["img"]
    if F and F.get("cuisine"): ent["servesCuisine"] = F["cuisine"]
    if a.get("price") and F: ent["priceRange"] = a["price"][:40]
    ent["address"] = {"@type": "PostalAddress", "addressLocality": p["area"], "addressRegion": "Hokkaido", "addressCountry": "JP"}
    ld.append(ent)
    write(path, shell(title + " · Japan by Station", desc, path, body, idx, ld, p.get("img")), idx)

# ---------------- quick plans (from the app's QPLANS) ----------------
src = open("/home/claude/proto/site/app.js").read()
QP = {}
for m in re.finditer(r'"(otaru-[a-z0-9]+)": \{ city: "(\w+)", t: "([^"]+)", sub: "([^"]+)", g: \[([^\]]*)\], timed: "([^"]+)",\s*s: \[(.*?)\] \}', src, re.S):
    steps = re.findall(r'\["([^"]*)", "([^"]*)", "([^"]*)", "([^"]*)"(?:, "([^"]*)")?\]', m.group(7))
    QP[m.group(1)] = dict(city=m.group(2), t=m.group(3), sub=m.group(4), g=re.findall(r'"([^"]+)"|OTG', m.group(5)), gr=m.group(5), timed=m.group(6), s=steps)
OTG = "otaru-from-sapporo-half-day-or-overnight"
for k, q in QP.items():
    gs = [x for x in re.findall(r'"([^"]+)"', q["gr"])] + ([OTG] if "OTG" in q["gr"] else [])
    path = f"{BASE}/plans/{k}/"; c = q["city"]
    rows = ""
    for t, pid, dur, how, alt in q["s"]:
        p = P.get(pid)
        if not p: continue
        st, nyt = ny(p)
        rows += f'<li><span class="t">{E(t)}</span><div><h3>{link(p)}{(" · " + E(dur)) if dur else ""}</h3><div>{E(how)}</div>' + (f'<div class="note">{E((p.get("av") or {}).get("hours"))}</div>' if (p.get("av") or {}).get("hours") else "") + (f'<div class="note">New Year: {E(nyt)}</div>' if st not in ("na", "ev") else "") + "</div></li>"
    body = (crumb(("Hokkaido", BASE + "/"), (CITIES[c][0], f"{BASE}/{c}/"), (q["t"], None)) + f'<h1>{E(q["t"])}</h1><p class="lead">{E(q["sub"])}.</p>'
        + f'<div class="btns"><a class="btn pri" href="/discover/#/route/{k}">Check this plan for your date</a></div><ol class="steps">{rows}</ol><p class="note">{E(q["timed"])} Walking and transport times only where our guides give them.</p>'
        + "<h2>From our guides</h2>" + "".join(f'<a class="card" href="{gurl(s)}"><b>{E(G[s]["t"])}</b><small>{E(G[s].get("c", "")[:130])}</small></a>' for s in gs if s in G))
    ld = [bc_ld([("Hokkaido", BASE + "/"), (CITIES[c][0], f"{BASE}/{c}/"), (q["t"], path)]),
          {"@context": "https://schema.org", "@type": "ItemList", "name": q["t"], "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": P[s[1]]["n"], "url": SITE + purl(P[s[1]])} for i, s in enumerate(q["s"]) if s[1] in P and page_ok(P[s[1]])]}]
    write(path, shell(f'{q["t"]}: a plan with times · Japan by Station', f'{q["sub"]}. Stop by stop with times, opening hours and what to check over New Year.', path, body, True, ld), True)

# ---------------- city pages ----------------
def city_list(ps): return '<div class="cards">' + "".join(f'<a class="card" href="{purl(p)}"><b>{E(p["n"])}</b><small>{E((p.get("why") or "")[:110])}</small></a>' if page_ok(p) else f'<div class="card"><b>{E(p["n"])}</b><small>{E((p.get("why") or "")[:110])}</small></div>' for p in ps) + "</div>"
for c, (name, area, lead) in CITIES.items():
    ps = [p for p in D["places"] if p["area"] == area]
    groups = [("Things to do", [p for p in ps if p["ty"] not in ("food", "station", "stay") and p.get("kind") != "stay" and p.get("kind") != "event"]),
              ("Events this winter", [p for p in ps if p.get("kind") == "event"]), ("Where to eat", [p for p in ps if p["ty"] == "food"]),
              ("Getting there and around", [p for p in ps if p["ty"] == "station"]), ("Where to stay", [p for p in ps if p.get("kind") == "stay"])]
    plans = [(k, q) for k, q in QP.items() if q["city"] == c]
    path = f"{BASE}/{c}/"
    gaps = (D.get("gaps") or {}).get(c)
    body = (crumb(("Hokkaido", BASE + "/"), (name, None)) + f'<h1>{name}: what to do, eat and check before you go</h1><p class="lead">{E(lead)} {len(ps)} places from our checked guides, with opening info and what\'s open over New Year.</p>'
        + f'<div class="btns"><a class="btn pri" href="/discover/#/dest/{c}">Open {name} with your dates</a><a class="btn" href="/discover/#/map?from=st-{c}">{name} on the map</a></div>'
        + (("<h2>Quick plans</h2>" + "".join(f'<a class="card" href="{BASE}/plans/{k}/"><b>{E(q["t"])}</b><small>{E(q["sub"])} · {len(q["s"])} stops</small></a>' for k, q in plans)) if plans else "")
        + "".join(f"<h2>{g} ({len(L)})</h2>" + city_list(L) for g, L in groups if L)
        + (("<h2>Not in our guides yet</h2><ul class='hl'>" + "".join(f"<li><b>{E(a)}</b>: {E(b)}</li>" for a, b in gaps) + "</ul>") if gaps else "")
        + f'<p class="note">See also: <a href="{BASE}/new-year-2026-27/">what\'s open in Hokkaido over New Year 2026–27</a>.</p>')
    ld = [bc_ld([("Hokkaido", BASE + "/"), (name, path)]), {"@context": "https://schema.org", "@type": "ItemList", "name": f"Places in {name}", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p["n"], "url": SITE + purl(p)} for i, p in enumerate([p for p in ps if page_ok(p)])]}]
    write(path, shell(f"{name} travel guide: things to do, food and New Year opening · Japan by Station", f"{lead} {len(ps)} places with hours, prices and New Year 2026–27 opening.", path, body, True, ld, next((p["img"] for p in ps if p.get("img")), None)), True)

# ---------------- New Year page ----------------
path = f"{BASE}/new-year-2026-27/"
fac = [p for p in D["places"] if page_ok(p) and (p.get("av") or {}) and not p["av"].get("na") and p["av"].get("kind") != "event"]
order = {"ok": 0, "chk": 1, "unv": 2}
def nyrow(p): st, t = ny(p); return f'<tr><td>{link(p)}</td><td>{E(TYN.get(p["ty"], ""))}</td><td><span class="tag {"cl" if t.startswith("Closed") or t.startswith("Likely") else st}">{E(t)}</span></td><td class="note">{E((p.get("av") or {}).get("holnote") or "")}</td></tr>'
secs = ""
for area in ["Sapporo", "Otaru", "Hakodate"] + sorted({p["area"] for p in fac} - {"Sapporo", "Otaru", "Hakodate"}):
    L = sorted([p for p in fac if p["area"] == area], key=lambda p: (order.get(ny(p)[0], 3), p["n"]))
    if L: secs += f"<h2>{E(area)} ({len(L)})</h2><table><tr><th>Place</th><th>Type</th><th>28 Dec – 5 Jan</th><th>What we found</th></tr>{''.join(nyrow(p) for p in L)}</table>"
conf = [p for p in fac if ny(p)[0] == "ok"]
body = (crumb(("Hokkaido", BASE + "/"), ("New Year 2026–27", None)) + "<h1>What's open in Hokkaido over New Year 2026–27</h1>"
    + f'<p class="lead">28 December 2026 to 5 January 2027, for {len(fac)} places in Sapporo, Otaru, Hakodate and beyond. We only call a place open when we\'ve read a schedule that covers these dates: {len(conf)} so far. Everything else says what we know and asks you to check.</p>'
    + '<div class="btns"><a class="btn pri" href="/discover/#/search?q=restaurants%20open%20on%20New%20Year\'s%20Day">Food open on New Year\'s Day</a><a class="btn" href="/discover/#/dest/hokkaido">Check your own dates on the map</a></div>'
    + '<p class="note">Key: <span class="tag ok">schedule checked</span> <span class="tag cl">closed</span> <span class="tag chk">check before visiting</span> <span class="tag unv">not verified</span>. Checked 17 Dec 2026; we update this page as places publish their New Year hours.</p>' + secs)
ld = [bc_ld([("Hokkaido", BASE + "/"), ("New Year 2026–27", path)])]
write(path, shell("What's open in Hokkaido over New Year 2026–27 (28 Dec – 5 Jan) · Japan by Station", f"Sapporo, Otaru and Hakodate over New Year: {len(conf)} places with checked schedules, closures like BOJ Otaru (29 Dec–5 Jan) and Sapporo TV Tower (1 Jan), and what to check.", path, body, True, ld), True)

# ---------------- region landing ----------------
path = BASE + "/"
top = sorted([p for p in D["places"] if indexable(p)], key=lambda p: -score(p))
body = ('<h1>Hokkaido: places, food and day plans, checked</h1><p class="lead">' + f'{len(D["places"])} places from our {sum(1 for g in G.values() if g.get("city") == "Hokkaido")} Hokkaido guides, with hours, New Year opening and ready-made plans. This is our new map-based guide (Beta): open the map to filter by your dates, save places and plan your days.</p>'
    + '<div class="btns"><a class="btn pri" href="/discover/#/dest/hokkaido">Open the Hokkaido map</a><a class="btn" href="/hokkaido">All Hokkaido guides</a></div>'
    + "<h2>Cities</h2>" + "".join(f'<a class="card" href="{BASE}/{c}/"><b>{n}</b><small>{E(l)}</small></a>' for c, (n, a, l) in CITIES.items())
    + f'<h2>New Year 2026–27</h2><a class="card" href="{BASE}/new-year-2026-27/"><b>What\'s open over New Year</b><small>28 Dec – 5 Jan: checked schedules, closures and what to check</small></a>'
    + "<h2>Quick plans</h2>" + "".join(f'<a class="card" href="{BASE}/plans/{k}/"><b>{E(q["t"])}</b><small>{E(q["sub"])}</small></a>' for k, q in QP.items())
    + "<h2>Most complete places</h2>" + city_list(top[:24]))
write(path, shell("Hokkaido travel guide: places, food, day plans and New Year opening · Japan by Station", f"{len(D['places'])} Hokkaido places with hours and New Year 2026–27 opening, quick plans for Otaru, and city guides for Sapporo, Otaru and Hakodate.", path, body, True, [bc_ld([("Hokkaido", path)])]), True)

open("/home/claude/jbs-studio/site/discover/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
print(f"pages written {written}, indexable {len(urls)} (places indexable {sum(1 for p in D['places'] if indexable(p))}, plans {len(QP)})")

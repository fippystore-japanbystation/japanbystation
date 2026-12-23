#!/usr/bin/env python3
"""Phase 1 check (Ling 23 Dec): open EVERY Discover place page on a LOCAL build and score 10 checks.
Usage: python3 tools/phase1_check.py [build_dir=/tmp/prevd] [--shots id1,id2,...] [--only id1,id2]
Never run against the live site. GA/Clarity and every non-local request are aborted.
a INFO  b ORDER  c BOOKING  d STRIP  e GUIDE button  f PHOTO  g DATES  h VISIT length  i NEARBY/blocks  j page error
Writes tools/phase1_status.json (id -> failed letters + notes)."""
import sys, os, json, re, asyncio, subprocess, time, datetime, collections
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
BUILD = args[0] if args else "/tmp/prevd"
SHOTS = next((a.split("=", 1)[1].split(",") for a in sys.argv if a.startswith("--shots=")), [])
ONLY = next((a.split("=", 1)[1].split(",") for a in sys.argv if a.startswith("--only=")), None)
SITE = "/home/claude/jbs-studio/site"
GOJS = "/root/jbs/main/functions/go/[[path]].js"
PORT = 8799
D = json.load(open(os.path.join(BUILD, "data.json")))
P = D["places"]
GO = set(re.findall(r'^"([^"]+)":', open(GOJS).read(), re.M)) if os.path.exists(GOJS) else set()
# slugs build.py will add to the redirect map at the next deploy (active rows of affiliate/links.csv)
try:
    import csv
    GO |= {r["slug"] for r in csv.DictReader(open("/home/claude/jbs-studio/affiliate/links.csv")) if r.get("status") == "active"}
except Exception as e: print("links.csv not read:", e)
TRACKED = re.compile(r"(tpx\.lu|kqzyfj\.com|anrdoezrs\.net|dpbolvw\.net|jdoqocy\.com|tkqlhce\.com|expedia\.com/affiliates?|prf\.hn|trip\.com/.*[Aa]llianceid|agoda\.com/.*cid=)")
STN = re.compile(r"(Station\b|\bJR\b|\bLine\b|\bExit\b|[Ss]ubway|Metro\b|Hankyu|Hanshin|Keihan|Kintetsu|Nankai|Odakyu|Keio\b|Tobu|Seibu|Tokyu|Shinkansen|Yurikamome|Monorail|streetcar|tram\b|Rapid Airport|[Rr]opeway|[Cc]able car|Hakone-Yumoto)")  # run 4: mountain lines are a way there too (lake-ashi)
ADV = re.compile(r"\b(land on the \d|be there on (?:the )?\d|arrive (?:on|by) the \d{1,2}(?:st|nd|rd|th)\b|go on (?:day 1\b|the \d{1,2}(?:st|nd|rd|th))|aim for the (?:\d{1,2}(?:st|nd|rd|th)|first|last|middle|second|third)|come on the \d{1,2}(?:st|nd|rd|th)|best on \d{1,2} [A-Z])", re.I)
JS = r"""
(id) => { const p = PL[id]; const q = s => [...document.querySelectorAll(s)]; const tx = e => (e ? e.textContent : "").replace(/\s+/g, " ").trim();
  const main = document.querySelector("#view") || document.body;
  const order = ["#pdeep", "#pbook", ".slot3 .sgs", "#fullg", "section.nearby"].map(s => { const e = document.querySelector(s); return e ? Math.round(e.getBoundingClientRect().top + scrollY) : null });
  const hit = bookFor([p.bk, p.g].filter(Boolean)); const ev = evInfo(p);
  return { h1: tx(document.querySelector("h1")), sum: q(".dsum p").map(e => tx(e).length), lead: tx(document.querySelector(".lead")),
    hl: q("ul.hl li").length, take: q(".take .tr b").map(tx),
    blocks: q("details.gblk").map(d => [tx(d.querySelector("summary")), tx(d.querySelector(".dbody")).length, tx(d.querySelector(".dbody")).slice(0, 4000)]),
    kv: q(".kv > div").map(d => [tx(d.querySelector("b")), tx(d.querySelector("span"))]),
    av: q(".avcard .tr").map(d => [tx(d.querySelector("b")), tx(d.querySelector("span"))]), avn: q(".avcard").length, avnote: q(".avcard .avnote").length,
    glance: q(".glance > div").map(d => [tx(d.querySelector("b")), tx(d.querySelector("span"))]),
    books: q("#pbook .bookbox").map(b => ({ th: tx(b.querySelector(".th")), t: tx(b), links: [...b.querySelectorAll("a.bk")].map(a => a.href) })),
    spons: q('.pmain a[rel~="sponsored"]').map(a => a.href), ext: q(".pdeep a[href]").map(a => [a.href, a.rel || ""]),
    strips: q(".pmain a.sgs").map(a => a.href), stripsAll: q("a.sgs").length, fullg: (document.querySelector("#fullg") || {}).href || "",
    nearby: q("section.nearby").length, ncards: q("section.nearby .card h3, section.nearby article h3, section.nearby .ct b").map(tx), ncardsN: q("section.nearby a[href^='#/place/']").map(a => a.getAttribute("href")),
    nbfood: tx(document.querySelector(".nbfood")), nbsub: tx(document.querySelector("section.nearby .sub")),
    hero: !!document.querySelector(".phero2 img"), credit: tx(document.querySelector(".credit")), badge: q(".phero2 .badge").map(tx),
    text: tx(document.querySelector(".pmain")), order, expK: !!hit && !(p.kind === "station" || p.kind === "stay"), expH: !(p.kind === "station" || p.kind === "stay") && (/hakone/i.test(p.area + " " + p.n) || !outOfTown(p)),
    vmin: VMIN(p.v), v: p.v, ev: ev ? { st: ev.st, isEvent: ev.isEvent, txt: ev.txt } : null, scrollW: document.documentElement.scrollWidth, undef: ((tx(document.querySelector("#view") || document.body).match(/.{0,50}(\bundefined\b|\bNaN\b|\[object).{0,30}/) || [""])[0]),
    avnotes: q(".avcard .avnote").map(tx) } }
"""
def guide_file(href):
    m = re.match(r"https://japanbystation\.com/([^?#]*)", href or "")
    if not m: return None, None
    s = m.group(1).strip("/"); a = href.split("#", 1)[1] if "#" in href else ""
    for f in (f"{SITE}/{s}.html", f"{SITE}/{s}/index.html", f"/root/jbs/main/{s}.html", f"/root/jbs/main/{s}/index.html"):
        if os.path.exists(f): return f, a
    return None, a
_gf = {}
def anchor_ok(f, a):
    if not a: return True
    if f not in _gf: _gf[f] = open(f, errors="ignore").read()
    return ('id="%s"' % a) in _gf[f]
def score(p, r, errs):
    F = {}; id = p["id"]
    def fail(k, why): F.setdefault(k, []).append(why)
    bl = {b[0]: b for b in r["blocks"]}; kv = dict(r["kv"]); av = dict(r["av"]); gl = dict(r["glance"])
    # a INFO
    if len([n for n in r["sum"] if n > 60]) < 2: fail("a", "no 2-paragraph explanation")
    if r["hl"] < 2: fail("a", "no key points")
    have = []
    if "Prices and tickets" in bl or av.get("Price") or gl.get("Price") or re.search(r"(¥|yen|\bfree\b)", " ".join(b[2] for b in r["blocks"]) + " ".join(x for x in [r["lead"]]), re.I): have.append("price")
    gtxt = " ".join([kv.get("Getting there", ""), kv.get("From the station", ""), bl.get("How to get there", ["", 0, ""])[2]])
    # 24 Dec run 2: a way there also counts when it names the departure hub ("Fuji Excursion from Shinjuku"), an airport, a named bus stop, or is a hotel pick-up (tours)
    if STN.search(gtxt) or re.search(r"\b[Ff]rom (Shinjuku|Tokyo|Ueno|Shibuya|Ikebukuro|Asakusa|Umeda|Namba|Osaka|Shin-Osaka|Kyoto|Sapporo|Otaru|Hakodate|Asahikawa|Furano|Odori)\b|Airport\b|\b[Bb]us (to|from) [A-Z]|[Hh]otel pick-up", kv.get("Getting there", "")): have.append("get")
    if r["vmin"]: have.append("long")
    # 24 Dec run 4: a dated row under another label ("Lavender: About 1–25 Jul", "Night skiing: 12 Dec – 22 Mar · 16:00–20:00") is opening/dates info too
    MON = r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
    if any(k in av for k in ("Hours", "Dates", "Season", "Closed", "Weekly")) or "When to go" in bl or any(k not in ("Price", "Booking needed", "Good for") and re.search(r"\d" + r".{0,3}" + MON + "|" + MON + r"\w* \d|\d{1,2}:\d\d", v) for k, v in av.items()): have.append("open")
    if "Good to know" in bl or "Watch out for" in r["take"]: have.append("know")
    if len(have) < 3: fail("a", "only %d of 5 info parts (%s)" % (len(have), ",".join(have)))
    # b ORDER
    o = [x for x in r["order"] if x is not None]
    if o != sorted(o): fail("b", "order " + str(r["order"]))
    # c BOOKING
    ths = [b["th"] for b in r["books"]]
    if r["expK"] and not any(not t.startswith("Staying in") for t in ths): fail("c", "Klook box expected, missing")
    if r["expH"] and not any(t.startswith("Staying in") for t in ths): fail("c", "hotel box expected, missing")
    for b in r["books"]:
        if re.search(r"\bofficial\b", b["t"], re.I): fail("c", "says official")
        if b["th"].startswith("Staying in") and not any("/go/expedia/" in l or "expedia" in l for l in b["links"]): fail("c", "hotel box is not Expedia")
        if not b["links"]: fail("c", "box without link")
    for l in set(r["spons"] + [x[0] for x in r["ext"] if re.search(r"klook\.|booking\.com|agoda\.|expedia\.|trip\.com|getyourguide|viator|kkday|rakuten", x[0])]):
        m = re.match(r"https://japanbystation\.com/go/([^?#]+)", l)
        if m:
            if m.group(1).strip("/") not in GO: fail("c", "/go slug not in map: " + m.group(1))
        elif "getyourguide" in l: fail("c", "GetYourGuide link")
        elif not TRACKED.search(l): fail("c", "untracked partner link " + l[:70])
    # d STRIP
    if len(r["strips"]) != 1 or "/shopping-guide/" not in r["strips"][0]: fail("d", "%d strips" % len(r["strips"]))
    # e GUIDE
    if not r["fullg"]: fail("e", "no full-guide button")
    else:
        f, a = guide_file(r["fullg"])
        if not f: fail("e", "guide file missing " + r["fullg"])
        elif not anchor_ok(f, a): fail("e", "anchor #%s not in guide" % a)
    # f PHOTO
    if not p.get("img") or not r["hero"]: fail("f", "no photo")
    elif not (p.get("credit") and r["credit"]): fail("f", "no credit")
    # g DATES
    if ADV.search(r["text"]): fail("g", "arrival advice: " + ADV.search(r["text"]).group(0))
    if r["ev"] and r["ev"]["isEvent"] and r["ev"]["st"] == "past": fail("g", "ended event " + r["ev"]["txt"])
    today = datetime.date.today()
    for e in (p.get("av") or {}).get("events") or []:
        try:
            if datetime.date.fromisoformat(e["d"][1]) < today: fail("g", "ended event row " + e.get("name", ""))
        except Exception: pass
    # h VISIT
    if not r["vmin"]: fail("h", "visit: " + str(r["v"]))
    # i NEARBY / blocks
    if r["nearby"] != 1: fail("i", "%d nearby blocks" % r["nearby"])
    else:
        hs = r["ncardsN"]; u = list(dict.fromkeys(hs))
        if not u: fail("i", "nearby empty")
        if "#/place/" + id in u: fail("i", "nearby lists itself")
        if "Places like this one" in r["nbsub"] and not p.get("ll"): fail("i", "no coordinates: nearby is a same-region fallback")
    if r["avn"] and not r["av"] and all(t.startswith("These are the usual hours") for t in r["avnotes"]): fail("i", "empty Opening card")
    if len(r["blocks"]) != len(bl): fail("i", "duplicate guide block")
    if any(b[1] < 15 for b in r["blocks"]): fail("i", "empty guide block")
    if any(not v for k, v in r["kv"] + r["av"] + r["glance"]): fail("i", "empty row")
    if r["nbfood"] and re.search(r"(: | · )" + re.escape(p["n"]) + r"( ·|$)", r["nbfood"]): fail("i", "Food nearby lists itself")
    if r["undef"]: fail("i", "undefined/NaN on page: " + r["undef"])
    if r["scrollW"] > 392: fail("i", "horizontal scroll %d" % r["scrollW"])
    # j
    if errs: fail("j", "; ".join(errs)[:200])
    return F
async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"], cwd=BUILD, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    out = {}; raw = {}
    try:
        async with async_playwright() as pw:
            br = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
            ctx = await br.new_context(viewport={"width": 390, "height": 844})
            await ctx.route(re.compile(r"(googletagmanager\.com|google-analytics\.com|analytics\.google\.com|doubleclick\.net|clarity\.ms)"), lambda r: r.abort())
            async def gate(route):
                u = route.request.url
                if u.startswith("http://127.0.0.1") or "cdn.jsdelivr.net" in u: await route.continue_()
                elif SHOTS and re.search(r"(pexels|wikimedia|japanbystation\.com/.*\.(jpg|jpeg|png|webp))", u): await route.continue_()
                else: await route.abort()
            await ctx.route(re.compile(r"^https?://(?!127\.0\.0\.1)"), gate)
            pg = await ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)[:150]))
            base = f"http://127.0.0.1:{PORT}/index.html"
            await pg.goto(base + "#/"); await pg.wait_for_function("window.PL||typeof PL!=='undefined'", timeout=20000)
            todo = [p for p in P if not ONLY or p["id"] in ONLY]
            for i, p in enumerate(todo):
                id = p["id"]; errs.clear(); haspl = os.path.exists(os.path.join(BUILD, "pl", id + ".json"))
                await pg.evaluate("id=>{location.hash='#/place/'+id}", id)
                try:
                    await pg.wait_for_function("([id,pl])=>{const e=document.getElementById('pdeep');return e&&e.dataset.id===id&&(!pl||e.children.length>0)}", arg=[id, haspl], timeout=6000)
                except Exception: errs.append("page did not render / deep text did not load")
                await pg.wait_for_timeout(60)
                try: r = await pg.evaluate(JS, id)
                except Exception as e: out[id] = {"fail": "j", "why": {"j": [str(e)[:200]]}}; continue
                F = score(p, r, list(errs)); raw[id] = r
                out[id] = {"fail": "".join(sorted(F)), "why": F} if F else {"fail": ""}
                if id in SHOTS:
                    await pg.wait_for_timeout(1500); await pg.screenshot(path=f"/tmp/p1shots/{id}.png", full_page=True)
            for h in ["#/", "#/saved", "#/c/kids"] + ["#/explore?r=" + x for x in ("tokyo", "osaka", "hokkaido", "kyoto")]:
                errs.clear(); await pg.evaluate("h=>{location.hash=h}", h); await pg.wait_for_timeout(500)
                if errs: print("PAGE ERROR on", h, errs)
            await br.close()
    finally: srv.terminate()
    if not ONLY:
        json.dump(out, open(os.path.join(HERE, "phase1_status.json"), "w"), indent=0, ensure_ascii=False, sort_keys=True)
        json.dump(raw, open("/tmp/phase1_raw.json", "w"), ensure_ascii=False)
    byid = {p["id"]: p for p in P}
    tot = collections.Counter(); ok = collections.Counter(); let = collections.Counter(); grp = collections.Counter(); gok = collections.Counter()
    for id, s in out.items():
        p = byid[id]; rg = p["region"]; tot[rg] += 1; k = "restaurant" if p.get("rest") else p.get("kind"); grp[k] += 1
        if not s["fail"]: ok[rg] += 1; gok[k] += 1
        for c in s["fail"]: let[c] += 1
    print("PASS %d / %d" % (sum(ok.values()), sum(tot.values())), " ".join("%s %d/%d" % (r, ok[r], tot[r]) for r in ("tokyo", "osaka", "hokkaido", "kyoto")))
    print("by kind:", " ".join("%s %d/%d" % (k, gok[k], grp[k]) for k in grp))
    print("failures by letter:", " ".join("%s=%d" % (c, let[c]) for c in "abcdefghij"))
    if ONLY: print(json.dumps(out, indent=1, ensure_ascii=False))
os.makedirs("/tmp/p1shots", exist_ok=True)
asyncio.run(main())

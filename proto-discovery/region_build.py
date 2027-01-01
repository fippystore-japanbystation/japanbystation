# Builds Osaka and Tokyo places for Discover from (1) osaka_v1.py / tokyo_v1.py and (2) the structured restaurant picks in our food guides.
# Coordinates: Nominatim (cached in geo_rg.json). Restaurants are pinned at their station (marked approximate) because the guides give exit + minutes, not coordinates.
import json, re, glob, html, time, os, urllib.request, urllib.parse, hashlib
SITE = "/home/claude/jbs-studio/site/guides"
HERE = "/home/claude/proto"
from avail_def import A
from osaka_v1 import OS
from tokyo_v1 import TK
from kyoto_v1 import KY
from fukuoka_v1 import FK   # 25 Dec: Fukuoka region (hidden until 12+ places)
from okinawa_v1 import OK   # 25 Dec 16:20 run: Okinawa region (hidden until 12+ places)
from nagoya_v1 import NG   # 26 Dec: Nagoya region (hidden until 12+ places)
from ourtake_rg import OT_RG   # 20 Dec: Our Take for Osaka and Tokyo

def meta(s):
    return json.loads(re.search(r'<!--meta\s*(\{.*?\})\s*-->', open(f"{SITE}/{s}.html").read(), re.S).group(1))

GEO_F = f"{HERE}/geo_rg.json"
GEO = json.load(open(GEO_F)) if os.path.exists(GEO_F) else {}
def geocode(q):
    if q in GEO: return GEO[q]
    u = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q, "format": "json", "limit": 1, "countrycodes": "jp"})
    try:
        r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "japanbystation-discover/1.0"}), timeout=25))
        v = [round(float(r[0]["lat"]), 5), round(float(r[0]["lon"]), 5)] if r else None
    except Exception:
        v = None
    GEO[q] = v; json.dump(GEO, open(GEO_F, "w"), ensure_ascii=False); time.sleep(1.3)
    return v

# region boxes to reject wrong geocodes
BOX = {"osaka": (34.2, 35.1, 135.0, 135.8), "tokyo": (34.6, 36.9, 138.5, 140.5), "kyoto": (34.7, 35.8, 135.0, 136.1), "fukuoka": (33.1, 33.8, 130.0, 130.7), "okinawa": (26.0, 26.8, 127.6, 128.4), "nagoya": (34.95, 35.35, 136.7, 137.15)}
XIMG = {"snow-monkeys"}  # use the guide hero (its alt names the place differently)
XBOX = {"akame-48-falls": (34.5, 34.62, 136.03, 136.13), "otsuka-museum-of-art": (34.18, 34.28, 134.55, 134.7), "omi-jingu": (34.98, 35.08, 135.8, 135.9), "awaji-yumebutai": (34.5, 34.62, 134.95, 135.06), "oarai-isosaki-shrine": (36.27, 36.37, 140.54, 140.64), "mikimoto-pearl-island": (34.43, 34.53, 136.78, 136.9), "awaji-ningyoza": (34.2, 34.3, 134.67, 134.77), "kuroshio-market": (34.1, 34.2, 135.13, 135.23), "koka-ninja-house": (34.87, 34.97, 136.12, 136.22), "la-collina": (35.1, 35.2, 136.04, 136.14), "kurashiki-bikan": (34.55, 34.65, 133.72, 133.82), "shirahige-shrine": (35.22, 35.33, 135.96, 136.06), "sawara": (35.85, 35.93, 140.45, 140.55), "kawayu-senninburo": (33.77, 33.86, 135.72, 135.82), "kumano-hongu-taisha": (33.8, 33.88, 135.73, 135.82), "okayama-korakuen": (34.62, 34.71, 133.88, 133.98), "naruto-whirlpools": (34.18, 34.28, 134.55, 134.7), "ise-jingu": (34.4, 34.52, 136.65, 136.78), "toba-aquarium": (34.43, 34.53, 136.78, 136.9), "izushi": (35.4, 35.52, 134.8, 134.95), "tatsuno": (34.8, 34.92, 134.48, 134.6), "yunomine-onsen": (33.78, 33.88, 135.7, 135.82), "himeji-central-park": (34.82, 34.92, 134.7, 134.8), "nachi-falls": (33.6, 33.72, 135.85, 135.95), "awaji-hanasajiki": (34.5, 34.6, 134.9, 135.05), "tateyama-snow-wall": (36.5, 36.65, 137.5, 137.7), "mii-dera": (34.95, 35.1, 135.8, 135.95), "hiyoshi-taisha": (35.0, 35.15, 135.8, 135.95), "adventure-world": (33.6, 33.75, 135.3, 135.45), "iga-ninja-museum": (34.7, 34.85, 136.05, 136.2), "shirahama-sakinoyu": (33.6, 33.75, 135.3, 135.45), "shigaraki": (34.8, 34.95, 136.0, 136.15), "awashima-shrine": (34.2, 34.35, 135.0, 135.15), "akashi-planetarium": (34.6, 34.7, 134.9, 135.1), "lake-biwa-museum": (35.0, 35.15, 135.85, 136.0), "ishiyama-dera": (34.9, 35.05, 135.85, 136.0), "kimiidera": (34.1, 34.25, 135.1, 135.3), "biwako-valley": (35.1, 35.3, 135.8, 136.0), "gangoji": (34.6, 34.8, 135.7, 136.0), "kurokabe-square": (35.3, 35.45, 136.2, 136.35), "takayama-day-trip": (36.0, 36.3, 137.1, 137.4), "nabana-no-sato": (35.0, 35.15, 136.6, 136.8), "inuyama-castle": (35.3, 35.45, 136.85, 137.0), "kerama-islands": (26.1, 26.3, 127.2, 127.4), "zamami-whale-watching": (26.1, 26.3, 127.2, 127.4), "mojiko-retro": (33.9, 34.0, 130.9, 131.0), "nagasaki-day-trip": (32.7, 32.8, 129.8, 129.9), "takeo-onsen": (33.15, 33.25, 129.95, 130.1), "yufuin": (33.2, 33.35, 131.3, 131.42), "beppu-hells": (33.25, 33.35, 131.43, 131.53), "hasedera-nara": (34.4, 34.8, 135.6, 136.1), "muroji": (34.4, 34.8, 135.6, 136.1), "omiwa-shrine": (34.4, 34.8, 135.6, 136.1), "imaicho": (34.4, 34.8, 135.6, 136.1), "kashihara-jingu": (34.4, 34.8, 135.6, 136.1), "yamanobe-no-michi": (34.4, 34.8, 135.6, 136.1), "hozanji": (34.4, 34.8, 135.6, 136.1), "isuien": (34.6, 34.8, 135.7, 136.0), "kofukuji": (34.6, 34.8, 135.7, 136.0), "yoshikien": (34.6, 34.8, 135.7, 136.0), "heijo-palace": (34.6, 34.8, 135.7, 136.0), "yakushiji": (34.6, 34.8, 135.7, 136.0), "toshodaiji": (34.6, 34.8, 135.7, 136.0), "shin-yakushiji": (34.6, 34.8, 135.7, 136.0), "hikone-castle": (35.2, 35.35, 136.15, 136.35), "nara-national-museum": (34.6, 34.8, 135.7, 136.0), "engyoji": (34.85, 34.95, 134.6, 134.72), "kobe-luminarie": (34.65, 34.72, 135.15, 135.22), "kasuga-mantoro": (34.6, 34.75, 135.75, 135.9), "nara-rurie": (34.6, 34.75, 135.75, 135.9), "domyoji-plum": (34.5, 34.62, 135.55, 135.65), "yeti": (35.2, 35.4, 138.7, 138.95), "fujiten": (35.35, 35.55, 138.6, 138.85), "iwappara": (36.8, 37.1, 138.6, 139.0), "snow-monkeys": (36.5, 37.0, 138.2, 138.7), "nara-deer": (34.6, 34.8, 135.7, 136.0),
        "himeji-castle": (34.7, 35.0, 134.5, 134.9), "todaiji-kasuga": (34.6, 34.8, 135.7, 136.0), "gala-yuzawa": (36.8, 37.1, 138.6, 139.0), "ginzan-onsen": (38.3, 38.8, 140.2, 140.7), "kinosaki-onsen": (35.5, 35.75, 134.7, 134.9), "koyasan": (34.15, 34.3, 135.5, 135.7), "wakayama-castle": (34.15, 34.3, 135.1, 135.25), "omihachiman-boat": (35.05, 35.2, 136.0, 136.2), "atami": (35.0, 35.2, 139.0, 139.15), "akashi-uonotana": (34.6, 34.7, 134.9, 135.05), "naramachi": (34.6, 34.75, 135.75, 135.9), "asuka": (34.4, 34.55, 135.75, 135.9), "michigan-cruise": (34.95, 35.1, 135.8, 135.95), "wakakusa-yamayaki": (34.6, 34.8, 135.75, 135.95)}  # 23 Dec  # 22 Dec  # 21 Dec  # day trips outside the region box (19 Dec)
def inbox(ll, r, pid=None):
    if not ll: return False
    a, b, c, d = XBOX.get(pid) or BOX[r]; return a <= ll[0] <= b and c <= ll[1] <= d

# ---------- guide sections (for "in our guides" mentions) ----------
def sections(city):
    out = {}
    for f in glob.glob(SITE + "/*.html"):
        raw = open(f).read(); m = re.search(r'<!--meta\s*(\{.*?\})\s*-->', raw, re.S)
        if not m or json.loads(m.group(1)).get("city") != city: continue
        s = f.split("/")[-1][:-5]; body = raw.split("-->", 1)[-1]
        parts = re.split(r'(<h2[^>]*id="[^"]+"[^>]*>.*?</h2>)', body, flags=re.S); cur = ("", "Top"); L = []
        for p in parts:
            mm = re.match(r'<h2[^>]*id="([^"]+)"[^>]*>(.*?)</h2>', p, re.S)
            if mm: cur = (mm.group(1), html.unescape(re.sub('<.*?>', '', mm.group(2))).strip()); continue
            L.append((cur, re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', p)))))
        out[s] = L
    return out
def mentions(secs, names, g):
    ment = []
    for s_, L in secs.items():
        seen = set()
        for (sid, stt), t in L:
            if any(re.search(r'\b' + re.escape(a) + r'\b', t) for a in names if len(a) > 3) and (s_, sid) not in seen:
                seen.add((s_, sid)); ment.append([s_, sid, stt])
    gs = []
    for s_, sid, stt in ment:
        if s_ not in [x[0] for x in gs]: gs.append([s_, sid, stt])
    if g not in [x[0] for x in gs]: gs.insert(0, [g, "", ""])
    else: gs.sort(key=lambda x: x[0] != g)
    return gs, len(ment)

# ---------- photos already in our guides ----------
FIGS = json.load(open(f"{HERE}/rg/figs.json"))
def hero_of(g):
    d = meta(g); h = d.get("hero")
    if not h: return None
    h = str(h); u = f"https://images.pexels.com/photos/{h}/pexels-photo-{h}.jpeg?auto=compress&cs=tinysrgb&w=900" if h.isdigit() else h
    return u
def fig_for(p, city):
    names = [p["n"].split(" (")[0]] + [a for a in p["al"] if len(a) > 4]
    for f in FIGS:
        if f["city"] != city or f["cr"] == "hero" or not f["cr"]: continue
        if p["id"] == "daruma-shinsekai" and "Katsuo-ji" in f["alt"]: continue   # audit 24 Dec: the kushikatsu shop is not the daruma-doll temple
        if any(re.search(r'\b' + re.escape(n) + r'\b', f["alt"], re.I) for n in names): return f["src"], f["cr"]
    return None

# ---------- restaurants from picks ----------
CZ = [("udon", r"udon"), ("soba", r"\bsoba\b(?!.*ramen)|juwari|seiro"), ("ramen", r"ramen|tsukemen|tantanmen|chuka-men|abura soba|mazesoba|paitan"), ("sushi", r"sushi"), ("eel", r"\beel\b|unagi|unaju"),
      ("seafood", r"seafood|sashimi|\bfish\b|tuna|kaisen|oyster|mackerel|shirasu"), ("okonomiyaki", r"okonomiyaki|negiyaki|monja"), ("takoyaki", r"takoyaki"), ("kushikatsu", r"kushikatsu|kushi-katsu"), ("yakitori", r"yakitori"),
      ("curry", r"curry"), ("tonkatsu", r"tonkatsu|pork cutlet|katsudon|miso katsu|\bkatsu\b"), ("beef", r"\bbeef|wagyu|yakiniku|sukiyaki|gyukatsu|tongue|hamburg|steak"), ("tempura", r"tempura|tendon"),
      ("gyoza", r"gyoza|dumpling|pork bun|butaman"), ("onigiri", r"onigiri|rice ball"), ("bento", r"bento|ekiben"), ("coffee", r"coffee|kissa|\bcaf[eé]\b"), ("bakery", r"bakery|bread|pastr|croissant"),
      ("dessert", r"dessert|sweets|cheesecake|pudding|ice cream|dorayaki|anmitsu|parfait"), ("izakaya", r"izakaya|standing bar|\bbar\b|\bsake\b|beer")]
DAYS = ["sun", "mon", "tue", "wed", "thu", "fri", "sat"]
def hfmt(h):
    h = h.replace("-", "–").replace(",", ", ").replace(",  ", ", ")
    h = re.sub(r"\b0(\d):", r"\1:", h)
    return h.replace("00:00–24:00 (24 hours)", "Open 24 hours")
def hours_summary(H):
    vals = {d: H.get(d, "") for d in DAYS}
    openv = [v for v in vals.values() if v and v != "closed"]
    if not openv: return ""
    if len(set(openv)) == 1: return hfmt(openv[0])
    order = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]; groups = []
    for d in order:
        v = vals[d]
        if v == "closed" or not v: continue
        if groups and groups[-1][1] == v and order.index(groups[-1][0][-1]) == order.index(d) - 1: groups[-1][0].append(d)
        else: groups.append([[d], v])
    nm = lambda d: d[:1].upper() + d[1:3]
    return " · ".join((nm(g[0][0]) + ("–" + nm(g[0][-1]) if len(g[0]) > 1 else "")) + " " + hfmt(g[1]) for g in groups)
def closed_txt(H):
    c = [d[:1].upper() + d[1:3] for d in ["mon", "tue", "wed", "thu", "fri", "sat", "sun"] if H.get(d) == "closed"]
    return ("closed " + ", ".join(c)) if c else ""

FOOD_GUIDES = {"osaka": [("food-near-namba-station", "Namba", "st-namba"), ("food-near-osaka-umeda-station", "Umeda", "st-osaka"), ("shin-osaka-station-food-and-lockers", "Shin-Osaka", "st-shinosaka")],
               "tokyo": [("food-near-shibuya-station", "Shibuya", "st-shibuya"), ("food-near-shinjuku-station", "Shinjuku", "st-shinjuku"), ("food-near-tokyo-station", "Tokyo Station", "st-tokyo"), ("food-near-ueno-station", "Ueno", "st-ueno")],
               "kyoto": [("food-near-kyoto-station", "Kyoto Station", "st-kyoto")], "fukuoka": [], "okinawa": [], "nagoya": []}
def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:48]

def picks(region, secs, STLL):
    out = []; seen = set()
    for g, nbh, st in FOOD_GUIDES[region]:
        for k in meta(g).get("picks") or []:
            pid = slug(k["name"].split(",")[0]) + "-" + slug(nbh)
            if pid in seen: continue
            seen.add(pid)
            txt = " ".join([k["name"], k.get("order", ""), k.get("hook", "")]).lower()
            cz = [c for c, rx in CZ if re.search(rx, txt)] or ["japanese"]
            if "udon" in cz and "ramen" in cz and not re.search(r"ramen", txt): cz.remove("ramen")
            meals = "".join({"breakfast": "b", "lunch": "l", "dinner": "d", "late": "n"}[m] for m in k["meal"] if m in ("breakfast", "lunch", "dinner", "late"))
            hrs = hours_summary(k["hours"]); ct = closed_txt(k["hours"]); hrs = hrs + (" · " + ct if hrs and ct else ""); weekly = [[DAYS.index(d), None, None] for d, v in k["hours"].items() if v == "closed" and d in DAYS]
            where = f'{k["exit"]}, about {k["walk_min"]} min' + (" (inside the ticket gates)" if k.get("inside_gates") else "")
            pay = "Cash only" if k.get("cash_only") else ""
            tags = ["food", "nocar"] + (["breakfast"] if "b" in meals else []) + (["late"] if "n" in meals else []) + (["veg"] if k.get("veg") else []) + (["halal"] if k.get("halal") else [])
            img = credit = None
            ph = (k.get("photos") or [])
            if ph:
                p0 = next((x for x in ph if x.get("kind") == "this shop"), ph[0])
                img = p0["src"]; credit = ("Photo: " if p0.get("kind") == "this shop" else "Dish photo, not this shop: ") + p0["credit"] + (", " + p0["licence"] if p0.get("licence") else "")
            name = k["name"]; ja = k.get("name_ja", "")
            av = A(hours=hrs, weekly=weekly, price=k.get("price", ""), status="verified" if hrs else "unverified", checked=k.get("checked", ""), src=g,
                   note="Hours from the shop's listing; check before a special trip.")
            intro = (k.get("hook", "") + ".").replace("..", ".")
            hl = [h for h in ["Order: " + k.get("order", ""), "Price: " + k.get("price", "") if k.get("price") else "", "Hours: " + hrs if hrs else "", pay, where] if h]
            gs, nm = mentions(secs, [name.split(",")[0].split(" (")[0]], g)
            out.append(dict(id=pid, n=name, al=[ja] if ja else [], ty="food", area=nbh, ll=STLL[st], approx=True, approxnote=f"Pin at the station; the shop is about {k['walk_min']} min on foot ({k['exit']})",
                            why=k.get("hook", ""), t=None, tt=None, v="45 min", car=False, tags=tags, st=None, season="All year", img=img, credit=credit, g=g, mentions=gs, nment=nm, ot={}, hook=k.get("hook", ""),
                            ph=2 if img else 0, closed=[], av=av, intro=intro, hl=hl, kind="place", new=True, region=region, stref=st,
                            food=dict(ja=ja, cz=cz, cuisine=cz[0].title(), dishes=k.get("order", ""), meals=meals, nbh=nbh, where=where, lo="", pay=pay, reserve="", fam="", chk=k.get("checked", ""))))
    return out

Q2 = {"kimono-rental-osaka": ("日本橋駅 大阪市中央区", "Pin at Nippombashi Station; the shop is about 3 min away (Exit 5), 7F Shiba Building"), "sushi-class-tokyo": ("浅草駅", "Pin at Asakusa Station; the class is at 2-17-9 Kaminarimon, about 1 min away"), "matcha-class-tokyo": ("浅草駅", "Pin at Asakusa Station; the class is at 2-17-9 Kaminarimon, about 1 min away"), "sushi-class-osaka": ("道頓堀", "Pin at Dotonbori; the class is nearby and its address comes with the booking"), "tea-ceremony-kyoto": ("祇園 東山区常盤町付近", "Pin in Gion; the tea room is at 169 Tokiwacho, Higashiyama-ku"),  # 30 Dec 12:20
      "fukuoka-yatai": ("中洲川端駅", "Pin at Nakasu-Kawabata Station; the riverside stalls are 5–8 min on foot"), "kizu-market": ("大国町駅", "Pin at Daikokucho Station; the market is 3 min from Exit 1"), "daruma-shinsekai": ("通天閣", "Pin at Tsutenkaku; the shop is a few minutes away"),
      "kema-sakura": ("桜ノ宮駅", "Pin at JR Sakuranomiya Station, about 2 min from the park"), "teamlab-planets": ("新豊洲駅", "Pin at Shin-Toyosu Station, 3 min from Exit 1A"),
      "toy-museum": ("四谷三丁目駅", "Pin at Yotsuya-sanchome Station, not the museum door"),
      "sunamachi-ginza": ("北砂二丁目", "Pin in Kitasuna 2-chome, by the bus stop where the street starts")}
NOHERO = {"naritasan", "toyota-commemorative-museum", "toyota-automobile-museum", "atsuta-shrine", "legoland-japan", "scmaglev-railway-park", "nagoya-aquarium"}
NOFIG = {"mirai-tower", "naritasan", "toyota-commemorative-museum", "toyota-automobile-museum", "atsuta-shrine", "legoland-japan", "scmaglev-railway-park", "nagoya-aquarium", "teamlab-forest-fukuoka", "fukuoka-tower", "nanzoin", "itoshima-oyster-huts", "heijo-palace", "midosuji-lights", "umekita-lights", "kaiyukan", "character-street", "marunouchi-lights", "owakudani", "imperial-new-year"}  # 23 Dec: imperial-new-year auto-matched an autumn ginkgo avenue photo
def build():
    places = []; stations = {}
    for region, city, L in [("osaka", "Osaka", OS), ("tokyo", "Tokyo", TK), ("kyoto", "Kyoto", KY), ("fukuoka", "Fukuoka", FK), ("okinawa", "Okinawa", OK), ("nagoya", "Nagoya", NG)]:
        secs = sections(city)
        STLL = {}
        for q in L:
            if q["ty"] == "station":
                ll = geocode(q["q"]); sid = "st-" + q["id"].replace("-station", "").replace("osaka-", "osaka")
                STLL[{"osaka": "st-osaka", "namba": "st-namba", "shinosaka": "st-shinosaka", "tennoji": "st-tennoji"}.get(q["id"].replace("-station", ""), "st-" + q["id"].replace("-station", ""))] = ll
        for k, ll in STLL.items(): stations[k] = dict(n={"st-osaka": "Osaka / Umeda", "st-namba": "Namba", "st-shinosaka": "Shin-Osaka", "st-tennoji": "Tennoji", "st-tokyo": "Tokyo Station", "st-shinjuku": "Shinjuku", "st-shibuya": "Shibuya", "st-ueno": "Ueno", "st-ikebukuro": "Ikebukuro", "st-asakusa": "Asakusa", "st-kyoto": "Kyoto Station", "st-kawaramachi": "Kawaramachi / Gion", "st-karasuma": "Karasuma / Shijo", "st-hakata": "Hakata Station", "st-tenjin": "Tenjin", "st-kenchomae": "Kenchomae (Kokusai-dori)", "st-naha-airport": "Naha Airport", "st-nagoya": "Nagoya Station", "st-sakae": "Sakae"}[k], ll=ll)
        for q in L:
            ll = geocode(q["q"]) if q.get("q") else None
            if ll and not inbox(ll, region, q["id"]): ll = None
            apx = False
            if not ll and q["id"] in Q2:
                ll = geocode(Q2[q["id"]][0]); apx = Q2[q["id"]][1]
                if ll and not inbox(ll, region): ll = None
            gs, nm = mentions(secs, [q["n"].split(" (")[0]] + q["al"], q["g"])
            img = credit = None
            if q["ty"] != "station" and q["id"] not in NOFIG:
                f = fig_for(q, city)
                if f: img, credit = f
            if q.get("img"): img, credit = q["img"]   # 20 Dec: explicit photo from one of our guides (other city tag), credited there
            if not img and q["id"] in XIMG: img = hero_of(q["g"]); credit = "hero:" + q["g"]
            if not img and q["g"] and q["ty"] != "station" and q["id"] not in NOHERO:   # 30 Dec: stand-alone places (g=None) have no guide hero; 26 Dec: guide hero is Nagoya Station, not the place
                d = meta(q["g"]); names = [q["n"].split(" (")[0]] + [a for a in q["al"] if len(a) > 4]
                if d.get("hero") and any(re.search(r'\b' + re.escape(n) + r'\b', d.get("hero_alt", ""), re.I) for n in names):
                    img = hero_of(q["g"]); credit = "hero:" + q["g"]
            p = dict(id=q["id"], n=q["n"], al=q["al"], ty=q["ty"], area=q["area"], ll=ll, approx=bool(apx), approxnote=apx or "", why=q["why"], t=q["t"], tt=q["tt"], v=q["v"], car=q["car"], tags=q["tags"], st=None, season=q["season"],
                     img=img, credit=credit, g=q["g"], mentions=gs, nment=nm, ot=OT_RG.get(q["id"], {}), hook=q["why"], ph=2 if img else 0, closed=[], av=q["av"], intro=q["intro"], hl=q["hl"], kind=q["av"]["kind"], new=True, region=region)
            if q.get("months"): p["months"] = q["months"]
            if q["ty"] == "food" and not q.get("food"):
                p["food"] = dict(ja="", cz=[c for c, rx in CZ if re.search(rx, (q["n"] + " " + q["why"]).lower())] or ["japanese"], cuisine="", dishes=q["why"], meals="ld", nbh=q["area"], where="", lo="", pay="", reserve="", fam="", chk=q["av"].get("checked", ""))
            places.append(p)
        places += picks(region, secs, STLL)
    return places, stations

if __name__ == "__main__":
    ps, st = build()
    import collections
    print(len(ps), collections.Counter(p["region"] for p in ps), sum(1 for p in ps if p["ll"]), "with ll;", sum(1 for p in ps if p["img"]), "with img")
    print([p["id"] for p in ps if not p["ll"]])
    print(st)

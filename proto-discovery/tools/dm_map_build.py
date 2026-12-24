#!/usr/bin/env python3
"""DM keyword -> Discover place map (Phase 1 sprint, step 3). Run after phase1_check.py.
python3 tools/dm_map_build.py [build_dir=/tmp/prevd] [keywords.json=/tmp/keywords.json]
Writes tools/dm_discover_map.json. HAND = keywords looked at by a person/agent (wins over the automatic guess).
status: "place" (send the Discover page when ready is true) · "keep_guide" (no single place fits; keep the guide link).
The main chat switches the DMs; nothing here touches n8n."""
import sys, os, json, re, collections
HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = sys.argv[1] if len(sys.argv) > 1 else "/tmp/prevd"; KWF = sys.argv[2] if len(sys.argv) > 2 else "/tmp/keywords.json"
D = json.load(open(os.path.join(BUILD, "data.json"))); PL = {p["id"]: p for p in D["places"]}
ST = json.load(open(os.path.join(HERE, "phase1_status.json"))); KW = json.load(open(KWF))
ORDER = "OTARU CHITOSE SNOWFUN RAILPASS SOUPCURRY CHIKAHO LOCAL ODORI SAPPOROTIPS FLYHOME HOKKAIDONEW KITACA MARKET ZANGI BEER HOKKAIDODAYS USJ SUICA ASAHIYAMA NAMBA TSUKIJI".split()
# keyword -> (place id or None, why) ; reviewed by reading the guide title/promise against the place page
HAND = {
 "OTARU": (None, "guide is a choice (half day or overnight) over the whole town: canal, Sakaimachi, market, where to sleep; closest place = otaru-canal, which covers only the canal"),
 "CHITOSE": (None, "transport comparison (train, bus or car)"),
 "SNOWFUN": (None, "guide covers several places (Dome Snow Zone, Snowmobile Land, Takino Snow World)"),
 "RAILPASS": (None, "pass comparison, no place"),
 "SOUPCURRY": (None, "list of places to eat"),
 "CHIKAHO": (None, "station-exit guide; the chikaho place page is only the underground walkway"),
 "LOCAL": (None, "where-to-stay guide"),
 "ODORI": (None, "month guide covering several events (White Illumination, Munich Christmas Market), both end 25 Dec"),
 "SAPPOROTIPS": (None, "list of tips"),
 "FLYHOME": (None, "airport guide covering several stops"),
 "HOKKAIDONEW": (None, "news round-up"),
 "KITACA": (None, "IC-card coverage guide"),
 "MARKET": (None, "guide covers several markets"),
 "ZANGI": (None, "list of 30 places to eat"),
 "HOKKAIDODAYS": (None, "itinerary choice"),
 "SUICA": (None, "transport / pass guide"),
 "NAMBA": (None, "area list"),
 "TSUKIJI": ("tsukiji", "main chat 24 Dec 21:35: the Tsukiji Outer Market page carries the guide's own Tsukiji section (right days: closed Sundays, holidays, most Wednesdays; right hours: 9:00-13:00); Discover run 24 Dec 22:20 read the page"),
 "BEER": ("AUTO", ""), "USJ": ("AUTO", ""), "ASAHIYAMA": ("AUTO", ""),
 # run 2 (24 Dec 01:00): hand review of the automatic matches, by reading each guide's title/promise against the place page
 "ONSEN": (None, "guide compares which Hakone booking really gets a private bath; hakone-yuryo is one of the options"),
 "SNOWTOKYO": (None, "guide lists several snow day trips from Tokyo (Karuizawa, Gala, Yeti, Fujiten...)"),
 "KEMA": (None, "guide is a list of 5 cherry-blossom spots"), "OSAKASAKURA": (None, "guide is a list of 5 cherry-blossom spots"),
 "HOKKAIDOTOURS": (None, "guide lists several tours beyond Sapporo"),
 "BIWAKO": (None, "guide is a choice of station for the lake shore; the Michigan cruise is one stop in it"), "HAMAOTSU": (None, "same guide as BIWAKO: a choice of station"), "OTSU": (None, "same guide as BIWAKO: a choice of station"),
 "KUSHIKATSU": (None, "guide is where to eat kushikatsu in Shinsekai; the tsutenkaku page is the tower"), "SHINSEKAI": (None, "guide is where to eat kushikatsu in Shinsekai; the tsutenkaku page is the tower"),
 "TAIYAKI": (None, "guide is a list of sweet shops across Tokyo"), "NINGYOYAKI": (None, "guide is a list of sweet shops across Tokyo"),
 "CHANKO": (None, "guide is a list of old-Edo dishes and restaurants"), "DOZEU": (None, "guide is a list of old-Edo dishes and restaurants"),
 "TENSHIBA": (None, "guide compares three Christmas markets, all over after 25 Dec"),
 "TENNOJI": (None, "station-exit guide"),
 "KAIYUKAN": (None, "guide answers where to eat dinner after Kaiyukan; the kaiyukan page is the aquarium itself"),
 "CHASOBA": (None, "guide is a list of Uji tea dishes and shops"), "WARABI": (None, "guide is a list of Uji tea dishes and shops"),
 "KIYOSUMI": (None, "guide is a choice between the garden, the MOT museum and a free walk"),
 # run 3 (24 Dec 01:50): pages read after they passed
 "KUROMON": ("AUTO", ""), "NIPPOMBASHI": ("AUTO", ""), "MONJA": ("AUTO", ""), "ASAICHI": ("AUTO", ""), "HAKODATEMARKET": ("AUTO", ""), "IKATSURI": ("AUTO", ""),
 "WAKASAGI": (None, "guide compares three ways to go ice fishing (Barato, Shinshinotsu, Lake Shinotsu); wakasagi-barato is only the first"), "ICEFISHING": (None, "guide compares three ways to go ice fishing"), "ICEFISH": (None, "guide compares three ways to go ice fishing"), "FISHING": (None, "guide compares three ways to go ice fishing"), "SMELT": (None, "guide compares three ways to go ice fishing"),
 "TEINE": ("AUTO", ""), "SKI": ("AUTO", ""), "SLED": ("AUTO", ""), "SNOWBOARD": ("AUTO", ""), "SENBEI": ("AUTO", ""),
 "DOTONBORI": ("AUTO", ""), "FUJIDAY": ("AUTO", ""), "KAWAGUCHIKO": ("AUTO", ""), "MTFUJI": ("AUTO", ""), "NISHIKI": ("AUTO", ""), "DASHIMAKI": ("AUTO", ""), "CHARACTER": ("AUTO", ""), "YANAKA": ("AUTO", ""),
 # run 6 (24 Dec 05:00): the remaining automatic matches read by guide title/promise against the place page text (pl/<id>.json); single-place guides confirmed
 "ABASHIRI": ("AUTO", ""), "DRIFTICE": ("AUTO", ""), "RYUHYO": ("AUTO", ""), "AOIIKE": ("AUTO", ""), "BLUEPOND": ("AUTO", ""), "BIEI": ("AUTO", ""), "SNOWTREE": ("AUTO", ""), "AQUARIUM": ("AUTO", ""), "OTARUAQUARIUM": ("AUTO", ""), "ARIMA": ("AUTO", ""), "ASUKA": ("AUTO", ""), "ISHIBUTAI": ("AUTO", ""), "BIERGARTEN": ("AUTO", ""), "SAPPOROBEER": ("AUTO", ""), "CHAWANZAKA": ("AUTO", ""), "GOJOZAKA": ("AUTO", ""), "KIYOMIZU": ("AUTO", ""), "CYCLE": ("AUTO", ""), "ENOSHIMA": ("AUTO", ""), "FLOATING": ("AUTO", ""), "KUCHUTEIEN": ("AUTO", ""), "GALA": ("AUTO", ""), "GION": ("AUTO", ""), "HANAMIKOJI": ("AUTO", ""), "GOLDENPAVILION": ("AUTO", ""), "KINKAKU": ("AUTO", ""), "KINKAKUJI": ("AUTO", ""), "HACHIMANBORI": ("AUTO", ""), "OMIHACHIMAN": ("AUTO", ""), "HANAZONO": ("AUTO", ""), "PARKHYATT": ("AUTO", ""), "NISEKOHOTEL": ("AUTO", ""), "HIMEJI": ("AUTO", ""), "HIRAKATA": ("AUTO", ""), "HIRAPA": ("AUTO", ""), "HONKAWAGOE": ("AUTO", ""), "KOEDO": ("AUTO", ""), "HYOBAKU": ("AUTO", ""), "SOUNKYO": ("AUTO", ""), "HYOTO": ("AUTO", ""), "SHIKOTSU": ("AUTO", ""), "ICEVILLAGE": ("AUTO", ""), "TOMAMU": ("AUTO", ""), "INARI": ("AUTO", ""), "ISUIEN": ("AUTO", ""), "KASUGA": ("AUTO", ""), "TODAIJI": ("AUTO", ""), "ITOKAWA": ("AUTO", ""), "KAWAZU": ("AUTO", ""), "JIGOKUDANI": ("AUTO", ""), "SNOWMONKEY": ("AUTO", ""), "KAMAKURA": ("AUTO", ""), "KINOSAKI": ("AUTO", ""), "KISHIWADA": ("AUTO", ""), "KNIFE": ("AUTO", ""), "KOIBITO": ("AUTO", ""), "KOMYOJI": ("AUTO", ""), "NAGAOKAKYO": ("AUTO", ""), "KOYASAN": ("AUTO", ""), "SHUKUBO": ("AUTO", ""), "KUSATSU": ("AUTO", ""), "MEIJI": ("AUTO", ""), "HARAJUKU": ("AUTO", ""), "TAKESHITA": ("AUTO", ""), "MINOH": ("AUTO", ""), "MOIWA": ("AUTO", ""), "MOIWAYAMA": ("AUTO", ""), "NADA": ("AUTO", ""), "NARAMACHI": ("AUTO", ""), "NIJO": ("AUTO", ""), "NOODLES": ("AUTO", ""), "PENGUIN": ("AUTO", ""), "PENGUINS": ("AUTO", ""), "PLANES": ("AUTO", ""), "ROKKO": ("AUTO", ""), "SCRAMBLE": ("AUTO", ""), "SENSOJI": ("AUTO", ""), "SETTSUKYO": ("AUTO", ""), "TAKATSUKI": ("AUTO", ""), "SHIBUYASKY": ("AUTO", ""), "SNOWFESTIVAL": ("AUTO", ""), "YUKIMATSURI": ("AUTO", ""), "SNOWLIGHT": ("AUTO", ""), "YUKIAKARI": ("AUTO", ""), "TAKAO": ("AUTO", ""), "TAKARAZUKA": ("AUTO", ""), "UNIVERSAL": ("AUTO", ""), "UONOTANA": ("AUTO", ""), "AMANOHASHIDATE": ("AUTO", ""), "HASHIDATE": ("AUTO", ""), "FUKAGAWA": ("AUTO", ""), "WAKAYAMAJO": ("AUTO", ""), "KUROSHIO": ("AUTO", ""), "HIRAFU": ("AUTO", ""), "NISEKO": ("AUTO", ""), "DARUMA": ("AUTO", ""), "NOBORIBETSU": ("AUTO", ""), "HELLVALLEY": ("AUTO", ""), "CHUZENJI": ("AUTO", ""), "KEGON": ("AUTO", ""), "OSAKAJO": ("AUTO", ""), "ATAMI": ("AUTO", ""),
 "KAPPA": (None, "transport guide (the Kappa Liner bus to Jozankei); the jozankei page is the onsen town"),
 "SAGANO": (None, "transport guide (Kyoto Station to Arashiyama); arashiyama-bamboo is only the grove"),
 "KITANO": (None, "one-day plan over two areas (Kitano and the waterfront); kobe-kitano is only the first"),
 "TENMA": (None, "area guide: where locals eat around Tenma; tenjinbashisuji is the arcade"),
 "ICEBREAKER": (None, "guide is a list of winter tours beyond Sapporo; the garinko page passes and explains the icebreaker well, use it instead only if the Reel was about the icebreaker alone"),
}
KEEP_T = re.compile(r"\b(where to stay|which exit|which one|which pass|\d+ (?:things|places|ways|days|stops|spots)|itinerary|how to get|airport to|to .* from the airport|ic card|rail pass|area pass|what changed|things i wish|first trip|by budget|what to pack|what to wear|esim|luggage|\bvs\b)", re.I)
def norm(s): return re.sub(r"[^a-z0-9 ]", " ", re.sub(r"\(.*?\)", "", s.lower())).strip()
def thing(p): return not p.get("rest") and p.get("kind") not in ("station", "foodgroup")
out = {}; byg = collections.defaultdict(list)
for p in D["places"]:
    if thing(p) and p.get("g"): byg[p["g"]].append(p)
plg = {}
for p in D["places"]:
    f = os.path.join(BUILD, "pl", p["id"] + ".json")
    if os.path.exists(f):
        r = json.load(open(f)); plg[p["id"]] = {(r.get(k) or {}).get("g") for k in ("about", "how")} - {None}
for kw, v in KW.items():
    if not isinstance(v, dict) or not v.get("url"): continue
    slug = v["url"].rstrip("/").split("/")[-1]; title = v.get("title", ""); nt = " " + norm(title) + " "
    g = D["guides"].get(slug, {}); e = {"guide": slug, "title": title}
    hand = HAND.get(kw)
    if hand and hand[0] is None: e.update(status="keep_guide", ready=False, why=hand[1], reviewed=True); out[kw] = e; continue
    if hand and hand[0] not in (None, "AUTO") and hand[0] in PL:   # explicit place chosen by hand (24 Dec evening review)
        pick = PL[hand[0]]; fails = ST.get(pick["id"], {}).get("fail", "?"); fed = slug in plg.get(pick["id"], set())
        e.update(status="place", place=pick["id"], url="https://japanbystation.com/discover/#/place/" + pick["id"], place_name=pick["n"], reviewed=True, note=hand[1])
        if not fails and fed: e.update(ready=True)
        else: e.update(ready=False, why=("page fails " + ",".join(fails) if fails else "") + ("" if fed else " the page's guide text is not taken from this guide"))
        out[kw] = e; continue
    cands = [p for p in byg.get(slug, [])]
    named = [p for p in cands if any((" " + norm(a) + " ") in nt for a in [p["n"]] + (p.get("al") or []) if len(norm(a)) > 3)]
    pick = None
    # only a place NAMED in the guide title counts (a lone place under a month guide or an "extra day" guide is not the guide's subject)
    if len(named) == 1 and not re.search(r"\bin (?:January|February|March|April|May|June|July|August|September|October|November|December) 20\d\d|half a day free|extra day|\d+ (?:escapes|day trips)", title, re.I): pick = named[0]
    if g.get("k") in ("transport", "stay", "itinerary") and not (len(named) == 1): pick = None
    if not pick:
        why = "guide covers several places (%s)" % ", ".join(p["id"] for p in (named or cands)[:6]) if len(named or cands) > 1 else ("no Discover place has this guide as its own" if not cands else "guide is a choice / list / transport page, not one place (closest: %s)" % cands[0]["id"])
        e.update(status="keep_guide", ready=False, why=why); out[kw] = e; continue
    fails = ST.get(pick["id"], {}).get("fail", "?"); fed = slug in plg.get(pick["id"], set())
    e.update(status="place", place=pick["id"], url="https://japanbystation.com/discover/#/place/" + pick["id"], place_name=pick["n"])
    if not fails and fed: e.update(ready=True)
    else: e.update(ready=False, why=("page fails " + ",".join(fails) if fails else "") + ("" if fed else ("; " if fails else "") + "the page's guide text is not taken from this guide, check that it answers the guide's question"))
    if hand: e["reviewed"] = True
    out[kw] = e
keys = [k for k in ORDER if k in out] + sorted(k for k in out if k not in ORDER)
res = {"_note": "keyword -> Discover place. ready:true = the place passes all 10 Phase 1 checks AND its page carries this guide's own section. reviewed:true = looked at by hand; the others are an automatic match (place whose own guide is the keyword's guide and whose name is in the guide title) — read the page once before switching a DM. keep_guide = no single place fits.", "map": {k: out[k] for k in keys}}
json.dump(res, open(os.path.join(HERE, "dm_discover_map.json"), "w"), ensure_ascii=False, indent=1)
c = collections.Counter("ready" if e.get("ready") else e["status"] if e["status"] == "keep_guide" else "not_ready" for e in out.values())
print("keywords %d: ready %d · keep_guide %d · not ready %d" % (len(out), c["ready"], c["keep_guide"], c["not_ready"]))
for k in ORDER:
    e = out.get(k); print(" ", k, "->", (e.get("place") or e["status"]) if e else "not in keywords.json", "| ready" if e and e.get("ready") else "| " + (e or {}).get("why", "")[:90])

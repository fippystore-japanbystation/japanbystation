import re,glob,json,html,math,sys
sys.path.insert(0,"/home/claude/proto"); from places_def import P,STATIONS
from ourtake import OT
from meta_v21 import HOOK,PHOTO,CLOSED,NEWIMG,GKIND,FROMT
from avail_def import AV
from intro_def import INTRO
from places_v22 import N
from hk_v24 import N2
N=N+N2
GV=json.load(open('/home/claude/proto/geo_v22.json'))
IM=json.load(open('/home/claude/proto/img_v22.json'))
PH2={'white-illumination':3,'farm-tomita':3,'hinode-park':3,'lake-toya':3,'t38':3,'snow-festival':3,'hakodate-xmas':3,'hokkaido-shrine':2,'oyunuma':2,'temiya-line':2,'sakaimachi':2,'red-brick-office':2,'canal-cruise':2,'susukino':2,'kurodake':1,'daruma':1,'sumire':1,'yoichi-station':0}
EXTRA=json.load(open('/home/claude/proto/extra_img.json'))
G=json.load(open("/home/claude/proto/geo.json"))
SITE="/home/claude/jbs-studio/site/guides"
def meta(f):
    m=re.search(r'<!--meta\s*(\{.*?\})\s*-->',open(f).read(),re.S)
    return json.loads(m.group(1)) if m else {}
def credit_for(url, slug):
    h=open(f"{SITE}/{slug}.html").read()
    key=url.split("/")[-1].split("?")[0][:40]
    i=h.find(key) if key else -1
    if "pexels" in url:
        pid=re.search(r'photos/(\d+)',url).group(1); i=h.find(pid)
        m=re.search(r'Photo:\s*([^<]{2,80}?)(?:\s*/\s*|\s+on\s+|\s+via\s+)Pexels', h[i:i+3000] if i>=0 else h)
        return ("Photo: "+m.group(1).strip()+" / Pexels") if m else "Photo: Pexels"
    seg=h[i:i+2500] if i>=0 else ""
    m=re.search(r'Photo:\s*([^<]{3,140}?via (?:Wikimedia Commons|Flickr))',re.sub(r'<[^>]+>','',seg))
    if not m:
        t=re.sub(r'<[^>]+>','',h); m=re.search(r'hero:\s*([^)]{3,140}?via (?:Wikimedia Commons|Flickr))',t)
        if m: return "Photo: "+m.group(1)
        return "Photo: Wikimedia Commons (credited in our guide)"
    return "Photo: "+m.group(1)
def img(h):
    if not h: return None
    h=str(h)
    if h.isdigit(): return f"https://images.pexels.com/photos/{h}/pexels-photo-{h}.jpeg?auto=compress&cs=tinysrgb&w=900"
    return h
guides={}
for f in sorted(glob.glob(SITE+"/*.html")):
    d=meta(f); s=f.split("/")[-1][:-5]
    if not d: continue
    guides[s]=dict(k=GKIND.get(d.get("cat"),"todo"),t=d.get("title"),c=d.get("card") or d.get("desc",""),city=d.get("city"),cat=d.get("cat"),img=img(d.get("hero")),alt=d.get("hero_alt",""))
# section texts for Hokkaido guides
secs={}
for s,g in guides.items():
    if g["city"]!="Hokkaido": continue
    body=open(f"{SITE}/{s}.html").read().split("-->",1)[-1]
    parts=re.split(r'(<h2[^>]*id="[^"]+"[^>]*>.*?</h2>)',body,flags=re.S); cur=("","Top")
    L=[]
    for p in parts:
        m=re.match(r'<h2[^>]*id="([^"]+)"[^>]*>(.*?)</h2>',p,re.S)
        if m: cur=(m.group(1),html.unescape(re.sub('<.*?>','',m.group(2))).strip()); continue
        L.append((cur,re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',p)))))
    secs[s]=L
OK_IMG={"otaru-canal","otaru-snow-light","otaru-aquarium","asahiyama-zoo","blue-pond","jigokudani","jozankei","shikotsu-ice","shiroi-koibito","beer-museum","odori-park","tv-tower","moiwa","teine","tomamu-ice","sounkyo-ice","abashiri-aurora","hakodate-asaichi","mt-hakodate","goryokaku","park-hyatt-niseko"}
IMGSRC={"tv-tower":"sapporo-where-to-stay-first-trip","mt-hakodate":"sapporo-to-hakodate-hokuto"}
places=[]
for p in P:
    gk=p.get("geo",p["id"]); ll=G.get(gk)
    ment=[]
    for s,L in secs.items():
        seen=set()
        for (sid,stt),t in L:
            if any(re.search(r'\b'+re.escape(a)+r'\b',t) for a in p["al"]) and (s,sid) not in seen:
                seen.add((s,sid)); ment.append([s,sid,stt])
    gs=[]; 
    for s,sid,stt in ment:
        if s not in [x[0] for x in gs]: gs.append([s,sid,stt])
    if p["g"] not in [x[0] for x in gs]: gs.insert(0,[p["g"],"",""])
    else: gs.sort(key=lambda x: x[0]!=p["g"])
    im=None; isrc=None
    if p["id"] in OK_IMG: isrc=IMGSRC.get(p["id"],p["g"]); im=guides[isrc]["img"]
    if p["id"] in EXTRA: im=EXTRA[p["id"]]; isrc=None
    credit=credit_for(im, isrc or p["g"]) if im else None
    if p["id"] in NEWIMG: im,credit=NEWIMG[p["id"]]
    if p["id"]=="takino": OT[p["id"]]["evapprox"]=True
    places.append(dict(id=p["id"],n=p["n"],al=p["al"],ty=p["ty"],area=p["area"],ll=ll,approx=bool(p.get("approx")),why=p["why"],t=p.get("t"),tt=p.get("tt"),v=p["v"],car=p["car"],
        tags=p["tags"],st=p.get("st"),season=p["season"],img=im,credit=credit,g=p["g"],mentions=gs,nment=len(ment),ot=OT.get(p["id"],{}),hook=HOOK.get(p["id"],""),ph=PHOTO.get(p["id"],1),closed=CLOSED.get(p["id"],[])))
for p in places:
    p["av"]=AV.get(p["id"]); it=INTRO.get(p["id"]); p["intro"]=it[0] if it else p["why"]; p["hl"]=it[1] if it else []; p["kind"]=p["av"]["kind"] if p["av"] else "place"; p["closed"]=[]
ALIAS_ADD={"moiwa":["Mount Moiwa","Mount Moiwa Ropeway","Sapporo Mount Moiwa Ropeway","Mt Moiwa"],"abashiri-aurora":["Abashiri Drift Ice Cruise","icebreaker","drift ice cruise"],"hakodate-asaichi":["Ekini Market","Donburi Yokocho","Hakodate morning market"],"jigokudani":["Hell Valley","Jigokudani"],"teine":["Olympia Zone","Teine Olympia"],"asahiyama-zoo":["Asahiyama","penguin walk"],"shiroi-koibito":["Shiroikoibito Park","cookie factory"],"beer-garden":["Sapporo Beer Garden","Kessel Hall","Poplar Hall"],"beer-museum":["Sapporo Beer Museum"],"tomamu-ice":["Ice Village","Tomamu"],"daimaru-sapporo":["Daimaru"],"nikka-yoichi":["Nikka","Yoichi Distillery","Rita's Kitchen","Nikka Museum"]}
for p in places:
    p["al"]=list(dict.fromkeys((p.get("al") or [])+ALIAS_ADD.get(p["id"],[])))
PIDX={p["id"]:p for p in places}
for q in N:
    ment=[]
    for s,L in secs.items():
        seen=set()
        for (sid,stt),t in L:
            if any(re.search(r'\b'+re.escape(a)+r'\b',t) for a in [q["n"]]+q["al"]) and (s,sid) not in seen:
                seen.add((s,sid)); ment.append([s,sid,stt])
    gs=[]
    for s,sid,stt in ment:
        if s not in [x[0] for x in gs]: gs.append([s,sid,stt])
    if q["g"] not in [x[0] for x in gs]: gs.insert(0,[q["g"],"",""])
    else: gs.sort(key=lambda x: x[0]!=q["g"])
    gk=q["geo"] or q["id"]; ll=GV["geo"].get(gk) or (PIDX[gk]["ll"] if gk in PIDX else None)
    places.append(dict(id=q["id"],n=q["n"],al=q["al"],ty=q["ty"],area=q["area"],ll=ll,approx=q["id"] in GV["approx"] or (q["geo"] is not None and q["ty"]=="event"),approxnote=GV["approx"].get(q["id"],""),
        why=q["why"],t=q["t"],tt=q["tt"],v=q["v"],car=q["car"],tags=q["tags"],st=None,season=q["season"],img=(IM.get(q["id"]) or [None,None])[0],credit=(IM.get(q["id"]) or [None,None])[1],g=q["g"],mentions=gs,nment=len(ment),
        ot={},hook=q["why"],ph=PH2.get(q["id"],1) if q["id"] in IM else 0,closed=[],av=q["av"],intro=q["intro"],hl=q["hl"],kind=q["av"]["kind"],new=True))
from food_v23 import F as FOOD
from hakodate_v23 import HN, HOL_HK
from avail_def import A as AA
GEO3=json.load(open("/home/claude/proto/geo_v23.json"))
MEALN={"b":"breakfast","l":"lunch","d":"dinner","n":"late night"}
def mentions_for(names, g):
    ment=[]
    for s_,L in secs.items():
        seen=set()
        for (sid,stt),t in L:
            if any(re.search(r'\b'+re.escape(a)+r'\b',t) for a in names if len(a)>3) and (s_,sid) not in seen:
                seen.add((s_,sid)); ment.append([s_,sid,stt])
    gs=[]
    for s_,sid,stt in ment:
        if s_ not in [x[0] for x in gs]: gs.append([s_,sid,stt])
    if g not in [x[0] for x in gs]: gs.insert(0,[g,"",""])
    else: gs.sort(key=lambda x: x[0]!=g)
    return gs,len(ment)
PIDX={p["id"]:p for p in places}
def llof(k):
    if k in GEO3: return GEO3[k]
    if k in GV["geo"]: return GV["geo"][k]
    return PIDX[k]["ll"] if k in PIDX else None
# audit 25 Dec S126: restaurant-entry opening line in plain words (no "Open Open", no "Open From", no "at 1 min from")
def _fopen(h):
    h=h.rstrip(".")
    if re.match(r"(?i)open\b",h): return h
    if re.match(r"Published\b",h): return h
    if re.match(r"To \d",h): h="until"+h[2:]
    if re.match(r"(Lunch|Weekday lunch)\b",h): h="for "+h[0].lower()+h[1:]
    if re.match(r"(From|Until|Weekday|Weekdays|Evenings?|Daily)\b",h): h=h[0].lower()+h[1:]
    return "Open "+h
def _fwhere(x):
    c=x["cuisine"]; w=x["where"]
    if x.get("g")=="food-near-sapporo-station" and re.search(r"\d+ min\b",w) and not re.search(r"(?i)exit|station",w):
        w=re.sub(r"(\d+ min)\b",r"\1 from Sapporo Station",w,count=1)
    if not w: return c
    if w.lower().startswith(c.lower().split(" (")[0]): return w
    if re.match(r"Take-away",w) and "take-away" in c.lower(): return c
    if re.match(r"(\d|Under|Near|Basement|Take-away)",w): return c+": "+w[0].lower()+w[1:]
    return c+" at "+w
for x in FOOD:
    ml=", ".join(MEALN[c] for c in x["meals"])
    rv="required" if x["reserve"] and ("book" in x["reserve"].lower() and "no book" not in x["reserve"].lower()) and x["id"] in ("ichiryuan",) else ("recommended" if x["reserve"] and "book" in x["reserve"].lower() and "no book" not in x["reserve"].lower() else None)
    av=AA(hours=x["hours"], price=x["price"], closed=x["closed"], weekly=x["weekly"], reserve=rv, rnote=x["reserve"], status="verified" if x["hours"] else "unverified", checked=x["chk"] if x["hours"] else "", src=x["g"], note=x["note"])
    if x["hol"]: av["hol"]=x["hol"]
    if x["holnote"]: av["holnote"]=x["holnote"]
    why=x["dishes"]+"."+(" "+x["hours"]+"." if x["hours"] else "")
    intro=f'{_fwhere(x)}. {x["dishes"]}.'+(f' {_fopen(x["hours"])}.' if x["hours"] else " Hours aren't in our guide yet.")+(f' {x["price"]}.' if x["price"] else "")+(f' {x["note"]}' if x["note"] else "")
    hl=[h for h in [x["dishes"], ("Hours: "+x["hours"]) if x["hours"] else "", ("Price: "+x["price"]) if x["price"] else "", ("Payment: "+x["pay"]) if x["pay"] else "", x["reserve"], ("Good for: "+ml)] if h]
    gs,nm=mentions_for([x["n"].split(" (")[0]],x["g"])
    ll=GEO3.get(x["id"]); area="Hakodate" if x["nbh"].startswith("Hakodate") else "Sapporo"
    tags=["nocar","food"]+x["tags"]+(["breakfast"] if "b" in x["meals"] and "breakfast" not in x["tags"] else [])+(["late"] if "n" in x["meals"] else [])
    places.append(dict(id=x["id"],n=x["n"],al=[x["ja"]],ty="food",area=area,ll=ll,approx=False,why=why,t=None,tt=None,v="45 min",car=False,tags=tags,st=None,season="All year",img=None,credit=None,g=x["g"],
        mentions=gs,nment=nm,ot={},hook=x["dishes"],ph=0,closed=[],av=av,intro=intro,hl=hl,kind="place",new=True,
        food=dict(ja=x["ja"],cz=x["cz"],cuisine=x["cuisine"],dishes=x["dishes"],meals=x["meals"],nbh=x["nbh"],where=x["where"],lo=x["lo"],pay=x["pay"],reserve=x["reserve"],fam=x["fam"],chk=x["chk"])))
for q in HN:
    gs,nm=mentions_for([q["n"]]+q["al"],q["g"]); ll=llof(q["geo"] or q["id"])
    places.append(dict(id=q["id"],n=q["n"],al=q["al"],ty=q["ty"],area="Hakodate",ll=ll,approx=bool(q["geo"]) and q["ty"]!="station",why=q["why"],t=q["t"],tt=q["tt"],v=q["v"],car=False,tags=q["tags"],st=None,season="All year",
        img=None,credit=None,g=q["g"],mentions=gs,nment=nm,ot={},hook=q["why"],ph=0,closed=[],av=q["av"],intro=q["intro"],hl=q["hl"],kind=q["av"]["kind"],new=True,**({"food":q["food"]} if q["food"] else {})))
from hol_def import H as HOL, CHK as HCHK
HOL.update(HOL_HK)
for p in places:
    h=HOL.get(p["id"]); a=p["av"]
    if not a: continue
    if a["kind"] in ("stay","station"): a["na"]=True
    if not h: continue
    if h.get("na"): a["na"]=True
    a["closed"]=a["closed"]+[c for c in h.get("closed",[]) if c[:2] not in [x[:2] for x in a["closed"]]]
    for k in ("weekly","special"): a[k]=(a.get(k) or [])+h.get(k,[])
    for k in ("status","hours","src_url"):
        if h.get(k): a[k]=h[k]
    if h.get("hol"): a["hol"]=h["hol"]
    if h.get("holnote"): a["holnote"]=h["holnote"]
    a["holchk"]=HCHK
    if h.get("src_url") or h.get("hol"): a["checked"]=HCHK
# DISCOVER AUDIT: FACTS FIRST (30 Dec): a place read on its official page carries that page and the date (brain/evals/discover/officially-checked.json)
try:
    _OC=json.load(open("/home/claude/jbs-studio/brain/evals/discover/officially-checked.json",encoding="utf-8"))
except Exception: _OC={}
st={k:dict(n=v,ll=G[k]) for k,v in STATIONS.items()}
from hakodate_v23 import GAPS_HK
# booking lines already approved for the DMs (keywords.json "book"), keyed by guide slug (Ling 17 Dec 09:51: affiliate in Discover)
_KW=json.load(open("/root/jbs/main/keywords.json")); BOOKS={}
# Audit 28 Dec: build.py's HOKKAIDO DAY-TOUR TEST sends 13 DM booking lines to our own compare page (partner "page", no /go/ link). That test is about DMs.
# A Discover box keeps the tracked line it had before the test (books_keep.json), so no button says "Klook" and opens our own page. When the test block is deleted this does nothing.
_BKEEP=json.load(open("/home/claude/proto/books_keep.json")) if __import__("os").path.exists("/home/claude/proto/books_keep.json") else {}
for _v in _KW.values():
    if isinstance(_v,dict) and _v.get("book"):
        _b=_v["book"]; _s=_v["url"].rstrip("/").split("/")[-1]
        if _s in BOOKS: continue
        if "/go/" not in (_b.get("url") or "") and not _b.get("opts"):
            if _s in _BKEEP: BOOKS[_s]=_BKEEP[_s]
            continue
        _t=re.sub(r"\s*(It's|They're|these are|It is)?\s*on (Klook|Expedia|Agoda|Trip\.com)[^:]*:\s*$","",_b["text"]).strip().rstrip(",:")
        _t=re.sub(r"^(Btw|BTW|By the way|Oh,? and|Also|And)[,:]?\s+","",_t); _t=_t[:1].upper()+_t[1:]
        BOOKS[_s]={"t":_t,"opts":_b.get("opts") or [["Book it", _b["url"]]]}
from ourtake_v23 import OT2
for p in places:
    if p["id"] in OT2 and not p.get("ot"): p["ot"]=dict(OT2[p["id"]],ed=True)
# v2.4: coordinates for places that had none, and for the new queue places (Nominatim; block-level pins are marked approx)
G4=json.load(open("/home/claude/proto/geo_v24.json")); _PX={p["id"]:p for p in places}
for p in places:
    if p["ll"] and p["id"] not in G4: continue
    v=G4.get(p["id"]); r=G4["_ref"].get(p["id"])
    if not v and r: v=_PX[r]["ll"] if r in _PX else (G.get(r))
    if v and not p["ll"]:
        p["ll"]=v
        if p["id"] in G4["_approx"]: p["approx"]=True; p["approxnote"]=G4["_approx"][p["id"]]
for p in places: p.setdefault("region","hokkaido")
IM4=json.load(open("/home/claude/proto/img_v24.json"))
for p in places:
    if p["id"] in IM4 and not p["img"]:
        u,g,cr=IM4[p["id"]]; p["img"]=u; p["credit"]=credit_for(u,g) if cr=="hero" else cr; p["ph"]=max(p.get("ph") or 0,2)
# v3 (17 Dec): Osaka and Tokyo
from region_build import build as _RB
_rp,_rst=_RB()
for p in _rp:
    if p["credit"] and p["credit"].startswith("hero:"): p["credit"]=credit_for(p["img"],p["credit"][5:])
places+=_rp; st.update(_rst)
for p in places:
    if p.get("img") and "upload.wikimedia.org" in p["img"]: p["img"]=re.sub(r"/(1[0-9]{3}|[2-9][0-9]{3})px-",r"/960px-",p["img"])
from avail_def import A
# v3.1 (Ling 17 Dec 18:07/18:18): ordinary restaurants leave discovery; only real food experiences stay.
EXPF={"sankaku-market","furano-cheese","furano-winery","beer-garden","nijo-market","curb-market","hakodate-asaichi","susukino","ramen-yokocho","ramen-dojo-chitose","letao",
      "ekini-market","donburi-yokocho","kuromon","kizu-market","tsuruhashi","dotonbori","tsukiji","ameyoko","togoshi-ginza","monja-street","komagata-dozeu","chanko-kirishima",
      "ningyocho-sweets","yokohama-chinatown","tenjinbashisuji","nishiki-market","shigetsu","akashi-uonotana","osaka-central-market","sunamachi-ginza","fukuoka-yatai","itoshima-oyster-huts","hakata-hankyu-mentaiko","makishi-market","okinawa-soba","nagoya-takashimaya-food-hall","nagoya-morning-service"}
FG={"food-near-sapporo-station":"st-sapporo","food-near-namba-station":"st-namba","food-near-osaka-umeda-station":"st-osaka","shin-osaka-station-food-and-lockers":"st-shinosaka",
    "food-near-shibuya-station":"st-shibuya","food-near-kyoto-station":"st-kyoto","food-near-shinjuku-station":"st-shinjuku","food-near-tokyo-station":"st-tokyo","food-near-ueno-station":"st-ueno"}
for p in places:
    if p["ty"]=="food" and p["id"] not in EXPF:
        p["rest"]=True
        if p.get("g") in FG and not p.get("stref"): p["stref"]=FG[p["g"]]
        if p.get("approx"): p["ll"]=None; p["approx"]=False; p.pop("approxnote",None)
import collections as _C
_cnt=_C.Counter(p["g"] for p in places if p.get("rest") and p.get("g") in FG)
_reg={p["g"]:p["region"] for p in places if p.get("rest")}
for g,stid in FG.items():
    n=_cnt.get(g,0)
    if n<5: continue
    ll=st.get(stid,{}).get("ll") if isinstance(st.get(stid),dict) else None
    if not ll:
        _s=[p for p in places if p["id"] in (stid[3:]+"-station", stid[3:]) and p.get("ll")]; ll=_s[0]["ll"] if _s else None
    if not ll: print("no ll for",stid); continue
    sn=(st.get(stid) or {}).get("n") if isinstance(st.get(stid),dict) else None
    sn=sn or G.get(stid,{}).get("n") if isinstance(G.get(stid),dict) else sn
    nm=(sn or stid[3:].replace("-"," ").title())
    img=guides.get(g,{}).get("img") if isinstance(guides.get(g),dict) else None
    places.append(dict(id="food-"+stid[3:],n=f"{nm} Station: {n} food picks".replace("Station Station","Station").replace("Osaka / Umeda Station","Osaka / Umeda"),al=[],ty="food",area=nm,ll=ll,approx=False,
        why=f"Our food guide for {nm}: {n} places with hours, days off, what to order and the exit to use.",t=None,tt=None,v="Food guide",car=False,tags=["food"],st=None,season="All year",
        img=img,credit=credit_for(img,g) if img else None,g=g,mentions=[[g,"",""]],nment=1,ot={},hook="",ph=2 if img else 0,closed=[],av=A("station",src=g),
        intro=f"Restaurants aren't pinned one by one on our map. Our {nm} food guide lists {n} places near the station, each with hours, days off, payment and the exit to use.",
        hl=[f"{n} places in our guide","Hours, days off and payment for each","Which exit and how many minutes on foot"],kind="foodgroup",new=True,region=_reg.get(g,"hokkaido")))
from v4_over import apply as _v4; _v4(places)
# 30 Dec (Ling: the Hozugawa boat page pointed at the train guide): a place with its OWN guide uses it for the write-up and the full-guide button. Same table as GFIX in brain/discover-worlds/make.py.
OWN_GUIDE={'sakishima-observatory':'osaka-observation-decks-harukas-300-umeda-sky-or-sakishima','byodoin':'uji-noon-start-byodoin-or-matcha-first','tsutenkaku':'tsutenkaku-tower-tickets-is-it-worth-going-up','tombori-cruise':'osaka-river-cruises-which-one-tombori-aqua-liner-or-castle-boat','aqua-liner':'osaka-river-cruises-which-one-tombori-aqua-liner-or-castle-boat','tempozan-wheel':'tempozan-ferris-wheel-and-santa-maria-cruise-osaka-are-they-worth-it','santa-maria-cruise':'tempozan-ferris-wheel-and-santa-maria-cruise-osaka-are-they-worth-it','kids-plaza-osaka':'legoland-discovery-center-osaka-or-kids-plaza-osaka-which-one','legoland-osaka':'legoland-discovery-center-osaka-or-kids-plaza-osaka-which-one','kobe-animal-kingdom':'kobe-animal-kingdom-tickets-how-to-get-there-is-it-worth-the-trip','kobe-port-tower':'kobe-port-tower-tickets-is-it-worth-going-up','sumida-aquarium':'sumida-aquarium-or-sunshine-aquarium-which-one-to-pick','sunshine-aquarium':'sumida-aquarium-or-sunshine-aquarium-which-one-to-pick','sumo-ryogoku':'sumo-tickets-tokyo-how-to-buy-ryogoku-kokugikan','yakatabune':'tokyo-bay-yakatabune-dinner-cruise-is-it-worth-it-how-to-book','ghibli-museum':'ghibli-museum-mitaka-tickets-how-to-get-them','tokyo-disneyland':'tokyo-disneyland-or-disneysea-which-park-which-ticket','harry-potter-studio':'harry-potter-studio-tour-tokyo-tickets-how-to-book','spa-laqua':'spa-laqua-tokyo-dome-is-it-worth-it-prices-hours-tattoo-rule','sanrio-puroland':'sanrio-puroland-tickets-prices-which-day-how-to-get-there','tokyo-city-view':'shibuya-sky-sold-out-tokyo-city-view-roppongi-hills','fuji-panoramic-ropeway':'mt-fuji-panoramic-ropeway-kawaguchiko-worth-it-queue','philosophers-path':'ginkakuji-philosophers-path-winter','kyoto-imperial-palace':'kyoto-imperial-palace-katsura-shugakuin-how-to-book','hozugawa-boat':'hozugawa-river-boat-ride-kameoka-to-arashiyama'}
import datetime as _D0
for _p in places:
    _g=OWN_GUIDE.get(_p["id"])
    if _g and _g in guides and _p.get("g")!=_g:
        _p["g"]=_g; _m=[x for x in _p.get("mentions",[]) if x[0]!=_g]; _p["mentions"]=[[_g,"",""]]+_m
    # 30 Dec: "All year" is never shown on something that only runs in a season (check.py ALL-YEAR)
    _a=_p.get("av") or {}
    if _p.get("season")=="All year" and _a.get("open") and _a.get("outside")=="closed":
        import datetime as _D
        _f=lambda x,y=True: (lambda d: f"{d.day} {d:%b}"+(f" {d.year}" if y else ""))(_D.date.fromisoformat(x))
        _now=_D.date.today().isoformat(); _w=[x for x in _a["open"] if x[1]>=_now]
        if _w: _p["season"]=_f(_w[0][0],_w[0][0][:4]!=_w[0][1][:4])+" – "+_f(_w[0][1])
        else: _p["season"]="Finished for this winter"
    if _p["id"]=="owakudani" and _D0.date.today().isoformat()<="2027-02-26": _p["season"]="All year · Ropeway part-closed 12 Jan – 26 Feb 2027, buses run"
    if _p["id"]=="santa-maria-cruise" and __import__("datetime").date.today().isoformat()<="2027-02-05": _p["season"]="All year · No sailings 12 January – 5 February 2027"
# Phase 1 sprint (24 Dec): fill empty Getting-there / hours values with our guides' own lines (phase1_fill.json)
import os as _os
_pf=json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),"phase1_fill.json")))
for _p in places:
    _x=_pf.get(_p["id"])
    if not _x: continue
    if _x.get("tt") and not _p.get("tt"): _p["tt"]=_x["tt"]
    if _x.get("tt_force"): _p["tt"]=_x["tt_force"]
    if _x.get("hl") and len(_p.get("hl") or [])<2: _p["hl"]=_x["hl"]
    if _x.get("watch"):   # the guide's own heads-up, shown as "Watch out for"
        _o=_p.get("ot") or {"src":_x.get("src") or _p.get("g")}
        if not _o.get("watch"): _o["watch"]=_x["watch"]; _p["ot"]=_o
    if _x.get("hours") and isinstance(_p.get("av"),dict) and not _p["av"].get("hours"): _p["av"]["hours"]=_x["hours"]
    if _x.get("price") and isinstance(_p.get("av"),dict) and not _p["av"].get("price"): _p["av"]["price"]=_x["price"]
    if _x.get("closed") and isinstance(_p.get("av"),dict):   # run 7: closed ranges from an official page (source in "official")
        _p["av"]["closed"]=(_p["av"].get("closed") or [])+[c for c in _x["closed"] if c not in (_p["av"].get("closed") or [])]
    if _x.get("note_force") and isinstance(_p.get("av"),dict): _p["av"]["note"]=_x["note_force"]
    if _x.get("official") and isinstance(_p.get("av"),dict): _p["av"]["checked"]=_x.get("checked") or _p["av"].get("checked"); _p["av"]["status"]="verified" if _p["av"].get("status")=="unverified" else _p["av"].get("status")
# Discover audit 25 Dec 20:00 (run 19): last-stage wording fixes. Exact-string replacements only (old -> new; new "" on a key point drops it); nothing here adds a fact.
# Stale dates of things already over (S-date list of run 18), source notes in visitor text (S155), descriptions in brackets after Fukuoka / Okinawa names (S153),
# visit length = time at the place (S154), harry-potter "official site" vs the Klook box (S161). A line that no longer matches is skipped (printed as "audit-fix skipped").
AUDIT_FIX=[
 ("umekita-lights","intro",", with GRAND GREEN HOLIDAY on the park lawn in December: a heated clear dome and a tree.","."),
 ("umekita-lights","hl","GRAND GREEN HOLIDAY 5–27 Dec",""),  # audit 27 Dec: over
 ("nakanoshima-lights","hl","Projection mapping: 11–25 Dec, 17:30–21:30, about 10 min, last show 21:20","The projection mapping and the Light Market ended on 25 Dec"),
 ("nakanoshima-lights","hl","Light Market by Naniwabashi Station: 11–25 Dec, 16:00–22:00",""),
 ("owakudani","hl","Owakudani–Sounzan closed 7–24 Dec 2026",""),
 ("niseko-united","hl","12–23 Dec and 1–22 Mar: adults ¥12,600 a day, children 4–12 ¥7,600","1–22 Mar: adults ¥12,600 a day, children 4–12 ¥7,600"),
 ("niseko-united","hl","24 Dec – 28 Feb (peak): adults ¥13,500, children ¥8,100","To 28 Feb (peak): adults ¥13,500, children ¥8,100"),
 ("fuji-panoramic-ropeway","intro","It stops in strong wind, and it was closed for its yearly inspection from 7 to 18 December 2026.","It stops in strong wind."),
 ("komyo-ji","hl","Free outside the leaf weeks (2026: ¥1,000, 14 Nov – 6 Dec)","Free outside the autumn leaf weeks (¥1,000 during them)"),
 ("tsutenkaku","why","Shinsekai's retro tower: deck to 21:45; lit as a Christmas tree until 25 December.","Shinsekai's retro tower, with an observation deck open to 21:45."),
 ("tsutenkaku","hook","Shinsekai's retro tower: deck to 21:45; lit as a Christmas tree until 25 December.","Shinsekai's retro tower, with an observation deck open to 21:45."),
 ("tsutenkaku","hl","Christmas-tree lighting to 25 Dec",""),
 ("namba-hikari-tabi","hl","Tsutenkaku is lit as a Christmas tree to 25 Dec",""),
 ("umeda-sky","hl","9:30–22:30, last entry 22:00 (to 23:00 on 24–25 Dec)","9:30–22:30, last entry 22:00"),
 ("umeda-sky","ot.combo","Wonder Christmas Marche at the foot of the building until 25 December.",""),
 ("odori-park","intro","the White Illumination and Munich Christmas Market until 25 December, and the Snow Festival's","the White Illumination and Munich Christmas Market in December, and the Snow Festival's"),
 ("odori-park","hl","Illumination + Christmas market to 25 Dec",""),
 ("kanemori","ot.worth","and, until 25 December, the floating Christmas tree.","and, in December, the floating Christmas tree."),
 ("kanemori","intro","with fireworks every evening at 18:00 until 25 December.","with fireworks at 18:00 each evening from 1 to 25 December."),
 ("kanemori","hl","Christmas Fantasy: 1–25 Dec, fireworks 18:00",""),
 ("kurama-kibune","hl","Cable car closed 21–25 Dec 2026 (you can walk up)",""),
 ("kurama-kibune","av.note","Cable car closed 21–25 Dec 2026 for inspection.",""),
 ("tokyo-tower","intro"," In December there's a free Christmas market at its foot.",""),
 ("abeno-harukas","intro"," It pairs with Tennoji Park's Christmas market in December.",""),
 ("white-illumination","why","Japan's first illumination, in Odori Park until 25 December; Ekimae-dori stays lit until 11 February.","Japan's first illumination: Odori Park's lights run to 25 December, and Ekimae-dori stays lit until 11 February."),
 ("white-illumination","hook","Japan's first illumination, in Odori Park until 25 December; Ekimae-dori stays lit until 11 February.","Japan's first illumination: Odori Park's lights run to 25 December, and Ekimae-dori stays lit until 11 February."),
 ("kyushu-national-museum","av.note","Official Fukuoka Prefecture tourism page (crossroadfukuoka.jp) read 25 Dec 2026. ",""),
 ("nagasaki-day-trip","av.note","Train facts from our guide (JR Kyushu, checked 1 Dec 2026). Glover Garden hours and fees from its Go Local Tourism Japan listing (gltjp.com), read 25 Dec 2026; summer evenings run later.","Glover Garden stays open later on summer evenings."),
 ("hakata-machiya","av.note","From the museum's Go Local Tourism Japan listing (gltjp.com), read 25 Dec 2026. ",""),
 ("marine-world","av.note","From Fukuoka City's official tourist site (gofukuoka.jp), read 25 Dec 2026; the page gives no admission prices, so check the aquarium's own site. ","Admission prices aren't listed here: check the aquarium's own site. "),
 ("nokonoshima-island-park","av.note","From Fukuoka Prefecture's official tourism page (crossroadfukuoka.jp), read 25 Dec 2026. ",""),
 ("mojiko-retro","av.note","From crossroadfukuoka.jp (spot 13184 + Mojiko article) and mojiko.info access page, read 25 Dec. Hours and fees vary by building; the pages don't list them.","Hours and fees vary by building."),
 ("canal-city","av.note","Hours from our first-trip guide (checked 24 Dec) and gltjp.com read 25 Dec; Canal Illumination dates from canalcity.co.jp read 25 Dec. ",""),
 ("ohori-park","av.note","Garden hours, fee and closures from our first-trip guide (checked 24 Dec 2026); history and boats from ohorikouen.jp, read 25 Dec 2026. ",""),
 ("kushida-shrine","av.note","Hours from our first-trip guide (checked 24 Dec 2026); history, float and ginkgo from crossroadfukuoka.jp and gofukuoka.jp, read 25 Dec 2026. ",""),
 ("yanagawa-boat","v","About 4 hours from Tenjin (boat about 1 hour)","Boat about 1 hour"),
 ("churaumi-aquarium","v","A full day from Naha (2–3 hours inside)","2–3 hours inside"),
 ("zamami-whale-watching","v","A full day from Naha (tour 1–2 hours)","Tour 1–2 hours"),
 ("harry-potter-studio","hl","Tickets online only, from the official site, for a timed entry; nothing sold at the door","Tickets online only, for a timed entry; nothing sold at the door"),
 # Ling 27 Dec 14:10: no Christmas events in Discover; market places link to the market guide; wrong photos out
 ("nijo-market","g","sapporo-where-to-stay-first-trip","sapporo-where-locals-eat"),
 ("kanemori","why","Hakodate's bay-side brick warehouses: shops, a beer hall and, in December, the Christmas Fantasy tree.","Hakodate's bay-side brick warehouses: shops and a beer hall."),
 ("kanemori","hook","Hakodate's bay-side brick warehouses: shops, a beer hall and, in December, the Christmas Fantasy tree.","Hakodate's bay-side brick warehouses: shops and a beer hall."),
 ("kanemori","ot.worth","Hakodate's evening walk: the bay, the warehouses and, in December, the floating Christmas tree.","Hakodate's evening walk: the bay and the warehouses."),
 ("kanemori","ot.best","Dusk; fireworks at 18:00 during Christmas Fantasy.","Dusk."),
 ("ashikaga-lights","why",", from Christmas trees to a new year show",""),
 ("ashikaga-lights","hook",", from Christmas trees to a new year show",""),
 ("ashikaga-lights","intro"," The show changes through the season, with a Christmas Fantasy from late November and a New Year Illumination from New Year's Day, and includes a lit rose garden and reflections on the water."," The show includes a New Year Illumination from New Year's Day, a lit rose garden and reflections on the water."),
 ("ashikaga-lights","hl","Christmas Fantasy from late November; New Year Illumination from 1 January","New Year Illumination from 1 January"),
 ("odori-park","intro","the White Illumination and Munich Christmas Market in December","the White Illumination in December"),
 ("minoh-falls","intro","; on 24–27 December the falls are lit in Christmas colours",""),
 ("nakanoshima-lights","intro"," Only one evening before Christmas? Come here for the mapping, then walk a stretch of Midosuji.",""),
 ("midtown-ice-rink","img","https://upload.wikimedia.org/wikipedia/commons/thumb/e/ec/Tokyo_Midtown_Garden_Christmas_Illumination_20131225-1.jpg/960px-Tokyo_Midtown_Garden_Christmas_Illumination_20131225-1.jpg",""),
 ("midtown-ice-rink","credit","Photo: 掬茶, CC BY-SA 3.0, via Wikimedia Commons",""),
]
def _audit_fix(places):
    import re as _re
    P={p["id"]:p for p in places}
    for i,f,old,new in AUDIT_FIX:
        p=P.get(i); ok=False
        if p:
            o=p; ks=f.split(".")
            for k in ks[:-1]: o=o.get(k) if isinstance(o,dict) else None
            k=ks[-1]
            if isinstance(o,dict):
                cur=o.get(k)
                if isinstance(cur,list):
                    if old in cur:
                        ok=True
                        o[k]=[new if x==old else x for x in cur if not (x==old and new=="")]
                elif isinstance(cur,str) and old in cur:
                    ok=True; o[k]=cur.replace(old,new).strip()
        if not ok: print("audit-fix skipped:",i,f)
    # Ling 27 Dec 14:10: Christmas events are out of Discover (a separate page later). The 7 Christmas places are hidden
    # (make.py sends their old links to the city), and Christmas sentences leave the other places.
    XHIDE={"shiba-xmas","roppongi-xmas","midtown-lights","sky-xmas","tenshiba-xmas","munich-xmas","hakodate-xmas"}
    XHIDE|={"ao-no-dokutsu"}   # audit 31 Dec: ended 27 Dec 2026 (check.py OVER); old links already open the Tokyo walk
    XKEEP={"blue-pond","santa-maria-cruise"}   # Biei's "Christmas Tree" is a tree; Santa Maria is a ship
    def _nox(t):
        if "Christmas" not in t or "Christmas and New Year" in t: return t
        parts=_re.split(r"(?<=[.!?])\s+(?=[A-Z])",t); keep=[x for x in parts if "Christmas" not in x]
        return " ".join(keep) if keep else t
    for p in places:
        if p["id"] in XHIDE: p["hidden"]=True; continue
        if p["id"] in XKEEP: continue
        for k in ("why","hook","intro"):
            if isinstance(p.get(k),str): p[k]=_nox(p[k])
        if isinstance(p.get("ot"),dict):
            for k,v in list(p["ot"].items()):
                if isinstance(v,str): p["ot"][k]=_nox(v)
        if isinstance(p.get("hl"),list): p["hl"]=[x for x in p["hl"] if "Christmas" not in x]
        if isinstance(p.get("av"),dict) and isinstance(p["av"].get("events"),list): p["av"]["events"]=[e for e in p["av"]["events"] if "Christmas" not in str(e.get("name") if isinstance(e,dict) else e)]
        for k in ("why","hook","intro"):
            if "Christmas" in (p.get(k) or "") and "Christmas and New Year" not in p[k]: print("christmas left:",p["id"],k)
    for p in places:   # S153: "Fukuoka Tower (234 m, on the beach at Momochi)" -> "Fukuoka Tower"; the description already is the hook line
        if p.get("region") in ("fukuoka","okinawa","nagoya") and p.get("ty")!="station":
            m=_re.match(r"^(.{6,}?)\s+\(([^()]{12,})\)$",p["n"])
            if m:
                if p["n"] not in p["al"]: p["al"].append(p["n"])
                p["n"]=m.group(1)
_audit_fix(places)
# audit 31 Dec 2026: runs on ALL regions (the HOL loop above only sees Hokkaido; the other regions are added after it)
from hol_def import _NY31
for p in places:
    a=p.get("av")
    if not a: continue
    h=_NY31.get(p["id"])
    if h and p.get("region")!="hokkaido":
        a["closed"]=(a.get("closed") or [])+[c for c in h["closed"] if c[:2] not in [x[:2] for x in (a.get("closed") or [])]]
        a["hol"]=["2026-12-28","2027-01-05",h["src_url"]]; a["src_url"]=h["src_url"]; a["holnote"]=h["holnote"]
    o=_OC.get(p["id"])
    if o and o.get("url"):
        if not a.get("src_url"): a["src_url"]=o["url"]
        if (a.get("checked") or "")<o["on"]: a["checked"]=o["on"]
json.dump(dict(places=places,guides=guides,stations=st,fromt=FROMT,gaps={"hakodate":GAPS_HK},books=BOOKS),open("/home/claude/proto/site/data.json","w"),ensure_ascii=False,separators=(",",":"))
print(len(places),"places;",sum(1 for p in places if p["ll"]),"with coords;",sum(p["nment"] for p in places),"guide-section links;",len(guides),"guides indexed")


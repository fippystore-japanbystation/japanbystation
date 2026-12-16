import re,glob,json,html,math,sys
sys.path.insert(0,"/home/claude/proto"); from places_def import P,STATIONS
from ourtake import OT
from meta_v21 import HOOK,PHOTO,CLOSED,NEWIMG,GKIND,FROMT
from avail_def import AV
from intro_def import INTRO
from places_v22 import N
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
st={k:dict(n=v,ll=G[k]) for k,v in STATIONS.items()}
json.dump(dict(places=places,guides=guides,stations=st,fromt=FROMT),open("/home/claude/proto/site/data.json","w"),ensure_ascii=False,separators=(",",":"))
print(len(places),"places;",sum(1 for p in places if p["ll"]),"with coords;",sum(p["nment"] for p in places),"guide-section links;",len(guides),"guides indexed")
for p in places: print(p["id"],len(p["mentions"]),p["nment"])

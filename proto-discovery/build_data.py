import re,glob,json,html,math,sys
sys.path.insert(0,"/home/claude/proto"); from places_def import P,STATIONS
from ourtake import OT
from meta_v21 import HOOK,PHOTO,CLOSED,NEWIMG,GKIND,FROMT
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
st={k:dict(n=v,ll=G[k]) for k,v in STATIONS.items()}
json.dump(dict(places=places,guides=guides,stations=st,fromt=FROMT),open("/home/claude/proto/site/data.json","w"),ensure_ascii=False,separators=(",",":"))
print(len(places),"places;",sum(1 for p in places if p["ll"]),"with coords;",sum(p["nment"] for p in places),"guide-section links;",len(guides),"guides indexed")
for p in places: print(p["id"],len(p["mentions"]),p["nment"])

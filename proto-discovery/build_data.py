import re,glob,json,html,math,sys
sys.path.insert(0,"/home/claude/proto"); from places_def import P,STATIONS
G=json.load(open("/home/claude/proto/geo.json"))
SITE="/home/claude/jbs-studio/site/guides"
def meta(f):
    m=re.search(r'<!--meta\s*(\{.*?\})\s*-->',open(f).read(),re.S)
    return json.loads(m.group(1)) if m else {}
def img(h):
    if not h: return None
    h=str(h)
    if h.isdigit(): return f"https://images.pexels.com/photos/{h}/pexels-photo-{h}.jpeg?auto=compress&cs=tinysrgb&w=900"
    return h
guides={}
for f in sorted(glob.glob(SITE+"/*.html")):
    d=meta(f); s=f.split("/")[-1][:-5]
    if not d: continue
    guides[s]=dict(t=d.get("title"),c=d.get("card") or d.get("desc",""),city=d.get("city"),cat=d.get("cat"),img=img(d.get("hero")),alt=d.get("hero_alt",""))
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
    im=None
    if p["id"] in OK_IMG: im=guides[IMGSRC.get(p["id"],p["g"])]["img"]
    places.append(dict(id=p["id"],n=p["n"],ty=p["ty"],area=p["area"],ll=ll,approx=bool(p.get("approx")),why=p["why"],t=p.get("t"),tt=p.get("tt"),v=p["v"],car=p["car"],
        tags=p["tags"],st=p.get("st"),season=p["season"],img=im,g=p["g"],mentions=gs[:8],nment=len(ment)))
st={k:dict(n=v,ll=G[k]) for k,v in STATIONS.items()}
json.dump(dict(places=places,guides=guides,stations=st),open("/home/claude/proto/site/data.json","w"),ensure_ascii=False,separators=(",",":"))
print(len(places),"places;",sum(1 for p in places if p["ll"]),"with coords;",sum(p["nment"] for p in places),"guide-section links;",len(guides),"guides indexed")
for p in places: print(p["id"],len(p["mentions"]),p["nment"])

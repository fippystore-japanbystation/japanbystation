import re,glob,json,html,collections,sys
sys.path.insert(0,'.'); from places_def import P
SITE="/home/claude/jbs-studio/site/guides"
NOUN=r"(?:Market|Park|Museum|Shrine|Temple|Onsen|Street|Falls|Lake|Ropeway|Tower|Castle|Zoo|Aquarium|Factory|Brewery|Distillery|Garden|Gardens|Hill|Pond|Village|Festival|Canal|Glass|Hall|Bridge|Gorge|Valley|Resort|Farm|Winery|Observatory|Pier|Port|Square|Alley|Yokocho|Center|Centre|Terrace|Cruise|Path|Fort|Church|Mountain|Beach|Cape|Island|Forest|Field|Fields|Lookout|dori|Snow Park|Lights|Illumination|Theatre|Plaza|Building|Mall|Arcade|Pavilion|Ice Village|Bay|Station|Line|Hotel|Inn|Ryokan|Shokudo|Honten|Kitchen|Ramen|Sushi|Liner|Base|Crossroads|Koji|Kan)"
cap=re.compile(r"\b((?:Mt\.?\s|Mount\s|Lake\s|Cape\s|JR\s)?(?:[A-Z][a-zA-Z'’\-]+\s){0,4}"+NOUN+r")\b")
STOPW=set("The At In From To Our Then And Or Via For Near By On Visit Take Skip Try Go Book Walk See Ride Stay Day Winter Summer Free Both If This That When Every Each Your A An One Two Three Its It Most Some Only Later Before After".split())
def clean(n):
    n=n.strip(" .,:;'’\"()")
    w=n.split()
    while w and w[0] in STOPW: w=w[1:]
    return " ".join(w)
al=[(p["id"],[a.lower() for a in p["al"]]+[p["n"].lower()]) for p in P]
cands=collections.defaultdict(lambda: dict(n=0,guides=set(),src=collections.Counter(),ctx=""))
def add(name,s,src,ctx):
    name=clean(name)
    if len(name)<4 or len(name)>60 or not re.search(r'[A-Za-z]',name): return
    c=cands[name]; c["n"]+=1; c["guides"].add(s); c["src"][src]+=1
    if not c["ctx"]: c["ctx"]=ctx[:220]
hk=[]
for f in sorted(glob.glob(SITE+"/*.html")):
    t=open(f).read(); m=re.search(r'<!--meta\s*(\{.*?\})\s*-->',t,re.S)
    if not m or json.loads(m.group(1)).get("city")!="Hokkaido": continue
    s=f.split("/")[-1][:-5]; body=t.split("-->",1)[-1]; body=re.sub(r'<(script|style)[^>]*>.*?</\1>','',body,flags=re.S)
    hk.append(s)
    strip=lambda h: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h))).strip()
    txt=strip(body)
    for m in cap.finditer(txt): add(m.group(1),s,"paragraph",txt[max(0,m.start()-90):m.end()+110])
    for b in re.findall(r'<(?:b|strong)>(.*?)</(?:b|strong)>',body,re.S):
        b=strip(b)
        if 1<=len(b.split())<=6 and b[:1].isupper() and not re.search(r'\d{1,2}:\d\d|¥|\d+ ?(min|minutes|km)',b): add(b,s,"bold",b)
    for tr in re.findall(r'<tr[^>]*>(.*?)</tr>',body,re.S):
        cells=re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',tr,re.S)
        if cells:
            c0=strip(cells[0])
            if c0 and len(c0.split())<=6 and c0[:1].isupper(): add(c0,s,"table",strip(tr)[:200])
    for li in re.findall(r'<li[^>]*>(.*?)</li>',body,re.S):
        l=strip(li); m=re.match(r"([A-Z][A-Za-z'’\- ]{3,50}?)(?:[:,(—–]| is | for )",l)
        if m and len(m.group(1).split())<=6: add(m.group(1),s,"list",l[:200])
    for cp in re.findall(r'<figcaption[^>]*>(.*?)</figcaption>',body,re.S):
        c=strip(cp).split("Photo:")[0]
        for m in cap.finditer(c): add(m.group(1),s,"caption",c[:200])
    for u in re.findall(r'https?://(?:www\.)?google\.[a-z.]+/maps[^"\s<]*',body): add("MAPLINK "+html.unescape(u)[:80],s,"maplink",u)
    for m in re.finditer(r'([A-Z][A-Za-z\'’\- ]{3,40}?)\s*\(([぀-ヿ一-鿿][^)]{0,20})\)',txt): add(m.group(1),s,"japanese-name",txt[max(0,m.start()-60):m.end()+80])
def covered(n):
    l=n.lower()
    for pid,a in al:
        if any(x==l or (len(x)>5 and x in l) or (len(l)>5 and l in x) for x in a): return pid
    return None
out=[]
for n,c in cands.items():
    out.append(dict(name=n,mentions=c["n"],guides=sorted(c["guides"]),sources=dict(c["src"]),ctx=c["ctx"],existing=covered(n)))
out.sort(key=lambda x:(-len(x["guides"]),-x["mentions"]))
json.dump(dict(guides=hk,cands=out),open("cand2.json","w"),ensure_ascii=False,indent=0)
src=collections.Counter(); [src.update(o["sources"]) for o in out]
print(len(hk),"guides;",sum(o["mentions"] for o in out),"raw mentions;",len(out),"unique names;",sum(1 for o in out if o["existing"]),"match existing; by source",dict(src))

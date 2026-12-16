import re,glob,json,html,collections,sys
sys.path.insert(0,'.'); from places_def import P
SITE="/home/claude/jbs-studio/site/guides"
NOUN=r"(?:Market|Park|Museum|Shrine|Temple|Onsen|Street|Falls|Lake|Ropeway|Tower|Castle|Zoo|Aquarium|Factory|Brewery|Distillery|Garden|Gardens|Hill|Pond|Village|Festival|Canal|Glass|Hall|Bridge|Gorge|Valley|Resort|Farm|Winery|Observatory|Pier|Port|Square|Alley|Yokocho|Center|Centre|Terrace|Cruise|Path|Fort|Church|Mountain|Beach|Cape|Island|Forest|Field|Fields|Lookout|Dori|dori|Station Building|Ski Resort|Snow Park|Lights|Illumination|Theatre|Plaza|Building|Mall|Arcade|Pavilion|Hot Spring|Ice Village|Bay)"
pat=re.compile(r"\b((?:Mt\.?\s|Mount\s|Lake\s|Cape\s)?(?:[A-Z][a-zA-Z'’\-]+\s){0,4}"+NOUN+r")\b")
al=[(p["id"],[a.lower() for a in p["al"]]+[p["n"].lower()]) for p in P]
hk=[]
for f in sorted(glob.glob(SITE+"/*.html")):
    t=open(f).read(); m=re.search(r'<!--meta\s*(\{.*?\})\s*-->',t,re.S)
    if not m: continue
    d=json.loads(m.group(1))
    if d.get("city")=="Hokkaido": hk.append((f.split("/")[-1][:-5],t))
raw=collections.Counter(); where=collections.defaultdict(set)
for s,t in hk:
    body=t.split("-->",1)[-1]
    body=re.split(r'(?i)<h2[^>]*>\s*(?:Sources|Where we checked|How we checked)',body)[0]
    txt=html.unescape(re.sub(r'<[^>]+>',' ',body)); txt=re.sub(r'\s+',' ',txt)
    for m in pat.finditer(txt):
        n=m.group(1).strip()
        n=re.sub(r"^(?:The|At|In|From|To|Our|Then|And|Or|Via|For|Near|By|On|Visit|Take|Skip|Try|Go|Book|Walk|See|Ride|Stay|Day|Winter|Summer|Free|Both)\s+","",n)
        if len(n)<6 or n.split()[0] in("Snow","Ice","The") and len(n.split())==2 and n.split()[1] in("Festival","Lights"): pass
        raw[n]+=1; where[n].add(s)
def covered(n):
    l=n.lower()
    for pid,a in al:
        if any(x in l or l in x for x in a): return pid
    return None
uniq=sorted(raw,key=lambda n:-raw[n])
cov=[n for n in uniq if covered(n)]; new=[n for n in uniq if not covered(n)]
strong=[n for n in new if len(where[n])>=2 or raw[n]>=3]
print(json.dumps(dict(guides=len(hk),raw_mentions=sum(raw.values()),unique_names=len(uniq),matched_existing=len(cov),new_candidates=len(new),new_in_2plus_guides_or_3plus_mentions=len(strong)),indent=1))
json.dump([[n,raw[n],len(where[n]),sorted(where[n])[:4]] for n in new],open('candidates_v21.json','w'),ensure_ascii=False,indent=0)
for n in strong[:80]: print(raw[n],len(where[n]),n)

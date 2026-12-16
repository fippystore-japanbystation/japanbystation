import json,re,sys
sys.path.insert(0,'.')
d=json.load(open('cand2.json')); data=json.load(open('site/data.json'))
P=data['places']
alias={}
for p in P:
    for a in [p['n'],p['n'].split(' (')[0]]+(p.get('al') or []): alias[a.lower()]=p['id']
def match(n):
    l=n.lower().strip()
    if l in alias: return alias[l]
    for a,i in alias.items():
        if len(a)>5 and (a in l or (len(l)>5 and l in a)): return i
    return None
FUNC=set("a an the and or of to in on at for with from by is are be it its this that you your we our who what when where why how if not no but so than then there here can will do does don't isn't it's one two three all any some most more less very only just also".split())
GEN=set("station line lake onsen park ramen sushi hotel hotels plan option families what lights tower mountain farm cape kitchen bay route hours tickets cash time food price changes guide entry room kids tour season payment driving taxi lockers booking dates footwear skiing sweets security flight suica children drivers photographers couples step spot illumination canal february thursday friday international domestic".split())
def noise(n):
    w=n.split(); lw=[x.lower().strip("(),.") for x in w]
    if n.startswith("MAPLINK"): return None
    if n.endswith("?") or "…" in n: return "heading or question"
    if len(w)==1 and lw[0] in GEN: return "generic word"
    if lw[0] in FUNC or sum(1 for x in lw if x in FUNC)>=2: return "sentence fragment"
    if re.search(r'\b(you|we|your|our|people|anyone|who|what|how|why|travellers|lovers|fans|users)\b',n,re.I): return "audience or heading"
    if re.search(r'¥|\d{1,2}:\d\d|\bmin\b|minutes',n): return "price or time"
    if sum(1 for x in w if x[:1].islower() and x.lower() not in FUNC)>=1 and not re.search(r'(dori|koji|-no-|no )',n): return "lowercase phrase"
    if re.match(r'^(Instagram|Wikimedia Commons) ',n): return "photo credit residue"
    return None
PRODUCT=r"Fromage|Pokkuru|Galenatti|Fond de Trois|Caramel Crispy|Northman|Sapporo Classic|Single Malt|Black Label|Harriet|corn bread|dango|hiraten|zangi|Jingisukan$|Miso Ramen$|Sapporo Ramen$|Double Fromage|Kitaca|SAPICA|Suica|ICOCA"
PART=r"Penguin Plaza|Kaiju Park|Poplar Hall|Tasting Hall|Ice Kitchen|Blue Tower|Ice Hotel|Rita's Kitchen|Nikka Museum|Olympia Zone|Highland Zone|Bunny Slope|Snow Land|Unkai Terrace|Happiness Bell|Ace Gondola|King Gondola|Ace No|Dream Kitchen|Chocotopia|Shiroikoibito Factory|Big Box|Bus Stop Garden|Park Service Center|venue$|South Plaza|Akapla|Ekimae-dori|Odori \d|Inside Ekini|Donburi Yokocho|Ekini Market|Shirogane Bridge|Christmas Tree Liner"
TRANSPORT=r"Station|Ryuhyo Monogatari|Ekimae|-mae\b|Line\b|Liner|Bus\b|Buses|Pass\b|shuttle|Shuttle|Streetcar|Lilac|Kamui|Hokuto|Suzuran|Norokko|Aoi Hoshi|Onsen-go|Rapid Airport|Chi-Ka-Ho|Kosoku|Denki Kido|Dohoku|Jotetsu|Route 10|subway|Airport$|Airport →|→|Kotoni|Naebo|Makomanai|Fukuzumi|Kikonai|Welcome Center|Bus Center|Ropeway-iriguchi|Hakodate-ekimae|Michi-no-Eki|Kushiro Airport|Multi E-Cube|coin lockers"
STAY=r"Hotel|\bInn\b|Ryokan|Residence|Suite|Room|Manseikaku|Takimotokan|Sekisuitei|Tsuruga|Bekkan|Kitcho|Crowne|Keio Plaza|Prince|Dormy|OMO5|Nord|Windsor|Kawashima|Yes Park"
EVENT=r"Festival|Illumination|Christmas|Yukitoro|Fireworks|Fantasy|SNOWFISH|Lights$|Night Lights|Snow Light"
SEASON=r"^Golden Week|^New Year|^Chinese New Year|^Christmas to New Year|^Late December|^Sundays in|^Weekdays|^February|^July "
FOODG={"food-near-sapporo-station","sapporo-where-locals-eat","sapporo-everyday-eats-jingisukan-miso-ramen","hakodate-morning-market-breakfast","daimaru-sapporo-food-hall","new-chitose-airport-before-your-flight-home"}
JUNK=r"^(dori|Official Park|Te 70|Loop 88|Furano No|Sapporo to |Otaru from |Airport trains|Direct from|Asahikawa \(zoo|Direct summer train|Highway Furano bus|Santa from|Heads-up|Getting there|Downside|Shoes|Paying|Freebies|Tax-free|Best for|Large|Small|Medium|Size|Opening|Ticket|Trip|Site|Plaza|Dress|Penguins|Japanese|Children|Looking|Going to|Price|Renovation|Self-guided|Guided tour|Ramen|Shokudo|Kitchen|Robata|Teppan|Lights only|Family of 4|Ski couple|Room|Kids|Onsen Suite|Hanazono powder|Plan|Option|Food|Fireworks$|Penguin walk|International|Domestic|Order like|Changes|How often|Door to door|Sit on|Reserve first|Booking|Express seats|Driving|Total for|Bad weather|Peak times|Taxi|Airport bus|Sleep at|Cash|Hours|Tickets|Fixed dates|Footwear|Dates|Last train|Canal|Entry|Payment|Lockers|Spot|Step|Where|verdict|catch|Route|Time|Line|Hotel|Hotels|Kamikawa)\b"
REGION=r"^(Otaru|Asahikawa|Sapporo|Susukino|Bibai|Okhotsk|Ainu|Hokkaido|Biei or Furano|Sapporo and Otaru|Sapporo Station or Odori|Noboribetsu or Hakodate)$"
def classify(o):
    n=o['name']
    if n.startswith("MAPLINK"): return ("map link","")
    m=match(n)
    if m: return ("existing alias" if not any(p['id']==m and p.get('new') for p in P) else "added this round", m)
    r=noise(n)
    if r: return ("noise",r)
    if re.search(JUNK,n): return ("noise","heading or generic label")
    if re.search(SEASON,n): return ("noise","season or date phrase")
    if re.search(PRODUCT,n): return ("noise","product or dish, not a place")
    if re.search(PART,n): return ("part of an existing place","")
    if re.search(REGION,n): return ("region or town name","")
    if re.search(EVENT,n): return ("seasonal event","queued")
    if re.search(STAY,n): return ("accommodation","queued")
    if re.search(TRANSPORT,n): return ("station or transport","queued")
    if set(o['guides'])&FOODG: return ("food place","needs verification")
    return ("place or experience","needs verification")
res=[]
for o in d['cands']:
    c,why=classify(o); res.append(dict(name=o['name'],cls=c,note=why,guides=len(o['guides']),mentions=o['mentions'],g=o['guides'][0],src=o['sources']))
import collections
cnt=collections.Counter(r['cls'] for r in res)
noise_by=collections.Counter(r['note'] for r in res if r['cls']=="noise")
# the original 103 (v2.1 audit)
old=json.load(open('candidates_v21.json'))
oldres=[]
for n,raw,ng,gs in old:
    c,why=classify(dict(name=n,guides=gs))
    oldres.append(dict(name=n,cls=c,note=why,guides=ng,mentions=raw))
ocnt=collections.Counter(r['cls'] for r in oldres)
srcT=collections.Counter()
for o in d['cands']: srcT.update(o['sources'])
json.dump(dict(guides=len(d['guides']),raw=sum(o['mentions'] for o in d['cands']),sources=srcT,cands=res,counts=cnt,noise=noise_by,old=oldres,oldcounts=ocnt),open('site/report.json','w'),ensure_ascii=False)
print("ALL",len(res),dict(cnt)); print("NOISE",dict(noise_by)); print("OLD103",len(oldres),dict(ocnt))
print([r['name'] for r in res if r['cls']=="place or experience"][:120])

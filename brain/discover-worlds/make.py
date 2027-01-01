"""Discover home + the six city worlds -> site/discover/ (live since 26 Dec). build.py runs this on every build. Run from the repo root:
  python3 brain/discover-worlds/render.py osaka kyoto ...   (only when a scene drawing changed)
  python3 brain/discover-worlds/make.py                     (pages, places, door pictures)"""
import json,collections,html,os,hashlib
from PIL import Image
R='brain/discover-worlds/';O='site/discover/';d=json.load(open('site/discover/data.json'));B=d['books'];D={p['id']:p for p in d['places']};SC=json.load(open(R+'scenes/out.json'))
# Ling 27 Dec 14:10: a dated event that is over gets no page, no card and no booking button (its old links open the city); Christmas places are hidden in build_data.py
import datetime as _dt,re as _re
for _p in d['places']:
    _v=_p.get('av') or {}
    if _v.get('kind')=='event' and _v.get('open') and all(o_[1]<_dt.date.today().isoformat() for o_ in _v['open']): _p['hidden']=True
XKEEP={'blue-pond','santa-maria-cruise'}  # Biei's "Christmas Tree" is a tree; Santa Maria is a ship
def nox(t):  # plain text: drop the sentences about Christmas events
    if 'Christmas' not in t or 'Christmas and New Year' in t: return t
    return ' '.join(x_ for x_ in _re.split(r'(?<=[.!?])\s+(?=[A-Z])',t) if 'Christmas' not in x_)
def noxh(h):  # guide html: drop Christmas figures, headings, and sentences inside <p> / <li>
    if 'hristmas' not in h: return h
    h=_re.sub(r'<figure\b(?:(?!</figure>).)*?hristmas(?:(?!</figure>).)*</figure>','',h,flags=_re.S)
    h=_re.sub(r'<(h[2-5])\b[^>]*>(?:(?!</\1>).)*hristmas(?:(?!</\1>).)*</\1>','',h,flags=_re.S)
    def f(m):
        t_=m.group(0)
        if 'hristmas' not in t_ or 'Christmas and New Year' in t_: return t_
        a_,b_=t_.index('>')+1,t_.rindex('<');keep=[x_ for x_ in _re.split(r'(?<=[.!?])\s+(?=[A-Z<])',t_[a_:b_]) if 'hristmas' not in x_];o_=' '.join(keep)
        return t_[:a_]+o_+t_[b_:] if _re.sub('<[^>]*>','',o_).strip() and all(o_.count('<'+k_)==o_.count('</'+k_) for k_ in ('b','a','i','em','strong','span')) else ''
    return _re.sub(r'<(p|li)\b[^>]*>(?:(?!</?\1\b).)*</\1>',f,h,flags=_re.S)
cnt=collections.Counter(p['region'] for p in d['places'] if p.get('region') and not p.get('rest') and not p.get('hidden') and p.get('ty') not in('station','stay') and p.get('kind')!='foodgroup')
# places.json: hours as numbers (17.5 = 17:30); good_from/good_to = when it is good to be there (inside opening hours); best = best start; area = places that share a day
RL=json.load(open(R+'reels.json'));_W=json.load(open(R+'places.json'));W={c:{i:(v['good_from'],v['good_to'],v['best'],v['minutes'],v['name'])+((v['area'],) if v.get('area') else ()) for i,v in t.items() if i in D and not D[i].get('hidden')} for c,t in _W.items()}
# audit 31 Dec run 34: short New Year hours, by date (official hours page read 31 Dec). The walk must not offer the Mount Tengu night view at 19:00 on days the last car up is 16:48 (15:48 on 1 Jan). Ends by itself.
_td=_dt.date.today().isoformat()
for _i,_a,_b,_gt,_be in (('tenguyama','2026-12-31','2026-12-31',16.5,16),('tenguyama','2027-01-01','2027-01-01',15.5,15),('tenguyama','2027-01-02','2027-01-03',16.5,16)):
    for _c in W:
        if _i in W[_c] and _a<=_td<=_b: _t=W[_c][_i];W[_c][_i]=(_t[0],_gt,_be)+_t[3:]
CITY={
'osaka':dict(name='Osaka',jp='大阪',at=.62,dusk=17.2,end=19.5,artbg='#93cbe9',crop0=[1290,200,430,300],end1='Morning markets',end2='Neon night',moods=[(0,'The fish markets are already busy.'),(9,'Castle and temples, before the crowds.'),(12,'Boats, museums and long lunch streets.'),(16,'Get up high. The sun is going down.'),(18,'The signs are on. Go down to the canal.'),(21.5,'Lanterns, late noodles and a long hot bath.')],sample=['kuromon','osaka-castle','gozabune','umeda-sky','tombori-cruise','dotonbori','hozenji-yokocho'],line='Markets at sunrise, neon on the canal after dark.'),
'kyoto':dict(name='Kyoto',jp='京都',at=.42,dusk=16.8,end=19,artbg='#f0dcb0',crop0=[880,200,480,312],end1='Before the crowds',end2='Lantern light',moods=[(0,'The gates are empty at this hour. Go now.'),(9,'Gardens open. Walk slowly.'),(12,'Markets, tea and the quiet temples.'),(16,'Last light on the old streets.'),(18,'Carry the lantern. See who is still out.'),(21.5,'Shrines stay open. The city goes quiet.')],sample=['fushimi-inari','kiyomizu-dera','nishiki-market','nijo-castle','kyoto-tower','gion'],line='Carry the lantern through the old streets.'),
'tokyo':dict(name='Tokyo',jp='東京',at=.33,dusk=17,end=19.5,artbg='#8fd6ec',crop0=[640,210,440,310],end1='First train',end2='Last train',moods=[(0,'First train. The fish markets are open.'),(9,'Gardens, shrines and museums are waking up.'),(12,'Old shopping streets and lunch on foot.'),(16,'Find a tower. The sun is going down.'),(18,'A million windows come on.'),(21.5,'One more view, then a hot bath.')],sample=['tsukiji','meiji-jingu','yanaka-ginza','shibuya-sky','monja-street','shibuya-crossing'],line='The city goes by the train window. Get off anywhere.'),
'hokkaido':dict(name='Hokkaido',jp='北海道',at=.36,dusk=15.8,end=17.5,artbg='#d5e6f1',crop0=[650,330,440,250],trip=1,end1='Crab breakfast',end2='Snow and lamps',moods=[(0,'Seafood bowls for breakfast.'),(9,'Fresh snow. Nobody has walked on it yet.'),(12,'Penguins, blue water and hot springs.'),(15.5,'The canal lamps come on early here.'),(18,'Night views, with your hands in your pockets.'),(21,'Miso ramen. You earned it.')],sample=['sankaku-market','sakaimachi','otaru-canal','canal-cruise','nijo-market','clock-tower','shiroi-koibito','moiwa','ramen-yokocho'],line="Wipe the frost off the window. It's snowing out there."),
'fukuoka':dict(name='Fukuoka',jp='福岡',at=.34,dusk=17.4,end=20,artbg='#fbf6ea',crop0=[790,60,440,420],trip=1,end1='Shrine morning',end2='Stalls open',moods=[(0,'The shrine is open. The city is not.'),(9,'Day trips leave now.'),(12,'Oysters on the grill. Boats on the canal.'),(16,'Up the tower for the last of the sun.'),(18.5,'The stalls are open. Find a stool.'),(21.5,'One more bowl.')],sample=['kushida-shrine','hakata-machiya','ohori-park','canal-city','fukuoka-tower','fukuoka-yatai','dazaifu-tenmangu','kyushu-national-museum'],line='Lift the curtain, sit down, eat with strangers.'),
'okinawa':dict(name='Okinawa',jp='沖縄',at=.27,dusk=17.8,end=15,artbg='#7fdcea',crop0=[1430,170,480,170],trip=1,end1='Boats go out',end2='Night in Naha',moods=[(0,'The water is flat. Nobody is in it yet.'),(9,'Boats go out. So do the whales, in winter.'),(12,'Castles, caves and a bowl of noodles.'),(16,'White terraces, orange sky.'),(18,'Dinner on Kokusai-dori.'),(21.5,'Warm air, slow walk home.')],sample=['shuri-castle','makishi-market','naminoue-shrine','umikaji-terrace','kokusai-dori','churaumi-aquarium','kouri-manzamo'],line='Same country, different sea.')}
ORD=['osaka','kyoto','tokyo','hokkaido','fukuoka','okinawa']
CITY['nagoya']=dict(name='Nagoya',jp='名古屋',crop0=[0,0,1,1]);W.setdefault('nagoya',{});SC.setdefault('nagoya',{'crop':{}})  # pages only: no walk drawn yet
# say what the link really opens (a pass, a food tour, a train), never just 'it'
LB={'osaka-amazing-pass':'See the Amazing Pass','osaka-local-markets':'See food tours','osaka-live-like-a-local':'See food tours','namba-station-which-namba':'See the airport train','namba-station-exit-for-dotonbori':'See the canal boat',
'fushimi-inari-and-sake-district-which':None,'tokyo-ic-card-or-subway-pass':'See the subway pass','kyushu-rail-pass':'See the Kyushu rail pass'}
LB.update(json.load(open(R+'labels.json')) if os.path.exists(R+'labels.json') else {})
esc=html.escape
NOBOX_G={'how-many-days-in-kyoto-winter','tokyo-with-kids-winter-indoor-days','sapporo-station-which-exit','mount-takao-cable-car-split-the-group','namba-station-which-namba','himeji-castle-and-garden-back-in-osaka-by-six','sapporo-winter-evenings-to-book','hokkaido-winter-festivals-2027'}  # only for places marked '-' in place_books.json
NOBOX_I={'upopoy','yukitoro','nakagusuku-castle','sefa-utaki','nakano-broadway','senkyaku-banrai','kurokabe-square','naniwa-no-yu','omo5-otaru','hotel-nord-otaru','dormy-inn-otaru','iga-ninja-museum','chogosonshi-ji','nokogiriyama','mount-tsukuba','nezu-museum'}  # audit 29 Dec run 29: the guide's line sells another trip (Ine boathouses on Iga and Mt Shigi, snow monkeys on Mt Nokogiri and Mt Tsukuba, teamLab on the Nezu Museum)  #  # the guide's day tours go elsewhere; audit 28 Dec: the rainy-day guide's line opens teamLab Planets tickets, the Lake Biwa guide's line is Kyoto hotels inside the Osaka walk
NOBOX_I|={'okinawa-prefectural-museum','naminoue-shrine','southeast-botanical-gardens'}  # audit 31 Dec run 34: place_books says '-', but the winter guide's whale-cruise line showed on a museum, a shrine and a garden
OPT={'susukino-food-night':2,'showa-shinzan':2}  # which of the guide's options is this place's own
KEEPBR={'imperial-new-year','hari-kuyo','red-brick-office','kobe-earthquake-museum'}
# audit 28 Dec: "Read the full guide" opens the guide written about THIS place when we have one (Ling 27 Dec: a market links to the market); the button only, the box and details stay
GFIX={'sakishima-observatory':'osaka-observation-decks-harukas-300-umeda-sky-or-sakishima','byodoin':'uji-noon-start-byodoin-or-matcha-first','tsutenkaku':'tsutenkaku-tower-tickets-is-it-worth-going-up','tombori-cruise':'osaka-river-cruises-which-one-tombori-aqua-liner-or-castle-boat','aqua-liner':'osaka-river-cruises-which-one-tombori-aqua-liner-or-castle-boat','tempozan-wheel':'tempozan-ferris-wheel-and-santa-maria-cruise-osaka-are-they-worth-it','santa-maria-cruise':'tempozan-ferris-wheel-and-santa-maria-cruise-osaka-are-they-worth-it','kids-plaza-osaka':'legoland-discovery-center-osaka-or-kids-plaza-osaka-which-one','legoland-osaka':'legoland-discovery-center-osaka-or-kids-plaza-osaka-which-one','kobe-animal-kingdom':'kobe-animal-kingdom-tickets-how-to-get-there-is-it-worth-the-trip','kobe-port-tower':'kobe-port-tower-tickets-is-it-worth-going-up','sumida-aquarium':'sumida-aquarium-or-sunshine-aquarium-which-one-to-pick','sunshine-aquarium':'sumida-aquarium-or-sunshine-aquarium-which-one-to-pick','sumo-ryogoku':'sumo-tickets-tokyo-how-to-buy-ryogoku-kokugikan','yakatabune':'tokyo-bay-yakatabune-dinner-cruise-is-it-worth-it-how-to-book','ghibli-museum':'ghibli-museum-mitaka-tickets-how-to-get-them','tokyo-disneyland':'tokyo-disneyland-or-disneysea-which-park-which-ticket','harry-potter-studio':'harry-potter-studio-tour-tokyo-tickets-how-to-book','spa-laqua':'spa-laqua-tokyo-dome-is-it-worth-it-prices-hours-tattoo-rule','sanrio-puroland':'sanrio-puroland-tickets-prices-which-day-how-to-get-there','tokyo-city-view':'shibuya-sky-sold-out-tokyo-city-view-roppongi-hills','fuji-panoramic-ropeway':'mt-fuji-panoramic-ropeway-kawaguchiko-worth-it-queue','philosophers-path':'ginkakuji-philosophers-path-winter','kyoto-imperial-palace':'kyoto-imperial-palace-katsura-shugakuin-how-to-book','hozugawa-boat':'hozugawa-river-boat-ride-kameoka-to-arashiyama'}
GFIX.update({'hakodate-tropical-garden':'hakodate-winter-things-to-book','yunokawa-onsen':'hakodate-winter-things-to-book'})  # audit 30 Dec run 30: the Hakodate winter guide writes about the bathing monkeys and Yunokawa; the Sapporo-Hakodate train guide never names them
GFIX={k:v for k,v in GFIX.items() if os.path.exists('site/'+v+'.html') or os.path.exists('/root/jbs/main/'+v+'.html')}
BOXPRE={'den-den-town':'Eating at Kuromon Market next door?','amerikamura':"Curious about Osaka's street snacks?",'togoshi-ginza':'Going to Tsukiji Market too?','sunamachi-ginza':'Going to Tsukiji Market too?'}
BOXSUB={'nakazakicho':('Whichever side you pick, you can','Thinking of staying near here? You can')}  # audit 28 Dec: the hotel guide's 'whichever side you pick' means nothing on the place
# audit 28 Dec 11:00: a dated sentence of the guide part that is now behind us, reworded from the guide's own current line (place: [(old, new)])
TXFIX={'beer-garden':[('has been closed for renovation and reopens for dinner on 26 December 2026 (a preview from 17:00), for lunch and dinner from 27 December, and fully from 1 January 2027.','was closed for renovation until late December and is fully back from 1 January 2027.')],
 'tokyo-water-bus':[(' One sign from this month: the ¥4,000 Saturday night cruise for 26 December showed as sold out on the event page today.','')],  # audit 28 Dec run 28: a sold-out note for a date that is over
 'white-illumination':[('<b>The market and the Odori lights both end on 25 December.</b> Arriving later? The street venues stay lit into February and March, and Nakajima Park opens 9 January.','<b>The Odori Park lights ended on 25 December.</b> The street venues stay lit into February and March, and Nakajima Park opens 9 January.'),('<li><b>23–25 December:</b> Odori stays lit until midnight (per Weathernews), the busiest nights of the season.</li>','')]}  # same run: the guide's own lines, the over dates taken out
TXFIX.update({'kawaguchi-bike':[(', so take Answer A.',', so keep to the short ride to the bridge and back.')],'hakone-open-air-museum':[(' and gives you the same hour of margin as Answer A','')]})  # audit 31 Dec run 36: 'Answer A' is the guide's own label, it means nothing on the place
TXFIX.update({'ryoanji':[('We ran the numbers: four ways from Kyoto Station','Four ways from Kyoto Station to Kinkaku-ji, where bus 59 starts')],  # audit 30 Dec run 31: the table is the Kinkaku-ji guide's; on Ryoan-ji's page the heading read as four ways to Ryoan-ji
 'nanzenji':[('We ran the numbers: three ways from Kyoto Station','Three ways from Kyoto Station to Ginkaku-ji; the first one passes Nanzen-ji')],  # same: the table is the Ginkaku-ji guide's
 'nishiki-market':[(' Avoid 28–30 December unless you want to see the New Year rush.','')]})  # same run: a date that is over after today
# audit 31 Dec run 37: a paragraph of the guide's round-up that is about ANOTHER place is taken out of this place's details (place: [words that mark the paragraph])
DROPP={'yushima-tenjin':['Umegaoka'],  # Hanegi Park's directions (Odakyu Line to Umegaoka) stood under Yushima Tenjin's own heading
 'midtown-ice-rink':['Marunouchi Naka-dori']}  # the Marunouchi lights paragraph (and its photo, NOFIG) on the ice rink
_RW=[('The ropeway runs until 16:45, or 16:15 in December and January.','The ropeway runs 9:00 to 17:00 from February to November, and to 16:15 in December and January.')]  # audit 1 Jan run 40: hakonenavi.jp/hakone-ropeway read 1 Jan 2027
TXFIX.update({'lake-ashi':_RW,'owakudani':_RW})
STATIC=lambda i:D[i].get('kind')=='place' and D[i].get('ty') not in('food','station','stay') and not D[i].get('rest') and not D[i].get('hidden')  # same test as discover_static.py: only these have /discover/place/<id>/ (audit 1 Jan run 40: 40 links in the walk lists were 404)
TXFIX.update({'midtown-ice-rink':[('Skating, then the last of the lights','Skating outdoors on real ice')]})
NOGUIDE={'chikatsu-asuka-museum','panasonic-museum','sorakuen','akame-48-falls','narusawa-ice-cave','pola-museum','tokyo-camii','mother-farm','rausu-drift-ice-cruise','otsuka-museum-of-art','hoshi-no-buranko','omi-jingu','awaji-yumebutai','oya-history-museum','jogasaki-coast','tokyo-sea-life-park','oarai-isosaki-shrine','chitose-salmon-aquarium','mikimoto-pearl-island','awaji-ningyoza','kuroshio-market','national-museum-of-art-osaka','yokosuka-naval-cruise','legoland-tokyo','anpanman-yokohama','cosmo-world','otokoyama-sake','asahi-beer-suita','nishinomiya-shrine','koka-ninja-house','la-collina','hara-model-railway','tama-zoo','ashigakubo-icicles','oyama-afuri','noboribetsu-bear-park','kurashiki-bikan','oriental-ceramics-museum','shirahige-shrine','hyogo-art-museum','izu-shaboten-zoo','sawara','fukuroda-falls','ushiku-daibutsu','banei-tokachi','kawayu-senninburo','kumano-hongu-taisha','taiko-no-yu','okayama-korakuen','hokokuji','saiko-nenba','hakone-glass-museum','asakusa-engei-hall','sl-fuyu-no-shitsugen','naruto-whirlpools','ise-jingu','toba-aquarium','suma-sea-world','nippara-cave','tomioka-silk-mill','mishima-skywalk','shuzenji-onsen','ice-pavilion','yamazaki-distillery','izushi','tatsuno','yunomine-onsen','kidzania-tokyo','moominvalley-park','kamogawa-sea-world','mikasa','rusutsu','himeji-central-park','nijigen-no-mori','sasayama','nachi-falls','tokyo-joypolis','yokohama-air-cabin','yunessun','tokyo-dome-attractions','date-jidaimura','kaiyodo-miraiza','keitakuen','nagai-botanical-garden','sakai-city-museum','yebisu-brewery','sword-museum','science-museum-tokyo','aqua-park-shinagawa','sapporo-science-center','kimono-rental-osaka','kamigata-ukiyoe','sakai-rishonomori','sakuya-konohana','teien-art-museum','bunkyo-civic-lounge','sengakuji','origami-kaikan','sushi-class-tokyo','sushi-class-osaka','matcha-class-tokyo','tea-ceremony-kyoto','rickshaw-asakusa','rickshaw-arashiyama','sapporo-kokusai','awaji-hanasajiki','kairakuen','shiretoko-ice-walk','fukuoka-strawberry-picking','tateyama-snow-wall','akan-ainu-kotan','tsurui-crane-sanctuary','red-brick-office',
 'mount-mitake','kussharo-sunayu','lake-mashu','iga-ninja-museum','chogosonshi-ji','nokogiriyama','mount-tsukuba','nezu-museum','shirahama-sakinoyu','adventure-world','awashima-shrine','shigaraki','omiya-bonsai','koshien-museum','minpaku','railway-museum','zojoji','nakanoshima-park'}  # audit 29 Dec run 29: the guide never names the place or its town (only its automatic place cards do): Mt Takao guide on Mt Mitake, the luxury-hotels guide on two lakes, the booking round-ups, the Wakayama Castle guide on Shirahama and Kada, the Lake Biwa stations guide on Shigaraki, the Tokyo Tower ticket guide on Zojoji, the 2026 lights guide on Nakanoshima Park (its part ended 25 Dec)  #  # content run 29 Dec 18:20: its only guide was sapporo-in-december-2026 (out of date from 1 Jan); no other guide names it  # audit 28 Dec (Ling 27 Dec): the only guide is the luxury-hotels guide, which is about hotels, not the place: no 'Read the full guide'  # audit 28 Dec: the food-tour line talked about "the stalls" on an electronics street
NOGUIDE|={'sanjusangendo','kyoto-railway-museum','kyoto-aquarium'}  # audit 30 Dec run 31: no guide names them outside the automatic place cards (the Kiyomizu-dera bus guide on Sanjusangen-do, the station-exit guide on the two Umekoji Park places)
NOGUIDE|={'kyoto-manga-museum','nishi-hongwanji','higashi-honganji','monkey-park-iwatayama','kyoto-national-museum','shimogamo-shrine','daigoji','kyoto-botanical-garden','uzumasa-kyoto-village','kamigamo-shrine','nishijin-textile-center','otagi-nenbutsuji','kyoto-zoo','fufu-no-yu','shorenin','daitokuji','murin-an','matsuo-taisha','taizoin','kyocera-museum','museum-of-kyoto'}  # audit 30 Dec run 32: the guide never names the place outside its automatic place cards (how-many-days-in-kyoto-winter on 11 of them, the station-exit guide on the two Hongan-ji temples, the Kyoto Station -> Arashiyama guide on three Arashiyama places, the bus-pass guide on Daitoku-ji, the Gion rules guide on Shoren-in)
NOFIG={'shugakuin-villa','sento-palace'}  # audit 30 Dec run 32: the only photo in the details is "Katsura Imperial Villa in spring", on the Shugakuin and Sento pages
BOXSUB['tofukuji']=('after the shrine?','after Tofuku-ji and Fushimi Inari?')  # audit 30 Dec run 32: "the shrine" on a temple's page
NOGUIDE|={'nunobiki-herb','hikone-castle','yoshikien','yakushiji','toshodaiji','shin-yakushiji','ikuta-shrine','kobe-harborland','kobe-suma-seaworld','kobe-earthquake-museum','horyuji','hasedera-nara','muroji','hozanji','solaniwa-onsen','kurokabe-square','osaka-natural-history','glion-museum','mii-dera','hiyoshi-taisha','hokusai-museum','shibamata','cupnoodles-yokohama','ashikaga-lights','fujiko-museum','hakkeijima','kawasaki-daishi','nakano-broadway','sankeien','jindaiji','hanayashiki','raumen-museum','edo-tokyo-open-air','nihon-minkaen','small-worlds'}  # audit 1 Jan run 38: the guide behind "Read the full guide" never names the place (checked on the whole guide text, name and other names; Jindai-ji opened the Mount Takao cable car guide, Hanayashiki the Senso-ji guide, the Kobe sights the Kitano day guide, the outer Nara temples the Nara day-trip guide). Ling 29 Dec 23:05: no fitting guide = no button
NOGUIDE|={'toyosu-market','kappabashi','imperial-east-gardens'}  # audit 1 Jan run 38: no guide of ours is about them (the button opened the teamLab guide, the where-to-stay guide and the Tokyo Station coin-locker guide, each naming the place in passing). Ling 27 Dec 14:10: never a hotel guide because it happened to mention the place
NOGUIDE|={'biwako-valley'}  # audit 31 Dec run 34: lake-biwa-which-station-for-the-water never names Biwako Valley
NOGUIDE|={'sefa-utaki','nakagusuku-castle'}  # audit 31 Dec run 34: the Okinawa first-trip guide never names them
NOFIG|={'kiroro','midtown-ice-rink'}  # audit 31 Dec run 34: the only photo in the details is Teine (said in its caption)
NOPH2={'toji-market'}  # audit 30 Dec run 31: the guide's second photo shows another place (Kitano Tenmangu on the Toji market page)
NOGUIDE|={'hakodate-british-consulate','hakodate-motomachi','hokudai-museum','hokkaido-museum','maruyama-zoo','moerenuma','hitsujigaoka','upopoy','asahidake-ropeway'}  # audit 30 Dec run 30: the guide never names the place outside its automatic place cards (the Sapporo-Hakodate train guide on the consulate and Motomachi, the station-exit guide on the university museum, the ski-jump half-day guide on four other Sapporo sights, the Noboribetsu guide on Upopoy, the Sapporo evenings guide on Asahidake). upopoy is also in NOBOX_I: that guide's line is a Noboribetsu + Lake Toya bus tour that does not stop at Upopoy
if _dt.date.today().isoformat()>='2027-01-01': NOGUIDE|={'chion-in','eikando','kitano-tenmangu','kodaiji','toji-market','joya-no-kane','tv-tower'}  # audit 30 Dec run 30: their button opens "Kyoto / Sapporo in December 2026"; from 1 January that month is over. The text, key points and box stay
def short(n,i): return n if i in KEEPBR else _re.sub(r' \([^)]*\)$','',n)  # page heading: the name, without the description in brackets (it wrapped to 3-4 lines on a phone)
def _pk(u): return _re.sub(r'^\d+px-','',urllib.parse.unquote(u.split('?')[0].split('/')[-1]))  # one photo, whatever size or host it is served from
def repeats(t,rest):  # is this paragraph only the text above it again?
    w=lambda x:set(_re.findall(r'[a-z0-9¥]{4,}',x.lower()));a=w(t);return bool(a) and len(a&w(rest))/len(a)>=.75
def place(i,t,city):
    a,b,s,m,n=t[:5];z=t[5] if len(t)>5 else CITY[city]['name'];p=D[i];v=p.get('av') or {};bk=B.get(p.get('bk') or '') or B.get(p.get('g') or '')
    _ot=p.get('ot') or {}
    o=dict(gk=[[l,_ot[k]] for l,k in (('Worth it?','worth'),('Best time','best'),('Watch out','watch')) if _ot.get(k)],i=i,n=n,a=p['area'],z=z,v=p['v'],im=p.get('img') or '',cr0=p.get('credit',''),w=p['hook'],p=v.get('price') or '',hl=(p.get('hl') or [])[:4],tx=p.get('intro') or '',c=[c for c in v.get('closed') or [] if c[0] and c[0]<=(_dt.date.today()+_dt.timedelta(days=60)).isoformat()],wk=[w[0] for w in v.get('weekly') or []],f=a,t=b,s=s,m=m)
    # audit 31 Dec run 36: a place closed today or tomorrow (Japan date) says so first on its walk card; the walk still deals it as "good now" (world.js). Ends by itself at the next build after the last closed day.
    _jd=(_dt.datetime.utcnow()+_dt.timedelta(hours=9)).date();_mo=('Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec');_f=lambda s_:str(int(s_[8:]))+' '+_mo[int(s_[5:7])-1]
    _cl=[]
    if i=='arima-onsen': o['c']=[]  # a town: one bath house's day off must not take it out of the walk (world.js off())
    for c_ in sorted([list(x_) for x_ in v.get('closed') or [] if x_[0] and x_[1]]):
        if _cl and c_[0]<=(_dt.date.fromisoformat(_cl[-1][1])+_dt.timedelta(days=1)).isoformat(): _cl[-1][1]=max(_cl[-1][1],c_[1])
        else: _cl.append(c_)
    for c_ in ([] if i in ('arima-onsen',) else _cl):  # Arima is a town: one bath house's day off is not the town's
        if c_[0] and c_[0]<=(_jd+_dt.timedelta(days=1)).isoformat() and c_[1]>=_jd.isoformat():
            o['w']='Closed '+(_f(c_[0]) if c_[0]==c_[1] else (str(int(c_[0][8:]))+'–'+_f(c_[1]) if c_[0][:7]==c_[1][:7] else _f(c_[0])+' to '+_f(c_[1])))+'. '+o['w'];break
    # audit 1 Jan run 38: a season that has not started yet says so first on the card (the walk dealt the SL steam train, from 16 Jan, and the drift-ice cruise, from 20 Jan, as "good now" on 1 Jan)
    _op=[x_ for x_ in v.get('open') or [] if x_[0] and x_[1] and x_[1]>=_jd.isoformat()]
    if v.get('outside')=='closed' and _op and not any(x_[0]<=_jd.isoformat() for x_ in _op) and not o['w'].startswith('Closed '):
        _s=min(_op);o['w']=('On ' if _s[0]==_s[1] else 'From ')+_f(_s[0])+'. '+o['w'];o['fr']=_s[0]  # fr: world.js leaves it out of 'good now' until that day (audit 1 Jan run 39)
    if o['p'] and not _re.search(r'\d|[Ff]ree',o['p'].split(' (')[0].split(' · ')[0]) and _re.search(r'\d',o['p'].split(' · ')[0]): o['p']=_re.split(r'[;,]\s',_re.sub(r'\s*\([^)]*\)','',o['p']).split(' · ')[0])[0]  # audit 31 Dec run 35: the card cuts the price at " (", which left "Adults" / "Entry: adults" with no number (Kaiyodo, Joypolis, Nijigen no Mori)
    if o['p'].lower().startswith('no fee listed'): o['p']=''  # audit 27 Dec: 'No fee listed' is our note, not a price for the card
    if not o['im'] and i in PH: o['im'],o['cr0']='/discover/art/'+PH[i][0],'Photo: '+PH[i][1]+('' if 'Pexels' in PH[i][1] else ', via Wikimedia Commons')
    if not o['im'] and i in SC[city]['crop']: o['cr']=SC[city]['crop'][i]
    if bk and 'direct link' in bk['t']: bk=None  # says nothing about what it opens
    if p.get('bk')=='-' and p.get('g') in NOBOX_G or i in NOBOX_I: bk=None  # audit 27 Dec: the guide's line sells another product (Sumida Aquarium on Sanrio Puroland, an airport van on the Clock Tower)
    if bk:
        if bk['t']=="If you'd rather have the transport sorted": bk=dict(bk,t="If you'd rather have the transport sorted, there are drift ice tours from Sapporo.")
        _o=bk['opts'][OPT.get(i,0)];u=_o[1]
        if '/klook/' in u and bk['t'].endswith((' is',' are')): bk=dict(bk,t=bk['t']+' on Klook.')  # the sentence was cut where the guide had its link
        elif '/klook/' in u and not bk['t'].rstrip().endswith(('.','!','?',')')): bk=dict(bk,t=bk['t'].rstrip()+': '+_o[0]+', on Klook.')
        if i in BOXPRE: bk=dict(bk,t=BOXPRE[i]+' '+bk['t'])
        if i in BOXSUB: bk=dict(bk,t=bk['t'].replace(*BOXSUB[i]))
        o['b']=[bk['t'],u,LB.get(u.split('/')[-1]) or ('See hotels on Expedia' if '/expedia/' in u else 'See details on Klook')];USED[u.split('/')[-1]].append((i,bk['t']))
    return o
PH=json.load(open(R+'photos.json'))  # places without a photo in data.json: [file in art/, author + licence]
USED=collections.defaultdict(list)
FONT={'nagoya':'Zilla+Slab:wght@600','osaka':'Tilt+Neon','kyoto':'Shippori+Mincho:wght@600','tokyo':'Unbounded:wght@600','hokkaido':'Josefin+Sans:wght@300;400','fukuoka':'Yusei+Magic','okinawa':'Baloo+2:wght@700'}
HEAD='''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">%s<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="robots" content="index, follow">
<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="https://japanbystation.com/discover/%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:type" content="website"><meta property="og:url" content="https://japanbystation.com/discover/%s"><meta property="og:image" content="https://japanbystation.com/discover/art/og-%s.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/icons/favicon-96.png?v=2">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">'''
# never write the full GA id in a page here: build.py skips its own GA tag on pages that already contain it
# old Discover links (/discover/#/place/x, /discover/?r=osaka) must keep working: they open the full list app, or the city
ROUTE='''<script>(function(){var h=location.hash,s=location.search,r=(/[?&]r=([a-z]+)/.exec(s)||[])[1],u='';if(h.indexOf('#/')===0)u='all/'+s+h;else if(/^#(osaka|kyoto|tokyo|hokkaido|fukuoka|okinawa)$/.test(h))u=h.slice(1)+'/'+s;else if(r)u=/^(osaka|kyoto|tokyo|hokkaido|fukuoka|okinawa)$/.test(r)?r+'/'+s:'all/'+s;if(u){window['ga-disable-G-'+'G13XXKV55G']=true;document.documentElement.style.display='none';location.replace('/discover/'+u)}})()</script>'''
CLA='''<script>(function(){try{if(/[?&]team=1/.test(location.search)||localStorage.getItem("jbs_team"))return}catch(e){}(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","zj80uizxew")})();</script>'''
def head(t,ds,path,pic,pre=''): t,ds=esc(t),esc(ds);return HEAD%(pre,t,ds,path,t,ds,path,pic)
LAT='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 .,:?!\'&·-ラーメン大阪京都東北海道福岡沖縄'
import urllib.parse
def fonts(L): return '<link href="https://fonts.googleapis.com/css2?'+'&'.join('family='+f for f in L)+'&display=swap&text='+urllib.parse.quote(LAT)+'" rel="stylesheet">'
css=open(R+'base.css').read();js=open(R+'world.js').read();open(O+'w.css','w').write(css);open(O+'w.js','w').write(js)
ver=lambda f:hashlib.md5(open(f,'rb').read()).hexdigest()[:7]
def tag(h):
    i,x,y,hx,hy,hw,hh,t=h;w=len(t)*9.6+28
    return f'<g class="lm" data-i="{i}" tabindex="0" role="button" aria-label="{esc(t)}"><rect class="hit" x="{hx}" y="{hy}" width="{hw}" height="{hh}" rx="12" fill="#fff" fill-opacity="0"/><g class="tag"><path d="M{x-w/2+16} {y-34}h{w-32}a16 16 0 0 1 0 33h-{w/2-24:.1f}l-8 9l-8 -9h-{w/2-24:.1f}a16 16 0 0 1 0 -33z"/><text x="{x}" y="{y-11}" text-anchor="middle">{esc(t)}</text></g></g>'
for c in ORD:
    X=CITY[c];S=SC[c];P=[place(i,t,c) for i,t in W[c].items()];ids={p['i'] for p in P};miss=[h[0] for h in S['hot'] if h[0] not in ids];assert not miss,(c,miss)
    bad=[p['i'] for p in P if not p['im'] and 'cr' not in p];
    if bad: print(c,'no photo or drawing:',bad)
    data=dict(key=c,name=X['name'],w=S['w'],h=S['h'],places=P,hot=[[h[0],h[1],h[7]] for h in S['hot']],**{k:X[k] for k in('at','dusk','end','artbg','crop0','moods','sample')},trip=X.get('trip',0),sv=hashlib.md5((open(R+'make.py').read()+json.dumps([RL,open(R+'sheets.json').read() if os.path.exists(R+'sheets.json') else '',cnt.total(),open('site/discover/data.json').read()])).encode()).hexdigest()[:7]);assert all(i in ids for i in X['sample'])
    A=f'../art/{c}-';va=ver(O+f'art/{c}-day.webp');n=X['name'];w1='trip' if X.get('trip') else 'day'
    pg=head(f'{n}: what to do from morning to night · Discover Japan',f'Walk through {n} from morning to night, see what is good at each hour, keep the places you like and get your own {w1} plan.',c+'/',c)+fonts([FONT[c]])+f'''<link rel="stylesheet" href="../w.css?v={ver(O+'w.css')}"><link rel="preload" as="image" href="{A}day.webp?v={va}"></head><body class="{c}">
<header class="top"><a href="../">‹ All cities</a><span class="tr"><button class="shb" id="shc" type="button" aria-label="Share {n}"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 15V3M7.500 7.500L12 3l4.500 4.500M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/></svg></button><button class="dayb" id="dayb" type="button">My {w1}</button></span></header>
<main><section class="stage" aria-label="{n} through the day"><div class="sky" aria-hidden="true"><i class="s0"></i><i class="s1"></i><i class="s2"></i><i class="s3"></i><b class="orb" id="sun"></b><b class="orb moon" id="moon"></b></div>
<div class="ttl"><h1>{n}</h1><p id="mood"></p></div>
<div class="walk" id="walk" tabindex="0" aria-label="A drawing of {n}. Scroll sideways to walk."><div class="world" style="aspect-ratio:{S['w']}/{S['h']}"><img src="{A}day.webp?v={va}" alt="" width="{S['w']}" height="{S['h']}"><img class="nt" src="{A}night.webp?v={va}" alt="" width="{S['w']}" height="{S['h']}"><svg viewBox="0 0 {S['w']} {S['h']}" role="group">{S['live']}{''.join(tag(h) for h in S['hot'])}</svg></div></div>
<button class="ar l" type="button" aria-label="Walk left">‹</button><button class="ar r" type="button" aria-label="Walk right">›</button></section>
<div class="dial"><div class="in"><div class="row"><output id="clk" for="tm">13:00</output><label for="tm" id="cnt"></label></div><input type="range" id="tm" min="6" max="23.5" step="0.5" value="13" aria-label="Time of day"><div class="ends"><span>{X['end1']}</span><span>{X['end2']}</span></div></div></div>
<section class="sec" id="pick"><h2 id="ph2">Good right now</h2><p>Swipe right to keep a place, left to skip it. Move the time above and the cards change.</p><div class="deckw"><div class="deck" id="deck" aria-live="polite"></div><div class="side"><div class="acts"><button type="button" id="no">Skip</button><button type="button" class="yes" id="yes">Keep it</button><button type="button" class="un" id="un" hidden>Undo</button></div></div></div></section>
<section class="sec" id="day"><h2>Your {w1} in {n}</h2><p id="dsub"></p><div id="days"></div><div class="bar" id="dbar"></div></section>
<div style="padding:0 18px"><a class="shop" href="/shopping-guide/" data-ev="shop"><span>Shopping in {n} too? We checked what's really cheaper in Japan. Free lists.</span><span aria-hidden="true">›</span></a></div>
<section class="sec"><h2>More of Japan</h2><p>There are {cnt[c]} things to do in {n} in our full list, and five more cities to walk through.</p><div class="bar"><a class="btn" href="/discover/all/#/r/{c}">See all {cnt[c]} in {n}</a></div><details class="allp"><summary>The {len(P)} places in this walk</summary><ul>{''.join(f'<li><a href="{"/discover/place/"+p["i"]+"/" if STATIC(p["i"]) else "/discover/"+c+"/?see="+p["i"]}">{esc(p["n"])}</a></li>' for p in P)}</ul></details><div class="oth">{''.join(f'<a href="../{o}/" style="background-image:url(../art/{o}-door.webp)">{CITY[o]["name"]}</a>' for o in ORD if o!=c)}</div></section></main>
<footer><p>The order is only a suggestion. Go at your own pace, and check opening hours for your date.</p><p>Photo credits are on each place. City drawings by Japan by Station.</p><p>Some booking links pay us a small commission. It costs you nothing extra. © 2026 Japan by Station</p></footer>
<dialog id="dlg" aria-labelledby="dt"></dialog><div class="toast" id="toast" role="status"></div>
<script type="application/json" id="data">{json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')}</script><script src="../w.js?v={ver(O+'w.js')}"></script>{CLA}</body></html>'''
    os.makedirs(O+c,exist_ok=True);open(O+c+'/index.html','w').write(pg);print(c,len(P),'places',sum(1 for p in P if not p['im']),'drawn',len(pg)//1024,'KB')
# ONE standard for a place (Ling 26 Dec 11:34): block() makes the same thing for the pop-up sheet (site/discover/sh/<id>.json, read by world.js) and for a place on a multi-place page.
# Order: photo, name, area + time, Skip / Go here (only when a Reel really compares), text, second photo, more text, key points, [keep buttons], Want to know more?, Klook box, full guide.
# sheets.json (by place id) and reels.json override the text and photos: tx = three short paragraphs, ph = [[file or url, alt, credit], [..]]
SH=json.load(open(R+'sheets.json')) if os.path.exists(R+'sheets.json') else {}
RP={i:q for t in RL.values() if isinstance(t,dict) for r in t.values() for i,q in r['places'].items()}
def fig(f,e='',k=''):
    s=f[0] if f[0][0]=='/' or '//' in f[0] else '/discover/art/'+f[0]+'?v='+ver(O+'art/'+f[0]);cr=f[2] if f[2].lower().startswith(('photo','drawing')) or 'via Expedia' in f[2] else f[2] if 'Photo:' in f[2] else 'Photo: '+f[2]+('' if 'Wikimedia Commons' in f[2] or 'Pexels' in f[2] else ', via Wikimedia Commons')  # audit 27 Dec: a credit that already says "Photo:" or Wikimedia Commons is not wrapped again
    return f'<figure{k}><img src="{esc(s)}" alt="{esc(f[1])}"{e}><figcaption>{esc(cr)}</figcaption></figure>'
# hotels we can really link to, by city; HOT_AREA = places that need another town (or none: None)
HOT={'osaka':('Osaka','/go/expedia/osaka-hotels-by-budget'),'kyoto':('Kyoto','/go/expedia/kyoto-where-to-stay-first-trip'),'tokyo':('Tokyo','/go/expedia/tokyo-where-to-stay-first-trip'),'hokkaido':('Sapporo','/go/expedia/sapporo-where-to-stay-first-trip'),'fukuoka':('Fukuoka','/go/expedia/fukuoka-where-to-stay-first-trip'),'okinawa':('Naha','/go/expedia/naha-where-to-stay-do-you-need-a-car')}
HOT_AREA={'Otaru':('Otaru','/go/agoda/otaru-hotel'),'Hakodate':None,'Abashiri':None,'Noboribetsu':None,'Biei and Furano':None,'Asahikawa':None,'Arima':None,'Nagasaki':None,'Yufuin':None,'Beppu':None,'Takeo':None,'Nara':None}
def T(i,c): return W[c][i] if i in W[c] else (0,0,0,0,D[i].get('name') or D[i].get('n') or i,D[i].get('area') or '')
HOT_AREA['Utoro']=None  # audit 30 Dec run 31: the drift ice walk is about 400 km from Sapporo
for _z in ('Niseko','Sounkyo','Tomamu','Kinosaki','Koyasan','Kusatsu (Gunma)','Amanohashidate','Nikko','Yuzawa (Niigata)','Atami','Kawazu','Jigokudani','Lake Kawaguchi','Kawaguchiko','Himeji','Yoichi','Furano','Biei','Lake Akan','Kushiro','Matsumae','Onuma','Higashikawa','Yunokawa','Teshikaga'): HOT_AREA[_z]=None  # audit 28 Dec: hours from Sapporo (east Hokkaido, the Hakodate side, Asahidake): no Sapporo hotel box
def hotel(i,c): t_=T(i,c);z=(t_[5] if len(t_)>5 else '');h=HOT_AREA[z] if z in HOT_AREA else HOT.get(c);return h and (h[0],'https://japanbystation.com'+h[1])
SHOPPY={'food','town'}
def near(i,c):  # another place in the same part of town that can be booked
    t_=T(i,c);z=t_[5] if len(t_)>5 else '';L=[]
    for j in W[c]:
        if j==i: continue
        same=D[j].get('area')==D[i].get('area') or (z and len(W[c][j])>5 and W[c][j][5]==z)
        if same and (place(j,W[c][j],c).get('b') or ['','/expedia/'])[1].count('/go/klook/'): L.append(j)  # audit 29 Dec run 29: only a neighbour with its own ticket or tour; 'Also near here: Omiya Bonsai Village. Still need a place to stay in Tokyo?' said nothing about the neighbour
    return L[sum(map(ord,i))%len(L)] if L else None
def ended(x):  # drop a paragraph or list line about something that is over
    import re,datetime
    def f(m):
        for a in re.finditer(r'(?:[Uu]ntil|[–-])\s?(\d{1,2}) (January|February|March|April|May|June|July|August|September|October|November|December) (20\d\d)',re.sub('<.*?>','',m.group(0))):
            if datetime.datetime.strptime(' '.join(a.groups()),'%d %B %Y').date()<datetime.date.today(): 
                parts=re.split(r'(?<=[.!?])\s+(?=[A-Z<])',m.group(0));keep=[x_ for x_ in parts if a.group(0) not in re.sub('<.*?>','',x_)];o_=' '.join(keep);DROP.append(re.sub('<.*?>','',m.group(0)).strip()[:80])
                return o_ if len(parts)>2 and all(o_.count('<'+k_)==o_.count('</'+k_) for k_ in ('p','li','b','a')) else ''
        return m.group(0)
    return re.sub(r'<(p|li)\b[^>]*>(?:(?!</?\1\b).)*</\1>',f,x,flags=re.S)
NT=json.load(open(R+'notime.json'));LEFT=[]
def noclock(b):  # Ling 26 Dec 11:59: no 'do this at 12:45' lists
    import re
    n=NT.get(b['t']) or {};h=b['html']
    if n.get('hide'): return None
    if n.get('ol'):
        h=re.sub(r'<ol\b.*?</ol>','<ol class="st_">'+''.join(f'<li>{x}</li>' for x in n['ol'])+'</ol>',h,count=1,flags=re.S)
    for x_,y_ in NT['subs']:
        w_=x_.split(' ');h=re.sub(r'(?:\s|<[^>]*>)*'.join(map(re.escape,w_)),lambda m:y_,h)
    if not n.get('keep') and re.search(r'<li[^>]*>\s*<span>\s*\d{1,2}:\d\d',h):
        LEFT.append(b['t']);h=re.sub(r'(<li[^>]*>)\s*<span>[^<]*</span>\s*',r'\1',h).replace('<ol>','<ol class="st_">')
    return dict(b,t=n.get('t') or b['t'],html=h)
DROP=[];ST=collections.Counter()
_lk=open('affiliate/links.csv').read();STAYS={HOT[c][0]:(c,v['where-to-stay']) for c,v in json.load(open(R+'hotels.json')).items() if c in CITY and all(h['slug']+',' in _lk for h in v['where-to-stay']['hotels'])}
def strip(kind,i,c):
    h=hotel(i,c)
    if kind=='hotel' and h and h[0] in STAYS: k,v=STAYS[h[0]];return f'<a class="mid" href="/discover/{k}/where-to-stay/" data-w="mid-stay"><span><b>{esc(v["strip"][0])}</b> {esc(v["strip"][1])}</span><i aria-hidden="true">›</i></a>'
    if kind=='hotel' and h: return f'<a class="mid" href="{h[1]}" target="_blank" rel="sponsored nofollow noopener" data-b="{i}" data-w="mid-hotel"><span><b>Staying in {h[0]}?</b> Compare hotels by area and price for your dates.</span><i aria-hidden="true">›</i></a>'
    return f'<a class="mid" href="/shopping-guide/" data-w="mid-shop"><span><b>Shopping in Japan too?</b> We checked what\'s really cheaper there. The lists are free.</span><i aria-hidden="true">›</i></a>'
# Ling 29 Dec 23:57 (trial, one place first): a booking card on the first screen, right under the opening two paragraphs. What you get,
# 3 facts we checked ourselves, one button that names the product. Klook only, never a 0% product, no price, no rating or photo taken from Klook,
# no "paid link" line in the card. Keyed by place id; the usual box at the end stays. Clicks are counted apart (data-w="top").
TOPCARD={
 'niseko-united':{'h':'Rent your ski gear in Niseko','pts':['Skis or a snowboard, and ski wear too','Pick it up from 3 pm the day before you ski','With a Premium set, swap between skis and a snowboard for free'],'btn':'See gear rental on Klook','ey':'No need to fly with skis','u':'https://japanbystation.com/go/klook/niseko-first-ski-trip-from-new-chitose-2'},
 'tateyama-snow-wall':{'h':'2-day tour from Nagoya','pts':['The mountain transport tickets are arranged for you','The snow wall and the Alpine Route, plus the Kamikochi valley','One night in Hakuba, with an English and Chinese-speaking guide'],'btn':'See the snow wall tour on Klook'},
 'fukuoka-strawberry-picking':{'h':'Day tour from Fukuoka','pts':['No car needed to reach the farm','Strawberry picking, then Yanagawa and the Tosu outlet mall','About 10 hours, with a guide who speaks English and Chinese'],'btn':'See the strawberry tour on Klook'},
 # 30 Dec (Ling OK 00:10): 9 more, every line taken from our own booking line for that place. Tours and activities only (no 0% product, no passes).
 'blue-pond':{'h':'Day tour from Sapporo','pts':['From Sapporo and back, with no buses to work out in the snow','The Blue Pond when it is lit up','Ningle Terrace and the Shikisai-no-Oka snow fields on the same day'],'btn':'See the Blue Pond tour on Klook'},
 'ningle-terrace':{'h':'Later-start tour from Sapporo','pts':['No driving on snow','Ningle Terrace after dark','Shikisai-no-Oka and the Blue Pond lit up on the way'],'btn':'See the Furano tour on Klook'},
 'todaiji-kasuga':{'h':'Nara day tour from Osaka or Kyoto','pts':['Leaves from Osaka or Kyoto','A guide who knows where the deer gather','Todai-ji and Kasuga Taisha in one morning'],'btn':'See Nara day tours on Klook'},
 'tsukiji':{'h':'Tsukiji food walk with a guide','pts':['A guide picks the stalls for you','They explain what you are tasting','Check that the walk runs on a market day'],'btn':'See Tsukiji food walks on Klook'},
 'churaumi-aquarium':{'h':'Day bus tour from Naha','pts':['From Naha, without the long bus ride on your own','Stops at Churaumi Aquarium','Check the stop list and how long you get at the aquarium'],'btn':'See the day bus tour on Klook'},
 'yufuin':{'h':'Day tour from Fukuoka','pts':['From Fukuoka, with no trains and buses to plan','Yufuin is one of the stops','Check the stop list and how long you get in Yufuin'],'btn':'See Yufuin day tours on Klook'},
 'zamami-whale-watching':{'h':'Whale watching cruise from Naha','pts':['Leaves from Naha','Fits into half a day','Read the season dates and what the listing says about days with no whales or rough sea'],'btn':'See whale cruises on Klook'},
 'byodoin':{'h':'Matcha class in Uji','pts':['Grind or whisk your own matcha','With a host','Booked ahead for a set time'],'btn':'See matcha classes on Klook'},
 'moiwa':{'h':'Round-trip ropeway ticket','pts':['Covers the ropeway and the mini cable car, up and down','You swap the voucher at the counter'],'btn':'See the ropeway ticket on Klook'},
 'asahiyama-zoo':{'h':'Day tour from Sapporo','pts':['From Sapporo and back in one day, about 10 hours','The zoo first, then the Blue Pond or Ningle Terrace, depending on the route you pick','The guide speaks English and Chinese'],'btn':'See the zoo tour on Klook'},
}
def topcard(i,p):
    t=TOPCARD.get(i)
    u=(t or {}).get('u') or (p.get('b') or ['',''])[1]
    if not t or '/go/klook/' not in u: return ''
    return f'<div class="box tbk"><p class="ey">{esc(t.get("ey") or "Easiest way to do this")}</p><h3>{esc(t["h"])}</h3><ul>'+''.join(f'<li>{esc(x)}</li>' for x in t['pts'])+f'</ul><a class="btn f" href="{esc(u)}" target="_blank" rel="sponsored nofollow noopener" data-b="{i}" data-w="top">{esc(t["btn"])}</a></div>'
def block(i,c,q,sheet,mid=True):
    p=place(i,T(i,c),c);pl=json.load(open(O+f'pl/{i}.json'));s=SH.get(i) or {};tx=q.get('tx') or s.get('tx') or pl['sum'];tx=tx if i in XKEEP else [y_ for y_ in map(nox,tx) if y_.strip()];ph=list(q.get('ph') or s.get('ph') or [])
    if not ph and p['im']: ph=[[p['im'],p['n'],p['cr0'] or 'Photo']]
    if len(ph)<2 and i not in NOPH2: ph+=[[x['u'],x['a'],x['c']] for x in (pl.get('ph') or []) if _pk(x['u']) not in {_pk(y[0]) for y in ph}|{_pk(p['im'] or '')}][:2-len(ph)]
    main=fig(ph[0],'',' class="m"') if ph else '';h=esc(q.get('h') if not sheet and q.get('h') else (p['n'] if i in W.get(c,{}) else short(p['n'],i)));H=D[i].get('hl') or [];H=H if i in XKEEP else [y_ for y_ in H if 'Christmas' not in y_]
    bl=[pl[k] for k in (('about','how') if s.get('first')=='about' else ('how','about')) if pl.get(k) and k not in (s.get('hide') or [])];bl=[x for x in map(noclock,bl) if x];bl=bl if i in XKEEP else [dict(b,t=_re.sub(r',? and [^,:]*Christmas[^,:]*$','',b['t']),html=noxh(b['html'])) for b in bl];bl=[b for b in bl if 'Christmas' not in b['t']];bl=[dict(b,t=_re.sub(r'^(?:\d+\s*·|[A-F]\s*[.·])\s*(?=[A-Z])','',b['t']),html=b['html']+'</div>'*max(0,len(_re.findall(r'<div\b',b['html']))-b['html'].count('</div>'))) for b in bl];more=''.join((_re.sub(r'^(\s*<h[2-5][^>]*>)\s*\d+\s*[.·]\s*',r'\1',b["html"],count=1) if _re.match(r'\s*<h[2-5]',b["html"]) else f'<h3>{esc(b["t"])}</h3>{ended(b["html"])}') for b in bl)  # audit 27 Dec (W8): "Eight things to do in January, with the exit and the catch" above one place
    more=_re.sub(r'(<h[2-5][^>]*>)\s*\d{1,2}\.\s+(?=[A-Z])',r'\1',more)
    more=_re.sub(r'(<h[2-5][^>]*>)\s*[A-F]\s*[.·]\s+(?=[A-Z])',r'\1',more)  # audit 28 Dec: "B · Jozankei: a hot-spring valley", "A. The full day": the guide's option letter means nothing on one place  # audit 28 Dec: "3. Domyoji Tenmangu: 800 trees at eye level" is the guide's list number
    for _a,_b in TXFIX.get(i,()): more=more.replace(_a,_b)
    more=_re.sub(r'<div>(?:(?!</?div\b).)*?<a\b[^>]*href="https://www\.klook\.com/(?:(?!</?div\b).)*?</div>','',more,flags=_re.S)  # audit 1 Jan run 41: a guide's plain klook.com link (NIFREL's "Search NIFREL tickets on Klook") is not a tracked /go/ link; booking links on a place are our box only
    for _s in DROPP.get(i,()): more=_re.sub(r'<p>(?:(?!</p>).)*?'+_re.escape(_s)+r'(?:(?!</p>).)*?</p>','',more,flags=_re.S)
    more=_re.sub(r'<figure\b(?:(?!</figure>).)*?images\.pexels\.com(?:(?!</figure>).)*?</figure>',lambda m_:m_.group(0) if 'Photo' in m_.group(0) or '<figcaption>' not in m_.group(0) else m_.group(0).replace('</figcaption>',' Photo: Pexels</figcaption>'),more,flags=_re.S)  # audit 31 Dec run 36: a Pexels photo from the guide whose caption had no credit
    if i in NOFIG: more=_re.sub(r'<figure\b.*?</figure>','',more,flags=_re.S)
    more=_re.sub(r'<p>(?:(?!</p>).){0,200}:\s*</p>\s*(?=<h[2-5]|$)','',more,flags=_re.S)  # audit 28 Dec: a lead-in left hanging after the guide's own link was taken out ("Sleeping on the island is the other way to do it:")
    if p.get('b'): more=_re.sub(r'<div>(?:(?!</?div\b).)*?<a\b[^>]*href="'+_re.escape(p['b'][1])+r'"(?:(?!</?div\b).)*?</div>','',more,flags=_re.S)  # audit 28 Dec: the guide's own booking prompt right above our box with the same link (tsutenkaku)
    if not bl and p['tx'] and 'intro' not in (s.get('hide') or []) and p['tx'] not in tx and not repeats(p['tx'],' '.join(tx)+' '+' '.join(H)): more=f'<p>{esc(p["tx"])}</p>'
    if p['gk']: p['gk']=[[g[0],NT['best'].get(i,g[1]) if g[0]=='Best time' else g[1]] for g in p['gk']]
    if p['gk']: more='<dl class="gk">'+''.join(f'<dt>{g[0]}</dt><dd>{esc(g[1])}</dd>' for g in p['gk'])+'</dl>'+more
    if more and ph:  # audit 27 Dec: the details showed the top photo a second time (122 places); the credit moves up when the top one only said "credited in our guide"
        _u2=[_pk(x[0]) for x in ph[:2]]
        def _df(m):
            nonlocal main
            ks=[_pk(u) for u in _re.findall(r'<img[^>]+src="([^"]+)"',m.group(0))]
            if not ks or any(k not in _u2 for k in ks): return m.group(0)
            cap=_re.search(r'<figcaption>(.*?)</figcaption>',m.group(0),flags=_re.S);cr=html.unescape(_re.sub('<[^>]+>','',cap.group(1))).strip() if cap else '';cr=cr[cr.find('Photo:'):] if 'Photo:' in cr else ''
            which=_u2.index(ks[0]);vague='credited in our guide' in ph[which][2]
            if vague and (which or not cr): return m.group(0)
            if vague: main=_re.sub(r'<figcaption>.*?</figcaption>',lambda _:'<figcaption>'+esc(cr)+'</figcaption>',main,count=1,flags=_re.S)
            ST['same photo taken out of the details']+=1;return ''
        more=_re.sub(r'<figure\b.*?</figure>',_df,more,flags=_re.S)
    A=main+f'<h2{" id=dt" if sheet else ""}>{h}</h2><p class="mt">{esc(p["a"])} · {esc(p["v"])}</p>'
    if q.get('skip'): A+=f'<div class="sg"><p class="no"><b>Skip</b><span>{esc(q["skip"])}</span></p><p class="ok"><b>Go here</b>{esc(q["go"])}</p></div>'
    nb=None if p.get('b') or D[i].get('ty')=='stay' else near(i,c);endhotel=not p.get('b') and not nb and D[i].get('ty')!='stay' and hotel(i,c)
    long=sum(map(len,tx))>=520 or len(ph)>1 or not (p.get('b') or nb or endhotel);MS=strip('shop' if endhotel or D[i].get('ty') in SHOPPY or not hotel(i,c) else 'hotel',i,c) if long and mid and D[i].get('ty')!='stay' else ''  # a named hotel's page sells that hotel only; audit 1 Jan run 38: a place with no booking box, no bookable neighbour and no hotel box always gets the free shopping guide card (the SL steam train and Taiko no Yu pop-ups had nothing)
    A+=''.join(f'<p>{esc(x)}</p>' for x in tx[:2])+topcard(i,p)+(fig(ph[1],' loading="lazy"') if len(ph)>1 else '')+''.join(f'<p>{esc(x)}</p>' for x in tx[2:])+MS+('<ul>'+''.join(f'<li>{esc(x)}</li>' for x in H)+'</ul>' if H else '')
    Z=((f'<div class="more">{more}</div>' if sheet else f'<details data-i="{i}"><summary><span class="a">Tap for more details</span><span class="b">Hide details</span></summary>{more}</details>') if more else '')+(f'<div class="box"><p>{esc(p["b"][0])}</p><a class="btn f" href="{esc(p["b"][1])}" target="_blank" rel="sponsored nofollow noopener" data-b="{i}">{esc(p["b"][2])}</a></div>' if p.get('b') else '')
    if not p.get('b') and sheet:
        if nb: n_=place(nb,W[c][nb],c);Z+=f'<div class="box"><p><b>Also near here: {esc(n_["n"])}.</b> {esc(n_["b"][0])}</p><a class="btn f" href="{esc(n_["b"][1])}" target="_blank" rel="sponsored nofollow noopener" data-b="{nb}" data-w="near">{esc(n_["b"][2])}</a></div>'
        elif endhotel: Z+=f'<div class="box"><p><b>Staying the night in {endhotel[0]}?</b> Compare hotels by area and price for your dates, with the map open.</p><a class="btn f" href="{endhotel[1]}" target="_blank" rel="sponsored nofollow noopener" data-b="{i}" data-w="end-hotel">See {endhotel[0]} hotels</a></div>'
    ST['end: '+('own' if p.get('b') else 'nearby' if nb else 'hotel' if endhotel else 'none')]+=1;ST['mid: '+('hotel' if 'mid-hotel' in MS else 'shop' if MS else 'none')]+=1
    if sheet and D[i].get('g') and i not in NOGUIDE: Z+=f'<div class="bar gd"><a class="btn" href="/{GFIX.get(i,D[i]["g"])}">Read the full guide</a></div>'
    return A,Z,len(ph),bool(more),len(tx)
os.makedirs(O+'sh',exist_ok=True);ST.clear();N2=[]
for c in ORD:
    for i in W[c]:
        A_,Z_,np,m_,nt=block(i,c,{k:v for k,v in RP.get(i,{}).items()},True);open(O+f'sh/{i}.json','w').write(json.dumps({'a':A_,'z':Z_},ensure_ascii=False));ST[f'{np} photos']+=1;ST['more' if m_ else 'no more']+=1;ST[f'{nt} paragraphs']+=1
        if np<2: N2.append(i)
print('sheets',dict(ST));print('clock lists stripped by rule:',sorted(set(LEFT)));print('dropped, over:',DROP);print('under 2 photos:',' '.join(N2))
# one full page per multi-place Reel (reels.json): /discover/<city>/<slug>/
def reel(c,sl,r):
    UP='../' if c in ORD else '/discover/all/#/r/'+c;X=CITY[c];n=X['name'];w1='trip' if X.get('trip') else 'day';S='';ids=list(r['places']);one=len(ids)==1;walk=all(i in W[c] for i in ids);mids=1 if len(ids)>1 else 0
    for k_,(i,q) in enumerate(r['places'].items()):
        a_,z_=block(i,c,q,one,k_==mids)[:2]
        if one: a_=a_.replace('<h2 id=dt>','<h1>').replace('</h2>','</h1>',1)
        S+=f'<section class="rs" id="{i}">{a_}{z_}</section>'
    y=r.get('day');e=r.get('end');g=r.get('guide');F=''
    if y: F+=f"""<h2>{esc(y['h'])}</h2><p>{esc(y['tx'])}</p><ol>{''.join(f'<li><span>{esc(a)}</span>{esc(b)}</li>' for a,b in y['steps'])}</ol>"""
    F+='<div class="bar">'+(f'<button class="btn f" type="button" id="ka">{"Keep it for my "+w1 if one else f"Put all {len(ids)} in my {w1}"}</button>' if walk else '')+f'<a class="btn" href="{UP}">Look around {n}</a></div>'
    S+=f'<section class="rs" id="one-day">{F}</section>'
    if not e and not one and c in HOT: h=HOT[c];e=dict(t=f'Staying the night in {h[0]}? Compare hotels by area and price for your dates, with the map open.',u='https://japanbystation.com'+h[1],b=f'See {h[0]} hotels')
    S+='<section class="rs">'+(f"""<div class="box"><p>{esc(e['t'])}</p><a class="btn f" href="{esc(e['u'])}" target="_blank" rel="sponsored nofollow noopener" data-b="end">{esc(e['b'])}</a></div>""" if e else '')+('' if one and 'data-w="mid-shop"' in S else f"""<a class="shop" style="margin-top:20px" href="/shopping-guide/"><span>Shopping in {n} too? We checked what's really cheaper in Japan. Free lists.</span><span aria-hidden="true">›</span></a>""")+(f'<div class="bar" style="margin-top:20px"><a class="btn" href="{g[0]}">{esc(g[1])}</a></div>' if g and not one else '')+'</section>'
    toc='' if one else '<nav class="toc" aria-label="On this page">'+''.join(f'<a href="#{i}">{esc((q.get("h") or T(i,c)[4]).split(":")[0])}</a>' for i,q in r['places'].items())+('<a href="#one-day">One-day plan</a>' if y else '')+'</nav>'
    _tb=r.get('top');top='' if one else f'<h1>{esc(r["title"])}</h1><p class="in">{esc(r["intro"])}</p>'+(f'<div class="box" style="margin:14px 0 6px"><p>{esc(_tb["t"])}</p><a class="btn f" href="{esc(_tb["u"])}" target="_blank" rel="sponsored nofollow noopener" data-b="top">{esc(_tb["b"])}</a></div>' if _tb else '')+toc
    pg=head(r['title'],r['desc'],f'{c}/{sl}/',c if c in ORD else 'home').replace('content="index, follow"','content="noindex, follow"')+fonts([FONT[c]])+f"""<link rel="stylesheet" href="../../w.css?v={ver(O+'w.css')}"></head><body class="{c}"><header class="top"><a href="{UP}">‹ {n}</a>{f'<a class="dayb" href="../#day">My {w1}</a>' if walk else ''}</header><main class="rp{' one' if one else ''}">{top}{S}</main><footer><p>Check opening hours for your date.</p><p>Some booking links pay us a small commission. It costs you nothing extra. © 2026 Japan by Station</p></footer>
<script>(function(){{var K='{c}',L={json.dumps(ids)},R='{sl}',ev=function(n,p){{try{{p.region=K;p.item=R;p.transport_type='beacon';gtag('event',n,p)}}catch(e){{}}}},A=function(s){{return [].slice.call(document.querySelectorAll(s))}},ka=document.getElementById('ka');ev('world_dm_open',{{}});A('[data-b]').forEach(function(b){{b.onclick=function(){{ev('world_book',{{place:b.dataset.b,from:b.dataset.w||'reel'}})}}}});A('[data-w="mid-shop"]').forEach(function(b){{b.onclick=function(){{ev('world_shop',{{}})}}}});A('details').forEach(function(b){{b.ontoggle=function(){{if(b.open)ev('world_more',{{place:b.dataset.i,from:'reel'}})}}}});if(ka)ka.onclick=function(){{var k=[];try{{k=JSON.parse(localStorage.getItem('jbsDay_'+K)||'[]')}}catch(e){{}}L.forEach(function(i){{if(k.indexOf(i)<0)k.push(i)}});try{{localStorage.setItem('jbsDay_'+K,JSON.stringify(k))}}catch(e){{}}ev('world_keep',{{from:'reel'}});location.href='../#day'}}}})()</script>{CLA}</body></html>"""
    os.makedirs(O+f'{c}/{sl}',exist_ok=True);open(O+f'{c}/{sl}/index.html','w').write(pg);PG.append(f'{c}/{sl}/')
PG=[]
for c,t in RL.items():
    if c in CITY: [reel(c,k,r) for k,r in t.items()]
# multi-place pages made from the places themselves (pages.json), and single pages for places a DM opens that are not in the walk
LK=json.load(open(R+'dm_links.json'));DG=dict(LK['guides']);DK=dict(LK['keywords'])
for c,t in json.load(open(R+'pages.json')).items():
    if c in CITY:
        for k,r in t.items():
            reel(c,k,dict(title=r['title'],desc=r.get('desc') or r['intro'],intro=r['intro'],places=(r['places'] if isinstance(r['places'],dict) else {i:{} for i in r['places']}),**({'guide':['/'+r['guide'],'Read the full guide']} if r.get('guide') else {}),**({'end':r['end']} if r.get('end') else {}),**({'top':r['top']} if r.get('top') else {})))
            if r.get('guide'): DG.setdefault(r['guide'],f'{c}/{k}/')   # 30 Dec: a page may have its own text per place, an end box, and no guide (hokkaido/ski)
exec(open(R+'stay.py').read())  # hotel comparison pages (hotels.json)
exec(open(R+'special.py').read())  # unusual hotels, own page and look (special.json); noindex until live
MP=json.load(open('proto-discovery/tools/dm_discover_map.json'))['map'];IN={i:c for c in ORD for i in W[c]};solo=set()
for k,v in MP.items():
    i=v.get('place') if isinstance(v,dict) and v.get('ready') and v.get('reviewed') else None
    if not i or k in DK or v.get('guide') in DG or i not in D or D[i].get('hidden'): continue
    if i in IN: DK[k]=f'{IN[i]}/?see={i}'
    elif D[i].get('region') in CITY and os.path.exists(O+f'pl/{i}.json') and json.load(open(O+f'pl/{i}.json')).get('sum'): DK[k]=f'{D[i]["region"]}/{i}/';solo.add(i)
solo|={u.split('/')[1] for u in list(DG.values())+list(DK.values()) if u.count('/')==2 and u not in PG and u.split('/')[1] in D}
for p in d['places']:  # Ling 26 Dec 12:13: all old places first, new ones later
    i=p['id']
    if i in IN or p.get('hidden') or p.get('rest') or p.get('kind')=='foodgroup' or p.get('ty')=='station' or p.get('region') not in CITY: continue
    if os.path.exists(O+f'pl/{i}.json') and json.load(open(O+f'pl/{i}.json')).get('sum'): solo.add(i)
GONE={p['id']:p['region'] for p in d['places'] if p.get('hidden') and p.get('region') in CITY and p['id'] not in IN and p['id'] not in solo and not p.get('rest') and p.get('ty')!='station'}
json.dump({**{i:f'{c}/' for i,c in GONE.items()},**{i:f'{c}/?see={i}' for i,c in IN.items()},**{i:f"{D[i]['region']}/{i}/" for i in solo}},open(O+'to.json','w'),separators=(',',':'))
for i,c in GONE.items():  # the old page address stays alive and opens the city
    if os.path.isdir(O+f'{c}/{i}'): open(O+f'{c}/{i}/index.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, follow"><title>{esc(CITY[c]["name"])} · Discover Japan</title><link rel="canonical" href="https://japanbystation.com/discover/{c}/"><meta http-equiv="refresh" content="0; url=/discover/{c}/"><script>location.replace("/discover/{c}/")</script></head><body><p><a href="/discover/{c}/">Look around {esc(CITY[c]["name"])}</a></p></body></html>')
    if os.path.exists(O+f'sh/{i}.json'): os.remove(O+f'sh/{i}.json')
print('gone (hidden or over), old links open the city:',' '.join(sorted(GONE)))
for i in sorted(solo): p_=T(i,D[i]['region'])[4];reel(D[i]['region'],i,dict(title=p_,desc=(D[i].get('hook') or p_),places={i:{}}))
for u in list(DG.values())+list(DK.values()): assert not u or ('?see=' in u and u.split('=')[1] in IN) or u in PG,u
NP=[i for i in sorted(solo) if '<img' not in open(O+f"{D[i]['region']}/{i}/index.html").read()];print('clock lists stripped by rule (all):',sorted(set(LEFT)));print('single pages without a photo:',len(NP),' '.join(NP))
json.dump({'guides':DG,'keywords':DK},open(R+'dm_out.json','w'),indent=0,sort_keys=True);print('pages',len(PG),'single',len(solo),'| DM: guides',len(DG),'keywords',len(DK))
# door pictures: x, y, w, h in scene units
DR={'osaka':(1300,60,470,570,'night','#160f36','#3b1650'),'kyoto':(880,110,480,530,'day','#cfd6c0','#f6e2b4'),'tokyo':(620,30,520,610,'night','#1b0d5a','#c2307f'),'hokkaido':(660,150,480,490,'day','#b7d6ea','#f6fafc'),'fukuoka':(800,60,470,570,'night','#1a1626','#1a1626'),'okinawa':(560,150,500,610,'day','#4cc3ec','#b9f0f0')}
def door(c,box,t,c1,c2,f):
    x,y,w,h=box;im=Image.open(O+f'art/{c}-{t}.webp').convert('RGBA');k=im.width/SC[c]['w'];im=im.crop([int(v*k) for v in(x,y,x+w,y+h)]);a=[int(c1[i:i+2],16) for i in(1,3,5)];b=[int(c2[i:i+2],16) for i in(1,3,5)];bg=Image.new('RGB',(1,im.height));[bg.putpixel((0,q),tuple(int(a[j]+(b[j]-a[j])*min(1,q/im.height*1.5)) for j in range(3))) for q in range(im.height)];bg=bg.resize(im.size);bg.paste(im,(0,0),im);bg.thumbnail((900,1100));bg.save(O+f'art/{f}.webp',quality=74,method=6);print(f,bg.size,os.path.getsize(O+f'art/{f}.webp')//1024,'KB')
for c,v in DR.items(): door(c,v[:4],v[4],v[5],v[6],c+'-door')
door('kyoto',DR['kyoto'][:4],'night','#0c1130','#3a3560','kyoto-door-n');door('osaka',DR['osaka'][:4],'day','#5db4ea','#f9e8cd','osaka-door-d')
T=open(R+'doors.html').read()
_sp=json.load(open(R+'special.json'))  # Ling 28 Dec: one direct picture entry on Discover home, no extra choice page. Shows by itself once special.json is live and every hotel has its link
if os.environ.get('SPECIAL_PREVIEW') or (_sp['live'] and all(h['slug'] in _act for h in _sp['hotels'])):
    T=T.replace('<section class="find">',f"""<style>.bw{{position:relative;display:block;max-width:1384px;margin:8px auto 26px;width:calc(100% - 36px);aspect-ratio:4/5;max-height:560px;overflow:hidden;border-radius:16px;color:#fff;text-decoration:none}}.bw img{{width:100%;height:100%;object-fit:cover}}.bw:after{{content:"";position:absolute;inset:35% 0 0;background:linear-gradient(transparent,rgba(16,10,40,.9))}}.bw span{{position:absolute;z-index:1;left:22px;right:22px;bottom:22px;font-size:18px;line-height:1.45}}.bw b{{display:block;font:600 clamp(36px,10vw,58px)/1.1 "Shippori Mincho",serif;margin-bottom:8px}}@media(min-width:760px){{.bw{{aspect-ratio:21/9}}}}</style><a class="bw" href="/discover/special-stays/" onclick="try{{gtag('event','special_entry',{{from:'discover-home',transport_type:'beacon'}})}}catch(e){{}}"><img src="/discover/img/special/{_sp['cover'][0]}-{_sp['cover'][1]}.webp?v={ver(O+f"img/special/{_sp['cover'][0]}-{_sp['cover'][1]}.webp")}" alt="An open-air hot spring bath above the bay at sunset" loading="lazy"><span><b>{esc(_sp['h1'])}</b>Eight hotels in Japan where you stay for the water.</span></a><section class="find">""",1)
for c in ORD: T=T.replace('{{%s}}'%c,str(cnt[c])).replace('{{%s.line}}'%c,CITY[c]['line'])
open(O+'index.html','w').write((head('Discover Japan: walk into Osaka, Kyoto, Tokyo, Hokkaido, Fukuoka or Okinawa','Pick a city, walk through it from morning to night, keep what you like and get your own day plan. Every place checked one by one.','','home',ROUTE)+fonts(FONT.values())+T).replace('</body>',CLA+'</body>').replace('{{v}}',ver(O+'w.css')))
if not W['nagoya'] and os.path.isdir(O+'nagoya'):  # audit 27 Dec: /discover/nagoya/ was a 404 (pages only, no walk drawn yet): it opens the Nagoya list
    open(O+'nagoya/index.html','w').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, follow"><title>Nagoya · Discover Japan</title><meta http-equiv="refresh" content="0; url=/discover/all/#/r/nagoya"><script>location.replace("/discover/all/#/r/nagoya")</script></head><body><p><a href="/discover/all/#/r/nagoya">Things to do in Nagoya</a></p></body></html>')
print('\nbooking links by label:');[print(' ',LB.get(k) or 'DEFAULT',k,'|',v[0][1][:120],'|',','.join(i for i,_ in v)) for k,v in USED.items()]

print('\nin Discover but not in the walk yet:')
for c in ORD: L=[p['id'] for p in d['places'] if p.get('region')==c and p['id'] not in W[c] and not p.get('rest') and not p.get('hidden') and p.get('ty') not in('station','stay') and p.get('kind')!='foodgroup'];print(' ',c,len(L),' '.join(L))

# Hakodate as a full city (v2.3). Facts from our guides and the official pages named in src_url. Nothing typed from memory.
from avail_def import A, E
HM = "hakodate-morning-market-breakfast"; HK = "sapporo-to-hakodate-hokuto"; HC = "hokkaido-cherry-blossom-may-goryokaku-matsumae"
TRAM = "https://www.city.hakodate.hokkaido.jp/tram/value-ticket"
GT = "https://www.goryokaku-tower.co.jp/en/eventtopics/20261130-12470/"
KM = "https://hakodate-kanemori.com/topics/9577"
HN = []
def add(id, n, ty, g, why, intro, v, tags, al=(), hl=(), av=None, geo=None, t=None, tt=None, food=None):
    HN.append(dict(id=id, n=n, ty=ty, area="Hakodate", g=g, why=why, intro=intro, v=v, tags=list(tags), al=list(al), car=False, t=t, tt=tt, season="All year", hl=list(hl), av=av or A(src=g), geo=geo, food=food))

add("hakodate-station", "Hakodate Station", "station", HK,
    "3h29 from Sapporo at best on the Hokuto; the morning market is a minute away.",
    "JR Hakodate is where the Hokuto from Sapporo ends: 3 hours 29 minutes at best, ¥9,770 at the station or from ¥6,830 booked online, every seat reserved. The morning market is a minute's walk away, the tram stops outside, and the airport shuttle bus takes about 20 minutes to the station-front terminal.",
    "Transit", ["nocar", "transport"], al=["JR Hakodate", "Hakodate-ekimae"], t=209, tt="Hokuto 3h29 at best, ¥9,770",
    hl=["Sapporo → Hakodate: Hokuto 3h29 at best; ¥9,770, from ¥6,830 online (Eki-net)", "Last Hokuto back: 18:43, into Sapporo 22:41", "Airport shuttle bus to the station: about 20 minutes", "Hakodate Morning Market: 1 minute on foot"],
    av=A("station", status="verified", checked="2026-12-06", src=HK))
add("hakodate-tram", "Hakodate tram", "station", "hokkaido-cherry-blossom-may-goryokaku-matsumae",
    "The city's tram links the station, Goryokaku, Jujigai (for the ropeway and Bay area) and Yunokawa.",
    "Hakodate's trams are the easiest way round the city. You pay when you get off, by distance: from Hakodate-ekimae it's ¥250 to Jujigai, ¥270 to Goryokaku-koen-mae and ¥290 to Yunokawa (adults, fares from 1 December 2025). A one-day tram ticket is ¥800 for adults and ¥400 for children.",
    "Transit", ["nocar", "transport"], al=["Hakodate City Tram", "Hakodate streetcar", "shiden"],
    hl=["Station → Jujigai ¥250 · → Goryokaku-koen-mae ¥270 · → Yunokawa ¥290", "1-day tram ticket: ¥800 adults, ¥400 children", "24-hour smartphone ticket: ¥1,130", "Goryokaku-koen-mae stop: about 15 min on foot to the fort"],
    av=A("station", status="verified", checked="2026-12-17", src="hokkaido-cherry-blossom-may-goryokaku-matsumae", note="Fares from Hakodate City Transportation Bureau."), geo="hakodate-station")
add("ekini-market", "Ekini Market (squid fishing)", "food", HM,
    "Catch a live squid in the tank and have it cut into sashimi on the spot, 7:00–14:00.",
    "Ekini Market runs the morning market's live-squid pond: you dangle a line, hook a squid, and staff cut it into translucent sashimi straight away. Spear squid from January to May, Japanese flying squid from June to December; the price follows the day's market rate. The canteen upstairs, Nibankan (8:00–14:00), is the place to sit down with it.",
    "1 hour", ["nocar", "kids", "seafood", "breakfast", "indoor"], al=["Ekini", "squid fishing", "Nibankan"],
    hl=["Squid pond 7:00–14:00; price = the day's market rate", "Spear squid Jan–May, flying squid Jun–Dec", "Each catch comes with a ¥100–200 shopping coupon", "A 3.2 m colour-changing squid statue inside"],
    av=A(hours="Squid pond 7:00–14:00 · Nibankan 8:00–14:00", price="Market rate", status="partial", checked="2026-12-13", src=HM),
    food=dict(ja="えきに市場", cz=["seafood", "squid", "breakfast"], cuisine="Live squid sashimi", dishes="Squid you catch yourself, cut into sashimi", meals="bl", nbh="Hakodate Station", where="Hakodate Morning Market, next to the station", fam="Our guide: families enjoy watching a squid get caught and cut"))
add("donburi-yokocho", "Donburi Yokocho", "food", HM,
    "About twenty seafood-bowl counters under one roof, right on the station side of the market.",
    "A covered row of about twenty seafood-bowl restaurants on the station side of the morning market. It has its own lockers: 11 large ones (¥500) big enough for a suitcase and 22 small ones (¥300). Look for the 'Asaichan' recommended-shop sign and written prices.",
    "1 hour", ["nocar", "seafood", "breakfast", "indoor"], al=["Donburi Alley", "Donburiyokocho"],
    hl=["About 20 seafood-bowl restaurants", "Lockers: 11 large ¥500, 22 small ¥300", "Most counters open about 7:00–14:00"],
    av=A(hours="Most counters about 7:00–14:00", status="partial", checked="2026-12-13", src=HM, note="Each shop sets its own days off (most say 'irregular')."))
for (id, n, ja, dish, hrs, pr, pay, extra, fam) in [
    ("chamu", "Chamu (Donburi Yokocho)", "朝市の味処 茶夢", "Hakodate-don (uni, ikura, crab) ¥2,100; squid sashimi set ¥1,300", "7:00–14:00", "¥1,300–2,100", "Cash or PayPay only", "A 15-seat counter; each order comes with a small handmade side.", ""),
    ("umako-yasube", "Umako to Yasube (Donburi Yokocho)", "馬子とやすべ", "Ika-somen (squid cut like noodles); five-colour bowl with crab ¥2,800", "Published 6:00–15:00 are summer hours", "About ¥2,800", "", "47 seats with raised tatami and a first floor: the one for groups.", "Groups: 47 seats with raised tatami"),
    ("hakodate-bukkake", "Hakodate Bukkake (Donburi Yokocho)", "朝市食堂 函館ぶっかけ", "Daimyo-mori ¥2,970; black cod set ¥1,870; hokke sashimi ¥968", "7:00–14:00", "¥968–2,970", "Cards accepted", "Run by a seafood wholesaler; cooked breakfasts too.", ""),
    ("ikura-tei", "Ikura-tei (Donburi Yokocho)", "いくら亭", "Homemade salmon roe; ramen-and-bowl set ¥1,780", "7:00–14:00 in winter", "About ¥1,780", "", "The shop calls its ramen a hidden favourite.", "")]:
    add(id, n, "food", HM, dish.split(";")[0] + ".", f"{extra} {dish}. Hours {hrs}. Prices from the market's own shop pages.", "45 min", ["nocar", "seafood", "breakfast", "indoor"], al=[ja],
        hl=[dish, "Hours: " + hrs] + ([pay] if pay else []),
        av=A(hours=hrs, price=pr, status="partial", checked="2026-12-13", src=HM, note="Days off are 'irregular'."), geo="donburi-yokocho",
        food=dict(ja=ja, cz=["seafood", "seafood bowl", "kaisendon", "breakfast"] + (["ramen"] if id == "ikura-tei" else []) + (["squid"] if id == "umako-yasube" else []), cuisine="Seafood bowls", dishes=dish, meals="bl", nbh="Hakodate Station", where="Donburi Yokocho, Hakodate Morning Market", pay=pay, fam=fam))
add("goryokaku-tower", "Goryokaku Tower", "views", HC,
    "The only way to see the fort's star shape: a deck about 90 m up, 9:00–18:00.",
    "Goryokaku's five-pointed star only shows from above, and the tower beside the park is where you see it: the deck is about 90 m up. Adults pay ¥1,200 (¥1,500 from 1 April 2027). This winter the moat is lit with about 2,000 lights for Hoshi no Yume, from sunset to 19:00, and the tower's glass atrium is lit too. From Hakodate Station, take the tram to Goryokaku-koen-mae and walk about 15 minutes.",
    "1 hour", ["nocar", "photo", "indoor", "illumination", "views"], al=["Goryokaku observation tower"],
    hl=["Deck about 90 m up: the star shape of the fort", "Adults ¥1,200 (¥1,500 from 1 April 2027)", "9:00–18:00, tickets until 17:50", "Hoshi no Yume moat lights: 1 Dec–28 Feb, sunset to 19:00"],
    av=A(hours="9:00–18:00 (tickets until 17:50)", price="Adults ¥1,200 (¥1,500 from 1 Apr 2027)", status="verified", checked="2026-12-17", src=HC,
         events=[E("Hoshi no Yume moat illumination", "2026-12-01", "2027-02-28", "Sunset to 19:00, about 2,000 lights")]))
add("kanemori", "Kanemori Red Brick Warehouses", "sight", HK,
    "Hakodate's bay-side brick warehouses: shops, a beer hall and, in December, the Christmas Fantasy tree.",
    "Red-brick harbour warehouses on Hakodate Bay, now shops and the Hakodate Beer Hall. In December the Christmas Fantasy puts a huge tree on the water in front of them, with fireworks every evening at 18:00 until 25 December. The warehouses stay open through New Year, with shorter hours.",
    "1–2 hours", ["nocar", "shopping", "photo", "night", "romantic", "indoor"], al=["Red Brick Warehouses", "Kanemori Warehouse", "Bay area", "Hakodate Beer Hall"],
    hl=["Shops 9:30–19:00 (from 2 January 10:00–19:00)", "Christmas Fantasy: 1–25 Dec, fireworks 18:00", "Hakodate Beer Hall inside"],
    av=A(hours="Shops 9:30–19:00", price="Free to walk", status="verified", checked="2026-12-17", src=HK,
         events=[E("Hakodate Christmas Fantasy", "2026-12-01", "2026-12-25", "Fireworks every evening at 18:00")]))
add("hoshi-no-yume", "Goryokaku Hoshi no Yume illumination", "event", HC,
    "About 2,000 lights trace Goryokaku's star-shaped moat, sunset to 19:00, 1 Dec–28 Feb.",
    "Part of the new 'Hakodate Winter Lights', which joins the Hakodate Winter Festival, Yunokawa Winter Lights and Goryokaku's Hoshi no Yume. About 2,000 lights follow the moat in a five-pointed star, every day from sunset until 19:00. See it from the deck of Goryokaku Tower (open until 18:00) or walk the moat.",
    "1 hour", ["nocar", "free", "illumination", "photo", "night"], al=["Hoshi no Yume", "Hakodate Winter Lights"],
    hl=["1 Dec 2026–28 Feb 2027, sunset to 19:00", "About 2,000 lights around the moat", "Best from Goryokaku Tower's deck (to 18:00)"],
    av=A("event", open=[["2026-12-01", "2027-02-28"]], outside="closed", hours="Sunset to 19:00", price="Free", status="verified", checked="2026-12-17", src=HC), geo="goryokaku")

HOL_HK = {
 "goryokaku-tower": dict(src_url=GT, holnote="No 2026–27 New Year notice yet. Last New Year it stayed open and opened early, at 6:30, on 1 January for the first sunrise."),
 "kanemori": dict(src_url=KM, hol=["2026-12-28", "2027-01-05", KM], special=[["2026-12-30", "2026-12-31", "Shops 9:30–17:00"], ["2027-01-01", "2027-01-01", "Shops 10:00–17:00 · Beer Hall 11:00–20:00"]],
     holnote="Official: open every day over New Year, with shorter hours on 30 December–1 January."),
 "hakodate-tram": dict(na=True, src_url=TRAM), "hakodate-station": dict(na=True),
 "ekini-market": dict(holnote="Open all year, but each shop sets its own days off; no New Year schedule published."),
 "donburi-yokocho": dict(holnote="Each shop sets its own days off; no New Year schedule published."),
 "chamu": dict(holnote="'Irregular' days off; no New Year schedule found."), "umako-yasube": dict(holnote="'Irregular' days off; no New Year schedule found."),
 "hakodate-bukkake": dict(holnote="'Irregular' days off; no New Year schedule found."), "ikura-tei": dict(holnote="'Irregular' days off; no New Year schedule found."),
}
# What a visitor needs in Hakodate that our guides don't cover yet (reported, not filled with guesses)
GAPS_HK = [
 ("Motomachi", "No guide or record: the slopes, churches and old consulates. Needs a guide before it can be a place."),
 ("Yunokawa Onsen", "Only named as part of Hakodate Winter Lights; no baths, hotels or access in our guides."),
 ("Mount Hakodate night view", "Ropeway is in, but not the bus/walking alternatives or the best viewing spots."),
 ("Hakodate Bay area beyond Kanemori", "Bay-side walk, Hachiman-zaka and the Bay area food aren't covered."),
 ("Seafood outside the morning market", "No dinner restaurants yet (only market breakfast counters)."),
 ("Where to stay", "Guides only say 'station-area hotels'; no Bay area / Yunokawa comparison, no named hotels."),
 ("Hakodate Airport", "Only 'shuttle bus about 20 minutes'; no fares, timetable or airport page."),
 ("Lucky Pierrot / local chains", "Hakodate's local burger and curry chains aren't in any guide."),
]

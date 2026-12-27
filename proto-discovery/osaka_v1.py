# Discover Osaka v1 (17 Dec 2026). Every fact is copied from the guide named in g (its keyfacts or body, checked date in that guide).
# Restaurants come straight from the guides' structured picks (see region_build.py); this file holds sights, events, experiences and stations.
from avail_def import A, E
OS = []
def add(id, n, ty, area, g, why, intro, v, tags, al=(), car=False, t=None, tt=None, season="All year", hl=(), av=None, q=None, img=None):
    OS.append(dict(id=id, n=n, ty=ty, area=area, g=g, why=why, intro=intro, v=v, tags=list(tags), al=list(al), car=car, t=t, tt=tt, season=season, hl=list(hl), av=av or A(src=g), q=q, img=img))

C = "osaka-castle-inside-or-just-the-park"
add("osaka-castle", "Osaka Castle", "sight", "Osaka Castle", C,
    "An 8-floor museum in the keep, a 50 m open deck and Hideyoshi's buried wall; the park itself is free.",
    "The keep was rebuilt in 1931 in concrete and is a museum inside: armour and screens from Hideyoshi's era, a full-size Golden Tea Room and an open deck about 50 m up on the 8th floor. The same ticket opens the Toyotomi Stone Wall Museum (2025), where you go underground to see the castle wall the Tokugawa buried. Skip the ticket and the park and the outside of the keep are free, lit up after dark.",
    "1.5 hours", ["history", "views", "photo", "kids", "rainy", "free"], al=["Osaka Castle", "Osaka-jo", "Osakajo", "Main Tower", "Toyotomi Stone Wall Museum", "Nishinomaru Garden"],
    hl=["Main Tower ¥1,200 (high school/university ¥600, junior high and under free)", "9:00–18:00, last entry 17:30", "Closed 28 Dec–1 Jan (the park stays open)", "Park and keep outside free; light-up from sunset to 00:30", "Nishinomaru Garden ¥300, closed Mondays", "Cards, IC cards and QR payments accepted"],
    av=A(closed=[["2026-12-28", "2027-01-01"]], hours="9:00–18:00 (last entry 17:30)", price="¥1,200", status="verified", checked="2026-12-06", src=C, note="No bookings; online tickets from the castle's own site if you'd rather not queue."),
    q="大阪城天守閣")
L = "osaka-winter-lights-2026"
add("castle-illuminage", "Osaka Castle Illuminage", "event", "Osaka Castle", L,
    "The paid light show in Nishinomaru Garden below the keep, to 14 February 2027.",
    "A light show that fills Nishinomaru Garden, the lawn on the castle's west side, every night rain or not. Compact and in one garden, it's the easy lights evening with children.",
    "1 hour", ["illumination", "night", "kids", "winter", "photo"], al=["Illuminage", "Osaka Castle Illuminage"], season="20 Nov 2026 – 14 Feb 2027",
    hl=["20 Nov 2026 – 14 Feb 2027", "17:00–22:00 (lights to 21:30, last entry 21:00)", "Adults ¥2,000", "Gate tickets cash only; online priority tickets by card"],
    av=A("event", open=[["2026-11-20", "2027-02-14"]], outside="closed", hours="17:00–22:00 (last entry 21:00)", price="Adults ¥2,000", status="verified", checked="2026-12-06", src=L), q="西の丸庭園")
add("midosuji-lights", "Midosuji Illumination", "event", "Umeda", L,
    "About 4 km of lit ginkgo trees down Midosuji, from Umeda to Namba, free.",
    "The ginkgo trees along Midosuji are lit for about 4 km, from the Hanshin-mae crossing in Umeda down to Namba-Nishiguchi. Staying in Umeda? Start at the north end and walk to Yodoyabashi, where Nakanoshima's lights begin.",
    "1 hour", ["illumination", "night", "free", "winter", "romantic"], al=["Midosuji", "Midosuji Illumination"], season="3 Nov – 31 Dec 2026",
    hl=["3 Nov – 31 Dec 2026", "About 17:00–25:00", "Free"],
    av=A("event", open=[["2026-11-03", "2026-12-31"]], outside="closed", hours="About 17:00–25:00", price="Free", status="verified", checked="2026-12-06", src=L), q="御堂筋")
add("nakanoshima-lights", "Nakanoshima lights and projection mapping", "event", "Nakanoshima", L,
    "City Hall's 3D LED facade, a 150 m tunnel of lit trees, and mapping on the red-brick Central Public Hall.",
    "OSAKA Hikari no Renaissance on Nakanoshima: 3D LED mapping on Osaka City Hall, an about 150 m tunnel of lit zelkova trees on the riverside path, and projection mapping on the red-brick Central Public Hall's east front for 15 nights only. Only one evening before Christmas? Come here for the mapping, then walk a stretch of Midosuji.",
    "1–2 hours", ["illumination", "night", "free", "winter", "romantic", "photo"], al=["Nakanoshima", "Hikari no Renaissance", "Central Public Hall", "Osaka City Hall"], season="3 Nov – 31 Dec 2026",
    hl=["City Hall facade and light tunnel: 3 Nov–31 Dec, 17:00–25:00", "Projection mapping: 11–25 Dec, 17:30–21:30, about 10 min, last show 21:20", "Light Market by Naniwabashi Station: 11–25 Dec, 16:00–22:00", "Free"],
    av=A("event", open=[["2026-11-03", "2026-12-31"]], outside="closed", hours="17:00–25:00 (mapping 17:30–21:30, 11–25 Dec)", price="Free", status="verified", checked="2026-12-06", src=L,
         events=[E("Projection mapping on Central Public Hall", "2026-12-11", "2026-12-25", "17:30–21:30, last show 21:20")]), q="大阪市中央公会堂")
add("namba-hikari-tabi", "Namba Hikari Tabi", "event", "Namba", L,
    "About a million LEDs across Namba Parks, Namba CITY and Takashimaya, to 14 February.",
    "The 15th Namba Hikari Tabi spreads about one million LEDs across Namba Parks, Namba CITY, Namba Skyo, Parks-dori and Takashimaya Osaka. Namba Parks' roof gardens are the calm part, good with children.",
    "1 hour", ["illumination", "night", "free", "winter", "kids"], al=["Hikari Tabi", "Namba Parks lights"], season="13 Nov 2026 – 14 Feb 2027",
    hl=["13 Nov 2026 – 14 Feb 2027", "Generally 17:00–24:00", "Free", "Tsutenkaku is lit as a Christmas tree to 25 Dec"],
    av=A("event", open=[["2026-11-13", "2027-02-14"]], outside="closed", hours="Generally 17:00–24:00", price="Free", status="verified", checked="2026-12-06", src=L), q="なんばパークス")
add("umekita-lights", "Umekita lights", "event", "Umeda", L,
    "About 510,000 champagne-gold lights across Umekita Park and Grand Front Osaka.",
    "About 510,000 champagne-gold lights across Umekita Park and Grand Front Osaka by Osaka Station, with GRAND GREEN HOLIDAY on the park lawn in December: a heated clear dome and a tree.",
    "45 min", ["illumination", "night", "free", "winter"], al=["Umekita", "Umekita Park", "Grand Front Osaka"], season="To 28 Feb 2027",
    hl=["17:00–24:00 until 28 Feb 2027", "GRAND GREEN HOLIDAY 5–27 Dec", "Free"],
    av=A("event", open=[["2026-11-01", "2027-02-28"]], outside="unknown", hours="17:00–24:00", price="Free", status="partial", checked="2026-11-25", src="osaka-christmas-markets-2026", note="Start date isn't in our guide; end date is."), q="うめきた公園")
XM = "osaka-christmas-markets-2026"
add("tenshiba-xmas", "Christmas Market in Osaka Tenshiba", "event", "Tennoji", XM,
    "The biggest free Christmas market in Osaka, in Tennoji Park with Abeno Harukas behind it.",
    "Free entry, the most stalls and the lights with Abeno Harukas behind them. Glühwein from several huts, Hiroshima oysters at Berlin Haus, goulash in a bread bowl and a Santa House photo spot. Weekday afternoons are quietest; you can't reserve seats.",
    "1–2 hours", ["xmas", "food", "night", "free", "winter", "kids"], al=["Tenshiba", "Tennoji Park Christmas market"], season="20 Nov – 25 Dec 2026",
    hl=["20 Nov – 25 Dec 2026, Tennoji Park", "11:00–21:00 (to 21:30 from 19 Dec)", "Free entry · mug ¥1,000, hot drinks ¥100 cheaper in it", "Cash at many stalls; meal tickets by card at the information booth"],
    av=A("event", open=[["2026-11-20", "2026-12-25"]], outside="closed", hours="11:00–21:00 (to 21:30 from 19 Dec)", price="Free entry", status="verified", checked="2026-11-26", src=XM), q="天王寺公園 てんしば")
add("sky-xmas", "Wonder Christmas Marche, Umeda Sky Building", "event", "Umeda", XM,
    "Ten German-style huts under a 25 m LED tree with a story show every half hour.",
    "Ten huts at the foot of the Umeda Sky Building, from Glühwein & Wurst Haus to a stand baking 100 doughnut pretzels a day. The 25 m tree, about 130,000 LEDs, runs a 6-minute show on the hour and half hour from 17:00.",
    "1 hour", ["xmas", "food", "night", "free", "winter"], al=["Wonder Christmas Marche", "German Christmas Market Osaka"], season="13 Nov – 25 Dec 2026",
    hl=["13 Nov – 25 Dec 2026", "12:00–22:00 (to 22:30 on 18–25 Dec)", "Free entry; mug ¥900; passes ¥1,600–8,000", "Tree shows 17:00–21:30 every 30 min"],
    av=A("event", open=[["2026-11-13", "2026-12-25"]], outside="closed", hours="12:00–22:00 (to 22:30 on 18–25 Dec)", price="Free entry", status="verified", checked="2026-11-26", src=XM), q="梅田スカイビル")
S = "umeda-sky-building-from-osaka-station"
add("umeda-sky", "Umeda Sky Building (Kuchu Teien Observatory)", "views", "Umeda", S,
    "An open-air rooftop deck 11 minutes from Osaka Station; sunset then the lights, open to 22:30.",
    "The Floating Garden observatory sits on the roof between the building's two towers. In December be through the 3F entrance by about 16:30: do the indoor 40th floor while it's light, step out on the roof for the sunset, then stay for the city lights.",
    "1 hour", ["views", "night", "romantic", "photo"], al=["Umeda Sky", "Kuchu Teien", "Floating Garden", "Sky Building"],
    hl=["9:30–22:30, last entry 22:00 (to 23:00 on 24–25 Dec)", "Adults ¥2,000, ages 4–12 ¥500", "Osaka Amazing Pass: free 9:30–15:00, 10% off after", "From JR Osaka: 3F Renrakubashi gate → Central North exit → underground walkway"],
    av=A(hours="9:30–22:30 (last entry 22:00)", price="¥2,000", status="verified", checked="2026-12-17", src=S), q="梅田スカイビル")
K = "kaiyukan-dinner-after-the-aquarium"
add("kaiyukan", "Kaiyukan aquarium", "family", "Bay Area", K,
    "Osaka's big aquarium by the bay; open to 20:00, with 'night Kaiyukan' lighting from 17:00.",
    "Kaiyukan closes at 20:00 and so does the food court next door, so plan dinner: leave by about 19:30 and walk past the Ferris wheel to CHIKKO YOKOCHO by Osakako Station, or eat first and visit at night. Indoors, so it's the rainy-day pick.",
    "2–3 hours", ["kids", "animals", "rainy", "indoor", "night"], al=["Kaiyukan", "Osaka Aquarium", "Tempozan"], tt="About 23 min from Namba",
    hl=["Closes 20:00 (20:30 on 26–31 Dec)", "Night lighting 17:00–20:00, last entry 19:00", "Closed 13–14 January 2027", "Dinner after: CHIKKO YOKOCHO, 2 min from Osakako Station, Tue–Sat to 23:00"],
    av=A(closed=[["2027-01-13", "2027-01-14"]], hours="Closes 20:00 (20:30 on 26–31 Dec)", status="partial", checked="2026-12-09", src=K, note="Opening time and prices aren't in our guide yet."), q="海遊館")
add("chikko-yokocho", "CHIKKO YOKOCHO", "food", "Bay Area", K,
    "A food alley 2 minutes from Osakako Station: dinner after Kaiyukan, open to 23:00 Tue–Sat.",
    "When Kaiyukan and the Tempozan food court close at 20:00, walk 5 minutes past the Ferris wheel to this small food alley by Osakako Station.",
    "1 hour", ["food", "night", "kids"], al=["Chikko Yokocho"],
    hl=["Tue–Sat 17:00–23:00 (last order 22:30)", "Sun and holidays to 22:00 (last order 21:30)", "No Monday hours listed"],
    av=A(hours="17:00–23:00 (Sun to 22:00)", weekly=[[1, None, None]], status="verified", checked="2026-12-09", src=K), q="大阪港駅")
NF = "nifrel-two-hours"
add("nifrel", "NIFREL", "family", "Suita", NF,
    "Kaiyukan's sister 'living museum' at Expo City; 1–1.5 hours inside, calmer after 15:00.",
    "An aquarium-meets-zoo 'living museum' at Expo City in Suita. Plan at least two hours for the whole outing from Umeda, more from Namba; a weekday after 15:00 is calmest.",
    "1.5 hours", ["kids", "animals", "rainy", "indoor"], al=["NIFREL", "Nifrel", "Expo City"], tt="About an hour of trains round trip from Umeda",
    hl=["¥2,400 adults, ¥1,200 school kids, ¥700 from age 3", "Dec–Jan: weekdays 10:00–18:00, weekends 9:30–19:00", "Closed 19–20 January 2027", "Same-day re-entry until 1 hour before closing"],
    av=A(closed=[["2027-01-19", "2027-01-20"]], hours="Weekdays 10:00–18:00 · weekends 9:30–19:00", price="¥2,400 adults", status="verified", checked="2026-12-16", src=NF), q="ニフレル")
CN = "cup-noodles-museum-ikeda"
add("cup-noodles", "Cup Noodles Museum Osaka Ikeda", "family", "Ikeda", CN,
    "Free museum; make your own cup noodle for ¥500, no booking. Closed Tuesdays.",
    "Where instant ramen was invented. The museum is free; My CUPNOODLES Factory lets you design and fill your own cup for ¥500 with numbered tickets on the day. The 70-minute Chicken Ramen Factory workshop is booking only.",
    "Half day", ["kids", "rainy", "indoor", "food", "budget"], al=["Cup Noodles Museum", "Cupnoodles Museum", "Instant Ramen Museum", "Ikeda"], t=25, tt="Hankyu express to Ikeda ~20 min + 5 min walk",
    hl=["Free entry, 9:30–16:30 (last entry 15:30)", "Closed Tuesdays and over New Year", "My CUPNOODLES Factory ¥500, no booking", "Chicken Ramen Factory: booking only, ¥1,200 / ¥600"],
    av=A(weekly=[[2, None, None]], hours="9:30–16:30 (last entry 15:30)", price="Free · ¥500 cup", status="verified", checked="2026-11-23", src=CN, note="Closed over New Year; exact dates aren't in our guide."), q="カップヌードルミュージアム 大阪池田")
IT = "itami-sky-park-without-a-car"
add("itami-sky-park", "Itami Sky Park", "views", "Itami", IT,
    "A free 1.2 km park beside Osaka Airport's runway, ¥490 each way from Umeda without a car.",
    "Planes take off just over your head. Go out via Hotarugaike and the monorail to the free airport observation deck, then bus 25 to the park and back to Hankyu Itami: ¥1,180 for the whole loop from Umeda.",
    "2 hours", ["views", "kids", "free", "photo"], al=["Sky Park", "Itami Sky Park", "Osaka Airport deck"], t=29, tt="Hankyu to Itami 21 min + city bus 25, 8 min (¥490)",
    hl=["Free, 9:00–21:00 in winter", "Hankyu to Itami + bus 25: ¥490 each way", "Last bus 25 back: 22:03", "Taxi from Hankyu Itami about ¥1,100"],
    av=A(hours="9:00–21:00 (winter)", price="Free", status="verified", checked="2026-11-23", src=IT), q="伊丹スカイパーク")
HP = "hirakata-park-after-lunch-pass-or-pay-per-ride"
add("hirakata-park", "Hirakata Park", "family", "Hirakata", HP,
    "An old-school amusement park on the Keihan line; with small kids, pay per ride.",
    "Kids' rides are ¥300–600 each, so for an under-6 arriving after lunch, buy entry only and get ride tickets inside as you go. The free pass makes sense for school-age coaster fans or a 16:00 entry on a late night.",
    "Half day", ["kids", "night"], al=["Hirakata Park", "Hirapa"], tt="Keihan from Yodoyabashi 27 min, ¥400",
    hl=["Entry ¥2,000 adults, ¥1,200 children (¥100 less online)", "Free pass ¥3,400 (6+) / ¥2,100 (2–preschool)", "Night pass from 16:00 on late days", "Closed some days: check the calendar"],
    av=A(closed=[["2026-12-09", "2026-12-11"], ["2026-12-17", "2026-12-17"]], hours="10:00–17:00, to 20:00 or 21:00 on many December days", price="Entry ¥2,000", status="verified", checked="2026-12-08", src=HP, note="December hours vary by day."), q="ひらかたパーク")
MF = "minoh-falls-autumn-afternoon"
add("minoh-falls", "Minoh Falls", "nature", "Minoh", MF,
    "A 33 m waterfall at the top of a 2.7 km riverside path, 26 minutes from Umeda.",
    "Osaka's easiest escape to the forest: a paved riverside path climbs 40–50 minutes from Hankyu Minoh Station to the 33 m falls. Take the 13:00 train from Umeda and you're back before dark; on 24–27 December the falls are lit in Christmas colours. On the way, try momiji tempura, maple leaves fried in sweet batter.",
    "Half day", ["nature", "free", "walk", "photo", "daytrip"], al=["Minoh", "Mino", "Minoo", "Minoh Falls", "Minoh Park"], t=70, tt="Hankyu ~26 min + 40–50 min walk up",
    hl=["Hankyu Umeda → Minoh ~26 min, ¥280", "2.7 km paved path, 40–50 min uphill", "Free", "Christmas light-up 24–27 Dec, sunset to 21:00"],
    av=A(price="Free", status="partial", checked="2026-12-15", src=MF, events=[E("Christmas light-up", "2026-12-24", "2026-12-27", "Sunset to 21:00, free")]), q="箕面大滝")
KJ = "minoh-falls-to-katsuoji-walk-or-bus"
add("katsuoji", "Katsuo-ji", "sight", "Minoh", KJ,
    "The hillside temple of daruma dolls above Minoh; 80 minutes' walk from the falls, or bus 30.",
    "The 'temple of a thousand daruma' in the hills above Minoh. There's no bus between the falls and the temple: walk the Tokai Nature Trail (about 80 minutes) or come by bus 30 from Minoh-Kayano.",
    "1–2 hours", ["temple", "nature", "photo", "daytrip"], al=["Katsuoji", "Katsuo-ji Temple", "daruma temple"], tt="Midosuji Line to Minoh-Kayano + bus 30, ~20 min",
    hl=["¥500 adults", "8:00–17:00 weekdays, Saturdays to 18:00", "Bus 30 from Minoh-Kayano ¥800, cashless only; last bus back 17:05", "Trail from Minoh Falls about 80 min"],
    av=A(hours="8:00–17:00 (Sat to 18:00)", price="¥500", status="verified", checked="2026-11-25", src=KJ), q="勝尾寺")
SK = "settsukyo-half-day-from-osaka"
add("settsukyo", "Settsukyo valley", "nature", "Takatsuki", SK,
    "A gentle 3.1 km valley path to Shirataki falls, 35 minutes and ¥510 from Osaka Station.",
    "Take the bus to Tsukawaki, walk the 3.1 km valley path up to Shirataki falls, and catch the bus home from Kaminokuchi, where buses leave every few minutes. In winter, be on the bus by noon and you're back before the 16:50 sunset.",
    "Half day", ["nature", "walk", "free", "daytrip"], al=["Settsukyo", "Shirataki falls", "Takatsuki"], t=35, tt="JR to Takatsuki 15 min + city bus ~20 min (¥510)",
    hl=["JR Osaka → Takatsuki 15 min, ¥290; bus ¥220", "Valley path 3.1 km, gentle; park free", "Buses back from Kaminokuchi every 7–20 min on Saturday afternoons"],
    av=A(price="Free", status="partial", checked="2026-12-08", src=SK), q="摂津峡")
KW = "kishiwada-half-day-from-namba"
add("kishiwada-castle", "Kishiwada Castle and Danjiri Kaikan", "sight", "Kishiwada", KW,
    "A ¥300 castle and the danjiri float museum, 26 minutes from Namba.",
    "Ride the Airport Express to Kishiwada, see the castle at 10:00, cross the road to the Danjiri Kaikan for the town's famous festival floats (good on a rainy day), and walk back through Honmachi for lunch.",
    "Half day", ["history", "rainy", "daytrip"], al=["Kishiwada", "Kishiwada Castle", "Danjiri Kaikan"], tt="Nankai Airport Express from Namba 26 min, ¥540",
    hl=["Castle 10:00–17:00 (last entry 16:00), ¥300", "Danjiri Kaikan 10:00–17:00, ¥600", "Both closed Mondays (open on holidays) and 29 Dec–3 Jan", "Kishiwada Station 15 min walk; Takojizo 7 min"],
    av=A(closed=[["2026-12-29", "2027-01-03"]], weekly=[[1, None, None]], hours="10:00–17:00 (last entry 16:00)", price="¥300", status="verified", checked="2026-12-09", src=KW, note="Open on Monday holidays."), q="岸和田城")
SA = "sakai-watch-knife-making"
add("sakai-crafts", "Sakai Traditional Crafts Museum (knives)", "experience", "Sakai", SA,
    "Free knife-sharpening demo every Friday 13:30–15:00 and a shop of knives from 24 Sakai makers.",
    "Sakai has made Japan's chefs' knives for centuries. Go on a Friday for the free sharpening demonstration by a craftsman, no booking, then browse the shop of knives from 24 makers. Forge visits need booking 10–15 days ahead.",
    "2 hours", ["experience", "free", "shopping", "rainy", "daytrip"], al=["Sakai", "knife museum", "Sakai knives"], tt="Nankai from Namba 15 min + 16 min walk (¥290)",
    hl=["Free, 10:00–17:00", "Friday demo 13:30–15:00; weekend demos 11:00 and 13:00", "Closed third Tuesday and 29 Dec–3 Jan", "Forge visits: book 10–15 days ahead"],
    av=A(closed=[["2026-12-29", "2027-01-03"]], hours="10:00–17:00", price="Free", status="verified", checked="2026-11-23", src=SA, note="Also closed the third Tuesday of each month."), q="堺伝統産業会館")
U = "usj-tickets-what-to-book"
add("usj", "Universal Studios Japan", "family", "Bay Area", U,
    "Book the Studio Pass early and plan Super Nintendo World's timed entry; 12 min from Osaka Station.",
    "Prices rise as a date sells, so buy the Studio Pass early. Super Nintendo World needs a free timed-entry ticket from the official app after you enter (or with certain Express Passes), and it can run out on busy days. No re-entry.",
    "Full day", ["kids", "theme park"], al=["USJ", "Universal Studios", "Super Nintendo World", "Universal City"], t=12, tt="JR Yumesaki Line ~12 min, about ¥200",
    hl=["1-Day Studio Pass from ¥8,400", "Twilight Pass: entry from 15:00", "Super Nintendo World: timed entry in the app", "No re-entry"],
    av=A("experience", price="From ¥8,400", reserve="recommended", rnote="Buy early: each date's price can rise.", status="partial", checked="2026-12-06", src=U), q="ユニバーサル・スタジオ・ジャパン")
KM = "kuromon-market-osaka-worth-it"
add("kuromon", "Kuromon Market", "food", "Namba", KM,
    "About 150 shops on 580 m: go Monday to Saturday before noon, tuna first.",
    "Osaka's best-known food market. Come out of Exit 10 at about 9:00, start with tuna at Maguro no Entoki, walk the fish streets while the fishmongers are busy, and finish with New Dalny's ¥900 katsu curry. Many fishmongers close by 16:00–17:00 and on Sundays.",
    "1–2 hours", ["food", "market", "breakfast", "local"], al=["Kuromon", "Kuromon Ichiba", "Kuromon Market"],
    hl=["Most shops open 8:00–10:00, many fishmongers close 16:00–17:00", "Sundays and holidays: many shops closed", "Free rest area at the information centre, 9:00–18:00", "Busiest 26–31 December"],
    av=A(hours="Most shops from 8:00–10:00", weekly=[[0, None, None]], status="partial", checked="2026-12-14", src=KM, note="Each shop sets its own hours; 'closed Sundays' applies to many fishmongers, not all."), q="黒門市場")
LM = "osaka-local-markets"
add("kizu-market", "Kizu Wholesale Market", "food", "Namba", LM,
    "A working fish market one stop south of Namba: seafood bowls from 6:00, cash.",
    "Skip hotel breakfast once: take the subway one stop to Daikokucho and eat a seafood bowl at one of the small places around the market, then walk back toward Namba. Stalls want cash and there's no ATM inside.",
    "1 hour", ["food", "market", "breakfast", "local"], al=["Kizu", "Kizu Market", "Kizu Ichiba", "Daikokucho"],
    hl=["3 min from Daikokucho Exit 1", "Stalls from about 6:00, most shut by 11:00", "Closed Sundays, holidays, many Wednesdays and 1–4 Jan 2027", "Cash only"],
    av=A(closed=[["2027-01-01", "2027-01-04"]], weekly=[[0, None, None]], hours="About 6:00–11:00", status="verified", checked="2026-12-17", src=LM, note="Also closed public holidays and many Wednesdays (market calendar)."), q="木津卸売市場")
add("tsuruhashi", "Tsuruhashi Market and Koreatown", "food", "Tennoji", LM,
    "A market right outside Tsuruhashi Station, and Miyuki-dori Koreatown's 150 shops a short walk south.",
    "Where Osaka shops for kimchi and Korean food. The market starts right outside Tsuruhashi Station; Miyuki-dori Koreatown, about 150 shops, is a 10–15 minute walk south.",
    "1–2 hours", ["food", "market", "local", "shopping"], al=["Tsuruhashi", "Koreatown", "Miyuki-dori"],
    av=A(status="unverified", src=LM), q="鶴橋駅")
TJ = "tenma-tenjinbashisuji-local-guide"
add("tenjinbashisuji", "Tenjinbashisuji Shopping Street", "sight", "Tenma", TJ,
    "About 2.6 km of covered shopping street, said to be Japan's longest; one stop from Osaka Station.",
    "Osaka's local side: about 600 shops under one roof, counter sushi from about ¥100 a plate, butcher-counter croquettes, and the standing bars of Ura-Tenma north of JR Tenma after six. Cheaper, shorter-queue takoyaki than Dotonbori, too.",
    "2 hours", ["food", "local", "shopping", "rainy", "free"], al=["Tenjinbashisuji", "Tenma", "Temma", "Ura-Tenma", "Japan's longest shopping street"],
    hl=["About 2.6 km, about 600 shops, about 40 min end to end", "JR Temma, one stop from Osaka on the Loop Line", "Standing bars north of JR Tenma fill after 18:00", "Many small stalls prefer cash"],
    av=A(price="Free to walk", status="partial", checked="2026-12-16", src=TJ, note="A public street; each shop keeps its own hours."), q="天神橋筋商店街")
add("harukoma", "Harukoma (sushi)", "food", "Tenma", TJ,
    "The oldest sushi shop on Tenjinbashisuji: big pieces, plates from about ¥100. Closed Tuesdays.",
    "The sushi counter with the queue. Pieces are big and plates start at around ¥100; at the tables you write your order on a slip. Go mid-afternoon for the shortest line.",
    "45 min", ["food", "local", "budget"], al=["Harukoma"],
    hl=["Plates from about ¥100", "11:00–21:30, closed Tuesdays", "Shortest queue mid-afternoon"],
    av=A(hours="11:00–21:30", weekly=[[2, None, None]], status="verified", checked="2026-12-16", src=TJ), q="春駒 天神橋")
add("tenmangu", "Osaka Tenmangu Shrine", "sight", "Tenma", "new-year-in-osaka-2026-2027",
    "Tenma's shrine: the central New Year choice (about 500,000 visitors) and home of the Tenjin Matsuri.",
    "Osaka's central shrine for New Year, 5 minutes on foot from JR Osaka Tenmangu Station. In July it's the heart of the Tenjin Matsuri, one of Japan's biggest festivals.",
    "30 min", ["temple", "free", "newyear"], al=["Tenmangu", "Osaka Tenmangu", "Tenjin Matsuri"],
    hl=["JR Osakatemmangu 5 min, Minami-morimachi 3 min", "About 500,000 visitors over New Year", "Tenjin Matsuri: 24–25 July"],
    av=A(price="Free", status="partial", checked="2026-12-11", src="new-year-in-osaka-2026-2027"), q="大阪天満宮")
SH = "shinsekai-kushikatsu-where-to-eat"
add("tsutenkaku", "Tsutenkaku", "views", "Tennoji", SH,
    "Shinsekai's retro tower: deck to 21:45; lit as a Christmas tree until 25 December.",
    "The landmark tower of Shinsekai. Eat kushikatsu first, then go up after dinner: the observation deck is open until 21:45 with timed tickets.",
    "45 min", ["views", "night", "retro"], al=["Tsutenkaku", "Shinsekai"],
    hl=["Observation deck ¥1,500, to 21:45 (last entry 21:15)", "¥1,800 on 30 Dec–3 Jan; closes 19:00 on 31 Dec", "Christmas-tree lighting to 25 Dec"],
    av=A(hours="To 21:45 (last entry 21:15)", price="¥1,500", status="partial", checked="2026-12-06", src=SH), q="通天閣")
add("daruma-shinsekai", "Kushikatsu Daruma, Shinsekai main shop", "food", "Tennoji", SH,
    "The original kushikatsu counter: 12 seats, skewers ¥143–308, one dip in the shared sauce.",
    "The shop that made Shinsekai's battered skewers famous. Only 12 counter seats, so expect to wait. The rule: one dip per skewer in the shared sauce pot; scoop more with the free cabbage.",
    "45 min", ["food", "local", "retro"], al=["Daruma", "Kushikatsu Daruma"],
    hl=["Weekdays 11:00–22:30, weekends 10:30–22:30", "Skewers ¥143–308", "Cash only", "One dip per skewer"],
    av=A(hours="11:00–22:30 (weekends from 10:30)", price="Skewers ¥143–308", status="verified", checked="2026-12-06", src=SH), q="串かつだるま 新世界総本店")
add("yaekatsu", "Yaekatsu (Janjan Yokocho)", "food", "Tennoji", SH,
    "A long 49-seat kushikatsu counter on Janjan Yokocho, with doteyaki stew. Closed Thursdays.",
    "The Janjan Yokocho counter, 2 minutes from Dobutsuen-mae Exit 1. Order the doteyaki, beef tendon stewed in miso, alongside the skewers.",
    "45 min", ["food", "local", "retro"], al=["Yaekatsu", "Janjan Yokocho"],
    hl=["10:30–20:30, closed Thursdays", "49 counter seats", "Cash only"],
    av=A(hours="10:30–20:30", weekly=[[4, None, None]], status="verified", checked="2026-12-06", src=SH), q="ジャンジャン横丁")
J = "osaka-in-january-2027"
add("toka-ebisu", "Toka Ebisu at Imamiya Ebisu", "event", "Namba", J,
    "Osaka's own New Year festival for Ebisu, god of business, 9–11 January, open round the clock.",
    "More than a million people come over three days for lucky bamboo and charms; it runs day and night, and late evenings feel most like a local festival. Don't bring a suitcase.",
    "1 hour", ["festival", "newyear", "local", "free", "night"], al=["Toka Ebisu", "Imamiya Ebisu", "Ebessan"], season="9–11 Jan 2027",
    hl=["9–11 January 2027, open round the clock until 1:00 on the 12th", "Lucky bamboo handed out 7:00–1:00", "Hoekago parade: Saturday 9 January", "Charms cost extra; bring cash"],
    av=A("event", open=[["2027-01-09", "2027-01-11"]], outside="closed", hours="Round the clock", price="Free (charms extra)", status="verified", checked="2026-12-16", src=J), q="今宮戎神社")
add("tsurun-rink", "Tsurun Tsurun ice rink (Umekita)", "event", "Umeda", J,
    "A real-ice outdoor rink by Osaka Station, until 23 February.",
    "The real-ice rink on Grand Front Osaka's Umekita plaza. Children up to junior high skate for ¥1,500; pre-schoolers need an adult on the ice. It can close for weather.",
    "1 hour", ["kids", "winter", "snowplay"], al=["Tsurun Tsurun", "Umekita rink", "ice rink"], season="To 23 Feb 2027",
    hl=["Until 23 February 2027", "Weekdays 12:00–21:00 (11:00 until 5 Jan), weekends 11:00–21:00", "Last entry 20:30", "¥1,500 up to junior high"],
    av=A("event", open=[["2026-11-01", "2027-02-23"]], outside="unknown", hours="12:00–21:00 (weekends from 11:00)", status="partial", checked="2026-12-16", src=J, note="Start date and adult price aren't in our guide."), q="グランフロント大阪")
add("bunraku", "National Bunraku Theatre", "experience", "Namba", J,
    "Osaka's puppet theatre; the 18:45 January show is 80 minutes, ¥5,500, with a free English subtitle app.",
    "Bunraku, Osaka's classical puppet theatre. The New Year programme runs 3–24 January 2027; the evening show is short enough for a first try.",
    "1.5 hours", ["culture", "rainy", "indoor", "night"], al=["Bunraku", "National Bunraku Theatre"], season="3–24 Jan 2027",
    hl=["3–24 January 2027", "18:45 show: 80 min, ¥5,500", "Free English subtitle app"],
    av=A("event", open=[["2027-01-03", "2027-01-24"]], outside="unknown", price="¥5,500 (18:45 show)", reserve="recommended", status="verified", checked="2026-12-16", src=J), q="国立文楽劇場")
CB = "osaka-cherry-blossom-spots-by-station"
add("kema-sakura", "Kema Sakuranomiya Park", "nature", "Tenma", CB,
    "About 4,800 cherry trees along 4.2 km of the Okawa river, 2 minutes from JR Sakuranomiya.",
    "Osaka's long riverside cherry walk, where locals have their hanami picnics, beside the Mint. Full bloom in 2026 was 3 April.",
    "1–2 hours", ["sakura", "free", "walk", "plan-apr"], al=["Kema Sakuranomiya", "Sakuranomiya", "Okawa"], season="Blossom early April",
    hl=["About 4,800 trees, 4.2 km", "JR Sakuranomiya about 2 min", "Free", "2026 full bloom: 3 April"],
    av=A(price="Free", status="partial", checked="2026-12-14", src=CB), q="毛馬桜之宮公園")
add("mint-sakura", "Japan Mint cherry lane (Sakura no Torinuke)", "event", "Tenma", CB,
    "A week-long cherry lane of 331 trees and 140 varieties; free, but booked online.",
    "The Mint Bureau opens its roughly 560 m cherry lane for about a week in mid-April. Entry is free but you must book online; in 2026 applications opened three weeks before.",
    "1 hour", ["sakura", "free", "plan-apr"], al=["Mint", "Japan Mint", "Sakura no Torinuke", "Mint Bureau"], season="About a week in mid-April",
    hl=["2026: 9–15 April", "331 trees of 140 varieties", "Free, online booking needed", "Expect the 2027 notice around early March"],
    av=A("event", outside="unknown", price="Free (booking needed)", reserve="required", rnote="Book online when applications open (18 March in 2026).", status="partial", checked="2026-12-14", src=CB, note="2027 dates not announced yet."), q="造幣局 大阪")
add("expo-park", "Expo '70 Commemorative Park", "nature", "Suita", CB,
    "About 5,500 cherry trees around the Tower of the Sun.",
    "The park from Osaka's 1970 World Expo, with the Tower of the Sun at its heart and about 5,500 cherry trees of 12 varieties. NIFREL is next door at Expo City.",
    "2 hours", ["sakura", "nature", "kids", "plan-apr"], al=["Expo Park", "Expo '70", "Banpaku", "Tower of the Sun"],
    hl=["About 5,500 cherry trees", "Entry ¥450 (under-16s free)", "Open 9:30–17:00, last entry 16:30"],
    av=A(price="¥450", status="partial", checked="2026-12-14", src=CB), q="万博記念公園")
add("sumiyoshi", "Sumiyoshi Taisha", "sight", "Sumiyoshi", "new-year-in-osaka-2026-2027",
    "A big New Year shrine in south Osaka, open all through New Year's Eve night.",
    "A major Osaka shrine for hatsumode, the first visit of the year, open through New Year's Eve night.",
    "45 min", ["temple", "newyear", "free"], al=["Sumiyoshi", "Sumiyoshi Taisha", "Sumiyoshi Grand Shrine"],
    hl=["31 Dec 22:00 – 1 Jan 20:00 open", "2–3 Jan 6:00–19:00"],
    av=A(price="Free", status="partial", checked="2026-12-11", src="new-year-in-osaka-2026-2027", note="Only New Year hours are in our guide."), q="住吉大社")
WU = "osaka-winter-unique-things-to-book"
add("sumo-show", "Sumo show in Shinsekai", "experience", "Tennoji", WU,
    "Bouts between former wrestlers with an English explanation, and a chance to step into the ring.",
    "Osaka's official tournament is in March; the rest of the year, a sumo show is the way to see sumo up close: full bouts between former wrestlers, explained in English, and you can step into the ring yourself.",
    "1.5 hours", ["culture", "experience", "kids", "rainy", "indoor"], al=["Sumo", "sumo show"],
    hl=["From about US$41 on Klook (6 Dec 2026)", "Official tournament: March"],
    av=A("experience", reserve="required", rnote="Book a show time ahead.", status="partial", checked="2026-12-06", src=WU), q="新世界 大阪")
add("osaka-food-tour", "Osaka food tour (12 dishes, 2 drinks)", "experience", "Namba", WU,
    "A guided food night: 12 dishes and 2 drinks, 4.9/5 from 332 reviews, departures 12:00 and 17:30.",
    "Don't know what to order? A local guide walks you through 12 dishes and two drinks in a few hours. Free cancellation up to 24 hours before.",
    "3 hours", ["food", "experience", "night"], al=["food tour", "Osaka food tour"],
    hl=["Departures 12:00 and 17:30", "4.9/5 from 332 reviews", "Free cancellation 24 h before"],
    av=A("experience", reserve="required", rnote="Book a departure.", status="partial", checked="2026-12-06", src=WU), q="道頓堀")
DX = "namba-station-exit-for-dotonbori"
add("dotonbori", "Dotonbori", "sight", "Namba", DX,
    "The canal street at the heart of Namba, about 3 minutes from Osaka Metro Namba Exit 14.",
    "The canal street at the heart of Namba, busiest in the evening, with ramen until the small hours (Ramen Kio stays open to 2:30, later at weekends). Hozenji Yokocho, a lane just south, is the quieter side.",
    "1–2 hours", ["food", "night", "free", "photo"], al=["Dotonbori", "Ebisubashi", "Ebisubashi-suji"],
    hl=["Osaka Metro Namba Exit 14 (or 25): about 3 min on foot", "From Nankai Namba: about 370 m north up covered Ebisubashi-suji", "Step-free: Exit 15-B and the Namba HIPS lift"],
    av=A(price="Free to walk", status="partial", checked="2026-11-29", src=DX, note="A public street; each shop keeps its own hours."), q="道頓堀")
TN = "tennoji-station-which-exit"
add("abeno-harukas", "Abeno Harukas 300 observatory", "views", "Tennoji", TN,
    "The observatory on floors 58–60 above Tennoji Station, open to 22:00.",
    "The deck at the top of Abeno Harukas, right above Tennoji Station; the entrance is on the 16th floor. It pairs with Tennoji Park's Christmas market in December.",
    "1 hour", ["views", "night", "rainy", "indoor"], al=["Abeno Harukas", "Harukas 300", "Harukas"],
    hl=["9:00–22:00, last entry 21:30", "Adults ¥2,000", "Entrance on 16F"],
    av=A(hours="9:00–22:00 (last entry 21:30)", price="¥2,000", status="verified", checked="2026-12-07", src=TN), q="あべのハルカス")
add("tennoji-zoo", "Tennoji Zoo", "family", "Tennoji", TN,
    "A city zoo 5–10 minutes from Tennoji Station; ¥800, closed Mondays.",
    "Osaka's city zoo, with its Tenshiba gate 5–10 minutes from JR and Metro Tennoji.",
    "2 hours", ["kids", "animals"], al=["Tennoji Zoo", "Tennoji Dobutsuen"],
    hl=["9:30–17:00, entry until 16:00", "Adults ¥800", "Closed Mondays and 29 Dec–1 Jan"],
    av=A(closed=[["2026-12-29", "2027-01-01"]], weekly=[[1, None, None]], hours="9:30–17:00 (entry until 16:00)", price="¥800", status="verified", checked="2026-12-07", src=TN), q="天王寺動物園")
add("meoto-zenzai", "Meoto Zenzai (Hozenji Yokocho)", "food", "Namba", J,
    "Hot red-bean soup served in two small bowls, 10:00–22:00 every day, about ¥815.",
    "One order comes in two small bowls, the joke behind the name, 'husband and wife'. It sits in lantern-lit Hozenji Yokocho and is the warm stop on a cold night.",
    "20 min", ["food", "sweets", "night", "local"], al=["Meoto Zenzai", "Hozenji Yokocho"],
    hl=["10:00–22:00 every day", "About ¥815"],
    av=A(hours="10:00–22:00", price="About ¥815", status="verified", checked="2026-12-16", src=J), q="法善寺横丁")
KH = "kitahama-sunday-breakfast-by-the-river"
add("kitahama-river", "Kitahama riverside cafés", "food", "Kitahama", KH,
    "Sunday breakfast by the river: a bakery café at 8:00, riverside coffee at 9:00 and 11:00.",
    "Even on a Sunday, Kitahama wakes up early: a croissant at Pain KARATO at 8:00, then a second coffee on the river terraces at Embankment once it opens at 9:00. The castle is a 15-minute walk.",
    "1 hour", ["food", "breakfast", "coffee", "views"], al=["Kitahama", "Pain KARATO", "Embankment Coffee", "MOTO COFFEE"],
    hl=["Pain KARATO 8:00, morning set about ¥1,210", "Embankment Coffee 9:00, coffee from ¥700", "MOTO COFFEE 11:00", "Kitahama Exit 3"],
    av=A(hours="From 8:00 (Sundays too)", status="verified", checked="2026-12-01", src=KH), q="北浜駅")
# 19 Dec 2026 (daily Discover task, winter focus)
AO = "arima-onsen-day-bath-or-overnight"
add("arima-onsen", "Arima Onsen (Kin no Yu and ryokan day plans)", "onsen", "Arima Onsen", AO,
    "A hot-spring town about 70 minutes from Umeda: rust-brown 'gold' water at Kin no Yu from ¥650, or a ryokan lunch-and-bath day plan.",
    "Arima has two kinds of spring water: kinsen ('gold'), iron-rich and so brown it hides your feet, and ginsen ('silver'), clear. Kin no Yu, about 5 minutes' walk from Arima Onsen Station, is the gold-water public bath; Gin no Yu is the clear one. For a slower day, Hyoe Koyokaku's 'Hiru no Tamatebako' plan gives you lunch and its baths from 11:30 to 16:00 with no room, and you're back in Osaka for dinner.",
    "Half day", ["onsen", "daytrip", "winter", "rainy", "relax"], al=["Arima Onsen", "Arima", "Kin no Yu", "Gin no Yu", "Hyoe Koyokaku"],
    t=72, tt="Hankyu, subway and Kobe Electric from Osaka-umeda (¥1,050, 3 changes); direct bus from Hankyu Sanbangai about 75 min (¥1,400)",
    hl=["Kin no Yu: 8:00–22:00 (last entry 21:30), ¥650 weekdays / ¥800 weekends, holidays and New Year", "Kin no Yu closed 2nd and 4th Tuesdays and 1 Jan", "Gin no Yu: 9:00–21:00, ¥550 / ¥700, closed 1st and 3rd Tuesdays and 1 Jan; both baths ¥1,200", "Hyoe Koyokaku day plan ¥7,920 per person (2 at a table): lunch + baths 11:30–16:00, book by 15:00 the day before", "Last direct bus back to Umeda around 17:33 on weekdays; trains run later"],
    av=A(closed=[["2027-01-01", "2027-01-01"]], hours="Kin no Yu 8:00–22:00 (last entry 21:30)", price="Kin no Yu ¥650 (weekends ¥800)", status="verified", checked="2026-12-09", src=AO, note="Kin no Yu is closed on the 2nd and 4th Tuesdays, Gin no Yu on the 1st and 3rd."), q="金の湯")

# 20 Dec 2026 (daily Discover task, winter focus)
ND = "nara-deer-rules-crackers-bowing"
add("nara-deer", "Nara Park deer (and the winter deer call)", "nature", "Nara", ND,
    "1,687 wild deer that bow for a ¥200 cracker, 41 minutes from Namba; on set winter mornings a keeper's horn calls them out of the woods.",
    "Nara Park's sika deer are wild, protected animals, not a petting zoo. Buy one ¥200 pack of shika senbei in the park, put your bag and map away, and hand the crackers over one at a time the moment a deer bows; then show your empty hands and walk on. Winter falls outside the rut and the fawn season, so it's a calmer time for a first visit. On set winter mornings at 10:00 a keeper plays a horn on the Tobihino meadow and the deer come running out of the woods for acorns: free, about 20 minutes, no booking.",
    "Half day", ["animals", "nature", "daytrip", "kids", "free", "winter", "photo"], al=["Nara Park", "Nara deer", "shika senbei", "deer crackers", "Tobihino", "shika-yose", "deer calling"],
    t=41, tt="Kintetsu rapid express Osaka-Namba → Kintetsu-Nara about 41 min (¥680)",
    hl=["Shika senbei ¥200 for 10, sold at stalls across the park; feed one at a time", "Free deer calling (shika-yose) at Tobihino, 10:00, about 20 min: 10, 11, 17, 31 Jan and 7, 11, 14, 21, 23, 28 Feb 2027", "The park is open 24 hours; Todai-ji's Great Buddha Hall 8:00–17:00 Nov–Mar, ¥800, cash only", "From Kintetsu-Nara: Kofukuji about 5 min, Todai-ji about 15 min, Kasuga Taisha about 25 min on foot", "Winter nights: Wakakusa Yamayaki 23 Jan, 3,000 lanterns at Kasuga Taisha 3 Feb"],
    av=A(price="Free (crackers ¥200)", status="verified", checked="2026-12-02", src=ND, note="Deer calling goes ahead in rain, not in storms.",
         events=[E("Wakakusa Yamayaki (hill burning)", "2027-01-23", "2027-01-23", "Fireworks 18:15, hill lit 18:30"), E("Setsubun Mantoro, 3,000 lanterns at Kasuga Taisha", "2027-02-03", "2027-02-03", "From 18:00"), E("Nara Rurie blue light-up", "2027-02-08", "2027-02-14")]),
    q="奈良公園", img=("https://images.pexels.com/photos/30251265/pexels-photo-30251265.jpeg?auto=compress&cs=tinysrgb&w=900", "hero:nara-deer-rules-crackers-bowing"))
RK = "osaka-winter-drives-kobe-omihachiman-nara"
add("rokko-snow", "Rokkosan Snow Park", "family", "Mount Rokko", RK,
    "Real snow about an hour from Osaka: gentle slopes and a separate snow-play area for sledding and snowmen, 5 Dec – 7 Mar.",
    "Rokkosan Snow Park on Mount Rokko above Kobe has two gentle ski slopes and a separate snow-play area, so children and first-timers can sled and build a snowman without skis. The snow is mostly machine-made, and a warm, wet spell can shut the ski slopes (it happened in mid-December 2026), so check the park's site, which posts the slopes and roads at about 8:30 each morning. Without a car, a day tour from Osaka does the snow in the morning and Arima Onsen's hot springs after.",
    "Half day", ["snowplay", "kids", "winter", "daytrip", "nature"], al=["Rokkosan Snow Park", "Rokko Snow Park", "Mt Rokko Snow Park", "Mount Rokko snow"], season="5 Dec 2026 – 7 Mar 2027", car=True,
    tt="By car about 1 h from Osaka Station (48 km, toll road); by public transport train, bus, cable car and another bus",
    hl=["5 Dec 2026 – 7 Mar 2027", "Weekdays 9:00–17:00, weekends and holidays to 20:00", "Entry ¥2,800 from junior high age, ¥1,400 from age 3; sled rental ¥500", "Parking ¥1,500 a day, cash only; winter tyres or chains", "Day tour with Arima Onsen: 8:00–18:00, about 4½ h at the park, park entry extra"],
    av=A(open=[["2026-12-05", "2027-03-07"]], outside="closed", hours="9:00–17:00 (weekends and holidays to 20:00)", price="¥2,800 (age 3+ ¥1,400)", status="verified", checked="2026-12-17", src=RK, note="Warm, wet weather can close the ski slopes; the sledding area may stay open with less snow."),
    q="六甲山スノーパーク")
NS = "nada-sake-two-breweries-after-lunch"
add("nada-sake", "Nada sake brewery museums (Hakutsuru and Kiku-Masamune)", "experience", "Nada (Kobe)", NS,
    "Two free brewery museums with tastings, 10 minutes' walk apart, 29 minutes from Umeda: an indoor afternoon for a cold or wet day.",
    "Nada, on the Hanshin line between Osaka and Kobe, is one of Japan's best-known sake districts. Start at the Hakutsuru Sake Brewery Museum in a Taisho-era brewery (entry stops at 16:00): the old brewing steps with real tools and short videos, then a few free sakes on the ground floor. Walk 10 minutes east to Kiku-Masamune, rebuilt with beams from its 1659 brewery, for unpasteurised nama-genshu or sake soft serve, then take the direct train home from Uozaki.",
    "2–3 hours", ["experience", "food", "free", "rainy", "indoor", "daytrip", "culture"], al=["Nada", "Nada sake", "Hakutsuru", "Hakutsuru Sake Brewery Museum", "Kiku-Masamune", "Kobe Shushinkan", "Sumiyoshi"],
    t=29, tt="Hanshin Osaka-umeda → Sumiyoshi 29 min (¥320, change at Nishinomiya); back from Uozaki direct 25 min (¥300)",
    hl=["Both museums free, 9:30–16:30 (Hakutsuru last entry 16:00)", "Kiku-Masamune closed Tuesdays; Hakutsuru closed 28 Dec 2026 – 4 Jan 2027", "Be at Hanshin Sumiyoshi by 14:30 to fit both", "Kobe Shushinkan: free tasting 10:00–18:30; staff-led tour 16:30–17:30, ¥3,300, adults, book up to the same day", "No tasting if you're under 20 or driving"],
    av=A(closed=[["2026-12-28", "2027-01-04"]], hours="9:30–16:30 (Hakutsuru last entry 16:00)", price="Free", status="verified", checked="2026-12-09", src=NS, note="Kiku-Masamune is closed on Tuesdays (Wednesday if Tuesday is a holiday); the closing dates shown are Hakutsuru's."),
    q="白鶴酒造資料館", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/d/d6/A_Hakutsuru_Sake_Brewery_Museum_exhibit.jpg/1280px-A_Hakutsuru_Sake_Brewery_Museum_exhibit.jpg", "Photo: hslo, CC BY-SA 2.0, via Wikimedia Commons"))

# 21 Dec 2026 (daily Discover task, winter focus: 4 Osaka)
HM = "himeji-castle-and-garden-back-in-osaka-by-six"
add("himeji-castle", "Himeji Castle and Koko-en garden", "sight", "Himeji", HM,
    "Climb an original castle keep in your socks, then lunch in the walled gardens next door, and still be back in Osaka for an 18:00 dinner.",
    "Himeji Castle is an original keep, not a concrete rebuild: you take your shoes off and climb its steep wooden stairs in your socks, with no lifts. Allow about two hours from the gate to the end of the keep route. Koko-en, a set of walled Japanese gardens a few minutes west, adds a pond-and-maple walk and lunch at Kassui-ken, whose anago (conger eel) dishes are the local catch. Out of the keep later than about 14:45? Skip the garden and catch the train home.",
    "Most of a day", ["history", "daytrip", "photo", "garden", "culture"], al=["Himeji Castle", "Himeji-jo", "Himejijo", "Koko-en", "Kokoen", "Himeji"],
    t=62, tt="JR Special Rapid Osaka 9:06 → Himeji 10:08 (¥1,460, no reservation); back 16:41 → Osaka 17:43",
    hl=["Keep ¥2,500; with Koko-en ¥2,600 (garden alone ¥400)", "Keep last entry 16:00, Koko-en last entry 16:30", "Closed 29–30 December (castle and garden)", "Shoes off inside, steep narrow stairs, no lifts: bring thick socks", "Lunch at Kassui-ken inside Koko-en, anago from ¥1,680, last order 15:30"],
    av=A(closed=[["2026-12-29", "2026-12-30"]], hours="Keep last entry 16:00 · Koko-en last entry 16:30", price="¥2,500 (with Koko-en ¥2,600)", status="verified", checked="2026-12-10", src=HM, note="Visit times are our planning estimates; the keep has no lifts."),
    q="姫路城", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/6/65/Himeji_Castle%2C_November_2016_-02.jpg/1280px-Himeji_Castle%2C_November_2016_-02.jpg", "Photo: Martin Falbisoner, CC BY-SA 4.0, via Wikimedia Commons"))
RN = "mount-rokko-night-view-back-to-osaka"
add("rokko-night-view", "Mount Rokko night view (Rokko Garden Terrace)", "views", "Mount Rokko", RN,
    "Kobe and Osaka Bay lit up below you, with sunset before five in winter; ride the cable car up and be back in Umeda by about 20:30.",
    "Mount Rokko looks down on the whole bay, from Kobe to the Osaka plain. In winter the sun sets before five, so you can watch the sunset and the city lights come on and still be back in Osaka for dinner. Ride Hankyu to Rokko, a city bus to the cable car, the cable car up, then mountain bus 1 to Rokko Garden Terrace, where the viewpoints line the edge. Tenrandai, the terrace by the cable's top station that older guides send you to, is closed for construction this winter, and the mountain bus back decides when you leave.",
    "2–3 hours", ["views", "night", "winter", "daytrip", "romantic", "photo"], al=["Mount Rokko", "Mt Rokko", "Rokko", "Rokko Garden Terrace", "Rokko Shidare", "Rokko Cable", "Kobe night view"],
    tt="Hankyu Osaka-umeda → Rokko about 30 min (¥330), city bus to Rokko Cable-shita, cable car about 10 min, then mountain bus 1 to Garden Terrace",
    hl=["Last weekday bus from Garden Terrace 18:35; weekends and holidays to 11 Jan 20:45; from 12 Jan to 7 Mar 18:35 every day", "Sunset 16:49–16:58 in December: be at Garden Terrace by about 16:30", "Cable car ¥800 one way, ¥1,550 return; the Higashi-Rokko loop ticket (¥2,300) covers the cable both ways and bus 1", "Cable and mountain bus take cash or credit cards, not Suica/ICOCA", "Tenrandai is closed from 10 Dec 2026 until early July 2027"],
    av=A(price="Viewpoints free · cable ¥800 one way", status="verified", checked="2026-12-09", src=RN, note="The mountain bus, not the cable car, sets the last time down (weekdays 18:35)."),
    q="六甲ガーデンテラス", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/7/7d/Night_View_from_Mount_Rokko_2008-02.JPG/1280px-Night_View_from_Mount_Rokko_2008-02.JPG", "Photo: Mugu-shisai, CC BY-SA 3.0, via Wikimedia Commons"))
KK = "kobe-kitano-and-waterfront-in-one-day"
add("kobe-kitano", "Kobe Kitano and the harbour", "town", "Kobe", KK,
    "A downhill day in Kobe: the foreign merchants' houses on the hill, a long Kobe beef lunch, a Chinatown pork bun, then the harbour and Port Tower.",
    "Kobe slopes from the hills to the sea, so walk it in that order. Start in Kitano, about 15 minutes uphill from Sannomiya, where the brick-fronted Weathercock House was built around 1909 for a German trader. Walk down for a long Kobe beef lunch near Sannomiya, then on to Nankinmachi, Kobe's Chinatown, for pork buns from Roshoki, made there since 1915, and end at Kobe Port Tower and Meriken Park on the water. Each stop is about 15 minutes' walk from the last, and JR Kobe Station takes you home.",
    "Full day", ["daytrip", "history", "food", "views", "walk", "photo"], al=["Kobe", "Kitano", "Kitano Ijinkan", "Weathercock House", "Kazamidori no Yakata", "Nankinmachi", "Kobe Chinatown", "Kobe Port Tower", "Meriken Park"],
    t=22, tt="JR Osaka → Sannomiya 22 min (¥420) or Hankyu Osaka-umeda → Kobe-sannomiya 28 min (¥330); home from JR Kobe 25 min (¥460)",
    hl=["Weathercock House 9:00–17:00 (last entry 16:45), ¥500, ¥800 with Moegi House", "Weathercock House closed on the 3rd Tuesday of the month", "Roshoki pork buns: minimum 3, cash only, 10:00–18:30 or until sold out", "Kobe Port Tower ¥1,200 with the rooftop deck, open to 23:00", "Kitano's lanes are steep: with bad knees or a pushchair, do Chinatown and the harbour"],
    av=A(hours="Weathercock House 9:00–17:00 (last entry 16:45)", price="Weathercock House ¥500", status="verified", checked="2026-12-09", src=KK, note="Weathercock House is closed on the 3rd Tuesday of each month."),
    q="風見鶏の館", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/4/4b/Thomas_House_20150920.jpg/1280px-Thomas_House_20150920.jpg", "Photo: そらみみ (Soramimi), CC BY-SA 4.0, via Wikimedia Commons"))
TD = "nara-todaiji-kasuga-isuien-walking-loop"
add("todaiji-kasuga", "Todai-ji Great Buddha and Kasuga Taisha", "sight", "Nara", TD,
    "One walking loop from Kintetsu-Nara: the Great Buddha Hall, the free hillside veranda at Nigatsudo, then Kasuga Taisha's stone lanterns, about 4 hours with Isuien garden.",
    "Nara's big names fit one loop on foot. Start at Isuien, a quiet garden just west of Todai-ji, when it opens at 9:30, then the Daibutsuden, Todai-ji's huge wooden hall with the Great Buddha inside. Climb behind it to Nigatsudo, whose wooden veranda looks out over the city at any hour, and walk about 15 minutes south past the deer to Kasuga Taisha, where the paid inner area leads to corridors of hanging bronze lanterns. Have lunch at the shrine's teahouse and walk back down the main approach between rows of stone lanterns.",
    "About 4 hours", ["temple", "history", "daytrip", "walk", "culture", "photo", "animals"], al=["Todai-ji", "Todaiji", "Great Buddha", "Daibutsuden", "Daibutsu", "Kasuga Taisha", "Kasuga Grand Shrine", "Nigatsudo", "Isuien"],
    t=41, tt="Kintetsu Osaka-Namba → Kintetsu-Nara about 41 min (¥680)",
    hl=["Todai-ji Great Buddha Hall ¥800, cash only, 8:00–17:00 in winter", "Nigatsudo free, open 24 hours", "Kasuga Taisha 7:00–17:00, free; inner shrine ¥700, 9:00–16:00", "Isuien garden ¥1,200, closed Tuesdays", "New Year: Isuien closed 25 Dec – 8 Jan, Kasuga's inner shrine 20 Dec – 7 Jan"],
    av=A(hours="Daibutsuden 8:00–17:00 (winter)", price="Daibutsuden ¥800 (cash)", status="verified", checked="2026-12-16", src=TD, note="Isuien is closed 25 Dec – 8 Jan and Kasuga's inner shrine 20 Dec – 7 Jan; Todai-ji and Kasuga's main area stay open."),
    q="東大寺大仏殿", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/b/b5/Daibutsu-den_in_Todaiji_Nara01bs3200.jpg/1280px-Daibutsu-den_in_Todaiji_Nara01bs3200.jpg", "Photo: 663highland, CC BY 2.5, via Wikimedia Commons"))

# 22 Dec 2026 (daily Discover task, winter focus: 4 Osaka)
DT = "namba-station-exit-for-dotonbori"
add("tombori-cruise", "Tombori River Cruise (Dotonbori canal boat)", "experience", "Namba", DT,
    "Twenty minutes on the Dotonbori canal under nine bridges, with a guide, leaving every half hour from 11:00 to 21:00; 3 minutes from Namba Exit 14.",
    "The Tombori River Cruise is the slow way to see Dotonbori: a small boat with a guide glides about 20 minutes along the canal, under nine bridges, past the neon signs you'd otherwise only see from the crowded bridge. It leaves from Tazaemon Bridge, below the Don Quijote store, on the hour and half hour. Ride it as the signs come on, then walk a block south to Hozenji, the lantern-lit temple lane with its moss-covered Fudo statue.",
    "20 min (1–2 hours with Hozenji)", ["experience", "night", "photo", "kids", "boat"], al=["Tombori River Cruise", "Tombori cruise", "Dotonbori river cruise", "Dotonbori boat", "Tazaemon Bridge", "Hozenji"],
    hl=["About 20 minutes under nine bridges, with a guide", "Every 30 min, 11:00–21:00, from Tazaemon Bridge (below Don Quijote)", "Adults ¥2,000, students ¥1,000, primary-school children ¥500", "No boats 29 Dec 2026 – 3 Jan 2027; heavy rain or wind can stop them", "Osaka Metro Namba Exit 14, about 3 min on foot"],
    av=A("experience", closed=[["2026-12-29", "2027-01-03"]], hours="11:00–21:00, every 30 min", price="¥2,000 (students ¥1,000, children ¥500)", status="verified", checked="2026-12-17", src=DT, note="Heavy rain or strong wind can stop the boats."),
    q="太左衛門橋", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/e/ee/Dotonbori_river_cruise.JPG/1280px-Dotonbori_river_cruise.JPG", "hero:osaka-amazing-pass-worth-it"))
KY2 = "koyasan-day-trip-or-temple-stay"
add("koyasan", "Koyasan (Okunoin and a temple night)", "sight", "Koyasan", KY2,
    "A monastery town on a mountain two hours from Namba: walk Okunoin's cedar-and-lantern cemetery, then sleep in a temple, eat the monks' vegetarian dinner and join the 7:00 morning service.",
    "Koyasan is a town of temples on a mountain in Wakayama, about two hours from Namba by train and cable car. The walk everyone remembers is Okunoin: a path through tall cedars and old graves to the Torodo, the hall of lanterns in front of Kobo Daishi's mausoleum. A day trip covers it and the big halls, Kongobuji and the red Konpon Daito pagoda, in daylight. Stay one night in a temple and you add what day-trippers never see: a shojin vegetarian dinner at 17:30, Okunoin after dark and the 7:00 morning service.",
    "Full day or 1 night", ["temple", "daytrip", "culture", "winter", "quiet", "photo", "beyond"], al=["Koyasan", "Mount Koya", "Mt Koya", "Koya-san", "Okunoin", "Kongobuji", "Konpon Daito", "Danjo Garan", "temple stay", "shukubo", "Ekoin"],
    t=120, tt="Nankai Namba 07:14 → Hashimoto → Gokurakubashi → cable car → Koyasan 09:14 (¥1,430), then a bus into town",
    hl=["About 2 hours from Namba, ¥1,430 each way; last cable car down 20:45", "World Heritage ticket from Namba ¥3,980: return train, 2 days of Koyasan buses, hall discounts", "Kongobuji ¥1,000, Kondo and Konpon Daito ¥500 each, last entry 16:30; Okunoin Torodo 6:00–17:00", "Temple night: dinner 17:30, morning service 7:00 (Ekoin), two adults from about ¥26,400 with meals", "Cold up there in winter; snow can cut the Limited Express Koya"],
    av=A(hours="Halls 8:30–17:00 (last entry 16:30) · Okunoin Torodo 6:00–17:00", price="Kongobuji ¥1,000", status="verified", checked="2026-12-11", src=KY2, note="Kongobuji runs a special hall schedule 26 Dec 2026 – 4 Jan 2027; the Torodo also opens 0:00–about 2:00 on 1 January."),
    q="金剛峯寺", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/2/2d/Koyasan-Okunoin-sando.jpg/1280px-Koyasan-Okunoin-sando.jpg", "hero:koyasan-day-trip-or-temple-stay"))
WK = "wakayama-castle-and-kuroshio-market-without-a-car"
add("wakayama-castle", "Wakayama Castle and Kuroshio Market tuna show", "town", "Wakayama", WK,
    "A day out of Namba: watch a whole tuna cut up at Kuroshio Market at 12:30 and eat the otoro straight after, then climb Wakayama Castle in the afternoon light.",
    "Wakayama is an hour south of Namba on the Nankai line, and one hourly bus ties its two big sights together. Kuroshio Market is a big tuna-themed hall by the sea, where a whole tuna is cut up in front of you at 12:30 and 15:00, and a ¥1,200 set of otoro and chutoro from that very fish is sold straight after the show. Then ride back to Wakayama Castle, a white keep on a wooded hill, with a covered sloping bridge across the moat and a free garden below.",
    "Full day", ["daytrip", "history", "food", "kids", "photo"], al=["Wakayama Castle", "Wakayama-jo", "Kuroshio Market", "Kuroshio Ichiba", "Marina City", "Ohashi Roka", "Momijidani Garden", "Wakayama"],
    t=59, tt="Nankai limited express Southern Namba 09:10 → Wakayamashi 10:09 (¥970); back 17:30 → Namba 18:29; bus 42 hourly between the castle and the market (about 45 min)",
    hl=["Tuna-cutting show daily 12:30 and 15:00 (plus 11:00 weekends and holidays); otoro + chutoro set ¥1,200 right after", "Castle keep ¥410 (children ¥200, free on Saturdays), 9:00–17:30, last entry 17:00", "Ohashi Roka bridge and West Garden free, 9:00–17:00", "Keep closed 29–31 Dec; Kuroshio's year-end Big Fish Market 28 Dec – 3 Jan", "Bus 42 is hourly: market first, then the 13:56 bus back to the castle"],
    av=A(closed=[["2026-12-29", "2026-12-31"]], hours="Keep 9:00–17:30 (last entry 17:00) · market 10:00–17:00", price="Keep ¥410", status="verified", checked="2026-12-10", src=WK, note="Closing dates shown are the castle keep's; Kuroshio Market's hours vary by season."),
    q="和歌山城", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/5/52/Wakayama_Castle%2C_Tenshu_and_Ohashi-rouka.jpg/1280px-Wakayama_Castle%2C_Tenshu_and_Ohashi-rouka.jpg", "hero:wakayama-castle-and-kuroshio-market-without-a-car"))
OM = "omihachiman-canal-boat-half-day"
add("omihachiman-boat", "Omihachiman canal boat (Hachiman-bori)", "experience", "Omihachiman", OM,
    "A 30-minute boat between white-walled merchant storehouses on an old canal, then an Omi beef lunch: a quiet half day 35 minutes from Kyoto.",
    "Omihachiman is an old merchant town by Lake Biwa, and its canal, the Hachiman-bori, is lined with stone banks and white-walled storehouses. A boat takes you about 30 minutes along it, and the boatman points out the round stones on the banks, old pickling stones reused when locals saved the canal from being filled in. Afterwards walk Shinmachi-dori's row of merchant houses and have Omi beef for lunch. In winter the canal boat runs every day; most of the longer reed-bed boats don't.",
    "Half day", ["experience", "daytrip", "boat", "history", "quiet", "photo", "beyond"], al=["Omihachiman", "Omi-Hachiman", "Hachiman-bori", "Hachimanbori", "Shinmachi-dori", "Himure Hachimangu", "suigo boat", "Lake Biwa"],
    t=74, tt="JR Osaka 09:06 → Omihachiman 10:20 (change at Yasu, ¥1,520); from Kyoto direct 35 min (¥680); then bus about 8 min from the north exit, stand 6",
    hl=["Wa-den canal boat about 30 min, ¥1,500 (children ¥1,000), 10:00–16:00 every day; 2+ people without booking", "Hand-rowed Shinmachihama boat ¥1,300, booking only; Jan–Feb Fri–Sun", "Reed-bed suigo boats in winter: Biwako Kanko only, 10:30 and 13:30, ¥2,200", "Kubotaya Omi beef set from ¥2,700, closed Thursdays", "Boats stop in heavy rain or strong wind: the canal path is free"],
    av=A("experience", hours="Wa-den boat 10:00–16:00", price="¥1,500", status="verified", checked="2026-12-10", src=OM, note="Every boat here can be cancelled in heavy rain or strong wind."),
    q="八幡堀", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/1/18/Hachiman-bori_Canal_ac_%286%29.jpg/1280px-Hachiman-bori_Canal_ac_%286%29.jpg", "hero:omihachiman-canal-boat-half-day"))

# 23 Dec 2026 (daily Discover task, winter focus: 4 Osaka)
AK = "akashi-uonotana-at-2pm"
add("akashi-uonotana", "Akashi Uonotana fish market street", "food", "Akashi", AK,
    "A 400-year-old covered fish street where the midday catch lands while you're still on the train: charcoal-grilled conger eel, sea bream at a standing bar and akashiyaki, 37 minutes from Osaka.",
    "Uonotana is a roofed street of about 110 shops in Akashi, trading for some 400 years. Its clock is different from other fish markets: the local boats' catch is auctioned alive around 11:30 and goes straight onto the stalls, so the fish you see in the early afternoon was swimming that morning. Walk the arcade, buy a stick of charcoal-grilled anago (conger eel) from a fifth-generation shop, taste the day's fish at a standing bar, and finish with akashiyaki, soft egg dumplings with octopus dipped in warm broth.",
    "An afternoon", ["food", "market", "local", "daytrip", "beyond", "seafood"], al=["Uonotana", "Akashi Uonotana", "Uo no Tana", "Akashi fish market", "Akashi", "akashiyaki", "Hayaki", "Takoiso"],
    t=37, tt="JR Special Rapid Osaka → Akashi 37 min (¥960); from Sannomiya 15 min",
    hl=["About 110 shops under one roof, about 350 m long, 3 min from JR Akashi", "Midday catch auctioned about 11:30, on the stalls by early afternoon", "Hayaki charcoal anago 10:30–16:00 (closed Thursdays); Takoiso akashiyaki 10:00–19:00 daily, about ¥900", "Sit-down seafood lunches end around 14:00–15:00: be there by about 13:00 for one", "Shops can close early when they sell out; check New Year notices 28 Dec – 4 Jan"],
    av=A(hours="Shops roughly 10:00–19:00 (each its own hours)", price="Free to walk; akashiyaki about ¥900", status="verified", checked="2026-12-09", src=AK, note="Each shop keeps its own closing day (Hayaki Thu, Nonbee Sat, Mitsuboshi Sun, Shochiku Wed) and can close early when sold out."),
    q="魚の棚", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/4/4a/Uonotana_Market_by_jim212jim_in_Akashi%2C_Hyogo.jpg/1280px-Uonotana_Market_by_jim212jim_in_Akashi%2C_Hyogo.jpg", "Photo: jim212jim, CC BY 2.0, via Wikimedia Commons"))
TZ = "takarazuka-half-day-without-a-theatre-ticket"
add("takarazuka", "Takarazuka river town (Hanano-michi and the rooftop garden)", "town", "Takarazuka", TZ,
    "A slow half day 33 minutes from Umeda, no show ticket needed: the flower road to the Revue's Grand Theater, a 1964 egg sandwich, and a free grassy rooftop over the river.",
    "Takarazuka is a quiet river town at the end of the Hankyu line, home of the Takarazuka Revue. From the station, the Hanano-michi, a tree-lined 'flower road' with statues from Revue productions, leads about 430 m to the Grand Theater, where the Revue's museum and shops are worth a look even without a show. Have the egg sandwich at Le Mans, a local sandwich shop since 1964, then walk on to the Cultural Arts Center, whose free rooftop garden is a grassy hill looking over the Mukogawa River and the mountains, built where an old amusement park used to be.",
    "Half day", ["town", "walk", "culture", "free", "quiet", "daytrip"], al=["Takarazuka", "Takarazuka Revue", "Takarazuka Grand Theater", "Hanano-michi", "Hananomichi", "Le Mans", "Takarazuka City Cultural Arts Center", "Osamu Tezuka Manga Museum"],
    t=33, tt="Hankyu express Osaka-umeda → Takarazuka 33 min (¥290 IC), no change; back from Takarazuka-minamiguchi 30 min (¥290)",
    hl=["Hankyu from Umeda: 33 min, ¥290, no change", "Not on a Monday: the theatre, the arts center and the café are all closed", "Rooftop garden free, 10:00–18:00; Grand Theater 10:00–18:00", "Le Mans egg sandwich ¥896 to take away; cash or PayPay only", "Tezuka manga museum closed until 4 March 2027 (adults ¥900 from March)"],
    av=A(closed=[["2026-12-29", "2027-01-03"]], weekly=[[1, None, None]], hours="Rooftop garden 10:00–18:00", price="Free (rooftop garden)", status="verified", checked="2026-12-10", src=TZ, note="Closing dates shown are the arts center's; on Mondays the theatre, arts center and Le Mans café are closed."),
    q="宝塚大劇場", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/4/43/Takarazuka_grand_theater03s3200.jpg/1280px-Takarazuka_grand_theater03s3200.jpg", "Photo: 663highland, CC BY 2.5, via Wikimedia Commons"))
NM = "naramachi-at-4pm-still-worth-it"
add("naramachi", "Naramachi old merchant quarter (sake tasting and Gangoji)", "town", "Nara", NM,
    "After the deer, walk Nara's lattice-fronted old town: five sakes for ¥700 at a brewery shop, the World Heritage temple the town grew inside, then shops open until 19:00 and 20:00.",
    "Naramachi is the old merchant quarter just south of Nara Park, lanes of dark wooden houses with lattice fronts. It grew on the grounds of Gangoji, once a huge temple whose Gokurakudo hall is now a National Treasure, and many street names still come from it. Taste five sakes for ¥700 at the Harushika brewery shop, look into Gangoji and Koshi-no-Ie, a free recreated merchant house, then drift north through the lanes to craft and sake shops that stay open after the day-trippers leave.",
    "Late afternoon into dinner", ["town", "walk", "history", "culture", "temple", "quiet", "daytrip", "beyond"], al=["Naramachi", "Nara-machi", "Gangoji", "Gango-ji", "Harushika", "Koshi-no-Ie", "Nakagawa Masashichi", "Nara Izumi Yusai"],
    t=41, tt="Kintetsu Osaka-Namba → Kintetsu-Nara about 41 min (¥680), then about 15 min on foot to Gangoji",
    hl=["Harushika: five sakes ¥700, last order 16:30, closed Tuesdays", "Gangoji ¥700, last entry 16:30", "Koshi-no-Ie lattice house free to 17:00; closed Mondays and 26 Dec – 5 Jan", "Nakagawa Masashichi craft store to 19:00; Nara Izumi Yusai sake bar to 20:00 (closed Thursdays)", "Arriving at 4 p.m.? Do the tasting and Gangoji first"],
    av=A(hours="Gangoji and Harushika last entry 16:30 · shops to 19:00–20:00", price="Gangoji ¥700 · tasting ¥700", status="verified", checked="2026-12-02", src=NM, note="Closing days differ: Harushika Tue, Koshi-no-Ie Mon, Nara Izumi Yusai Thu; Koshi-no-Ie is closed 26 Dec – 5 Jan. Train time from our Todai-ji and Kasuga guide."),
    q="元興寺", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/5/58/Naramachii02n4592.jpg/1280px-Naramachii02n4592.jpg", "Photo: 663highland, CC BY 2.5, via Wikimedia Commons"))
AS = "asuka-four-hours-walk-bike-or-ebike"
add("asuka", "Asuka by bicycle (Ishibutai, the turtle stone, Asuka-dera)", "experience", "Asuka", AS,
    "Cycle quiet farm lanes through the story from before Nara: a painted tomb, a turtle-faced rock, a giant stone tomb you walk into and Japan's first big temple, in four hours from Osaka.",
    "Asuka is a farming village south of Nara that holds the story from before Nara: tombs, stones and Japan's first big temple. Its sights are spread over farmland rather than lined up on one street. Rent a bicycle by the station and ride the lanes: the Takamatsuzuka Mural Hall, where you see a closed tomb's famous wall paintings, Kameishi, a boulder carved with a turtle's face, Ishibutai, the huge stone chamber of a 7th-century tomb that you can step inside, and Asuka-dera, whose bronze Great Buddha still sits on the spot where it was placed at the founding. Lunch is a farm restaurant's ancient-grain rice set, or Asuka hot pot in winter.",
    "About 4 hours", ["experience", "bike", "history", "nature", "quiet", "daytrip", "beyond"], al=["Asuka", "Asuka village", "Asuka-mura", "Ishibutai", "Ishibutai Kofun", "Kameishi", "Asuka-dera", "Asukadera", "Takamatsuzuka", "Kitora"],
    t=43, tt="Kintetsu Osaka-Abenobashi 09:20 → Asuka 10:03 (¥850); back from Kashiharajingu-mae",
    hl=["Rental bicycle ¥1,200 a day (e-bike ¥1,700), cash only; drop it at the Kashihara branch for ¥200", "Ishibutai ¥500 (last entry 16:45), Asuka-dera ¥500, Takamatsuzuka Mural Hall ¥300", "About an hour of riding covers the main loop", "Rental shops may close in rain; the sights are outdoors", "Mural halls closed 29 Dec – 3 Jan and on 8 Feb 2027"],
    av=A("experience", hours="Bike rental 9:00–17:00 · sights to 16:30–17:00 in winter", price="Bicycle ¥1,200 (cash)", status="verified", checked="2026-12-10", src=AS, note="The rental shops may close in rain; Takamatsuzuka Mural Hall and Shijin no Yakata close 29 Dec – 3 Jan."),
    q="石舞台古墳", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/a/a6/Ishibutai-kofun_Asuka_Nara_pref03n4592.jpg/1280px-Ishibutai-kofun_Asuka_Nara_pref03n4592.jpg", "Photo: 663highland, CC BY 2.5, via Wikimedia Commons"))

# stations (no opening info)
# 22 Dec 2026 (website producer, DISCOVER FIRST: kinosaki-onsen-from-osaka-winter-crab)
KN = "kinosaki-onsen-from-osaka-winter-crab"
add("kinosaki-onsen", "Kinosaki Onsen: six bathhouses and winter crab", "onsen", "Kinosaki", KN,
    "Walk a willow-lined river town in a yukata from bath to bath, then eat snow crab: 2 h 44 from Osaka by one direct train.",
    "Kinosaki is a small hot-spring town on the Sea of Japan side, with willows and stone bridges along the Otani River and public bathhouses along its streets. You walk between them in a yukata and wooden sandals, and one day pass opens all of them. In winter it's crab season, from a quick crab bowl to a long crab lunch at an inn, and snow on the roofs if you're lucky. The Kounotori train from Osaka gets there in under three hours with no change, so it works as a long day trip, or as one night if you want the baths after dark.",
    "Full day or 1 night", ["onsen", "winter", "food", "daytrip", "photo", "romantic", "beyond"], al=["Kinosaki", "Kinosaki Onsen", "Kinosaki onsen", "Ichi-no-yu", "Gosho-no-yu", "Yumepa", "Kounotori", "Konotori"], season="Winter (crab season early November – end of March)",
    t=164, tt="Kounotori 1: Osaka 08:14 → Kinosaki Onsen 10:58, no change (¥5,940 reserved, each way); last direct train home 18:53 → Osaka 21:36",
    hl=["Six bathhouses open: ¥800 each, or the Yumepa day pass ¥1,500 (children ¥400 / ¥750)", "Each bathhouse closes on one weekday; Satono-yu is closed for long-term renovation", "Crab season early November to end of March, from a ¥1,100 bowl", "Bus instead: Zentan highway bus from Hankyu Sanbangai 1F, about 3.5 hours, ¥4,100", "Last direct train back to Osaka: 18:53"],
    av=A(hours="Bathhouses: each closes one weekday (see our guide)", price="Bath pass ¥1,500 · single bath ¥800", status="verified", checked="2026-12-21", src=KN, note="Train times are for Wednesday 13 January 2027 (Yahoo! Transit), in our guide."),
    q="城崎温泉", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/6/6f/Kinosaki_Onsen_Otani_River_2026-02_ac_%284%29.jpg/1280px-Kinosaki_Onsen_Otani_River_2026-02_ac_%284%29.jpg", "Photo: Asturio Cantabrio, CC BY-SA 4.0, via Wikimedia Commons"))

for sid, n, area, g, why, al, q in [
    ("st-osaka", "Osaka Station / Umeda", "Umeda", "osaka-station-vs-umeda", "JR Osaka and the Umeda stations around it: the north hub for Kyoto, Kobe and the airport buses.", ["Osaka Station", "Umeda", "Osaka-umeda"], "大阪駅"),
    ("st-namba", "Namba", "Namba", "namba-station-which-namba", "Four Namba stations in one area: Nankai for Kansai Airport, Kintetsu for Nara, the Midosuji subway.", ["Namba", "Nankai Namba", "Osaka-Namba"], "難波駅"),
    ("st-shinosaka", "Shin-Osaka", "Shin-Osaka", "shin-osaka-station-which-exit", "The Shinkansen station. Which gate for the Midosuji Line, and food and lockers: our guides.", ["Shin-Osaka", "Shinosaka"], "新大阪駅"),
    ("st-tennoji", "Tennoji", "Tennoji", "tennoji-station-which-exit", "The south hub: Abeno Harukas, Tennoji Park, Shinsekai, and the Haruka to Kansai Airport.", ["Tennoji", "Abeno", "Abeno Harukas"], "天王寺駅")]:
    add(sid.replace("st-", "") + "-station", n, "station", area, g, why, why, "Transit", ["transport"], al=al, av=A("station", src=g), q=q)

# 23 Dec 2026, second sprint run (daily Discover task, winter focus: 4 Osaka)
OF = "osaka-in-february-2027"
add("osaka-castle-plum", "Osaka Castle plum grove", "nature", "Osaka Castle", OF,
    "Look up through 1,245 plum trees of 105 kinds at the castle keep: a free grove below the east walls, best around mid-February.",
    "The plum grove sits below Osaka Castle's stone walls on the east side, so you look up through the branches at the tower. It has 1,245 trees of 105 kinds and, being part of the park, no ticket. The trees take turns: 57 early ones open in January, 970 mid-season trees flower from late January to about mid-February and 218 late ones carry on into March, so some are always bare or finished. Go in through the Aoyamon gate and turn left; everyone else turns right for the tower.",
    "About 1 hour", ["nature", "garden", "free", "photo", "plan-feb", "winter"], al=["Osaka Castle plum grove", "Osaka-jo plum grove", "Baien", "plum blossom", "ume", "Aoyamon"], season="Late January – March (safest mid-February)",
    t=9, tt="JR Osaka → Osakajokoen 9 min (¥180), then about 12 min on foot; Osaka Business Park about 9 min on foot",
    hl=["1,245 plum trees of 105 kinds, free", "57 early trees open in January, 970 mid-season trees late January to about mid-February, 218 late ones into March", "Go in by the Aoyamon gate and turn left", "Not one solid cloud like cherry: some trees are always bare or finished", "The castle's Main Tower is a separate ¥1,200"],
    av=A(price="Free", status="verified", checked="2026-12-17", src=OF, note="Flowering order from the park's own notes, in our February guide. On Sunday 28 February 2027 (Osaka Marathon) roads close about 7:15–16:35: our guide says not to plan the plum grove for that day."),
    q="大阪城梅林", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/9/9d/Plum_Grove_in_Osaka_Castle_Park_in_201503_008.JPG/1280px-Plum_Grove_in_Osaka_Castle_Park_in_201503_008.JPG", "Photo: Mc681, CC BY-SA 4.0, via Wikimedia Commons"))
AP = "osaka-amazing-pass-worth-it"
add("gozabune", "Osaka Castle Gozabune (golden boat on the moat)", "experience", "Osaka Castle", AP,
    "Ride a replica of Hideyoshi's golden boat for about 20 minutes round the castle's inner moat and see the huge stone walls from the water.",
    "The Gozabune is a replica of Toyotomi Hideyoshi's golden boat, the Houou-maru. It takes about 20 minutes to cruise Osaka Castle's inner moat, so you look up at the stone walls from water level, a view the park paths don't give you. Seats are limited and handed out as timed boarding passes at the ticket office by Gokurakubashi bridge, on the north side of the keep: get yours first and see the tower while you wait. The Osaka Amazing Pass covers it.",
    "About 20 min (plus waiting for your slot)", ["experience", "boat", "history", "kids", "photo"], al=["Gozabune", "Osaka-jo Gozabune", "Osaka Castle boat", "golden boat", "Gokurakubashi", "moat cruise"],
    hl=["About 20 minutes on the inner moat, 10:00–16:30 (tickets from 9:30)", "Adults ¥1,800, elementary and junior high ¥900, 65+ ¥1,200, preschoolers free", "Board by Gokurakubashi bridge, on the north side of the keep", "Seats are limited: swap your ticket or Osaka Amazing Pass for a timed boarding pass early; no phone bookings", "Closed 28 Dec – 3 Jan; may stop in stormy weather"],
    av=dict(A("experience", closed=[["2026-12-28", "2027-01-03"]], hours="10:00–16:30 (last departure 16:30)", price="¥1,800", status="verified", checked="2026-12-23", src=AP, note="Official pages read 23 Dec 2026: Osaka Convention & Tourism Bureau (osaka-info.jp) and the Osaka e-Pass facility page. ¥1,800 also in our Amazing Pass and Osaka Castle guides."), src_url="https://osaka-info.jp/en/spot/golden-wasen-osaka-castle-gozabune/"),
    q="大阪城天守閣", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/0/03/DCMI_(1115).jpg/1280px-DCMI_(1115).jpg", "Photo: William.q.trang, CC BY-SA 4.0, via Wikimedia Commons"))
LB = "lake-biwa-which-station-for-the-water"
add("michigan-cruise", "Michigan paddle steamer on Lake Biwa (Otsu)", "experience", "Otsu (Shiga)", LB,
    "Sail Japan's biggest lake for 90 minutes on a white paddle steamer with a red wheel, 3 minutes on foot from the station, under an hour from Osaka.",
    "The Michigan is a white paddle steamer with a red paddle wheel, the postcard of Otsu at the south end of Lake Biwa. In winter it makes one 90-minute trip from Otsu Port, 11:00 to 12:30, and the 4th-floor sky deck is free to use once you're aboard; meals on board are by reservation. Otsu Port is about 3 minutes on foot from Keihan Biwako-hamaotsu Station, so you're at the water almost as you leave the train. Check the date first: outside the New Year week it sails only on weekends and holidays.",
    "Half day (90-minute cruise)", ["experience", "boat", "nature", "views", "daytrip", "beyond"], al=["Michigan", "Michigan cruise", "Lake Biwa cruise", "Biwako Kisen", "Otsu Port", "Biwako-hamaotsu", "Lake Biwa"], season="Winter: weekends and holidays to 28 Feb 2027; daily 26 Dec – 3 Jan",
    t=54, tt="JR Special Rapid Osaka → Yamashina, Keihan Keishin Line → Biwako-hamaotsu: 54 min (¥1,120); from Kyoto Station 24 min (¥460)",
    hl=["90-minute cruise 11:00–12:30, ¥3,400", "Daily 26 December – 3 January; otherwise weekends and holidays only until 28 February", "On winter weekdays a smaller South Lake sightseeing boat runs twice a day instead", "Sky deck on the 4th floor free once aboard; meals by reservation", "Very windy days: sailings can change, so phone the port before you set off"],
    av=A("experience", hours="Winter cruise 11:00–12:30", price="¥3,400", status="verified", checked="2026-12-10", src=LB, note="No Michigan sailing on winter weekdays outside 26 Dec – 3 Jan. By car it's about 1 hour from Osaka (our winter drives guide)."),
    q="びわ湖浜大津駅", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/9/9e/Michigan_-_Lake_Biwa%2C_Japan_-_DSC06935.JPG/1280px-Michigan_-_Lake_Biwa%2C_Japan_-_DSC06935.JPG", "Photo: Daderot, CC0, via Wikimedia Commons"))
NW = "nara-in-winter-2026-2027"
add("wakakusa-yamayaki", "Wakakusa Yamayaki (Nara's hill on fire)", "event", "Nara", NW,
    "Fireworks, then about 300 firefighters set a whole grassy hill behind Nara Park alight: Saturday 23 January, free to watch, 36 minutes from Namba.",
    "On the fourth Saturday of January, Nara's volunteer fire corps sets fire to the dry grass on Wakakusa-yama, the bare hill behind Todai-ji. In the late afternoon a procession carries the sacred fire from Kasuga Taisha to the foot of the hill; at 18:15 big fireworks go up, and at 18:30 about 300 firefighters light the slope at a signal. The hill burns for about an hour. Watching from around Nara Park is free; a paid area sits at the foot of the hill.",
    "Evening (about 17:00–19:30)", ["festival", "night", "winter", "free", "photo", "culture", "daytrip", "beyond"], al=["Wakakusa Yamayaki", "Yamayaki", "Wakakusa-yama", "Mount Wakakusa", "Nara mountain burning", "hill burning"], season="Sat 23 Jan 2027",
    t=36, tt="Kintetsu rapid express Osaka-Namba → Kintetsu-Nara 36 min (¥680)",
    hl=["Saturday 23 January 2027: fireworks 18:15, fire 18:30 to about 19:30", "Free to watch from around Nara Park; paid area at the foot of the hill ¥2,000 early bird / ¥2,500 advance / ¥3,000 on the day", "Paid tickets must be printed at a convenience store in Japan before you arrive", "Roads round the park close to buses and taxis about 18:00–19:30: think about staying the night", "Bad weather: cancelled, not moved"],
    av=A("event", open=[["2027-01-23", "2027-01-23"]], outside="closed", hours="Fireworks 18:15 · fire 18:30–about 19:30", price="Free (paid area from ¥2,000)", status="verified", checked="2026-12-02", src=NW, note="Official programme in our Nara in winter guide; train time from our Osaka in January guide (checked 2026-12)."),
    q="若草山", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/2/22/110122_Wakakusayama_yamayaki.jpg/1280px-110122_Wakakusayama_yamayaki.jpg", "Photo: 名古屋太郎, CC BY-SA 4.0, via Wikimedia Commons"))

# 23 Dec 2026, third sprint run (daily Discover task, winter focus: 4 Osaka)
OF2 = "osaka-in-february-2027"
add("kobe-luminarie", "Kobe Luminarie (light festival for the 1995 earthquake)", "event", "Kobe", OF2,
    "Walk under Kobe's great arches of light, held every winter in memory of the 1995 earthquake: 29 January – 7 February, about 30 minutes from Osaka by JR.",
    "Kobe Luminarie began after the Great Hanshin earthquake of 1995, and the city still lights it every winter to remember the victims and pass the lessons on. Its arches and walls of light fill three places in central Kobe: Meriken Park on the waterfront, where part of the area is paid, plus Higashi-Yuenchi park and the old Foreign Settlement, which are free to walk. The lights are on from dusk to 21:30. Sunday 7 February is the one day it overlaps with the Chinatown festival next door: the festival by day, the lights after dark, and very crowded.",
    "Evening (1–2 hours)", ["illumination", "night", "winter", "photo", "free", "daytrip", "beyond"], al=["Kobe Luminarie", "Luminarie", "Kobe light festival", "Higashi-Yuenchi", "Kobe lights"], season="29 Jan – 7 Feb 2027",
    t=30, tt="JR Osaka → Motomachi about 30 min (¥420)",
    hl=["Friday 29 January – Sunday 7 February 2027, dusk to 21:30", "Free areas: Higashi-Yuenchi and the former Foreign Settlement; paid area in Meriken Park", "Paid area bought ahead: ¥500 weekdays, ¥750 weekends; on the day ¥1,000 weekdays, ¥1,500 weekends", "Sunday 7 February also has the Chinatown festival: packed", "Held in memory of the Great Hanshin earthquake of 1995"],
    av=dict(A("event", open=[["2027-01-29", "2027-02-07"]], outside="closed", hours="Dusk to 21:30", price="Free areas · paid area from ¥500 (advance)", status="verified", checked="2026-12-23", src=OF2, note="Dates, venues and paid-area prices read on the City of Kobe's Luminarie page on 23 Dec 2026; hours and the train from our Osaka in February guide (checked 2026-12)."), src_url="https://www.city.kobe.lg.jp/a64051/284690987078.html"),
    q="東遊園地", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/8/8f/Kobe_Luminarie_%2839368139811%29.jpg/1280px-Kobe_Luminarie_%2839368139811%29.jpg", "Photo: kimubert, CC BY 2.0, via Wikimedia Commons"))
NW2 = "nara-in-winter-2026-2027"
add("kasuga-mantoro", "Setsubun Mantoro: 3,000 lanterns lit at Kasuga Taisha (Nara)", "event", "Nara", NW2,
    "One night a winter, every one of Kasuga Taisha's 3,000 stone and bronze lanterns is lit: Setsubun, 3 February, from 18:00, free to the grounds, 36 minutes from Namba.",
    "Kasuga Taisha, the shrine in the woods behind Nara Park, has about 2,000 stone lanterns along its paths and about 1,000 bronze lanterns hanging in its corridors, all gifts from worshippers over the centuries. They are all lit only twice a year, and the winter night is Setsubun, 3 February. Dance offerings start at about 17:30, the lanterns are up by 18:00 and the gates close around 20:30. The grounds are free; the inner area costs ¥700, and the shrine runs a 70-minute guided lantern walk with its priests at 19:30 if you'd like it explained.",
    "Evening (about 17:30–20:30)", ["festival", "night", "winter", "culture", "temple", "photo", "free", "daytrip", "beyond"], al=["Setsubun Mantoro", "Mantoro", "Kasuga lanterns", "Kasuga Taisha lantern festival", "Kasuga Mantoro"], season="Wed 3 Feb 2027",
    t=36, tt="Kintetsu rapid express Osaka-Namba → Kintetsu-Nara 36–39 min (¥680); a 20:48 train has you back in Namba at 21:24",
    hl=["Wednesday 3 February 2027: lanterns lit from about 18:00, gates close around 20:30", "About 2,000 stone and 1,000 bronze lanterns, all lit only at Setsubun and in mid-August", "Grounds free; inner area ¥700", "Guided lantern walk 19:30, about 70 min, ¥3,000 with lucky beans, minimum five people, booked on nara-experience.com", "Same night as Osaka's Kitashinchi Setsubun parade: pick one"],
    av=A("event", open=[["2027-02-03", "2027-02-03"]], outside="closed", hours="From about 18:00 to 20:30", price="Grounds free · inner area ¥700", status="verified", checked="2026-12-17", src=NW2, note="Times and the 20:48 train from our Osaka in February guide; the guided visit from our Nara in winter guide."),
    q="春日大社", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/7/71/Setsubun_Mantoro_Festival_20150203_01.jpg/1280px-Setsubun_Mantoro_Festival_20150203_01.jpg", "Photo: Degueulasse, CC BY 3.0, via Wikimedia Commons"))
add("nara-rurie", "Nara Rurie (a week of blue light across Nara Park)", "event", "Nara", NW2,
    "For seven nights, deep-blue lights link Kasuga Taisha, Kofuku-ji and Todai-ji across Nara Park: 8–14 February, free to walk, 5 minutes from Kintetsu-Nara.",
    "For one week in February, Nara Park turns blue after dark. Deep-blue lights join up Kasuga Taisha, Kofuku-ji and Todai-ji, so you can walk from temple to shrine along a line of light, with the deer still about. The colour stands for lapis lazuli, the stone that reached Nara along the Silk Road. It's free to walk and starts about 5 minutes from Kintetsu-Nara Station, so it makes an easy evening out from Osaka.",
    "Evening (1–2 hours)", ["illumination", "night", "winter", "free", "photo", "temple", "daytrip", "beyond"], al=["Nara Rurie", "Rurie", "Nara blue light", "Nara Rurie-e", "Rurie light-up"], season="8–14 Feb 2027",
    t=36, tt="Kintetsu rapid express Osaka-Namba → Kintetsu-Nara 36–39 min (¥680), then about 5 min on foot",
    hl=["Monday 8 – Sunday 14 February 2027", "2026 hours were 18:00–21:00; the 2027 hours and the temples' evening openings were not out yet: check rurie.jp", "Free to walk", "Links Kasuga Taisha, Kofuku-ji and Todai-ji", "About 5 min on foot from Kintetsu-Nara"],
    av=A("event", open=[["2027-02-08", "2027-02-14"]], outside="closed", hours="2026: 18:00–21:00 (2027 hours not out yet)", price="Free to walk", status="partial", checked="2026-12-17", src=NW2, note="2027 dates set; hours and special temple openings to be announced on rurie.jp."),
    q="興福寺")
add("domyoji-plum", "Domyoji Tenmangu plum garden (800 trees at eye level)", "nature", "Fujiidera", OF2,
    "Walk among about 800 plum trees of 80 kinds, pruned low so the blossom is at eye height: a quiet shrine garden 17 minutes from Tennoji.",
    "Domyoji Tenmangu is a shrine in Fujiidera, south of Osaka, with a garden of about 800 plum trees of 80 kinds behind the main hall. The trees are pruned on purpose so the flowers sit at eye height, so instead of looking up you walk among them, close enough to smell them. It's a small-town shrine 3 minutes from the station and much calmer than the castle grove; February into March is the time, and the garden charges a small fee during the plum festival.",
    "About 1 hour", ["nature", "garden", "temple", "photo", "plan-feb", "winter", "quiet"], al=["Domyoji Tenmangu", "Domyoji", "Domyoji plum", "Domyoji Tenmangu plum garden"], season="February – March (2027 festival dates not out yet)",
    t=17, tt="Kintetsu from Osaka-Abenobashi (Tennoji) → Domyoji: fastest trains 17 min (¥430), others take twice as long; then 3 min on foot",
    hl=["About 800 plum trees of 80 kinds, pruned to eye height", "Garden 9:00–17:00 (last entry 16:30)", "¥500 during the festival; free up to junior high", "Three minutes from Domyoji Station; look for the 17-minute Kintetsu train", "2027 festival dates weren't out when we checked (buds on 13 December)"],
    av=A(hours="Garden 9:00–17:00 (last entry 16:30)", price="¥500 during the festival", status="partial", checked="2026-12-17", src=OF2, note="2027 plum festival dates not published when we checked."),
    q="道明寺天満宮")

# 23 Dec 2026, fourth sprint run (daily Discover task, winter focus: 4 Osaka)
LM = "osaka-local-markets"
add("osaka-central-market", "Osaka Central Wholesale Market (market tour + sushi breakfast)", "food", "Fukushima", LM,
    "See where Osaka's restaurants buy their fish and fruit on a 2-hour morning tour, then eat warm, hand-pressed sushi at a counter inside the market that has been there since 1907.",
    "This is Osaka's main city market, where the shops and restaurants come to buy. It isn't a place to wander and shop like Kuromon, but you can see it properly on the market's own tour, Monday to Saturday at 8:45, about two hours, booked ahead by phone or on the market association's site: the fruit auction hall once the bidding is over, and a chance to buy from some of the wholesalers. The restaurants inside are open to everyone. The one to go for is Endo, a sushi counter here since 1907 that serves tsukami-zushi: warm, loosely pressed rice under fish bought in the market that morning, five pieces to a plate, with your own brush for the soy sauce.",
    "Morning (2–3 hours)", ["food", "market", "local", "morning", "rainy", "experience"], al=["Osaka Central Wholesale Market", "Central Wholesale Market", "Osaka wholesale market", "Endo", "Chuo Ichiba Endo", "Noda market"],
    hl=["Market tour Monday to Saturday at 8:45, about 2 hours: book ahead by phone or on the market association's site", "See the fruit auction hall after the bidding; buy from some wholesalers", "Endo sushi counter inside: 6:00–14:00, closed Sundays and holidays, cash only", "Go for breakfast to beat the lunch queue", "About 10 min on foot from JR Noda; Endo is about 620 m from Tamagawa Station"],
    av=A(weekly=[[0, None, None]], hours="Tour Mon–Sat 8:45 · Endo 6:00–14:00", reserve="required", rnote="The market tour is booked ahead by phone or on the market association's site.", status="verified", checked="2026-11-23", src=LM, note="Endo is also closed on public holidays."),
    q="大阪市中央卸売市場", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/7/7e/Osaka_Municipal_Central_Wholesale_Market_Honjo_Inui-Mon.jpg/1280px-Osaka_Municipal_Central_Wholesale_Market_Honjo_Inui-Mon.jpg", "Photo: Suikotei, CC BY-SA 4.0, via Wikimedia Commons"))
TS = "tennoji-station-which-exit"
add("shitennoji", "Shitennoji (Japan's first official Buddhist temple)", "sight", "Tennoji", TS,
    "Walk the grounds of the temple Prince Shotoku founded in 593, with its five-storey pagoda and a flea market of stalls on the 21st and 22nd of each month: one stop from Tennoji.",
    "Shitennoji was founded by Prince Shotoku in 593 and calls itself the first official Buddhist temple in Japan. The central precinct, with its five-storey pagoda, was rebuilt in the Showa era in the shape of the original, and around it sit halls listed as important cultural properties, a treasure museum and the Honbo Garden. On the 21st and 22nd of each month the grounds fill with stalls for the temple's two monthly festivals. In winter the gates close at 16:00, so it's a morning stop, easy to pair with Tennoji and Tsutenkaku.",
    "1–2 hours", ["temple", "history", "culture", "local", "market", "photo"], al=["Shitennoji", "Shitennoji Temple", "Shitenno-ji", "Shitennoji pagoda", "Rokujido", "Doya-doya", "Doya Doya"],
    hl=["Main temple ¥500, treasure museum ¥500, Honbo Garden ¥300", "October–March 8:30–16:00 (on the 21st 8:00–16:30); no closing day", "Stalls in the grounds on the 21st (Daishi-e) and 22nd (Taishi-e) of every month", "Doya-doya on 14 January: teams in loincloths scramble for paper charms; the 2027 time wasn't out when we checked", "5 min on foot from Shitennoji-mae Yuhigaoka (Tanimachi Line), one stop from Tennoji"],
    av=dict(A(hours="Oct–Mar 8:30–16:00 (21st 8:00–16:30)", price="Main temple ¥500 · garden ¥300", status="verified", checked="2026-12-23", src=TS, events=[E("Doya-doya: charm scramble at Rokujido", "2027-01-14", "2027-01-14", "Past listings 14:30; 2027 time not out yet")], note="Hours, prices and the monthly stalls read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 23 Dec 2026; access and winter closing from our Tennoji Station guide; Doya-doya from our Osaka in January guide."), src_url="https://osaka-info.jp/en/spot/shitennoji/"),
    q="四天王寺", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/6/6b/View_of_Abeno_Harukas_and_Shitenn%C5%8D-ji_five-storied_pagoda_at_dusk%2C_January_2024_%28clone_version%29_-_9978.jpg/1280px-View_of_Abeno_Harukas_and_Shitenn%C5%8D-ji_five-storied_pagoda_at_dusk%2C_January_2024_%28clone_version%29_-_9978.jpg", "Photo: Laitche, CC BY-SA 4.0, via Wikimedia Commons"))
TT = "tenma-tenjinbashisuji-local-guide"
add("osaka-housing-museum", "Osaka Museum of Housing and Living (an Edo-period street indoors)", "sight", "Tenma", TT,
    "Walk through a full-size Osaka street of the 1830s, rebuilt indoors on the 8th floor, where the light changes from morning to night: a warm, dry hour straight off the subway.",
    "On the 8th floor of an office building at the top of Tenjinbashisuji, the museum has rebuilt a whole Osaka neighbourhood as it looked around 1830–1844, at full size. You walk along the street, in and out of shops and houses, while the light shifts from morning to evening and back, and the rooms are dressed for the season. It's a cold- or rainy-day plan that still feels like being outside in old Japan, and it's directly connected to the subway. It's cheap, and free for children up to junior high.",
    "1–2 hours", ["museum", "history", "indoor", "rainy", "kids", "culture", "photo"], al=["Osaka Museum of Housing and Living", "Museum of Housing and Living", "Housing and Living museum", "Konjakukan", "Osaka Kurashi no Konjakukan", "Osaka Living Museum"],
    hl=["Adults ¥600, high school and university ¥300, free up to junior high", "10:00–17:00, last entry 16:30; closed Tuesdays", "Closed for building work until 5 January 2027; open again from Wednesday 6 January", "Directly connected to Exit 3 of Tenjinbashisuji 6-chome Station (Tanimachi and Sakaisuji lines)", "Pair it with a walk down Tenjinbashisuji, Japan's longest shopping street"],
    av=dict(A(closed=[["2026-12-23", "2027-01-05"]], weekly=[[2, None, None]], hours="10:00–17:00 (last entry 16:30)", price="Adults ¥600", status="verified", checked="2026-12-23", src=TT, note="Hours, prices and closures read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 23 Dec 2026; closed until 5 Jan 2027 (open again Wed 6 Jan) from our Osaka Amazing Pass and NIFREL guides."), src_url="https://osaka-info.jp/en/spot/osaka-museum-housing-living/"),
    q="大阪くらしの今昔館", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/1/14/Museum_of_Housing_and_Living_%28Osaka_Kita-ku%29_hdsr_S5_05.jpg/1280px-Museum_of_Housing_and_Living_%28Osaka_Kita-ku%29_hdsr_S5_05.jpg", "Photo: Hyppolyte de Saint-Rambert, CC BY 4.0, via Wikimedia Commons"))
NO = "osaka-night-owls"
add("spa-world", "Spa World (hot-spring baths of the world, open all night)", "onsen", "Tennoji", NO,
    "Soak your way round a Roman bath, a Japanese bath and a Balinese one in a huge hot-spring complex next to Tsutenkaku, open until 8:45 the next morning.",
    "Spa World is a hot-spring theme park in Shinsekai, a minute from the subway. Its two bath floors are themed on bathing around the world: Europe on one, with a Roman bath and a Greek-style bath, and Asia on the other, with Japanese baths, an Islamic-style stone bath and a Bali resort bath, each with saunas. Men and women swap floors every month, so a second visit shows you the other 'country'. The baths stay open from 10:00 until 8:45 the next morning, which makes it a warm end to a cold night out, or a plan B if you miss the last train. It doesn't let in anyone with a tattoo.",
    "2–3 hours", ["onsen", "indoor", "rainy", "night", "late", "budget", "kids"], al=["Spa World", "Spaworld", "Spa World Osaka", "Sekai no Daionsen", "Shinsekai onsen"],
    hl=["Baths 10:00 to 8:45 the next morning", "Entry without the pool ¥1,500; between midnight and 5:00 add ¥1,450 (¥1,300 + ¥150 bath tax)", "No entry with tattoos", "Under-18s without a parent must leave by 22:00", "About 1 min from Dobutsuen-mae Station Exit 5 (Midosuji/Sakaisuji lines) or JR Shin-Imamiya East exit"],
    av=dict(A(hours="Baths 10:00 – 8:45 next morning", price="¥1,500 (baths, no pool)", status="verified", checked="2026-12-17", src=NO, note="Hours and prices from Spa World's own pages, in our Osaka night owls guide (checked 17 Dec 2026); the bath floors from the Osaka Convention & Tourism Bureau page read 23 Dec 2026."), src_url="https://osaka-info.jp/en/special/coolosaka/cool-spot/404/"),
    q="スパワールド")

# 23 Dec 2026, fifth sprint run (daily Discover task, winter focus: Osaka)
AP = "osaka-amazing-pass-worth-it"
add("aqua-liner", "Aqua-Liner river cruise from Osaka Castle", "experience", "Osaka Castle", AP,
    "Float a 55-minute loop on the Okawa River from the castle pier: under Nakanoshima's bridges, past the red-brick Central Public Hall and back through the Osaka Castle tunnel, in a warm, glassed-in boat.",
    "The Aqua-Liner is a low, flat river bus that leaves from the pier below Osaka Castle and makes a circle on the Okawa River. You pass Tenmabashi, Nakanoshima with the red-brick Osaka City Central Public Hall and the Rose Garden, the old Kitahama buildings and the Mint, stop for about five minutes at Hachikenya-hama, and come back to the same pier. It's mostly enclosed, so it works on a cold or wet day, though that also limits the view a little. It's included in the Osaka Amazing Pass (not in cherry season).",
    "About 1 hour", ["cruise", "boat", "views", "indoor", "rainy", "kids", "photo"], al=["Aqua-Liner", "Aqua Liner", "Aqualiner", "Osaka Suijo Bus", "Suijo Bus", "Osaka water bus", "Osakajo Pier", "Osaka Castle Pier"],
    t=9, tt="JR Osaka → Osakajokoen 9 min (¥180)",
    hl=["About 55 minutes, a loop from and back to Osakajo Pier", "Adults ¥2,000, children 6–12 ¥1,000; free with the Osaka Amazing Pass (not in cherry season)", "Sailings roughly hourly; in September–March the last regular one is at 16:00", "Mostly enclosed boat: good on a cold or rainy day, but the view is a little limited", "No sailings on 13–14 January and 3–4 February 2027"],
    av=dict(A("experience", closed=[["2027-01-13", "2027-01-14"], ["2027-02-03", "2027-02-04"]], hours="Osakajo Pier 10:00–16:00 (winter)", price="Adults ¥2,000", status="verified", checked="2026-12-23", src=AP,
         note="Route, 55-minute length, fares and winter last sailing from the operator's booking page; closure dates and pier hours from the Osaka Convention & Tourism Bureau page; both read 23 Dec 2026. Hourly 10:00–16:00 and the Amazing Pass from our Amazing Pass guide."), src_url="https://osaka-info.jp/en/spot/suijo-bus-aqua-liner2022/"),
    q="大阪城港", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/5/5f/Aqualiner_-_panoramio.jpg/1280px-Aqualiner_-_panoramio.jpg", "Photo: DVMG, CC BY 3.0, via Wikimedia Commons"))
LL = "osaka-live-like-a-local"
add("osaka-free-ferries", "Osaka's free city ferries (ride with the commuters)", "experience", "Taisho", LL,
    "Cross an Osaka river on a free ferry with bikes and commuters: a few minutes on the water that shows you the city's working, water-town side.",
    "Osaka still runs eight free city ferries across its rivers, and locals use them to get to work, school and the shops. Ride one, for example the Senbonmatsu ferry in Taisho, which goes about every 15 minutes, and you're standing among bicycles and commuters, not tourists. The crossing takes a few minutes and costs nothing. It's a small, odd, very local thing to do, and a good one for anyone who has already seen the big sights.",
    "Under an hour", ["boat", "free", "local", "budget", "photo"], al=["Osaka free ferry", "Osaka city ferries", "Senbonmatsu ferry", "Senbonmatsu Watashi", "Taisho ferry", "Osaka ferries"],
    hl=["8 routes across Osaka's rivers, free for people on foot and bicycles", "Senbonmatsu ferry in Taisho: about every 15 minutes, a few minutes across", "Most run from early morning to about 19:00–21:30", "No ferries on 1 January; they stop in bad weather"],
    av=A(closed=[["2027-01-01", "2027-01-01"]], hours="Early morning to about 19:00–21:30 (by route)", price="Free", status="verified", checked="2026-11-23", src=LL,
         note="From our Live like a local guide (sources: Osaka City Construction Bureau, Taisho Ward Office). Map pin at Senbonmatsu Bridge, where the Senbonmatsu ferry crosses below."),
    q="千本松大橋")
FB = "osaka-in-february-2027"
add("hankyu-valentine", "Hankyu Umeda Valentine Chocolate Expo", "event", "Umeda", FB,
    "Graze your way through a department store taken over by chocolate counters, with the main hall on the 9th floor of Hankyu Umeda: a warm, sweet indoor hour before Valentine's Day.",
    "Every winter Hankyu Umeda, the big department store by Osaka-Umeda Station, turns most of its floors over to chocolate for Valentine's Day, with the main hall on the 9th floor. It's a fair, not a museum: you walk the counters and buy to take away. In Japan, Valentine's chocolate is a big seasonal custom, so it's busy and lively, and it's indoors, right on top of the station, which makes it an easy cold- or rainy-day stop.",
    "1–2 hours", ["shopping", "indoor", "rainy", "winter", "food"], al=["Hankyu Valentine Chocolate Expo", "Hankyu Valentine", "Hankyu chocolate fair", "Valentine Chocolate Expo", "Hankyu Umeda Valentine"], season="20 Jan – 14 Feb 2027",
    hl=["20 January – 14 February 2027", "Spread over most of Hankyu Umeda, main hall on the 9th floor", "Indoors, on top of Osaka-Umeda and Umeda stations"],
    av=A("event", open=[["2027-01-20", "2027-02-14"]], outside="closed", status="verified", checked="2026-12-23", src=FB, note="Dates and floors from our Osaka in February 2027 guide; store hours aren't in our guide, so check Hankyu's own page before you go."),
    q="阪急うめだ本店")

# 23 Dec 2026, sixth sprint run (daily Discover task, winter focus: Osaka)
NE = "namba-station-exit-for-dotonbori"
add("hozenji-yokocho", "Hozenji and its moss-covered Fudo (lantern lane)", "sight", "Namba", NE,
    "Step one block off Dotonbori's neon into a lantern-lit stone lane, where people splash water on a Fudo statue so thick with moss you can hardly see the stone.",
    "Hozenji is the quiet you don't expect, one block south of Dotonbori's neon. People splash water on the statue of Fudo when they pray, and over the years moss has covered it completely. Go after dark, when the lanterns in the lane are lit. It's always open and free, and the small Kamigata Ukiyoe Museum next door shows woodblock prints, mostly kabuki actors drawn as they really looked. The one rule: it's a working temple, so let people finish praying before you take a photo.",
    "30 min", ["temple", "free", "night", "photo", "culture"], al=["Hozenji", "Hozen-ji", "Hozenji Temple", "Hozenji Yokocho", "Mizukake Fudo", "Kamigata Ukiyoe Museum"],
    hl=["Always open, free", "Best after dark, when the lanterns in the lane are lit", "Let people finish praying before you take a photo", "Kamigata Ukiyoe Museum beside it: 11:00–18:00, closed Mondays, ¥700, last entry 17:30", "About 3 min from Osaka Metro Namba Exit 14"],
    av=A(hours="Always open", price="Free", status="verified", checked="2026-12-17", src=NE, note="From our Namba exit for Dotonbori guide (checked 17 Dec 2026)."),
    q="法善寺横丁", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/2/29/Hozenji_Yokocho_at_night.jpg/1280px-Hozenji_Yokocho_at_night.jpg", "Photo: Choi2451, CC BY-SA 3.0, via Wikimedia Commons"))
KD = "kaiyukan-dinner-after-the-aquarium"
add("tempozan-wheel", "Tempozan Giant Ferris Wheel (Osaka Bay at night)", "views", "Bay Area", KD,
    "Ride a 112.5 m wheel over Osaka Bay for 15 minutes as the port and city light up, right next to the Kaiyukan aquarium.",
    "The Tempozan Giant Ferris Wheel stands 112.5 m tall beside Kaiyukan, the Osaka aquarium, and a turn takes about 15 minutes. On a clear day you see the Ikoma mountains to the east, the Akashi Kaikyo Bridge to the west, Kansai Airport to the south and the Rokko mountains to the north; after dark it's the harbour and the city lights. The wheel's own LED lights show the next day's weather in colour. It runs into the evening every day, so it's an easy add-on when the aquarium closes, and three of its 60 cabins take a wheelchair straight on.",
    "30 min", ["views", "night", "kids", "photo", "romantic"], al=["Tempozan Ferris Wheel", "Tempozan Giant Ferris Wheel", "Tempozan wheel", "Tenpozan Ferris Wheel", "Tempozan Daikanransha"],
    hl=["112.5 m high, about 15 minutes a turn", "¥900 per person from age 3", "Weekdays 10:00–21:00, weekends and holidays 10:00–22:00; last boarding 15 min before closing", "No fixed closing days", "About 5 min on foot from Osakako Station (Chuo Line), next to Kaiyukan"],
    av=dict(A(hours="10:00–21:00 (weekends and holidays to 22:00)", price="¥900 (age 3 and up)", status="verified", checked="2026-12-23", src=KD, note="Height, ride length, hours, fare and access read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 23 Dec 2026; it says to check the wheel's own site in case hours change."), src_url="https://osaka-info.jp/en/spot/tempozan-ferris-wheel/"),
    q="天保山大観覧車", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/9/9c/Night-time_view_from_Tempozan_Ferris_Wheel_to_Osaka.jpg/1280px-Night-time_view_from_Tempozan_Ferris_Wheel_to_Osaka.jpg", "Photo: Rwendland, CC BY-SA 4.0, via Wikimedia Commons"))
TT = "tenma-tenjinbashisuji-local-guide"
add("kids-plaza-osaka", "Kids Plaza Osaka (a hands-on museum for a rainy day)", "family", "Tenma", TT,
    "Let the children loose in a hands-on museum over several floors, with a play zone for the smallest ones: Osaka's best cold- or rainy-day plan with kids.",
    "Kids Plaza Osaka is a children's museum where everything is meant to be touched and tried, spread over several floors, with a Peek-A-Boo area for babies and toddlers. It's practical for families: free strollers to use inside, a nursing room, baby seats in the toilets and a room where you can eat your own food, and your ticket lets you go out and come back in the same day. It's right on the Tenjinbashisuji shopping street, so lunch is easy around it.",
    "2–3 hours", ["kids", "family", "indoor", "rainy", "museum"], al=["Kids Plaza Osaka", "Kids Plaza", "KidsPlaza Osaka", "Osaka children's museum"],
    hl=["Adults ¥1,400, primary and junior high ¥800, age 3 to pre-school ¥500", "9:30–17:00, last entry 45 min before closing", "Closed the 2nd and 3rd Monday of each month, plus some days in April, September and December", "Same-day re-entry with your ticket; free indoor strollers, nursing room, a room to eat your own food", "Ogimachi Station Exit 2 (Sakaisuji Line), or about 3 min on foot from JR Temma"],
    av=dict(A(hours="9:30–17:00 (last entry 16:15)", price="Adults ¥1,400, children ¥800", status="verified", checked="2026-12-23", src=TT, note="Hours, prices, closing rule and facilities read on the museum's own information page (kidsplaza.or.jp) on 23 Dec 2026; access also in our Tenma local guide. It also closes on some December days: check its calendar."), src_url="https://www.kidsplaza.or.jp/en/information/"),
    q="キッズプラザ大阪")
OC = "osaka-castle-inside-or-just-the-park"
add("osaka-history-museum", "Osaka Museum of History (1,400 years, with a castle view)", "sight", "Osaka Castle", OC,
    "Walk through 1,400 years of Osaka in full-size and miniature models, look down on the buried remains of Naniwa Palace, and finish with a view over Osaka Castle.",
    "The Osaka Museum of History tells the city's story from ancient times to the modern day with full-size reconstructions, miniature models, videos and documents. Its site sits on the remains of the ancient Naniwa Palace, which you can see underground, and from the top floors you look straight out at Osaka Castle, one of the best photo spots for it. It's indoors and close to the castle park, so it pairs well with a cold or wet castle morning.",
    "1.5 hours", ["museum", "history", "indoor", "rainy", "views", "culture"], al=["Osaka Museum of History", "Osaka Rekishi Hakubutsukan", "Osaka History Museum", "Naniwa Palace remains"],
    hl=["Adults ¥600, high school and university ¥400; junior high and under free", "9:30–17:00, last entry 16:30", "Closed Tuesdays (the next day if Tuesday is a holiday) and 28 Dec – 4 Jan", "View of Osaka Castle from the museum; Naniwa Palace remains underground", "Right by Exit 9 of Tanimachi 4-chome Station (Tanimachi and Chuo lines)"],
    av=dict(A(closed=[["2026-12-28", "2027-01-04"]], weekly=[[2, None, None]], hours="9:30–17:00 (last entry 16:30)", price="Adults ¥600", status="verified", checked="2026-12-23", src=OC, note="Contents, hours, prices, closing days and access read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 23 Dec 2026. Special exhibitions cost extra."), src_url="https://osaka-info.jp/en/spot/osaka-museum-history/"),
    q="大阪歴史博物館")

# 23 Dec 2026, seventh sprint run (daily Discover task, winter focus: Osaka)
add("kobe-animal-kingdom", "Kobe Animal Kingdom (birds overhead, indoors)", "family", "Kobe", KK,
    "Walk under free-flying birds in a big tropical hall, hold rabbits and guinea pigs, and meet capybaras and penguins: Kobe's all-weather animal park for a cold or rainy day.",
    "Kobe Animal Kingdom is a large all-weather park on Port Island built around flowers, animals and people together. Its Inside Park is a tropical-style indoor hall where birds fly over your head, and outside you meet capybaras, squirrels, sheep and penguins. Children can touch rabbits and guinea pigs, feed animals, ride a camel or a horse, and watch the Free Flight Bird Performance. It has its own station on the Port Liner, a very short walk from the gate.",
    "2–3 hours", ["kids", "family", "animals", "indoor", "rainy", "daytrip"], al=["Kobe Animal Kingdom", "Kobe Oukoku", "Kobe Doubutsu Oukoku", "Kobe Animal Kingdom zoo"],
    tt="JR Osaka → Sannomiya 22 min (¥420), then the Port Liner to Keisan Kagaku Center (Kobe Animal Kingdom) Station",
    hl=["Adults (junior high and up) ¥2,200, primary ¥1,200, age 4–5 ¥500, 3 and under free, 65+ ¥1,600", "10:00–17:00", "Closed Thursdays (open on public holidays)", "Indoor tropical hall with free-flying birds; capybaras, penguins, rabbits and guinea pigs to touch, camel and horse rides", "A very short walk from Keisan Kagaku Center (Kobe Animal Kingdom) Station on the Port Liner"],
    av=dict(A(weekly=[[4, None, None]], hours="10:00–17:00", price="Adults ¥2,200", status="verified", checked="2026-12-23", src=KK, note="Hours, closing day, prices, animals and access read on the Hyogo Tourism Bureau page (hyogo-tourism.jp) on 23 Dec 2026; it stays open on Thursdays that are public holidays. The Osaka–Sannomiya train time is from our Kobe guide."), src_url="https://www.hyogo-tourism.jp/world/spot/detail_1006.html"),
    q="神戸どうぶつ王国")
add("engyoji", "Engyo-ji on Mt Shosha (The Last Samurai's mountain temple)", "sight", "Himeji", HM,
    "Ride a ropeway up Mt Shosha above Himeji to Engyo-ji, the mountain temple where The Last Samurai was filmed, and walk between its wooden halls in the forest.",
    "Engyo-ji is a temple complex on Mt Shosha, just outside Himeji, reached by a ropeway that leaves every 15 minutes. From the temple entrance near the top it's about 20 minutes on foot to Maniden, and the popular route goes on to the Three Halls and the Inner Temple, all places where the film The Last Samurai was shot. Bus #8 from Himeji Station takes 28 minutes to the ropeway, so it pairs well with Himeji Castle on the same day.",
    "2–3 hours", ["temple", "history", "nature", "walk", "daytrip", "culture"], al=["Engyo-ji", "Engyoji", "Shoshazan Engyoji", "Mt Shosha", "Mount Shosha", "Shosha Ropeway", "Maniden", "Last Samurai temple"],
    tt="From Himeji Station: bus #8 from stop 10, 28 min (¥280), to the Mt Shosha Ropeway",
    hl=["Ropeway ¥1,200 return (child ¥600), ¥700 one way", "Every 15 min from 8:30; in winter the last car up is 16:45 and the last down 17:00", "Bus #8 from Himeji Station bus stop 10, 28 min (¥280)", "About 20 min on foot each way from the temple entrance to Maniden", "Filming locations of The Last Samurai: Maniden, the Three Halls, the Inner Temple"],
    av=dict(A(hours="Ropeway 8:30–17:00 in winter (last car up 16:45)", price="Ropeway ¥1,200 return", status="partial", checked="2026-12-23", src=HM, note="Ropeway fares, winter times, the bus from Himeji and the walking times read on the Mt Shosha Ropeway's own page (mt-shosha.info) on 23 Dec 2026. The temple's own entry fee isn't listed there, and the ropeway stops for some days in winter for inspection: check its calendar before you go."), src_url="https://www.mt-shosha.info/en.html"),
    q="書写山圓教寺")
add("osaka-science-museum", "Osaka Science Museum (a giant planetarium dome)", "family", "Nakanoshima", L,
    "Sit under one of the world's largest planetarium domes, then try about 200 hands-on science exhibits: an easy indoor plan on Nakanoshima for a cold or wet day.",
    "The Osaka Science Museum on Nakanoshima is built around space and energy, with about 200 exhibits that are mostly hands-on, live science shows and a planetarium whose dome screen is one of the largest in the world. The exhibition floors are cheap for adults and free for junior high and younger, so it's an easy family plan for a cold or wet day. It's a few minutes on foot from Higobashi or Watanabebashi, and the Nakanoshima riverside is right outside.",
    "2–3 hours", ["museum", "kids", "family", "indoor", "rainy", "science"], al=["Osaka Science Museum", "Osaka City Science Museum", "Osaka Science Museum planetarium", "Kagakukan"],
    hl=["Exhibits: adults ¥400, high school/university ¥300, junior high and under free", "Planetarium: adults ¥600, students ¥450, age 3 to junior high ¥300", "9:30–17:00; last planetarium show 16:00, last entry 16:30", "Closed Mondays (the next weekday if Monday is a holiday) and over New Year", "About 7 min from Higobashi (Yotsubashi Line), 5 min from Watanabebashi (Keihan Nakanoshima Line)"],
    av=dict(A(weekly=[[1, None, None]], hours="9:30–17:00 (last entry 16:30)", price="Exhibits ¥400, planetarium ¥600", status="verified", checked="2026-12-23", src=L, note="Contents, hours, closing days, prices and access read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 23 Dec 2026. It also closes over New Year (dates not listed there) and on some other days: check the museum's own site."), src_url="https://osaka-info.jp/en/spot/osaka-science-museum/"),
    q="大阪市立科学館")
SK = "sakai-watch-knife-making"
add("daisen-kofun", "Emperor Nintoku's tomb, seen from Sakai City Hall", "sight", "Sakai", SK,
    "Look down from a free observation lobby 80 m up on Japan's largest keyhole-shaped tomb, then walk the 2.8 km path all the way round it.",
    "The Tomb of Emperor Nintoku, also called Daisen Kofun, in Sakai is Japan's largest keyhole-shaped burial mound: about 486 m long, with a round rear part about 249 m across and 35.8 m high. It's an imperial mausoleum looked after by the Imperial Household Agency. See it first from the free observation lobby on the 21st floor of Sakai City Hall, about 80 m up, whose 360-degree windows also reach Mt Ikoma, Awaji Island and Abeno Harukas on clear days. Then walk the path around the tomb: about 2.8 km, an hour on foot.",
    "2–3 hours", ["history", "walk", "views", "free", "culture"], al=["Tomb of Emperor Nintoku", "Daisen Kofun", "Daisenryo Kofun", "Nintoku-ryo", "Mozu Kofun", "Mozu Kofungun", "Sakai City Hall observation lobby"],
    hl=["About 486 m long: Japan's largest keyhole-shaped tomb", "Free path around it, about 2.8 km (about 1 hour on foot)", "Sakai City Hall 21F observation lobby: free, 9:00–21:00, open all year, about 80 m up", "Tomb about 10 min on foot from JR Mozu (Hanwa Line)", "City Hall about 5 min on foot from Sakai-Higashi (Nankai Koya Line)"],
    av=dict(A(hours="Observation lobby 9:00–21:00", price="Free", status="verified", checked="2026-12-23", src=SK, note="Tomb size, walking path and access, and the City Hall lobby's hours, views and access read on two Osaka Convention & Tourism Bureau pages (osaka-info.jp) on 23 Dec 2026."), src_url="https://osaka-info.jp/en/spot/tomb-emperor-nintoku-daisen-kofun/"),
    q="仁徳天皇陵古墳")

# 23 Dec 2026, eighth sprint run (daily Discover task, winter focus: Osaka)
HD = "osaka-half-day-free-4-escapes"
add("kobe-port-tower", "Kobe Port Tower (rooftop deck over the harbour)", "views", "Kobe", HD,
    "Go up Kobe's red lattice tower, reopened in 2024 with an open-air rooftop deck, and look over the harbour until 23:00.",
    "Kobe Port Tower is the red lattice tower on the harbour at Meriken Park, next to the white sail-shaped roof of the Maritime Museum. It reopened in April 2024 after a long renovation, with a new rooftop deck above the observation floors, and it stays open until 23:00, so it works as an evening view after a day in Kobe. It's about 13 minutes on foot from Nankinmachi, Kobe's Chinatown, and about 14 minutes along the harbour to JR Kobe Station, 25 minutes from Osaka.",
    "About 1.5 hours with Meriken Park", ["views", "night", "photo", "daytrip", "romantic"], al=["Kobe Port Tower", "Port Tower", "Meriken Park", "Kobe harbour", "Kobe harbor"],
    tt="JR Kobe → Osaka 25 min (¥460); JR Osaka → Sannomiya from 21 min (¥420)",
    hl=["¥1,200 with the rooftop deck, ¥1,000 for the observation floor alone", "9:00–23:00, dated tickets", "Reopened in April 2024 with a new rooftop deck", "About 13 min on foot from Nankinmachi (Chinatown)", "About 14 min along the harbour to JR Kobe Station, then 25 min to Osaka (¥460)"],
    av=A(hours="9:00–23:00", price="¥1,200 with the rooftop deck", status="verified", checked="2026-12-09", src=KK, note="Prices and hours from the tower's official site as read for our guides (7 Dec 2026); walking times and the Kobe–Osaka train from our Kobe guide (checked 9 Dec 2026)."),
    q="神戸ポートタワー", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/1/1c/Kobe_Port_Tower_and_Maritime_Museum%2C_November_2016.jpg/1280px-Kobe_Port_Tower_and_Maritime_Museum%2C_November_2016.jpg", "Photo: Martin Falbisoner, CC BY-SA 4.0, via Wikimedia Commons"))
FB2 = "osaka-in-february-2027"
add("kobe-lunar-new-year", "Kobe Chinatown Lunar New Year festival (lion and dragon dances)", "event", "Kobe", FB2,
    "Watch lion and dragon dances to gongs and firecrackers in Nankinmachi, Kobe's Chinatown, at Lunar New Year: free to watch, then a pork bun from the stalls.",
    "Nankinmachi, Kobe's Chinatown, celebrates Lunar New Year with lion and dragon dances, face-changing performances, firecrackers and gongs, plus lucky draws, fortune-telling and special menus at the shops. In 2027 the festival days are 7 and 11–14 February, and watching is free. Kobe Luminarie also runs until 7 February, so on that one day you can see the festival by day and the lights after dusk. JR from Osaka to Motomachi takes about 30 minutes.",
    "1–2 hours", ["festival", "culture", "food", "winter", "daytrip", "free"], al=["Kobe Chinatown Lunar New Year", "Nankinmachi Lunar New Year", "Nankinmachi Spring Festival", "Shunsetsu-sai", "Shunsetsusai", "Kobe Chinese New Year"], season="7 and 11–14 Feb 2027",
    tt="JR Osaka → Motomachi about 30 min (¥420)",
    hl=["7 and 11–14 February 2027", "Free to watch", "Lion and dragon dances, face-changing, firecrackers and gongs", "Lunar New Year starts on 6 February 2027", "JR Osaka → Motomachi about 30 min (¥420)"],
    av=dict(A("event", open=[["2027-02-07", "2027-02-07"], ["2027-02-11", "2027-02-14"]], outside="unknown", price="Free to watch", status="partial", checked="2026-12-23", src=FB2, note="2027 dates and the train from our Osaka in February guide (checked 17 Dec 2026); what happens at the festival read on the City of Kobe's official tourism site (feel-kobe.jp) on 23 Dec 2026. Performance times aren't published there yet."), src_url="https://www.feel-kobe.jp/en/events/detail_1110.html"),
    q="南京町", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/9/92/Chinese_New_Year_from_Kobe_Chinatown_%2801%29_IMG_4163-2_20140201.JPG/1280px-Chinese_New_Year_from_Kobe_Chinatown_%2801%29_IMG_4163-2_20140201.JPG", "Photo: Ogiyoshisan, CC BY 3.0, via Wikimedia Commons"))
KD2 = "kaiyukan-dinner-after-the-aquarium"
add("legoland-osaka", "LEGOLAND Discovery Center Osaka (indoor, ages 3–10)", "family", "Tempozan", KD2,
    "Build, race and ride inside an indoor LEGO world at Tempozan, with a Miniland of Osaka in over a million bricks: an easy cold- or wet-day plan for children aged 3 to 10.",
    "LEGOLAND Discovery Center Osaka is an indoor LEGO playground on the 3rd floor of Tempozan Marketplace, made for children aged about 3 to 10. There's a 4D cinema, a Miniland that rebuilds Osaka in more than a million LEGO bricks, and a Master Builder Academy where LEGO builders teach the tricks. Entry is by date-and-time reservation on the official website, and groups of only adults or only children aren't let in. It's about 5 minutes on foot from Osakako Station, next to Kaiyukan and the Tempozan Ferris wheel.",
    "2–3 hours", ["kids", "family", "indoor", "rainy"], al=["LEGOLAND Discovery Center Osaka", "Legoland Osaka", "LEGOLAND Osaka", "Lego Osaka"],
    hl=["¥3,300 same-day ticket, age 3 and up", "Weekdays 10:00–18:00 (last entry 16:00); weekends and holidays 10:00–19:00 (last entry 17:00)", "Date-and-time reservation on the official website; no entry without one", "Adults-only and children-only groups aren't admitted", "About 5 min on foot from Osakako Station (Chuo Line)"],
    av=dict(A(hours="10:00–18:00 weekdays, to 19:00 weekends", price="¥3,300 same day", reserve="required", rnote="Book a date and time on the official website before you go.", status="verified", checked="2026-12-23", src=KD2, note="Attractions, hours, price, entry rules and access read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 23 Dec 2026. It closes on Tempozan Marketplace's irregular closing days."), src_url="https://osaka-info.jp/en/spot/legoland-discovery-center-osaka"),
    q="レゴランド・ディスカバリー・センター大阪")
NN = "namba-station-which-namba"
add("namba-yasaka", "Namba Yasaka Shrine (a giant lion-head stage)", "sight", "Namba", NN,
    "Stand in front of a 12-metre lion's head built as a shrine hall, a few minutes on foot from Namba Station.",
    "Namba Yasaka Shrine was once the guardian shrine of the Naniwa area. Its main building was lost in a 1945 air raid and rebuilt after the war, and the shrine is known today for its lion-head hall: a votive structure shaped like a giant lion's head, 12 m high, 11 m wide and 10 m deep. Every year on the third Sunday of January the shrine holds a tug-of-war ritual that recalls the god Susanoo defeating the eight-headed serpent Yamata-no-Orochi. It's about 6 minutes on foot from Namba Station and open every day.",
    "30 min", ["shrine", "culture", "photo", "free", "local"], al=["Namba Yasaka Shrine", "Nanba Yasaka Jinja", "Namba Yasaka Jinja", "lion head shrine Osaka", "Shishiden"],
    hl=["Lion-head hall 12 m high, 11 m wide, 10 m deep", "Grounds open 6:00–17:00; office 9:00–16:50; open every day", "Tug-of-war ritual on the third Sunday of January", "About 6 min on foot from Namba Station (all lines)", "Main building rebuilt after the war"],
    av=dict(A(hours="Gates 6:00–17:00", price="", status="verified", checked="2026-12-23", src=NN, note="History, lion-head hall, January ritual, hours and access read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 23 Dec 2026. No entry fee is listed there."), src_url="https://osaka-info.jp/en/spot/nanbayasakajinja/"),
    q="難波八阪神社", img=("https://images.pexels.com/photos/15924876/pexels-photo-15924876.jpeg?auto=compress&cs=tinysrgb&w=900", "Photo: Pexels"))

# 24 Dec 2026, first run of the day (daily Discover task, winter focus: Osaka). Facts from official pages read 24 Dec (src_url) or our guides.
OU = "osaka-station-vs-umeda"
add("hep-five-wheel", "HEP FIVE Ferris wheel (a red wheel on a Umeda rooftop)", "views", "Umeda", OU,
    "Ride the red Ferris wheel that rises out of a Umeda shopping building, 106 m up, in a heated gondola: a 15-minute city view until late at night.",
    "The HEP FIVE Ferris wheel starts on the 7th floor of the HEP FIVE shopping building in Umeda and turns above its roof, so its highest point is about 106 m above the ground. The wheel is 75 m across and bright red, and its 52 four-seat gondolas are heated in winter and play music inside. One turn takes about 15 minutes, with central Osaka below and, on a clear day, the Akashi Strait in the distance. After dark the wheel itself is lit up, and it runs until late, so it works as a short evening stop between dinner and your hotel. It's a few minutes on foot from Hankyu Osaka-Umeda and JR Osaka stations.",
    "30 min", ["views", "night", "romantic", "indoor", "photo"], al=["HEP FIVE Ferris Wheel", "HEP FIVE", "HEP Five", "Hep Five Ferris wheel", "Umeda Ferris wheel", "red Ferris wheel Umeda"],
    hl=["About 15 minutes for one turn; highest point about 106 m above the ground", "¥1,000; included in the Osaka Amazing Pass", "11:00–23:00, last boarding 22:45", "Heated four-seat gondolas with music; the wheel is lit after dark", "About 3 min from Hankyu Osaka-Umeda, 4 min from JR Osaka (Midosuji exit), 5 min from Umeda (Midosuji Line)"],
    av=dict(A(hours="11:00–23:00 (last boarding 22:45)", price="¥1,000", status="verified", checked="2026-12-24", src=OU, note="Size, ride time, gondolas, hours, price and walking times read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 24 Dec 2026; the Osaka Amazing Pass's own list of included sights (read the same day) includes the wheel. Hours may change."), src_url="https://osaka-info.jp/en/spot/hep-five-ferris-wheel"),
    q="HEP FIVE")
KK2 = "kobe-kitano-and-waterfront-in-one-day"
add("nunobiki-herb", "Nunobiki Herb Gardens by ropeway (Kobe)", "views", "Kobe", KK2,
    "Ride a glass-sided ropeway up the mountain behind Shin-Kobe, over Nunobiki Falls, to an herb garden about 400 m up with the city and port below.",
    "The Nunobiki ropeway leaves from a station about 5 minutes on foot from Shin-Kobe, where the bullet train stops, and climbs for about 10 minutes in glass-sided gondolas, past Nunobiki Falls, listed among Japan's 100 best waterfalls, to the top station about 400 m above sea level. Up there is one of Japan's largest herb gardens, about 200 kinds of herbs and flowers in 12 themed gardens, with a herbal footbath and a restaurant with a view of Kobe and the port. In winter the gardens are quieter and the view is often clearer. The ropeway stops for about three weeks of inspection in late January and early February, so check the dates if you're coming then.",
    "2–3 hours", ["views", "nature", "daytrip", "photo", "romantic"], al=["Kobe Nunobiki Herb Gardens", "Nunobiki Herb Gardens", "Nunobiki Ropeway", "Shin-Kobe Ropeway", "Kobe Herb Gardens", "Nunobiki Falls"],
    hl=["Ropeway about 10 min up, to about 400 m above sea level", "Ropeway + gardens: adults ¥2,500 return (¥1,900 one way), ages 6–15 ¥1,250, preschoolers free", "Winter (1 Dec–19 Mar): from 9:30, last ride up 16:45, gardens close 17:00", "Closed for inspection 23 Jan – 12 Feb 2027, and in strong wind or thunder", "About 5 min on foot from Shin-Kobe Station to the ropeway"],
    av=dict(A(closed=[["2027-01-23", "2027-02-12"]], hours="9:30–17:00 in winter (last ride up 16:45)", price="¥2,500 return", status="verified", checked="2026-12-24", src=KK2, note="Fares, winter hours and the 2027 inspection closure read on the ropeway's own page (kobeherb.com) on 24 Dec 2026; the ride time, height, gardens and access on the Hyogo tourism page (hyogo-tourism.jp) the same day. Prices differ in the Christmas season (to 25 Dec); evening tickets run on some days outside winter."), src_url="https://www.kobeherb.com/?p=19045"),
    q="布引ハーブ園")
add("kobe-oji-zoo", "Kobe Oji Zoo (koalas, elephants, ¥600)", "family", "Kobe", KK2,
    "See koalas, elephants, giraffes and polar bears at Kobe's city zoo for ¥600 an adult (children through junior high free), 3 minutes from the station.",
    "Kobe Oji Zoo is the city's zoo in Nada, east of central Kobe, with about 800 animals of 130 kinds, including koalas, giraffes, elephants, polar bears, red pandas and penguins. Adults pay ¥600 and children through junior high go free, so it's one of the cheapest family days in the Kobe area. In the grounds there's also a small amusement park and the Hunter House, a Meiji-era foreign residents' house that is a national Important Cultural Property. The zoo is being renewed in stages until 2030, so some areas may be closed. It's about 3 minutes on foot from Hankyu Oji-koen Station.",
    "2–3 hours", ["zoo", "animals", "kids", "family", "daytrip", "budget"], al=["Kobe Oji Zoo", "Oji Zoo", "Oji Zoo Kobe", "Kobe City Oji Zoo", "Hunter House"],
    hl=["Adults ¥600; junior high and younger free", "About 800 animals of 130 kinds: koalas, elephants, giraffes, polar bears, red pandas, penguins", "Winter (Nov–Feb): from 9:00, last entry 16:00", "Closed Wednesdays (open if a holiday) and 29 Dec – 1 Jan", "About 3 min from Hankyu Oji-koen, 5 min from JR Nada, 10 min from Hanshin Iwaya"],
    av=dict(A(weekly=[[3, None, None]], closed=[["2026-12-29", "2027-01-01"]], hours="9:00–16:30 in winter (last entry 16:00)", price="Adults ¥600", status="verified", checked="2026-12-24", src=KK2, note="Animals, fees, hours, closing days, renovation and access read on the Hyogo tourism page (hyogo-tourism.jp) on 24 Dec 2026. Renovation works until 2030 may close some areas."), src_url="https://www.hyogo-tourism.jp/world/spot/detail_1012.html"),
    q="神戸市立王子動物園")
NS = "nara-station-jr-or-kintetsu"
add("nara-national-museum", "Nara National Museum (Buddhist statues, indoors)", "sight", "Nara", NS,
    "Stand among nearly 100 Buddhist statues in Nara Park's national museum: the indoor half of a Nara day, warm when it's cold out.",
    "The Nara National Museum sits in Nara Park, on the way between Kintetsu-Nara Station and Todai-ji, and is the place to see Buddhist art up close: close to 100 Buddhist sculptures are on permanent display, along with paintings and other treasures. A newer hall holds special exhibitions twice a year, including the famous Shoso-in treasures show in late October and early November. Admission is cheap for adults and free for school-age children. It's about 15 minutes on foot from Kintetsu-Nara along Noboriōji street, so it pairs well with the deer and the Great Buddha on a cold or wet day.",
    "1–2 hours", ["museum", "history", "culture", "indoor", "rainy", "daytrip"], al=["Nara National Museum", "Nara Kokuritsu Hakubutsukan", "Narahaku", "Nara Buddhist Sculpture Hall"],
    hl=["Close to 100 Buddhist sculptures on permanent display", "Adults ¥700, university ¥350, high school and younger free (special exhibitions cost more)", "9:30–17:00, last entry 16:30", "Closed Mondays (next day if a holiday) and 28 Dec – 1 Jan", "About 15 min on foot from Kintetsu-Nara, or the city loop bus No. 2 to Himuro-jinja/Kokuritsu Hakubutsukan"],
    av=dict(A(weekly=[[1, None, None]], closed=[["2026-12-28", "2027-01-01"]], hours="9:30–17:00 (last entry 16:30)", price="Adults ¥700", status="verified", checked="2026-12-24", src=NS, note="Collection, fees, hours, closing days and access read on the Nara City Tourism Association page (narashikanko.or.jp) on 24 Dec 2026."), src_url="https://narashikanko.or.jp/en/spot/museum/narakokuritsu-hakubutsukan"),
    q="奈良国立博物館")

# 24 Dec 2026, second run of the day (daily Discover task, winter focus: Osaka). Facts from official pages read 24 Dec (src_url).
LB = "lake-biwa-which-station-for-the-water"
add("hikone-castle", "Hikone Castle (an original keep by Lake Biwa)", "sight", "Hikone", LB,
    "Climb the steep wooden stairs of one of Japan's few original castle keeps, a National Treasure above Lake Biwa, then walk down to the Genkyu-en garden below it.",
    "Hikone Castle stands on a hill in Hikone, on the east shore of Lake Biwa, and its keep is one of the castle towers that survive from the Edo period rather than a modern rebuild. It was designated a National Treasure in 1952; the keep is 20.5 m tall including its 5 m stone base. Inside are the original steep wooden stairs and beams, and around it the stone walls, gates and turrets of the castle hill. Below the hill lies Genkyu-en, the lords' former garden, and by the front gate the Hikone Castle Museum. The shortest walk around takes a little under an hour. It's about 15 minutes on foot from JR Hikone Station, which is about 50 minutes from Kyoto by train and 5 minutes from Maibara, where the Shinkansen stops.",
    "1–2 hours", ["history", "castle", "daytrip", "photo", "culture"], al=["Hikone Castle", "Hikone-jo", "Hikonejo", "Genkyuen", "Genkyu-en Garden", "Hikone Castle Museum"],
    tt="JR Kyoto → Hikone about 50 min",
    hl=["Original Edo-period keep, a National Treasure since 1952 (20.5 m with its stone base)", "Set ticket for the castle, Genkyu-en garden and Hikone Castle Museum: adults ¥1,500, school children ¥550", "Castle open every day of the year; front-gate ticket booth 8:30–16:30", "The museum by the gate closes 25–31 Dec and on some days for exhibition changes", "About 15 min on foot from JR Hikone Station (about 50 min from Kyoto, 5 min from Maibara)"],
    av=dict(A(hours="Ticket booth 8:30–16:30", price="Castle + garden + museum ¥1,500", status="partial", checked="2026-12-24", src=LB, note="Keep, National Treasure date, ticket booths and visit length read on the castle's own site (hikonecastle.com); the set ticket, museum closing days and access from JR Hikone on the Hikone Castle Museum's official page (hikone-castle-museum.jp), both read 24 Dec 2026. The castle-only ticket price isn't given on those pages."), src_url="https://hikone-castle-museum.jp/en/guide"),
    q="彦根城")
AU = "akashi-uonotana-at-2pm"
add("maiko-promenade", "Maiko Marine Promenade (glass floor under the Akashi Kaikyo Bridge)", "views", "Kobe", AU,
    "Walk out 150 m under the world-class Akashi Kaikyo Bridge and look down through a glass floor at the sea, 47 m below.",
    "The Akashi Kaikyo Bridge, 3,911 m long, links Kobe with Awaji Island across the Akashi Strait. On the Kobe side, by Maiko Park, the Maiko Marine Promenade takes you inside the bridge's structure: a walkway about 47 m above the sea that runs out about 150 m from the shore, with glass floor panels where you see the water straight below and the strait opening out on both sides. It's indoors-and-out, cheap and short, so it fits into a Kobe or Akashi day, and it's about 5 minutes on foot from JR Maiko Station. If you want more, Bridge World is a separate guided tour (age 13 and up) that climbs to the top of a tower, 300 m above the sea.",
    "45 min–1 hour", ["views", "photo", "daytrip", "budget", "kids"], al=["Maiko Marine Promenade", "Akashi Kaikyo Bridge", "Akashi-Kaikyo Bridge", "Maiko Park", "Bridge World", "Akashi Strait bridge walk"],
    hl=["Walkway about 47 m above the sea, about 150 m out from the shore, with a glass floor", "Adults ¥250 weekdays, ¥300 weekends and holidays; high school and younger free", "9:00–18:00, last entry 17:30", "Oct–Mar closed on the 2nd Monday (next day if a holiday) and 29–31 Dec", "About 5 min on foot from JR Maiko Station, 12 min from Sanyo Maiko-koen"],
    av=dict(A(closed=[["2026-12-29", "2026-12-31"]], hours="9:00–18:00 (last entry 17:30)", price="Adults ¥250–300", status="verified", checked="2026-12-24", src=AU, note="Bridge length, promenade height and glass floor, fees, hours, closing days and walking times read on the Hyogo tourism page (hyogo-tourism.jp) on 24 Dec 2026. From October to March it also closes on the second Monday of each month."), src_url="https://www.hyogo-tourism.jp/world/spot/detail_1027.html"),
    q="舞子海上プロムナード")
KM2 = "kuromon-market-osaka-worth-it"
add("den-den-town", "Nipponbashi Den Den Town (anime, games and retro shops)", "town", "Nipponbashi", KM2,
    "Dig through anime figures, retro video games, trading cards and electronics parts along a 1 km arcade of more than 150 shops, a few minutes from Namba: Osaka's answer to Akihabara, and dry when it rains.",
    "Den Den Town is the shopping district along Sakaisuji in Nipponbashi, south-east of Namba, where more than 150 shops line an arcade about a kilometre long. It began as Osaka's electronics street and still sells audio gear, parts and second-hand and junk electronics, but today most visitors come for manga, anime goods, figures, games, trading card games and plastic models. It's the place to look for retro consoles and cartridges, rare figures or a card you can't find at home. Shop hours vary, so it's best from late morning. It's about 5 minutes on foot from Nippombashi Station (Exit 5) or Namba Station (Midosuji Line, Exit 4), and Kuromon Market is right next door, so the two make an easy indoor half day.",
    "1.5–3 hours", ["shopping", "anime", "games", "indoor", "rainy", "local"], al=["Den Den Town", "Denden Town", "Nipponbashi Den Den Town", "Nippombashi Denden Town", "Nipponbashi", "Osaka Akihabara", "Ota Road"],
    hl=["More than 150 shops along an arcade about 1 km long", "Manga, anime, figures, games, trading cards, plastic models, electronics and parts, second-hand and junk goods", "Hours vary by shop", "About 5 min on foot from Nippombashi Station (Exit 5) or Namba (Midosuji Line, Exit 4); Ebisucho Station is at the south end", "Kuromon Market is next door"],
    av=dict(A(hours="Varies by shop", price="Free to walk", status="verified", checked="2026-12-24", src=KM2, note="Number of shops, length, what's sold, hours and access read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 24 Dec 2026."), src_url="https://osaka-info.jp/en/spot/nippombashi-denden-town/"),
    q="日本橋電気街")
WL2 = "osaka-winter-lights-2026"
add("nakanoshima-museum", "Nakanoshima Museum of Art, Osaka (Modigliani to Japanese design)", "sight", "Nakanoshima", WL2,
    "Spend a cold or wet afternoon in Osaka's black-box art museum on Nakanoshima: Modigliani, Yuzo Saeki and Japanese design under one roof, by the river.",
    "The Nakanoshima Museum of Art opened in February 2022 on Nakanoshima, the island between two rivers in central Osaka, in a large black building designed around the idea of a 'passage', with open walkways inside. Its collection covers Western and Japanese paintings, prints, photography, sculpture and design, including works by Amedeo Modigliani, Yuzo Saeki and the Gutai artist Jiro Yoshihara, and it holds several large exhibitions a year. Prices depend on the exhibition. It's about 5 minutes on foot from Watanabebashi Station (Keihan Nakanoshima Line), and after dark the Nakanoshima lights along the river are close by.",
    "1.5–2 hours", ["museum", "art", "indoor", "rainy", "culture"], al=["Nakanoshima Museum of Art", "Nakanoshima Museum of Art Osaka", "Osaka Nakanoshima Museum of Art", "Nakanoshima Bijutsukan", "Osaka museum of art Nakanoshima"],
    hl=["Opened in February 2022; Western and Japanese art, photography and design", "Works by Modigliani, Yuzo Saeki and Jiro Yoshihara", "10:00–17:00, last entry 16:30 (may change with exhibitions)", "Closed Mondays (next weekday if a holiday); price depends on the exhibition", "About 5 min from Watanabebashi (Keihan, Exit 2); 10 min from Higobashi (Yotsubashi Line, Exit 4)"],
    av=dict(A(weekly=[[1, None, None]], hours="10:00–17:00 (last entry 16:30)", price="Varies by exhibition", status="partial", checked="2026-12-24", src=WL2, note="Opening date, collection, hours, closing day and access read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 24 Dec 2026. Ticket prices depend on the exhibition and aren't listed there."), src_url="https://osaka-info.jp/en/spot/nakanoshima-museum/"),
    q="大阪中之島美術館")

# 24 Dec 2026, 16:20 run (2 of 9 to Osaka/Tokyo/Hokkaido; must-book first: places with a tracked Klook ticket). Facts from official pages read 24 Dec (src_url).
KD3 = "kaiyukan-dinner-after-the-aquarium"
add("sakishima-observatory", "Sakishima Cosmo Tower Observatory (Osaka Bay at night)", "views", "Bay Area", KD3,
    "Watch the sun go down over Osaka Bay from 252 m up, with Awaji Island, the Akashi Kaikyo Bridge and Kansai Airport around you; open until 22:00.",
    "The observatory sits at the top of the Sakishima Building (Cosmo Tower) in Osaka's bay area, 252 m above the ground, and it looks all the way around: the Osaka Bay coast, Awaji Island, the Akashi Kaikyo Bridge and Kansai International Airport. It's open late, 11:00–22:00 (last entry 21:30), and the Osaka tourism bureau recommends the evening and night views, so time it for sunset. Admission is ¥1,500 and it's free with the Osaka e-pass. Closed on Mondays (the next day if Monday is a holiday). It's 3 minutes on foot from Trade Center-mae Station on the Nanko Port Town Line, or 7 minutes from Cosmosquare on the Chuo Line, in the same bay area as Kaiyukan and the Tempozan wheel.",
    "45 min–1 hour", ["views", "night", "photo", "indoor", "rainy"], al=["Sakishima Cosmo Tower", "Cosmo Tower", "Sakishima Observatory", "Osaka Prefectural Government Sakishima Building", "WTC Cosmo Tower"],
    hl=["252 m up, 360° over Osaka Bay, Awaji Island, the Akashi Kaikyo Bridge and Kansai Airport", "11:00–22:00, last entry 21:30", "Closed Mondays (next day if Monday is a holiday)", "Admission ¥1,500; free with the Osaka e-pass", "3 min on foot from Trade Center-mae (Nanko Port Town Line); 7 min from Cosmosquare (Chuo Line)"],
    av=dict(A(weekly=[[1, None, None]], hours="11:00–22:00 (last entry 21:30)", price="¥1,500", status="verified", checked="2026-12-24", src=KD3, note="Height, view, hours, closing day, price and access read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 24 Dec 2026."), src_url="https://osaka-info.jp/en/spot/osaka-goverment-sakishima-building/"),
    q="大阪府咲洲庁舎")

# 24 Dec 2026, 18:20 run (2 of 9 to Osaka/Tokyo/Hokkaido; must-book first). Facts from our Kaiyukan and Amazing Pass guides.
KT = "kaiyukan-tickets-best-time-to-visit"
add("santa-maria-cruise", "Santa Maria sailing-ship cruise (Osaka Bay)", "experience", "Bay Area", KT,
    "Sail around Osaka Bay for 45 minutes on a replica of Columbus's flagship, twice the size of the original, from the wharf beside Kaiyukan.",
    "The Santa Maria is a sailing-ship replica, twice the size of Columbus's flagship, that does 45-minute cruises around Osaka Bay from Kaiyukan West Wharf, next to the aquarium and the Tempozan Ferris wheel. Adults pay ¥2,000, and a set with Kaiyukan admission is ¥4,300. The day cruise is included in the Osaka Amazing Pass, along with the Ferris wheel and the Captain Line, so with a pass the aquarium is the only thing here you pay for. In winter, check before you count on it: the day cruise doesn't sail on 31 December or from 12 January to 5 February 2027 while the ship is in maintenance. On the night of 31 December it runs a Countdown Cruise into the New Year instead.",
    "45 min", ["boat", "views", "kids", "family", "cruise"], al=["Santa Maria", "Santa Maria cruise", "Santa Maria sailing ship", "Osaka Bay cruise", "Kaiyukan West Wharf"],
    hl=["45-minute cruise around Osaka Bay from Kaiyukan West Wharf", "Adults ¥2,000; set with Kaiyukan admission ¥4,300", "Included in the Osaka Amazing Pass (day cruise)", "No day cruise 31 Dec and 12 Jan – 5 Feb 2027 (maintenance)", "Countdown Cruise on the night of 31 December"],
    av=A(closed=[["2026-12-31", "2026-12-31"], ["2027-01-12", "2027-02-05"]], price="Adults ¥2,000", status="partial", checked="2026-12-24", src=KT, note="Length, fares, pass and winter closures from our Kaiyukan tickets guide, Kaiyukan dinner guide and Osaka Amazing Pass guide (checked December 2026). Daily sailing times change and aren't in our guides."),
    q="海遊館")

# 24 Dec 2026, 20:20 run (Ling 24 Dec 14:55 speed-up: 7 to one city = NARA, must-sees first). Facts from our Nara guides or official pages read 24 Dec (src_url).
NL = "nara-todaiji-kasuga-isuien-walking-loop"
add("isuien", "Isuien Garden (Todai-ji's gate as borrowed scenery)", "sight", "Nara", NL,
    "Start your Nara morning in a quiet stroll garden where the pond frames Todai-ji's great gate and three mountains, before the day-trippers arrive.",
    "Isuien is two gardens in one, just west of Todai-ji: a small front garden from the 1670s, made by a merchant who traded Nara linen, and a bigger rear garden from the Meiji period. Stand at the pond in the rear garden and look past the trees: the mountains behind are Wakakusa-yama, Kasuga-okuyama and Mikasa-yama, and the big tiled roof in front of them is Todai-ji's Nandaimon gate, borrowed as scenery by the garden's Meiji-era owner. The ¥1,200 ticket includes the Neiraku Museum of East Asian art inside. Allow about 45 minutes. It's about 15 minutes on foot east of Kintetsu-Nara, so it makes the calm first stop of a loop with Todai-ji, Nigatsudo and Kasuga Taisha. The paths are stepping stones, and the garden says it can't take wheelchairs.",
    "About 45 min", ["garden", "quiet", "photo", "culture", "daytrip"], al=["Isuien", "Isuien Garden", "Isui-en", "Neiraku Museum", "依水園"],
    hl=["Two gardens: a 1670s front garden and a Meiji-period rear garden that borrows Todai-ji's Nandaimon gate and three mountains as scenery", "Adults ¥1,200, including the Neiraku Museum", "9:30–16:30 (last entry 16:00); closed Tuesdays", "Closed 25 Dec – 8 Jan this winter; the museum stays shut until 23 Jan", "About 15 min on foot from Kintetsu-Nara; stepping-stone paths, no wheelchairs"],
    av=A(weekly=[[2, None, None]], closed=[["2026-12-25", "2027-01-08"]], hours="9:30–16:30 (last entry 16:00)", price="Adults ¥1,200", status="verified", checked="2026-12-16", src=NL, note="Fee, hours, closing days and the walk from Kintetsu-Nara from our Todai-ji, Kasuga and Isuien loop guide (checked 16 Dec 2026) and Nara in winter guide."),
    q="依水園", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/a/af/Isuien_and_Nandaimon.JPG/1280px-Isuien_and_Nandaimon.JPG", "Photo: Kimon Berlin (Gribeco), CC BY-SA 4.0, via Wikimedia Commons"))
ND = "nara-day-trip-or-one-night"
add("kofukuji", "Kofuku-ji (Nara's first temple off the station)", "sight", "Nara", ND,
    "Walk into the old Fujiwara clan temple five minutes from Kintetsu-Nara, with its octagonal halls, three-storied pagoda and the famous Asura statue in the treasure hall.",
    "Kofuku-ji was one of the seven great temples of the Nara era and the family temple of the powerful Fujiwara clan, who moved it here from Asuka in 710. Most of it burned in 1180, and what stands now, the Central Golden Hall, the Eastern Golden Hall, the octagonal Northern and Southern Round Halls, a three-storied pagoda and the Treasure Hall, dates largely from the 13th century or later. The Treasure Hall holds many famous Nara-era Buddhist sculptures, best known of all the Asura statue. One thing to know before you go: the five-storied pagoda is under a long repair and covered, so you can't see it from outside. Kofuku-ji is about 5 minutes on foot from Kintetsu-Nara, at the edge of Nara Park, so it's the natural first stop before the deer and Todai-ji.",
    "45 min–1 hour", ["temple", "history", "culture", "daytrip", "photo"], al=["Kofukuji", "Kofuku-ji", "Kohfukuji", "Kofukuji National Treasure Museum", "Kofukuji Treasure Hall", "Asura statue", "興福寺"],
    hl=["Nara-era temple of the Fujiwara clan, moved here in 710", "Treasure Hall with famous Nara-era sculptures, including the Asura statue", "9:00–17:00, last entry 16:45; open all year", "Five-storied pagoda under a long repair and covered", "About 5 min on foot from Kintetsu-Nara; city loop bus to Kencho-mae from JR Nara (about 5 min)"],
    av=dict(A(hours="9:00–17:00 (last entry 16:45)", price="Fee for the halls", status="partial", checked="2026-12-24", src=ND, note="History, halls, statues, hours and access read on the Nara City Tourism Association page (narashikanko.or.jp) on 24 Dec 2026; the covered pagoda also in our Nara day-trip guide. The page says an admission fee applies but gives no amounts."), src_url="https://narashikanko.or.jp/en/spot/detail_10029.html"),
    q="興福寺")
NP = "nara-park-from-umeda-or-namba"
add("yoshikien", "Yoshikien Garden (free moss and tea gardens)", "sight", "Nara", NP,
    "Slip into a free garden of moss, a pond and a tea-ceremony garden on the grounds of an old Kofuku-ji sub-temple, with Mount Wakakusa and Mount Kasuga behind.",
    "Yoshikien is a classical Japanese garden on the site of a former sub-temple of Kofuku-ji, right next to Isuien near Todai-ji. It has a pond garden, a moss garden that the Nara City Tourism Association calls particularly beautiful, and a tea-ceremony garden, and it borrows Mount Kasuga and Mount Wakakusa as its backdrop. Entry is free, which makes it an easy half hour between the deer and the Great Buddha. The tea room can be used only with a reservation. It's open 9:00–17:00 (last entry 16:30) and closes for a few days at the end of February. About 10 minutes on foot from Kintetsu-Nara, or 3 minutes from the Kencho-higashi stop on the city loop bus; there's no car park.",
    "30–45 min", ["garden", "free", "quiet", "photo", "daytrip"], al=["Yoshikien", "Yoshiki-en", "Yoshikien Garden", "吉城園"],
    hl=["Pond, moss and tea-ceremony gardens on a former Kofuku-ji sub-temple site", "Free entry", "9:00–17:00, last entry 16:30", "Closed 24–28 February", "About 10 min on foot from Kintetsu-Nara; 3 min from Kencho-higashi (city loop bus); no parking"],
    av=dict(A(closed=[["2027-02-24", "2027-02-28"]], hours="9:00–17:00 (last entry 16:30)", price="Free", status="verified", checked="2026-12-24", src=NP, note="Gardens, free entry, hours, closing days, tea-room reservations and access read on the Nara City Tourism Association page (narashikanko.or.jp) on 24 Dec 2026."), src_url="https://narashikanko.or.jp/en/spot/park/yoshikien"),
    q="吉城園")
NW = "nara-in-winter-2026-2027"
add("heijo-palace", "Heijo Palace Site (walk the grounds of Japan's 8th-century capital)", "sight", "Nara", NW,
    "Walk across the wide, open grounds of Japan's old imperial palace, between the rebuilt Suzaku Gate and the Daigokuden ceremonial hall, for free.",
    "The Heijo Palace Site is the World Heritage site at the north end of Heijo-kyo, the capital of Japan in the Nara period. It covers about 120 hectares, where the imperial palace and the government offices once stood, ringed by earthworks, moats and 12 gates. Since 1959 it has been excavated, and parts have been rebuilt: the Daigokuden, the hall for state ceremonies, the Toin Garden where aristocrats held banquets, and Suzakumon, the main gate. The whole area has been open since 1998, and the Heijokyo Izanaikan museum explains how the capital was built and how people lived. Entry is free; hours vary by building. It's 16 minutes by Nara Kotsu bus from Kintetsu-Nara to Suzakumon-hiroba-mae, or about 20 minutes on foot from Kintetsu Yamato-Saidaiji.",
    "1.5–2 hours", ["history", "free", "walk", "photo", "daytrip"], al=["Heijo Palace", "Heijo Palace Site", "Heijo-kyo", "Nara Palace Site Historical Park", "Suzakumon", "Suzaku Gate", "Daigokuden", "Heijokyo Izanaikan", "平城宮跡"],
    t=16, tt="Nara Kotsu bus from Kintetsu-Nara to Suzakumon-hiroba-mae, 16 min",
    hl=["World Heritage site of the 8th-century imperial palace, about 120 hectares", "Rebuilt Suzakumon gate, Daigokuden hall and Toin Garden; Heijokyo Izanaikan museum", "Free entry; hours and closing days vary by building", "Bus from Kintetsu-Nara to Suzakumon-hiroba-mae, 16 min (22 min from JR Nara)", "About 20 min on foot from Kintetsu Yamato-Saidaiji (South Exit)"],
    av=dict(A(price="Free", status="partial", checked="2026-12-24", src=NW, note="Size, history, restored buildings, free entry and access read on the Nara City Tourism Association page (narashikanko.or.jp) on 24 Dec 2026. Hours and closing days differ by building and aren't on that page."), src_url="https://narashikanko.or.jp/en/spot/detail_10041.html"),
    q="平城宮跡歴史公園")
add("yakushiji", "Yakushi-ji (Nara's original East Pagoda)", "sight", "Nara", ND,
    "See Nara's other great temple, with its original East Pagoda and halls rebuilt in the old style, right in front of Kintetsu Nishinokyo Station.",
    "Yakushi-ji was founded in 680 by Emperor Tenmu to pray for his empress's recovery and moved to Nishinokyo in 718, when the capital moved to Nara. Fires took most of its buildings over the centuries and they have been rebuilt in their old style, but the East Pagoda still stands in its original state. The temple holds nine National Treasures and 26 Important Cultural Properties. The paid area includes the Kondo (main hall), the Daikodo and the Toindo; seeing all the halls takes more than an hour, and only cash is accepted. Toshodai-ji is a 10–15 minute walk away, so the two make one easy half day.",
    "1–1.5 hours", ["temple", "history", "culture", "daytrip", "photo"], al=["Yakushiji", "Yakushi-ji", "Yakushiji Temple", "Nishinokyo", "薬師寺"],
    hl=["Founded 680, here since 718; the East Pagoda is original", "Nine National Treasures and 26 Important Cultural Properties", "Kondo, Daikodo and Toindo: adults ¥1,000, junior and senior high ¥600, elementary ¥200; cash only", "9:00–17:00, reception closes 16:30; open all year", "In front of Kintetsu Nishinokyo Station; about 18 min by bus from JR Nara or Kintetsu-Nara"],
    av=dict(A(hours="9:00–17:00 (reception to 16:30)", price="Adults ¥1,000", status="verified", checked="2026-12-24", src=ND, note="History, treasures, hours and access read on the Nara City Tourism Association page (narashikanko.or.jp); fees, cash only and visit length on the temple's own visitor page (yakushiji.or.jp), both 24 Dec 2026. Areas open to the public vary by time of year."), src_url="https://www.yakushiji.or.jp/en/information/"),
    q="薬師寺")
add("toshodaiji", "Toshodai-ji (Ganjin's temple and its 8th-century Golden Hall)", "sight", "Nara", ND,
    "Stand in front of the Golden Hall that the Chinese monk Ganjin's temple has kept since the Nara period, a quiet 10-minute walk from Yakushi-ji.",
    "Toshodai-ji was founded in 759 by Ganjin (Jianzhen), the Chinese monk who came to Japan at Emperor Shomu's invitation to teach the Buddhist precepts. Its Kondo, the Golden Hall with its sweeping 'Tenpyo roof', is a National Treasure and the temple calls it the greatest Tempyo-era building still standing; the Lecture Hall, once part of the imperial palace, and the treasure storehouses also survive from the Nara period. The temple owns 17 National Treasures. Ganjin's own seated statue is shown only a few days a year, in early June. Open every day 8:30–17:00 (last entry 16:30). It's 10 minutes on foot from Kintetsu Nishinokyo, or 17 minutes by bus from JR Nara or Kintetsu-Nara.",
    "45 min–1 hour", ["temple", "history", "quiet", "culture", "daytrip"], al=["Toshodaiji", "Toshodai-ji", "Toshodaiji Temple", "Ganjin", "唐招提寺"],
    hl=["Founded 759 by the Chinese monk Ganjin", "Golden Hall (Kondo) from the Nara period, a National Treasure; 17 National Treasures in all", "8:30–17:00, last entry 16:30; open all year", "Ganjin's statue is shown only a few days in early June", "10 min on foot from Kintetsu Nishinokyo; 17 min by bus from JR Nara or Kintetsu-Nara"],
    av=dict(A(hours="8:30–17:00 (last entry 16:30)", price="Admission fee", status="partial", checked="2026-12-24", src=ND, note="History, Golden Hall, hours and access read on the Nara City Tourism Association page (narashikanko.or.jp); buildings, National Treasures and the Ganjin statue days on the temple's own English page (toshodaiji.jp), both 24 Dec 2026. Neither gives the fee amount."), src_url="https://narashikanko.or.jp/en/spot/detail_10008.html"),
    q="唐招提寺")
add("shin-yakushiji", "Shin-Yakushi-ji (the Twelve Heavenly Generals)", "sight", "Nara", ND,
    "Step into the main hall of a small temple south of Nara Park, where twelve 8th-century guardian generals ring a wooden Medicine Buddha.",
    "Shin-Yakushi-ji is a healing temple just south of Nara Park, built by Empress Komyo to pray for Emperor Shomu when he had an eye illness. In the main hall the Medicine Buddha, Yakushi Nyorai, carved from a single piece of wood, sits in the middle of a ring of twelve standing guardian generals, the Juni Shinsho, from the 8th century and believed to be the oldest such set in Japan. Look out for the bell, which first hung at Gangoji: local legend says the scratches on it are claw marks from a fight with a demon. It's about 5 minutes on foot south of Nara Park, so it adds a quiet hour to a Kasuga Taisha or Naramachi walk; from the stations it's about 30 minutes on foot from Kintetsu-Nara, or take a bus to the Wariishicho stop.",
    "30–45 min", ["temple", "history", "quiet", "culture", "daytrip"], al=["Shin-Yakushiji", "Shinyakushiji", "Shin Yakushi-ji", "Twelve Heavenly Generals", "Juni Shinsho", "新薬師寺"],
    hl=["Built by Empress Komyo to pray for Emperor Shomu's recovery", "Medicine Buddha carved from one piece of wood, ringed by twelve 8th-century guardian generals", "The bell with 'demon claw marks' came from Gangoji", "About 5 min on foot south of Nara Park; 30 min on foot from Kintetsu-Nara", "Buses from JR Nara and Kintetsu-Nara to Wariishicho"],
    av=dict(A(status="partial", checked="2026-12-24", src=ND, note="History, statues, bell and access read on the Japan National Tourism Organization page (japan.travel) on 24 Dec 2026. Hours and fee aren't on that page."), src_url="https://www.japan.travel/en/spot/1010/"),
    q="新薬師寺")

# 24 Dec 2026, 22:20 run (Ling 14:55 speed-up: 7 to one city = KOBE, in the Osaka region as Beyond Osaka). Facts from our Kobe guides or official pages read 24 Dec (src_url).
KB = "kobe-kitano-and-waterfront-in-one-day"
add("nankinmachi", "Nankinmachi (Kobe's Chinatown)", "town", "Kobe", KB,
    "Graze your way through Kobe's compact Chinatown under red gates and lanterns: steamed pork buns at the shop said to have sold Japan's first, fried soup dumplings, and a photo in the central square.",
    "Nankinmachi is one of Japan's three big Chinatowns, a compact grid about 270 m east to west and 110 m north to south between Motomachi and the harbour, with crimson gates, lanterns and a central square. People come to snack as they go: butaman steamed pork buns, xiaolongbao and their fried cousins, and sit-down Chinese dishes. Roshoki, said to have sold the first butaman in Japan, has made them since 1915 (minimum three buns, cash only); its weekend queue can reach an hour, so on a weekday go early. It's about 5 minutes on foot from JR/Hanshin Motomachi, and Kobe Port Tower is about 13 minutes' walk further on.",
    "1 hour", ["food", "town", "walk", "photo", "daytrip", "free"], al=["Nankinmachi", "Nankin-machi", "Kobe Chinatown", "Kobe China Town", "Roshoki", "南京町"],
    hl=["One of Japan's three big Chinatowns: about 270 m × 110 m of gates, lanterns and a central square", "Roshoki pork buns since 1915: minimum 3, cash only, 10:00–18:30 or until sold out", "Weekend queues for the famous buns can reach an hour; weekday mornings are quieter", "Shop hours and closing days vary by shop; free to walk", "About 5 min on foot from JR/Hanshin Motomachi; 13 min on to Kobe Port Tower"],
    av=dict(A(price="Free to walk", hours="Varies by shop", status="verified", checked="2026-12-24", src=KB, note="Size, gates, food, events and access read on the Hyogo Tourism page (hyogo-tourism.jp) on 24 Dec 2026; Roshoki, queues and walking times from our Kobe Kitano and waterfront guide (checked 9 Dec 2026). Each shop keeps its own hours."), src_url="https://www.hyogo-tourism.jp/world/spot/detail_1021.html"),
    q="南京町", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/1/15/View_of_Nankinmachi%2C_Kobe_20150920.JPG/960px-View_of_Nankinmachi%2C_Kobe_20150920.JPG", "Photo: そらみみ (Soramimi), CC BY-SA 4.0, via Wikimedia Commons"))
add("ikuta-shrine", "Ikuta Shrine (Kobe's 1,800-year-old shrine and forest)", "sight", "Kobe", KB,
    "Step off Sannomiya's shopping streets into the shrine that may have given Kobe its name, with a small forest behind it and fortunes you read by floating them on a pond.",
    "Ikuta Shrine has a history of around 1,800 years, and the name Kobe is said to come from it. It honours Wakahirume-no-Mikoto, known as a god of marriage, so you'll see couples and wedding parties. Behind the main hall is Ikuta Forest, a patch of green where a battle of the 12th-century Genpei War was fought; in it, the water mikuji fortunes show their text only when you float them on the pond. Smaller shrines in the grounds are for the god of the sea, the god of sake, and Inari with a row of red torii. The gates open 7:00 to about 17:00 (about 18:00 in summer), there's no entry fee, and it's about 10 minutes on foot from JR Sannomiya or Hankyu/Hanshin Kobe-sannomiya, so it fits at the start of a Kitano morning.",
    "30–45 min", ["shrine", "culture", "free", "history", "daytrip", "quiet"], al=["Ikuta Shrine", "Ikuta-jinja", "Ikuta Jinja", "Ikuta Forest", "Ikuta no Mori", "生田神社"],
    hl=["About 1,800 years of history; the name Kobe is said to come from the shrine", "Ikuta Forest behind the main hall; water mikuji fortunes that appear when floated on the pond", "Inari shrine with red torii, plus shrines to the gods of the sea and of sake", "Gates 7:00 to about 17:00 (about 18:00 in summer); free", "About 10 min on foot from JR Sannomiya or Hankyu/Hanshin Kobe-sannomiya"],
    av=dict(A(hours="7:00 to about 17:00", price="Free", status="verified", checked="2026-12-24", src=KB, note="History, deity, forest, shrines, water mikuji, gate hours and walking times read on the Hyogo Tourism page (hyogo-tourism.jp) on 24 Dec 2026. No entry fee is listed."), src_url="https://www.hyogo-tourism.jp/world/spot/detail_1019.html"),
    q="生田神社")
RK = "mount-rokko-night-view-back-to-osaka"
add("maya-kikuseidai", "Mount Maya Kikuseidai (Kobe's 'Million Dollar' night view)", "views", "Kobe", RK,
    "Ride a cable car and a ropeway up Mount Maya to a viewpoint about 700 m above Kobe, and watch the lights spread from Osaka to Awaji Island as dusk falls.",
    "Kikuseidai is the viewpoint at Star Station on the top of Mount Maya, about 700 m up, and its view is often counted among the three best night views in Japan: the city and the bay from Osaka in the east to Awaji Island in the west. You get up on the Maya Viewline, the Maya Cable funicular and then the Maya Ropeway, about 5 minutes each with a 2-minute walk between them; a return ticket is ¥1,560. In winter the last ropeway down is 19:50 on Fridays, weekends and holidays and 17:30 on other days, so a weekday visit means sunset rather than full dark. The line is closed on Tuesdays and stops for about three weeks of inspection each winter, so check the dates first. To reach Maya Cable-shita, take Kobe City Bus 18 from Sannomiya, Shin-Kobe or Hankyu Rokko.",
    "2–3 hours", ["views", "night", "romantic", "photo", "daytrip", "winter"], al=["Kikuseidai", "Kikusei-dai", "Mount Maya", "Mt Maya", "Mt. Maya", "Mayasan", "Maya Viewline", "Maya Ropeway", "Maya Cable", "掬星台", "摩耶山"],
    tt="Kobe City Bus 18 to Maya Cable-shita, then the Maya Cable and Maya Ropeway (about 5 min each)",
    hl=["Viewpoint about 700 m up; the view runs from Osaka to Awaji Island", "Maya Cable + Maya Ropeway, about 5 min each; ¥1,560 return", "Winter last ropeway 19:50 Fri, weekends and holidays; 17:30 other days", "Closed Tuesdays, and about three weeks of inspection each winter: check the dates", "City Bus 18 to Maya Cable-shita from Sannomiya, Shin-Kobe or Hankyu Rokko"],
    av=dict(A(weekly=[[2, None, None]], hours="Last ropeway 19:50 Fri–Sun and holidays, 17:30 other days (winter)", price="¥1,560 return", status="verified", checked="2026-12-24", src=RK, note="Winter last ropeway, Tuesday closing, fare and the winter inspection from our Mount Rokko night-view guide; height, ride times, view and Bus 18 from the Hyogo Tourism page (hyogo-tourism.jp) and Kobe's night-view page (feel-kobe.jp), read 24 Dec 2026. Inspection dates are not on those pages."), src_url="https://hyogo-tourism.jp/world/note/23"),
    q="掬星台")
add("kobe-harborland", "Kobe Harborland and umie MOSAIC (harbour lights at night)", "views", "Kobe", KB,
    "Walk the boardwalk of Kobe's harbour after dark, with the lit Mosaic Ferris wheel, Port Tower across the water and the city lights reflected in the bay.",
    "Kobe Harborland is the waterfront shopping and dining area beside JR Kobe Station, centred on the umie mall. Its seaside part, umie MOSAIC, has the feel of a foreign port town, with cafes, restaurants and small shops along a boardwalk, and the Mosaic Big Ferris Wheel is the area's symbol, especially when it lights up at night. After sunset the lit city and Kobe Port Tower across the water reflect on the harbour, which makes this the easy, free evening end to a Kobe day. Shop hours vary. It's about 10 minutes on foot from JR Kobe Station or Harborland Station (subway Kaigan Line), and JR Kobe Station is 25 minutes from Osaka.",
    "1–2 hours", ["views", "night", "romantic", "free", "walk", "shopping", "daytrip"], al=["Harborland", "Kobe Harborland", "umie", "umie MOSAIC", "Mosaic", "Mosaic Big Ferris Wheel", "神戸ハーバーランド"],
    tt="JR Osaka → JR Kobe about 25 min, then about 10 min on foot",
    hl=["Waterfront shopping and dining area around the umie mall", "umie MOSAIC boardwalk with cafes and the lit Mosaic Big Ferris Wheel", "Night views of the harbour and Kobe Port Tower; free to walk", "Shop hours vary by shop", "About 10 min on foot from JR Kobe or Harborland Station; JR Kobe → Osaka 25 min"],
    av=dict(A(price="Free to walk", hours="Varies by shop", status="verified", checked="2026-12-24", src=KB, note="What's there, night view, shop hours and walking times read on the Hyogo Tourism page (hyogo-tourism.jp) on 24 Dec 2026; JR Kobe → Osaka 25 min from our Kobe Kitano and waterfront guide."), src_url="https://www.hyogo-tourism.jp/world/spot/detail_1007.html"),
    q="神戸ハーバーランド")
add("kobe-anpanman", "Kobe Anpanman Children's Museum & Mall", "family", "Kobe", KB,
    "Take small children to meet Anpanman: live stage shows, the Anpanman ride and play areas upstairs, and a free mall of character bread and goods downstairs, by Kobe's harbour.",
    "The Kobe Anpanman Children's Museum & Mall is built around Anpanman, the bread-headed hero of Japan's long-running children's cartoon, and it's aimed at toddlers and young children. The paid museum on the second floor has stage shows with Anpanman and his friends, the Anpanman ride and play equipment such as a slide and a ball pool. The first-floor mall is free to enter, with a bakery of Anpanman character bread, cafes and limited-edition goods. Museum entry is ¥2,000–2,500 per person from age 1, on a date-and-time web ticket bought in advance. From November to February it opens 10:00–17:00 (last museum entry 16:00). Strollers aren't allowed inside the museum. It's about 8 minutes on foot from JR Kobe or Harborland Station, next to Harborland.",
    "2–3 hours", ["kids", "family", "indoor", "rainy", "daytrip"], al=["Anpanman Museum", "Kobe Anpanman Museum", "Kobe Anpanman Children's Museum", "Anpanman Children's Museum & Mall", "神戸アンパンマンこどもミュージアム"],
    hl=["Stage shows, the Anpanman ride, slide and ball pool in the museum (2nd floor)", "Mall with character bread, cafes and goods: free to enter", "Museum ¥2,000–2,500 per person from age 1; date-and-time web ticket needed", "Nov–Feb 10:00–17:00, last museum entry 16:00; no strollers inside the museum", "About 8 min on foot from JR Kobe or Harborland Station"],
    av=dict(A(hours="10:00–17:00 Nov–Feb (last museum entry 16:00)", price="¥2,000–2,500 per person (age 1+)", reserve="required", rnote="Museum entry needs a date-and-time web ticket, on sale four weeks ahead.", status="verified", checked="2026-12-24", src=KB, note="Prices, web tickets and the free mall on the museum's own ticket page (kobe-anpanman.jp/guide); Nov 2026 – Feb 2027 hours on its own notice; access and stroller rule in its official English brochure, all read 24 Dec 2026. Closing days are on a separate calendar page."), src_url="https://www.kobe-anpanman.jp/en/"),
    q="神戸アンパンマンこどもミュージアム")
add("kobe-suma-seaworld", "Kobe Suma Sea World (orca and dolphin shows)", "family", "Suma", KB,
    "Watch an orca performance by the sea in Suma, then walk through floors of penguins, sea lions, jellyfish and coral at western Kobe's marine park.",
    "Kobe Suma Sea World is the marine park on the Suma beachfront in western Kobe. The Orca Stadium runs orca performances several times a day, there's a Dolphin Stadium, and AQUALIVE has floors of habitats: tropical fish, coral, jellyfish, penguins, sea lions, seals and sea turtles, plus a daily Penguin Walk. Tickets are priced by date: an adult day ticket is ¥2,900 on most December–March days and a little more in school holidays, children ¥1,700–1,800, and they can be bought online up to two months ahead. It's about 5 minutes on foot from JR Sumakaihinkoen, and roughly 50 minutes from Osaka.",
    "3–4 hours", ["kids", "family", "animals", "indoor", "daytrip"], al=["Kobe Suma Sea World", "Suma Sea World", "Suma Aqualife Park", "Sumaqua", "神戸須磨シーワールド"],
    t=50, tt="Roughly 50 min from Osaka; about 5 min on foot from JR Sumakaihinkoen",
    hl=["Orca performances several times a day; Dolphin Stadium", "AQUALIVE: penguins, sea lions, seals, sea turtles, jellyfish and coral", "Adults ¥2,900 on most Dec–Mar days (more in school holidays); children ¥1,700–1,800", "Closed 19–21 Jan; hours vary by date (often 10:00–18:00)", "About 5 min on foot from JR Sumakaihinkoen; 10 min from Sanyo Tsukimiyama"],
    av=dict(A(closed=[["2027-01-19", "2027-01-21"]], hours="Varies by date (about 10:00–18:00)", price="Adults from ¥2,900 (Dec–Mar)", status="verified", checked="2026-12-24", src=KB, note="Areas and show times on the park's own facility pages; date-tier prices, hours calendar and closing days on its own price and hours pages; stations, walking times and '50 minutes from Osaka' on its access page (kobesuma-seaworld.jp), all read 24 Dec 2026."), src_url="https://www.kobesuma-seaworld.jp/en/guide/price_ticket/"),
    q="神戸須磨シーワールド")
add("kobe-earthquake-museum", "Disaster Reduction and Human Renovation Institution (Kobe earthquake museum)", "sight", "Kobe", KB,
    "Understand what happened to Kobe at 5:46 on 17 January 1995: a short film in a darkened theatre, memories of the quake and the rebuilding, and hands-on floors on staying safe.",
    "This museum, often called the Kobe Earthquake Memorial Museum, tells the story of the Great Hanshin-Awaji Earthquake of 1995 and what the city learned from it. In the West Building you start on the 4th floor with the film 'The Impact of 5:46', which recreates the quake with images, sound and light in a darkened room, then move down through 'Memories of the Earthquake' and the hands-on disaster-prevention floors; the East Building adds a science field and 'Run for Your Life!'. Exhibits are mainly in Japanese, with English subtitles on some videos, free translation devices and volunteer interpreters. Allow about 2 hours. It's open 9:30–17:30 (last entry 16:30), closed Mondays and over New Year; both buildings cost ¥650 for adults, and school-age children are free. The bus from Sannomiya takes about 10 minutes.",
    "About 2 hours", ["museum", "history", "indoor", "rainy", "daytrip"], al=["Disaster Reduction and Human Renovation Institution", "DRI", "Hito to Bosai Mirai Center", "Kobe Earthquake Memorial Museum", "Great Hanshin-Awaji Earthquake Memorial", "人と防災未来センター"],
    tt="Bus from Sannomiya to the Hito to Bosai Mirai Center stop, about 10 min",
    hl=["The story of the 1995 Great Hanshin-Awaji Earthquake and the rebuilding", "Film 'The Impact of 5:46' in a darkened 4th-floor theatre; hands-on disaster-prevention floors", "Adults ¥650 (both buildings); high school and younger free; free on the 17th of each month", "9:30–17:30 (last entry 16:30); closed Mondays and end of Dec – early Jan", "Bus from Sannomiya about 10 min; mainly Japanese, English subtitles and volunteer interpreters"],
    av=dict(A(weekly=[[1, None, None]], hours="9:30–17:30 (last entry 16:30)", price="Adults ¥650", status="partial", checked="2026-12-24", src=KB, note="Hours, Monday and New Year closing, fees and free days on the museum's own opening-times page (dri.ne.jp/en/guide/info); exhibits and language help on its FAQ page; visit length and the bus from Sannomiya on the Japan National Tourism Organization page (japan.travel), all read 24 Dec 2026. The exact New Year closing dates aren't given."), src_url="https://www.dri.ne.jp/en/guide/info/"),
    q="人と防災未来センター")

# 25 Dec 2026, 02:20 run (1 Osaka, Beyond Osaka: Nara). Facts from the JNTO and Nara Prefecture pages read 25 Dec (src_url).
add("horyuji", "Horyu-ji (the world's oldest wooden buildings, Nara)", "sight", "Ikaruga", "nara-day-trip-or-one-night",
    "Stand in front of the oldest surviving wooden buildings in the world, Prince Shotoku's temple in the countryside south-west of Nara, on the JR line from Osaka.",
    "Horyu-ji was founded in the early 7th century by Empress Suiko and Prince Shotoku, the regent who championed Buddhism in Japan, and it was the first temple in Japan to become a UNESCO World Heritage Site. In the western precinct stand the Kondo (Golden Hall), described as the oldest surviving wooden building in the world, and a five-storied pagoda about 32.5 m tall, the oldest wooden pagoda; in the eastern precinct is the octagonal Yumedono, built where Prince Shotoku's palace stood. The grounds cover about 187,000 m², with dozens of buildings listed as national treasures or important cultural properties. It's a quieter day out than central Nara: take the JR Yamatoji Line from Osaka to Horyuji Station and walk about 20 minutes, or take a bus to the Horyu-ji Sando stop. With Kintetsu, ride to Tsutsui and take a bus to Horyuji-mae.",
    "2 hours", ["temple", "history", "culture", "daytrip", "beyond", "quiet"], al=["Horyu-ji", "Horyuji", "Horyuji Temple", "Ikaruga-dera", "Ikaruga", "法隆寺"],
    hl=["Founded by Empress Suiko and Prince Shotoku in the early 7th century; Japan's first World Heritage temple", "Kondo: oldest surviving wooden building in the world; pagoda about 32.5 m", "Octagonal Yumedono in the eastern precinct", "Grounds about 187,000 m²", "JR Yamatoji Line from Osaka to Horyuji, then about 20 min on foot or a bus to Horyu-ji Sando"],
    av=dict(A(status="partial", checked="2026-12-25", src="nara-day-trip-or-one-night", note="History, World Heritage listing, buildings, size and access read on the Japan National Tourism Organization page (japan.travel) and Nara Prefecture's page on the temple (pref.nara.jp) on 25 Dec 2026. Opening hours and fees weren't on either page: check the temple before you go."), src_url="https://www.japan.travel/en/spot/2000/"),
    q="法隆寺")

# 25 Dec 2026, 06:20 run (7 Beyond Osaka: Nara Prefecture outside Nara city). Facts from official pages read 25 Dec (src_url): visitnara.jp (Nara Prefecture's official travel guide), japan.travel (JNTO), Kintetsu's sightseeing pages, uda-kankou.jp, pref.nara.lg.jp and the Japan Tourism Agency's multilingual commentary database (mlit.go.jp/tagengo-db).
NG = "nara-day-trip-or-one-night"
NF = "nara-local-food-chagayu-kakinoha"
AG = "asuka-four-hours-walk-bike-or-ebike"
add("hasedera-nara", "Hase-dera (Nara's temple of flowers and its covered stairway)", "sight", "Sakurai", NG,
    "Climb a long covered stairway lined with stone lanterns to a mountainside main hall, then step onto its wooden stage over the Hase valley.",
    "Hase-dera, in the hills of Sakurai south-east of Nara, was founded in 686 and is known as the temple of flowers. From a street of shops and restaurants you climb a covered stairway lined with stone lanterns to the main hall, a National Treasure rebuilt in 1650 by the third Tokugawa shogun, Iemitsu, on the steep south slope of Mount Hatsuse. Inside stands a 12 m Eleven-Faced Kannon carved from camphor wood, and the hall's outer wooden stage looks out over the valley and the five-storied pagoda. Visitors may join the monks' morning sutra chanting, and at noon a bell and a conch shell are sounded beside the hall. In December–February it's open 9:00–16:30, every day of the year; entry is ¥500 for adults and ¥250 for children, cash only. It's about 15 minutes on foot from Kintetsu Hasedera Station, and about 50 minutes by train from JR Nara.",
    "1.5–2 hours", ["temple", "history", "views", "walk", "photo", "daytrip", "beyond", "quiet"], al=["Hase-dera", "Hasedera", "Hasedera Temple", "Nara Hasedera", "Hase Temple Nara", "Temple of Flowers", "長谷寺"],
    tt="About 15 min on foot from Kintetsu Hasedera Station; about 50 min by train from JR Nara",
    hl=["Founded in 686; the 'temple of flowers' on Mount Hatsuse", "Covered stairway with stone lanterns up to the main hall (National Treasure, rebuilt 1650)", "12 m Eleven-Faced Kannon; wooden stage over the Hase valley and the pagoda", "Dec–Feb 9:00–16:30, open every day; ¥500 adults, ¥250 children, cash only", "About 15 min on foot from Kintetsu Hasedera Station"],
    av=dict(A(hours="9:00–16:30 (Dec–Feb)", price="¥500", status="verified", checked="2026-12-25", src=NG, note="Founding, stairway, statue, seasonal hours, fees, cash only and access read on Nara Prefecture's official travel guide (visitnara.jp) on 25 Dec 2026; the 12 m statue and 15-min walk also on Kintetsu's sightseeing page; main hall, 1650 rebuild, stage, morning service and noon bell from the Japan Tourism Agency's multilingual commentary (mlit.go.jp)."), src_url="https://www.visitnara.jp/venues/A00517/"),
    q="長谷寺")
add("muroji", "Muro-ji (the 'Koya for women' and its small red pagoda)", "sight", "Uda", NG,
    "Take a bus into the mountains east of Nara to a quiet forest temple that welcomed women when Mount Koya didn't, with one of Japan's most loved small pagodas.",
    "Muro-ji stands at the foot of Mount Murou, in the mountains of Uda east of Nara, in a place long believed to be the home of a dragon god; emperors once sent envoys here to pray for rain. The temple began in the late 8th century and, unlike Mount Koya of the same Shingon school, it welcomed women, so since the Kamakura period it has been called Nyonin-Koya, 'Koya for women'. Its red five-storied pagoda of cypress is only 16 m high, described by Uda City as the smallest outdoor pagoda in Japan, and the main hall of 1308 and the Golden Hall hold National Treasure statues, including an Eleven-Faced Kannon. It's open 8:30–17:00 all year; entry is ¥600 for adults, cash only. From Kintetsu Muroguchi-Ono Station take the bus (about twice an hour) to Murouji-mae at the end of the line, then walk about 5 minutes. Ryuketsu Shrine, with its dragon cave, is about 15 minutes' walk on.",
    "2 hours (plus the bus)", ["temple", "history", "nature", "quiet", "daytrip", "beyond"], al=["Muro-ji", "Muroji", "Murouji", "Murou-ji", "Murouji Temple", "Nyonin Koya", "Nyonin-Koya", "室生寺"],
    tt="Kintetsu to Muroguchi-Ono, then bus to Murouji-mae (end of the line) and about 5 min on foot",
    hl=["Late-8th-century temple in the mountains of Uda; called 'Koya for women'", "Red five-storied pagoda only 16 m high; main hall of 1308", "National Treasure statues incl. an Eleven-Faced Kannon", "8:30–17:00, open all year; ¥600 adults, cash only", "Bus from Kintetsu Muroguchi-Ono (about twice an hour) to Murouji-mae, then 5 min on foot"],
    av=dict(A(hours="8:30–17:00", price="¥600", status="verified", checked="2026-12-25", src=NG, note="Hours, fees, cash only, bus frequency and the 1308 main hall and 16 m pagoda read on Nara Prefecture's official travel guide (visitnara.jp) on 25 Dec 2026; the 'smallest outdoor pagoda', bus stop and walking times on Uda City's tourism page (uda-kankou.jp); history from the Japan Tourism Agency's multilingual commentary (mlit.go.jp). Bus times aren't on these pages: check before you go, as it's a mountain line."), src_url="https://www.visitnara.jp/venues/A00527/"),
    q="室生寺")
add("omiwa-shrine", "Omiwa Shrine (Japan's oldest shrine, where the mountain is the god)", "sight", "Sakurai", NF,
    "Visit the shrine with no main sanctuary: the forested Mount Miwa behind it is the god, worshipped by sake brewers all over Japan.",
    "Omiwa Shrine, at the foot of Mount Miwa in Sakurai, is believed to be Japan's oldest existing Shinto shrine. It has no main sanctuary building, because the mountain itself is the deity, Omononushi, and the worship hall stands in an old cedar forest looking toward it. The mountain has been worshipped as a god of sake since ancient times: the shrine sends sugidama, balls of cedar, to breweries across Japan, whose green fading to brown shows new sake maturing, and huge ones about 1.5 m across hang at the shrine. Visitors can also walk up the sacred mountain. Sakurai is also where Miwa somen comes from, the thin noodles made only from December to March, said to have begun at this shrine over 1,200 years ago. Entry is free; the amulet office is open 9:00–17:00 (different over New Year), cash only. It's about 5 minutes on foot from JR Miwa Station, at the southern end of the Yamanobe-no-michi trail.",
    "1–1.5 hours", ["shrine", "history", "nature", "free", "culture", "daytrip", "beyond", "quiet", "local"], al=["Omiwa Shrine", "Ohmiwa-jinja", "Omiwa Jinja", "Oomiwa Shrine", "Mount Miwa", "Mt Miwa", "Miwa Shrine", "大神神社", "三輪山"],
    tt="About 5 min on foot from JR Miwa Station (JR Sakurai Line)",
    hl=["Believed to be Japan's oldest existing shrine; no main sanctuary: Mount Miwa is the god", "God of sake: cedar sugidama sent to breweries across Japan; giant ones hang here", "You can walk up the sacred mountain", "Free; amulet office 9:00–17:00 (different over New Year), cash only", "About 5 min on foot from JR Miwa; Miwa somen season is December to March"],
    av=dict(A(hours="Amulet office 9:00–17:00", price="Free", status="verified", checked="2026-12-25", src=NF, note="Oldest shrine, no main sanctuary, mountain climb, hours, free entry and access read on Nara Prefecture's official travel guide (visitnara.jp) on 25 Dec 2026; sake god, sugidama and their size on Nara Prefecture's sake page (pref.nara.lg.jp); Yamanobe-no-michi from the JNTO page (japan.travel); Miwa somen from our Nara food guide (MAFF source). Hours are different over the year end and New Year."), src_url="https://www.visitnara.jp/venues/A00515/"),
    q="大神神社")
add("imaicho", "Imaicho (walk Japan's largest preserved old town)", "town", "Kashihara", AG,
    "Wander lanes of more than 500 old merchant houses in a former moated temple town, stepping into a few that open to visitors.",
    "Imaicho in Kashihara is described by Japan's tourism organisation as the largest preserved townscape in Japan, with more than 500 old houses and shops, most of them from the Edo period. It began in the 1500s as a temple town fortified with a moat and gates, and rich merchants rebuilt it in the Edo period. Some houses open to visitors, each with its own hours and a fee from free to a few hundred yen: the Toyoda house of 1662 with a 'tree' symbol on its wall, the Imanishi house of about 1650 with white plaster walls (reservation needed, as for the Ueda house of a brewing family), the old Kometani hardware store and the Kawai house, a working brewery. Start at the Imaicho Information Center Hanairaka at the south end of the main street for maps and displays. Allow a couple of hours. It's about 5 minutes on foot from Kintetsu Yagi-nishiguchi Station, about 30 minutes from Kintetsu Nara via Yamato-Saidaiji.",
    "About 2 hours", ["town", "history", "walk", "photo", "culture", "daytrip", "beyond", "quiet"], al=["Imaicho", "Imai-cho", "Imai town", "Imaicho Kashihara", "今井町"],
    tt="About 5 min on foot from Kintetsu Yagi-nishiguchi; about 30 min from Kintetsu Nara via Yamato-Saidaiji",
    hl=["Over 500 old houses and shops, mostly Edo period: called Japan's largest preserved townscape", "Began as a moated temple town in the 1500s", "Houses to visit, free to a few hundred yen each (Imanishi and Ueda by reservation)", "Start at the Hanairaka information center at the south end", "About 5 min on foot from Kintetsu Yagi-nishiguchi"],
    av=dict(A(price="Free to walk; houses free to a few hundred yen", hours="Varies by house", status="verified", checked="2026-12-25", src=AG, note="Size, history, houses, reservations, fees, information center, visit length and access read on the Japan National Tourism Organization page (japan.travel) on 25 Dec 2026. Each house keeps its own hours: ask at Hanairaka."), src_url="https://www.japan.travel/en/spot/39"),
    q="今井町 橿原市")
add("kashihara-jingu", "Kashihara Jingu (the shrine of Japan's first emperor)", "sight", "Kashihara", AG,
    "Walk the ginkgo avenue and great wooden torii to the vast shrine at the foot of Mount Unebi, built where Japan's first emperor is said to have been enthroned.",
    "Kashihara Jingu was built in 1890 on the spot where, according to the Kojiki and Nihon Shoki chronicles, Emperor Jimmu, Japan's first emperor, took the throne; Emperor Meiji gave buildings from the Kyoto Imperial Palace for it. The grounds cover nearly 530,000 m² at the foot of Mount Unebi, with forests of Japanese blue oak. You walk a ginkgo-lined avenue from the station to the large wooden torii, through the Minami Shinmon gate and up the approach to the outer worship hall, with the mountain behind. Fukada Pond, with a promenade, has waterfowl in winter. It's one of the region's busiest places on New Year's Day and on 11 February, National Foundation Day, when the Kigensai is held. It's about 10 minutes on foot from Kintetsu Kashiharajingu-mae Station, about 50 minutes from Kintetsu Nara and about an hour from Kyoto by express, and it ends a day in Asuka well.",
    "1–1.5 hours", ["shrine", "history", "walk", "free", "daytrip", "beyond", "newyear"], al=["Kashihara Jingu", "Kashihara-jingu", "Kashihara Shrine", "Kashihara Jingu Shrine", "Mount Unebi", "橿原神宮"],
    tt="About 10 min on foot from Kintetsu Kashiharajingu-mae; about 50 min from Kintetsu Nara",
    hl=["Built in 1890 where Emperor Jimmu is said to have been enthroned", "Nearly 530,000 m² at the foot of Mount Unebi; buildings from the Kyoto Imperial Palace", "Ginkgo avenue, great wooden torii; waterfowl on Fukada Pond in winter", "Busiest on New Year's Day and 11 Feb (Kigensai)", "About 10 min on foot from Kintetsu Kashiharajingu-mae; pairs with Asuka"],
    av=dict(A(status="partial", checked="2026-12-25", src=AG, note="History, size, buildings, pond, busy days and train times read on the Japan National Tourism Organization page (japan.travel) on 25 Dec 2026; approach and the 10-min walk on Kintetsu's English sightseeing page. Neither gives opening hours; no admission fee is listed."), src_url="https://www.japan.travel/en/spot/1020/"),
    q="橿原神宮")
add("yamanobe-no-michi", "Walk the Yamanobe-no-michi (one of Japan's oldest roads)", "nature", "Tenri", NF,
    "Spend half a day on foot on an ancient road along the hills, from Isonokami Shrine past old tombs, temples and fruit stands to Omiwa Shrine.",
    "The Yamanobe-no-michi runs along the foot of the hills on the east side of the Nara basin and is one of the oldest roads in Japan, mentioned in the 8th-century Kojiki and Nihon Shoki. The most popular section starts at Isonokami Shrine in Tenri and runs south to Omiwa Shrine in Miwa, Japan's oldest shrine; allow three to four hours, depending on your pace. On the way you pass temples and shrines, old villages, archaeological sites and burial mounds, with cafes, rest stops and fruit stands. At the end, try the area's extra-thin somen noodles: Miwa somen is made only from December to March. From Kyoto, take the JR Miyakoji Rapid to Nara (about 45 minutes) and the JR Sakurai Line to Tenri (about 10 minutes); the trail begins from JR Tenri Station, and JR Miwa Station is about 5 minutes from Omiwa Shrine for the way back.",
    "3–4 hours", ["walk", "hike", "nature", "history", "free", "daytrip", "beyond", "quiet"], al=["Yamanobe-no-michi", "Yamanobe no Michi", "Yamanobe Trail", "Yamanobe Road", "Isonokami Shrine", "Isonokami-jingu", "山の辺の道", "石上神宮"],
    tt="JR Sakurai Line to Tenri (about 10 min from Nara); back from JR Miwa",
    hl=["One of Japan's oldest roads, named in the 8th-century chronicles", "Popular section: Isonokami Shrine (Tenri) to Omiwa Shrine (Miwa), 3–4 hours", "Temples, shrines, old villages and burial mounds; cafes and fruit stands", "Miwa somen, made only December to March, at the end", "JR Nara → Tenri about 10 min; JR Miwa about 5 min from Omiwa Shrine"],
    av=dict(A(price="Free", hours="Any time (daylight)", status="verified", checked="2026-12-25", src=NF, note="Route, history, walking time, sights and trains read on the Japan National Tourism Organization page (japan.travel) on 25 Dec 2026; JR Miwa to Omiwa Shrine on Nara Prefecture's official travel guide (visitnara.jp); Miwa somen season from our Nara food guide. It's an unlit country path: walk it in daylight."), src_url="https://www.japan.travel/en/japans-local-treasures/yamanobe-no-michi-trail-2022/"),
    q="石上神宮")
add("hozanji", "Hozan-ji on Mount Ikoma (ride Japan's first cable car to a cliffside temple)", "sight", "Ikoma", NG,
    "Ride the little cable car up from Ikoma to a temple built into the cliffs of a sacred mountain, with a view over the Nara basin.",
    "Hozan-ji sits halfway up Mount Ikoma, the sacred mountain between Osaka and Nara. It was founded as a training place for monks in 665, Kobo Daishi is said to have studied here, and it's dedicated to Kangiten, an elephant-headed god of wisdom, joy and prosperity, so merchants and entertainers come to pray; people rub their wallets on wooden treasure bags for luck. Halls and paths of stone Jizo figures climb the cliffs, with small waterfalls and a view over the Nara basin. Getting there is part of it: Kintetsu's Ikoma Cable, Japan's first cable car (1918), leaves from Toriimae beside Kintetsu Ikoma Station, with cheerful cars named Doremi, Sweet, Bull and Mike; get off at Hozanji Station and walk 10–15 minutes. Or climb about 1.5 km of steep stone stairs lined with old shops from Ikoma Station, about 30 minutes. The temple is free (the Shishikaku is ¥500) and open 8:00–16:00 from October to March, cash only.",
    "2 hours", ["temple", "views", "history", "walk", "free", "kids", "daytrip", "beyond"], al=["Hozan-ji", "Hozanji", "Hozanji Temple", "Ikoma Shoten", "Mount Ikoma", "Mt Ikoma", "Ikoma Cable", "Ikoma Cable Car", "宝山寺", "生駒ケーブル"],
    tt="Ikoma Cable from Toriimae (by Kintetsu Ikoma) to Hozanji, then 10–15 min on foot",
    hl=["Founded in 665 halfway up sacred Mount Ikoma; Kobo Daishi is said to have studied here", "Kangiten, god of prosperity: merchants pray and rub wallets on the treasure bags", "Ikoma Cable (1918), Japan's first cable car, with named cars like Doremi and Mike", "Free (Shishikaku ¥500); Oct–Mar 8:00–16:00; cash only", "Cable to Hozanji + 10–15 min walk, or 1.5 km of steep stairs from Ikoma (about 30 min)"],
    av=dict(A(hours="8:00–16:00 (Oct–Mar)", price="Free (Shishikaku ¥500)", status="verified", checked="2026-12-25", src=NG, note="Founding, Kangiten, hours, fees, cash only, first cable car (1918) and the 15-min walk read on Nara Prefecture's official travel guide (visitnara.jp) on 25 Dec 2026; Kintetsu's English sightseeing page gives about 10 min from Hozanji Station; the stairs, view and treasure bags on the JNTO page (japan.travel); cable car names on Kintetsu's Ikoma Cable page. Cable fares and times are on Kintetsu's timetable."), src_url="https://www.visitnara.jp/venues/A00502/"),
    q="宝山寺")

# 27 Dec 2026, 18:21 run (4 Osaka must-gos, PLAYBOOK "ALL PHOTOS FIRST, THEN THE BIG CITIES MAY GROW AGAIN"). Facts from the Osaka Convention & Tourism Bureau (osaka-info.jp) and our guides, read 27 Dec (src_url).
ATK = "akashiyaki-vs-osaka-takoyaki"
add("amerikamura", "Amerikamura (Osaka's youth-culture district)", "town", "Shinsaibashi", ATK,
    "Dig through vintage clothes and record shops in Osaka's youth district, sit in Triangle Park with the street performers, then grab takoyaki where criss-cross mayo was born.",
    "Amerikamura, 'Amemura' to locals, is the youth-culture district just west of Shinsaibashi, running from Nagahori-dori down to Dotonbori around Triangle Park (Sankaku Koen). In the Edo period it was a charcoal-trading quarter; in the 1970s people began selling secondhand clothes, jeans and used records bought on the US West Coast out of old warehouses, and the name stuck from all the American imports. Today it's secondhand clothing, record shops, art and food, with flea markets and young comedians and musicians performing in Triangle Park, and up to 200,000 young visitors on weekends. Kougaryu's Amerikamura main shop says it invented the criss-cross mayonnaise on takoyaki. It's about 3 minutes on foot from Shinsaibashi Station; shop hours vary.",
    "1–2 hours", ["shopping", "food", "local", "culture", "free", "night", "nocar"], al=["Amerikamura", "Amerika-mura", "America-mura", "American Village Osaka", "Amemura", "Triangle Park", "Sankaku Koen", "アメリカ村", "アメ村", "三角公園"],
    tt="About 3 min on foot from Shinsaibashi Station (Midosuji Line)",
    hl=["Osaka's youth district, from Nagahori-dori to Dotonbori", "Secondhand clothes, record shops and art since the 1970s", "Triangle Park: flea markets and street performers", "Kougaryu's main shop: home of the criss-cross mayo takoyaki", "About 3 min on foot from Shinsaibashi Station; free to walk"],
    av=dict(A(price="Free to walk", hours="Varies by shop", status="verified", checked="2026-12-27", src=ATK, note="Area, history, shops, Triangle Park, weekend crowds and the 3-min walk read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 27 Dec 2026; Kougaryu from our takoyaki guide. Shop hours and holidays vary."), src_url="https://osaka-info.jp/en/spot/america-mura-american-village/"),
    q="三角公園 大阪市中央区", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/7/7c/Amerikamura_2014.jpg/960px-Amerikamura_2014.jpg", "Photo: Wpcpey, CC BY-SA 4.0, via Wikimedia Commons"))
NSF = "namba-shinsaibashi-food-halls-takashimaya-or-daimaru"
add("shinsaibashi-suji", "Shinsaibashi-suji (Osaka's covered shopping street)", "town", "Shinsaibashi", NSF,
    "Walk Osaka's best-known roofed shopping street, about 180 shops over nearly 600 m, dry on a rainy or cold day, from Shinsaibashi down to Dotonbori.",
    "Shinsaibashi-suji is the shopping street Osaka is best known for, with about 380 years of history: it was already a busy merchant street in the Edo period. Today it's a roofed arcade of about 580 m running north–south from Nagahori-dori to Soemoncho-dori, with about 180 shops: department stores, long-established shops, fashion and food. It's the walking route between the Takashimaya and Daimaru Shinsaibashi food halls in our food-hall guide. About 60,000 people walk it on a weekday and 120,000 on weekends. At the south end it carries on over the canal as Ebisubashi-suji, roofed down to Takashimaya, so you can walk from Shinsaibashi to Namba mostly under cover. It's 1 minute from Shinsaibashi Station; shop hours vary.",
    "1–2 hours", ["shopping", "indoor", "rainy", "food", "free", "nocar"], al=["Shinsaibashi-suji", "Shinsaibashisuji", "Shinsaibashi Shopping Street", "Shinsaibashi Arcade", "Shinsaibashi", "心斎橋筋商店街", "心斎橋筋"],
    tt="1 min on foot from Shinsaibashi Station (Midosuji and Nagahori Tsurumi-ryokuchi lines)",
    hl=["Osaka's best-known shopping street, about 380 years old", "Roofed arcade of about 580 m, about 180 shops", "Department stores, old shops, fashion and food", "Carries on as Ebisubashi-suji, roofed down to Takashimaya in Namba", "1 min from Shinsaibashi Station; free to walk, shop hours vary"],
    av=dict(A(price="Free to walk", hours="Varies by shop", status="verified", checked="2026-12-27", src=NSF, note="History, length, shop count, visitors and access read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 27 Dec 2026 (the page gives about 580 m; the arcade roof is also described as 600 m); the roofed Ebisubashi-suji link from our Dotonbori exit guide."), src_url="https://osaka-info.jp/en/spot/shinsaibashi-suji-shopping-street/"),
    q="心斎橋筋商店街", img=("https://upload.wikimedia.org/wikipedia/commons/e/ea/Shinsaibashi_Suji.JPG", "Photo: そらみみ (Soramimi), CC BY-SA 4.0, via Wikimedia Commons"))
SKK = "shinsekai-kushikatsu-where-to-eat"
add("shinsekai", "Shinsekai (Osaka's retro neon district)", "town", "Tennoji", SKK,
    "Walk Osaka's old-time 'New World' under Tsutenkaku tower: neon signs, the giant pufferfish lantern, Janjan Yokocho's kushikatsu counters and go clubs.",
    "Shinsekai, the 'New World', grew up on the site of the 1903 National Industrial Exposition in Tennoji: the first Tsutenkaku tower and the Luna Park amusement park stood on its western half. Luna Park is long gone, but the tower (rebuilt) still has its observation deck, and the streets around it are full of big signs, including the giant pufferfish lantern. Janjan Yokocho, a 130 m covered alley, has about 50 shops: kushikatsu and doteyaki counters, and go and shogi clubs. On weekends there's manzai and rakugo comedy at TENGEKI. It's next to Ebisucho Station and 3 minutes on foot from Dobutsuen-mae; it's busiest with tour groups at weekends. Our kushikatsu guide has where to eat.",
    "1–2 hours", ["food", "retro", "night", "photo", "local", "free", "nocar"], al=["Shinsekai", "Shin-sekai", "Janjan Yokocho", "Jan Jan Yokocho", "Billiken", "新世界", "ジャンジャン横丁"],
    tt="Next to Ebisucho Station (Sakaisuji Line); 3 min on foot from Dobutsuen-mae (Midosuji and Sakaisuji lines)",
    hl=["Born from the 1903 Industrial Exposition; first Tsutenkaku and Luna Park stood here", "Tsutenkaku's deck, big neon signs and the pufferfish lantern", "Janjan Yokocho: 130 m, about 50 kushikatsu, doteyaki and go/shogi shops", "Manzai and rakugo at TENGEKI on weekends", "Next to Ebisucho; 3 min from Dobutsuen-mae; free to walk"],
    av=dict(A(price="Free to walk", hours="Varies by shop", status="verified", checked="2026-12-27", src=SKK, note="History, Janjan Yokocho, shows and access read on the Osaka Convention & Tourism Bureau page (osaka-info.jp) on 27 Dec 2026; shop hours and holidays vary."), src_url="https://osaka-info.jp/en/spot/shinsekai/"),
    q="ジャンジャン横丁", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/7/7a/North_entrance_of_Janjan-Yokocho_Shopping_Street.jpg/960px-North_entrance_of_Janjan-Yokocho_Shopping_Street.jpg", "Photo: そらみみ, CC BY-SA 4.0, via Wikimedia Commons"))
NZH = "nakazakicho-vs-umeda-hotel"
add("nakazakicho", "Nakazakicho (old row houses turned cafes, next to Umeda)", "town", "Umeda", NZH,
    "Slip off Umeda's big streets into narrow alleys of prewar wooden row houses, now small cafes, vintage and Showa-era shops and galleries.",
    "Nakazakicho is a small neighbourhood just east of Umeda that was never redeveloped after the war, so its narrow, winding alleys are still lined with prewar wooden buildings and nagaya row houses. Many are now small cafes, vintage and antique shops, galleries and craft shops: a Showa-era 1970s variety store a minute from exit 2, a dagashi sweet shop, tenugui towels dyed in Sakai. Ten-Go Nakazaki-dori, about 400 m and 110 shops, leads on towards Tenjinbashisuji. Our hotel guide's tip: Yamatatsu, a butcher's counter right outside exit 2, fries croquettes to order (cash only). Nakazakicho Station is one stop from Higashi-Umeda on the Tanimachi Line; on foot it's about 800 m, 12–15 minutes, from Osaka Station. Each shop keeps its own hours and closing days.",
    "1–2 hours", ["local", "walk", "quiet", "food", "shopping", "retro", "free", "nocar"], al=["Nakazakicho", "Nakazaki-cho", "Nakazaki", "Ten-Go Nakazaki-dori", "中崎町"],
    tt="Nakazakicho Station (Tanimachi Line), one stop from Higashi-Umeda; about 12–15 min on foot from Osaka Station",
    hl=["Prewar wooden row houses and narrow alleys, never redeveloped", "Small cafes, vintage and antique shops, galleries", "Ten-Go Nakazaki-dori: about 400 m, 110 shops, towards Tenjinbashisuji", "Croquettes fried to order at Yamatatsu by exit 2 (cash only)", "One stop from Higashi-Umeda; 12–15 min on foot from Osaka Station"],
    av=dict(A(price="Free to walk", hours="Varies by shop", status="verified", checked="2026-12-27", src=NZH, note="Row houses, alleys, shops and Ten-Go Nakazaki-dori read on the GOOD LUCK TRIP Nakazakicho guide (gltjp.com article 21029) on 27 Dec 2026; the 800 m / 12-min walk, Tanimachi Line and Yamatatsu from our Nakazakicho vs Umeda guide. Many small shops close one or more days a week."), src_url="https://www.gltjp.com/en/article/item/21029/"),
    q="中崎町駅", img=("https://images.pexels.com/photos/35213031/pexels-photo-35213031.jpeg?auto=compress&cs=tinysrgb&w=900", "Photo: Pexels"))

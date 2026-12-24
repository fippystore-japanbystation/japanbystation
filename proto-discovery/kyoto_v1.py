# Discover Kyoto v1 (18 Dec 2026). Every fact is copied from the guide named in g (its keyfacts or body, with the checked date in that guide).
# t = minutes from Kyoto Station only where a guide gives that travel time; walking time stays in the text.
from avail_def import A, E
KY = []
def add(id, n, ty, area, g, why, intro, v, tags, al=(), car=False, t=None, tt=None, season="All year", hl=(), av=None, q=None, img=None, months=None):
    KY.append(dict(id=id, n=n, ty=ty, area=area, g=g, why=why, intro=intro, v=v, tags=list(tags), al=list(al), car=car, t=t, tt=tt, season=season, hl=list(hl), av=av or A(src=g), q=q, img=img, months=months))

FI = "fushimi-inari-dawn-day-or-after-dark"
add("fushimi-inari", "Fushimi Inari Taisha", "sight", "Fushimi", FI,
    "Thousands of orange torii up Mount Inari, open 24 hours and free; climb to Yotsutsuji at dawn.",
    "The Senbon Torii, double rows of orange gates built up by donations since the Edo period, climb the 233 m Inariyama behind the shrine. Go at dawn, when the gates are empty, and walk up to Yotsutsuji, the viewpoint junction about 30–45 minutes up, for the view over southern Kyoto. After dark only the lit lower torii are worth it; the upper paths are unlit.",
    "About 2 hours", ["temple", "free", "walk", "views", "photo", "night"], al=["Fushimi Inari", "Fushimi Inari Taisha", "Senbon Torii", "Inariyama", "Yotsutsuji", "Mount Inari"],
    t=6, tt="JR Nara Line to Inari (¥150)",
    hl=["Open 24 hours, free", "Yotsutsuji about 30–45 min up; full summit loop about 2–3 hours", "First JR local from Kyoto Station 5:33 on weekdays", "1–3 January: about 2.5 million visitors"],
    av=A(hours="Open 24 hours (amulet office about 8:30–16:30)", price="Free", status="verified", checked="2026-11-24", src=FI, note="Upper mountain paths are unlit: climb in daylight."), q="伏見稲荷大社")
FS = "fushimi-inari-and-sake-district-which-order"
add("gekkeikan", "Gekkeikan Okura Sake Museum", "experience", "Fushimi", FS,
    "A 1909 sake warehouse in Fushimi's brewery town; ¥600 includes a tasting of 3 sakes.",
    "A self-guided walk through brewing tools and Fushimi's sake history in Gekkeikan's 1909 warehouse, ending with three sakes chosen from about ten seasonal ones, plus a small souvenir. Afterwards walk the old brewery streets along the Horikawa canal. It's 12 minutes by Keihan from Fushimi Inari, so the two make one day.",
    "40–60 min", ["food", "sake", "history", "rainy", "indoor"], al=["Gekkeikan", "Gekkeikan Okura Sake Museum", "Fushimi sake district", "Fushimi sake"],
    t=10, tt="Kintetsu to Momoyamagoryo-mae (¥300), then about 10 min on foot",
    hl=["¥600 with 3 sakes and a souvenir", "9:30–16:30, last entry 16:00", "Cashless only since 1 July 2026", "Closed 28 Dec – 4 Jan", "No tasting under 20, driving, pregnant or breastfeeding"],
    av=A(closed=[["2026-12-28", "2027-01-04"]], hours="9:30–16:30 (last entry 16:00)", price="¥600", reserve="recommended", rnote="Online booking from two weeks ahead gives priority entry at :15 and :45; walk-ins are fine when it isn't busy.", status="verified", checked="2026-12-10", src=FS), q="月桂冠大倉記念館")
AR = "arashiyama-without-the-crowds"
AS = "kyoto-station-to-arashiyama"
add("arashiyama-bamboo", "Arashiyama Bamboo Grove", "nature", "Arashiyama", AS,
    "A public path through tall bamboo, free and open at any hour; be there before 8:30.",
    "The bamboo path is a public walkway, not a ticketed site, so it's open at any hour. Be there by about 8:00, before the day crowds, walk it to the top where it meets Okochi Sanso's gate, then go into Tenryu-ji by its north gate when it opens at 8:30.",
    "30 min", ["nature", "free", "walk", "photo"], al=["Arashiyama bamboo grove", "Bamboo grove", "Sagano bamboo", "Arashiyama"],
    t=11, tt="JR Sagano Line rapid to Saga-Arashiyama (¥240), then about 10 min on foot",
    hl=["Free, no gate", "About 10 min on foot from JR Saga-Arashiyama", "Kyoto City posts an hourly crowd forecast and live cameras", "Leave from Randen Arashiyama so you don't walk back"],
    av=A(hours="Open at all hours", price="Free", status="verified", checked="2026-11-26", src=AS), q="竹林の道")
add("tenryuji", "Tenryu-ji", "sight", "Arashiyama", AR,
    "A Zen temple garden you can enter from the bamboo grove at 8:30; garden ¥500.",
    "Coming from the bamboo grove, use Tenryu-ji's north gate: through the Hyakka'en flower garden you reach the Sogen pond garden from behind, before the people who came in from the main street. On weekends and holidays the Hatto hall with the Cloud Dragon ceiling painting opens too, on a separate ticket.",
    "1 hour", ["temple", "garden", "history"], al=["Tenryu-ji", "Tenryuji", "Sogen pond garden"],
    t=11, tt="JR Sagano Line to Saga-Arashiyama (¥240), then about 13 min on foot",
    hl=["8:30–17:00, last entry 16:50", "Garden ¥500, halls +¥300", "Hatto Cloud Dragon: Sat, Sun and holidays, ¥500", "Shigetsu Zen vegetarian lunch 11:00–14:00, closed Thursdays, book ahead"],
    av=A(hours="8:30–17:00 (last entry 16:50)", price="Garden ¥500", status="verified", checked="2026-12-03", src=AR), q="天龍寺")
add("okochi-sanso", "Okochi Sanso", "experience", "Arashiyama", AR,
    "A film actor's hillside villa garden at the top of the bamboo path; ¥1,000 includes matcha and a sweet.",
    "The villa garden of a film actor, laid out over the hill at the top of the bamboo path. Most visitors turn south to the river; walk north to here instead while the crowds arrive. The ¥1,000 ticket includes a bowl of matcha and a sweet, served at the villa, before or after the walk.",
    "1 hour", ["garden", "views", "quiet", "tea"], al=["Okochi Sanso", "Okochi Sanso Villa"],
    t=11, tt="JR Sagano Line to Saga-Arashiyama (¥240)",
    hl=["¥1,000 including matcha and a sweet", "9:00–17:00, last entry 16:30", "No closing day", "Then Jojakko-ji (¥500) and Gio-ji's moss garden further north"],
    av=A(hours="9:00–17:00 (last entry 16:30)", price="¥1,000 with matcha", status="verified", checked="2026-12-03", src=AR), q="大河内山荘")
KD = "kiyomizu-dera-from-kyoto-station"
add("kiyomizu-dera", "Kiyomizu-dera", "sight", "Higashiyama", KD,
    "The wooden stage over the hillside, open from 6:00; walk up the quiet Chawanzaka slope.",
    "Kyoto's classic temple view: the main hall's wooden stage looks across the valley to the Oku-no-in, with the Otowa waterfall falling in three streams below. The gates open at 6:00 all winter, long before the tour buses. From the Gojozaka stop, turn off the main shopping slope onto Chawanzaka, lined with pottery shops and much quieter.",
    "1–1.5 hours", ["temple", "views", "photo", "history", "kids", "autumn"], al=["Kiyomizu-dera", "Kiyomizudera", "Kiyomizu", "Otowa waterfall", "Chawanzaka"],
    hl=["6:00–18:00 from 1 Dec to 26 March", "¥500 adults, ¥200 primary and junior high", "Bus 206 or 100 to Gojozaka ¥230, then about 10 min uphill", "Weekends: EX100 express from stop D1, about 12 min, ¥500", "No night viewing in winter (spring, mid-August, late November only)"],
    av=A(hours="6:00–18:00 (1 Dec – 26 Mar)", price="¥500", status="verified", checked="2026-12-12", src=KD), q="清水寺")
KK = "kinkakuji-from-kyoto-station"
add("kinkakuji", "Kinkaku-ji (Golden Pavilion)", "sight", "Kitayama", KK,
    "The gold-leaf pavilion over its pond, ¥500, 9:00–17:00 every day; snow mornings are the prize.",
    "The Golden Pavilion, properly Rokuon-ji, over its pond is one of Kyoto's defining views. It opens at 9:00 every day of the year; be at the gate close to opening, before the tour buses, and on a rare snowy morning it's the photo everyone wants. Take the subway to Kitaoji and the bus from there instead of the slow direct bus.",
    "1 hour", ["temple", "photo", "history"], al=["Kinkaku-ji", "Kinkakuji", "Golden Pavilion", "Rokuon-ji"],
    t=24, tt="Subway to Kitaoji 13 min + bus 204/205 about 11 min (¥490), then about 5 min on foot",
    hl=["9:00–17:00 every day of the year", "Adults ¥500, primary/junior high ¥300", "Cash or Omairi Pay", "Direct bus 205 about 40 min and often delayed"],
    av=A(hours="9:00–17:00", price="¥500", status="verified", checked="2026-12-13", src=KK), q="金閣寺")
add("ryoanji", "Ryoan-ji rock garden", "sight", "Kitayama", KK,
    "The famous rock garden, one bus ride from Kinkaku-ji; ¥600, closes 16:30 in winter.",
    "Home of Kyoto's most famous rock garden, one short ride on bus 59 from Kinkakuji-michi. It keeps shorter winter hours, so do Kinkaku-ji first thing and Ryoan-ji before lunch rather than late in the day.",
    "45 min", ["temple", "garden", "quiet"], al=["Ryoan-ji", "Ryoanji", "Ryoan-ji rock garden"],
    hl=["Dec–Feb 8:30–16:30; rest of the year 8:00–17:00", "Adults ¥600", "Bus 59 from Kinkakuji-michi to Ryoanji-mae"],
    av=A(hours="8:30–16:30 (Dec–Feb)", price="¥600", status="verified", checked="2026-12-13", src=KK), q="龍安寺")
GK = "ginkakuji-philosophers-path-winter"
add("ginkakuji", "Ginkaku-ji (Silver Pavilion)", "sight", "Higashiyama", GK,
    "A shogun's retirement villa with a raked-sand garden; end the Philosopher's Path here. ¥1,000.",
    "Begun in 1482 as the retirement villa of the shogun Ashikaga Yoshimasa. The visitor route loops past the Ginshadan, a raked sea of white sand, and the Kogetsudai sand cone, then climbs to a viewpoint over the pavilion and the city. The pavilion itself is seen from outside only. Walk the Philosopher's Path north from Nanzen-ji to finish here.",
    "1 hour", ["temple", "garden", "history", "walk"], al=["Ginkaku-ji", "Ginkakuji", "Silver Pavilion"],
    hl=["¥1,000 adults since 1 April 2026 (was ¥500)", "Dec–Feb 9:00–16:30; Mar–Nov 8:30–17:00", "Open every day, New Year included", "Cash or omairi Pay"],
    av=A(hours="9:00–16:30 (Dec–Feb)", price="¥1,000", status="verified", checked="2026-12-14", src=GK), q="銀閣寺")
add("nanzenji", "Nanzen-ji and its brick aqueduct", "sight", "Higashiyama", GK,
    "A big Zen temple with a red-brick canal aqueduct in its grounds, the start of the Philosopher's Path.",
    "A short walk from Keage Station. The red-brick aqueduct in its grounds is part of the Lake Biwa Canal that feeds the Philosopher's Path, so it's the natural start of the walk north to Ginkaku-ji.",
    "45 min", ["temple", "history", "photo", "walk"], al=["Nanzen-ji", "Nanzenji", "Suirokaku"],
    t=15, tt="Subway to Keage (¥260), then a short walk",
    hl=["Dec–Feb 8:40–16:30, last entry 16:10", "No general visits 28–31 December", "Keage Station: Tozai Line, change at Karasuma Oike"],
    av=A(closed=[["2026-12-28", "2026-12-31"]], hours="8:40–16:30 (Dec–Feb)", status="verified", checked="2026-12-14", src=GK), q="南禅寺")
CB = "kyoto-cherry-blossom-spots-by-station"
add("philosophers-path", "Philosopher's Path", "nature", "Higashiyama", CB,
    "A 2 km canal walk under about 400 cherry trees, free and always open.",
    "The path follows a canal for about 2 km between Nanzen-ji and Ginkaku-ji, under about 400 cherry trees that make a tunnel at peak; many are 'Kansetsu cherries', donated by the painter Hashimoto Kansetsu. Outside the season it's a flat, quiet walk with Honen-in's thatched gate just off it. From the subway, start at Keage and walk north.",
    "1 hour", ["sakura", "free", "walk", "plan-mar"], al=["Philosopher's Path", "Philosophers Path", "Tetsugaku no Michi"],
    t=15, tt="Subway to Keage (¥260), then about 20 min on foot", season="Blossom late March – early April", months=[3, 4],
    hl=["About 2 km, about 400 cherry trees", "Free, always open", "2026 full bloom in Kyoto: 30 March", "Honen-in just off the path, 6:00–16:00"],
    av=A(price="Free", status="partial", checked="2026-12-14", src=CB, note="2027 bloom forecast comes out January–February."), q="Philosopher's Walk, Kyoto")
add("keage-incline", "Keage Incline", "nature", "Higashiyama", CB,
    "582 m of old railway track under about 90 cherry trees, 5 min from Keage Station, free.",
    "A disused boat railway, 582 m of old track lined with about 90 Somei-yoshino. It's free and open, 5 minutes from Keage Station, so it's the easy first stop at 8:00 before walking on to Nanzen-ji and the Philosopher's Path.",
    "30 min", ["sakura", "free", "walk", "photo", "plan-mar"], al=["Keage Incline", "Keage"],
    t=15, tt="Subway to Keage (¥260), then about 5 min on foot", season="Blossom late March – early April", months=[3, 4],
    hl=["About 582 m of track, about 90 trees", "Free", "Keage Station (Tozai Line), 5 min", "2026 full bloom: 30 March"],
    av=A(price="Free", status="partial", checked="2026-12-14", src=CB), q="蹴上インクライン")
add("heian-shrine-garden", "Heian Shrine garden", "nature", "Okazaki", CB,
    "Double red weeping cherries that peak early to mid April, after most others; ¥600.",
    "The shrine's stroll garden is known for yaebeni-shidare, double red weeping cherries, the trees Tanizaki wrote into The Makioka Sisters. They usually peak early to mid April, often after the Somei-yoshino elsewhere, so it's the save if you arrive a little late.",
    "1 hour", ["sakura", "garden", "photo", "plan-apr"], al=["Heian Shrine", "Heian Jingu", "Heian Jingu garden", "Shin-en"], season="Weeping cherries early – mid April", months=[4],
    hl=["¥600 (children ¥300)", "Mar–Sep 8:30–18:00, last entry 17:30", "Tripods and monopods banned late March – mid April", "Higashiyama Station, 10 min"],
    av=A(hours="8:30–18:00 (Mar–Sep)", price="¥600", status="partial", checked="2026-12-14", src=CB), q="平安神宮")
add("maruyama-park-kyoto", "Maruyama Park weeping cherry", "event", "Gion", CB,
    "Gion's 'night cherry': a huge weeping cherry lit up in the evening, free.",
    "Kyoto's oldest park is built around one tree, a huge white weeping cherry known as Gion's night cherry, cared for by a family of cherry-tree keepers. In season it's lit in the evening for free; come as the lights switch on, then dinner in Gion.",
    "45 min", ["sakura", "free", "night", "romantic", "plan-mar"], al=["Maruyama Park", "Maruyama Koen", "Gion night cherry"], season="Light-up late March – early April", months=[3, 4],
    hl=["2026 light-up: 24 Mar – 8 Apr, 18:00–22:00, free", "No blue-sheet space reserving", "Bus 206 to Gion; Keihan Gion-Shijo about 15 min on foot"],
    av=A("event", outside="unknown", price="Free", status="partial", checked="2026-12-14", src=CB, note="2027 light-up dates follow the bloom forecast; not out yet."), q="円山公園")
add("hirano-shrine", "Hirano Shrine cherries", "nature", "Kitano", CB,
    "About 400 cherry trees of about 60 kinds, flowering into mid-April; lit in the evening.",
    "In Kyoto's northwest near Kinkaku-ji, the shrine grows about 400 cherry trees of about 60 varieties, including its own early Sakigake-zakura, so it flowers over a longer stretch than most spots. Every 10 April it holds the Ouka-sai procession.",
    "45 min", ["sakura", "night", "plan-apr"], al=["Hirano Shrine", "Hirano Jinja"], season="Late March – mid April", months=[3, 4],
    hl=["Cherry garden ¥500", "2026 evening lights: 28 Mar – 12 Apr, sunset to about 21:00", "Ouka-sai procession 10 April, about 13:00", "Bus 50 or 205 to Kinugasako-mae, 3 min"],
    av=A(price="Cherry garden ¥500", status="partial", checked="2026-12-14", src=CB, events=[E("Ouka-sai festival procession", "2027-04-10", "2027-04-10", "About 13:00")]), q="平野神社")
GN = "gion-kyoto-rules-where-to-walk"
add("gion", "Gion and Hanamikoji", "town", "Gion", GN,
    "An evening walk on Gion's public streets to Yasaka Shrine, which never closes; know the lane rules.",
    "Gion is open: Hanamikoji-dori is a public street you can walk any time. Since April 2024 the private side lanes south of Shijo are signed 'no through passage' with a ¥10,000 fine warning, and residents ask you not to follow, block or photograph maiko. Start at Kennin-ji before it closes, have kuzukiri at Kagizen Yoshifusa, then walk up Hanamikoji to Yasaka Shrine.",
    "2 hours", ["night", "walk", "free", "history", "local"], al=["Gion", "Hanamikoji", "Hanamikoji-dori", "Yasaka Shrine", "Kennin-ji"],
    hl=["Public streets open; private lanes ¥10,000 fine warning", "Kennin-ji 10:00–17:00 (last entry 16:30), ¥800", "Yasaka Shrine open 24 hours", "Bus 206 to Gion; Keihan Gion-Shijo about 5 min"],
    av=A(hours="Streets open at all hours", price="Free", status="verified", checked="2026-12-14", src=GN), q="花見小路")
add("gion-corner", "Gion Corner", "experience", "Gion", GN,
    "Seven traditional arts, maiko dance included, in about 50 minutes; photo with a maiko in winter.",
    "Kyomai dance by maiko, the tea ceremony, ikebana, koto, bugaku court dance and kyogen comedy, packed into about 50 minutes at the Gion Kobu Kaburenjo's annex theatre. In the winter programme you can take a photo with a maiko after the show: the right way to get the picture the street rules ask you not to take.",
    "50 min", ["culture", "night", "rainy", "indoor", "kids"], al=["Gion Corner", "Gion Kobu Kaburenjo"],
    hl=["Shows 18:00 and 19:00", "1 Dec – 11 Mar: Tue–Fri only, not holidays", "Adults ¥5,500 · 16–22 ¥3,850 · 7–15 ¥3,300", "Closed 26 Dec – 4 Jan and 11, 23 Feb"],
    av=A(closed=[["2026-12-26", "2027-01-04"], ["2027-02-11", "2027-02-11"], ["2027-02-23", "2027-02-23"]], weekly=[[0, "2026-12-01", "2027-03-11"], [1, "2026-12-01", "2027-03-11"], [6, "2026-12-01", "2027-03-11"]],
         hours="Shows 18:00 and 19:00", price="Adults ¥5,500", status="verified", checked="2026-12-14", src=GN), q="ギオンコーナー")
NJ = "nijo-castle-kyoto-hours-tickets"
add("nijo-castle", "Nijo Castle", "sight", "Nijo", NJ,
    "The shogun's palace walked in socks: gold-leaf tigers and Kano paintings; plum grove from mid-February.",
    "The Ninomaru Palace, a National Treasure, is six connected buildings walked one way in your socks: waiting rooms painted with tigers on gold leaf, then the grand hall where the shogun received visitors, Kano School paintings throughout. Much of it is indoors, so it works on a cold or rainy day. From about mid-February the plum grove on the south side flowers.",
    "1–1.5 hours", ["history", "rainy", "garden", "plum", "plan-feb"], al=["Nijo Castle", "Nijo-jo", "Nijojo", "Ninomaru Palace"],
    t=13, tt="Subway Karasuma + Tozai Line to Nijojo-mae (¥260)",
    hl=["Castle ¥800; with Ninomaru Palace ¥1,300", "Entry 8:45–16:00, grounds close 17:00", "Palace closed Tuesdays in Dec, Jan, Jul, Aug", "Whole castle closed 29–31 Dec", "Plum grove from about mid-February", "No photos inside the palaces"],
    av=A(closed=[["2026-12-29", "2026-12-31"]], hours="8:45–16:00 entry (grounds to 17:00)", price="¥1,300 with the palace", status="verified", checked="2026-12-14", src=NJ,
         events=[E("Plum grove in flower", "2027-02-15", "2027-03-25", "From about mid-February; the official route then takes the south path", True)],
         note="Ninomaru Palace also closed 26–28 Dec, 1–3 Jan and Tuesdays in Dec and Jan."), q="二条城")
NM = "nishiki-market-kyoto-hours-what-to-eat"
add("nishiki-market", "Nishiki Market", "food", "Downtown", NM,
    "A 390 m covered lane of about 120 food shops; go at 10:00 and eat at the stall where you buy.",
    "A covered lane about 390 m long between Takakura and Teramachi streets. Go on a weekday at about 10:00, start at the Takakura end and walk east: dashimaki omelette at Tanaka Keiran, fu manju at Fuka, soy-milk doughnuts at Konnamonja, a seafood bowl at Nishiki Daimaru and knives at Aritsugu. The market's one request: don't eat while walking; eat at the shop where you bought it.",
    "1 hour", ["food", "market", "rainy", "local"], al=["Nishiki Market", "Nishiki", "Nishiki Ichiba"],
    hl=["About 390 m, about 120 shops", "Most shops open 9:00–10:00 and close 16:00–18:00", "Eat at the stall, not while walking", "Subway to Shijo (about 4 min), then about 3 min on foot", "Late December is the busiest week"],
    av=A(hours="Most shops from 9:00–10:00", status="partial", checked="2026-12-13", src=NM, note="Each shop sets its own hours and days off."), q="錦市場")
UH = "kyoto-half-day-uji-fushimi-ohara-kurama"
add("byodoin", "Byodoin Phoenix Hall", "sight", "Uji", UH,
    "The almost 1,000-year-old Phoenix Hall over its pond; get an inside slot first, then matcha.",
    "Uji's reason to come: the Phoenix Hall, built in the Heian period and almost 1,000 years old, reflected in its garden pond. The ¥700 ticket covers the garden and the Hoshokan museum. Inside-the-hall tours take 35 people every 20 minutes, first come from a desk inside the garden, so go there before anything else. Then matcha by JR Uji station.",
    "1.5–2 hours", ["temple", "history", "daytrip", "tea", "kids"], al=["Byodoin", "Byodo-in", "Phoenix Hall", "Uji"],
    t=24, tt="JR Nara Line to Uji (¥240)",
    hl=["Garden + museum ¥700, 8:45–17:30, open every day", "Phoenix Hall interior +¥300, every 20 min from 9:30, 35 per slot", "Slot tickets first come from 9:10", "Ask for the written English explanation"],
    av=A(hours="8:45–17:30", price="¥700 (+¥300 inside the hall)", status="verified", checked="2026-12-03", src=UH), q="平等院")
UT = "uji-tea-food-beyond-matcha-ice-cream"
add("uji-gyokuro", "Gyokuro tasting at Takumi no Yakata", "experience", "Uji", UT,
    "Brew Uji's shaded gyokuro with staff, then eat the soft leaves; ¥1,760 with a sweet.",
    "Gyokuro is Uji's luxury leaf tea, from bushes shaded before picking and brewed slowly in a small pot. At Takumi no Yakata, a tea hall 3 minutes from Keihan Uji, staff show you how to brew it, and then you taste the soaked leaves, soft and sweet enough to eat. For the full lesson there's a brewing class by booking.",
    "45 min", ["tea", "food", "rainy", "daytrip"], al=["Takumi no Yakata", "Uji gyokuro", "gyokuro"],
    t=24, tt="JR Nara Line to Uji (¥240)",
    hl=["Gyokuro with a sweet ¥1,760", "Café 11:00–17:00, last order 16:30", "Closed Wednesdays and 29 Dec – 4 Jan", "Brewing class ¥1,500 at 11:00 or 13:30, by booking (0774-23-0888)"],
    av=A(closed=[["2026-12-29", "2027-01-04"]], weekly=[[3, None, None]], hours="11:00–17:00 (last order 16:30)", price="¥1,760", status="verified", checked="2026-12-10", src=UT), q="匠の館 宇治")
add("sanzen-in", "Ohara and Sanzen-in", "sight", "Ohara", UH,
    "One quiet temple in the hills north of Kyoto, about 55 minutes away; ¥700.",
    "When you want Kyoto quiet. Sanzen-in sits in the farming valley of Ohara, a 10-minute walk uphill from the bus stop. It's the longest ride of Kyoto's half-day escapes, so give it about four hours with the trip; the temple says the subway-plus-bus route is steadier when roads are busy.",
    "About 4 hours with the trip", ["temple", "daytrip", "quiet", "nature"], al=["Ohara", "Sanzen-in", "Sanzenin"],
    t=55, tt="Subway to Kokusaikaikan + Kyoto Bus 19 (distance fare)",
    hl=["¥700, open every day", "Dec–Feb 9:00–16:30", "Kyoto Bus: tap your IC card on and off", "Or direct Kyoto Bus 17 from stop C3, about 70 min"],
    av=A(hours="9:00–16:30 (Dec–Feb)", price="¥700", status="verified", checked="2026-12-03", src=UH), q="三千院")
add("kurama-kibune", "Kurama to Kibune mountain walk", "nature", "Kurama", UH,
    "Over the mountain from Kurama-dera to Kifune Shrine; snowy steps lit at weekends from mid-January.",
    "Kurama-dera's own walking course: from the station up the old zigzag path (or the cable car) to the main hall, on to Maoden, then down to Kifune Shrine and Kibuneguchi Station. Start by 9:00 and wear shoes for a dirt trail. On winter weekends Kifune Shrine lights its snowy stone steps after dark.",
    "About 5 hours with the trip", ["nature", "hike", "daytrip", "temple", "winter"], al=["Kurama", "Kibune", "Kifune", "Kurama-dera", "Kifune Shrine", "Kurama-Kibune"],
    t=60, tt="Subway, Keihan and Eizan Railway (about ¥970)",
    hl=["Kurama-dera ¥500; cable car ¥200 one way, 8:40–16:25", "Kifune Shrine free, 6:00–18:00 (Dec–Apr)", "Cable car closed 21–25 Dec 2026 (you can walk up)", "Day ticket ¥2,100 only pays with extra rides"],
    av=A(price="Kurama-dera ¥500", status="verified", checked="2026-12-03", src=UH,
         events=[E("Kifune Shrine snow light-up", "2027-01-15", "2027-02-28", "Saturdays and Sundays, sunset to 20:00")], note="Cable car closed 21–25 Dec 2026 for inspection."), q="鞍馬寺")
AH = "amanohashidate-day-trip-from-osaka-how-much-time"
add("amanohashidate", "Amanohashidate", "nature", "Amanohashidate", AH,
    "One of Japan's 'three great views': a 3.6 km pine sandbar to see from above, then cross by bike.",
    "A 3.6 km sandbar of pine trees with sea on both sides. Ride the chairlift or monorail up to View Land by the station for the view over the bay, then cross the sandbar on foot (about 50 minutes) or by rental bike (15–20 minutes) to the Kasamatsu cable car, and take the boat back. It's a long train ride, so leave early.",
    "Full day", ["nature", "views", "daytrip", "bike"], al=["Amanohashidate", "Ama-no-hashidate", "View Land", "Kasamatsu Park"],
    hl=["View Land ¥1,000 return incl. entry, 9:00–17:00 (16 Nov–15 Feb)", "Rental bikes ¥500 for 2 hours, drop-off on the other side", "Boat across 12 min, ¥800 one way", "Kasamatsu cable car ¥800 return, last 17:00 in Dec–Jan", "Last stretch is the Kyoto Tango Railway: not covered by the JR Pass"],
    av=A(hours="View Land 9:00–17:00 (16 Nov – 15 Feb)", price="View Land ¥1,000", status="verified", checked="2026-12-10", src=AH), q="天橋立駅")
KM = "komyo-ji-nagaokakyo-without-a-car"
add("komyo-ji", "Komyo-ji, Nagaokakyo", "sight", "Nagaokakyo", KM,
    "A quiet hillside temple with a 200 m maple approach; free outside the autumn weeks.",
    "The head temple where Honen first taught the nembutsu. You walk up the gentle Nyonin-zaka past the Momiji-sando, about 200 m with some 250 maples: a red tunnel from mid-November to early December, bare branches over moss the rest of winter. At the top are the main hall, an Amida statue about 2 m tall and a dry garden, and Honen's stone coffin in the grounds.",
    "About 2.5 hours from the station and back", ["temple", "quiet", "daytrip", "autumn"], al=["Komyo-ji", "Komyoji", "Nagaokakyo"],
    t=30, tt="JR to Nagaokakyo (about 11 min) + Hankyu Bus 17–19 min (¥230)",
    hl=["9:00–16:00, open daily", "Free outside the leaf weeks (2026: ¥1,000, 14 Nov – 6 Dec)", "Buses back about twice an hour; temple closes 16:00", "Taxi from JR Nagaokakyo about 9 min, about ¥1,400"],
    av=A(hours="9:00–16:00", price="Free (autumn season ¥1,000)", status="verified", checked="2026-12-10", src=KM), q="光明寺 長岡京")
KDc = "kyoto-in-december-2026"
# Phase 1 sprint run 9: both monthly markets roll on by themselves. _mon(day) = the next market day (today or later, Japan time), so no build shows an ended date.
import datetime as _dt
def _mon(day):
    import os
    t = _dt.date.fromisoformat(os.environ["JBS_TODAY"]) if os.environ.get("JBS_TODAY") else (_dt.datetime.utcnow() + _dt.timedelta(hours=9)).date()   # JBS_TODAY=2026-12-26 previews a later day
    y, m = t.year, t.month
    if t.day > day: y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return _dt.date(y, m, day)
def _dmy(d): return "%d %s %d" % (d.day, d.strftime("%b"), d.year)
_tj = _mon(21)
add("toji-market", "Toji's Kobo-ichi market", "event", "Kyoto Station", KDc,
    "Kyoto's big monthly temple market; December's Shimai-Kobo on the 21st is the busiest of the year.",
    "One of Kyoto's two big monthly markets: antiques, pottery, old kimono, plants and food in the grounds of Toji, and in December New Year decorations too. Toji is about 10 minutes' walk from Kintetsu Toji Station, one stop from Kyoto Station, so it fits on a travel day.",
    "1–2 hours", ["market", "local", "free", "history"], al=["Toji", "To-ji", "Kobo-ichi", "Kobo-san", "Shimai-Kobo"],
    hl=["The 21st of every month, 8:00–15:00 (next: %s)" % _dmy(_tj), "Free to browse", "Kintetsu to Toji (1 stop), then about 10 min on foot"],
    av=A("event", open=[[_tj.isoformat(), _tj.isoformat()]], outside="unknown", hours="8:00–15:00", price="Free to browse", status="verified", checked="2026-12-24", src=KDc, note="Held on the 21st of every month (Toji's own page toji.or.jp/mieku, read 24 Dec 2026); hours from our Kyoto in December guide."), q="東寺")
_kt = _mon(25)
if _kt.isoformat() == "2026-12-25":   # the December edition, as our Kyoto in December guide describes it
    add("kitano-tenmangu", "Kitano Tenmangu's Tenjin market", "event", "Kitano", KDc,
        "The year's last shrine market on 25 December: straw New Year decorations and stalls from 6:30.",
        "Kyoto's other big monthly market, at Kitano Tenmangu shrine. The 25 December edition, Shimai-Tenjin, closes the year: look for shimenawa straw decorations and herring roe for the New Year table among the usual stalls. Most are up by about 9:00.",
        "1–2 hours", ["market", "local", "free", "temple"], al=["Kitano Tenmangu", "Kitano Tenjin", "Shimai-Tenjin", "Tenjin-san"],
        hl=["Shimai-Tenjin: 25 Dec 2026, 6:30–21:00", "Most stalls up by about 9:00", "City bus 50 to Kitano Tenmangu-mae"],
        av=A("event", open=[["2026-12-25", "2026-12-25"]], outside="unknown", hours="6:30–21:00", price="Free to browse", status="verified", checked="2026-12-24", src=KDc, note="Held on the 25th of every month (the shrine's own page kitanotenmangu.or.jp/event, read 24 Dec 2026); hours from our Kyoto in December guide."), q="北野天満宮")
else:   # every other month: only what the shrine's own page says, plus the bus from our guide. The December hours (6:30–21:00) are NOT carried over.
    KITANO_GENERAL = True
    add("kitano-tenmangu", "Kitano Tenmangu's Tenjin market", "event", "Kitano", KDc,
        "Kyoto's other big monthly market: stalls fill the approach to Kitano Tenmangu on the 25th of every month.",
        "Kyoto's other big monthly market, at Kitano Tenmangu shrine. On the 25th of every month stalls line the approach all day, and the shrine grounds are lit up from sunset. The January and December markets are the busiest of the year.",
        "1–2 hours", ["market", "local", "free", "temple"], al=["Kitano Tenmangu", "Kitano Tenjin", "Shimai-Tenjin", "Hatsu-Tenjin", "Tenjin-san"],
        hl=["The 25th of every month (next: %s)" % _dmy(_kt), "Stalls line the approach all day; grounds lit up from sunset", "City bus 50 to Kitano Tenmangu-mae"],
        av=A("event", open=[[_kt.isoformat(), _kt.isoformat()]], outside="unknown", hours="Stalls all day; grounds lit up from sunset", price="Free to browse", status="verified", checked="2026-12-24", src=KDc, note="Held on the 25th of every month; the day's details are from the shrine's own page (kitanotenmangu.or.jp/event, read 24 Dec 2026). Stall hours are not listed there."), q="北野天満宮")
add("joya-no-kane", "New Year's Eve temple bells", "event", "Higashiyama", KDc,
    "Strike a temple bell yourself on 31 December, or watch 17 monks ring Chion-in's 70-tonne bell.",
    "On New Year's Eve temples strike their bells 108 times to clear away the year's desires. At Kodaiji you can ring it yourself (numbered tickets from 22:00, 108 groups); Shinnyo-do, Eikando, Mibu-dera and Chion-ji let anyone in the queue take a turn. Watching Chion-in's giant bell is by advance application; its trial ringing on 27 December is free to watch.",
    "2–3 hours", ["night", "culture", "temple", "winter"], al=["Joya no kane", "Chion-in", "Kodaiji", "Shinnyo-do", "Eikando", "New Year's Eve bells"],
    hl=["31 Dec: Kodaiji from 23:45, tickets from 22:00", "Shinnyo-do from 23:45; Eikando queue 23:00–24:30", "Chion-in watching by application, ¥3,000", "Chion-in trial ringing 27 Dec, 14:00, free", "Early option: Myoman-ji 15:00–17:00"],
    av=A("event", open=[["2026-12-27", "2026-12-31"]], outside="closed", hours="31 Dec, mostly from 23:30", status="verified", checked="2026-11-25", src=KDc,
         events=[E("Chion-in trial ringing", "2026-12-27", "2026-12-27", "14:00, free to watch"), E("New Year's Eve bells", "2026-12-31", "2026-12-31", "From about 23:30")]), q="高台寺")

# 19 Dec 2026 (daily Discover task, winter focus)
add("shigetsu", "Shigetsu, Zen vegetarian lunch in Tenryu-ji", "food", "Arashiyama", AR,
    "Zen vegetarian temple food inside Tenryu-ji's grounds; sets from ¥3,800, book 2–3 days ahead.",
    "Shigetsu serves shojin ryori, the Zen vegetarian temple food, inside Tenryu-ji. The Yuki set needs booking at least 2 days ahead; the larger Tsuki and Hana sets need 3 days and 2 or more people. You also pay the ¥500 garden ticket, so pair it with the garden and the bamboo grove on a quiet morning, and sit down out of the cold at 11:00.",
    "1 hour", ["food", "temple", "veg", "rainy", "local"], al=["Shigetsu"],
    t=11, tt="JR Sagano Line to Saga-Arashiyama (¥240), then about 13 min on foot",
    hl=["11:00–14:00, closed Thursdays", "Yuki set ¥3,800 (book 2 days ahead)", "Tsuki ¥6,500 and Hana ¥9,000 (3 days ahead, 2+ people)", "Plus the ¥500 Tenryu-ji garden ticket"],
    av=A(weekly=[[4, None, None]], hours="11:00–14:00", price="From ¥3,800 + ¥500 garden", reserve="required", rnote="Book 2–3 days ahead; fully booked days are marked on its calendar.", status="verified", checked="2026-12-03", src=AR), q="天龍寺")

# stations (no opening info)
for sid, n, area, g, why, al, q in [
    ("st-kyoto", "Kyoto Station", "Kyoto Station", "kyoto-station-which-exit", "Karasuma exit north for the city buses and Kyoto Tower; Hachijo exit south for the Shinkansen, Kintetsu to Nara and airport buses.", ["Kyoto Station", "Kyoto Eki"], "京都駅"),
    ("st-kawaramachi", "Kawaramachi / Gion", "Downtown", "kyoto-where-to-stay-first-trip", "Hankyu Kyoto-Kawaramachi and Keihan Gion-Shijo: Gion, Nishiki and the trains from Osaka.", ["Kawaramachi", "Kyoto-Kawaramachi", "Gion-Shijo"], "京都河原町駅"),
    ("st-karasuma", "Karasuma / Shijo", "Downtown", "kyoto-where-to-stay-first-trip", "Shijo-Karasuma: 3 min from Kyoto Station by subway, one Hankyu stop from Kawaramachi.", ["Karasuma", "Shijo", "Shijo-Karasuma"], "烏丸駅")]:
    add(sid.replace("st-", "") + "-station", n, "station", area, g, why, why, "Transit", ["transport"], al=al, av=A("station", src=g), q=q)

# 24 Dec 2026, 16:20 run (Ling 24 Dec 14:55: 7 of 9 new places to one new/thin city; Kyoto must-sees first). Facts from official pages read 24 Dec (src_url) or our guides.
HD = "how-many-days-in-kyoto-winter"
add("kyoto-imperial-palace", "Kyoto Imperial Palace (free, no booking)", "sight", "Kamigyo", HD,
    "Walk through the emperors' old palace for free, with no booking: gravel courtyards, the throne hall and gardens, and a free English tour at 10:00 and 14:00.",
    "The Kyoto Imperial Palace, the emperors' former palace, sits inside Kyoto Gyoen, the large park in the middle of the city. Today you can walk its set route for free and without registering: in through the Seishomon Gate, past the ceremonial halls and courtyards and through the gardens, on gravel paths, so wear comfortable shoes. A free English guided tour of about 50 minutes starts at 10:00 and 14:00. In winter it's open 9:00–16:00 (last entry 15:20), closed on Mondays and from 28 December to 4 January. It's about 5 minutes on foot from Imadegawa Station on the Karasuma subway line.",
    "1–1.5 hours", ["history", "free", "garden", "walk", "culture"], al=["Kyoto Imperial Palace", "Kyoto Gosho", "Kyoto Gyoen", "Imperial Palace Kyoto", "Seishomon Gate"],
    hl=["Free, no registration needed; enter by the Seishomon Gate", "October–February 9:00–16:00, last entry 15:20", "Closed Mondays (Tuesday if Monday is a holiday) and 28 Dec – 4 Jan", "Free English guided tour 10:00 and 14:00, about 50 min", "About 5 min on foot from Imadegawa (Karasuma subway line)"],
    av=dict(A(weekly=[[1, None, None]], closed=[["2026-12-28", "2027-01-04"]], hours="9:00–16:00 Oct–Feb (last entry 15:20)", price="Free", status="verified", checked="2026-12-24", src=HD, note="Hours, closing days, fee, gate, English tours and access read on the Imperial Household Agency's pages (kyoto-gosho.kunaicho.go.jp, sankan.kunaicho.go.jp) on 24 Dec 2026. Hours can change at short notice for court events."), src_url="https://sankan.kunaicho.go.jp/multilingual/lang/en/information.html"),
    q="京都御所")
add("sanjusangendo", "Sanjusangen-do (the hall of a thousand Kannon)", "sight", "Higashiyama", KD,
    "Walk the long wooden hall lined with row after row of gold Kannon statues; open every day, a short bus ride from Kyoto Station.",
    "Sanjusangen-do, properly Rengeo-in, is a long wooden temple hall where row upon row of standing gold Kannon statues fill the inside. You walk along the length of the hall indoors, which makes it a good stop on a cold or wet day. It's open every day of the year: in winter (16 November to 31 March) 9:00–16:00, last entry 15:30. Adults pay ¥600. From Kyoto Station take city bus 100, 206 or 208 to Hakubutsukan Sanjusangendo-mae, about 10 minutes, or walk about 7 minutes from Keihan Shichijo Station (Exit 2). Bus 206 carries on to Kiyomizu-dera, so the two fit one morning.",
    "45 min–1 hour", ["temple", "history", "indoor", "rainy", "culture"], al=["Sanjusangen-do", "Sanjusangendo", "Rengeo-in", "Rengeoin", "Thousand Kannon"],
    t=10, tt="City bus 100, 206 or 208 to Hakubutsukan Sanjusangendo-mae (about 10 min)",
    hl=["Open every day of the year", "16 Nov – 31 Mar 9:00–16:00 (last entry 15:30); Apr – 15 Nov 8:30–17:00", "Adults ¥600, junior and senior high ¥400, primary ¥300", "Bus 100, 206 or 208 from Kyoto Station, about 10 min", "About 7 min on foot from Keihan Shichijo (Exit 2)"],
    av=dict(A(hours="9:00–16:00 in winter (last entry 15:30)", price="¥600", status="verified", checked="2026-12-24", src=KD, note="Hours, fees, open-every-day and access read on the temple's own visiting page (sanjusangendo.jp) on 24 Dec 2026; winter hours confirmed on Kyoto City's official travel guide (kyoto.travel) the same day."), src_url="https://www.sanjusangendo.jp/visit/"),
    q="三十三間堂")
KX = "kyoto-station-which-exit"
add("kyoto-railway-museum", "Kyoto Railway Museum (steam train ride)", "family", "Umekoji", KX,
    "Ride a real steam train, climb into Shinkansen and try a driving simulator: 54 trains under one roof, three minutes from Kyoto Station by JR.",
    "Kyoto Railway Museum, in Umekoji Park west of Kyoto Station, holds 54 trains, from steam locomotives to Shinkansen, in a museum of about 30,000 square metres. Kids can try a train-driving simulator (these need a separate ticket in advance), dress up as railway staff and ride rail bicycles, and the SL Steam ride takes you on a 1 km round trip behind a working steam locomotive, about 10 minutes. It's mostly indoors, so it works on a cold or rainy day. Open 10:00–17:00 (last entry 16:30), closed on Wednesdays and 30 December – 1 January; adults ¥1,500. JR Sagano Line to Umekoji-Kyotonishi is about 3 minutes, then a 2-minute walk; or walk about 20 minutes west from Kyoto Station's Central exit.",
    "2–3 hours", ["kids", "family", "trains", "indoor", "rainy", "museum"], al=["Kyoto Railway Museum", "Kyoto Tetsudo Hakubutsukan", "SL Steam", "Umekoji steam train", "Umekoji"],
    t=3, tt="JR Sagano Line to Umekoji-Kyotonishi (about 3 min), then 2 min on foot",
    hl=["54 trains, from steam locomotives to Shinkansen", "SL Steam ride: 1 km round trip, about 10 min", "10:00–17:00, last entry 16:30; closed Wednesdays and 30 Dec – 1 Jan", "Adults ¥1,500, high school/university ¥1,300, primary/junior high ¥500, age 3+ ¥200", "2 min on foot from JR Umekoji-Kyotonishi; about 20 min on foot from Kyoto Station (Central exit)"],
    av=dict(A(weekly=[[3, None, None]], closed=[["2026-12-30", "2027-01-01"]], hours="10:00–17:00 (last entry 16:30)", price="Adults ¥1,500", status="verified", checked="2026-12-24", src=KX, note="Hours, closing days, fees and access read on the museum's own pages (kyotorailwaymuseum.jp) on 24 Dec 2026; the trains, SL Steam ride and hands-on activities on Kyoto City's official travel guide (kyoto.travel) the same day. The museum's yearly calendar has other closed days."), src_url="https://kyotorailwaymuseum.jp/en/guide"),
    q="京都鉄道博物館")
add("kyoto-aquarium", "Kyoto Aquarium", "family", "Umekoji", KX,
    "An inland city aquarium in Umekoji Park, open every day, 15 minutes' walk from Kyoto Station: an easy warm stop with kids next to the railway museum.",
    "Kyoto Aquarium sits in Umekoji Park, a short walk from the Kyoto Railway Museum, so families often do both on one day. It's an indoor visit that suits a cold or rainy afternoon, and it's open every day of the year, though entry can be limited on maintenance or event days, and hours follow its own calendar. Tickets are sold until one hour before closing. Adults pay ¥2,600, high school students ¥2,000, primary and junior high ¥1,400 and children 3 and over ¥900. It's about 15 minutes on foot from Kyoto Station's Central exit, 7 minutes from JR Umekoji-Kyotonishi, or city bus 205 or 208 from stop B3 to Shichijo Omiya / Kyoto Suizokukan-mae.",
    "1.5–2 hours", ["kids", "family", "aquarium", "indoor", "rainy"], al=["Kyoto Aquarium", "Kyoto Suizokukan", "Umekoji Park aquarium"],
    hl=["Open every day of the year (entry can be limited on maintenance or event days)", "Adults ¥2,600, high school ¥2,000, primary/junior high ¥1,400, age 3+ ¥900", "Tickets sold until 1 hour before closing; hours follow the aquarium's calendar", "About 15 min on foot from Kyoto Station (Central exit); 7 min from JR Umekoji-Kyotonishi", "Next to the Kyoto Railway Museum in Umekoji Park"],
    av=dict(A(hours="See the aquarium's calendar (tickets until 1 hour before closing)", price="Adults ¥2,600", status="partial", checked="2026-12-24", src=KX, note="Fees, open-every-day, ticket sales and access read on the aquarium's own pages (kyoto-aquarium.com) on 24 Dec 2026. Daily hours are only in its calendar, which we couldn't read."), src_url="https://en.kyoto-aquarium.com/about/access/"),
    q="京都水族館")
GR = "gion-kyoto-rules-where-to-walk"
add("yasaka-shrine", "Yasaka Shrine (open all night)", "sight", "Gion", GR,
    "Climb the steps at the top of Shijo-dori after dark, when the hanging lanterns are lit and the crowds have gone: Gion's shrine never closes.",
    "Yasaka Shrine, once called Gion Shrine and still known to Kyoto people as Gion-san, stands at the east end of Shijo-dori where Gion begins. Most temples around here shut at 16:30–17:00, but the shrine grounds are open 24 hours and free, so you can come after dinner or after a show at Gion Corner, when the hanging lanterns are lit and the day crowds have gone. Through the shrine to the east is Maruyama Park, and further on Chion-in. City bus 206 from Kyoto Station (the Kiyomizu-dera route) stops at Gion, steps from the shrine, for the flat ¥230 fare; by train it's about 5 minutes on foot from Keihan Gion-Shijo and about 10 from Hankyu Kyoto-Kawaramachi.",
    "20–40 min", ["shrine", "free", "night", "walk", "photo"], al=["Yasaka Shrine", "Yasaka-jinja", "Yasaka Jinja", "Gion Shrine", "Gion-san"],
    hl=["Open 24 hours, free", "Hanging lanterns lit in the evening: the quietest time to come", "Bus 206 from Kyoto Station to Gion, flat ¥230", "About 5 min on foot from Keihan Gion-Shijo, 10 from Hankyu Kyoto-Kawaramachi", "Maruyama Park and Chion-in lie just to the east"],
    av=dict(A(hours="Open 24 hours", price="Free", status="verified", checked="2026-12-24", src=GR, note="Open hours and access from our Gion guide (checked 14 Dec 2026, Kyoto City tourism page); names and the route east to Maruyama Park read on Kyoto City's official travel guide (kyoto.travel) on 24 Dec 2026."), src_url="https://kyoto.travel/en/itineraries/higashiyama-at-dawn/"),
    q="八坂神社")
add("sannenzaka-ninenzaka", "Sannenzaka and Ninenzaka (the old stone lanes)", "town", "Higashiyama", HD,
    "Walk down the stone-paved slopes from Kiyomizu-dera past old wooden townhouses, with the Yasaka Pagoda rising ahead: early morning is when they're quiet.",
    "Sannenzaka, the 'Three-Year Slope', and Ninenzaka below it are the stone-paved lanes that lead down from Kiyomizu-dera towards Yasaka Shrine through Higashiyama's old temple town. Partway down the Yasaka Pagoda (Hokan-ji) comes into view above the roofs, and both sides are lined with old wooden townhouses that are shops and tea houses by day. It's a public street, free at any hour; by day it's busy, so come early in the morning when the lanes are quiet, or walk it after Kiyomizu-dera on your way north to Yasaka Shrine and Gion, as our Kyoto itinerary does. It's a lived-in area: no tripods, and don't block the lane for photos.",
    "30–60 min", ["walk", "free", "photo", "history", "shopping"], al=["Sannenzaka", "Ninenzaka", "Sannen-zaka", "Ninen-zaka", "Three-Year Slope", "Yasaka Pagoda", "Hokan-ji"],
    hl=["Free, public street; quietest early in the morning", "Turn right a few minutes after leaving Kiyomizu-dera", "Yasaka Pagoda (Hokan-ji) comes into view partway down", "Carry on north to Yasaka Shrine and Gion", "Residential area: no tripods, don't block the lane"],
    av=dict(A(hours="Open at all hours (shops by day)", price="Free", status="verified", checked="2026-12-24", src=HD, note="Route, pagoda view and visitor manners read on Kyoto City's official travel guide (kyoto.travel, 'Higashiyama at Dawn') on 24 Dec 2026; the Kiyomizu-dera → Sannenzaka/Ninenzaka → Yasaka Shrine order from our Kyoto days guide (20 Dec 2026)."), src_url="https://kyoto.travel/en/itineraries/higashiyama-at-dawn/"),
    q="産寧坂")
add("kyoto-tower", "Kyoto Tower observation deck", "views", "Kyoto Station", KX,
    "Look out over Kyoto from the deck across from Kyoto Station, open until 21:00, so it works for a first look on arrival or a night view on your last evening.",
    "Kyoto Tower stands straight across from Kyoto Station's Central (Karasuma) exit, at the foot of which is the city bus terminal, and its observation deck gives you the view over the city. It's open late, 10:00–21:00 (last entry 20:30), so you can go up on arrival day before checking in, or on your last night after dinner. Adults pay ¥1,000, high school students ¥800, primary and junior high ¥700, children under 6 ¥300 and under 3 free.",
    "30–45 min", ["views", "night", "photo", "kids"], al=["Kyoto Tower", "Nidec Kyoto Tower", "Kyoto Tower observation deck"],
    hl=["10:00–21:00, last entry 20:30", "Adults ¥1,000, high school ¥800, primary/junior high ¥700, under 6 ¥300, under 3 free", "Straight across from Kyoto Station's Central (Karasuma) exit", "The city bus terminal is at its foot: easy before or after a bus ride"],
    av=dict(A(hours="10:00–21:00 (last entry 20:30)", price="Adults ¥1,000", status="verified", checked="2026-12-24", src=KX, note="Hours and fees read on the tower's own page (kyoto-tower.jp) on 24 Dec 2026; location from our Kyoto Station exits guide (25 Nov 2026)."), src_url="https://www.kyoto-tower.jp/en/fee/"),
    q="Kyoto Tower")

# 24 Dec 2026, 18:20 run (Ling 24 Dec 14:55: 7 of 9 to one thin city, must-book first). Facts from our guides (checked 24 Dec) or official pages read 24 Dec (src_url).
SG = "sagano-romantic-train-tickets-arashiyama"
add("sagano-romantic-train", "Sagano Romantic Train (Torokko line through the Hozugawa gorge)", "experience", "Arashiyama", SG,
    "Ride an open-sided sightseeing train for 25 minutes along the Hozugawa river gorge, from Saga past the bamboo grove to Kameoka, then come back down by river boat.",
    "The Sagano Romantic Train, also called the Sagano Scenic Railway or the Torokko train, is a sightseeing train, not transport: about 7 km in about 25 minutes from Torokko Saga, past Torokko Arashiyama beside the bamboo grove and Torokko Hozukyo in the middle of the gorge, to Torokko Kameoka. What you watch is the river below and the hillsides. Note the winter break: the old cars make their last run on 29 December 2026, and a new four-car train with glass panels and a semi-open deck starts on 1 March 2027, when a seated adult ride becomes ¥1,500 (¥880 fare plus ¥620 seat). Book on the railway's own website from midnight Japan time 30 days ahead and show the QR code at the gate. Start at Torokko Saga, about 5 minutes on foot from JR Saga-Arashiyama, and come back by the Hozugawa river boat or by JR from Umahori.",
    "25 min ride (half a day with the way back)", ["train", "views", "nature", "photo", "kids"], al=["Sagano Romantic Train", "Sagano Scenic Railway", "Sagano Torokko", "Torokko train", "Romantic Train", "Torokko Saga"],
    t=11, tt="JR Sagano Line rapid to Saga-Arashiyama (about 11 min), then about 5 min on foot to Torokko Saga",
    hl=["About 7 km in about 25 minutes, Torokko Saga → Torokko Kameoka", "No trains 30 Dec 2026 – end of Feb 2027; the new train starts 1 March 2027", "From 1 March 2027: seated adult ¥1,500, child ¥750; deck fare only ¥880", "Book on the railway's website from midnight Japan time, 30 days ahead; QR ticket", "Window seats are A and D; free cancellation until 23:59 the day before"],
    av=A(closed=[["2026-12-30", "2027-02-28"]], hours="Hourly trains from Saga 9:02–16:02 on the regular timetable", price="¥880 (to 29 Dec); ¥1,500 seated from 1 Mar 2027", reserve="recommended", rnote="Seats go on sale at midnight Japan time 30 days before the ride; blossom and autumn weeks sell out.", status="verified", checked="2026-12-24", src=SG, note="All facts from our Sagano Romantic Train guide (checked 24 Dec 2026 on the Sagano Scenic Railway, JR West and Kyoto City Tourism Association pages). Some days in the season are closed days: see the railway's calendar."),
    q="トロッコ嵯峨駅")
add("hozugawa-boat", "Hozugawa River Boat Ride (Kameoka to Arashiyama)", "experience", "Arashiyama", SG,
    "Sit in a wooden boat steered by boatmen with poles and oars for about two hours down the Hozugawa gorge, from Kameoka to the bridge at Arashiyama.",
    "The Hozugawa River Boat Ride carries you about 16 km down the Hozugawa gorge in a wooden boat, from Kameoka to Arashiyama, in about 2 hours, ending near Togetsukyo Bridge. In winter (9 December to 9 March) boats leave 10:00–14:30, and the ride stops every year from 29 December to 4 January, on safety inspection days and in bad weather or high water. Adults pay ¥6,000 and children ¥4,500. The boarding place is at the foot of Hozu Bridge, about 8 minutes on foot from the North exit of JR Kameoka Station on the Sagano Line. Our pick from March: the Sagano Romantic Train up to Kameoka and the boat back down the same gorge; the counter inside Torokko Saga Station sells same-day boat tickets and arranges the shuttle to the pier.",
    "About 2 hours on the river", ["boat", "nature", "views", "river", "daytrip"], al=["Hozugawa River Boat Ride", "Hozugawa Kudari", "Hozu River boat", "Hozugawa boat", "Hozugawa river boat"],
    hl=["About 16 km, about 2 hours, Kameoka → Arashiyama", "Winter (9 Dec – 9 Mar): boats 10:00–14:30", "Adults ¥6,000, children ¥4,500", "No boats 29 Dec – 4 Jan, on inspection days or in high water", "Board at Hozu Bridge, about 8 min on foot from JR Kameoka (North exit)"],
    av=dict(A(closed=[["2026-12-29", "2027-01-04"]], hours="10:00–14:30 in winter (9 Dec – 9 Mar)", price="Adults ¥6,000", status="verified", checked="2026-12-24", src=SG, note="Fares, ride length, winter hours, New Year break and access read on Kyoto City's official tourism site (ja.kyoto.travel, Hozugawa Kudari page) on 24 Dec 2026; distance and the train-up, boat-down plan from our Sagano Romantic Train guide (24 Dec 2026). That page gives two start dates for the winter timetable (8 or 9 December)."), src_url="https://ja.kyoto.travel/event/single.php?event_id=4450"),
    q="保津川下り乗船場", img=("https://images.pexels.com/photos/33229947/pexels-photo-33229947.jpeg?auto=compress&cs=tinysrgb&w=900", "Photo: Pexels"))
KM = "kyoto-kimono-rental-where-to-rent-what-it-costs"
add("kyoto-kimono", "A day in a rented kimono in Gion and Higashiyama", "experience", "Gion", KM,
    "Get dressed in a kimono in the morning, walk Gion's lantern-lit lanes and the slopes up to Kiyomizu-dera at a kimono's pace, and hand it back by about 17:30.",
    "You arrive at the rental shop in your own clothes, choose a kimono and a belt, and the staff dress you layer by layer; women usually have their hair put up. You leave your clothes and bag at the shop and walk out in sandals and split-toe socks into the old streets: Yasaka Shrine, Ninenzaka and Sannenzaka, Kiyomizu-dera. A standard plan at Kyoto's well-known shops costs about ¥3,000 to ¥5,500 including the dressing, which takes about an hour, so book a 9:00 or 10:00 slot. Every shop has a return time around 17:30, and last dressing is earlier, so plan one area, not three. Winter suits it: clear light, fewer people, and shops rent haori jackets and shawls; wear thin thermals underneath and bring gloves. Rain doesn't cancel it.",
    "A full day (about 1 hour to get dressed)", ["culture", "photo", "walk", "experience", "couples"], al=["Kimono rental Kyoto", "Kyoto kimono rental", "Kimono in Kyoto", "Yumeyakata", "Kimono walk Gion"],
    hl=["Standard plan about ¥3,000–5,500 with dressing, at the well-known shops", "About 1 hour to get dressed: book a 9:00 or 10:00 slot", "Return by about 17:30; next-day or hotel returns cost extra at some shops", "Winter extras: haori jacket, shawl or fur wrap to rent", "Walk one area: Yasaka Shrine, Ninenzaka/Sannenzaka, Kiyomizu-dera"],
    av=A(hours="Most shops: dressing from the morning, return by about 17:30", price="About ¥3,000–5,500", reserve="recommended", rnote="Book the earliest slot online; cancellation rules differ by shop.", status="verified", checked="2026-12-24", src=KM, note="All facts from our kimono rental guide (checked 24 Dec 2026 on the shops' own websites and Kyoto City Tourism Association). Yumeyakata is closed 31 Dec – 3 Jan."),
    q="八坂神社", img=("https://images.pexels.com/photos/35195397/pexels-photo-35195397.jpeg?auto=compress&cs=tinysrgb&w=900", "Photo: Pexels"))
FD = "fushimi-inari-dawn-day-or-after-dark"
add("tofukuji", "Tofuku-ji (Zen temple and the Tsutenkyo bridge)", "sight", "Higashiyama", FD,
    "Cross the wooden Tsutenkyo bridge over a maple valley and sit by the modern rock gardens of one of Kyoto's largest Zen temples, one stop from Fushimi Inari.",
    "Tofuku-ji, founded in 1236, is one of Kyoto's largest Zen temple complexes, with many sub-temples and gardens of moss and stone, including the modern Hojo Garden. Its Sanmon gate, from 1425, is the oldest Zen-style gate of its kind, and the grounds keep Muromachi-period buildings such as the meditation hall. The covered Tsutenkyo bridge crosses a valley of maples: packed in autumn, quiet in winter. From 7 December to 31 March it's open 9:00–15:30 (entry until 15:30, gates close 16:00). Tsutenkyo and Kaisando cost ¥600 for adults, and the Hojo garden is a separate ticket. It's one JR Nara Line stop from Kyoto Station to Tofukuji, and one stop from Inari, so it fits after a dawn climb at Fushimi Inari.",
    "1–1.5 hours", ["temple", "garden", "zen", "history", "quiet"], al=["Tofuku-ji", "Tofukuji", "Tsutenkyo", "Tsutenkyo Bridge", "Tofukuji Hojo Garden"],
    hl=["Zen temple founded 1236; Sanmon gate from 1425", "7 Dec – 31 Mar: 9:00–15:30 (gates close 16:00)", "Tsutenkyo bridge and Kaisando: adults ¥600, children ¥300", "Hojo garden: separate ticket", "JR Nara Line: one stop from Kyoto Station, one stop from Inari"],
    av=dict(A(hours="9:00–15:30 (7 Dec – 31 Mar)", price="Tsutenkyo ¥600", status="verified", checked="2026-12-24", src=FD, note="Hours and fees read on the temple's own visiting page (tofukuji.jp/guide) on 24 Dec 2026; history, gardens and Sanmon gate on Kyoto City's official travel guide (kyoto.travel, Fushimi Inari to Tofuku-ji hike) the same day. The one-stop JR route from our Fushimi Inari and Kiyomizu-dera guides."), src_url="https://tofukuji.jp/guide/"),
    q="東福寺")
add("kyoto-manga-museum", "Kyoto International Manga Museum (read from a 200 m wall of manga)", "sight", "Karasuma-Oike", HD,
    "Pull any of about 50,000 manga off a 200 m wall of shelves and read it anywhere in a 1929 school building: a warm, quiet afternoon in central Kyoto.",
    "The Kyoto International Manga Museum was Japan's first museum devoted to manga, in a building from 1929 that was an elementary school. It holds about 300,000 manga and related items, and about 50,000 of them sit on shelves that run some 200 m through the building, free to read once you're in: take a book anywhere on the grounds except the toilets and event halls, and put it back when you're done. Most titles are in Japanese; translated manga in several languages are in the Manga Expo corner on the 1st floor. Hours are 10:00–17:00 (last entry 16:30), and you can leave and come back the same day with your ticket. Adults pay ¥1,200, ages 13–18 ¥400 and ages 6–12 ¥200. It's 2 minutes on foot from Karasuma Oike Station (Exit 2, turn right), 3 subway stops from Kyoto Station.",
    "1.5–3 hours", ["museum", "indoor", "rainy", "manga", "anime", "kids"], al=["Kyoto International Manga Museum", "Kyoto Manga Museum", "Manga Museum", "Wall of Manga", "Kyotomm"],
    t=6, tt="Karasuma subway line, 3 stops to Karasuma Oike (about 6 min)",
    hl=["About 50,000 manga on 200 m of shelves, free to read inside", "10:00–17:00, last entry 16:30; same-day re-entry", "Adults ¥1,200, 13–18 ¥400, 6–12 ¥200", "Translated manga in the Manga Expo corner (1F)", "2 min from Karasuma Oike (Exit 2, turn right)"],
    av=dict(A(hours="10:00–17:00 (last entry 16:30)", price="Adults ¥1,200", status="partial", checked="2026-12-24", src=HD, note="Collection, hours, fees, re-entry and access read on the museum's own pages (kyotomm.jp FAQ, access, Wall of Manga) and Kyoto City's travel guide (kyoto.travel) on 24 Dec 2026. Closed days are only in the museum's calendar, which we didn't read."), src_url="https://kyotomm.jp/en/faq/"),
    q="京都国際マンガミュージアム")
add("nishi-hongwanji", "Nishi Hongwanji (morning prayers in a World Heritage temple)", "sight", "Kyoto Station", KX,
    "Walk into the huge halls of a World Heritage temple near Kyoto Station from 5:30, and join the 6:00 morning service with the monks if you're up early.",
    "Nishi Hongwanji, 'Onishi-san' to Kyoto people, is the head temple of the Hongwanji branch of Shin Buddhism, founded in 1272. Its grounds are a World Cultural Heritage site, and Kyoto City calls it the finest example of Momoyama-period architecture in Kyoto, with National Treasures that include the oldest Noh stage in Japan (the Shoin and Hiunkaku aren't usually open). The two great halls, the Amidado and the Goeido, face Horikawa-dori. The gates open at 5:30 and close at 17:00, and the morning service starts at 6:00 in the Amidado and then the Goeido, with a short morning talk in the Goeido: a calm way to start a day before the sights get busy. The temple's pages list no admission fee for the grounds. From Kyoto Station take city bus 9, 28 or 75 to Nishi Hongwanji-mae, or a taxi of about 5 minutes.",
    "30–60 min", ["temple", "history", "morning", "culture", "quiet"], al=["Nishi Hongwanji", "Nishi Hongan-ji", "Nishi-Hongwan-ji", "Onishi-san", "Hongwanji"],
    hl=["Gates 5:30–17:00", "Morning service 6:00 in the Amidado, then the Goeido", "World Cultural Heritage site; head temple of Shin Buddhism, founded 1272", "No admission fee listed on the temple's pages", "City bus 9, 28 or 75 from Kyoto Station to Nishi Hongwanji-mae"],
    av=dict(A(hours="5:30–17:00", price="No fee listed", status="partial", checked="2026-12-24", src=KX, note="Gate hours, morning service, halls and World Heritage status read on the temple's own pages (hongwanji.kyoto) on 24 Dec 2026; history and the Noh stage on Kyoto City's travel guide (kyoto.travel) the same day. Walking time from Kyoto Station isn't given there."), src_url="https://www.hongwanji.kyoto/visit/"),
    q="西本願寺")
add("higashi-honganji", "Higashi Hongan-ji and Shosei-en Garden (one of the world's largest wooden halls)", "sight", "Kyoto Station", KX,
    "Stand inside one of the largest wooden buildings in the world, a short walk from Kyoto Station, then walk the quiet pond garden of Shosei-en.",
    "Higashi Hongan-ji, the head temple of the Otani branch of Shin Buddhism, sits just north of Kyoto Station. Its Goei-do (Founder's Hall), 76 m long, 58 m wide and 38 m high, is one of the largest wooden structures in the world; next to it the Amida-do has an altar gilded entirely in gold leaf under a roof of 10,800 tiles. The grounds are open 6:20–16:30 from November to February (5:50–17:30 March to October), and the temple's gallery is free. A short walk east is Shosei-en, the temple's separate garden, open all year 9:00–16:00 in winter (reception to 15:30) for a maintenance donation of ¥700 for adults, ¥300 for ages 13–18 and free for 12 and under; it's about 10 minutes on foot from JR Kyoto Station.",
    "45 min–1.5 hours", ["temple", "garden", "history", "rainy"], al=["Higashi Hongan-ji", "Higashi Honganji", "Higashi-Hongan-ji", "Shosei-en", "Shoseien Garden", "Kikoku-tei"],
    hl=["Goei-do: 76 × 58 m, 38 m high, one of the largest wooden structures in the world", "Grounds Nov–Feb 6:20–16:30; Mar–Oct 5:50–17:30", "Shosei-en garden: winter 9:00–16:00 (reception to 15:30), donation ¥700 adults", "Shosei-en is about 10 min on foot from JR Kyoto Station", "The temple gallery is free"],
    av=dict(A(hours="Grounds 6:20–16:30 (Nov–Feb)", price="Shosei-en ¥700 donation; gallery free", status="verified", checked="2026-12-24", src=KX, note="Hall sizes, hours, gallery, and Shosei-en hours, donation and walking time read on the temple's own English pages (english.higashihonganji.or.jp) on 24 Dec 2026; winter hours confirmed on Kyoto City's travel guide (kyoto.travel) the same day."), src_url="https://english.higashihonganji.or.jp/templebuildings/"),
    q="東本願寺")

# 25 Dec 2026, 00:20 run (Ling 24 Dec 14:55: 7 of 9 to one thin city, must-sees first). Facts from official pages read 25 Dec (src_url) or our guides.
KB = "kyoto-bus-pass-which-ticket"
add("monkey-park-iwatayama", "Arashiyama Monkey Park Iwatayama (wild macaques above the city)", "nature", "Arashiyama", AS,
    "Walk up the hill across the river from Arashiyama to a clearing at 160 m where about 120 wild Japanese macaques roam free, with the whole of Kyoto spread out below.",
    "Arashiyama Monkey Park Iwatayama is a hillside park across the Katsura River from Arashiyama, home to a troop of about 120 wild Japanese macaques that roam freely around you. Kyoto University primatologists studied this troop from 1954 and helped open the park in 1957. You walk up to the visitor centre at about 160 m above sea level, where the monkeys gather and the city of Kyoto opens up beneath you, a good contrast to the crowded lanes by the river. Feeding works the other way round from what you'd expect: you may not feed the monkeys in the open, but inside the visitor centre you can buy peanuts or apple pieces and hand them out through the wire fence. Keep a safe distance outside. It's open 9:00–16:00 and closes on irregular days; adults pay ¥550 and children from age 4 to junior high ¥250. The entrance is about 5 minutes on foot from Hankyu Arashiyama Station, or 3 minutes from the Kyoto Bus Nakanoshima stop.",
    "1–1.5 hours", ["animals", "nature", "kids", "views", "walk", "photo"], al=["Arashiyama Monkey Park", "Monkey Park Iwatayama", "Iwatayama Monkey Park", "Iwatayama", "Arashiyama monkeys", "嵐山モンキーパークいわたやま"],
    hl=["About 120 wild Japanese macaques roam free around you", "Visitor centre at about 160 m: a view over all of Kyoto", "Feed them only from inside the visitor centre, through the fence", "9:00–16:00; closed on irregular days", "Adults ¥550, children 4 to junior high ¥250; 5 min from Hankyu Arashiyama"],
    av=dict(A(hours="9:00–16:00", price="Adults ¥550", status="partial", checked="2026-12-25", src=AS, note="Troop size, history, height, hours, fees, feeding rule and access read on Kyoto City's Nishikyo Ward page on the park (city.kyoto.lg.jp) on 25 Dec 2026. The park closes on irregular days, which that page doesn't list: check before a special trip."), src_url="https://www.city.kyoto.lg.jp/nisikyo/page/0000280184.html"),
    q="嵐山モンキーパークいわたやま")
add("kyoto-national-museum", "Kyoto National Museum (Buddhist statues, scrolls and a quiet garden)", "sight", "Higashiyama", KD,
    "Spend a cold or rainy morning with Buddhist statues, painted scrolls, ceramics and samurai-era treasures in Kyoto's national museum, across the road from Sanjusangen-do.",
    "The Kyoto National Museum opened in 1897 at the foot of Higashiyama, and its collection covers the arts of Kyoto and East Asia: archaeological finds, ceramics, Buddhist sculpture, painting, calligraphy, and lacquer, metalwork and textiles. The collection exhibitions are in the modern Heisei Chishinkan wing; when a special exhibition is on, it takes over almost all of the galleries, so what you see depends on the season. The garden with its outdoor exhibits stays open even when the galleries are closed for a change of display. It's open 9:30–17:00 in general, with later hours on some Fridays, and closed on Mondays (the next day when Monday is a holiday) and over the New Year holidays. A collection-exhibition ticket is ¥700 for adults; the garden alone, on days the galleries are closed, is ¥300. It's about 7 minutes on foot east along Shichijo-dori from Keihan Shichijo Station, or city bus 206 or 208 from Kyoto Station bus stop D2 to Hakubutsukan Sanjusangendo-mae, the same stop as Sanjusangen-do.",
    "1.5–2 hours", ["museum", "art", "history", "indoor", "rainy", "culture"], al=["Kyoto National Museum", "Kyohaku", "Heisei Chishinkan", "京都国立博物館"],
    hl=["Buddhist sculpture, painting, calligraphy, ceramics and crafts, in a museum opened in 1897", "9:30–17:00; closed Mondays (next day if a holiday) and the New Year holidays", "Collection exhibitions ¥700 for adults; garden only ¥300 on closed-gallery days", "7 min on foot from Keihan Shichijo", "Bus 206 or 208 from Kyoto Station (D2): same stop as Sanjusangen-do"],
    av=dict(A(weekly=[[1, None, None]], hours="9:30–17:00", price="Collection exhibitions ¥700", status="verified", checked="2026-12-25", src=KD, note="Hours, closing days, fees, galleries and garden read on the museum's own FAQ page and access page (kyohaku.go.jp) on 25 Dec 2026. Special exhibitions have their own prices and hours, and the museum sometimes closes for installations."), src_url="https://www.kyohaku.go.jp/eng/visit/faq/"),
    q="京都国立博物館")
add("shimogamo-shrine", "Shimogamo Shrine (a World Heritage shrine in an old forest)", "sight", "Demachiyanagi", HD,
    "Walk through an old forest between two rivers to vermilion halls and little bridges over streams at one of Kyoto's oldest shrines, 12 minutes from Demachiyanagi.",
    "Shimogamo Shrine, also called Kamomioya Shrine, was the family shrine of the Kamo clan, who lived here before the capital moved to Kyoto, and it is part of Kyoto's World Heritage listing. It stands where the Kamogawa and Takanogawa rivers meet, inside an old forest, and the way in is the best part: you walk the forest path to vermilion wooden buildings, small curved bridges over streams and several smaller shrines. It's the sister shrine of Kamigamo Shrine a few kilometres north, and the two hold the Aoi Matsuri, one of Kyoto's three great festivals, on 15 May. From Keihan Demachiyanagi Station it's about 12 minutes on foot; from Kyoto Station take city bus 4 or 205 to Shimogamo-jinja-mae or Tadasu-no-mori-mae. A taxi from Kyoto Station is about 20 minutes and ¥2,000–3,000.",
    "45 min–1 hour", ["shrine", "forest", "walk", "history", "quiet", "photo"], al=["Shimogamo Shrine", "Shimogamo-jinja", "Shimogamo Jinja", "Kamomioya Shrine", "Kamo Mioya Shrine", "Tadasu no Mori", "下鴨神社"],
    hl=["Shrine of the Kamo clan, older than Kyoto as a capital; World Heritage", "An old forest path between the Kamogawa and Takanogawa rivers", "Vermilion halls, little bridges over streams, several smaller shrines", "About 12 min on foot from Keihan Demachiyanagi", "City bus 4 or 205 from Kyoto Station to Shimogamo-jinja-mae"],
    av=dict(A(hours="Not listed on the pages we read", price="No fee listed", status="partial", checked="2026-12-25", src=HD, note="History, setting and festival read on Kyoto City's official travel guide (kyoto.travel) and access on the shrine's own access page (shimogamo-jinja.or.jp) on 25 Dec 2026. Neither page gives opening hours."), src_url="https://www.shimogamo-jinja.or.jp/en/access"),
    q="下鴨神社")
add("daigoji", "Daigo-ji (a World Heritage temple with a mountain above it)", "sight", "Daigo", HD,
    "Walk the huge grounds of Daigo-ji, a World Heritage temple from 874 in Kyoto's south-east, from the Sanbo-in garden to the pagoda, and climb to Kami-Daigo on the mountain if the weather allows.",
    "Daigo-ji was officially founded in 874 on Mount Daigo by Shobo Rigen Daishi, a disciple of Kukai, and became a UNESCO World Heritage Site in 1994. It's in two parts: the lower temple at the foot of the mountain, with the Sanbo-in, the Garan (main temple area) and the Reihokan treasure house, and Kami-Daigo, the upper temple on the mountain itself. In winter (from the day after the first Sunday of December to the end of February) the lower temple is open 9:00–16:30 on a combined ticket for Sanbo-in, Reihokan and Garan: ¥800 for adults, ¥600 for high school and junior high students, free for primary school children. Ticket sales end an hour before closing and last entry is 30 minutes before. Kami-Daigo is open 9:00–15:00 in winter, you must be back at the foot of the mountain by 17:00, and the mountain can be closed in bad weather. The temple asks visitors to come by public transport: the roads are narrow and parking is limited.",
    "2–3 hours (more with Kami-Daigo)", ["temple", "garden", "history", "walk", "quiet"], al=["Daigo-ji", "Daigoji", "Daigo-ji Temple", "Sanbo-in", "Sanboin", "Kami-Daigo", "醍醐寺"],
    hl=["Founded 874; UNESCO World Heritage Site since 1994", "Winter: Sanbo-in, Reihokan and Garan 9:00–16:30 on one ticket", "Combined ticket ¥800 adults, ¥600 students, primary school free", "Kami-Daigo on the mountain: 9:00–15:00 in winter, down by 17:00, closed in bad weather", "Come by public transport: narrow roads, little parking"],
    av=dict(A(hours="9:00–16:30 in winter (Kami-Daigo 9:00–15:00)", price="Combined ticket ¥800", status="partial", checked="2026-12-25", src=HD, note="Winter hours, last entry and fees read on the temple's own Open & Fee page (daigoji.or.jp) on 25 Dec 2026; founding and World Heritage year on its English home page the same day. Those pages don't give closed days or the walk from the station, and the Kami-Daigo fee isn't clear on them."), src_url="https://daigoji.or.jp/guide_fee_e.html"),
    q="醍醐寺")
add("kyoto-botanical-garden", "Kyoto Botanical Gardens (a warm glasshouse on a cold day)", "nature", "Kitayama", HD,
    "Step out of the cold into a 4,700 m² glasshouse of tropical plants, then walk 24 hectares of gardens beside the Kamogawa, right outside Kitayama Station.",
    "The Kyoto Botanical Gardens, run by Kyoto Prefecture, cover about 24 hectares with more than 10,000 kinds of plants, by the Kamogawa in the north of the city. The reason to come in winter is the conservatory: about 4,700 m² under glass, up to 14.8 m high, with a 460 m path through tropical and desert plants, warm when Kyoto is cold. Outside, the gardens are spacious and quiet out of season. The gardens are open 9:00–17:00 (last entry 16:00) and the conservatory 10:00–16:00 (last entry 15:30); both close from 28 December to 4 January. Entry is ¥500 for adults, ¥250 for high school students and over-65s, and free for junior high age and under. Take the Karasuma subway from Kyoto Station to Kitayama, about 20 minutes: the gate is right outside Exit 3.",
    "1.5–2 hours", ["garden", "nature", "rainy", "indoor", "kids", "quiet"], al=["Kyoto Botanical Gardens", "Kyoto Botanical Garden", "Kyoto Prefectural Botanical Garden", "Kitayama botanical garden", "京都府立植物園"],
    t=20, tt="Karasuma subway line to Kitayama, about 20 min",
    hl=["Conservatory: about 4,700 m² under glass, a 460 m path through tropical plants", "About 24 ha and more than 10,000 kinds of plants", "Gardens 9:00–17:00 (last entry 16:00); conservatory 10:00–16:00 (last entry 15:30)", "Closed 28 Dec – 4 Jan", "Adults ¥500; high school and 65+ ¥250; junior high and under free; Kitayama Exit 3"],
    av=dict(A(closed=[["2026-12-28", "2027-01-04"]], hours="9:00–17:00 (conservatory 10:00–16:00)", price="Adults ¥500", status="verified", checked="2026-12-25", src=HD, note="Size, conservatory, hours, New Year closing, fees and access read on the gardens' own English page (kyotobotanicalgardens.jp) on 25 Dec 2026; fees and New Year closing match the prefecture's usage guide quoted in our cherry blossom guide. The page notes hours can change by season."), src_url="https://www.kyotobotanicalgardens.jp/english"),
    q="京都府立植物園")
add("uzumasa-kyoto-village", "Uzumasa Kyoto Village (Toei's samurai film village)", "experience", "Uzumasa", HD,
    "Walk into an Edo-period film set where a live drama plays out across the streets around you, watch a ninja show, and dress up as a samurai or a lady of old Kyoto.",
    "Toei's film village in Uzumasa, renamed Uzumasa Kyoto Village and reopened in March 2026 for its 50th year, is a working period-drama set laid out as old Japanese streets. The renewal turned it into an immersive park: a '360° real-time drama' is performed across the whole village, so you find yourself in the middle of the story, and the ninja show is now performed without words, so it works whatever your language. You can also have a period costume made up (from ¥5,800), join a tea ceremony (¥2,700) or try on a kimono. It's open 10:00–21:00 and closed on Tuesdays (except some Tuesdays in March, April and November, and holidays). Until the second phase of the renewal opens in spring 2027, an all-day ticket is ¥2,800 for adults (middle school and up) and ¥1,600 for children from 3, and a night ticket from 17:00 is ¥2,000 and ¥1,300; prices may change by date. Some evening events are for over-18s only. It's about 5 minutes on foot from Randen Uzumasa-Koryuji Station, 13 minutes from JR Hanazono and 14 from Uzumasa-Tenjingawa on the subway.",
    "Half a day", ["experience", "culture", "kids", "family", "samurai", "ninja", "photo"], al=["Uzumasa Kyoto Village", "Toei Kyoto Studio Park", "Toei Uzumasa Eigamura", "Eigamura", "Toei film village", "Kyoto Studio Park", "東映太秦映画村"],
    hl=["A live '360° drama' played out across the whole film village", "Ninja show without words; period costume from ¥5,800; tea ceremony ¥2,700", "10:00–21:00; closed Tuesdays (some exceptions and holidays)", "All-day ¥2,800 adults, ¥1,600 children 3+; night (from 17:00) ¥2,000 / ¥1,300; prices may vary by date", "5 min from Randen Uzumasa-Koryuji; 13 min from JR Hanazono"],
    av=dict(A(weekly=[[2, None, None]], hours="10:00–21:00", price="All-day ¥2,800 adults", status="partial", checked="2026-12-25", src=HD, note="Renewal, shows, hours, closing day, fees and access read on the park's renewal press release published by Japan's national tourism organisation (japan.travel, May 2026) on 25 Dec 2026. Winter closures and New Year hours weren't on it: check eigamura.com before you go."), src_url="https://asset.japan.travel/image/upload/v1778833925/pdf/Toei_Uzumasa_Eigamura_20260514.pdf"),
    q="東映太秦映画村")
add("ninnaji", "Ninna-ji (an imperial temple with a palace garden)", "sight", "Omuro", KB,
    "Walk the free grounds of an imperial temple founded in 888 and pay to go inside the Goten, the old palace halls with their gardens, on the road from Kinkaku-ji and Ryoan-ji.",
    "Ninna-ji, founded in 888 in north-west Kyoto, is a World Heritage temple closely tied to Japan's imperial family. Outside the cherry season the grounds are free to walk; the part to pay for is the Goten, the palace buildings and their gardens, ¥800 for adults and free for high school students and younger. In spring the grounds are famous for the Omuro cherries, the latest-blooming in Kyoto, and an entry fee applies then; in winter it's calm. From December to February it's open 9:00–16:30, with ticket booths closing 30 minutes earlier. The Reihokan treasure house only opens in April–May and October–November. Our Kyoto bus guide's tip: JR Bus runs along the 'Kinukake' road linking Kinkaku-ji, Ryoan-ji and Ninna-ji without a change, so the three make one morning.",
    "1–1.5 hours", ["temple", "garden", "history", "quiet", "free"], al=["Ninna-ji", "Ninnaji", "Ninna-ji Temple", "Omuro", "Omuro Goten", "仁和寺"],
    hl=["Imperial temple founded in 888; World Heritage", "Grounds free outside the cherry season", "Goten palace and gardens ¥800 adults; high school and under free", "Dec–Feb 9:00–16:30; tickets until 16:00", "JR Bus on the Kinukake road links Kinkaku-ji, Ryoan-ji and Ninna-ji"],
    av=dict(A(hours="9:00–16:30 (Dec–Feb)", price="Grounds free; Goten ¥800", status="partial", checked="2026-12-25", src=KB, note="History, hours, ticket times and fees read on the temple's own English page (ninnaji.jp) on 25 Dec 2026; the bus link from our Kyoto bus pass guide. That page doesn't list closed days or walking times."), src_url="https://ninnaji.jp/en/"),
    q="仁和寺")

# 25 Dec 2026, 02:20 run (6 Kyoto + 3 Osaka/Tokyo/Hokkaido). Facts from our guides and official pages read 25 Dec (src_url).
add("kenninji", "Kennin-ji (a Zen temple at the bottom of Hanamikoji)", "sight", "Gion", GR,
    "Step off Gion's busiest street into a Zen temple's gardens at the bottom of Hanamikoji, before an evening walk through Gion.",
    "Kennin-ji is the Zen temple at the southern end of Hanamikoji, Gion's best-known lane of old teahouses, so it fits neatly into a walk through the district. Our Gion guide uses it as the first stop of an evening: come in the late afternoon, see the gardens while it's light, then walk out into Gion for the evening. It's open 10:00–17:00 with last entry at 16:30, entry is ¥800, and it has no closing days. Come earlier than 16:30 if you want the gardens in daylight; in winter the light goes soon after.",
    "45 min–1 hour", ["temple", "garden", "history", "quiet", "culture"], al=["Kennin-ji", "Kenninji", "Kenninji Temple", "建仁寺"],
    hl=["Zen temple at the bottom of Hanamikoji in Gion", "10:00–17:00, last entry 16:30", "¥800; no closing days", "Our Gion evening: Kennin-ji at 16:30, then Hanamikoji and Gion Corner", "Then Hanamikoji, Gion Corner and Yasaka Shrine (open 24 hours) on foot"],
    av=A(hours="10:00–17:00 (last entry 16:30)", price="¥800", status="verified", checked="2026-12-14", src=GR, note="Hours, last entry, fee and 'no closing days' from our Gion guide (checked 14 Dec 2026)."),
    q="建仁寺")
KDc2 = "kyoto-in-december-2026"
add("kodaiji", "Kodai-ji (a temple garden in Higashiyama)", "sight", "Higashiyama", KDc2,
    "Walk the garden of a Higashiyama temple and add the small sub-temple Entoku-in on one ticket, then ring in the New Year here if you're in Kyoto on 31 December.",
    "Kodai-ji is a temple in Higashiyama, Kyoto's old eastern district, 7 minutes' walk from the Higashiyama Yasui bus stop. Visitors come for the temple garden; a combined ticket adds Entoku-in, a sub-temple with its own Kara-mon gate, and the temple also runs the Kodai-ji Sho Museum. It's open 9:00–17:00 with last entry at 17:00 and the gates closing at 17:30. Adults pay ¥800 and students ¥400; the Kodai-ji and Entoku-in combined ticket is ¥1,200, and school children with a guardian go free. From Kyoto Station take bus 206 (or 207 from Shijo-Kawaramachi) to Higashiyama Yasui and walk 7 minutes east; a taxi from the station takes about 15 minutes. On New Year's Eve the temple lets the first 108 groups ring its bell, with numbered tickets handed out from 22:00.",
    "1 hour", ["temple", "garden", "history", "photo", "newyear"], al=["Kodai-ji", "Kodaiji", "Kodaiji Temple", "Entoku-in", "Entokuin", "高台寺"],
    hl=["Temple garden in Higashiyama; Entoku-in sub-temple on a combined ticket", "9:00–17:00, last entry 17:00; gates close 17:30", "Adults ¥800, students ¥400; with Entoku-in ¥1,200", "Bus 206 from Kyoto Station to Higashiyama Yasui, then 7 min east", "New Year's Eve: the first 108 groups ring the bell (tickets from 22:00)"],
    av=dict(A(hours="9:00–17:00 (gates close 17:30)", price="Adults ¥800", status="partial", checked="2026-12-25", src=KDc2, note="Hours, fees, combined ticket and access read on the temple's own English visiting page (kodaiji.com) on 25 Dec 2026; the New Year's Eve bell from our Kyoto in December guide. That page lists no closing days."), src_url="https://kodaiji.com/e_fee.html"),
    q="高台寺")
add("chion-in", "Chion-in (the head temple of Pure Land Buddhism and its giant bell)", "sight", "Higashiyama", KDc2,
    "Visit the head temple of Pure Land Buddhism, walk its two gardens, and see the great bell that 17 monks ring on New Year's Eve.",
    "Chion-in, in Higashiyama within walking distance of Gion, is the head temple of the Jodo (Pure Land) school, where its founder Honen taught that chanting the name of Amida Buddha leads to salvation. Its Sanmon gate, Miedo hall and bell tower are national treasures or important cultural properties, and two gardens are open to visitors: the Hojo garden and Yuzen-en. The temple grounds open 6:20–16:00, with reception from 9:00. Its great bell, about 70 tonnes and one of Japan's three great bells, is struck by 17 monks with a 4 m log on New Year's Eve; watching that is by advance application only, and there's a free trial ringing a few days before. Outside New Year's Eve, come in the morning: the grounds open at 6:20.",
    "1 hour", ["temple", "garden", "history", "culture", "newyear", "photo"], al=["Chion-in", "Chionin", "Chion-in Temple", "Chion'in", "知恩院"],
    hl=["Head temple of the Jodo (Pure Land) school, where Honen taught", "Sanmon gate, Miedo hall and bell tower: national treasures / important cultural properties", "Open 6:20–16:00; reception from 9:00", "Hojo garden and Yuzen-en garden open to visitors", "The great bell (~70 t) is rung by 17 monks on New Year's Eve; watching by advance application"],
    av=dict(A(hours="6:20–16:00 (reception from 9:00)", status="partial", checked="2026-12-25", src=KDc2, note="School, founder, listed buildings, gardens and hours read on the temple's own English page (chion-in.or.jp/en) on 25 Dec 2026; the bell, the 17 monks and the New Year's Eve application from our Kyoto in December guide. Garden fees, garden closing days and access weren't on the page."), src_url="https://www.chion-in.or.jp/en"),
    q="知恩院")
add("eikando", "Eikan-do (Zenrin-ji, quiet after the autumn crowds)", "sight", "Higashiyama", KDc2,
    "Walk through the halls and garden of a temple famous for autumn leaves, calm in winter once those crowds have gone, by bus 5 to Nanzen-ji Eikando-michi.",
    "Eikan-do, properly Zenrin-ji, is a temple in Kyoto's eastern Higashiyama area near Nanzen-ji, and it's best known for its autumn season, when it holds a special exhibition and night visits. In winter it's quiet: the inside of the temple buildings and the garden are open daily, with reception 9:00–16:00 and the gates closing at 17:00. Adults pay ¥1,000, university students ¥800, high school and junior high students ¥600 and primary school children ¥200; parts of the temple can close for ceremonies. From Kyoto Station or Keihan Sanjo take city bus 5 to Nanzen-ji Eikando-michi and walk 3 minutes, or take the subway to Keage and walk about 15 minutes. On New Year's Eve people queue to ring its bell from 23:00.",
    "1 hour", ["temple", "garden", "history", "quiet", "walk"], al=["Eikan-do", "Eikando", "Eikandō", "Zenrin-ji", "Zenrinji", "永観堂", "禅林寺"],
    hl=["Temple buildings and garden open daily (closed during the autumn exhibition)", "Reception 9:00–16:00; gates close 17:00", "Adults ¥1,000, university ¥800, high/junior high ¥600, primary ¥200", "Bus 5 to Nanzen-ji Eikando-michi, then 3 min; or Keage Station, 15 min on foot", "New Year's Eve: people queue to ring the bell from 23:00"],
    av=dict(A(hours="Reception 9:00–16:00 (gates close 17:00)", price="Adults ¥1,000", status="verified", checked="2026-12-25", src=KDc2, note="Hours, fees and the open-daily rule read on the temple's own English visiting page (eikando.or.jp) and its access page on 25 Dec 2026; the New Year's Eve bell from our Kyoto in December guide. Parts of the temple can close for ceremonies."), src_url="https://eikando.or.jp/English/haikan_e.html"),
    q="永観堂")
add("kamigamo-shrine", "Kamigamo Shrine (a shrine older than Kyoto itself)", "sight", "Kamigamo", HD,
    "Walk the grounds of a shrine said to be older than Kyoto itself, then the old priests' houses beside it, one bus ride from Kitayama.",
    "Kamigamo-jinja is said to date from the end of the 7th century, before Kyoto became the capital, and its grounds, about 660,000 m² including the mountain behind, lie in Kyoto's quiet north, about 3.5 km up the Kamo river from its sister shrine Shimogamo. Together the two Kamo shrines hold the Aoi Matsuri every May, one of Kyoto's three great festivals. Next to the shrine is a lane of traditional houses where Shinto priests once lived, protected as an important traditional district. The outer grounds are open all day; the main shrine area is open 6:00–17:00, with the Romon gate closing at 16:45, and special admission to the inner area runs 10:00–16:00. A handicrafts market fills the grounds on the fourth Sunday of each month. Take the Karasuma subway to Kitayama and city bus 4 to Kamigamo Jinja-mae.",
    "1 hour", ["temple", "shrine", "history", "nature", "quiet", "walk", "free"], al=["Kamigamo Shrine", "Kamigamo-jinja", "Kamigamo Jinja", "Kamowakeikazuchi Shrine", "上賀茂神社", "賀茂別雷神社"],
    hl=["Said to date from the end of the 7th century; grounds about 660,000 m²", "Outer grounds open all day; main shrine area 6:00–17:00 (Romon gate closes 16:45)", "Special admission to the inner area 10:00–16:00", "Handicrafts market on the fourth Sunday of each month", "Karasuma subway to Kitayama, then city bus 4 to Kamigamo Jinja-mae"],
    av=dict(A(hours="Main shrine area 6:00–17:00", status="partial", checked="2026-12-25", src=HD, note="History, size, Aoi Matsuri, priests' houses, monthly market and bus read on the Japan National Tourism Organization page (japan.travel) on 25 Dec 2026; hours from Kyoto City's official guide to shrines and temples open in the morning (kyoto.travel, 'as of May 2025'). The fee for the special admission and the walk from the bus stop weren't on either page."), src_url="https://www.japan.travel/en/spot/1153/"),
    q="上賀茂神社")
add("nishijin-textile-center", "Nishijin Textile Center (Kyoto's silk-weaving district, free)", "experience", "Nishijin", HD,
    "Watch craftspeople at work, try a small loom yourself or rent a kimono in Kyoto's old silk-weaving district, in a free museum that's ideal on a cold or rainy day.",
    "Nishijin has woven silk since textiles were made for the imperial court, and the Nishijin Textile Center tells that story under one roof. Craftspeople demonstrate the work, from raising silkworms to spinning silk, archives on the third floor change every three months, and you can join a small-loom weaving class to make a little decorative piece to take home. You can also rent a kimono there, including maiko and court-lady styles, for photos or to walk the streets, and the shop sells Nishijin accessories, ties and bags. Admission is free and there's no need to book. From Imadegawa Station on the Karasuma subway it's about 10 minutes' walk west along Imadegawa-dori; city bus 9 from Kyoto Station stops at Horikawa Imadegawa, about 30 minutes.",
    "1 hour", ["culture", "experience", "indoor", "rainy", "free", "kids", "shopping"], al=["Nishijin Textile Center", "Nishijin-Ori Kaikan", "Nishijin Ori Kaikan", "Nishijin", "西陣織会館"],
    t=30, tt="City bus 9 from Kyoto Station to Horikawa Imadegawa, about 30 min",
    hl=["Free admission, no booking needed", "Silk demonstrations; archives on 3F change every three months", "Small-loom weaving class; kimono rental incl. maiko and court-lady styles", "Imadegawa Station (Karasuma Line), about 10 min on foot west", "City bus 9 from Kyoto Station to Horikawa Imadegawa, about 30 min"],
    av=dict(A(price="Free", status="partial", checked="2026-12-25", src=HD, note="Demonstrations, archives, weaving class, kimono rental, free admission and access read on the Japan National Tourism Organization page (japan.travel) on 25 Dec 2026. Opening hours, closing days and the prices of the class and the rental weren't on it: check before you go."), src_url="https://www.japan.travel/en/spot/1164/"),
    q="西陣織会館")

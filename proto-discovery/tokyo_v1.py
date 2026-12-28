# Discover Tokyo v1 (17 Dec 2026). Every fact is copied from the guide named in g (its keyfacts or body, checked date in that guide).
# Restaurants come from the guides' structured picks (region_build.py); this file holds sights, events, experiences, day trips and stations.
from avail_def import A, E
TK = []
def add(id, n, ty, area, g, why, intro, v, tags, al=(), car=False, t=None, tt=None, season="All year", hl=(), av=None, q=None, img=None):
    TK.append(dict(id=id, n=n, ty=ty, area=area, g=g, why=why, intro=intro, v=v, tags=list(tags), al=list(al), car=car, t=t, tt=tt, season=season, hl=list(hl), av=av or A(src=g), q=q, img=img))

SJ = "sensoji-morning-or-evening"
add("sensoji", "Senso-ji", "sight", "Asakusa", SJ,
    "Tokyo's oldest temple: grounds open 24 hours and free, gates and pagoda lit until about 23:00.",
    "Go early for the temple without the Nakamise crowds, or after dark when Kaminarimon, Hozomon, the five-storied pagoda and the main hall are lit. Midday is the busiest time on Nakamise, the 250 m shopping street of about 90 stalls.",
    "1 hour", ["temple", "free", "night", "photo", "history"], al=["Sensoji", "Senso-ji Temple", "Asakusa Kannon", "Kaminarimon", "Nakamise"],
    hl=["Grounds open 24 hours, free", "Main hall 6:30–17:00 (Oct–Mar), 6:00–17:00 (Apr–Sep)", "Lit from sunset to about 23:00", "Breakfast nearby: MISOJYU's ¥850 miso soup set, 8:00–10:00"],
    av=A(hours="Grounds 24 h · main hall 6:30–17:00 (Oct–Mar)", price="Free", status="verified", checked="2026-11-23", src=SJ), q="浅草寺")
SC = "shibuya-crossing-view"
add("shibuya-crossing", "Shibuya Crossing", "sight", "Shibuya", SC,
    "Free to watch from Hachiko Square; the lights change about every 2 minutes.",
    "The scramble crossing outside Shibuya Station. Watching from Hachiko Square is free; for the view from above, the MAG8 rooftop on MAGNET by SHIBUYA109 looks straight down on it.",
    "30 min", ["free", "night", "photo", "views"], al=["Shibuya Crossing", "Scramble Crossing", "Hachiko", "Hachiko Square", "MAG8"],
    hl=["Free from Hachiko Square (JR Hachiko Exit, subway A8)", "MAG8 rooftop: ¥1,800 with one drink, 10:00–22:00, no cash", "Starbucks in QFRONT: no reservations, no window seat promised"],
    av=A(price="Free", status="verified", checked="2026-11-23", src=SC), q="渋谷スクランブル交差点")
SS = "shibuya-sky-tickets-sunset"
add("shibuya-sky", "Shibuya Sky", "views", "Shibuya", SS,
    "An open rooftop 229 m up; sunset slots sell out first, two weeks ahead.",
    "The rooftop deck on Shibuya Scramble Square. Web tickets go on sale two weeks ahead at midnight Japan time, in 20-minute slots; when the web sells out, so does the counter. In December the sun sets around 16:30.",
    "1 hour", ["views", "night", "romantic", "photo"], al=["Shibuya Sky", "Shibuya Scramble Square"],
    hl=["Web ¥2,700 before 15:00, ¥3,400 from 15:00 (counter ¥300 more)", "10:00–22:30, last entry 21:20", "Closed 1 January; shorter hours 31 Dec and 2–3 Jan", "Roof can close for wind or rain"],
    av=A(closed=[["2027-01-01", "2027-01-01"]], hours="10:00–22:30 (last entry 21:20)", price="From ¥2,700 (web)", reserve="recommended", rnote="Sunset slots sell out: book when they open two weeks ahead.", status="verified", checked="2026-12-14", src=SS), q="渋谷スクランブルスクエア")
MJ = "meiji-jingu-harajuku-hours-how-long"
add("meiji-jingu", "Meiji Jingu", "sight", "Harajuku", MJ,
    "A forest shrine a minute from Harajuku; free every day, gates open sunrise to sunset.",
    "Tokyo's great forest shrine, about an hour for the shrine itself and two with the Inner Garden and the museum. It's Tokyo's busiest New Year shrine and stays open all night on 31 December.",
    "1–2 hours", ["temple", "free", "nature", "walk"], al=["Meiji Jingu", "Meiji Shrine", "Meiji Jingu Museum"],
    hl=["Free", "Gates: Dec 6:40–16:00, Jan 6:40–16:20, Feb 6:20–16:50", "Inner Garden ¥500; museum ¥1,000, closed Thursdays", "JR Harajuku 1 min, then 10 min to the main shrine"],
    av=A(hours="Sunrise to sunset (Dec 6:40–16:00)", price="Free", status="verified", checked="2026-12-14", src=MJ), q="明治神宮")
TL = "teamlab-planets-or-borderless"
add("teamlab-planets", "teamLab Planets", "experience", "Toyosu", TL,
    "Digital art you walk through barefoot, in water up to your knees; timed tickets online only, until the end of 2027.",
    "Our pick of the two teamLabs: you walk barefoot through water that can reach your knees. Tickets are timed and sold online only, and adult prices change by date.",
    "2 hours", ["art", "rainy", "indoor", "kids", "photo"], al=["teamLab Planets", "teamlab", "Planets"],
    hl=["Adults ¥3,800, 13–17 ¥2,800, 4–12 ¥1,500 (dynamic)", "8:00–22:00, last entry 21:00", "Closed 14 Jan and 4 Feb 2027", "Shin-Toyosu Exit 1A, 3 min"],
    av=A("experience", closed=[["2027-01-14", "2027-01-14"], ["2027-02-04", "2027-02-04"]], hours="8:00–22:00 (last entry 21:00)", price="Adults ¥3,800", reserve="required", rnote="Timed tickets online only; no door sales.", status="verified", checked="2026-12-12", src=TL), q="チームラボプラネッツ", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/f/ff/Photos_at_teamlab_planets_tokyo.jpg/1280px-Photos_at_teamlab_planets_tokyo.jpg", "Photo: Sasa0403, CC BY-SA 4.0, via Wikimedia Commons"))  # 23 Dec: Ling — card showed the grey building from the road
add("teamlab-borderless", "teamLab Borderless", "experience", "Azabudai", TL,
    "teamLab's borderless digital art museum at Azabudai Hills, 2 minutes from Kamiyacho.",
    "Rooms of digital art with no map, and you keep your shoes on, at Azabudai Hills. No re-entry; adult prices change by date.",
    "2 hours", ["art", "rainy", "indoor", "kids", "photo"], al=["teamLab Borderless", "Borderless", "Azabudai Hills"],
    hl=["Adults ¥3,400, 13–17 ¥2,800, 4–12 ¥1,500", "8:30–21:00, last entry 20:00 (to 22:00 on 26–30 Dec)", "Closed 13, 19 Jan, 2, 17, 18 Feb 2027", "Kamiyacho Exit 5, 2 min"],
    av=A("experience", closed=[["2027-01-13", "2027-01-13"], ["2027-01-19", "2027-01-19"], ["2027-02-02", "2027-02-02"], ["2027-02-17", "2027-02-18"]], hours="8:30–21:00 (last entry 20:00)", price="Adults ¥3,400", reserve="recommended", status="verified", checked="2026-12-12", src=TL), q="麻布台ヒルズ")
ST = "tokyo-skytree-or-tokyo-tower"
add("skytree", "Tokyo Skytree", "views", "Oshiage", ST,
    "Decks at 350 m and 450 m; ¥500 cheaper online than at the counter.",
    "Decks at 350 m and 450 m. Book online: counter tickets on the day cost ¥500 more, and counter sales can stop when it's busy.",
    "1.5 hours", ["views", "night", "rainy", "kids"], al=["Skytree", "Tokyo Skytree", "Tembo Deck"],
    hl=["Tembo Deck (350 m) from ¥1,800 online", "Deck + Galleria (450 m) from ¥3,000", "9:00–22:00, last entry 21:00", "Morning and night tickets +¥100 from 1 Feb 2027"],
    av=A(hours="9:00–22:00 (last entry 21:00)", price="From ¥1,800 online", status="verified", checked="2026-12-13", src=ST), q="東京スカイツリー")
add("tokyo-tower", "Tokyo Tower", "views", "Shiba", ST,
    "Main Deck at 150 m, open to 23:00; on weekends you can climb 600 open-air steps.",
    "Tokyo's red-and-white tower, with decks at 150 m and 250 m. On weekends and holidays you can walk up about 600 open-air steps to the Main Deck with a normal ticket. In December there's a free Christmas market at its foot.",
    "1 hour", ["views", "night", "romantic"], al=["Tokyo Tower", "Main Deck", "Top Deck"],
    hl=["Main Deck ¥1,500, 9:00–23:00 (last entry 22:30)", "Top Deck Tour ¥3,300 online", "Stairs: weekends and holidays 9:00–16:00; daily 26 Dec–3 Jan"],
    av=A(hours="9:00–23:00 (last entry 22:30)", price="¥1,500", status="verified", checked="2026-12-13", src=ST), q="東京タワー")
CS = "tokyo-station-character-street"
add("character-street", "Tokyo Character Street", "family", "Tokyo Station", CS,
    "Character shops in Tokyo Station Ichibangai B1, just outside the Yaesu gates.",
    "Rows of character shops under Tokyo Station. Pokémon, Sanrio and DRAGON BALL have moved up to 1F; the Gashapon shop is cash only.",
    "1 hour", ["kids", "shopping", "rainy", "indoor"], al=["Character Street", "Tokyo Character Street", "Pokemon Store Tokyo Station"],
    hl=["Ichibangai B1, Yaesu Underground Central gate", "10:00–20:30 every day", "Pokémon, Sanrio and DRAGON BALL on 1F"],
    av=A(hours="10:00–20:30", status="verified", checked="2026-12-06", src=CS), q="東京駅一番街")
YG = "yanaka-ginza-which-direction"
add("yanaka-ginza", "Yanaka Ginza", "sight", "Yanaka", YG,
    "An old-Tokyo shopping street of about 60 shops; walk it from Nippori down the Yuyake Dandan steps.",
    "Start at JR Nippori so you go down the Yuyake Dandan steps instead of climbing them, walk the 170 m street of about 60 shops, and finish at Sendagi, which has a lift to the platform.",
    "1 hour", ["local", "food", "walk", "free", "retro"], al=["Yanaka", "Yanaka Ginza", "Yuyake Dandan", "Nippori", "Sendagi"],
    hl=["About 170 m, about 60 shops", "5 min from Nippori or Sendagi", "Step-free: start and end at Sendagi"],
    av=A(price="Free to walk", status="partial", checked="2026-11-23", src=YG, note="Each shop keeps its own hours."), q="谷中銀座")
MN = "monzen-nakacho-market-day"
add("fukagawa-fudoson", "Fukagawa Fudoson and Tomioka Hachimangu", "sight", "Monzen-Nakacho", MN,
    "A fire ritual five times a day, and an antique market of about 140 stalls on set Sundays.",
    "Two neighbouring temple-shrines in Monzen-Nakacho. Fukagawa Fudoson holds its goma fire ritual every day; Tomioka Hachimangu hosts an antique market of about 140 stalls on set Sundays. Tuesday to Friday is quietest.",
    "1–2 hours", ["temple", "local", "free", "market"], al=["Monzen-Nakacho", "Fukagawa Fudoson", "Tomioka Hachimangu", "antique market"],
    hl=["Goma fire ritual daily 9:00, 11:00, 13:00, 15:00, 17:00", "Gates 8:00–18:00; Tozai Line Exit 1, 2 min", "Antique market 6:00–17:00, free: 10, 24, 31 Jan 2027", "Fukagawa Juku lunch from 11:00, closed Mondays"],
    av=A(hours="8:00–18:00", price="Free", status="verified", checked="2026-11-23", src=MN,
         events=[E("Antique market", "2026-12-27", "2026-12-27", "6:00–17:00, about 140 stalls"), E("Antique market", "2027-01-10", "2027-01-10", "6:00–17:00"), E("Antique market", "2027-01-24", "2027-01-24", "6:00–17:00"), E("Antique market", "2027-01-31", "2027-01-31", "6:00–17:00")]), q="深川不動堂")
KS = "kiyosumi-shirakawa-what-to-pay-for"
add("kiyosumi-garden", "Kiyosumi Gardens", "nature", "Kiyosumi", KS,
    "A pond garden for ¥150, 3 minutes from Kiyosumi-shirakawa; a full loop takes about 40 minutes.",
    "A classic stroll garden around a big pond with stepping stones. Half of the loop is a flat wheelchair route; free guide walks run at weekends at 11:00 and 14:00.",
    "45 min", ["nature", "walk", "budget", "photo"], al=["Kiyosumi Gardens", "Kiyosumi Teien", "Kiyosumi-shirakawa"],
    hl=["¥150 (65+ ¥70)", "9:00–17:00, last entry 16:30", "Closed 29 Dec–1 Jan", "Exit A3, 3 min"],
    av=A(closed=[["2026-12-29", "2027-01-01"]], hours="9:00–17:00 (last entry 16:30)", price="¥150", status="verified", checked="2026-11-23", src=KS), q="清澄庭園")
SG = "shinjuku-two-hours-before-dinner"
add("shinjuku-gyoen", "Shinjuku Gyoen", "nature", "Shinjuku", SG,
    "Shinjuku's big garden; in winter it only works if you start by about 14:00. Closed Mondays.",
    "A huge landscaped garden a short walk from Shinjuku. In winter it closes at 16:30, so it only fits a two-hour gap if you arrive by about 14:00. In cherry blossom season it's one of Tokyo's best spots, with timed booking on peak weekends.",
    "1.5 hours", ["nature", "walk", "sakura", "photo"], al=["Shinjuku Gyoen", "Shinjuku Gyoen National Garden"],
    hl=["Oct–Mar: 9:00–16:30, last entry 16:00", "Adults ¥500", "Closed Mondays, and 29 Dec–3 Jan", "Sakura season: open daily 25 Mar–24 Apr (2026)"],
    av=A(closed=[["2026-12-29", "2027-01-03"]], weekly=[[1, None, None]], hours="9:00–16:30 (last entry 16:00)", price="¥500", status="verified", checked="2026-11-23", src=SG), q="新宿御苑")
add("tocho", "Tokyo Metropolitan Government observatory", "views", "Shinjuku", SG,
    "A free view from 202 m, open to 22:00, about 10 minutes from the JR West Gate.",
    "The free alternative to the paid towers: the South Observatory of the Metropolitan Government Building, 202 m up. Expect a 20–30 minute lift queue.",
    "45 min", ["views", "free", "night"], al=["Tocho", "Metropolitan Government Building", "Tokyo City Hall observatory"],
    hl=["Free", "South Observatory 9:30–22:00 (last entry 21:30)", "About 10 min on foot from the JR West Gate", "20–30 min lift queue"],
    av=A(hours="9:30–22:00 (last entry 21:30)", price="Free", status="verified", checked="2026-11-23", src=SG), q="東京都庁")
MK = "tokyo-markets-tsukiji-ameyoko-togoshi-sunamachi"
add("tsukiji", "Tsukiji Outer Market", "food", "Tsukiji", MK,
    "About 460 food shops; best 9:00–13:00. Closed Sundays, holidays and most Wednesdays.",
    "The market streets that stayed when the wholesale market moved to Toyosu. Start with fresh tamagoyaki at Tsukiji Yamachou on Namiyoke-dori. Mornings are best.",
    "1–2 hours", ["food", "market", "breakfast", "local"], al=["Tsukiji", "Tsukiji Outer Market", "Tsukiji Jogai"],
    hl=["About 460 shops", "Best 9:00–13:00", "Closed Sundays, holidays, most Wednesdays", "Year-end: open 27–30 Dec; closed 31 Dec–4 Jan"],
    av=A(closed=[["2026-12-31", "2027-01-04"]], weekly=[[0, None, None]], hours="Best 9:00–13:00", status="verified", checked="2026-12-11", src=MK, note="Most Wednesdays closed too (official calendar); 27 Dec is a special Sunday opening."), q="築地場外市場")
add("ameyoko", "Ameyoko", "food", "Ueno", MK,
    "About 500 shops on a 500 m street between Ueno and Okachimachi; open daily, mostly cash.",
    "A loud, cheap market street under and beside the train tracks, with seafood, snacks and standing bars that start early.",
    "1 hour", ["food", "market", "local", "shopping"], al=["Ameyoko", "Ameya-Yokocho"],
    hl=["About 500 shops, 500 m", "Between Ueno and Okachimachi stations", "Open daily; most shops cash only"],
    av=A(status="partial", checked="2026-12-11", src=MK, note="Each shop keeps its own hours."), q="アメ横")
add("togoshi-ginza", "Togoshi Ginza", "food", "Togoshi", MK,
    "One of Tokyo's longest shopping streets: about 1.3 km and 400+ businesses.",
    "A long neighbourhood shopping street by Togoshi-ginza Station, where locals actually shop and snack.",
    "1–2 hours", ["food", "local", "shopping", "walk"], al=["Togoshi Ginza", "Togoshi"],
    hl=["About 1.3 km, 400+ businesses", "Togoshi-ginza Station, Tokyu Ikegami Line"],
    av=A(status="unverified", src=MK), q="戸越銀座商店街")
TM = "tsukishima-monjayaki-how-to-cook"
add("monja-street", "Tsukishima Monja Street", "food", "Tsukishima", TM,
    "More than 80 monjayaki restaurants on one street; cook it yourself or let the staff do it.",
    "Tokyo's own hot-plate dish, runnier than okonomiyaki, eaten straight off the griddle with a tiny spatula. Monja Kondo (1950) is the old name; at Moheji the staff cook it at your table.",
    "1.5 hours", ["food", "local", "experience", "night"], al=["Tsukishima", "Monja Street", "monjayaki", "Kondo", "Moheji"],
    hl=["More than 80 restaurants", "Monja Kondo Honten: Exit 8, 4 min; weekdays 17:00–22:00, weekends 11:30–22:00", "Moheji Honten: staff cook it for you, open daily"],
    av=A(status="partial", checked="2026-12-08", src=TM, note="Each restaurant keeps its own hours."), q="月島もんじゃストリート")
KD = "tokyo-with-kids-winter-indoor-days"
add("ueno-zoo", "Ueno Zoo", "family", "Ueno", KD,
    "Japan's first zoo (1882); ¥600 adults, children free up to elementary school. Closed Mondays.",
    "Japan's oldest zoo, in Ueno Park next to the museums, so it pairs with the Science Museum on a cold day.",
    "2 hours", ["kids", "animals", "budget"], al=["Ueno Zoo", "Onshi Ueno Zoo"],
    hl=["¥600 adults, ¥200 junior high, free up to 6th grade", "9:30–17:00, entry until 16:00", "Closed Mondays"],
    av=A(weekly=[[1, None, None]], hours="9:30–17:00 (entry until 16:00)", price="¥600", status="verified", checked="2026-12-11", src=KD), q="上野動物園")
add("kahaku", "National Museum of Nature and Science", "family", "Ueno", KD,
    "Dinosaurs and Japan's natural history in Ueno; ¥630, free for high-schoolers and under.",
    "The big science museum in Ueno Park: an indoor day for children, free for anyone of high-school age or younger.",
    "2–3 hours", ["kids", "rainy", "indoor", "museum"], al=["Science Museum", "Kahaku", "National Museum of Nature and Science"],
    hl=["¥630 adults, free for high school and under", "9:00–17:00, last entry 16:30", "Closed Mondays and 28 Dec–1 Jan"],
    av=A(closed=[["2026-12-28", "2027-01-01"]], weekly=[[1, None, None]], hours="9:00–17:00 (last entry 16:30)", price="¥630", status="verified", checked="2026-12-11", src=KD), q="国立科学博物館")
add("sumida-aquarium", "Sumida Aquarium", "family", "Oshiage", KD,
    "The aquarium in Tokyo Skytree Town; ¥2,700 adults, open to 20:00.",
    "An indoor aquarium in Tokyo Skytree Town, easy to pair with the deck on a rainy day.",
    "1.5 hours", ["kids", "animals", "rainy", "indoor"], al=["Sumida Aquarium"],
    hl=["¥2,700 adults, ¥1,400 school age, ¥900 age 3+", "10:00–20:00, entry to 19:00"],
    av=A(hours="10:00–20:00 (entry to 19:00)", price="¥2,700", status="verified", checked="2026-12-11", src=KD), q="すみだ水族館")
add("toy-museum", "Tokyo Toy Museum", "family", "Yotsuya", KD,
    "A hands-on toy museum in Yotsuya; closed Thursdays.",
    "A hands-on toy museum, good for small children on a cold day. Advance tickets are cheaper.",
    "2 hours", ["kids", "rainy", "indoor"], al=["Tokyo Toy Museum", "Toy Museum"],
    hl=["Same day ¥1,500 adults, ¥1,100 children (¥1,200 / ¥900 in advance)", "10:00–16:00", "Closed Thursdays"],
    av=A(weekly=[[4, None, None]], hours="10:00–16:00", price="¥1,500 adults", status="verified", checked="2026-12-11", src=KD), q="東京おもちゃ美術館")
IL = "tokyo-winter-illuminations-2026"
add("marunouchi-lights", "Marunouchi Illumination", "event", "Marunouchi", IL,
    "About 1.2 km of lit trees on Naka-dori, a minute from Tokyo Station; the longest-running and free.",
    "The 25th year of champagne-gold lights along Marunouchi Naka-dori, the office street by Tokyo Station. Free, and it runs into February.",
    "45 min", ["illumination", "night", "free", "winter", "romantic"], al=["Marunouchi", "Naka-dori", "Marunouchi Illumination"], season="12 Nov 2026 – 14 Feb 2027",
    hl=["12 Nov 2026 – 14 Feb 2027", "16:00–24:00 in December, 16:00–23:00 from January", "Free", "1 min from Tokyo Station Marunouchi South Exit"],
    av=A("event", open=[["2026-11-12", "2027-02-14"]], outside="closed", hours="16:00–24:00 (Dec) · 16:00–23:00 (Jan–Feb)", price="Free", status="verified", checked="2026-12-06", src=IL), q="丸の内仲通り")
add("midtown-lights", "Tokyo Midtown Christmas lights", "event", "Roppongi", IL,
    "A 'Path of Light' of about 340,000 lights in Roppongi, to 25 December, free.",
    "Tokyo Midtown's Christmas lights in Roppongi, with an outdoor ice rink that runs into February.",
    "45 min", ["illumination", "night", "free", "winter", "xmas"], al=["Tokyo Midtown", "Midtown Christmas", "Roppongi"], season="26 Nov – 25 Dec 2026",
    hl=["26 Nov – 25 Dec 2026, 17:00–23:00", "Free", "Ice rink until 23 Feb (¥2,300 adults 12 Dec–3 Jan)"],
    av=A("event", open=[["2026-11-26", "2026-12-25"]], outside="closed", hours="17:00–23:00", price="Free", status="verified", checked="2026-12-06", src=IL), q="東京ミッドタウン")
add("ao-no-dokutsu", "Ao no Dokutsu SHIBUYA", "event", "Shibuya", IL,
    "About 500,000 blue LEDs from Koen-dori to Yoyogi Park, 11–27 December, free.",
    "The 'blue cave': zelkova trees lit blue from Shibuya's Koen-dori up to Yoyogi Park.",
    "45 min", ["illumination", "night", "free", "winter", "romantic"], al=["Ao no Dokutsu", "Blue Cave", "Yoyogi Park lights"], season="11–27 Dec 2026",
    hl=["11–27 December 2026", "17:00–22:00", "Free"],
    av=A("event", open=[["2026-12-11", "2026-12-27"]], outside="closed", hours="17:00–22:00", price="Free", status="verified", checked="2026-12-06", src=IL), q="代々木公園")
add("dome-city-lights", "Tokyo Dome City winter lights", "event", "Suidobashi", IL,
    "TOKYO SNOW DOME CITY: lit paths and plazas around Tokyo Dome to 28 February, free.",
    "Lights across the paths and plazas around Tokyo Dome and its small amusement park, running into February.",
    "45 min", ["illumination", "night", "free", "winter", "kids"], al=["Tokyo Dome City", "Snow Dome City"], season="19 Nov 2026 – 28 Feb 2027",
    hl=["19 Nov 2026 – 28 Feb 2027", "17:00–24:00", "Free"],
    av=A("event", open=[["2026-11-19", "2027-02-28"]], outside="closed", hours="17:00–24:00", price="Free", status="verified", checked="2026-12-06", src=IL), q="東京ドームシティ")
add("jewellumination", "Yomiuriland Jewellumination", "event", "Yomiuriland", IL,
    "The big paid one: about 6.5 million bulbs across an amusement park, to 4 April.",
    "About 6.5 million bulbs across Yomiuriland, an amusement park in the hills west of central Tokyo. It has irregular closing days, so check its calendar.",
    "3 hours", ["illumination", "night", "kids", "winter"], al=["Jewellumination", "Yomiuriland"], season="29 Oct 2026 – 4 Apr 2027",
    hl=["29 Oct 2026 – 4 Apr 2027", "From about 16:00 to 20:30 (varies)", "Irregular closing days"],
    av=A("event", open=[["2026-10-29", "2027-04-04"]], outside="closed", hours="About 16:00–20:30", status="partial", checked="2026-12-06", src=IL, note="Irregular closing days; prices not in our guide."), q="よみうりランド")
XM = "tokyo-christmas-markets-2026"
add("shiba-xmas", "Tokyo Christmas Market (Shiba Park)", "event", "Shiba", XM,
    "Tokyo's biggest Christmas market, with a wooden pyramid and Tokyo Tower behind; paid entry.",
    "German-style huts with Glühwein, sausages and stollen in Shiba Park. Each advance adult ticket includes the yearly mug. Weekday afternoons are quietest; 24–25 December are busiest.",
    "2 hours", ["xmas", "food", "night", "winter"], al=["Tokyo Christmas Market", "Shiba Park Christmas market"], season="4–25 Dec 2026",
    hl=["4–25 December 2026, 11:00–22:00 (last entry 21:00)", "¥1,000 weekdays, ¥1,500 weekends, ¥2,000 on 24–25 Dec", "Mug comes with advance adult tickets", "Tickets can't be changed"],
    av=A("event", open=[["2026-12-04", "2026-12-25"]], outside="closed", hours="11:00–22:00 (last entry 21:00)", price="¥1,000 weekdays · ¥1,500 weekends", status="verified", checked="2026-11-26", src=XM), q="芝公園")
add("roppongi-xmas", "Roppongi Hills Christmas Market", "event", "Roppongi", XM,
    "Free to walk in, by Roppongi Hills, 21 November to 25 December.",
    "A free Christmas market at Roppongi Hills, with Glühwein, sausages and fresh pretzels; pair it with the Keyakizaka lights.",
    "1 hour", ["xmas", "food", "night", "free", "winter"], al=["Roppongi Hills", "Roppongi Christmas market", "Keyakizaka"], season="21 Nov – 25 Dec 2026",
    hl=["21 Nov – 25 Dec 2026", "Free entry", "Keyakizaka lights 17:00–22:00"],
    av=A("event", open=[["2026-11-21", "2026-12-25"]], outside="closed", price="Free", status="verified", checked="2026-11-26", src=XM), q="六本木ヒルズ")
J = "tokyo-in-january-2027"
add("sumo-ryogoku", "Grand Sumo at Ryogoku Kokugikan", "event", "Ryogoku", J,
    "Tokyo's January sumo tournament in the national sumo hall: junior wrestlers from the morning, the top division in the late afternoon.",
    "Tokyo's January sumo tournament, 15 days of bouts in the national sumo hall. Tickets: regular seats are sold out, only the official face-value resale is left. Chanko, the wrestlers' hot pot, is a minute from JR Ryogoku at Kirishima.",
    "Half day", ["culture", "sport", "rainy", "indoor"], al=["Sumo", "Ryogoku", "Kokugikan", "Grand Sumo"], season="10–24 Jan 2027",
    hl=["10–24 January 2027", "Regular tickets sold out; official resale open", "JR Ryogoku, 12 min from Tokyo Station"],
    av=A("event", open=[["2027-01-10", "2027-01-24"]], outside="closed", reserve="required", rnote="Official face-value resale only.", status="verified", checked="2026-12-16", src=J), q="両国国技館")
F2 = "tokyo-in-february-2027"
add("hanegi-plum", "Hanegi Park plum festival", "event", "Setagaya", F2,
    "About 650 plum trees, free, 6–28 February 2027; 13 minutes from Shinjuku.",
    "Tokyo's plum blossom comes before the cherries. Hanegi Park's festival is free, and the park is on a hill.",
    "1 hour", ["nature", "free", "plan-feb", "photo"], al=["Hanegi Park", "plum blossom", "ume"], season="6–28 Feb 2027",
    hl=["6–28 February 2027, free", "About 650 trees", "Odakyu to Umegaoka, 13 min and ¥200 from Shinjuku"],
    av=A("event", open=[["2027-02-06", "2027-02-28"]], outside="unknown", price="Free", status="verified", checked="2026-12-17", src=F2), q="羽根木公園")
CB = "tokyo-cherry-blossom-spots-by-station"
add("chidorigafuchi", "Chidorigafuchi", "nature", "Kudanshita", CB,
    "Cherry trees over the palace moat, with rowboats; lit to 21:00 in season.",
    "The moat-side path by the Imperial Palace is one of Tokyo's best cherry walks, lit in the evening during the season. The boats close on Mondays and the pier shuts December–February.",
    "1 hour", ["sakura", "free", "night", "romantic", "plan-mar"], al=["Chidorigafuchi", "Chidori-ga-fuchi"], season="Blossom late March",
    hl=["Kudanshita Exit 2 or Hanzomon Exit 5, 5 min", "Boats ¥1,500 per 30 min in sakura season", "Path lit sunset–21:00 in season", "2026 full bloom: 28 March"],
    av=A(price="Free", status="partial", checked="2026-12-14", src=CB), q="千鳥ヶ淵")
add("meguro-river", "Meguro River", "nature", "Naka-Meguro", CB,
    "About 800 cherry trees along 3.8 km of canal; lanterns 17:00–20:00 in season.",
    "The cherry tunnel over a narrow canal from Naka-Meguro. At peak the city asks people to walk one way; mornings are quieter.",
    "1 hour", ["sakura", "free", "night", "walk", "plan-mar"], al=["Meguro River", "Nakameguro", "Naka-Meguro"], season="Blossom late March",
    hl=["About 800 trees, 3.8 km", "Lanterns 17:00–20:00 in season", "One-way walking at peak"],
    av=A(price="Free", status="partial", checked="2026-12-14", src=CB), q="目黒川")
add("rikugien", "Rikugien weeping cherry", "event", "Komagome", "tokyo-night-sakura-illuminations",
    "One giant lit weeping cherry, about 15 m tall; night viewing for about a week in mid–late March.",
    "Weeping cherries open before the Somei-yoshino on most streets. Rikugien lights its single big tree for about a week, fixed only about seven days ahead.",
    "1 hour", ["sakura", "night", "photo", "plan-mar"], al=["Rikugien", "Rikugien Garden"], season="About a week in mid–late March",
    hl=["2026: 18:30–21:00 (last entry 20:00)", "¥1,000 online, ¥1,200 on the day", "Dates set about a week ahead"],
    av=A("event", outside="unknown", price="¥1,000 online", status="partial", checked="2026-12-14", src="tokyo-night-sakura-illuminations", note="2027 dates not out yet."), q="六義園")
OE = "tokyo-old-edo-food-dozeu-sakura-nabe-chanko"
add("komagata-dozeu", "Komagata Dozeu", "food", "Asakusa", OE,
    "Loach hot pot, served since 1801; about ¥3,300, 2 minutes from Asakusa.",
    "Old Edo food: small freshwater loaches simmered in a shallow iron pot. Not ready for whole fish? Dozeu Iidaya on Kappabashi does a boneless version.",
    "1 hour", ["food", "local", "history"], al=["Komagata Dozeu", "dozeu", "dojo nabe"],
    hl=["11:00–20:00, irregular holidays", "Dozeu nabe about ¥3,300", "Toei Asakusa Exit A1, 2 min"],
    av=A(hours="11:00–20:00", price="About ¥3,300", status="verified", checked="2026-12-09", src=OE), q="駒形どぜう")
add("chanko-kirishima", "Chanko Kirishima, Ryogoku", "food", "Ryogoku", OE,
    "The sumo wrestlers' hot pot, a minute from JR Ryogoku, in a restaurant opened by former ozeki Kirishima.",
    "Chanko is the big hot pot sumo wrestlers share in their stables. Kirishima was opened by the former ozeki after he retired in 1997.",
    "1 hour", ["food", "local", "sport"], al=["Kirishima", "chanko", "chanko nabe"],
    hl=["Lunch 11:30–15:00, dinner 17:00–22:00", "JR Ryogoku West Exit, 1 min"],
    av=A(hours="11:30–15:00 · 17:00–22:00", status="verified", checked="2026-12-09", src=OE), q="両国駅")
SW = "tokyo-sweets-taiyaki-ningyo-yaki-anmitsu"
add("ningyocho-sweets", "Ningyocho sweets walk", "food", "Ningyocho", SW,
    "Anmitsu at Hatsune (since 1837), ningyo-yaki on Amazake Yokocho, taiyaki at Yanagiya (since 1916).",
    "One short walk for three old Tokyo sweets: Hatsune at 11:30, the 400 m Amazake Yokocho for ningyo-yaki, and Yanagiya's taiyaki when it opens at 12:30.",
    "1.5 hours", ["food", "sweets", "local", "walk"], al=["Ningyocho", "Amazake Yokocho", "Yanagiya", "Hatsune", "taiyaki"],
    hl=["Yanagiya taiyaki about ¥200, 12:30–18:00 Tue–Sat, cash", "Shigemori Eishindo ningyo-yaki about ¥130, Suitengumae Exit 7", "Hatsune anmitsu from about ¥800"],
    av=A(status="partial", checked="2026-12-10", src=SW), q="甘酒横丁")
# Day trips (time from Tokyo Station only where a guide gives it)
KK = "kamakura-from-noon-temples-or-sunset"
add("kamakura", "Kamakura (Great Buddha and Hasedera)", "sight", "Kamakura", KK,
    "The Great Buddha and Hasedera from noon, sunset at Inamuragasaki; 57 minutes from Tokyo Station.",
    "Leave Tokyo at 11:36 on the JR Yokosuka Line and you're in Kamakura at 12:33 with no change. Take the Enoden to Hase for the Great Buddha and Hasedera, catch the winter sunset at Inamuragasaki, and finish at Tsurugaoka Hachimangu, whose gates stay open until 20:00.",
    "Half day", ["temple", "daytrip", "history", "views"], al=["Kamakura", "Great Buddha", "Kotoku-in", "Hasedera", "Tsurugaoka Hachimangu", "Enoden"], t=57, tt="JR Yokosuka Line, no change (¥1,040)",
    hl=["Great Buddha ¥300, last entry 16:45 (Oct–Mar)", "Hasedera ¥400, last entry 16:30", "Enoden Kamakura–Hase ¥200", "Sunset at Inamuragasaki about 16:30 in winter"],
    av=A(price="Great Buddha ¥300", status="verified", checked="2026-11-24", src=KK), q="鎌倉大仏")
EN = "enoshima-without-the-stairs"
add("enoshima", "Enoshima", "nature", "Enoshima", EN,
    "An island at the end of a 389 m bridge; escalators up, a small boat back to skip the stairs.",
    "Walk the flat Benten Bridge to the island, ride the three Escar escalators up to the Samuel Cocking Garden, and take the Benten-maru boat back from Chigogafuchi. Winter is the clearest season for Fuji from here.",
    "Half day", ["nature", "views", "daytrip", "food"], al=["Enoshima", "Escar", "Samuel Cocking Garden", "Benten Bridge", "Katase-Enoshima"], tt="Romancecar from Shinjuku 61–69 min",
    hl=["Escar ¥500, 8:50–19:05, up only", "Benten-maru boat about ¥400, weather-dependent", "Enoshima-Kamakura Freepass ¥1,640 from Shinjuku", "Shirasu-don at Tobicchi, about ¥1,490"],
    av=A(price="Escar ¥500", status="verified", checked="2026-11-24", src=EN), q="江の島")
KF = "mt-fuji-lake-kawaguchi-one-day-from-tokyo"
add("chureito", "Chureito Pagoda and Lake Kawaguchi", "nature", "Kawaguchiko", KF,
    "The pagoda-with-Fuji view (398 steps, free) and the lake shore, a day from Shinjuku.",
    "The classic Fuji day: Fuji Excursion from Shinjuku to Shimoyoshida, climb the 398 steps to Chureito Pagoda, then ride on to Kawaguchiko and the Red Line bus to Oishi Park on the lake. Winter is clearest; be at the lake by 14:00.",
    "Full day", ["views", "daytrip", "nature", "photo", "unreal"], al=["Chureito", "Chureito Pagoda", "Kawaguchiko", "Lake Kawaguchi", "Mt Fuji", "Oishi Park", "Fuji"], tt="Fuji Excursion from Shinjuku, about 2 h (¥4,200)",
    hl=["Fuji Excursion 7: Shinjuku 8:30 → Shimoyoshida 10:13, ¥4,200 reserved", "Pagoda free, 24 hours, 10–20 min from Shimoyoshida", "Red Line bus 1-day pass ¥1,500; last bus back 18:27", "Last direct train back 17:41 (weekdays)"],
    av=A(price="Free (pagoda)", status="verified", checked="2026-12-16", src=KF), q="新倉山浅間公園")
HK = "gora-to-lake-ashi-bus-or-ropeway"
add("owakudani", "Owakudani and the Hakone Ropeway", "nature", "Hakone", HK,
    "Steam vents from the ropeway over to Lake Ashi; parts of the ropeway close for works this winter.",
    "The ropeway from Sounzan crosses Owakudani's steaming volcanic valley to Togendai on Lake Ashi. For a first visit, go out by ropeway and boat for the views, then take the H-line bus back. Check this winter's works first.",
    "Half day", ["nature", "views", "onsen", "daytrip"], al=["Owakudani", "Hakone Ropeway", "Lake Ashi", "Hakone", "Gora", "Togendai"],
    hl=["Ropeway Sounzan–Togendai about 30 min, ¥2,000 one way (Freepass covers it)", "Owakudani–Sounzan closed 7–24 Dec 2026", "Togendai–Owakudani closed 12 Jan–26 Feb 2027", "By bus Gora → Moto-Hakone 20–30 min, ¥910"],
    av=A(closed=[["2026-12-07", "2026-12-24"], ["2027-01-12", "2027-02-26"]], price="Ropeway ¥2,000 one way", status="verified", checked="2026-11-24", src=HK, note="Closures are for parts of the line; replacement buses run. Wind can also stop it."), q="大涌谷")
NK = "nikko-and-lake-chuzenji-in-one-day"
add("nikko", "Nikko and Kegon Falls", "sight", "Nikko", NK,
    "Shrines and Lake Chuzenji in one day by SPACIA X from Asakusa; Kegon Falls lift ¥600.",
    "Leave Asakusa at 7:50 on the SPACIA X, take the bus up to Lake Chuzenji and Kegon Falls, and come back for the shrines. In winter the lake boats and the Akechidaira Ropeway aren't running.",
    "Full day", ["history", "temple", "nature", "daytrip"], al=["Nikko", "Kegon Falls", "Lake Chuzenji", "Toshogu"], tt="SPACIA X from Asakusa, 1 h 49 (¥3,333)",
    hl=["Asakusa 7:50 → Tobu-Nikko 9:39; back 17:44 → 19:35", "Bus to Chuzenji Onsen 45–60 min, ¥1,250–1,300", "Kegon Falls lift ¥600, 9:00–16:30 (Dec–Feb)", "NIKKO PASS ¥3,000 for 2 days"],
    av=A(status="partial", checked="2026-12-08", src=NK), q="華厳滝")
KG = "kawagoe-with-parents-which-station"
add("kawagoe", "Kawagoe Ichibangai", "sight", "Kawagoe", KG,
    "Kawagoe's old merchant street, 44 min by Red Arrow from Seibu-Shinjuku.",
    "Kawagoe's old merchant street. With parents, take the bus from the station to the Ichibangai stop. There are no coin lockers on the street.",
    "Half day", ["history", "daytrip", "food", "walk"], al=["Kawagoe", "Ichibangai", "Koedo"], tt="Seibu Red Arrow from Seibu-Shinjuku ~44 min (¥1,200)",
    hl=["Bus from Kawagoe Station to Ichibangai 7 min, ¥230", "From Hon-Kawagoe 4 min, ¥220", "3 public toilets, no coin lockers", "Eel at Ichinoya, since 1832"],
    av=A(status="partial", checked="2026-12-08", src=KG), q="川越一番街")
TK2 = "mount-takao-cable-car-split-the-group"
add("takao", "Mount Takao", "nature", "Mount Takao", TK2,
    "Tokyo's nearby mountain: cable car up in 6 minutes, then about 40 minutes to the summit.",
    "The easy mountain day from Shinjuku. Ride the cable car and walk about 40 minutes to the summit. The chairlift is shut this winter for rebuilding; the cable car runs as normal.",
    "Half day", ["nature", "views", "walk", "daytrip"], al=["Mount Takao", "Takao", "Takaosan"],
    hl=["Cable car ¥490 one way, every 15 min from 8:00", "Last car in December 17:15 weekdays, 17:30 weekends", "Chairlift closed 12 Jan–28 Mar 2027", "Suica/PASMO at the gates"],
    av=A(price="Cable car ¥490", status="verified", checked="2026-12-08", src=TK2), q="高尾山")
YK = "yokohama-chinatown-dinner-from-tokyo"
add("yokohama-chinatown", "Yokohama Chinatown", "food", "Yokohama", YK,
    "Chinatown dinner 37 minutes direct from Shibuya: Cantonese at Manchinro, mapo tofu at Jukei Hanten.",
    "A dinner trip from Tokyo: the Tokyu Toyoko Line runs straight from Shibuya to Motomachi-Chukagai. After dinner, walk to the free Osanbashi Pier rooftop for the harbour at night.",
    "Evening", ["food", "night", "daytrip"], al=["Yokohama Chinatown", "Chukagai", "Manchinro", "Jukei Hanten", "Osanbashi"], tt="Tokyu Toyoko Line from Shibuya, 37 min (¥533)",
    hl=["Manchinro Honten: closed Mondays except holidays", "Jukei Hanten Shinkan: weekdays 17:00–22:00, weekends 11:00–22:00", "Last direct train to Shibuya 22:51", "Osanbashi Pier rooftop free, 24 h"],
    av=A(status="partial", checked="2026-12-07", src=YK), q="横浜中華街")
KZ = "kawazu-zakura-early-cherry-blossom-february"
add("kawazu", "Kawazu Sakura Festival", "event", "Kawazu", KZ,
    "Early pink cherries along a river in Izu, 6 February – 7 March 2027; lit 18:00–21:00.",
    "Kawazu's early cherries bloom in February, weeks before Tokyo's. The festival dates are fixed; the bloom isn't, so keep a flexible day in mid-February.",
    "Full day", ["sakura", "daytrip", "plan-feb", "photo"], al=["Kawazu", "Kawazu-zakura", "early cherry blossom"], season="6 Feb – 7 Mar 2027",
    hl=["6 Feb – 7 Mar 2027, free", "Night lights 18:00–21:00", "Odoriko from Tokyo about 2 h 40, about ¥6,400 reserved", "2026 full bloom 19 Feb"],
    av=A("event", open=[["2027-02-06", "2027-03-07"]], outside="closed", price="Free", status="verified", checked="2026-12-14", src=KZ), q="河津駅")
WU = "tokyo-winter-unique-things-to-book"
add("yakatabune", "Yakatabune dinner cruise", "experience", "Tokyo Bay", WU,
    "A 90-minute dinner cruise on Tokyo Bay with sukiyaki and live shamisen, from about US$89.",
    "A traditional covered boat on Tokyo Bay: dinner, the city lights from the water and live shamisen. A good one for two.",
    "1.5 hours", ["food", "night", "romantic", "experience"], al=["Yakatabune", "dinner cruise"],
    hl=["About 90 minutes", "From about US$89 per person (Klook, Dec 2026)"],
    av=A("experience", reserve="required", rnote="Book a departure.", status="partial", checked="2026-12-06", src=WU), q="お台場海浜公園")
# 19 Dec 2026 (daily Discover task, winter focus)
SM = "jigokudani-snow-monkeys-from-tokyo"
add("snow-monkeys", "Jigokudani Snow Monkey Park", "nature", "Jigokudani", SM,
    "Wild monkeys in a hot spring in the snow, a day trip from Tokyo by Shinkansen to Nagano, a bus and a 35-minute forest walk.",
    "There are no fences: the monkeys are wild, walk right past you and spend winter days in and around the hot spring. From Nagano Station the Ex24 express bus takes about 50 minutes to the trailhead, then it's 35 minutes on an unpaved, often icy forest trail, so wear snow boots and rent crampons at the start. An hour with the monkeys is plenty for most people, and you can be back in Tokyo by mid-afternoon.",
    "Full day", ["nature", "animals", "daytrip", "winter", "snow", "hike"], al=["Snow Monkey Park", "Jigokudani Monkey Park", "snow monkeys", "Jigokudani Yaen-koen"],
    tt="Hokuriku Shinkansen Tokyo → Nagano about 80 min (JR Pass OK), then Ex24 bus about 50 min",
    hl=["Park 9:00–16:00 Nov–Mar; arrive at least 30 min before closing; can close for weather", "Entry ¥1,000 at the gate, ¥880 online (child ¥500 / ¥440, under 6 free)", "Snow Monkey Pass for Bus ¥6,800 return incl. entry (5 Dec 2026 – 5 Apr 2027)", "Or SNOW MONKEY PASS ¥5,100 (Nagaden train + bus + entry), sold on the day at Nagaden machines", "Don't show or give food, don't touch, don't stare; no selfie sticks or drones"],
    av=A(hours="9:00–16:00 (Nov–Mar)", price="¥1,000 (¥880 online)", status="verified", checked="2026-12-11", src=SM, note="No fixed closing days, but the park can close for weather."), q="地獄谷野猿公苑")
FB = "tokyo-in-february-2027"
add("zojoji-setsubun", "Setsubun bean-throwing at Zojo-ji", "event", "Shiba", FB,
    "On 3 February sumo wrestlers and actors throw roasted beans from a stage at Zojo-ji, with Tokyo Tower behind.",
    "Setsubun is the day before spring on the old calendar, when people throw roasted soybeans to chase bad luck out. At Zojo-ji, sumo wrestlers and actors throw them from a stage with Tokyo Tower behind, and the crowd dives for the beans. Get there an hour early or you'll see the backs of heads, and keep your bag closed.",
    "1–2 hours", ["culture", "temple", "winter", "free", "festival"], al=["Zojo-ji", "Zojoji", "Setsubun", "mamemaki"], season="3 Feb 2027",
    hl=["Wednesday 3 February 2027", "The 2026 event began at 12:20; 2027 times aren't out yet", "3 min from Onarimon Station, Exit A1", "Also at Senso-ji: 2026 throws around 12:00, 14:00 and 16:00"],
    av=A("event", open=[["2027-02-03", "2027-02-03"]], outside="closed", price="Free to watch", status="partial", checked="2026-12-17", src=FB, note="The 2027 times aren't published yet."), q="増上寺")

# 20 Dec 2026 (daily Discover task, winter focus)
HY = "hakone-private-onsen-which-booking"
add("hakone-yuryo", "Hakone Yuryo (day onsen with private open-air baths)", "onsen", "Hakone-Yumoto", HY,
    "A day onsen 3 minutes by free shuttle from Hakone-Yumoto: open-air baths, and 19 private open-air bath rooms you book to the minute.",
    "Hakone Yuryo is a day-use hot spring near Hakone-Yumoto Station, reached by a free shuttle of about 3 minutes. Use the shared open-air baths, or book one of its 19 private open-air bath rooms, the surest way to get a private onsen in Hakone without staying at a ryokan that offers one. Eat fish and irori-hearth dishes at Irori Saryo Hachiri inside afterwards. On weekdays the last entry is 19:00, so it suits a train that reaches Yumoto by about 18:30.",
    "2–3 hours", ["onsen", "daytrip", "winter", "relax", "romantic", "rainy"], al=["Hakone Yuryo", "Yuryo", "private onsen", "private open-air bath", "Hakone-Yumoto"],
    t=87, tt="Romancecar Shinjuku → Hakone-Yumoto about 1 h 27, then the free shuttle (about 3 min)",
    hl=["Private open-air bath room from ¥10,400 for two, 120 min, weekdays (smallest room, up to two people)", "Private rooms: booking opens one month ahead, closes 15:00 the day before; online with a card", "Weekdays closes 20:00, last entry 19:00; weekends and holidays 21:00, last entry 20:00", "Weekday adult entry about ¥1,700–1,800", "Irori Saryo Hachiri inside: weekdays 11:30–20:00 (last order 19:00)"],
    av=A(hours="Weekdays to 20:00 (last entry 19:00) · weekends and holidays to 21:00", price="About ¥1,700–1,800 (weekday adult)", reserve="recommended", rnote="Private bath rooms: book online from one month before, by 15:00 the day before.", status="partial", checked="2026-11-24", src=HY, note="Opening time isn't in our guide."),
    q="箱根湯寮", img=("https://images.pexels.com/photos/31252455/pexels-photo-31252455.jpeg?auto=compress&cs=tinysrgb&w=900", "Photo: Pexels"))
HD = "hakone-ryokan-dinner-leave-tokyo"
add("hakone-open-air-museum", "Hakone Open-Air Museum", "sight", "Hakone", HD,
    "Sculpture outdoors in the Hakone mountains and a stained-glass tower, 2 minutes' walk from Chokoku-no-Mori, one stop before Gora.",
    "Hakone's art stop: art and sculpture outdoors in the mountains, and a tower lined with coloured stained glass. It's a 2-minute walk from Chokoku-no-Mori Station, one stop before Gora on the Hakone Tozan Railway, so on the way to a Gora ryokan the detour costs no extra transport. Take the 10:00 Romancecar and you're there by about 12:16; leave by 16:50 to reach Gora at 17:03.",
    "2–3 hours", ["art", "museum", "daytrip", "views", "photo"], al=["Hakone Open-Air Museum", "Open-Air Museum", "Chokoku-no-Mori", "stained-glass tower"],
    t=136, tt="Romancecar Shinjuku 10:00 → Hakone-Yumoto 11:27, Tozan Railway to Chokoku-no-Mori 12:16", 
    hl=["9:00–17:00 every day, last entry 16:30", "Adults ¥2,000 at the door, ¥1,800 online", "2 min on foot from Chokoku-no-Mori Station; Gora is one stop on (2 min, ¥160)", "Free ¥100-coin lockers at the entrance (coin back)", "Not for heavy rain: much of it is outdoors"],
    av=A(hours="9:00–17:00 (last entry 16:30)", price="¥2,000 (¥1,800 online)", status="verified", checked="2026-11-24", src=HD), q="彫刻の森美術館")
TJ = "tokyo-in-january-2027"
add("tokyo-national-museum", "Tokyo National Museum", "sight", "Ueno", TJ,
    "The big museum in Ueno Park: ¥1,000, free under 18, open to 20:00 on Fridays and Saturdays. Our rainy-day swap in Tokyo.",
    "The Tokyo National Museum sits at the top of Ueno Park; allow two hours for the main building's collection. It's our first rainy-day swap in Tokyo, and 10 minutes' walk from JR Ueno's Park Exit, free if you're under 18 or over 70, and open until 20:00 on Fridays and Saturdays, handy when it's dark by five. It's also one of the few big sights open on New Year's Day, with New Year events.",
    "2 hours", ["museum", "history", "culture", "rainy", "indoor", "kids", "newyear"], al=["Tokyo National Museum", "TNM", "Tohaku", "Hyokeikan"],
    hl=["Collection ¥1,000; free under 18 and over 70", "9:30–17:00, Fridays and Saturdays to 20:00; closed Mondays", "1 Jan 2027: 12:00–20:00 for its New Year events", "Closed 4, 12, 18 and 25 January 2027", "No suitcases inside; bag check at the Main Gate; buy online, ticket queues can pass 30 min"],
    av=A(closed=[["2027-01-04", "2027-01-04"], ["2027-01-12", "2027-01-12"], ["2027-01-18", "2027-01-18"], ["2027-01-25", "2027-01-25"]], weekly=[[1, None, None]], hours="9:30–17:00 (Fri and Sat to 20:00)", price="¥1,000 (under 18 free)", status="verified", checked="2026-12-16", src=TJ,
         note="Year-end closing dates aren't in our guide; it reopens on 1 January.", events=[E("New Year opening", "2027-01-01", "2027-01-01", "12:00–20:00"), E("FINAL FANTASY 40th Anniversary Exhibition (Hyokeikan, separate ticket)", "2027-01-08", "2027-04-04")]),
    q="東京国立博物館")

# 21 Dec 2026 (daily Discover task, winter focus: 4 Tokyo)
KB = "lake-kawaguchi-half-day-cycling"
add("kawaguchi-bike", "Lake Kawaguchi by bike (Fuji views)", "nature", "Lake Kawaguchi", KB,
    "Ride a bike-share bike from Kawaguchiko Station along the lake to Fuji viewpoints: the bridge and back in about 2 hours, or the north shore to Oishi Park.",
    "Lake Kawaguchi is about 20 km around, so half a day gets you one stretch of shore, not the whole lake. The short ride goes from the station to the Kawaguchiko Ohashi Bridge and Ubuyagasaki at its north end, both Fuji viewpoints, with a footpath on the bridge where you can stop. With more time, ride the north shore to Oishi Park, the side where Fuji's ridge shows all the way down, and eat hoto noodles on the way. Pick your train back to Tokyo first, then the route; on a windy or wet day, leave the bike and take the Red Line bus instead.",
    "2–4 hours", ["nature", "views", "daytrip", "photo", "bike"], al=["Lake Kawaguchi", "Kawaguchiko", "Kawaguchiko Ohashi", "Ubuyagasaki", "Oishi Park", "Q-BIKE", "Lake Kawaguchi cycling"],
    t=116, tt="Fuji Excursion Shinjuku 8:30 → Kawaguchiko 10:26; back 14:58 or 16:48 (Shinjuku 18:48)",
    hl=["Q-BIKE bike share ¥1,100 per 60 min, capped at ¥3,300 a day; app + credit card + a phone that gets SMS", "Paper day pass at the station ¥4,400, 10:00–17:00", "Station to Ubuyagasaki about 1.6 km; to Oishi Park about 3.4 km", "No bike? Red Line bus every 15 min from 9:00, Oishi Park in 27 min, 1-Day Pass ¥1,500", "Skip the bike on a cold, windy afternoon"],
    av=A(price="Q-BIKE ¥1,100 per hour (max ¥3,300 a day)", status="verified", checked="2026-11-23", src=KB, note="Return the bike in the Kawaguchiko area: Q-BIKE charges for bikes left in another area."),
    q="河口湖大橋", img=("https://images.pexels.com/photos/8551382/pexels-photo-8551382.jpeg?auto=compress&cs=tinysrgb&w=900", "Photo: Pexels"))
GY = "gala-yuzawa-ski-day-trip-from-tokyo"
add("gala-yuzawa", "GALA Yuzawa (snow day by Shinkansen)", "family", "Yuzawa (Niigata)", GY,
    "Tokyo Station to a ski slope in 71 minutes: the bullet train stops inside the ski centre and the gondola is on the same floor. Ski, sled, or just ride up for the snowy views and an onsen.",
    "GALA Yuzawa has its own winter-only Shinkansen station, so you walk off the platform, through the gate and straight into the ski centre, with tickets, rental, lockers and the gondola on one floor. Skiers and boarders can rent everything and have lessons in English, Chinese or Thai. Non-skiers ride the gondola about 8 minutes up to the summit rest house, take the Barouche sky lift to a viewpoint, sled when there's snow, and finish in the onsen in the station building before the train home. Check the snow first: early in the season the slopes can open late.",
    "Full day", ["ski", "snowplay", "winter", "daytrip", "kids", "onsen"], al=["GALA Yuzawa", "Gala Yuzawa", "GALA", "Gala ski", "Echigo-Yuzawa", "SPA Gala no Yu"], season="Winter (GALA trains 1 Dec – 28 Feb)",
    t=71, tt="Joetsu Shinkansen Tanigawa Tokyo 06:44 → GALA Yuzawa 07:55 (¥6,800 unreserved); back 17:04 → Tokyo 18:20",
    hl=["Shinkansen ¥6,800 each way, unreserved; only some trains run through to GALA", "Gondola 8:00–16:30 (last ride up 15:30)", "Non-skiers: gondola & Barouche ¥5,500 online; skiers: 1-day lift ¥7,000 online", "SPA Gala no Yu 12:00–19:00, ¥1,200 (¥1,500 after 15:00), towel set included", "Two preschoolers per adult ride free; kids' lessons and a kids room"],
    av=A(hours="Gondola 8:00–16:30 (last ride up 15:30)", price="Gondola & Barouche ¥5,500 online", status="verified", checked="2026-12-20", src=GY, note="On 20 Dec 2026 the slopes hadn't opened (0 cm, gondola for sightseeing only): check the resort's daily notice before buying lift tickets."),
    q="ガーラ湯沢", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/5/51/Gala-Yuzawa_%2818083%29.jpg/1280px-Gala-Yuzawa_%2818083%29.jpg", "Photo: Syced, CC0, via Wikimedia Commons"))
# 22 Dec 2026 (website producer, DISCOVER FIRST: kusatsu-onsen-from-tokyo-bus-or-train)
KU = "kusatsu-onsen-from-tokyo-bus-or-train"
add("kusatsu-onsen", "Kusatsu Onsen: the Yubatake, yumomi and snow baths", "onsen", "Kusatsu (Gunma)", KU,
    "A steaming square of wooden hot-water channels at 1,200 m, three big public baths and two free ones, and the yumomi show: about 4 hours from Shinjuku by direct bus.",
    "Kusatsu is one of Japan's best-known hot-spring towns, built around the Yubatake, a square where the source water steams down wooden channels to cool. In winter there's snow on the inn roofs and the steam is thickest at night. You walk between the Sainokawara open-air bath in the woods, Otaki-no-yu and Gozanoyu (one pass covers all three), watch women in kimono stir the hot water with long boards at the yumomi show, and eat hot-spring buns warm from the shop. The direct bus from Busta Shinjuku makes it a long day trip; one night lets you bathe after dark.",
    "Full day or 1 night", ["onsen", "winter", "daytrip", "photo", "romantic", "nocar", "beyond"], al=["Kusatsu", "Kusatsu Onsen", "Yubatake", "Sainokawara", "Otakinoyu", "Ohtakinoyu", "Gozanoyu", "Netsunoyu", "yumomi", "Joshu Yumeguri"], season="All year · snow December–March",
    t=243, tt="Joshu Yumeguri bus: Busta Shinjuku 08:05 → Kusatsu bus terminal 12:08 (¥4,000 in our sample); or Ueno 10:00 limited express + JR bus, 12:56 (¥6,180)",
    hl=["Three baths: Otaki-no-yu ¥1,200, Gozanoyu ¥900, Sainokawara ¥800, or all three for ¥2,100 (no expiry)", "Tattoos are not refused at the three big public baths", "Yumomi show in winter 10:00, 10:30, 11:00, 15:30, 16:00, 16:30; ¥700, cash or PayPay", "Free communal baths: Shirahata-no-yu 8:00–23:00, Jizo-no-yu 8:00–22:00", "Last bus back to Shinjuku 17:30 (arrives 21:35)"],
    av=A(hours="Sainokawara 9:00–20:00 · Otaki-no-yu 9:00–21:00 · Gozanoyu 8:00–21:00 (winter)", price="3-bath pass ¥2,100 · yumomi show ¥700", status="verified", checked="2026-12-22", src=KU, note="Bus and train times are for Wednesday 13 January 2027 (Yahoo! Transit), in our guide."),
    q="草津温泉 湯畑", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/9/90/251128_Yubatake%2C_Kusatsu_10.jpg/1280px-251128_Yubatake%2C_Kusatsu_10.jpg", "Photo: Aspere, CC0, via Wikimedia Commons"))
# 23 Dec 2026 (website producer, DISCOVER FIRST: tokyo-snow-day-trips-to-book, BK08)
SN = "tokyo-snow-day-trips-to-book"
add("karuizawa-prince-snow", "Karuizawa Prince ski slopes (bullet train + 10-min walk)", "family", "Karuizawa (Nagano)", SN,
    "Ski or sled about an hour from Tokyo: Hokuriku Shinkansen to Karuizawa, then about 10 minutes on foot (or a free shuttle) from the South Exit to wide, gentle runs under Mt Asama.",
    "Karuizawa Prince is the easiest ski day from Tokyo to do on your own: a bullet train, a short walk from the South Exit, and a ski centre where you can rent everything, ski wear included. It makes its own snow, so it opens in late October, long before the natural-snow resorts in Niigata. More than half of its 14 runs are for beginners, there's a fenced Debut Park and a Snowman Park with sleds, tubing and a snow escalator for small children, and children up to primary-school age ride the lifts free. Non-skiers ride the sightseeing lift to the summit or spend the day at the outlet mall on the station's South Exit side.",
    "Full day", ["ski", "snowplay", "winter", "daytrip", "kids", "nocar", "beyond"], al=["Karuizawa Prince", "Karuizawa Prince Hotel Ski Resort", "Karuizawa ski", "Karuizawa", "Prince Snow Resort Karuizawa", "Snowman Park"], season="31 Oct 2026 – 31 Mar 2027",
    t=60, tt="Hokuriku Shinkansen Tokyo → Karuizawa about 1 hour, then about 10 min on foot or the free shuttle from the South Exit",
    hl=["Lifts 8:00–17:00 from 19 December", "Children up to primary-school age ride free", "Sightseeing lift to the summit ¥3,000 (9:00–16:00)", "Rent everything incl. ski wear; bring gloves, hat and goggles", "23 Dec 2026: 3 of 14 runs open on machine-made snow"],
    av=A(hours="Lifts 8:00–17:00", price="Sightseeing lift ¥3,000", status="verified", checked="2026-12-23", src=SN, note="In December only part of the mountain is open on machine-made snow; check the resort's daily snow report."),
    q="軽井沢プリンスホテルスキー場", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/f/f8/Prince_Snow_Resort_Karuizawa.JPG/1280px-Prince_Snow_Resort_Karuizawa.JPG", "Photo: Ski Mania, public domain, via Wikimedia Commons"))
LA = "gora-to-lake-ashi-bus-or-ropeway"
add("lake-ashi", "Lake Ashi boat and Hakone Shrine", "nature", "Hakone", LA,
    "Ride the ropeway over Owakudani's steam, cross Lake Ashi by boat, and walk to Hakone Shrine's red torii standing in the water; then the bus back.",
    "The classic Hakone loop ends on Lake Ashi. The ropeway carries you over Owakudani's steam vents to Togendai, a sightseeing boat crosses the lake to Moto-Hakone, and Hakone Shrine, free to visit, is about 10 minutes' walk along the shore, with its red torii standing at the water's edge. Most visitors only know the cable-car, ropeway and boat loop; the bus is the shortcut back. From Moto-Hakone the H-line bus runs down to Hakone-Yumoto, so you get the views one way and come back fast, in time for a bath before the train.",
    "Half day", ["nature", "views", "daytrip", "temple", "photo", "free"], al=["Lake Ashi", "Ashinoko", "Hakone Shrine", "Hakone Jinja", "Moto-Hakone", "Togendai", "Hakone sightseeing cruise", "Hakone Ropeway", "pirate ship"],
    tt="From Gora: cable car, ropeway (about 30 min) and boat; or Tozan buses to Moto-Hakone in 20–30 min (¥910). Hakone-Yumoto direct bus about 30 min (¥1,210)",
    hl=["Hakone Shrine free; about 10 min on foot from the Moto-Hakone pier", "Ropeway ¥2,000 one way, covered by the Hakone Freepass; runs to 16:15 in December and January", "12 Jan – 26 Feb 2027: the Togendai–Owakudani ropeway is replaced by buses", "Windy or misty, or ropeway closed? Take the bus both ways", "Bakery & Table by the Moto-Hakone bus stop: lake-view café, last café order 16:30"],
    av=A(price="Shrine free · ropeway ¥2,000 one way", status="verified", checked="2026-11-24", src=LA, note="From 12 Jan to 26 Feb 2027 the Togendai–Owakudani ropeway is replaced by buses (Odakyu Hakone, in our Mt Fuji winter tour guide)."),
    q="箱根神社", img=("https://images.pexels.com/photos/37194561/pexels-photo-37194561.jpeg?auto=compress&cs=tinysrgb&w=900", "hero:gora-to-lake-ashi-bus-or-ropeway"))
GZ = "tokyo-winter-unique-things-to-book"
add("ginzan-onsen", "Ginzan Onsen and the Zao snow monsters", "onsen", "Yamagata", GZ,
    "A short street of old wooden inns along a river, buried in snow and lit by gas lamps at dusk, plus the ropeway into Zao's frozen 'snow monster' trees: a 2-day trip from Tokyo.",
    "Ginzan Onsen is a short street of old wooden inns along a river. In winter it's buried in snow, and at dusk the gas lamps come on along the street. Nearby, the Zao ropeway climbs into a forest where the wind and snow freeze the trees into giant white shapes that locals call snow monsters (juhyo). It's about 3.5 to 4 hours each way from Tokyo, too far for a day trip, so the easy way is a two-day tour with a night at a hot-spring hotel, dinner and breakfast included.",
    "2 days", ["onsen", "winter", "snowplay", "photo", "unreal", "romantic", "beyond"], al=["Ginzan Onsen", "Ginzan", "Zao", "Zao snow monsters", "juhyo", "snow monsters", "Yamagata"], season="Winter",
    tt="About 3.5–4 hours each way from Tokyo; easiest as a 2-day tour",
    hl=["Too far for a day trip from Tokyo: about 3.5–4 hours each way", "Two-day tour: a night at a hot-spring hotel, dinner and breakfast included", "The Zao ropeway climbs into the frozen snow-monster trees", "The tour also stops at Zao Fox Village and Edo Wonderland; English or Chinese guide", "Bring waterproof boots: Ginzan's street is packed snow"],
    av=A("experience", reserve="required", rnote="Book the 2-day tour ahead.", status="partial", checked="2026-12-07", src=GZ, note="Tour details from Klook, checked 6–7 Dec 2026."),
    q="Ginzan Onsen Obanazawa", img=("https://images.pexels.com/photos/31046945/pexels-photo-31046945.jpeg?auto=compress&cs=tinysrgb&w=900", "hero:tokyo-winter-unique-things-to-book"))

# 22 Dec 2026 (daily Discover task, winter focus: 4 Tokyo)
AT = "atami-lunch-stop-tokyo-to-kyoto"
add("atami", "Atami: fish lunch, hot-spring footbath and the sea", "onsen", "Atami", AT,
    "A seaside hot-spring town 45 minutes from Tokyo by Kodama: a dried-fish lunch, warm feet in the free footbath by the station, and in January the earliest cherry blossom near Tokyo.",
    "Atami is a hot-spring town on the sea, built on steep slopes, about 45 minutes from Tokyo on the Kodama. Right outside the station, a covered shopping street leads to fish rice bowls and grilled himono (dried fish) set meals, and Ieyasu-no-yu, a free footbath of real hot-spring water, sits in the station plaza. The beach is 15 minutes downhill; walk down, take a taxi back up. In January and early February, Atami's early cherry trees flower along the Itokawa river, lit up in the evening.",
    "Half day", ["onsen", "daytrip", "food", "winter", "relax", "free", "beyond"], al=["Atami", "Atami Station", "Ieyasu-no-yu", "Atami Sun Beach", "Itokawa", "Atami-zakura", "Atami sakura"],
    t=45, tt="Kodama Tokyo → Atami about 45 min (a few Hikari 36 min), ¥3,740 unreserved; Nozomi trains don't stop",
    hl=["Ieyasu-no-yu footbath: free, 9:00–16:00, towels ¥100 from a machine", "JR baggage storage inside the gates 10:00–18:30, ¥500–2,000 a bag, cashless only", "Fish bowl of the day ¥2,310 at Kome to Sakana, 5 min from the station, open every day", "Sun Beach 15 min downhill: walk down, taxi back", "Atami-zakura on the Itokawa: 9 Jan – 7 Feb 2027, lit 17:00–23:00, about 15 min from the station"],
    av=A(hours="Footbath 9:00–16:00", price="Footbath free", status="verified", checked="2026-12-08", src=AT, note="Itokawa cherry dates from our Kawazu guide (Atami City), checked 14 December 2026.",
         events=[E("Atami-zakura festival on the Itokawa (lit 17:00–23:00)", "2027-01-09", "2027-02-07")]),
    q="家康の湯", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/b/b5/Atami_Iyeyasu_hot_spring.jpg/1280px-Atami_Iyeyasu_hot_spring.jpg", "Photo: Drivephotographer, CC0, via Wikimedia Commons"))
HDY = "tokyo-half-day-kamakura-yokohama-kawagoe-odaiba"
add("rainbow-bridge-walk", "Rainbow Bridge walk to Odaiba", "views", "Odaiba", HDY,
    "Walk the free Rainbow Promenade over Tokyo Bay, about 1.7 km and half an hour, then watch the city light up from Odaiba's waterfront.",
    "The Rainbow Bridge has a free walkway, the Rainbow Promenade, about 1.7 km across Tokyo Bay from the Shibaura side to Odaiba, with the harbour and the city skyline beside you. It takes 20 to 30 minutes on foot. In winter it shuts at 18:00, so cross in the afternoon, then stay on Odaiba's waterfront for the view back at the bridge after dark. The driverless Yurikamome train brings you home from Daiba in 15 minutes.",
    "About 3 hours", ["views", "walk", "free", "night", "photo", "kids"], al=["Rainbow Bridge", "Rainbow Promenade", "Odaiba", "Daiba", "Yurikamome", "Odaiba waterfront", "Fuji TV"],
    t=15, tt="Yurikamome Shimbashi → Daiba 15 min (¥325 IC); walkway start 5 min from Shibaura-futo Station on the same line",
    hl=["Rainbow Promenade free, about 1.7 km, 20–30 min on foot", "Nov–Mar 10:00–18:00, last entry 17:30", "Closed on the 3rd Monday of the month (18 Jan 2027)", "Fuji TV's sphere observatory ¥800 with the character museum, 10:00–18:00, closed Mondays", "The life-size Unicorn Gundam was retired at the end of August 2026"],
    av=A(hours="Walkway 10:00–18:00 (Nov–Mar, last entry 17:30)", price="Free", status="verified", checked="2026-12-07", src=HDY, note="The walkway closes on the 3rd Monday of each month."),
    q="レインボーブリッジ", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/7/77/Rainbow_Bridge_by_night_seen_from_Odaiba_side.jpg/1280px-Rainbow_Bridge_by_night_seen_from_Odaiba_side.jpg", "Photo: Syced, CC0, via Wikimedia Commons"))
TJ2 = "tokyo-in-january-2027"
add("edo-tokyo-museum", "Edo-Tokyo Museum", "sight", "Ryogoku", TJ2,
    "Tokyo's own history museum, reopened in 2026: walk past models of old Edo streets full of tiny people and into a rebuilt kabuki theatre; ¥800, next to the sumo hall.",
    "The Edo-Tokyo Museum tells the city's story from the days when it was Edo. You walk past big models of old Edo streets with hundreds of tiny people, and into a rebuilt kabuki theatre. It reopened on 31 March 2026 after four years of building work, sits 3 minutes from JR Ryogoku next to the sumo hall, and makes a good warm, indoor half day on a cold or wet one.",
    "2 hours", ["museum", "history", "culture", "rainy", "indoor", "kids"], al=["Edo-Tokyo Museum", "Edo Tokyo Museum", "Edo-Tokyo Hakubutsukan"],
    t=12, tt="JR Sobu Line Tokyo → Ryogoku 12 min (¥199, change at Akihabara)",
    hl=["Adults ¥800", "9:30–17:30, Saturdays to 19:30; closed Mondays (open holiday Mondays)", "Closed 1 Jan; permanent floors free on 2–3 Jan 2027 (special exhibition still ticketed)", "Closed Tuesday 12 Jan 2027", "JR Ryogoku West Exit 3 min; Oedo Line Exit A3/A4 1 min"],
    av=A(closed=[["2027-01-01", "2027-01-01"], ["2027-01-12", "2027-01-12"]], weekly=[[1, None, None]], hours="9:30–17:30 (Sat to 19:30)", price="¥800", status="verified", checked="2026-12-16", src=TJ2,
         note="Year-end closing dates aren't in our guide.", events=[E("Permanent floors free", "2027-01-02", "2027-01-03")]),
    q="江戸東京博物館")
add("boroichi", "Setagaya Boroichi flea market", "event", "Setagaya", TJ2,
    "A street market held since 1578: about 700 stalls of old kimono, tools, pottery and toys on 15–16 January, 22 minutes from Shibuya by a little tram.",
    "Boroichi has been held in Setagaya since 1578. 'Boro' means rags: farmers once came for scraps of cloth to weave into their sandals. Today about 700 stalls line the street selling old kimono, tools, pottery, toys and plants, and up to 200,000 people come each day. Go at 9:00, before the crowd fills the whole street, bring coins and ¥1,000 notes, and ride the little Setagaya Line tram there.",
    "2–3 hours", ["market", "culture", "shopping", "winter", "festival", "local"], al=["Boroichi", "Setagaya Boroichi", "Boro-ichi", "Setagaya flea market", "Kamimachi"], season="15–16 Jan 2027",
    t=22, tt="Den-en-toshi Line Shibuya → Sangenjaya, then the Setagaya Line tram to Kamimachi: 22 min, ¥340",
    hl=["15–16 January 2027, 9:00–20:00", "About 700 stalls; up to 200,000 people a day", "Kamimachi Station, then about 3 min on foot", "Go at 9:00: shoulder to shoulder from midday; some stalls pack up from about 18:00", "Cash in small notes; no eating while walking and no bins"],
    av=A("event", open=[["2027-01-15", "2027-01-16"]], outside="closed", hours="9:00–20:00", price="Free entry", status="verified", checked="2026-12-16", src=TJ2), q="世田谷代官屋敷")

# 23 Dec 2026 (daily Discover task, winter focus: 4 Tokyo)
TJ3 = "tokyo-in-january-2027"
add("imperial-new-year", "Imperial Palace New Year greeting (2 January)", "event", "Imperial Palace", TJ3,
    "Walk into the Imperial Palace on 2 January and see the Imperial Family wave from a balcony, about five times between 10:10 and 14:20; free, no booking.",
    "On 2 January the Imperial Palace opens its Main Gate to everyone for the New Year greeting. You walk in over the Nijubashi bridge into the inner plaza, and the Imperial Family comes out on a palace balcony about five times during the day. It's free and needs no booking, just patience: there are bag checks and long lines, and the plaza is gravel. The palace opens the same way on 23 February for the Emperor's birthday, when the appearances are in the morning.",
    "Allow for long lines", ["culture", "newyear", "free", "history", "winter"], al=["Imperial Palace New Year greeting", "New Year greeting", "Emperor's New Year greeting", "Ippan Sanga", "Imperial Palace", "Nijubashi", "Emperor's birthday"], season="2 Jan 2027 (and 23 Feb)",
    hl=["2 January: balcony appearances around 10:10, 11:00, 11:50, 13:30 and 14:20", "Enter by the Main Gate (Nijubashi) 9:30–14:10; free, no booking", "Bag checks and long lines: leave your suitcase elsewhere and skip heels (gravel)", "Wheelchair area on 2 January; bring your own chair", "23 Feb 2027 (Emperor's birthday): appearances in the morning, 2027 times announced nearer the day"],
    av=A("event", open=[["2027-01-02", "2027-01-02"], ["2027-02-23", "2027-02-23"]], outside="closed", hours="2 Jan: gate 9:30–14:10", price="Free", status="verified", checked="2026-12-16", src=TJ3, note="23 February details are from our February guide; the 2027 times come out closer to the day."),
    q="二重橋")
add("kameido-uso", "Kameido Tenjin bullfinch charm swap (Usokae)", "event", "Kameido", TJ3,
    "Hand back last year's wooden bullfinch and take home a new hand-painted one, turning the old year's bad luck into a 'lie': a shrine custom since 1820, on 24–25 January.",
    "In Japanese, uso means both 'bullfinch' and 'lie'. So on 24 and 25 January people bring last year's little wooden bullfinch back to Kameido Tenjin and take home a new one, turning the old year's bad luck into a lie. The shrine has held the swap since 1820, and the priests paint each bird by hand. When the day's birds are gone there are no more, so go in the morning.",
    "A morning (the birds sell out)", ["culture", "local", "festival", "winter"], al=["Kameido Tenjin", "Kameido Tenjinsha", "Usokae", "Uso-kae", "bullfinch", "Kameido"], season="24–25 Jan 2027",
    t=17, tt="JR Tokyo → Kameido 16–17 min (¥209), then about 10 min on foot",
    hl=["24–25 January 2027, charms on sale from 8:30", "About ¥500–8,000, each painted by hand", "When the day's birds sell out, that's it: come in the morning", "Held since 1820", "About 10 min on foot from JR Kameido"],
    av=A("event", open=[["2027-01-24", "2027-01-25"]], outside="closed", hours="From 8:30", price="Charms about ¥500–8,000", status="verified", checked="2026-12-16", src=TJ3),
    q="亀戸天神社", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/7/7c/Usosuzu_-Kameido_Tenjin.jpg/1280px-Usosuzu_-Kameido_Tenjin.jpg", "Photo: yukop, CC BY-SA 2.0, via Wikimedia Commons"))
add("asakusa-kabuki", "Shinshun Asakusa Kabuki (young stars, New Year)", "event", "Asakusa", TJ3,
    "Kabuki in Asakusa where young actors get the big roles and one greets the audience before each show; with a passport, a ¥10,000 seat is ¥7,000 on the day.",
    "Every January, Shinshun Asakusa Kabuki hands the big roles to young actors at Asakusa Public Hall, a few minutes from Senso-ji. There are two programmes a day, at 11:00 and 15:00, and an actor greets the audience before each. Pick the 15:00 show for Sagi Musume, a dance in which a heron maiden dies in the snow. Foreign visitors get a same-day discount at the box office with a passport, and it's a warm, indoor afternoon on a cold day.",
    "One show (11:00 or 15:00)", ["culture", "indoor", "rainy", "winter", "newyear"], al=["Shinshun Asakusa Kabuki", "Asakusa Kabuki", "New Year kabuki", "Asakusa Public Hall", "Asakusa Kokaido"], season="2–26 Jan 2027",
    hl=["2–26 January 2027; shows at 11:00 and 15:00", "Seats ¥10,000, ¥6,500 and ¥3,500", "Same-day passport discount at the box office: ¥7,000 / ¥4,500 (each person needs their own passport)", "No shows on 11 and 18 January; 22 January is a private booking", "No English subtitles mentioned: read the story first"],
    av=A("event", open=[["2027-01-02", "2027-01-26"]], outside="closed", closed=[["2027-01-11", "2027-01-11"], ["2027-01-18", "2027-01-18"], ["2027-01-22", "2027-01-22"]], hours="11:00 and 15:00 · box office 10:00–16:00", price="¥3,500–10,000", status="verified", checked="2026-12-16", src=TJ3, note="Discount seats depend on what's left that day."),
    q="浅草公会堂", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/0/03/Asakusa_Public_Hall.JPG/1280px-Asakusa_Public_Hall.JPG", "Photo: Abasaa, public domain, via Wikimedia Commons"))
F3 = "tokyo-in-february-2027"
add("mukojima-hyakkaen", "Mukojima-Hyakkaen plum garden (write a plum haiku)", "nature", "Mukojima", F3,
    "A 200-year-old poets' garden of plum trees where you write a haiku on a paper strip and hang it up, ¥150, then a 1717 cherry-leaf sweet by the river.",
    "Writers and artists helped an antiques dealer plant Mukojima-Hyakkaen about 200 years ago, and it began with 360 plum trees. Today it has more than 20 kinds, and during the plum festival you can write a short haiku about plum on a paper strip and hang it in the garden, included in the ¥150 entry. It's out of the way, so pair it with the two old sweet shops by the Sumida River below: sakuramochi made since 1717 and three-colour Kototoi dango.",
    "About 1.5 hours", ["nature", "garden", "culture", "quiet", "plan-feb", "photo", "sweets"], al=["Mukojima-Hyakkaen", "Mukojima Hyakkaen", "Hyakkaen", "Mukojima", "plum blossom", "ume", "Chomeiji Sakuramochi", "Kototoi Dango"], season="Plum festival 6–28 Feb 2027",
    t=9, tt="Tobu Skytree Line Asakusa → Higashi-Mukojima 9 min (¥160), then 8 min on foot",
    hl=["Entry ¥150; plum festival 6–28 February 2027", "Write a plum haiku on a paper strip, included", "Tea ceremony 13 and 14 Feb: ¥1,500, 13 seats each time, sign up from 10:30", "Chomeiji Sakuramochi by the river: ¥500 with tea, 8:30–18:00, closed Mon and Tue", "Kototoi Dango 9:00–17:00, closed Tuesdays"],
    av=A(price="¥150", status="verified", checked="2026-12-17", src=F3, events=[E("Plum festival: write a plum haiku (included)", "2027-02-06", "2027-02-28"), E("Tea ceremony, ¥1,500, 13 seats a sitting", "2027-02-13", "2027-02-14", "Sign up from 10:30")]),
    q="向島百花園", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/6/62/%E6%A2%85%E3%82%92%E3%81%A4%E3%81%84%E3%81%B0%E3%82%80%E3%83%A1%E3%82%B8%E3%83%AD_-_%E5%90%91%E5%B3%B6%E7%99%BE%E8%8A%B1%E5%9C%92%E3%81%A7%E6%92%AE%E5%BD%B1_Pcs34560_IMG11820.jpg/1280px-%E6%A2%85%E3%82%92%E3%81%A4%E3%81%84%E3%81%B0%E3%82%80%E3%83%A1%E3%82%B8%E3%83%AD_-_%E5%90%91%E5%B3%B6%E7%99%BE%E8%8A%B1%E5%9C%92%E3%81%A7%E6%92%AE%E5%BD%B1_Pcs34560_IMG11820.jpg", "Photo: pcs34560, public domain, via Wikimedia Commons"))

for sid, n, area, g, why, al, q in [
    ("tokyo-station", "Tokyo Station", "Tokyo Station", "tokyo-station-which-exit", "Which exit to use, lockers and food: our Tokyo Station guide.", ["Tokyo Station", "Marunouchi", "Yaesu"], "東京駅"),
    ("shinjuku-station", "Shinjuku Station", "Shinjuku", "shinjuku-station-which-exit", "Which exit to use, lockers and food: our Shinjuku Station guide.", ["Shinjuku Station", "Shinjuku"], "新宿駅"),
    ("shibuya-station", "Shibuya Station", "Shibuya", "shibuya-station-which-exit", "Hachiko Exit for the crossing. Which exit, lockers and food: our Shibuya Station guide.", ["Shibuya Station", "Shibuya"], "渋谷駅"),
    ("ueno-station", "Ueno Station", "Ueno", "ueno-station-which-exit", "Which exit to use for the park, the museums and Ameyoko: our Ueno Station guide.", ["Ueno Station", "Ueno"], "上野駅"),
    ("ikebukuro-station", "Ikebukuro Station", "Ikebukuro", "ikebukuro-station-which-exit", "Which exit to use: our Ikebukuro Station guide.", ["Ikebukuro Station", "Ikebukuro"], "池袋駅"),
    ("asakusa-station", "Asakusa Station", "Asakusa", "asakusa-which-station-from-narita", "For Senso-ji, and the SPACIA X to Nikko.", ["Asakusa Station", "Asakusa"], "浅草駅")]:
    add(sid, n, "station", area, g, why, why, "Transit", ["transport"], al=al, av=A("station", src=g), q=q)

# 23 Dec 2026, second sprint run (daily Discover task, winter focus: 4 Tokyo)
add("koishikawa-korakuen", "Koishikawa Korakuen garden (plum, pond and red bridge)", "nature", "Suidobashi", F3,
    "A 17th-century lord's garden beside Tokyo Dome with a pond, a red bridge and a plum corner of about 45 kinds: the calm place to see plum, ¥300.",
    "Koishikawa Korakuen is a 17th-century lord's strolling garden right next to Tokyo Dome, with a pond, a red bridge and a plum corner of about 45 kinds. It has fewer plum trees than the big festival spots, about 150, which is exactly why it's the calm one. There's a free English tour on Saturdays, and the West Gate is 3 minutes from Iidabashi.",
    "About 1 hour", ["nature", "garden", "culture", "quiet", "plan-feb", "photo"], al=["Koishikawa Korakuen", "Koishikawa Kourakuen", "Korakuen garden", "Koishikawa"], season="All year (plum in February)",
    tt="Oedo Line to Iidabashi (Exit C3), 3 min to the West Gate; or JR Suidobashi West Exit, 5 min to the East Gate",
    hl=["Open 9:00–17:00, last entry 16:30; ¥300", "About 150 plum trees of about 45 kinds", "Free English tour on Saturdays at 10:30 and 13:30", "West Gate 3 min from Iidabashi Exit C3; East Gate 5 min from JR Suidobashi West Exit", "2027 plum festival dates not out yet (2026: 7 Feb – 1 Mar)"],
    av=A(hours="9:00–17:00 (last entry 16:30)", price="¥300", status="verified", checked="2026-12-17", src=F3),
    q="小石川後楽園", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/1/1e/%E5%B0%8F%E7%9F%B3%E5%B7%9D%E5%BE%8C%E6%A5%BD%E5%9C%92%E3%83%BC%EF%BC%91.JPG/1280px-%E5%B0%8F%E7%9F%B3%E5%B7%9D%E5%BE%8C%E6%A5%BD%E5%9C%92%E3%83%BC%EF%BC%91.JPG", "Photo: 江戸村のとくぞう (Edomura no Tokuzo), CC BY-SA 3.0, via Wikimedia Commons"))
add("yushima-tenjin", "Yushima Tenjin plum festival (the shrine of learning)", "sight", "Yushima", F3,
    "About 300 plum trees beside the main hall of the shrine where students pray to pass their exams: free, gates 6:00–20:00, lit after dark during the festival.",
    "Yushima Tenjin is Tokyo's shrine of learning, so in February it's full of students praying to pass their exams, with about 300 plum trees right beside the main hall on a small hilltop. During the 2026 plum festival there was drumming on weekends and the trees were lit after dark. It's free and open early to late, and if you want old Tokyo in your plum photos, this is the one.",
    "30–45 min", ["temple", "culture", "free", "plan-feb", "photo", "night"], al=["Yushima Tenjin", "Yushima Tenmangu", "Yushima Shrine", "Yushima plum festival", "Ume Matsuri", "Yushima"], season="Plum festival (2026: 8 Feb – 8 Mar; 2027 not out)",
    tt="Chiyoda Line to Yushima, Exit 3, then about 2 min on foot",
    hl=["Free; gates open 6:00–20:00", "About 300 plum trees beside the main hall", "2026 festival: drumming on weekends, trees lit after dark (2027 dates not out yet)", "Yushima Exit 3, turn right, 2 min to the stone steps; step-free: turn left and go up Kasuga-dori to the big torii", "Small hilltop: weekends feel full"],
    av=A(hours="Gates 6:00–20:00", price="Free", status="verified", checked="2026-12-17", src=F3),
    q="湯島天満宮", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/b/b0/%E6%B9%AF%E5%B3%B6%E5%A4%A9%E6%BB%BF%E5%AE%AE%E6%A2%85%E7%A5%AD%E7%99%BD%E6%A2%85%E5%A4%AA%E9%BC%93_02.jpg/1280px-%E6%B9%AF%E5%B3%B6%E5%A4%A9%E6%BB%BF%E5%AE%AE%E6%A2%85%E7%A5%AD%E7%99%BD%E6%A2%85%E5%A4%AA%E9%BC%93_02.jpg", "Photo: Pbdragonwang, CC BY-SA 4.0, via Wikimedia Commons"))
add("oji-kite-market", "Oji Inari kite market (kites that keep fire away)", "event", "Oji", F3,
    "Buy a kite to 'cut the wind' and keep fire from the house: an old Tokyo custom, sold at Oji Inari Shrine only on February's days of the horse, 8 and 20 February.",
    "In old Tokyo, kites were said to 'cut the wind', so people bought one to keep fire away from the house. Oji Inari Shrine still sells them, but only on the days of the horse in February. It's one small shrine and a busy lane of stalls, 7 minutes on foot from JR Oji, so give it an hour.",
    "About 1 hour", ["culture", "local", "festival", "winter", "plan-feb"], al=["Oji Inari", "Oji Inari Shrine", "Oji Inari kite market", "Tako-ichi", "kite market", "Oji"], season="8 and 20 Feb 2027",
    tt="About 7 min on foot from JR Oji Station North Exit",
    hl=["Monday 8 and Saturday 20 February 2027, 10:00–18:00", "Kites sold only on February's days of the horse", "7 min on foot from JR Oji's North Exit", "One small shrine and a busy lane: give it an hour"],
    av=A("event", open=[["2027-02-08", "2027-02-08"], ["2027-02-20", "2027-02-20"]], outside="closed", hours="10:00–18:00", status="verified", checked="2026-12-17", src=F3),
    q="王子稲荷神社")
add("midtown-ice-rink", "Tokyo Midtown outdoor ice rink (Roppongi)", "experience", "Roppongi", TJ3,
    "Skate on real ice outdoors among Roppongi's towers until 23 February, open to 21:00, skates for hire: an easy winter hour with kids.",
    "Every winter Tokyo Midtown in Roppongi sets up an outdoor rink of real ice in its garden. It stays open into the evening, so you can skate after dark with the towers lit around you, and it's an easy hour with children; skates are for hire. Want something cheaper? GINZA SIX's rooftop rink includes skates, but its surface is plastic, not ice.",
    "About 1 hour", ["kids", "winter", "night", "snowplay"], al=["Tokyo Midtown ice rink", "Tokyo Midtown", "Midtown ice rink", "Midtown skating", "ice skating Tokyo", "ice rink", "GINZA SIX rink"], season="5 Dec 2026 – 23 Feb 2027",
    hl=["To 23 February 2027, 11:00–21:00 (last entry 20:00); closed 1 January", "From 4 January: ¥2,000, skates ¥500 (adults ¥2,300 until 3 January)", "Real ice, outdoors in the Midtown garden", "Cheaper: GINZA SIX rooftop rink to 14 Feb, ¥2,000 with skates, but a plastic surface"],
    av=A("experience", open=[["2026-12-05", "2027-02-23"]], outside="closed", closed=[["2027-01-01", "2027-01-01"]], hours="11:00–21:00 (last entry 20:00)", price="¥2,000 + skates ¥500", status="verified", checked="2026-12-16", src=TJ3, note="Opening date, the 1 January closure and the holiday price from our Tokyo illuminations guide (checked 2026-12)."),
    q="東京ミッドタウン")

# 23 Dec 2026, third sprint run (daily Discover task, winter focus: 4 Tokyo)
TF2 = "tokyo-in-february-2027"
add("hari-kuyo", "Hari-kuyo at Senso-ji: thank-you for old needles (8 Feb)", "event", "Asakusa", TF2,
    "Watch people lay their broken sewing needles to rest in soft tofu at Asakusa's Awashima-do, every 8 February: free, quiet, among plum trees.",
    "Beside Senso-ji's main hall in Asakusa stands a small building called Awashima-do. Every 8 February, people who sew bring their bent and broken needles here and push them into a block of soft tofu: the needle worked hard all its life, so it gets a soft bed at the end. Anyone can watch, it's free, and the plum trees around the hall are usually in flower. In 2027 it falls on a Monday, the same day as Oji's kite market, so you can do both.",
    "30–45 min", ["culture", "temple", "free", "local", "plan-feb", "winter"], al=["Hari-kuyo", "Harikuyo", "Hari Kuyo", "needle memorial", "Awashima-do", "Awashimado"], season="8 Feb (Mon 8 Feb 2027)",
    hl=["Every 8 February; Monday 8 February in 2027", "At Awashima-do, beside Senso-ji's main hall", "Free to watch", "Plum trees around the hall usually in flower", "Same day as the Oji kite market"],
    av=A("event", open=[["2027-02-08", "2027-02-08"]], outside="closed", price="Free", status="verified", checked="2026-12-17", src=TF2, note="Source in our guide: Senso-ji, annual events (Hari-kuyo-e)."),
    q="浅草寺")
SD = "tokyo-snow-day-trips-to-book"
add("yeti", "Snow Town Yeti: sled with Mount Fuji behind you", "family", "Mt Fuji (Shizuoka)", SD,
    "Sled or take a first ski lesson on Mt Fuji's southern slope, with the mountain filling half the sky: a small, easy resort for kids, by bus from Shinjuku.",
    "Yeti sits on the southern slope of Mt Fuji, 1,300–1,450 m up, and the mountain doesn't so much stand in the background as take up half the sky. Children drag plastic sleds up the sled slope and fly down with Fuji over their shoulders, and first-time skiers wobble down the long, gentle main run. It's small, and that's the point: you can see everyone in your group from anywhere. There's no train, so most people come on a bus tour from Tokyo or Shinjuku and pick sledding, a beginner lesson with gear, or a lift pass.",
    "Full day", ["ski", "snowplay", "winter", "kids", "views", "daytrip", "beyond"], al=["Yeti", "Snow Town Yeti", "Fujiyama Snow Resort Yeti", "Yeti ski"], season="Winter (open since late October on machine-made snow)",
    t=150, tt="Yeti's own direct bus from Shinjuku about 2½ hours (Japanese booking), or a bus tour from Tokyo/Shinjuku; otherwise train to Gotemba or Mishima + local bus",
    hl=["Sled slope 9:00–17:00, fine for small children; plastic sleds only", "Main A slope about 1 km, gentle at the top: good for a first lesson", "Bus tours from Shinjuku: sledding, a 2-hour beginner lesson with gear, or gear + lift pass", "Night skiing from 17:00 to 22:00 on most days, but tours leave before that", "On 23 December only the A slope and the sled slope were open"],
    av=A("experience", hours="Sled slope 9:00–17:00 · night skiing to 22:00 most days", status="verified", checked="2026-12-23", src=SD, note="Slopes open on 23 Dec 2026 from the resort's own report: A slope and sled slope; B closed, C due early January, D mid-January."),
    q="スノーパーク イエティ", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/7/75/Snowtown_Yeti.JPG/1280px-Snowtown_Yeti.JPG", "Photo: Ski Mania, public domain, via Wikimedia Commons"))
add("fujiten", "Fujiten snow play + Fuji across Lake Kawaguchi", "family", "Mt Fuji (Yamanashi)", SD,
    "Half snow day, half sightseeing: ski or sled on Fuji's north side at Fujiten, then see the mountain across Lake Kawaguchi from Oishi Park, on one tour from Tokyo.",
    "Fujiten is a ski resort on the north side of Mt Fuji near the Five Lakes, where the summit looks close enough to throw a snowball at. It's the day for a group where not everyone skis: some ski or board, others sled, and small children have their own area with a sled slope reached by a moving walkway. Then the bus drops down to Oishi Park on the shore of Lake Kawaguchi, where Fuji sits across the water. The two are awkward to join by bus in winter, which is why most people do it as a tour from Tokyo.",
    "Full day (tour about 11 hours)", ["snowplay", "ski", "winter", "kids", "views", "daytrip", "beyond"], al=["Fujiten", "Fujiten Snow Resort", "Chibikko Ai Land", "Fujiten ski"], season="Winter (slopes from late December; sled slope from 21 Dec 2026)",
    tt="Bus tour from Tokyo or Shinjuku, about 11 hours with English, Chinese or Korean guiding",
    hl=["Ski, snowboard or sled at Fujiten, then Oishi Park on Lake Kawaguchi", "Kids' area Chibikko Ai Land: sled slope with a 50 m moving walkway, snow play, practice slope (9:00–16:30)", "The operator emails a group-chat link the day before, 15:00–17:00 (check spam)", "Ski slopes not open on 23 December (planned late December); temporary sled slope since 21 December", "Check Fujiten's snow report before booking: if slopes are closed, it's a sledding-and-sightseeing day"],
    av=A("experience", hours="Kids' area 9:00–16:30", status="verified", checked="2026-12-23", src=SD, note="Slope status from Fujiten's own report on 23 Dec 2026."),
    q="ふじてんスノーリゾート", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/6/69/Mt._Fuji_from_Fujiten_Snow_Resort_%281%29_Dec_27%2C_2006.jpg/1280px-Mt._Fuji_from_Fujiten_Snow_Resort_%281%29_Dec_27%2C_2006.jpg", "Photo: Derek Springer, CC BY-SA 2.0, via Wikimedia Commons"))
add("iwappara", "Iwappara: a 634-metre sled run in Niigata snow", "family", "Yuzawa (Niigata)", SD,
    "Ride one of Japan's longest sled runs, 634 metres, at a wide-open Niigata ski resort with views of the Tanigawa mountains: best in January and February.",
    "Iwappara is a wide, open ski resort down the valley from Echigo-Yuzawa, with 20 runs and views across to the Tanigawa mountains. Its 'Sled Land' is one of Japan's longest sled runs at 634 metres, so it's a real snow day for families even if nobody skis. It runs on natural snow, which makes it a January and February place: it opens only once enough snow has fallen. It's easiest as a day tour from Tokyo, because its own shuttle buses start only after opening.",
    "Full day", ["snowplay", "ski", "winter", "kids", "daytrip", "beyond"], al=["Iwappara", "Iwappara Ski Resort", "Sled Land", "Iwappara sled"], season="January – February (natural snow; not open on 23 Dec 2026)",
    tt="Shinkansen to Echigo-Yuzawa (fastest to GALA about 71 min from Tokyo), then about 10 min by bus; or a day tour from Tokyo",
    hl=["'Sled Land': a 634 m sled run, one of Japan's longest", "20 runs, views of the Tanigawa mountains", "About 10 min by bus from Echigo-Yuzawa; shuttles start only once the resort opens", "Natural snow: on 23 December the opening was postponed until there's enough snow", "Don't book a non-refundable trip before the snow report says it's open"],
    av=A("experience", status="partial", checked="2026-12-23", src=SD, note="Opening postponed on 23 Dec 2026 for lack of snow; the resort posts the date on its own site."),
    q="岩原スキー場")

# 23 Dec 2026, fourth sprint run (daily Discover task, winter focus: 4 Tokyo)
TJ2 = "tokyo-in-january-2027"
add("ueno-toshogu-peony", "Ueno Toshogu winter peonies (flowers under straw hats)", "nature", "Ueno", TJ2,
    "See 160 peonies flowering in the middle of winter, each under its own little straw tent, in a small garden at Ueno Toshogu: 1 January – 23 February, inside Ueno Park.",
    "Peonies are a late-spring flower, but at Ueno Toshogu, the gilded shrine inside Ueno Park, gardeners coax about 160 of them, of 40 kinds, into flower in the middle of winter. Each plant sits under its own small straw tent that keeps the frost off, so you walk past rows of big pink, red and white flowers peeping out from the straw. In January yellow wintersweet flowers beside them, and later in the season plum and early cherry join in. It's a small garden for the price, so pair it with the museums in the same park.",
    "30–45 min", ["nature", "garden", "winter", "photo", "temple", "plan-jan", "plan-feb"], al=["Ueno Toshogu", "Ueno Toshogu peony garden", "winter peony", "Fuyu botan", "Toshogu botan-en", "Ueno peonies"], season="1 Jan – 23 Feb 2027",
    hl=["1 January – 23 February 2027, 9:30–16:30 (last entry 16:30)", "Adults (junior high and up) ¥1,000; primary school and under free", "About 160 plants of 40 kinds under straw tents", "January: yellow wintersweet too; late in the season, plum and pink early cherry", "Small for the price: combine with the Tokyo National Museum or the zoo"],
    av=dict(A("event", open=[["2027-01-01", "2027-02-23"]], outside="closed", hours="9:30–16:30 (last entry)", price="¥1,000 · primary school and under free", status="verified", checked="2026-12-23", src=TJ2, note="Dates, hours and fee read on the garden's own page (uenobotanen.com, 45th winter peony notice of 26 Nov 2026) on 23 Dec 2026; the flowers alongside from our Tokyo in January and February guides."), src_url="https://uenobotanen.com/"),
    q="上野東照宮")
TM = "tokyo-markets-tsukiji-ameyoko-togoshi-sunamachi"
add("sunamachi-ginza", "Sunamachi Ginza (¥100 oden on a local shopping street)", "food", "Koto", TM,
    "Eat oden out of a paper cup on a 670 m shopping street where Tokyo buys its dinner: about 180 shops, most snacks around ¥100, and hardly any tourists.",
    "Sunamachi Ginza in Koto City is a 670-metre neighbourhood shopping street with about 180 shops, a bus ride from the nearest train. What it does best is ready-to-eat food: oden simmering in the shop windows, yakitori, tempura and side dishes, most snacks around ¥100. In winter a few pieces of oden in a paper cup are the whole point. It's a working street, so think of it as watching Tokyo buy its dinner rather than a sight; go as the light fades, after Monzen-nakacho or Kiyosumi-Shirakawa on the same side of the river.",
    "1 hour", ["food", "local", "market", "winter", "budget", "street food"], al=["Sunamachi Ginza", "Sunamachi Ginza shopping street", "Sunamachi", "Kitasuna"],
    hl=["About 670 m and 180 shops; most snacks around ¥100", "Shops about 10:00–19:00 (each shop differs); cash", "Toei bus 07 from Toyocho (Tozai Line) or Nishi-ojima (Toei Shinjuku Line) to Kitasuna 2-chome: the street starts by the stop", "Oden in a paper cup is the winter thing to try", "A working street, not a sight: go late afternoon"],
    av=A(hours="About 10:00–19:00 (varies by shop)", price="Snacks around ¥100", status="verified", checked="2026-12-11", src=TM, note="Hours, cash and directions as given by Go Tokyo and Koto City in our Tokyo markets guide."),
    img=("https://upload.wikimedia.org/wikipedia/commons/thumb/a/af/Oden_shop_by_ivva_in_Sunamachi_Ginza%2C_Tokyo.jpg/1280px-Oden_shop_by_ivva_in_Sunamachi_Ginza%2C_Tokyo.jpg", "Photo: ivva, CC BY-SA 2.0, via Wikimedia Commons"))
MN = "monzen-nakacho-market-day"
add("tomioka-antique-market", "Tomioka Hachimangu Sunday antique market", "experience", "Monzen-nakacho", MN,
    "Browse about 140 stalls of old ceramics, kimono, glass and toys along a shrine approach in old Fukagawa, from 6:00 on market Sundays: free, and it goes ahead in light rain.",
    "On most Sundays the approach to Tomioka Hachimangu, the big shrine of old Fukagawa, fills with about 140 antique stalls on both sides. They sell ceramics, kimono, glassware and toys, and old postcards and paper things are popular. Collectors come early: it starts at 6:00. Entry is free and it goes ahead in light rain. Pair it with Fukagawa Fudoson's morning fire ritual next door and a bowl of fukagawa-meshi.",
    "1–2 hours", ["market", "local", "culture", "temple", "free", "shopping", "morning"], al=["Tomioka Hachimangu", "Tomioka Hachiman", "Tomioka antique market", "Fukagawa antique market", "Monzen-nakacho market"], season="Market Sundays (1st except January, 2nd, 4th and 5th)",
    hl=["1st (not in January), 2nd, 4th and 5th Sundays, 6:00–17:00; not when that Sunday is the 15th or 28th", "Next dates: 10, 24 and 31 January 2027", "About 140 stalls: ceramics, kimono, glass, toys, postcards", "Free; held in light rain; dates can change, so check the organiser (Rakuichi Rakuza)", "From Monzen-nakacho Exit 1 (Tozai Line), turn left: about 150 m to the torii"],
    av=A("event", open=[["2026-12-27", "2026-12-27"], ["2027-01-10", "2027-01-10"], ["2027-01-24", "2027-01-24"], ["2027-01-31", "2027-01-31"]], outside="unknown", hours="6:00–17:00", price="Free", status="partial", checked="2026-12-16", src=MN, note="Dates to 31 Jan 2027 from the organiser's rule in our guide; February dates follow the same rule (1st, 2nd, 4th, 5th Sundays, not the 15th or 28th) but check the organiser's listing."),
    q="富岡八幡宮", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/a/a9/Tomioka_Hachiman-gu_201708.jpg/1280px-Tomioka_Hachiman-gu_201708.jpg", "Photo: Tak1701d, CC BY-SA 3.0, via Wikimedia Commons"))
KS = "kiyosumi-shirakawa-what-to-pay-for"
add("fukagawa-edo-museum", "Fukagawa Edo Museum (step into an 1840s Tokyo street)", "sight", "Kiyosumi-Shirakawa", KS,
    "Walk into a life-size copy of this neighbourhood as it was around 1840: take your shoes off in the tenement houses and climb past the fire lookout, for about ¥400.",
    "Inside the Fukagawa Edo Museum is a life-size copy of this exact neighbourhood around 1840: shops, a fire lookout and the narrow tenement houses where ordinary people lived. You can step into the rooms, take your shoes off and photograph everything, and volunteer guides, some of them English speakers, explain what you're looking at. It feels like a film set, it's warm and dry on a cold day, and it costs less than a coffee. It's three minutes from Kiyosumi-shirakawa Station, so pair it with Kiyosumi Gardens.",
    "1 hour", ["museum", "history", "indoor", "rainy", "kids", "culture", "budget", "photo"], al=["Fukagawa Edo Museum", "Koto City Fukagawa Edo Museum", "Fukagawa Edo Shiryokan", "Edo museum Kiyosumi"],
    hl=["About ¥400", "9:30–17:00 (last entry 16:30)", "Closed 2nd and 4th Mondays and at New Year", "Volunteer guides, some English-speaking", "About 3 min from Kiyosumi-shirakawa Exit A3"],
    av=A(hours="9:30–17:00 (last entry 16:30)", price="About ¥400", status="partial", checked="2026-11-23", src=KS, note="Closed only on the 2nd and 4th Mondays (other Mondays open) and at New Year; exact New Year dates aren't in our guide."),
    q="深川江戸資料館", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/3/3d/Fukagawa_Edo_Museum_on_the_30th_of_october_2010_-_02.jpg/1280px-Fukagawa_Edo_Museum_on_the_30th_of_october_2010_-_02.jpg", "Photo: Lionel Allorge, CC BY-SA 3.0, via Wikimedia Commons"))

# 23 Dec 2026, fifth sprint run (daily Discover task, winter focus: Tokyo)
add("ghibli-museum", "Ghibli Museum, Mitaka", "sight", "Mitaka", "tokyo-with-kids-winter-indoor-days",
    "Wander a maze-like museum with no set route, built around how animation comes to life, and watch an original short film you can only see here.",
    "The Ghibli Museum is in Mitaka, on Tokyo's west side, a building designed like a maze with no fixed path through it. Its rooms show new ways of looking at animation, and its small cinema plays original short films. It's indoors, so it's a good cold- or rainy-day plan, and a favourite with families. The catch is the ticket: you can only go with an advance reservation, and nothing is sold at the door.",
    "2–3 hours", ["museum", "indoor", "rainy", "kids", "culture"], al=["Ghibli Museum", "Ghibli Museum Mitaka", "Studio Ghibli Museum", "Mitaka no Mori Ghibli Museum"],
    hl=["Advance reservation only: no tickets sold at the museum", "General admission ¥1,000", "10:00–18:00; closed Tuesdays and at New Year (sometimes for longer periods)", "About 15 min on foot from JR Mitaka Station"],
    av=dict(A(weekly=[[2, None, None]], hours="10:00–18:00", price="¥1,000 (general)", reserve="required", rnote="Advance reservation only; no tickets at the museum.", status="verified", checked="2026-12-23", src="tokyo-with-kids-winter-indoor-days",
         note="Hours, price, ticket rule and access read on the Tokyo Convention & Visitors Bureau page (gotokyo.org) on 23 Dec 2026; it says hours change by season and the museum sometimes closes for long periods."), src_url="https://www.gotokyo.org/en/spot/60/index.html"),
    q="三鷹の森ジブリ美術館")
add("shimokitazawa-tengu", "Shimokitazawa Tengu Matsuri (long-nosed goblins throw beans)", "event", "Shimokitazawa", "tokyo-in-february-2027",
    "Watch long-nosed tengu goblins parade through Shimokitazawa's shopping streets throwing lucky beans: Tokyo's most playful Setsubun, a few days early.",
    "Setsubun, the bean-throwing festival that chases out bad luck at the start of spring, is done in Shimokitazawa by tengu, the long-nosed mountain goblins said to bring good fortune and business. Big tengu and crow-billed tengu walk through the shopping district scattering beans, and the parade goes ahead in light rain. Shimokitazawa itself, with its second-hand shops and small bars, is worth the afternoon anyway.",
    "1–2 hours", ["festival", "culture", "local", "winter"], al=["Tengu Matsuri", "Shimokitazawa Tengu Festival", "Tengu Festival", "Shimokitazawa Setsubun"], season="29–31 Jan 2027",
    hl=["Parade Saturday 30 January 2027, 14:00–15:30, from the station's East Exit", "29 January 20:00: crow-billed tengu visit the restaurants scattering beans", "31 January 13:00: bean guessing game and stamp rally (300 people, first come)", "Goes ahead in light rain", "Shimokitazawa Station, Odakyu and Inokashira lines, 7 min from Shinjuku"],
    av=dict(A("event", open=[["2027-01-29", "2027-01-31"]], outside="closed", hours="Parade 30 Jan 14:00–15:30", status="verified", checked="2026-12-23", src="tokyo-in-february-2027",
         events=[E("Tenkaichi Tengu Parade", "2027-01-30", "2027-01-30", "14:00–15:30 from the East Exit")], note="Programme read on the Tokyo Convention & Visitors Bureau page (gotokyo.org) on 23 Dec 2026; the parade time also in our Tokyo in February guide."), src_url="https://www.gotokyo.org/en/spot/ev120/index.html"),
    q="下北沢駅")
YC = "yokohama-chinatown-dinner-from-tokyo"
add("yokohama-osanbashi", "Yokohama by night: Osanbashi Pier and Chinatown", "sight", "Yokohama", YC,
    "Walk the wave-shaped wooden roof of Osanbashi Pier as Yokohama's skyline lights up, then follow the harbour into Chinatown for dinner: an easy evening out of Tokyo.",
    "Osanbashi Pier's rooftop is a wooden deck shaped like a whale's back, open 24 hours and free, with a 360-degree view of the Minato Mirai skyline and the Bay Bridge. In winter the sun sets early, so if you arrive around 17:30 the city is already lit. From the pier you walk along Yamashita Park and turn inland into Chinatown for a big round-table dinner. Trains from Shibuya, Shinjuku-sanchome and Ikebukuro run straight through to Chinatown, so there's no change on the way home.",
    "Evening (3–4 hours)", ["views", "night", "free", "food", "romantic", "daytrip", "beyond", "photo"], al=["Osanbashi Pier", "Osanbashi", "Osanbashi rooftop", "Yokohama Chinatown", "Chinatown Yokohama", "Minato Mirai night view", "Yamashita Park", "kujira no senaka"],
    t=40, tt="Tokyo Station → Ishikawacho about 40 min, change at Yokohama (¥616); Shibuya → Motomachi-Chukagai 37 min direct (¥533)",
    hl=["Pier rooftop open 24 hours, free, 360° view of Minato Mirai and the Bay Bridge", "About 7 min from Nihon-odori Station, one stop before Chinatown", "Leave Tokyo by about 17:30, sit down to dinner by 19:00", "Kitchens stop at about 21:00", "Last direct train to Shibuya 22:51 (checked for a weekday)"],
    av=A(hours="Pier rooftop open 24 hours", price="Free (pier)", status="verified", checked="2026-12-07", src=YC, note="Pier, trains and timings from our Yokohama Chinatown dinner guide (train times from a weekday search)."),
    q="大さん橋", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/9/95/The_night_view_of_Minato_Mirai_21.jpg/1280px-The_night_view_of_Minato_Mirai_21.jpg", "Photo: Kakidai, CC BY-SA 4.0, via Wikimedia Commons"))
TD = "tokyo-disney-hotel-night-before-or-after"
add("tokyo-disneyland", "Tokyo Disneyland (and the Mickey-window monorail)", "experience", "Maihama", TD,
    "A full family day at Tokyo Disneyland, 15 minutes from Tokyo Station, finishing with the monorail with Mickey-shaped windows: tickets are dated, so pick your day early.",
    "Tokyo Disneyland is at Maihama on Tokyo Bay, about 15 minutes by train from Tokyo Station. It's a whole day: on the date we checked the park was open 9:00–21:00. Tickets are for a fixed date and the price changes by day, so lock in your day before you travel. Staying at one of the six Disney hotels gets you in 15 minutes early through Happy Entry, on every day except the day you check in. The Disney Resort Line monorail, with Mickey-shaped windows, loops the resort's four stations.",
    "Full day", ["theme park", "kids", "family", "night"], al=["Tokyo Disneyland", "Tokyo Disney Resort", "Disneyland Tokyo", "TDL", "Maihama", "Disney Resort Line", "Happy Entry"],
    t=15, tt="JR Keiyo Line Tokyo → Maihama, about 15 min",
    hl=["About 15 min by train from Tokyo Station (40 from Shinjuku)", "Dated tickets; a 1-Day Passport was ¥10,900 for an adult on the date we checked, and prices change by day", "Park open 9:00–21:00 on the date we checked; hours change by day", "Disney hotel guests: Happy Entry 15 min early, not on check-in day", "Disney Resort Line loops 4 stations in about 13 min (¥300, child ¥150, last train 23:30)"],
    av=A("experience", hours="Changes by date (9:00–21:00 on the day we checked)", price="1-Day Passport from about ¥10,900 (adult, varies by date)", reserve="recommended", rnote="Tickets are for a fixed date; book your day ahead.", status="verified", checked="2026-11-23", src=TD, note="From the Tokyo Disney Resort official pages as read for our hotel guide (park day Thu 17 Dec 2026)."),
    q="東京ディズニーランド", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/5/5b/Tokyo_Disneyland_resort_Monorail.jpg/1280px-Tokyo_Disneyland_resort_Monorail.jpg", "Photo: Paul Synnott, CC BY 2.0, via Wikimedia Commons"))

# 23 Dec 2026, sixth sprint run (daily Discover task, winter focus: Tokyo)
add("kanda-myojin", "Kanda Myojin and hot amazake at Amanoya", "sight", "Ochanomizu", "tokyo-in-january-2027",
    "Visit the shrine where Tokyo's companies pray for a good year, then warm up next door with a cup of thick, sweet amazake made the same way since 1846.",
    "Kanda Myojin is the shrine where Tokyo's companies come to pray for a good year when work starts again in early January, so the grounds fill with office workers in suits. Beside its gate is Amanoya, a tea room that has made amazake since 1846: a hot, thick, sweet rice drink with no alcohol and no added sugar, made with rice malt grown in a cellar 6 metres underground. It's a 5-minute walk from JR Ochanomizu, and the tea room opens at 10:00 and closes early, so it's a morning or afternoon stop.",
    "1 hour", ["temple", "food", "culture", "newyear", "winter"], al=["Kanda Myojin", "Kanda Shrine", "Kanda Myojin Shrine", "Amanoya", "Amanoya amazake"],
    hl=["The shrine where companies pray for a good year when work restarts in early January", "Amanoya amazake: hot, thick, no alcohol, no added sugar, made since 1846", "Tea room opens at 10:00 and closes early", "About 5 min on foot from JR Ochanomizu"],
    av=A(status="partial", checked="2026-12-16", src="tokyo-in-january-2027", note="From our Tokyo in January 2027 guide (checked 16 Dec 2026). Amanoya's closing time isn't in our guide."),
    q="神田明神", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/7/79/Amanoya5.jpg/1280px-Amanoya5.jpg", "Photo: 江戸村のとくぞう (Edomura no Tokuzo), CC BY-SA 4.0, via Wikimedia Commons"))
IK = "ikebukuro-station-which-exit"
add("harry-potter-studio", "Warner Bros. Studio Tour Tokyo – The Making of Harry Potter", "experience", "Toshimaen", IK,
    "Walk down Diagon Alley, into the Great Hall and the Ministry of Magic, built by the people who made the films: a whole indoor half-day for Harry Potter fans.",
    "The Studio Tour in Nerima is a walk-through behind the scenes of the Harry Potter and Fantastic Beasts films, with sets and props made by people who worked on them. You walk Diagon Alley, rebuilt with the original set-building techniques, from Ollivander's to Gringotts, then the Great Hall, the Forbidden Forest and a Ministry of Magic set that only Tokyo has. There's a green-screen broomstick ride for photos, a Butterbeer bar and a Platform 9 3/4 set. It's all indoors, so it's a strong rainy- or cold-day plan; allow four hours or more.",
    "Half day", ["indoor", "rainy", "kids", "family", "culture", "photo"], al=["Harry Potter Studio Tour", "Warner Bros. Studio Tour Tokyo", "Making of Harry Potter", "Harry Potter Tokyo", "Studio Tour Tokyo", "Toshimaen"],
    tt="Ikebukuro → Toshimaen on the Seibu line, about 15 min (or Toei Oedo Line to Toshimaen)",
    hl=["Tickets online only, from the official site, for a timed entry; nothing sold at the door", "Tickets are non-refundable and there's no re-entry once you're in", "Hours and closed days change through the year: check the official calendar", "Allow 4 hours or more", "Toshimaen Station (Seibu or Toei Oedo line); from Ikebukuro about 15 min"],
    av=dict(A("experience", reserve="required", rnote="Timed tickets online, from the official site only.", status="partial", checked="2026-12-23", src=IK, note="Sets, ticket rules and access read on the Tokyo Convention & Visitors Bureau page (gotokyo.org) on 23 Dec 2026; the 15-minute Seibu ride from our Ikebukuro exit guide. Hours and prices change through the year, so they aren't listed here."), src_url="https://www.gotokyo.org/en/spot/1854/index.html"),
    q="ワーナー ブラザース スタジオツアー東京")
TJ = "tokyo-in-january-2027"
add("hokusai-museum", "Sumida Hokusai Museum (the Great Wave's artist, in his home town)", "sight", "Ryogoku", TJ,
    "See Hokusai's prints and paintings in the Tokyo district where he was born and lived, in a building by Sejima Kazuyo, with touch-screen replicas that explain them.",
    "The Sumida Hokusai Museum is dedicated to Katsushika Hokusai, the woodblock artist of the Great Wave, in Sumida, where he was born and spent most of his life. It shows works by Hokusai and his pupils, and a study room with full-size replicas and touch panels in several languages explains how the prints were made and what they show. Special exhibitions of original works change through the year. The building, by the architect Sejima Kazuyo, is worth a look in itself, and it's a short walk from Ryogoku, so it pairs well with the sumo district.",
    "1–1.5 hours", ["museum", "art", "culture", "indoor", "rainy"], al=["Sumida Hokusai Museum", "Hokusai Museum", "Hokusai Museum Tokyo", "Hokusai"],
    hl=["9:30–17:30, last entry 17:00", "Closed Mondays (the next weekday if Monday is a holiday) and 27 Dec – 1 Jan; open 2, 3 and 11 Jan 2027", "Study room ¥400 (students and 65+ ¥300, junior high and under free); special exhibitions priced separately", "Cards and QR payments accepted", "About 5 min on foot from Ryogoku Station (Oedo Line), 9 min from JR Ryogoku"],
    av=dict(A(closed=[["2026-12-27", "2027-01-01"]], weekly=[[1, None, None]], hours="9:30–17:30 (last entry 17:00)", price="From ¥400 (by exhibition)", status="verified", checked="2026-12-23", src=TJ, note="Hours, closing days and fees read on the museum's own visitor page (hokusai-museum.jp) on 23 Dec 2026; contents and walking times from the Tokyo Convention & Visitors Bureau page (gotokyo.org) the same day. Open Monday 11 Jan 2027 (a holiday)."), src_url="https://hokusai-museum.jp/modules/Page/pages/view/1111"),
    q="すみだ北斎美術館")
add("shibamata", "Shibamata Taishakuten (carved temple in old Tokyo)", "sight", "Shibamata", TJ,
    "Ride out to Shibamata, an old-Tokyo neighbourhood, to a temple whose walls are covered in wooden carvings of the Buddha's teachings, then sit in a tatami room by its garden.",
    "Shibamata Taishakuten is a temple founded in 1629 at the end of the main street of Shibamata, a low-rise neighbourhood on Tokyo's eastern edge. Its carved Nitenmon gate dates from 1896, and the walls of the inner sanctuary are covered, on two levels, with wooden panels of scenes from the Buddha's life and teachings, carved between 1915 and 1929 and now kept behind glass. A covered, raised walkway leads round classical Japanese gardens, and you can have a hot drink in a tatami room first. It feels a long way from central Tokyo, but it's a 3-minute walk from the station.",
    "1–2 hours", ["temple", "culture", "local", "history", "photo"], al=["Shibamata Taishakuten", "Taishakuten", "Daikyoji", "Shibamata"],
    hl=["Carvings gallery and garden ¥400, cash; shoes off inside", "9:00–17:00 weekdays, 9:00–18:00 weekends and holidays", "Carved panels from 1915–1929 on two levels, behind glass", "Carved Nitenmon gate (1896) at the end of the main shopping street", "About 3 min on foot from Keisei Shibamata Station"],
    av=dict(A(hours="9:00–17:00 (weekends and holidays to 18:00)", price="¥400 (carvings and garden)", status="verified", checked="2026-12-23", src=TJ, note="History, carvings, garden, hours, price and access read on the Tokyo Convention & Visitors Bureau page (gotokyo.org) on 23 Dec 2026."), src_url="https://www.gotokyo.org/en/spot/11/index.html"),
    q="柴又帝釈天")

# 23 Dec 2026, seventh sprint run (daily Discover task, winter focus: Tokyo)
TP = "teamlab-planets-or-borderless"
add("toyosu-market", "Toyosu Market (Tokyo's tuna auction from above)", "experience", "Toyosu", TP,
    "Look down on Tokyo's tuna auction from the market's viewing corridors, then browse the knife and dried-food shops and finish on the rooftop garden over the bay.",
    "Toyosu Market is Tokyo's main wholesale fish market, and visitors can walk its observation corridors, restaurants and shops. From the corridors in the Fisheries Wholesale Market Building you watch the tuna auction below; the auction observation deck needs a reservation ahead. There are 38 restaurants across the market buildings, about 70 shops in Uogashi Yokocho selling ingredients, dried foods, seasonings and knives, and a grassy rooftop garden with views of Rainbow Bridge and Tokyo Tower. It opens at 5:00 and closes on Wednesdays, Sundays and holidays, and it's close to teamLab Planets.",
    "2 hours", ["market", "food", "culture", "local", "views"], al=["Toyosu Market", "Toyosu Fish Market", "Toyosu tuna auction", "Uogashi Yokocho", "Toyosu Shijo"],
    hl=["Free to visit; 5:00–17:00 (varies by building and shop)", "Closed Wednesdays, Sundays, holidays and some other market days", "Tuna auction seen from the observation corridors; the observation deck needs an advance reservation", "38 restaurants; about 70 shops in Uogashi Yokocho (knives, dried foods, seasonings)", "About 3 min on foot from Shijo-mae Station (Yurikamome)"],
    av=dict(A(weekly=[[3, None, None], [0, None, None]], hours="5:00–17:00 (varies by building)", price="Free", status="verified", checked="2026-12-23", src=TP, note="Visiting, auction viewing, closing days, shops and access read on the Tokyo Convention & Visitors Bureau page (gotokyo.org) on 23 Dec 2026. It also closes on some extra market days: check the market calendar."), src_url="https://www.gotokyo.org/en/spot/1743/index.html"),
    q="豊洲市場")
add("hamarikyu", "Hama-rikyu Gardens (matcha on a tidal pond)", "sight", "Shiodome", TJ,
    "Drink matcha in a teahouse that seems to float on a seawater pond, in an Edo-period garden between Tokyo's towers.",
    "Hama-rikyu Gardens is a garden from the Edo period (1603–1867), and the only Edo garden whose pond takes in seawater: the Tide Inlet Pond rises and falls with the tide, so the garden keeps changing through the day. In the middle of the pond stands Nakajima teahouse, built to look as if it floats on the water, where you can have matcha all year. Once a shogun's retreat and later an imperial villa, it's now a public garden a few minutes on foot from Shiodome, and its plum trees flower in late winter.",
    "1–1.5 hours", ["garden", "culture", "history", "photo", "nature"], al=["Hama-rikyu Gardens", "Hamarikyu", "Hamarikyu Gardens", "Hama Rikyu", "Nakajima teahouse", "Nakajima no Ochaya"],
    hl=["¥300; cash, cards, UnionPay and Alipay accepted", "9:00–17:00, last entry 16:30", "Closed 29 December – 1 January", "Matcha at Nakajima teahouse in the middle of the tidal pond, all year", "About 7 min on foot from Shiodome Station (Oedo Line or Yurikamome)"],
    av=dict(A(closed=[["2026-12-29", "2027-01-01"]], hours="9:00–17:00 (last entry 16:30)", price="¥300", status="verified", checked="2026-12-23", src=TJ, note="History, pond, teahouse, hours, price and access read on the Tokyo Convention & Visitors Bureau page (gotokyo.org) on 23 Dec 2026; closing days 29 December to 1 January from the garden's own page, as read for our Tokyo water bus guide. Hours can vary by season."), src_url="https://www.gotokyo.org/en/spot/20/index.html"),
    q="浜離宮恩賜庭園")
TW = "tokyo-winter-illuminations-2026"
add("spa-laqua", "Spa LaQua (hot-spring baths in Tokyo Dome City)", "onsen", "Korakuen", TW,
    "Soak in hot-spring water from 1,700 m under Tokyo Dome City, with outdoor baths and saunas, open until the next morning, a minute from the station.",
    "Spa LaQua is a big day spa on the 5th and 6th floors of the LaQua building at Tokyo Dome City, filled with natural hot-spring water from 1,700 m underground. There are indoor and outdoor baths, saunas, the Healing Baden bedrock baths (extra charge), relaxation rooms and restaurants; you get a wristband at reception, change into the spa's loungewear and charge everything to the band. It opens at 11:00 and runs until 9:00 the next morning, so it fits after the Tokyo Dome City lights. Bathing is nude, children under 6 aren't admitted, and people with tattoos can't enter.",
    "2–3 hours", ["onsen", "relax", "indoor", "rainy", "night", "winter"], al=["Spa LaQua", "LaQua", "LaQua spa", "Tokyo Dome Natural Hot Spring", "Tokyo Dome City onsen"],
    hl=["Adults from ¥3,500 (price changes by date); from 19:00 from ¥2,500", "11:00 to 9:00 the next morning; baths close 8:30, last entry 8:00", "Towels and loungewear included; Healing Baden ¥1,100 extra (18 and over)", "No children under 6; 6–17 with a guardian and out by 18:00; no tattoos", "About 1 min on foot from Korakuen Station (Marunouchi and Namboku lines)"],
    av=dict(A(hours="11:00 – 9:00 next morning (last entry 8:00)", price="Adults from ¥3,500 (by date)", status="verified", checked="2026-12-23", src=TW, note="Hours, prices, age rules and what's included read on the spa's own price page (tokyo-dome.co.jp) on 23 Dec 2026; hot-spring depth, floors, tattoo rule and access from the Tokyo Convention & Visitors Bureau page (gotokyo.org) the same day. Staying between 1:00 and 6:00 costs ¥2,500 extra; prices are highest 26–31 Dec."), src_url="https://www.tokyo-dome.co.jp/spa/schedule-price"),
    q="スパ ラクーア")
add("sunshine-aquarium", "Sunshine Aquarium (penguins swimming over your head)", "family", "Ikebukuro", IK,
    "Watch sea lions and penguins swim above you against the sky in a rooftop aquarium over Ikebukuro, with one of Japan's largest jellyfish tanks inside.",
    "Sunshine Aquarium sits on the roof of a nine-storey building in Sunshine City, taking up its top three floors with about 70 tanks and 23,000 creatures from 550 species. In the Sunshine Aqua Ring you look up at sea lions and penguins swimming over your head, there's a 240-ton Sunshine Lagoon tank, and the jellyfish tank is 14 m across, one of the largest in Japan. It's open every day, a walk from Ikebukuro Station, so it's an easy family plan for a cold afternoon.",
    "2 hours", ["aquarium", "kids", "family", "indoor", "rainy", "animals"], al=["Sunshine Aquarium", "Sunshine City aquarium", "Ikebukuro aquarium", "Sunshine Aqua Ring"],
    tt="JR Ikebukuro: Central 1 gate → Exit 35 (3 min), then about 8 min on foot to Sunshine City",
    hl=["Adults ¥2,600–3,200, by season and date", "Open every day; hours change by season, last entry 1 hour before closing", "Sea lions and penguins swimming overhead in the rooftop Aqua Ring", "Jellyfish tank 14 m across, one of Japan's largest", "About 5 min on foot from Higashi-ikebukuro (Yurakucho Line, Exits 6–7)"],
    av=dict(A(price="Adults ¥2,600–3,200 (by date)", status="verified", checked="2026-12-23", src=IK, note="Contents, prices, opening and access read on the Tokyo Convention & Visitors Bureau page (gotokyo.org) on 23 Dec 2026; the walk from JR Ikebukuro is from our Ikebukuro exit guide. Hours change by season: check the aquarium's own site."), src_url="https://www.gotokyo.org/en/spot/32/index.html"),
    q="サンシャイン水族館", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/9/9b/Penguin_fly_in_the_sky_Sunshine_Aquarium_1.jpg/1280px-Penguin_fly_in_the_sky_Sunshine_Aquarium_1.jpg", "Photo: Totti, CC BY-SA 4.0, via Wikimedia Commons"))

# 23 Dec 2026, eighth sprint run (daily Discover task, winter focus: Tokyo)
WS = "tokyo-where-to-stay-first-trip"
add("kappabashi", "Kappabashi kitchen street (knives and plastic food)", "town", "Asakusa", WS,
    "Browse 800 m of shops that supply Tokyo's restaurants: chefs' knives, lacquerware, noren curtains and the plastic food you see in every window.",
    "Kappabashi Dougu Street is an 800 m street of about 170 shops that supply Tokyo's restaurants, in Nishi-Asakusa. You'll find chefs' knives, lacquerware, noren curtains and the plastic food samples you see in restaurant windows all over Japan, and some sample shops run hands-on workshops by reservation. People come for the range rather than low prices. Most shops open roughly 10:00–17:00 Monday to Saturday and more than half close on Sundays, so go on a weekday. It's about 5 minutes on foot from Tawaramachi on the Ginza line.",
    "About 1 hour", ["shopping", "culture", "local", "rainy"], al=["Kappabashi", "Kappabashi Dougu Street", "Kappabashi Kitchen Town", "Kitchen Town", "Kappabashi Dogugai", "plastic food street"],
    hl=["About 170 shops along 800 m", "Chefs' knives, lacquerware, noren curtains, plastic food samples", "Most shops about 10:00–17:00 Mon–Sat; more than half close on Sundays", "Some sample shops run hands-on workshops (reservation)", "About 5 min on foot from Tawaramachi (Ginza line)"],
    av=A(weekly=[[0, None, None]], hours="Most shops about 10:00–17:00 Mon–Sat", price="Free to browse", status="partial", checked="2026-11-23", src=WS, note="From our Tokyo where-to-stay guide (checked 23 Nov 2026; sources GO TOKYO, LIVE JAPAN, GLTJP, NAVITIME). Each shop keeps its own hours; some open on Sundays."),
    q="かっぱ橋道具街")
add("cupnoodles-yokohama", "CUPNOODLES MUSEUM YOKOHAMA (design your own cup)", "family", "Yokohama", YC,
    "Design your own Cup Noodles cup and pick its soup and toppings, or make Chicken Ramen by hand, at a hands-on museum by Yokohama's harbour.",
    "The CUPNOODLES MUSEUM YOKOHAMA in Minato Mirai is a hands-on museum about instant noodles and the ideas behind them. At My CUPNOODLES Factory you draw your own cup, then choose the soup and toppings for a one-of-a-kind Cup Noodles; at the Chicken Ramen Factory you make Chicken Ramen by hand; and NOODLE BAZAAR, styled like an Asian night market, serves noodles from around the world. Entry is ¥500 for adults and free for high school students and younger. It's about 8 minutes on foot from Minatomirai or Bashamichi Station, and it pairs well with Chinatown in the evening.",
    "1.5–2 hours", ["kids", "family", "indoor", "rainy", "food", "daytrip"], al=["Cup Noodles Museum Yokohama", "CUPNOODLES MUSEUM YOKOHAMA", "Cupnoodles Museum", "My CUPNOODLES Factory", "Chicken Ramen Factory", "Momofuku Ando Museum Yokohama"],
    hl=["Adults (university and up) ¥500; high school and younger free", "10:00–18:00, last admission 17:00", "Closed Tuesdays (the next day if Tuesday is a holiday) and over New Year", "My CUPNOODLES Factory, Chicken Ramen Factory, NOODLE BAZAAR", "About 8 min on foot from Minatomirai or Bashamichi (Minatomirai Line), 12 min from Sakuragicho"],
    av=dict(A(weekly=[[2, None, None]], hours="10:00–18:00 (last admission 17:00)", price="Adults ¥500", status="verified", checked="2026-12-23", src=YC, note="Contents, hours, price, closing days and access read on the Kanagawa Prefectural Tourist Association page (kanagawa-kankou.or.jp) on 23 Dec 2026. Workshop prices and booking rules aren't listed there; check the museum's own site."), src_url="https://kanagawa-kankou.or.jp/spot/284"),
    q="カップヌードルミュージアム 横浜")
TWI = "tokyo-winter-illuminations-2026"
add("ashikaga-lights", "Ashikaga Flower Park winter illumination (over five million lights)", "nature", "Ashikaga", TWI,
    "Walk through a flower park lit with more than five million lights, from Christmas trees to a new year show, a bullet-train day trip from Tokyo.",
    "Ashikaga Flower Park in Tochigi becomes a huge light show in the cold months: more than five million lights, switched on from around 16:30 each afternoon between mid-October and mid-February. The show changes through the season, with a Christmas Fantasy from late November and a New Year Illumination from New Year's Day, and includes a lit rose garden and reflections on the water. From Tokyo it's the Tohoku Shinkansen to Oyama, about 40 minutes, then the JR Ryomo Line to Ashikaga Flower Park Station, 3 minutes on foot from the gate.",
    "2–3 hours", ["illumination", "night", "winter", "photo", "daytrip", "romantic"], al=["Ashikaga Flower Park", "Ashikaga Flower Park illumination", "Flower Fantasy", "Garden of Illuminated Flowers", "Ashikaga illumination"], season="Mid-Oct – mid-Feb",
    tt="JR Tokyo → Oyama about 40 min (Tohoku Shinkansen), then the JR Ryomo Line to Ashikaga Flower Park Station",
    hl=["Over five million lights", "Mid-October to mid-February, lit from around 16:30", "Christmas Fantasy from late November; New Year Illumination from 1 January", "3 min on foot from JR Ashikaga Flower Park Station", "Tokyo → Oyama about 40 min by Tohoku Shinkansen, then the Ryomo Line west"],
    av=dict(A(hours="Lit from about 16:30", status="partial", checked="2026-12-23", src=TWI, note="Season, light-up time, shows and access read on the Japan National Tourism Organization page (japan.travel) on 23 Dec 2026; Tobu Railway's page (8 Dec 2026) adds the 25th-anniversary 21 m tree. Ticket prices and exact end date aren't listed there: check the park's own site."), src_url="https://www.japan.travel/en/spot/1474/"),
    q="あしかがフラワーパーク")
add("edo-tokyo-open-air", "Edo-Tokyo Open Air Architectural Museum (walk into old Tokyo houses)", "sight", "Koganei", TJ,
    "Step inside 30 rescued buildings, from thatched farmhouses to old Tokyo shops and bathhouses, spread over a park in western Tokyo.",
    "The Edo-Tokyo Open Air Architectural Museum, set up by the Tokyo Metropolitan Government in 1993, is a seven-hectare site in Koganei Park where 30 buildings from the Edo period to the mid-20th century were moved and restored: thatched farmhouses, town residences and shops. You walk between them through the park, a quiet way to see how Tokyo used to live. In winter it's open 9:30–16:30, and entry is ¥400. From JR Musashi-Koganei take a Seibu bus to Koganei Koen-Nishiguchi, then walk about 5 minutes.",
    "2–3 hours", ["history", "culture", "museum", "walk", "photo"], al=["Edo-Tokyo Open Air Architectural Museum", "Edo-Tokyo Open Air Museum", "Edo Tokyo Tatemono-en", "Tatemonoen", "Koganei Park museum"],
    tt="JR Chuo Line to Musashi-Koganei, then a Seibu bus from the North Exit to Koganei Koen-Nishiguchi (2nd or 3rd stop)",
    hl=["¥400; cash and major cards", "October–March 9:30–16:30, April–September 9:30–17:30; last entry 30 min before closing", "Closed Mondays (the next weekday if Monday is a holiday) and over New Year", "30 restored buildings on seven hectares, Edo period to the mid-20th century", "Seibu bus from Musashi-Koganei North Exit to Koganei Koen-Nishiguchi, then about 5 min on foot"],
    av=dict(A(weekly=[[1, None, None]], hours="9:30–16:30 (October–March)", price="¥400", status="verified", checked="2026-12-23", src=TJ, note="Buildings, hours by season, closing days and access read on the museum operator's page (rekibun.or.jp) on 23 Dec 2026; price and payment on the Tokyo Convention & Visitors Bureau page (gotokyo.org) the same day."), src_url="https://www.rekibun.or.jp/en/museum/m03"),
    q="江戸東京たてもの園")

# 24 Dec 2026, first run of the day (daily Discover task, winter focus: Tokyo). Facts from official pages read 24 Dec (src_url) or our guides.
SM = "sensoji-morning-or-evening"
add("hanayashiki", "Asakusa Hanayashiki (Japan's oldest amusement park)", "family", "Asakusa", SM,
    "Ride an old-school roller coaster in a small Asakusa amusement park that has been running since the 1870s: Japan's oldest.",
    "Hanayashiki began as a flower garden in the late Edo period, added its first amusements in 1872 and is today Japan's oldest operating amusement park, in Asakusa. It's small and gently retro: an old-school roller coaster, a haunted house, and slow rides for young children such as the Kiddy Taxi and the Sky Ship. It's an easy add-on to a morning at Senso-ji with children, and it has lifts, baby-changing rooms and a nursing room.",
    "1–2 hours", ["kids", "family", "retro", "culture"], al=["Asakusa Hanayashiki", "Hanayashiki", "Hanayashiki amusement park", "Japan's oldest amusement park"],
    hl=["Opened its first amusements in 1872: Japan's oldest operating amusement park", "Admission ¥1,600 (rides are extra)", "10:00–18:00, last entry 30 min before closing; hours vary by season", "Old-style roller coaster, haunted house, gentle rides for small children", "About 3 min from Asakusa Station (Tsukuba Express, Exit A)"],
    av=dict(A(hours="10:00–18:00 (hours vary by season)", price="Admission ¥1,600", status="partial", checked="2026-12-24", src=SM, note="History, rides, admission, hours and access read on Tokyo's official travel site (gotokyo.org) on 24 Dec 2026. Ride tickets are extra and their prices aren't listed there; the park may close for maintenance, so check its calendar."), src_url="https://www.gotokyo.org/en/spot/245/index.html"),
    q="浅草花やしき")
HD3 = "tokyo-half-day-kamakura-yokohama-kawagoe-odaiba"
add("nihon-minkaen", "Nihon Minka-en (old Japanese houses in an open-air museum)", "sight", "Kawasaki", HD3,
    "Wander among 25 traditional Japanese houses, a watermill and a kabuki stage in an open-air museum, 22 minutes from Shinjuku by express.",
    "Nihon Minka-en is a city-run open-air folk museum in the north of Kawasaki, by the Ikuta Ryokuchi park, with 25 structures: traditional Japanese houses, a watermill and a kabuki stage. Old country houses like these are hard to find in central Tokyo, and a visit takes about an hour or two, so it works as a half day out of the city: the express from Shinjuku to Mukogaoka-yuen takes 22 minutes, then it's 13 minutes on foot.",
    "1.5–2 hours", ["history", "culture", "museum", "walk", "daytrip", "photo"], al=["Nihon Minka-en", "Nihon Minkaen", "Japan Open-Air Folk House Museum", "Kawasaki Municipal Japan Open-Air Folk House Museum", "Ikuta Ryokuchi"],
    tt="Shinjuku → Mukogaoka-yuen 22 min by Odakyu express",
    hl=["25 structures: traditional Japanese houses, a watermill and a kabuki stage", "Adults ¥550; high school, university and 65+ ¥330; junior high and younger free", "Nov–Feb 9:30–16:30 (last entry 16:00)", "Closed Mondays, the day after a holiday, and 29 Dec – 3 Jan", "13 min on foot from Mukogaoka-yuen South exit (Odakyu); 22 min from Shinjuku by express"],
    av=dict(A(weekly=[[1, None, None]], closed=[["2026-12-29", "2027-01-03"]], hours="9:30–16:30 in winter (last entry 16:00)", price="Adults ¥550", status="verified", checked="2026-12-24", src=HD3, note="Hours, fees, closing days and access read on the museum's own English pages (nihonminkaen.jp) on 24 Dec 2026; the 25 buildings from the Kanagawa tourism site (visitkanagawa.jp) the same day. Fees change from 1 April 2027, and it can close temporarily: check its notices."), src_url="https://www.nihonminkaen.jp/information_english.html"),
    q="日本民家園")
YC = "yokohama-chinatown-dinner-from-tokyo"
add("raumen-museum", "Shin-Yokohama Raumen Museum (ramen in a 1958 street)", "experience", "Yokohama", YC,
    "Walk into a rebuilt 1958 Japanese street scene in Shin-Yokohama and pick your bowl from the seven ramen shops that line it.",
    "The Shin-Yokohama Raumen Museum opened in 1994 as the world's first ramen theme park. Inside, a street scene of Japan in 1958 has been recreated, and seven ramen shops are set into it, so you can pick a bowl, or try more than one, under one roof. Entry is only a few hundred yen and the bowls are paid at each shop. It's indoors and open into the evening, about 5 minutes on foot from Shin-Yokohama, where the Tokaido bullet train stops, so it also works as a stop on the way to or from Kyoto or Osaka.",
    "1–2 hours", ["food", "indoor", "rainy", "retro", "culture", "daytrip"], al=["Shin-Yokohama Raumen Museum", "Shin-Yokohama Ramen Museum", "Raumen Museum", "Ramen Museum Yokohama", "Yokohama ramen museum"],
    hl=["Seven ramen shops in a rebuilt 1958 street scene", "Entry adults (19+) ¥450, ages 6–18 ¥100, under 6 free; ramen paid at each shop", "Weekdays 11:00–21:00, weekends and holidays 10:30–21:00; last orders 30 min before closing", "Closed 31 Dec and 1 Jan", "About 5 min on foot from Shin-Yokohama (Shinkansen and JR); 1 min from subway/Sotetsu/Tokyu Exit 10"],
    av=dict(A(closed=[["2026-12-31", "2027-01-01"]], hours="11:00–21:00 (weekends and holidays from 10:30)", price="Entry ¥450", status="verified", checked="2026-12-24", src=YC, note="History, shops, entry fees, hours, closing days and access read on the museum's own English page (raumen.co.jp) on 24 Dec 2026. Ramen prices aren't listed there."), src_url="https://raumen.co.jp/english"),
    q="新横浜ラーメン博物館")
UX = "ueno-station-which-exit"
add("nmwa", "National Museum of Western Art (Le Corbusier's building in Ueno)", "sight", "Ueno", UX,
    "See Rodin's sculptures in the front garden and Western paintings inside Le Corbusier's only building in Japan, a World Heritage Site a minute from Ueno Station.",
    "The National Museum of Western Art in Ueno Park is Japan's only national museum devoted to Western art, built to house the collection of the businessman Matsukata Kojiro, which the French government returned to Japan after the war on condition that a museum be built for it. The main building was designed by Le Corbusier and is part of his World Heritage listing. Rodin's sculptures stand in the front garden, which you can see without a ticket, and inside are more than 6,000 paintings and sculptures. It stays open late on Fridays and Saturdays, so it fits a cold or wet evening in Ueno.",
    "1.5–2 hours", ["museum", "art", "indoor", "rainy", "culture"], al=["National Museum of Western Art", "NMWA", "Kokuritsu Seiyo Bijutsukan", "Le Corbusier museum Tokyo", "Matsukata Collection", "Rodin Ueno"],
    hl=["Le Corbusier's building: part of a UNESCO World Heritage listing", "Rodin sculptures in the front garden", "9:30–17:30; Fridays and Saturdays to 20:00; last entry 30 min before closing", "Closed Mondays (next day if a holiday) and over New Year", "About 1 min from JR Ueno (Park Exit), 7 min from Keisei Ueno"],
    av=dict(A(weekly=[[1, None, None]], hours="9:30–17:30 (Fri and Sat to 20:00)", price="", status="partial", checked="2026-12-24", src=UX, note="Building, collection, hours, closing days and access read on Tokyo's official travel site (gotokyo.org) on 24 Dec 2026. Ticket prices depend on the exhibition and aren't listed there; New Year closing dates aren't given."), src_url="https://www.gotokyo.org/en/spot/120"),
    q="国立西洋美術館")

# 24 Dec 2026, second run of the day (daily Discover task, winter focus: Tokyo). Facts from official pages read 24 Dec (src_url) or our guides.
FK = "mt-fuji-lake-kawaguchi-one-day-from-tokyo"
add("oshino-hakkai", "Oshino Hakkai (spring-fed ponds under Mount Fuji)", "nature", "Fuji Five Lakes", FK,
    "Look into eight clear ponds fed by Mount Fuji's snowmelt, in a village of old thatched roofs with the mountain right behind: a classic stop on a winter Fuji day.",
    "Oshino Hakkai, 'the eight seas of Oshino', is a group of eight spring pools in Oshino village, between Lake Kawaguchi and Lake Yamanaka. Most are filled by water from melted snow that has run down from Mount Fuji, and several are fed by an underground reservoir, so the water is very clear. Around the ponds are thatched-roof houses, small shops and stalls, and on a clear winter day the snowy peak of Fuji stands straight above the village. It's awkward to reach by public transport: from Fujisan Station on the Fuji Kyuko Line a bus takes about 20 minutes to the Oshino Hakkai Iriguchi stop, then about 5 minutes on foot, which is why most Fuji day tours from Tokyo include it alongside the Chureito Pagoda and Lake Kawaguchi.",
    "1 hour", ["nature", "views", "photo", "daytrip", "winter", "fuji"], al=["Oshino Hakkai", "Oshino Hakkai springs", "Oshino Eight Seas", "Oshino village", "Oshinohakkai"],
    tt="Fujisan Station → Oshino Hakkai Iriguchi about 20 min by bus",
    hl=["Eight clear spring pools, mostly filled by Mount Fuji's snowmelt", "Thatched-roof houses with Fuji behind them on a clear day", "Bus about 20 min from Fujisan Station (Fuji Kyuko Line), then about 5 min on foot", "Part of most Mt Fuji day tours from Tokyo, with the Chureito Pagoda and Lake Kawaguchi", "About 10 min by car from the Yamanakako interchange"],
    av=dict(A(price="", status="partial", checked="2026-12-24", src=FK, note="Ponds, water source and access read on the Japan National Tourism Organization page (japan.travel) on 24 Dec 2026; day tours from our Mt Fuji and Lake Kawaguchi guide. Opening hours and any fees for the paid pond area aren't listed there."), src_url="https://www.japan.travel/en/spot/1327/"),
    q="忍野八海", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/1/1b/080103_hakkai_fuji.jpg/1280px-080103_hakkai_fuji.jpg", "Photo: 名古屋太郎, CC BY-SA 3.0, via Wikimedia Commons"))
KW = "tokyo-with-kids-winter-indoor-days"
add("sanrio-puroland", "Sanrio Puroland (Hello Kitty's indoor theme park)", "family", "Tama", KW,
    "Hug Hello Kitty and watch the Sanrio parade inside an all-indoor theme park: a whole warm day for Sanrio fans, whatever the weather.",
    "Sanrio Puroland is a theme park for Hello Kitty and the other Sanrio characters in Tama, in Tokyo's western suburbs, and almost all of it is indoors, which makes it a reliable plan for a cold or rainy day. There are live shows and parades with the characters, chances to meet and hug them and take photos, rides, themed restaurants and shops selling goods you can only buy in the park. It suits children of all ages and adults who love Sanrio. Opening hours and ticket prices change by season and day, so check the park's calendar for your date. It's about 5 minutes on foot from Tama Center Station (Keio, Odakyu and Tama Monorail).",
    "4–6 hours", ["kids", "family", "indoor", "rainy", "characters", "theme park"], al=["Sanrio Puroland", "Puroland", "Hello Kitty Land", "Hello Kitty theme park", "Sanrio theme park", "Sanrio Puro Land"],
    hl=["Mostly indoors: shows, parades and character meet-and-greets", "Hello Kitty and the other Sanrio characters; goods sold only here", "Usually 10:00–17:00; hours and prices change by day and season", "Closed on irregular days: check the park calendar", "About 5 min on foot from Tama Center Station (Keio, Odakyu, Tama Monorail)"],
    av=dict(A(hours="Usually 10:00–17:00 (varies)", price="Varies by date", status="partial", checked="2026-12-24", src=KW, note="What's inside, usual hours, closing days and access read on Tokyo's official travel site (gotokyo.org) on 24 Dec 2026. Prices and hours change by season and day and aren't listed there."), src_url="https://www.gotokyo.org/en/spot/30/index.html"),
    q="サンリオピューロランド")
add("fujiko-museum", "Fujiko F. Fujio Museum (the Doraemon museum, Kawasaki)", "family", "Kawasaki", KW,
    "See the original drawings behind Doraemon, watch a short film you can't see anywhere else and meet the characters on the rooftop, in a timed-entry museum near Tokyo.",
    "The Fujiko F. Fujio Museum in Kawasaki is dedicated to the manga artist who created Doraemon. Exhibition Room I on the ground floor shows his original colour artwork, Room II upstairs has changing themed exhibitions, and you can see his study with his desk and books. A small theatre shows short films made for the museum, the rooftop playground has the characters to pose with, and the café's menu is themed on the artwork. Entry is only with a ticket booked for a date and time (seven entry times a day, from 10:00 to 16:00), so book before you go. The shuttle bus runs from Noborito Station, or it's about 16 minutes on foot from Mukogaoka-yuen (Odakyu).",
    "2 hours", ["kids", "family", "museum", "anime", "indoor", "rainy"], al=["Fujiko F. Fujio Museum", "Fujiko F Fujio Museum", "Doraemon Museum", "Doraemon museum Kawasaki", "Kawasaki City Fujiko F. Fujio Museum"],
    hl=["Original colour artwork, the artist's study, a theatre and a rooftop with the characters", "Adults ¥1,000, ages 13–17 ¥700, ages 4–12 ¥500, 3 and under free", "Reservation required: entry at 10:00, 11:00 … 16:00 (enter within the hour)", "10:00–18:00; closed Tuesdays and over New Year", "Shuttle bus from Noborito Station; about 16 min on foot from Mukogaoka-yuen (Odakyu)"],
    av=dict(A(weekly=[[2, None, None]], hours="10:00–18:00", price="Adults ¥1,000", reserve="required", rnote="Book a date and entry time before you go.", status="verified", checked="2026-12-24", src=KW, note="Exhibits, prices, reservation rule, entry times, hours, closing days and access read on the museum's own English page (fujiko-museum.com) on 24 Dec 2026. Year-end dates aren't listed; it says it closes over the New Year holidays."), src_url="https://fujiko-museum.com/english.html"),
    q="藤子・F・不二雄ミュージアム")
HD4 = "tokyo-half-day-kamakura-yokohama-kawagoe-odaiba"
add("hakkeijima", "Yokohama Hakkeijima Sea Paradise (island aquarium and sea coaster)", "family", "Yokohama", HD4,
    "Walk onto a free island in Yokohama Bay, watch a tank of 50,000 sardines turn like a light show, then ride the coaster that runs out over the sea.",
    "Yokohama Hakkeijima Sea Paradise is a leisure island in the south of Yokohama with one of Japan's largest aquariums (about 700 species and 120,000 animals), an amusement park, shops, restaurants and a hotel. Walking onto the island is free; you pay for the aquariums and rides. Highlights are a big tank of 50,000 sardines moving together, and the Leviathan, a roller coaster whose track juts out over the sea, plus a merry-go-round and a 90 m tower. A one-day pass covers all the aquarium areas and rides, and an evening pass is cheaper. From Yokohama Station it's about 20 minutes on the JR Negishi Line to Shin-Sugita, then about 20 minutes on the Seaside Line to Hakkeijima.",
    "4–6 hours", ["aquarium", "kids", "family", "rides", "daytrip"], al=["Hakkeijima Sea Paradise", "Yokohama Hakkeijima Sea Paradise", "Hakkeijima", "Sea Paradise", "Aqua Museum"],
    tt="Yokohama → Shin-Sugita about 20 min (JR Negishi Line), then about 20 min on the Seaside Line",
    hl=["Free to walk onto the island; aquariums and rides are paid", "About 700 species and 120,000 animals; a tank of 50,000 sardines", "The Leviathan: a coaster whose track juts out over the sea; 90 m tower", "One-day pass covers all aquarium areas and rides; evening pass is cheaper", "JR Negishi Line to Shin-Sugita, then the Seaside Line to Hakkeijima"],
    av=dict(A(price="Island free; passes vary", status="partial", checked="2026-12-24", src=HD4, note="Island, aquarium size, rides, passes and access read on the park's own page (seaparadise.co.jp/en/about) and the Japan National Tourism Organization page (japan.travel) on 24 Dec 2026. Hours and pass prices aren't given there in text; check the park's calendar."), src_url="https://www.seaparadise.co.jp/en/about/"),
    q="八景島シーパラダイス")

# 24 Dec 2026, 16:20 run (must-book first: a place with a tracked Klook ticket). Facts from the official page read 24 Dec (src_url).
ST2 = "tokyo-skytree-or-tokyo-tower"
add("tokyo-city-view", "Tokyo City View, Roppongi Hills (52nd-floor deck)", "views", "Roppongi", ST2,
    "See Tokyo Tower lit up across the city from the 52nd floor of Roppongi Hills Mori Tower; indoors and open until 22:00, so it works in any weather.",
    "Tokyo City View is the indoor observation deck on the 52nd floor of Roppongi Hills Mori Tower, with the entrance on the 3rd floor. From it you look across central Tokyo, with Tokyo Tower in view: the deck itself lists it among its photo spots, day and night. It's open 10:00–22:00 with last admission at 21:00 (hours can change), and because it's indoors it's a good evening plan on a cold or rainy day. Tickets start from ¥1,800 for adults, ¥1,300 for high school and university students, ¥700 for children aged 4 to junior high and ¥1,500 for over-65s, and prices change with the season. It's 3 minutes on foot from Roppongi Station (Hibiya Line, Exit 1C, straight through the concourse) or 6 minutes from the Oedo Line's Exit 3.",
    "1 hour", ["views", "night", "photo", "indoor", "rainy"], al=["Tokyo City View", "Roppongi Hills observation deck", "Mori Tower observation deck", "Roppongi Hills Mori Tower", "Roppongi Hills Sky Deck"],
    hl=["Indoor deck on the 52nd floor of Roppongi Hills Mori Tower (entrance on 3F)", "10:00–22:00, last admission 21:00 (subject to change)", "From ¥1,800 adults, ¥1,300 students, ¥700 children 4+, ¥1,500 over-65s; prices change with the season", "Tokyo Tower in view, day and night", "3 min from Roppongi (Hibiya Line, Exit 1C); 6 min from Roppongi (Oedo Line, Exit 3)"],
    av=dict(A(hours="10:00–22:00 (last admission 21:00)", price="From ¥1,800", status="verified", checked="2026-12-24", src=ST2, note="Floor, hours, prices and access read on Tokyo City View's own page (roppongihills.com) on 24 Dec 2026. Hours and prices can change with the season and events."), src_url="https://global-tcv.roppongihills.com/en/"),
    q="六本木ヒルズ森タワー")

# 24 Dec 2026, 18:20 run (2 of 9 to Osaka/Tokyo/Hokkaido; must-book first: tracked Klook ticket). Facts from our Mt Fuji and Lake Kawaguchi guide.
add("fuji-panoramic-ropeway", "Mt. Fuji Panoramic Ropeway (Lake Kawaguchi)", "views", "Lake Kawaguchi", FK,
    "Ride the ropeway up the hill above Lake Kawaguchi for a view of Mount Fuji over the lake, 15 minutes' walk from Kawaguchiko Station.",
    "The Mt. Fuji Panoramic Ropeway climbs a hill above Lake Kawaguchi, about 15 minutes on foot from Kawaguchiko Station, and from the top you look across the lake to Mount Fuji. A return ticket is ¥1,200 (child ¥600) since 1 November 2026, and it runs 8:30–17:00, with the last car down at 17:20. It stops in strong wind, and it was closed for its yearly inspection from 7 to 18 December 2026. On a winter day trip there isn't daylight for everything: with the Chureito Pagoda in the morning, the ropeway replaces Oishi Park rather than adding to it. Winter is the best season for a clear Fuji, so check the live cameras the evening before.",
    "1 hour", ["views", "fuji", "photo", "daytrip", "winter"], al=["Mt. Fuji Panoramic Ropeway", "Mt Fuji Panoramic Ropeway", "Fuji Panoramic Ropeway", "Kawaguchiko ropeway"],
    hl=["Return ¥1,200, child ¥600 (since 1 Nov 2026)", "8:30–17:00, last car down 17:20", "About 15 min on foot from Kawaguchiko Station", "Stops in strong wind; yearly inspection in December", "On a winter day trip, pick it or Oishi Park, not both"],
    av=A(hours="8:30–17:00 (last down 17:20)", price="Return ¥1,200", status="verified", checked="2026-12-16", src=FK, note="Fares, hours, inspection and wind stops from our Mt Fuji and Lake Kawaguchi guide (checked 16 Dec 2026)."),
    q="富士山パノラマロープウェイ")

# 24 Dec 2026, 20:20 run (2 of 9 to Osaka/Tokyo/Hokkaido). Facts from official pages read 24 Dec (src_url).
NYT = "new-year-in-tokyo-2026-2027"
add("kawasaki-daishi", "Kawasaki Daishi (a temple nearly 900 years old, between Haneda and Tokyo)", "sight", "Kawasaki", NYT,
    "Walk up a shopping street of daruma dolls to a temple nearly 900 years old with a rare eight-sided pagoda, one of the great New Year visits near Tokyo, a short ride from Haneda.",
    "Kawasaki Daishi, officially Kongosan Kinjoin Heikenji, was founded in 1128 and is a head temple of the Chisan school of Shingon Buddhism. People come to pray to Yakuyoke Kobo Daishi, Kukai in the form that wards off bad luck, and in the New Year holidays huge crowds make their hatsumode, the first temple visit of the year. The Nakamise shopping street leads up to the gate, with restaurants and gift shops known for daruma dolls. Inside the grounds look for the brightly painted octagonal pagoda, unusual in Japan where pagodas are almost always four-sided, and the Sutra Hall, which keeps more than 7,000 hand-printed sutra volumes. It's an easy stop on the way in or out of Haneda: Keikyu Line to Keikyu Kawasaki, change to the Keikyu Daishi Line for Kawasaki-daishi, then 5–8 minutes on foot.",
    "1–1.5 hours", ["temple", "culture", "newyear", "photo", "daytrip"], al=["Kawasaki Daishi", "Kawasaki-daishi", "Heikenji", "Heiken-ji", "Kawasaki Daishi Heikenji", "川崎大師", "平間寺"],
    hl=["Founded 1128; head temple of the Chisan school of Shingon Buddhism", "One of the busiest New Year (hatsumode) visits near Tokyo", "Nakamise shopping street with daruma dolls; octagonal pagoda; Sutra Hall with 7,000+ sutra volumes", "Keikyu Line to Keikyu Kawasaki, then the Keikyu Daishi Line to Kawasaki-daishi", "5–8 min on foot from Kawasaki-daishi Station; about 20 min by Keikyu from Shinagawa, 15 min from Yokohama"],
    av=dict(A(status="partial", checked="2026-12-24", src=NYT, note="History, school, deity and access read on the temple's own English page (kawasakidaishi.com); New Year crowds, Nakamise, pagoda, Sutra Hall and Keikyu times on the Japan National Tourism Organization page (japan.travel), both 24 Dec 2026. Hall hours aren't on either page."), src_url="https://www.kawasakidaishi.com/english/"),
    q="平間寺")

# 24 Dec 2026, 22:20 run (1 of the 2 to Osaka/Tokyo/Hokkaido). Facts from the official site read 24 Dec (src_url).
KW2 = "tokyo-with-kids-winter-indoor-days"
add("small-worlds", "SMALL WORLDS Miniature Museum (Ariake)", "family", "Ariake", KW2,
    "Spend a warm indoor afternoon peering into tiny moving cities: one of Asia's largest miniature museums, with a working model of Kansai Airport and a whole Evangelion city.",
    "SMALL WORLDS is a miniature museum in Ariake on Tokyo Bay, and at about 7,000 m² it calls itself one of the largest in Asia. It's built as separate miniature worlds you walk between, with tiny people, vehicles and lights that move and change from day to night: among them a working model of Kansai International Airport with planes on the runway, and Evangelion's TOKYO-III city and hangar. There are also workshops, and a programme that makes a small 3D figure of you to place in the scenes. It's all indoors, so it suits a cold or rainy day with children or without. Tickets are ¥3,200 for adults and ¥1,700 for children aged 4–11, and e-tickets are available. It's open 9:00–19:00 most days (last entry 18:00; earlier closing around New Year), 3 minutes on foot from Ariake-tennis-no-mori on the Yurikamome.",
    "2–3 hours", ["kids", "family", "indoor", "rainy", "photo"], al=["SMALL WORLDS", "Small Worlds", "Small Worlds Tokyo", "SMALL WORLDS TOKYO", "SMALL WORLDS Miniature Museum", "スモールワールズ"],
    hl=["About 7,000 m² of moving miniature worlds that change from day to night", "Working model of Kansai International Airport; Evangelion TOKYO-III and hangar", "Adults ¥3,200, children 4–11 ¥1,700; e-tickets available", "9:00–19:00 most days, last entry 18:00 (to 17:00 on 31 Dec and 1–2 Jan)", "3 min on foot from Ariake-tennis-no-mori (Yurikamome); 9 min from Kokusai-tenjijo (Rinkai Line)"],
    av=dict(A(hours="9:00–19:00 (last entry 18:00)", price="Adults ¥3,200", status="verified", checked="2026-12-24", src=KW2, note="Size, worlds, prices, hours and stations read on the museum's own site and operating calendar (smallworlds.jp) on 24 Dec 2026; the calendar shows no closing days Dec 2026 – Feb 2027 and shorter hours on 31 Dec and 1–2 Jan."), src_url="https://smallworlds.jp/en/"),
    q="スモールワールズ")

# 25 Dec 2026, 00:20 run (1 Tokyo, must-book). Facts from our Disneyland-or-DisneySea guide (checked 24 Dec 2026 on the Tokyo Disney Resort official pages and FAQ).
TDS = "tokyo-disneyland-or-disneysea-which-park-which-ticket"
add("tokyo-disneysea", "Tokyo DisneySea (Fantasy Springs and the volcano park)", "experience", "Maihama", TDS,
    "A full day in Disney's harbour-and-volcano park: Fantasy Springs with Frozen, Rapunzel and Peter Pan, Soaring and Tower of Terror, one monorail stop from Maihama.",
    "Tokyo DisneySea is the second park at Tokyo Disney Resort, built around water and a volcano. Its headline rides are Fantasy Springs (the Frozen, Rapunzel and Peter Pan area), Soaring, Toy Story Mania, Tower of Terror, Journey to the Center of the Earth, Indiana Jones and Raging Spirits; several have height limits of 102 cm or 117 cm, which is why our guide sends teenagers, couples and adults here and families with small children to Disneyland. Anyone admitted to the park can enter Fantasy Springs and ride by waiting in line; Disney Premier Access is the optional paid way to skip the wait, bought ride by ride in the app. The ticket is the thing to plan: a 1-Day Passport is for one park on one date, from ¥8,900 for an adult with the price changing by day, there's no park-hopping and no multi-day ticket, and tickets go on sale at 14:00 Japan time two months ahead and aren't sold at the gate. Take the JR Keiyo Line from Tokyo Station to Maihama, about 15 minutes, then the Disney Resort Line monorail to Tokyo DisneySea Station, about 9 minutes (¥300).",
    "Full day", ["theme park", "kids", "family", "couples", "night"], al=["Tokyo DisneySea", "DisneySea", "Disney Sea", "TDS", "Fantasy Springs", "Tokyo DisneySea Station"],
    t=15, tt="JR Keiyo Line Tokyo → Maihama about 15 min, then Disney Resort Line monorail about 9 min (¥300)",
    hl=["Fantasy Springs (Frozen, Rapunzel, Peter Pan), Soaring, Tower of Terror, Journey to the Center of the Earth", "Height limits 102 cm (Soaring, Tower of Terror, Peter Pan) and 117 cm (Indiana Jones, Raging Spirits, Journey)", "1-Day Passport: one park, one date, from ¥8,900 adult; no park-hopping, no multi-day ticket", "On sale 14:00 Japan time two months ahead; not sold at the gate", "Fantasy Springs open to every guest by standby; Premier Access optional"],
    av=A("experience", hours="Changes by date", price="1-Day Passport from ¥8,900 (adult, varies by date)", reserve="recommended", rnote="Tickets are dated and go on sale at 14:00 Japan time two months ahead; weekends and holiday weeks go first.", status="verified", checked="2026-12-24", src=TDS, note="All facts from our Tokyo Disneyland or DisneySea guide, checked 24 Dec 2026 on the Tokyo Disney Resort official ticket pages and FAQ."),
    q="東京ディズニーシー")

# 25 Dec 2026, 02:20 run (1 Tokyo). Facts from the Tokyo Metropolitan Government's GO TOKYO page read 25 Dec (src_url).
add("nezu-shrine", "Nezu Shrine (a tunnel of red torii in old Tokyo)", "sight", "Nezu", YG,
    "Walk a tunnel of red torii to a small Inari shrine past koi ponds and see halls built for a shogun in 1706, free and five minutes from Nezu Station, before Yanaka.",
    "Nezu-jinja is said to have been founded about 1,900 years ago, and it was built on its present site in 1706 on the orders of the shogun Tokugawa Tsunayoshi, styled after Nikko's Tosho-gu, where Tokugawa Ieyasu is buried. Many of the original buildings still stand and are designated Important Cultural Properties. The photo everyone comes for is the path of red torii gates leading to Otome Inari, a smaller shrine in the grounds, past koi ponds; in spring more than 100 kinds of azalea flower on the slope. It's free and open daily 6:00–17:00 (hours change by season). It's about 5 minutes on foot from Nezu Station on the Chiyoda Line, and our Yanaka guide starts its walk at the Nezu end, so it fits a morning in old Tokyo with Yanaka Ginza.",
    "45 min", ["shrine", "history", "photo", "free", "walk", "culture"], al=["Nezu Shrine", "Nezu-jinja", "Nezu Jinja", "Otome Inari", "根津神社"],
    hl=["Built here in 1706 for shogun Tsunayoshi, styled after Nikko's Tosho-gu", "Original buildings: Important Cultural Properties", "Red torii path to Otome Inari; koi ponds; azaleas in spring", "Free; 6:00–17:00 daily (hours change by season)", "5 min on foot from Nezu Station (Chiyoda Line); pairs with Yanaka Ginza"],
    av=dict(A(hours="6:00–17:00 (changes by season)", price="Free", status="verified", checked="2026-12-25", src=YG, note="History, buildings, torii path, azaleas, hours, free entry and access read on the GO TOKYO page of the Tokyo Metropolitan Government (gotokyo.org) on 25 Dec 2026; the page says hours change by season or period."), src_url="https://www.gotokyo.org/en/spot/70/index.html"),
    q="根津神社")

# 25 Dec 2026, 04:20 run (1 Tokyo). Facts from Chiyoda City's official tourism page read 25 Dec (src_url) and our Tokyo Station lockers guide.
TL = "tokyo-station-coin-lockers"
add("imperial-east-gardens", "East Gardens of the Imperial Palace (Edo Castle's keep base)", "sight", "Otemachi", TL,
    "Walk through the old heart of Edo Castle: climb the huge stone base of its lost keep, pass the old guardhouses and stroll a pond garden, a short walk from Tokyo Station.",
    "The East Gardens of the Imperial Palace cover about 210,000 m² on the site of Edo Castle's inner circles, the Honmaru, Ninomaru and part of the Sannomaru, in the middle of Tokyo. You come in through one of the old gates, such as Ote-mon, the castle's former main gate, and pass the guardhouses where samurai once checked visitors. On the Honmaru you can climb the Tenshu-dai, the stone base of the castle's main tower: the tower itself was about 51 m tall, and the base that remains is 11 m high and about 41 by 45 m. The three-storey Fujimi-yagura still stands in the south, and the Ninomaru Garden is a stroll garden restored from designs by Kobori Enshu. A scale model of the castle sits at the Honmaru rest house, and the Sannomaru Shozokan museum inside is free. From November to February the gardens are open 9:00–16:00 (last entry 15:30); they're closed on Mondays and Fridays and from 28 December to 3 January, but open on national holidays except the Emperor's Birthday. It's 5 minutes from Otemachi (exit C13a) or Takebashi (exit 1a), or 15 minutes on foot from Tokyo Station's Marunouchi North exit, where lockers outside the gates let you walk over without your bags.",
    "1–1.5 hours", ["history", "garden", "walk", "castle", "nocar"], al=["East Gardens of the Imperial Palace", "Imperial Palace East Gardens", "Imperial Palace East Garden", "Kokyo Higashi Gyoen", "Edo Castle", "Edo Castle ruins", "皇居東御苑"],
    hl=["About 210,000 m² on the site of Edo Castle's inner circles", "Climb the Tenshu-dai: the 11 m stone base of a 51 m main tower", "Fujimi-yagura keep, old guardhouses and Kobori Enshu's Ninomaru Garden", "Nov–Feb 9:00–16:00, last entry 15:30; closed Mon, Fri and 28 Dec – 3 Jan", "5 min from Otemachi (C13a) or Takebashi (1a); 15 min on foot from Tokyo Station"],
    av=dict(A(weekly=[[1, None, None], [5, None, None]], closed=[["2026-12-28", "2027-01-03"]], hours="9:00–16:00 Nov–Feb (last entry 15:30)", status="partial", checked="2026-12-25", src=TL, note="Size, castle remains, garden, hours, closing days, gates and access read on Chiyoda City's official tourism page (visit-chiyoda.tokyo) on 25 Dec 2026; lockers from our Tokyo Station lockers guide. That page gives no admission fee for the gardens. Open on national holidays (except the Emperor's Birthday) even when they fall on a Monday or Friday; hours can change."), src_url="https://visit-chiyoda.tokyo/app/en/spot/detail/416"),
    q="皇居東御苑")

# 25 Dec 2026, 06:20 run (1 Tokyo). Facts from Tokyo's official tourism pages (gotokyo.org, Tokyo Convention & Visitors Bureau) read 25 Dec (src_url).
JDG = "mount-takao-cable-car-split-the-group"
add("jindaiji", "Jindai-ji (soba lunch at Tokyo's second-oldest temple)", "sight", "Chofu", JDG,
    "Take the Keio Line out to Chofu for a 1,300-year-old temple in the woods, with more than 20 soba shops along its approach.",
    "Jindai-ji in Chofu, on Tokyo's western side, is about 1,300 years old: it's said to have been founded in 733 and is described as the second temple built in Tokyo. Its halls and sub-temples sit among trees and spring water, and its ancient Buddhas include a seated Buddha said to be the oldest of its kind in eastern Japan. The temple is just as famous for Jindaiji soba, with more than 400 years of history: over 20 soba restaurants line the approach, along with stalls selling soba manju and soba dango and shops with an Edo-period feel. Next door is Jindai Botanical Gardens, with plum trees and the biggest rose garden in Tokyo. Plan on a few hours. From Shinjuku, the Keio Line semi-limited or limited express reaches Chofu in 15 minutes; Jindai-ji is then about 25 minutes (about 2 km) on foot.",
    "2–3 hours", ["temple", "history", "food", "walk", "quiet", "daytrip", "local"], al=["Jindai-ji", "Jindaiji", "Jindaiji Temple", "Jindaiji soba", "Jindai Botanical Gardens", "Chofu", "深大寺"],
    tt="Keio Line Shinjuku → Chofu 15 min (semi-limited/limited express), then about 25 min (2 km) on foot",
    hl=["Said to be founded in 733; described as the second temple built in Tokyo", "Ancient Buddhas, incl. a seated Buddha said to be eastern Japan's oldest of its kind", "Jindaiji soba: 400+ years, over 20 soba shops on the approach; soba manju and dango", "Next to Jindai Botanical Gardens (plum trees; Tokyo's biggest rose garden)", "Shinjuku → Chofu 15 min on the Keio Line, then about 25 min on foot"],
    av=dict(A(status="partial", checked="2026-12-25", src=JDG, note="Age, soba history, shops, botanical gardens and the Shinjuku–Chofu train read on the GO TOKYO Chofu area page (gotokyo.org) on 25 Dec 2026; the 25-min walk on GO TOKYO's Jindaiji walking page; founding year and the seated Buddha on the Tokyo Convention & Visitors Bureau's venue page (uniquevenues-en.metro.tokyo.lg.jp). Opening hours and fees aren't on these pages; buses from Chofu also run."), src_url="https://www.gotokyo.org/en/destinations/outlying-area/chofu-fuchu-and-around/index.html"),
    q="深大寺")

# 25 Dec 2026, 08:20 run (1 Tokyo). Facts from Kamakura City's official tourism page and the JNTO page read 25 Dec (src_url), plus our Kamakura guide (checked 7 Dec).
KMK = "kamakura-from-noon-temples-or-sunset"
add("zeniarai-benten", "Zeniarai Benten (wash your coins in a cave spring in Kamakura)", "sight", "Kamakura", KMK,
    "Walk through to a shrine in a cave in Kamakura's hills and wash your coins in its sacred spring for luck with money.",
    "Zeniarai Benzaiten is a small shrine set in a cave in the hills of Kamakura, dedicated to Benzaiten, goddess of music, wealth and water, and to a serpent god. It's said to have been founded in 1185 by Minamoto Yoritomo, the first Kamakura shogun, after the god showed him a spring in a dream; later Hojo Tokiyori washed his money in its water and prayed for his family's prosperity, and people have done the same ever since. The ritual is simple: get a candle, incense and a little basket at the shrine office, light the candle outside the cave, light incense and pray inside, then put your coins in the basket and dip them in the spring that runs through the cave (most people wash coins, not notes). Its water is one of Kamakura's five famous waters. The shrine is open 8:00–16:30 and asks only an offering. It's about a 20-minute walk from JR Kamakura Station's west exit, or about 30 minutes on foot from the Great Buddha.",
    "45 min", ["shrine", "culture", "history", "walk", "free", "daytrip", "beyond"], al=["Zeniarai Benten", "Zeniarai Benzaiten", "Zeniarai Benzaiten Ugafuku Shrine", "Ugafuku Shrine", "Money washing shrine", "銭洗弁財天", "銭洗弁財天宇賀福神社"],
    tt="About 20 min on foot from JR Kamakura Station (west exit); about 30 min on foot from the Great Buddha",
    hl=["A shrine in a cave, said to have been founded in 1185 by Minamoto Yoritomo", "Wash your coins in the spring for luck with money (candle, incense and basket from the office)", "One of Kamakura's five famous waters", "8:00–16:30; an offering, no set fee", "20 min on foot from JR Kamakura (west exit); 30 min from the Great Buddha"],
    av=dict(A(hours="8:00–16:30", price="Offering", status="verified", checked="2026-12-25", src=KMK, note="History, water, hours, offering and the 20-min walk read on Kamakura City's official tourism page on 25 Dec 2026; the coin-washing steps on the Japan National Tourism Organization page (japan.travel spot 1580); 30 min from the Great Buddha from our Kamakura guide (checked 7 Dec 2026)."), src_url="https://www.city.kamakura.kanagawa.jp/visitkamakura/en/places-to-go/shrines/zeniarai.html"),
    q="銭洗弁財天宇賀福神社")

# 25 Dec 2026, 10:20 run (1 Tokyo, must-book). Facts from our new guides (official operator and police pages, checked 25 Dec).
GK = "tokyo-street-go-kart-which-driving-permit-you-need"
add("tokyo-go-kart", "Street go-kart tour (drive a road-legal kart through Tokyo)", "experience", "Akihabara", GK,
    "Drive a real, road-legal kart in Tokyo traffic behind a guide, past Ginza, Tokyo Station or Shibuya Crossing, with the right paper permit in your pocket.",
    "A street go-kart tour puts you behind the wheel of a small road-legal kart on Tokyo's public roads, in a line behind a guide: you drive on the left, in real traffic, past sights like Tokyo Station and Ginza from Akihabara, the Kaminarimon gate and Tokyo Skytree from Asakusa, or Shibuya Crossing and Omotesando from Shibuya. For a first time a one-hour course is plenty; dusk and evening give you the city lights, daytime is easier to see. The paperwork is what stops people: Tokyo counts a street kart as a regular car, so you need a paper International Driving Permit issued under the 1949 Geneva Convention (not 1968 Vienna, not a card, a photocopy or a screen) plus your passport, or, for licences from Switzerland, Germany, France, Belgium, Monaco and Taiwan, your licence with an official Japanese translation. You can't get an IDP in Japan, and with the wrong papers both operators say no ride and no refund. Akiba Kart asks for age 18 or over. Prices run from about ¥5,000 to ¥18,000 for an hour depending on the shop and the slot; Akiba Kart's one-hour Akihabara–Tokyo Station–Ginza tour is ¥8,000 with costume, fuel, insurance and cold-weather gear included.",
    "About 1 hour (tour)", ["experience", "night", "photo", "unique", "adults"], al=["Tokyo street go-kart", "Street go-kart", "Street Kart", "Akiba Kart", "Go-kart tour Tokyo", "Akihabara go-kart", "公道カート"],
    tt="Tours start from shops in Akihabara, Asakusa, Shibuya, Shinagawa and Tokyo Bay",
    hl=["Drive a road-legal kart on Tokyo's streets behind a guide", "1-hour courses: Akihabara → Tokyo Station → Ginza, Asakusa → Skytree, Shibuya Crossing", "Bring a 1949 Geneva IDP booklet + passport (or the official translation for 6 licences)", "Wrong papers = no ride, no refund; Akiba Kart: 18 and over", "About ¥5,000–18,000 an hour depending on shop and time slot"],
    av=dict(A(price="From about ¥5,000 (1 hour)", reserve="required", rnote="Book a time slot ahead, and send the shop a photo of your permit before you pay.", status="verified", checked="2026-12-25", src=GK, note="Permit rules from the Tokyo Metropolitan Police and National Police Agency pages; courses, prices, age and what's included from the Akiba Kart and Street Kart sites; all via our go-kart guide, checked 25 Dec 2026. Street Kart's prices change by month and time slot.")),
    q="秋葉原駅")

# 25 Dec 2026 16:40 (main chat, Ling's own hotel pick). Text + sources: brain/hotels/hilton-tokyo.md. Full text = pl_custom/hilton-tokyo.json. Photos via Expedia: this page may link to Expedia only.
add("hilton-tokyo", "Hilton Tokyo", "stay", "Shinjuku", "tokyo-where-to-stay-first-trip",
    "A bigger room in Shinjuku: about 300 sq ft, when many rooms nearby are 120 to 180.",
    "Tokyo hotel rooms are tiny. This one lets you open both suitcases.",
    "Overnight", ["stay", "kids", "views"], al=["Hilton Tokyo", "Hilton Shinjuku", "ヒルトン東京"],
    tt="About 10 min on foot from Shinjuku Station (west exit), 2 min from Nishi-Shinjuku Station (exit C8)",
    hl=["Standard twin about 300 sq ft (28 m²), sleeps up to 3", "Indoor pool and gym downstairs", "Under 6 stays free in your bed; 6 and older is booked as an adult", "Airport bus from Haneda and Narita stops at the hotel", "Shinjuku Station about 10 min on foot"],
    av=A("stay", status="verified", checked="2026-12-25", src="tokyo-where-to-stay-first-trip"),
    q="ヒルトン東京", img=("https://japanbystation.com/discover/img/hotels/hilton-tokyo-1-exterior.jpg", "Photo: Hilton Tokyo, via Expedia"))

# 27 Dec 2026, 18:21 run (4 Tokyo must-gos, PLAYBOOK "ALL PHOTOS FIRST, THEN THE BIG CITIES MAY GROW AGAIN"). Facts from GO TOKYO (Tokyo Convention & Visitors Bureau, gotokyo.org) and the Tokyo Metropolitan Government's park page, read 27 Dec (src_url).
GKT = "tokyo-street-go-kart-which-driving-permit-you-need"
add("akihabara", "Akihabara (anime, games and electronics on one street)", "town", "Akihabara", GKT,
    "Wander Tokyo's electric town: floors of anime, manga, games and figures along Chuo-dori, retro-game and computer-part shops in the side alleys, and the whole street car-free on Sunday afternoons.",
    "Akihabara, 'Akiba' to locals, began as a small area of about 1 km² by JR Akihabara Station packed with about 1,000 electronics shops, and is now Tokyo's pop-culture district. Chuo-dori is lined with shops selling computers, anime, manga, games and figures, and the side alleys hide niche shops for retro games and computer parts. On Sundays Chuo-dori closes to cars and becomes a pedestrian street (13:00–17:00 October to March, 13:00–18:00 April to September; cancelled in rain or strong wind). Kanda Myojin shrine is close by. It's about 5 minutes on foot from the station's Electric Town exit; shop hours vary.",
    "2–3 hours", ["anime", "shopping", "indoor", "rainy", "culture", "free", "night", "nocar"], al=["Akihabara", "Akiba", "Akihabara Electric Town", "Electric Town", "Chuo-dori Akihabara", "秋葉原", "秋葉原電気街"],
    tt="About 5 min on foot from JR Akihabara Station (Electric Town exit); also Hibiya Line and Tsukuba Express",
    hl=["Tokyo's pop-culture district: anime, manga, games, figures, computers", "Started as about 1,000 electronics shops in roughly 1 km²", "Side alleys: retro games and computer parts", "Chuo-dori car-free on Sundays, 13:00–17:00 Oct–Mar (cancelled in bad weather)", "About 5 min on foot from JR Akihabara (Electric Town exit)"],
    av=dict(A(price="Free to walk", hours="Varies by shop", status="verified", checked="2026-12-27", src=GKT, note="District, shops, Sunday pedestrian hours and access read on GO TOKYO (gotokyo.org spot 55) on 27 Dec 2026; the page says shop hours vary by floor and store."), src_url="https://www.gotokyo.org/en/spot/55/index.html"),
    q="秋葉原駅", img=("https://images.pexels.com/photos/31130312/pexels-photo-31130312.jpeg?auto=compress&cs=tinysrgb&w=900", "Photo: Pexels"))
MJH = "meiji-jingu-harajuku-hours-how-long"
add("harajuku-takeshita", "Takeshita Street, Harajuku (crepes, kawaii fashion and purikura)", "town", "Harajuku", MJH,
    "Squeeze down Harajuku's 350 m pedestrian street of kawaii fashion, crepes, candy floss and photo-sticker booths, right across from the station.",
    "Takeshita-dori is a 350 m pedestrian shopping street that starts across the road from JR Harajuku Station's Takeshita exit, and it's where Tokyo's teenagers come for fashion and snacks. Most shops sell kawaii-style clothes and accessories, with a few edgy grunge and goth boutiques in between; the snacks are crepes, candy floss and Calbee chips. Purikura photo booths let you take, decorate and print sticker photos with friends on the spot. Shop hours vary. Meiji Jingu's forest is on the other side of the station, so the two go well together.",
    "1 hour", ["shopping", "food", "photo", "culture", "free", "kids", "nocar"], al=["Takeshita Street", "Takeshita-dori", "Takeshita Dori", "Harajuku", "Harajuku Takeshita Street", "竹下通り", "原宿"],
    tt="Right by JR Harajuku Station (Takeshita exit)",
    hl=["A 350 m pedestrian street of kawaii fashion and snacks", "Crepes, candy floss and Calbee chips", "Purikura booths: decorate and print sticker photos on the spot", "Free to walk; shop hours vary", "Starts across from JR Harajuku (Takeshita exit); Meiji Jingu on the other side"],
    av=dict(A(price="Free to walk", hours="Varies by shop", status="verified", checked="2026-12-27", src=MJH, note="Length, shops, food, purikura and access read on GO TOKYO (gotokyo.org spot 48) on 27 Dec 2026; Meiji Jingu beside the station from our Meiji Jingu guide."), src_url="https://www.gotokyo.org/en/spot/48/index.html"),
    q="竹下通り", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/4/4d/Takeshita_Street_in_December_2018.jpg/960px-Takeshita_Street_in_December_2018.jpg", "Photo: Intforce, CC BY-SA 4.0, via Wikimedia Commons"))
UEX = "ueno-station-which-exit"
add("ueno-park", "Ueno Park (museums, a zoo and a lotus pond in one park)", "nature", "Ueno", UEX,
    "Spend a day in one of Japan's first public parks: national museums, Japan's oldest zoo, a 1627 shrine and a temple in the middle of Shinobazu Pond, all free to walk around.",
    "Ueno Park was set up in 1873 as one of Japan's first public parks, on old temple grounds of Kan'ei-ji, part of which still stands. Inside are the Tokyo National Museum (Japan's oldest museum), the National Museum of Western Art in a building by Le Corbusier, the Shitamachi Museum and Ueno Zoo, founded in 1882 as Japan's oldest zoo. Ueno Toshogu, a shrine built in 1627, is a Cultural Property, and Benten-do, an octagonal temple, sits on an island in Shinobazu Pond. The park is free and open 5:00–23:00; most museums open 9:00 or 9:30, close between 16:00 and 17:30, are mostly closed on Mondays and charge around ¥600. It's 5 minutes on foot from JR Ueno's Park exit.",
    "Half a day", ["museum", "history", "walk", "free", "kids", "culture", "rainy", "nocar"], al=["Ueno Park", "Ueno Onshi Park", "Ueno Onshi Koen", "Shinobazu Pond", "Benten-do", "Kan'ei-ji", "上野公園", "上野恩賜公園", "不忍池"],
    tt="5 min on foot from JR Ueno Station (Park exit)",
    hl=["One of Japan's first public parks, opened 1873", "Tokyo National Museum, National Museum of Western Art (Le Corbusier), Shitamachi Museum", "Ueno Zoo (1882), Japan's oldest", "Ueno Toshogu (1627) and Benten-do on Shinobazu Pond", "Park free, 5:00–23:00; most museums ~¥600, mostly closed Mondays"],
    av=dict(A(hours="Park 5:00–23:00", price="Free (museums around ¥600)", status="verified", checked="2026-12-27", src=UEX, note="History, what's inside, hours, fees and access read on GO TOKYO (gotokyo.org spot 482) on 27 Dec 2026; the page lists the New Year holidays as closing days and says museum and zoo hours and fees differ by facility."), src_url="https://www.gotokyo.org/en/spot/482/index.html"),
    q="上野恩賜公園", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/9/97/Ueno_Park_-_New_Year%27s_Day_2021_%2850786252431%29.jpg/960px-Ueno_Park_-_New_Year%27s_Day_2021_%2850786252431%29.jpg", "Photo: Real Estate Japan, CC BY 2.0, via Wikimedia Commons"))
GHM = "ghibli-museum-mitaka-tickets-how-to-get-them"
add("inokashira-park", "Inokashira Park, Kichijoji (row a boat on a pond in the woods)", "nature", "Kichijoji", GHM,
    "Take the Chuo Line out to Kichijoji, row a boat or ride a swan pedal boat round a pond in the woods, find the red Benten shrine, then walk on to the Ghibli Museum.",
    "Inokashira Park opened on 1 May 1917 in Kichijoji, on Tokyo's west side. Inokashira Pond in the middle (about 42,000 m², 1.5 km round) has rental rowboats and swan pedal boats, and woodland paths with about 20,000 trees run round it, past the red Benten shrine. There's a zoo on the west side and the Ghibli Museum stands in the park (entry by advance reservation only). Kichijoji itself is a favourite Tokyo neighbourhood: Sun Road and Daiyagai arcades, and the Harmonica Yokocho alleys of tiny bars north of the station. Kichijoji is 14 minutes from Shinjuku on the JR Chuo Line Rapid, and the park is 5 minutes on foot from the station.",
    "2–3 hours", ["nature", "walk", "boat", "free", "kids", "local", "daytrip"], al=["Inokashira Park", "Inokashira Onshi Park", "Inokashira Pond", "Kichijoji", "Benten shrine Inokashira", "Harmonica Yokocho", "井の頭公園", "井の頭恩賜公園", "吉祥寺"],
    tt="JR Chuo Line Rapid Shinjuku → Kichijoji 14 min, then 5 min on foot (or 1 min from Keio Inokashira-koen Station)",
    hl=["Opened 1917; pond of about 42,000 m², 1.5 km round", "Rental rowboats and swan pedal boats", "Woodland paths (about 20,000 trees) and the red Benten shrine", "Ghibli Museum in the park (advance reservation only)", "Shinjuku → Kichijoji 14 min (Chuo Line Rapid), then 5 min on foot"],
    av=dict(A(price="Free (boats paid)", status="partial", checked="2026-12-27", src=GHM, note="Opening date, pond size, trees and walks from Kichijoji / Inokashira-koen read on the Tokyo Metropolitan Government's park page (kensetsu.metro.tokyo.jp) on 27 Dec 2026; boats, Benten shrine, zoo, Kichijoji shops and the 14-min Chuo Line ride on GO TOKYO's Kichijoji page; Ghibli reservations on GO TOKYO spot 624. Boat prices and hours aren't on these pages."), src_url="https://www.kensetsu.metro.tokyo.jp/jimusho/seibuk/inokashira/en_index.html"),
    q="井の頭恩賜公園", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/6/61/Inokashira_Pond.jpg/960px-Inokashira_Pond.jpg", "Photo: Htanaungg, CC BY-SA 4.0, via Wikimedia Commons"))

# 28 Dec 2026, 00:20 run (4 Tokyo). Facts from GO TOKYO (gotokyo.org, Tokyo Convention & Visitors Bureau) and the Omoide Yokocho association's history page, read 28 Dec, plus our guides (src_url).
FSJ = "food-near-shinjuku-station"
add("omoide-yokocho", "Omoide Yokocho (Shinjuku's lantern-lit yakitori alley)", "town", "Shinjuku", FSJ,
    "Squeeze onto a stool in Shinjuku's smoky postwar alley of tiny yakitori counters under red lanterns, two minutes from the station's west side.",
    "Omoide Yokocho, 'Memory Lane', is a narrow alley of tiny bars and grill counters on the west side of Shinjuku Station. It began right after the war as a black market called 'Lucky Street'; when rationed goods were cracked down on, many stalls switched to grilled offal, and the smoke never left. Today about 60 places line its lanes, more than half of them yakitori and motsuyaki counters, each seating only five or six people, in an alley that barely fits two people side by side. Look for the green sign and the red lanterns. Our Shinjuku food guide has two of its counters: Kameya's eight-seat soba bar from early morning, and Sasamoto's offal skewers and stew from mid-afternoon (cash only, smoking allowed). It's about 2 minutes on foot from Shinjuku Station; hours vary by shop.",
    "1 hour", ["food", "night", "local", "retro", "photo", "nocar"], al=["Omoide Yokocho", "Omoide-Yokocho", "Memory Lane", "Piss Alley", "Shinjuku Nishiguchi Omoide Yokocho", "思い出横丁", "新宿西口思い出横丁"],
    tt="About 2 min on foot from Shinjuku Station (West side)",
    hl=["Began as the postwar 'Lucky Street' black market", "About 60 places, more than half yakitori and motsuyaki", "Each counter seats only five or six; the alley fits two side by side", "Kameya soba from early morning; Sasamoto skewers from mid-afternoon (cash)", "About 2 min on foot from Shinjuku Station's west side"],
    av=dict(A(price="Pay per shop", hours="Varies by shop", status="verified", checked="2026-12-28", src=FSJ, note="History (Lucky Street black market, switch to grilled offal) and 'about 60 restaurants, more than half yakitori or motsuyaki' read on the Omoide Yokocho association's history page (shinjuku-omoide.com) on 28 Dec 2026; five or six seats per eatery, the green sign, red lanterns and 2-min walk on GO TOKYO (gotokyo.org spot 63) the same day; Kameya and Sasamoto from our Shinjuku food guide. Many counters are cash only and allow smoking."), src_url="https://www.gotokyo.org/en/spot/63/index.html"),
    q="思い出横丁", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/d/d0/Omoide_Yokocho%2C_Shinjuku_%2829255435527%29.jpg/960px-Omoide_Yokocho%2C_Shinjuku_%2829255435527%29.jpg", "Photo: Fabio Achilli, CC BY 2.0, via Wikimedia Commons"))
GZF = "ginza-food-halls-mitsukoshi-matsuya-ginza-six"
add("ginza", "Ginza (Tokyo's grand shopping district)", "town", "Ginza", GZF,
    "Stroll Ginza's main street, car-free on weekend afternoons, past the Wako clock tower and the old department stores, then eat on GINZA SIX's free roof garden.",
    "Ginza was built on the site of an Edo-period silver-coin mint, and today it's Tokyo's most glamorous shopping district: the long-established department stores Ginza Mitsukoshi, Matsuya and Wako, the GINZA SIX complex of fashion houses and restaurants, design galleries, and the Kabukiza, the grand theatre of kabuki, which has performances all year plus a gallery and shop. On weekends and national holidays the main street is closed to cars and becomes a pedestrian promenade, from noon to 17:00 between October and March. Our food-hall guide compares the three big basements (Mitsukoshi, Matsuya, GINZA SIX) and points to GINZA SIX's free roof garden, open 7:00–23:00. Ginza Station is on the Ginza, Marunouchi and Hibiya lines, 3 minutes from Tokyo Station on the Marunouchi Line; JR Yurakucho is about 5 minutes on foot.",
    "2–3 hours", ["shopping", "food", "walk", "rainy", "night", "free", "nocar"], al=["Ginza", "Ginza Chuo-dori", "Ginza pedestrian paradise", "Wako clock tower", "Ginza Yon-chome", "Kabukiza", "銀座", "銀座四丁目", "銀座歩行者天国"],
    tt="Ginza Station (Ginza, Marunouchi, Hibiya lines): 3 min from Tokyo Station, 16 min from Shinjuku on the Marunouchi Line; about 5 min on foot from JR Yurakucho",
    hl=["Built on the site of an Edo-period silver-coin mint", "Mitsukoshi, Matsuya, Wako and the GINZA SIX complex", "Main street car-free on weekends and holidays, 12:00–17:00 Oct–Mar", "Kabukiza theatre: kabuki all year, plus a gallery and shop", "GINZA SIX roof garden free, 7:00–23:00"],
    av=dict(A(price="Free to walk", hours="Varies by shop", status="verified", checked="2026-12-28", src=GZF, note="Silver-mint history, department stores, GINZA SIX, Kabukiza, galleries, the weekend car-free hours and access read on GO TOKYO's Ginza page (gotokyo.org) on 28 Dec 2026; food-hall hours and the GINZA SIX roof garden from our Ginza food-hall guide (checked 15 Dec 2026). Department stores close on 1 January."), src_url="https://www.gotokyo.org/en/destinations/central-tokyo/ginza/index.html"),
    q="銀座四丁目", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/b/b7/170312_Ginza_Tokyo_Japan01s3.jpg/960px-170312_Ginza_Tokyo_Japan01s3.jpg", "Photo: 663highland, CC BY-SA 4.0, via Wikimedia Commons"))
TRD = "tokyo-rainy-day-indoor-things-to-book"
add("nakano-broadway", "Nakano Broadway (four floors of manga, figures and collectibles)", "sight", "Nakano", TRD,
    "Get lost in Nakano Broadway's corridors of tiny shops: rare figures, out-of-print manga, cosplay and retro toys over four floors, all indoors, five minutes from JR Nakano.",
    "Nakano Broadway is a shopping complex near JR Nakano Station, and most of its shops are for anime fans and collectors. The ground floor is ordinary shopping and the basement a supermarket, but floors two to four are packed with small hobby shops: rare plastic figures, trinkets, whole manga series and out-of-print books, plus a surprising number of luxury-watch dealers. Mandarake, the big secondhand manga and collectibles chain, has many shops here, from figures to cosplay outfits, and Taco Che sells self-published and very niche finds. It's all indoors, so it's a good cold or rainy afternoon. It's about 5 minutes on foot from Nakano Station on the JR Chuo Line; shops keep their own hours (roughly 10:00–20:00).",
    "1.5–2 hours", ["shopping", "indoor", "rainy", "anime", "retro", "free", "nocar"], al=["Nakano Broadway", "Nakano", "Mandarake Nakano", "中野ブロードウェイ", "中野"],
    tt="About 5 min on foot from JR Nakano Station (Chuo Line)",
    hl=["Hobby shops on floors 2–4: figures, manga, out-of-print books", "Mandarake's many shops, from figures to cosplay", "Taco Che: self-published and very niche finds", "All indoors: good on a cold or rainy day", "About 10:00–20:00, varies by shop; 5 min from JR Nakano"],
    av=dict(A(price="Free to browse", hours="About 10:00–20:00 (varies by shop)", status="verified", checked="2026-12-28", src=TRD, note="Floors, kinds of shops, Mandarake, Taco Che, hours, closing days and the 5-min walk from JR Nakano read on GO TOKYO (gotokyo.org spot 72) on 28 Dec 2026. Closing days vary by shop; the whole building closes on the third Wednesday of February."), src_url="https://www.gotokyo.org/en/spot/72/index.html"),
    q="中野ブロードウェイ", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/4/4c/Nakano_Broadway_%2853147264156%29.jpg/960px-Nakano_Broadway_%2853147264156%29.jpg", "Photo: Dick Thomas Johnson, CC BY 2.0, via Wikimedia Commons"))
add("senkyaku-banrai", "Toyosu Senkyaku Banrai (Edo-style market street and a free hot-spring footbath)", "sight", "Toyosu", TRD,
    "Eat your way down an Edo-style market street beside Toyosu fish market, then put your feet in the free hot-spring footbath on the 8th floor, looking out over Tokyo Bay.",
    "Toyosu Senkyaku Banrai opened in February 2024 next to the Toyosu fish market: an open mall built to look like Edo-period streets, with about 70 shops and restaurants. The 'outer market' floors sell eel, sushi, ramen, sweets, fish burgers and tuna skewers. On the 8th floor there's a roofed garden with a long hot-spring footbath looking over Tokyo Bay, free to everyone from 9:00 to 22:00: bring a small towel and warm your feet, even on a rainy day. In the same building, Tokyo Toyosu Manyo Club is a paid hot-spring spa, open 24 hours, with big indoor and open-air baths and saunas using water brought from Hakone and Yugawara. Shops close at about 18:00, most restaurants at 22:00. It's about 4 minutes on foot from Shijo-mae on the Yurikamome, and about 10 minutes from teamLab Planets.",
    "1.5–3 hours", ["onsen", "food", "rainy", "views", "free", "kids", "nocar"], al=["Toyosu Senkyaku Banrai", "Senkyaku Banrai", "Toyosu outer market", "Toyosu Manyo Club", "Manyo Club Toyosu", "豊洲千客万来", "千客万来", "東京豊洲万葉倶楽部"],
    tt="About 4 min on foot from Shijo-mae Station (Yurikamome); about 35 min from Tokyo Station via Shimbashi",
    hl=["Edo-style market street beside Toyosu fish market, opened 2024", "About 70 shops: sushi, eel, ramen, sweets, tuna skewers", "Free 8th-floor hot-spring footbath over Tokyo Bay, 9:00–22:00", "Tokyo Toyosu Manyo Club: paid 24-hour spa with Hakone and Yugawara water", "4 min from Shijo-mae (Yurikamome); 10 min from teamLab Planets"],
    av=dict(A(price="Free entry (footbath free; Manyo Club paid)", hours="Restaurants 10:00–22:00; shops 10:00–18:00; footbath 9:00–22:00", status="verified", checked="2026-12-28", src=TRD, note="Opening date, shops, food, the free 8th-floor footbath (9:00–22:00), Manyo Club (Hakone and Yugawara water, 24 hours, paid), hours and access read on GO TOKYO (gotokyo.org spot 1858) on 28 Dec 2026; the footbath tip and the walk from teamLab Planets from our rainy-day Tokyo guide (GO TOKYO read 25 Dec 2026). Manyo Club fees are on its own site."), src_url="https://www.gotokyo.org/en/spot/1858/index.html"),
    q="豊洲千客万来", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/5/51/Toyosu_Senkyaku_Banrai.jpg/960px-Toyosu_Senkyaku_Banrai.jpg", "Photo: Fred Cherrygarden, CC BY-SA 4.0, via Wikimedia Commons"))

# 28 Dec 2026, 06:20 run (4 Tokyo). Facts from GOOD LUCK TRIP (gltjp.com, Gotokuji article 21460 and Sankeien directory 11134), Gotokuji's own site, GO TOKYO (gotokyo.org: Golden Gai spot 62, Kagurazaka area page) and Visit Kanagawa (Sankeien), read 28 Dec, plus our guides (src_url).
TJN = "tokyo-in-january-2027"
add("gotokuji", "Gotokuji Temple (the temple of a thousand lucky cats)", "sight", "Setagaya", TJN,
    "See rows and rows of white beckoning cats at Gotokuji, the Setagaya temple said to be a birthplace of the maneki-neko, then look for the cats hidden in its pagoda carvings.",
    "Gotokuji is a quiet Zen temple in Setagaya that's said to be one of the birthplaces of the maneki-neko, the beckoning lucky cat. The story goes that Lord Ii Naotaka was riding home from falconry when a white cat waved him into the temple just before a thunderstorm broke; he became its patron, and in 1659 the temple took his name. Today more than a thousand white cats, all raising their right paw and none holding a coin, stand around the Shofukuden hall, many left by people whose wishes came true. Look closely at the 25-metre three-storey pagoda (2006) too: cats are hidden in its zodiac carvings, one next to the rat. The grounds also hold the Ii family graves, a National Historic Site. Entry is free, the grounds are open 6:00–17:00, and figures are sold at the temple office (8:00–15:00), sometimes limited to one per person. It's about 5 minutes on foot from Miyanosaka (Tokyu Setagaya Line) or 15 minutes from Gotokuji Station, about 15 minutes from Shinjuku on the Odakyu Line.",
    "45 min–1 hour", ["temple", "culture", "photo", "free", "quiet", "local", "nocar"], al=["Gotokuji", "Gotoku-ji", "Gotokuji Temple", "Gōtoku-ji", "lucky cat temple", "maneki-neko temple", "beckoning cat temple", "豪徳寺", "招き猫"],
    tt="About 5 min on foot from Miyanosaka (Tokyu Setagaya Line); about 15 min from Gotokuji Station (Odakyu Line, about 15 min from Shinjuku)",
    hl=["Said to be a birthplace of the maneki-neko (beckoning cat)", "Over 1,000 white cats by Shofukuden hall, right paw raised, no coin", "Cats hidden in the 2006 pagoda's carvings", "Ii family graves: a National Historic Site", "Free; grounds 6:00–17:00, office (cat figures) 8:00–15:00"],
    av=dict(A(price="Free", hours="Grounds 6:00–17:00; temple office 8:00–15:00", status="verified", checked="2026-12-28", src=TJN, note="History (Kotoku-in 1480, Ii clan 1633, white cat legend, renamed 1659), the 1,000+ cats, pagoda (2006, about 25.5 m), Butsuden (1677), Ii cemetery, free entry, hours, figure limits and access read on GOOD LUCK TRIP's Gotokuji article (gltjp.com 21460) on 28 Dec 2026; Shofukuden and the Manekineko-kannon on the temple's own site (gotokuji.jp/en/about) the same day."), src_url="https://www.gltjp.com/en/article/item/21460/"),
    q="豪徳寺 世田谷区豪徳寺二丁目", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/9/91/2015-10-20_Maneki_neko_in_Gotokuji.jpg/960px-2015-10-20_Maneki_neko_in_Gotokuji.jpg", "Photo: John Gillespie, CC BY-SA 2.0, via Wikimedia Commons"))
FSJ2 = "food-near-shinjuku-station"
add("golden-gai", "Shinjuku Golden Gai (a maze of tiny bars)", "town", "Shinjuku", FSJ2,
    "Wander six narrow lanes of tiny bars in Shinjuku's Golden Gai after dark, many seating only five or six, a postwar block that still looks like the 1950s.",
    "Golden Gai is a small block of six narrow lanes next to Kabukicho, a few minutes from Shinjuku Station's east side, packed with tiny drinking bars stacked side by side and on top of each other. The area began right after the war, and while the streets around it were rebuilt it kept the look and feel of the early 1950s. Many bars are themed around one interest and seat only five or six people; some are members-only, others welcome everyone, so look for a sign or menu at the door. Most open late, typically around 20:00, and each keeps its own hours. Golden Gai's own rules: don't smoke or drink in the street, and don't take photos without permission. Our Shinjuku food guide has a late-night bowl here too: Nagi's dried-sardine ramen, open 24 hours up a steep staircase.",
    "1–2 hours", ["night", "local", "retro", "food", "photo", "nocar"], al=["Golden Gai", "Shinjuku Golden Gai", "Goruden Gai", "新宿ゴールデン街", "ゴールデン街"],
    tt="About 5 min on foot from Shinjuku Station (east side), next to Kabukicho",
    hl=["Six narrow lanes of tiny bars next to Kabukicho", "Kept its early-1950s look while the streets around were rebuilt", "Many bars seat five or six; some members-only, others open to all", "Most open around 20:00; hours vary by bar", "No smoking or drinking in the street; ask before taking photos"],
    av=dict(A(price="Pay per bar", hours="Most bars from about 20:00 (varies)", status="verified", checked="2026-12-28", src=FSJ2, note="Layout, history, bar sizes, members-only bars, opening time, street rules and the 5-min walk read on GO TOKYO (gotokyo.org spot 62) on 28 Dec 2026; Nagi ramen from our Shinjuku food guide."), src_url="https://www.gotokyo.org/en/spot/62/index.html"),
    q="新宿ゴールデン街", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/8/8d/G2_Street_20090626_2.jpg/960px-G2_Street_20090626_2.jpg", "Photo: urbz, CC BY 2.0, via Wikimedia Commons"))
KGZ = "kagurazaka-lunch-main-street-or-lanes"
add("kagurazaka", "Kagurazaka (old geisha lanes and Tokyo's 'Little Paris')", "town", "Kagurazaka", KGZ,
    "Climb Kagurazaka's slope to the red Bishamonten temple, then slip into the stone-paved back lanes of this old geisha district, now full of French bakeries and cafes.",
    "Kagurazaka was once a lively geisha district, and geisha are still sometimes seen on their way to appointments. The main street climbs a gentle slope from Iidabashi past the bold red Zenkokuji temple, home of Bishamonten, a wish-granting deity, and a symbol of the town since the 18th century. Step off it into the narrow cobbled back lanes, like Kakurenbo Yokocho and Hyogo Yokocho, lined with black wooden walls and old restaurants. French schools nearby have earned it the nickname 'Little Paris', with French restaurants and patisseries next to Japanese sweet shops. Near the top, Akagi Shrine was rebuilt by the architect Kengo Kuma in glass and wood. Kagurazaka Station is on the Tozai Line, about 20 minutes from Shinjuku; Iidabashi (JR, several subway lines) is at the bottom of the slope.",
    "1.5–2 hours", ["walk", "local", "culture", "history", "photo", "food", "free", "nocar"], al=["Kagurazaka", "Kagurazaka-dori", "Little Paris", "Bishamonten Zenkokuji", "Zenkokuji", "Hyogo Yokocho", "Kakurenbo Yokocho", "Akagi Shrine", "神楽坂", "善國寺", "毘沙門天", "兵庫横丁", "かくれんぼ横丁"],
    tt="Kagurazaka Station (Tozai Line), about 20 min from Shinjuku; or Iidabashi (JR Chuo-Sobu, Metro, Oedo) at the bottom of the slope",
    hl=["Old geisha district; geisha are still sometimes seen", "Red Zenkokuji temple (Bishamonten), the town's symbol since the 1700s", "Cobbled back lanes: Kakurenbo Yokocho, Hyogo Yokocho", "'Little Paris': French restaurants and patisseries", "Akagi Shrine rebuilt by Kengo Kuma"],
    av=dict(A(price="Free to walk", hours="Any time (shops vary)", status="verified", checked="2026-12-28", src=KGZ, note="Geisha history, Zenkokuji/Bishamonten, the Edo-period lanes, 'Little Paris', Akagi Shrine and access read on GO TOKYO's Kagurazaka page (gotokyo.org) on 28 Dec 2026; the stone-paved lanes and lunch spots from our Kagurazaka lunch guide (checked 23 Nov 2026)."), src_url="https://www.gotokyo.org/en/destinations/central-tokyo/kagurazaka/index.html"),
    q="善國寺 神楽坂", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/e/e2/Kagurazaka_street.jpg/960px-Kagurazaka_street.jpg", "Photo: Kabacchi, CC BY 2.0, via Wikimedia Commons"))
THD = "tokyo-half-day-kamakura-yokohama-kawagoe-odaiba"
add("sankeien", "Sankeien Garden, Yokohama (old houses and a Kyoto pagoda in a big garden)", "sight", "Yokohama", THD,
    "Walk round Yokohama's Sankeien, a silk merchant's huge garden where a Muromachi-era pagoda from Kyoto and old halls and farmhouses sit around ponds and wooded hills.",
    "Sankeien is a Japanese garden of over 175,000 m² in the south of Yokohama, made by Hara Sankei, a businessman who grew rich in the silk trade. He brought historic buildings here from Kyoto, Kamakura and elsewhere and set them around ponds, streams and wooded hills. The three-storey pagoda on the hill was moved from Kyoto and dates from the Muromachi period; it and the Rinshunkaku villa are Important Cultural Properties. It's a garden for every season, known for its plum and cherry blossoms, azaleas and autumn leaves, and an easy calm half day away from the city. Allow about an hour and a half. It's open 9:00–17:00 (last entry 16:30) and closed 26–31 December; entry ¥900, children ¥200. From Yokohama Station's East Exit, bus 8 or 148 takes about 35 minutes to Sankeien-iriguchi, then 5 minutes on foot.",
    "1.5 hours", ["garden", "history", "culture", "quiet", "photo", "daytrip", "beyond", "nocar"], al=["Sankeien", "Sankei-en", "Sankeien Garden", "Sankei-en Garden", "Rinshunkaku", "Tomyoji pagoda", "三溪園", "三渓園"],
    tt="Bus 8 or 148 from Yokohama Station East Exit (stop 2), about 35 min to Sankeien-iriguchi, then 5 min on foot (about 25 min from Sakuragicho)",
    hl=["Over 175,000 m², made by silk merchant Hara Sankei", "Historic buildings moved from Kyoto, Kamakura and elsewhere", "Muromachi-era pagoda and Rinshunkaku: Important Cultural Properties", "Plum and cherry blossoms, azaleas, autumn leaves", "¥900 (children ¥200); 9:00–17:00, last entry 16:30; closed 26–31 Dec"],
    av=dict(A(closed=[["2026-12-26", "2026-12-31"]], price="Adults ¥900, children ¥200", hours="9:00–17:00 (last entry 16:30)", status="verified", checked="2026-12-28", src=THD, note="Founder, size, Important Cultural Properties, seasons, hours, last entry, closing days (26–31 Dec) and fees read on Visit Kanagawa (visitkanagawa.jp destination 90) on 28 Dec 2026; the Kyoto pagoda and bus routes (8/148 from Yokohama and Sakuragicho, 58/99/101 from JR Negishi) on GOOD LUCK TRIP's listing (gltjp.com 11134) the same day. Hours run later during special events."), src_url="https://visitkanagawa.jp/destination/sankeien-garden/90"),
    q="三溪園", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/6/67/Sankeien_Rinshukaku_and_Teisha_Bridge.jpg/960px-Sankeien_Rinshukaku_and_Teisha_Bridge.jpg", "Photo: Urashimataro, public domain, via Wikimedia Commons"))
# 28 Dec 12:21 run (our guides checked 25 Dec; GO TOKYO read 28 Dec 2026)
FQ = "fuji-q-highland-tickets-which-pass-to-buy-and-how-to-get-there-from-tokyo"
add("fuji-q-highland", "Fuji-Q Highland (roller coasters under Mt Fuji)", "family", "Fuji Five Lakes", FQ,
    "Ride FUJIYAMA, Takabisha and Japan's wildest coasters with Mt Fuji right behind the track, 1 h 40 by bus from Shinjuku; entry is free, you pay for rides.",
    "Fuji-Q Highland is the amusement park at the foot of Mt Fuji, the stop before Kawaguchiko. It's famous for four big coasters: FUJIYAMA (79 m high, 130 km/h, no loops), Takabisha with its 121-degree drop, Eejanaika whose seats spin 14 times, and ZOKKON, where you sit as on a motorbike. Small children have Thomas Land, 12 gentle rides. Getting in is free and you pay per ride (¥2,000 for each big coaster), so with three or more big rides the One-Day Pass is cheaper: ¥6,000–7,900 for an adult depending on the date, with the cheapest stretch this winter from 12 January to 3 February. Passes don't sell out and aren't refunded, even when wind or snow stops a ride, so check the forecast before you buy; everyone from elementary school age is registered by face photo. In January the park mostly opens 10:00–17:00 and closes on some Wednesdays and Thursdays. The highway bus from Busta Shinjuku stops at the park: ¥2,200, about 1 hour 40.",
    "Full day", ["themepark", "kids", "family", "thrill", "fuji", "daytrip", "beyond", "nocar"], al=["Fuji-Q Highland", "Fuji-Q", "Fujikyu Highland", "Fujikyu", "FUJIYAMA coaster", "Takabisha", "Eejanaika", "ZOKKON", "Thomas Land", "富士急ハイランド", "富士急"],
    tt="Highway bus from Busta Shinjuku to the Fuji-Q Highland stop, about 1 h 40, ¥2,200; or the Fuji Excursion train from Shinjuku, about 1 h 55",
    hl=["Entry free; big coasters ¥2,000 a ride", "One-Day Pass ¥6,000–7,900 by date (cheapest 12 Jan–3 Feb)", "FUJIYAMA, Takabisha, Eejanaika, ZOKKON + Thomas Land for small kids", "Jan: mostly 10:00–17:00; closed 13, 14, 20, 21, 27, 28 Jan and 4 Feb", "No refunds if weather stops rides; face photo from elementary school age", "Bus from Busta Shinjuku ¥2,200, about 1 h 40"],
    av=A(closed=[["2027-01-13", "2027-01-14"], ["2027-01-20", "2027-01-21"], ["2027-01-27", "2027-01-28"], ["2027-02-04", "2027-02-04"]], price="Entry free; One-Day Pass ¥6,000–7,900 (adult, by date)", hours="Varies: 4 Jan–5 Feb mostly 10:00–17:00; 6–28 Feb 9:00–18:00", status="verified", checked="2026-12-25", src=FQ, note="Rides can stop for wind, snow or frost; passes aren't refunded. Rides closed for inspection are on the park's monthly calendar."),
    q="富士急ハイランド", t=100, img=("https://upload.wikimedia.org/wikipedia/commons/thumb/f/f9/Fuji-San_and_Fuji-Q.jpg/960px-Fuji-San_and_Fuji-Q.jpg", "Photo: sergejf, CC BY 2.0, via Wikimedia Commons"))
KBZ = "kabukiza-single-act-tickets-how-to-watch-kabuki-in-tokyo"
add("kabukiza", "Kabukiza, Ginza (watch one act of kabuki)", "experience", "Ginza", KBZ,
    "Watch a single act of kabuki from the top floor of Ginza's Kabukiza for about ¥2,000, with an English caption tablet, instead of sitting through the full four-and-a-half-hour show.",
    "Kabukiza in Ginza is Tokyo's main kabuki theatre. A full show runs about four and a half hours with intervals and costs ¥5,000–20,000, but you don't have to see it all: each act of the day is also sold on its own as a Single Act Seat on the 4th floor, ¥1,800 or ¥2,100 an act in January 2027. A programme is usually three separate pieces, a dance, a drama and another dance or comedy; dances and short dramas last about 30 minutes to an hour, long dramas 1–2 hours. About 70 single-act seats per act go on sale online at noon the day before, and about 20 more at the Single Act Box Office from 10:00 on the day. The 4th floor is far from the stage, so rent the English caption tablet (¥1,000 with a single act, cash) and pick a dance for a first taste. The January 2027 programme runs 2–26 January (no shows on 8 and 18 January); there's no kabuki here from 26 December to 1 January. Exit 3 of Higashi-ginza Station leads straight into the building.",
    "1–2 hours", ["culture", "show", "theatre", "indoor", "rainy", "night", "nocar"], al=["Kabukiza", "Kabuki-za", "Kabuki-za Theatre", "Kabukiza Theatre", "Ginza kabuki", "single act ticket", "hitomakumi", "歌舞伎座", "一幕見席"],
    tt="Direct from Higashi-ginza Station Exit 3 (Hibiya and Toei Asakusa lines); about 5 min on foot from Ginza Station",
    hl=["Single Act Seat on the 4th floor: ¥1,800–2,100 an act (Jan 2027)", "About 70 seats online from noon the day before; about 20 at the door from 10:00", "English caption tablet ¥1,000 with a single act (cash)", "Jan 2027 programme 2–26 Jan, no shows 8 and 18 Jan; matinee from 11:00, evening from 16:30", "No kabuki 26 Dec–1 Jan; theatre closed all of April 2027", "Higashi-ginza Exit 3 leads into the building"],
    av=A(closed=[["2026-12-26", "2027-01-01"], ["2027-01-08", "2027-01-08"], ["2027-01-18", "2027-01-18"], ["2027-01-27", "2027-02-01"], ["2027-02-09", "2027-02-09"], ["2027-02-18", "2027-02-18"], ["2027-02-27", "2027-03-04"], ["2027-03-15", "2027-03-15"], ["2027-03-23", "2027-05-01"]], price="Single act ¥1,800–2,100 (Jan 2027); full show ¥5,000–20,000", hours="Jan 2027: matinee 11:00–about 15:35, evening 16:30–about 21:05", reserve="recommended", rnote="Single Act Seats go on sale online at noon the day before; a few are sold at the door from 10:00.", status="verified", checked="2026-12-25", src=KBZ, note="Programmes and prices change every month. 2027 runs: 2–26 Jan, 2–26 Feb, 5–22 Mar; Kabukiza is closed for all of April 2027 (kabuki moves to the Nissay Theatre); May 2–26."),
    q="歌舞伎座", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/9/9b/Teatro_Kabuki-za_-_2026_-_a4.jpg/960px-Teatro_Kabuki-za_-_2026_-_a4.jpg", "Photo: ProtoplasmaKid, CC BY 4.0, via Wikimedia Commons"))
WB = "tokyo-water-bus-asakusa-to-odaiba-which-boat-how-to-book"
add("tokyo-water-bus", "Water bus from Asakusa to Odaiba (Himiko and Emeraldas)", "experience", "Asakusa", WB,
    "Sail down the Sumida River from Asakusa to Odaiba on Himiko or Emeraldas, the silver spaceship-like boats designed by manga artist Leiji Matsumoto: 50–55 minutes, ¥2,000.",
    "Tokyo Cruise's water buses leave from a pier by Azumabashi bridge in Asakusa and float down the Sumida River under a string of bridges to Tokyo Bay. The fun ones are three silver boats designed by the manga artist Leiji Matsumoto: Himiko (about 50 minutes, direct to Odaiba Seaside Park, with announcements by Galaxy Express 999 characters), Emeraldas (about 55 minutes, the newest, with a cafe), and Hotaluna (via Hinode Pier, with a roof deck for the bay stretch). The fare to Odaiba is ¥2,000 (children 6–11 ¥1,000; one child aged 1–5 free with each adult). The ordinary river line goes to Hama-rikyu Gardens for ¥1,180 with garden entry. Payment is cashless only. Tickets are sold at the pier on the day, but passengers with an online booking board first, so book for weekends, holidays and New Year. Each boat has two rest days a month and any sailing can be cancelled in bad weather. It's one way only: plan the way back, for example the Yurikamome train.",
    "1 hour (plus Odaiba)", ["boat", "views", "kids", "family", "photo", "anime", "nocar"], al=["Tokyo water bus", "Tokyo Cruise", "Sumida River cruise", "Himiko", "Emeraldas", "Hotaluna", "Asakusa to Odaiba boat", "suijobus", "Tokyo Mizube Line", "水上バス", "東京都観光汽船", "ヒミコ", "エメラルダス", "ホタルナ"],
    tt="Asakusa pier by Azumabashi: 1 min from Asakusa Station (Ginza Line, Tobu), 3 min from the Toei Asakusa Line",
    hl=["Himiko: direct to Odaiba Seaside Park, about 50 min", "Emeraldas: about 55 min, newest boat, cafe on board", "Asakusa–Odaiba ¥2,000, children ¥1,000; cashless only", "River line to Hama-rikyu Gardens ¥1,180 with garden entry", "Book online for weekends and holidays; each boat has 2 rest days a month", "One way only: plan the way back"],
    av=A(price="Asakusa–Odaiba ¥2,000 (children ¥1,000); cashless only", hours="Winter departures from Asakusa: Himiko 10:50, 14:00; Emeraldas 11:00, 14:10, 16:10", reserve="recommended", rnote="Book online for weekends, holidays and the New Year week; tickets are also sold at the pier on the day.", status="verified", checked="2026-12-25", src=WB, note="Each boat has two rest days a month (Himiko 2nd Tue + next day, Hotaluna 3rd, Emeraldas 4th); sailings can be cancelled for weather."),
    q="吾妻橋", img=("https://upload.wikimedia.org/wikipedia/commons/5/5c/Himiko_Cruise_Ship.jpg", "Photo: Tokyoship, CC BY-SA 3.0, via Wikimedia Commons"))
add("shimokitazawa", "Shimokitazawa (vintage clothes, records and cafes)", "town", "Shimokitazawa", "tokyo-in-february-2027",
    "Spend an afternoon digging through vintage clothes, records and books in Shimokitazawa, Tokyo's laid-back bohemian neighbourhood, seven minutes from Shinjuku.",
    "Shimokitazawa is a laid-back, bohemian neighbourhood in Setagaya, only a short ride from Shibuya and Shinjuku. It's the place to browse vintage clothing: New York Joe Exchange sells second-hand clothes in a former public bath, and smaller shops such as Antique Life Jin and Tokyo Retro a.m.a. are good for little souvenirs. Between them are record and music shops with rare releases, select bookshops such as B&B, which serves beer among the books, and many cafes with terraces that stay open into the evening. Next to the station, the newer Mikan Shimokita has shops, international food and a Tsutaya bookshop, and Reload, built on the old Odakyu train tracks, has cafes, small shops and benches. It's a neighbourhood to wander rather than a sight to tick off, so give it a slow afternoon. Shimokitazawa Station is on the Odakyu Line, about seven minutes from Shinjuku, and the Keio Inokashira Line from Shibuya.",
    "2–3 hours", ["shopping", "vintage", "local", "cafe", "music", "walk", "nocar"], al=["Shimokitazawa", "Shimo-Kitazawa", "Shimokita", "Reload Shimokitazawa", "Mikan Shimokita", "New York Joe Exchange", "下北沢", "下北"],
    tt="Odakyu Line from Shinjuku, about 7 min; or Keio Inokashira Line from Shibuya",
    hl=["Vintage clothes: New York Joe Exchange in an old public bath", "Record shops, select bookshops, B&B with beer among the books", "Cafes with terraces open into the evening", "Mikan Shimokita and Reload by the station", "About 7 min from Shinjuku on the Odakyu Line"],
    av=dict(A(price="Free to walk around", status="verified", checked="2026-12-28", src="tokyo-in-february-2027", note="Shops, cafes, Mikan Shimokita, Reload and access read on GO TOKYO's Shimokitazawa page (gotokyo.org/en/destinations/western-tokyo/shimokitazawa) on 28 Dec 2026. Each shop keeps its own hours."), src_url="https://www.gotokyo.org/en/destinations/western-tokyo/shimokitazawa/index.html"),
    q="下北沢駅", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/e/e8/Shimokitazawa_Street_%2820260227194844%29.jpg/960px-Shimokitazawa_Street_%2820260227194844%29.jpg", "Photo: 深鸣, CC BY-SA 4.0, via Wikimedia Commons"))
# 28 Dec 18:21 run (official pages read 28 Dec 2026, source in each av note)
add("naritasan", "Naritasan Shinsho-ji (a great temple 8 minutes from Narita Airport)", "sight", "Narita", "tokyo-airport-which-train",
    "Walk an 800 m old street of shops up to Naritasan Shinsho-ji, a temple founded in 940 with a vivid three-storey pagoda, just one stop from Narita Airport.",
    "Naritasan Shinsho-ji is one of the big temples of the Tokyo area, in the town of Narita. It was founded in 940 to pray for an end to the rebellion of Taira no Masakado, and its main image is Fudo Myoo, 'the Immovable One', said to have been carved by Kukai. The grounds cover about 165,000 m², with the Great Main Hall (Daihondo, 1968) where the goma fire prayers are held, a brightly painted Three-Storey Pagoda, the 58 m Peace Tower (1984), several older halls that are Important Cultural Properties, and Naritasan Park. You reach it along the Omotesando, an old street about 800 m long with over 150 shops. More than 3 million people come for the first prayers of the New Year. The grounds are open every day. It's about 10 minutes on foot from JR Narita or Keisei Narita Station; Narita Airport Terminal 2 is about 8 minutes away by train, Ueno about 65 minutes by Keisei express and Tokyo Station about 75 minutes by JR rapid, so it fits before or after a flight.",
    "2 hours", ["temple", "history", "culture", "walk", "photo", "daytrip", "beyond", "nocar"], al=["Naritasan", "Naritasan Shinshoji", "Naritasan Shinsho-ji", "Narita-san", "Shinshoji Temple", "Narita temple", "Naritasan Omotesando", "成田山新勝寺", "成田山"],
    t=75, tt="About 75 min from Tokyo Station by JR rapid (65 min from Ueno by Keisei express); 8 min from Narita Airport Terminal 2; then 10 min on foot",
    hl=["Founded in 940; main image Fudo Myoo, said to be carved by Kukai", "About 165,000 m²: Great Main Hall, Three-Storey Pagoda, 58 m Peace Tower", "Omotesando: an 800 m street with over 150 shops", "Open every day; about 10 min on foot from JR or Keisei Narita", "About 8 min by train from Narita Airport Terminal 2"],
    av=dict(A(price="No fee given on the temple's page", hours="Grounds open every day", status="verified", checked="2026-12-28", src="tokyo-airport-which-train", note="Founding, Fudo Myoo, 165,000 m², the Omotesando (800 m, 150+ shops), open every day, 3 million New Year visitors and the walk from the stations read on GOOD LUCK TRIP (gltjp.com 10070) on 28 Dec 2026; halls (Daihondo 1968, Peace Tower 1984 58 m) and train times from Ueno, Tokyo and Airport Terminal 2 on the temple's own access page (naritasan.or.jp/?p=15736) the same day. Hall hours and goma times aren't on those pages."), src_url="https://www.naritasan.or.jp/?p=15736"),
    q="成田山新勝寺")
add("odawara-castle", "Odawara Castle (a samurai keep above Sagami Bay)", "sight", "Odawara", "hakone-freepass-ryokan-one-night",
    "Climb Odawara Castle's white keep, the Hojo clan's stronghold on the way to Hakone, for a view from about 60 m above the sea over Sagami Bay.",
    "Odawara Castle began as a hilltop fort of the Omori clan and became the seat of the Hojo clan in the Warring States period, when it was enlarged to control the whole Kanto region. The white keep you see is a 1960 rebuild of its late-Edo look; inside, the floors tell the castle's story with armour, swords and old documents, and the top floor recreates the Marishiten statue once enshrined there. From the observation deck, about 60 m above sea level, you look out over Odawara and Sagami Bay. On the way up you pass the Tokiwagi Gate, the main gate of the inner citadel. There's no lift in the keep. Odawara is where many people change trains for Hakone, so it makes an easy stop on a Hakone day. Open 9:00–17:00 (last entry 16:30); closed 31 December, 1 January and the second Wednesday of December. Keep entry is ¥510 for adults and ¥200 for elementary and junior high students. It's about 10 minutes on foot from Odawara Station.",
    "1–1.5 hours", ["castle", "history", "views", "culture", "photo", "daytrip", "beyond", "nocar"], al=["Odawara Castle", "Odawara-jo", "Odawarajo", "Odawara Castle main keep", "Odawara Castle Tenshukaku", "小田原城", "小田原城天守閣"],
    tt="About 10 min on foot from Odawara Station (JR and other lines)",
    hl=["Hojo clan stronghold; the keep is a 1960 rebuild of its Edo look", "Armour, swords and documents inside; no lift", "Deck about 60 m above sea level over Sagami Bay", "9:00–17:00 (last entry 16:30); closed 31 Dec, 1 Jan, 2nd Wed of Dec", "Keep ¥510 adults, ¥200 children; 10 min from Odawara Station"],
    av=dict(A(closed=[["2026-12-31", "2027-01-01"]], price="Keep ¥510 adults, ¥200 elementary/junior high (the city's page says ¥500)", hours="9:00–17:00 (last entry 16:30)", status="verified", checked="2026-12-28", src="hakone-freepass-ryokan-one-night", note="History, the 1960 keep, exhibits and the Tokiwagi Gate read on Odawara City's English castle page on 28 Dec 2026; the 60 m deck, hours, closing days and ¥510/¥200 on Visit Kanagawa (visitkanagawa.jp destination 188) the same day; the Marishiten floor, no lift and the 10-min walk on GOOD LUCK TRIP (gltjp.com 15947). The city's page gives ¥500 for adults: check at the gate."), src_url="https://visitkanagawa.jp/destination/odawara-castle-tenshukaku/188"),
    q="小田原城", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/b/be/Odawara_Castle_Domon_20260226.jpg/960px-Odawara_Castle_Domon_20260226.jpg", "Photo: 武田信徳, CC BY 4.0, via Wikimedia Commons"))
add("zojoji", "Zojo-ji (the shoguns' temple at the foot of Tokyo Tower)", "sight", "Shiba", "tokyo-tower-main-deck-or-top-deck-tour-which-ticket-to-buy",
    "Stand in front of Zojo-ji's great hall with Tokyo Tower rising right behind it, at the free temple where six Tokugawa shoguns are buried.",
    "Zojo-ji was the family temple of the Tokugawa shoguns, and six of them are buried here; Tokugawa Ieyasu himself revered the Black Image of Amida in its Ankokuden Hall. It sits at the foot of Tokyo Tower, so the Daiden main hall and the tower line up in one photo. The Sangedatsumon main gate, an Important Cultural Property, was the only temple building to survive the bombing of the Second World War; it is under conservation work until 2032. Beside the Treasure Gallery, opened in 2015 with paintings by Kano Kazunobu and a model of the Taitoku-in mausoleum, rows of small stone jizo statues stand for children who were never born, dressed by their parents in little clothes and given small toys. The grounds are free and open daily 9:00–17:00 (New Year hours can differ). It's about 3 minutes on foot from Onarimon or Shibakoen Station (Mita Line), 5 from Daimon, 7 from Akabanebashi and 10 from JR Hamamatsucho.",
    "1 hour", ["temple", "history", "culture", "photo", "free", "views", "nocar"], al=["Zojo-ji", "Zojoji", "Zojoji Temple", "Zōjō-ji", "San'en-zan Zojoji", "Sangedatsumon", "増上寺"],
    tt="About 3 min on foot from Onarimon or Shibakoen Station (Mita Line); 5 min from Daimon; 10 min from JR Hamamatsucho",
    hl=["Family temple of the Tokugawa shoguns; six are buried here", "Main hall with Tokyo Tower right behind it", "Sangedatsumon gate survived WWII; under conservation work to 2032", "Rows of stone jizo statues beside the Treasure Gallery", "Grounds free, 9:00–17:00 daily; 3 min from Onarimon/Shibakoen"],
    av=dict(A(price="Grounds free; Treasure Gallery has its own ticket", hours="9:00–17:00, every day (New Year hours can differ)", status="verified", checked="2026-12-28", src="tokyo-tower-main-deck-or-top-deck-tour-which-ticket-to-buy", note="Six shoguns' tombs, Sangedatsumon (WWII, repair to Nov 2032), jizo garden and the Treasure Gallery (2015) read on GO TOKYO (gotokyo.org spot 47) on 28 Dec 2026; free entry, 9:00–17:00, the Black Amida and the walks from the four stations on GOOD LUCK TRIP (gltjp.com 10013) the same day. Gallery and mausoleum fees aren't on those pages."), src_url="https://www.gotokyo.org/en/spot/47/index.html"),
    q="増上寺", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/9/95/San%27en-zan_Z%C5%8Dj%C5%8D-ji_and_Tokyo_tower_dec_25_2021_various.jpeg/960px-San%27en-zan_Z%C5%8Dj%C5%8D-ji_and_Tokyo_tower_dec_25_2021_various.jpeg", "Photo: Nesnad, CC BY 4.0, via Wikimedia Commons"))
add("edo-wonderland", "Edo Wonderland Nikko Edomura (dress up in an Edo-period town)", "family", "Kinugawa", "nikko-pass-world-heritage-area-or-all-area-which-one-is-it-worth-it",
    "Dress up as a samurai, ninja or lord and walk an Edo-period town of inns, shops and ninja houses near Kinugawa Onsen, with live shows all day.",
    "Edo Wonderland Nikko Edomura is a theme park that rebuilds a town of the Edo period (1603–1868): an old highway, inns, a street of shops, a ninja village and samurai houses. You can change into costume and become an Edo resident yourself, as a ninja, a samurai or a feudal lord. Through the day there are theatre shows, from ninja action to human-drama plays and traditional performing arts, and an oiran courtesan procession; hands-on extras include samurai training, making senbei crackers and archery. It's in Nikko City by Kinugawa Onsen, so it pairs with a hot-spring night. Winter hours (1 December–19 March) are 9:30–16:00, last entry an hour before; check the park's calendar for closed days. Adults (13+) ¥5,800, 65 and over ¥4,700, ages 6–12 ¥3,000, under 6 free. It's about 10 minutes by taxi from Kinugawa-Onsen Station on the Tobu Kinugawa Line.",
    "Half a day", ["family", "kids", "history", "culture", "show", "photo", "daytrip", "beyond"], al=["Edo Wonderland", "Nikko Edomura", "Edomura", "Edo Wonderland Nikko", "Nikko Edo Mura", "江戸ワンダーランド", "日光江戸村"],
    tt="About 10 min by taxi from Kinugawa-Onsen Station (Tobu Kinugawa Line)",
    hl=["An Edo-period town: highway, inns, shops, ninja village, samurai houses", "Dress up as a ninja, samurai or lord", "Ninja shows, plays and an oiran procession", "Winter (1 Dec–19 Mar) 9:30–16:00, last entry 15:00", "Adults ¥5,800, ages 6–12 ¥3,000; 10 min by taxi from Kinugawa-Onsen"],
    av=dict(A(price="Adults ¥5,800; 65+ ¥4,700; ages 6–12 ¥3,000; under 6 free", hours="1 Dec–19 Mar 9:30–16:00 (last entry 1 hour before)", status="verified", checked="2026-12-28", src="nikko-pass-world-heritage-area-or-all-area-which-one-is-it-worth-it", note="What's in the park, dress-up, shows and experiences, winter hours, fees and the taxi time from Kinugawa-Onsen read on GOOD LUCK TRIP (gltjp.com 10143) on 28 Dec 2026; that page sends you to the park's own calendar (edowonderland.net/calendar) for closed days. Our Nikko pass guide notes the passes don't include entry."), src_url="https://www.gltjp.com/en/directory/item/10143/"),
    q="日光江戸村", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/7/7b/Edo_Wonderland_Nikko_Edomura_01.JPG/960px-Edo_Wonderland_Nikko_Edomura_01.JPG", "Photo: Abasaa, public domain, via Wikimedia Commons"))
# 29 Dec 00:20 run (official pages read 29 Dec 2026, source in each av note)
KIDS = "tokyo-with-kids-winter-indoor-days"
add("railway-museum", "The Railway Museum, Omiya (36 real trains under one roof)", "museum", "Saitama", KIDS,
    "Walk among 36 real trains, from steam locomotives to Shinkansen, then take the controls of a bullet-train simulator in JR East's big museum in Saitama.",
    "The Railway Museum in Omiya, Saitama, is JR East's museum of Japanese railways, set out as five 'stations': trains, science, work, history and the future. The biggest hall holds 36 real carriages, from steam locomotives to electric locomotives and Shinkansen, that you can walk among. There are driving simulators for a steam locomotive and a Shinkansen, a miniature train you drive yourself, and what the museum calls the largest railway diorama in Japan. Lunch can be dining-car dishes in the Train Restaurant Nihon Shokudo, or an ekiben from the museum's shop (the Shinkansen-shaped boxes sell out fast). It's a full indoor day for train-loving children and adults, and an easy escape on a cold or rainy day. Open 10:00–17:00 (last entry 16:30); closed Tuesdays and over New Year. Adults ¥1,600; elementary to high school ¥600; preschoolers over 3 ¥300; under 2 free. Same-day tickets are sold at machines, and advance tickets on the museum's ticket site. It's 1 minute on foot from Tetsudo-Hakubutsukan Station on the New Shuttle from Omiya.",
    "Half a day", ["museum", "trains", "kids", "family", "indoor", "rainy", "nocar", "beyond"], al=["The Railway Museum", "Railway Museum", "Railway Museum Omiya", "Saitama Railway Museum", "Tetsudo Hakubutsukan", "鉄道博物館", "てっぱく"],
    tt="1 min on foot from Tetsudo-Hakubutsukan Station (New Shuttle from Omiya)",
    hl=["36 real carriages, from steam locomotives to Shinkansen", "Steam-locomotive and Shinkansen driving simulators; mini trains to drive", "Japan's largest railway diorama", "Adults ¥1,600; ages 7–18 ¥600; 3+ preschool ¥300", "10:00–17:00 (last entry 16:30); closed Tuesdays and New Year"],
    av=dict(A(weekly=[[2, None, None]], price="Adults ¥1,600; elementary–high school ¥600; preschoolers over 3 ¥300; under 2 free", hours="10:00–17:00 (last entry 16:30)", status="verified", checked="2026-12-29", src=KIDS, note="The five zones, 36 carriages, simulators, mini trains, diorama, restaurant and ekiben, hours, Tuesday and New Year closing, fees, ticket machines and the 1-min walk from Tetsudo-Hakubutsukan Station read on GOOD LUCK TRIP (gltjp.com 10339) on 29 Dec 2026. The New Shuttle runs from Omiya (our JR Tokyo Wide Pass guide, checked 25 Dec 2026)."), src_url="https://www.gltjp.com/en/directory/item/10339"),
    q="鉄道博物館 さいたま市", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/8/8c/Main_hall_of_the_Railway_Museum_in_Saitama_January_2019.jpg/960px-Main_hall_of_the_Railway_Museum_in_Saitama_January_2019.jpg", "Photo: Nick-D, CC BY-SA 4.0, via Wikimedia Commons"))
add("tsukiji-hongwanji", "Tsukiji Hongwanji (a 1934 temple that looks like ancient India)", "sight", "Tsukiji", MK,
    "Step into a Buddhist temple built like an ancient Indian shrine, with stone animals on its walls and a German pipe organ in the main hall, a minute from Tsukiji market.",
    "Tsukiji Hongwanji is a Jodo Shinshu Buddhist temple that looks nothing like any other in Tokyo. First built near Asakusa, it burned in 1657 and was rebuilt on reclaimed land here in 1679; after the 1923 earthquake fire, architect Ito Chuta, who also worked on Meiji Jingu, designed the present main hall, finished in 1934 in a style drawn from ancient Buddhist architecture in India and across Asia. The roof is shaped like a bodhi leaf, a lotus is carved on the front, and stone animals hide all over the building: winged lions, elephants, oxen, horses, peacocks and monkeys. Inside, beneath a lotus stained-glass window, is a large pipe organ made in Germany and given in 1970. The main hall, gateposts and walls are Important Cultural Properties. It's free: the grounds are open 6:00–21:00 and lit after sunset, the main hall 6:00–16:00. Cafe Tsumugi serves an 18-dish breakfast from 8:00 to 10:30, which fits before or after the Outer Market. It's directly connected to exit 1 of Tsukiji Station (Hibiya Line).",
    "45 min", ["temple", "history", "culture", "free", "indoor", "rainy", "photo", "quiet", "nocar"], al=["Tsukiji Hongwanji", "Tsukiji Honganji", "Tsukiji Hongan-ji", "Tsukiji Hongwan-ji", "Tsukiji temple", "築地本願寺"],
    tt="Directly connected to Tsukiji Station exit 1 (Hibiya Line); about 5 min from Shintomicho, Higashi-ginza or Tsukijishijo",
    hl=["Main hall of 1934 by Ito Chuta, in an ancient Indian style", "Stone lions, elephants, peacocks and more on the walls", "German pipe organ under a lotus stained-glass window", "Free; grounds 6:00–21:00 (lit after dark), main hall 6:00–16:00", "Cafe Tsumugi: 18-dish breakfast 8:00–10:30"],
    av=dict(A(price="Free", hours="Grounds 6:00–21:00; main hall 6:00–16:00", status="verified", checked="2026-12-29", src=MK, note="History (Asakusa, 1657 fire, 1679 move, 1923, 1934 hall by Ito Chuta), architecture, carvings, the 1970 Walcker organ, Important Cultural Property status (2014), hours, light-up, free entry, Cafe Tsumugi breakfast and access read on the temple's own English guide (tsukijihongwanji.jp/global/guide) on 29 Dec 2026; also GO TOKYO spot 12 the same day."), src_url="https://tsukijihongwanji.jp/global/guide/"),
    q="築地本願寺", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/4/4f/2019_Tsukiji_Honganji.jpg/960px-2019_Tsukiji_Honganji.jpg", "Photo: Kakidai, CC BY-SA 4.0, via Wikimedia Commons"))
add("yokohama-red-brick", "Yokohama Red Brick Warehouse (Akarenga Soko)", "town", "Yokohama", YK,
    "Wander two century-old brick warehouses on Yokohama's waterfront, now full of craft shops, cafes and Yokohama souvenirs, with the harbour on your doorstep.",
    "The two Red Brick Warehouses stand on Yokohama's waterfront in Shinko, a short walk from Minato Mirai. Built as state-of-the-art warehouses in the Meiji and Taisho eras, they kept their red-brick looks and are now a shopping and culture spot. Building 1 holds an event hall and small shops, including long-standing Yokohama stores and souvenirs; Building 2 has restaurants and cafes on every floor, plus more shops. Between them a large plaza hosts events through the year, and the harbour promenade runs right past, so it fits a day with Chinatown, Osanbashi Pier and the Minato Mirai skyline. It's free to walk in. Building 1 opens 10:00–19:00 and Building 2 11:00–20:00, though shop hours vary. It's about 6 minutes on foot from Bashamichi or Nihon-odori Station (Minatomirai Line), or about 15 minutes from JR Sakuragicho or Kannai.",
    "1–2 hours", ["shopping", "history", "photo", "walk", "free", "indoor", "rainy", "nocar", "beyond"], al=["Yokohama Red Brick Warehouse", "Red Brick Warehouse", "Akarenga Soko", "Aka-renga", "Yokohama Akarenga", "横浜赤レンガ倉庫", "赤レンガ倉庫"],
    tt="About 6 min on foot from Bashamichi or Nihon-odori Station (Minatomirai Line); about 15 min from JR Sakuragicho or Kannai",
    hl=["Two red-brick warehouses from the Meiji–Taisho era on the waterfront", "Building 1: event hall, Yokohama shops and souvenirs", "Building 2: cafes, restaurants and shops on every floor", "Free; Building 1 10:00–19:00, Building 2 11:00–20:00", "6 min on foot from Bashamichi or Nihon-odori"],
    av=dict(A(price="Free (shops and events priced separately)", hours="Building 1 10:00–19:00; Building 2 11:00–20:00 (shops vary)", status="verified", checked="2026-12-29", src=YK, note="History, what's in each building, the event plaza, hours, free entry and walks from Bashamichi / Nihon-odori / Minatomirai / Sakuragicho / Kannai read on GOOD LUCK TRIP (gltjp.com 11139) on 29 Dec 2026. Each shop and restaurant sets its own hours and days off."), src_url="https://www.gltjp.com/en/directory/item/11139/"),
    q="横浜赤レンガ倉庫", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/8/8f/Yokohama_Red_Brick_Warehouse_2012.JPG/960px-Yokohama_Red_Brick_Warehouse_2012.JPG", "Photo: Kakidai, CC BY-SA 3.0, via Wikimedia Commons"))
add("ikaho-onsen", "Ikaho Onsen (365 stone steps through a hot-spring town)", "onsen", "Ikaho (Gunma)", "kusatsu-onsen-from-tokyo-bus-or-train",
    "Climb the 365 stone steps of a hot-spring town named in Japan's oldest poems, past inns and a free footbath, to the shrine at the top, then soak in golden iron-rich water.",
    "Ikaho Onsen is a hot-spring town on the slopes of Mount Haruna in Gunma, old enough to appear in the Manyoshu, Japan's oldest surviving poetry collection, from around 759. Its heart is a street of 365 stone steps lined with inns and shops, climbing to Ikaho Shrine, which dates to the 9th century; locals say climbing all of them brings good luck. About two-thirds of the way up there's a free footbath. Ikaho has two kinds of water: Kogane no Yu, the 'golden water', reddish-brown with iron, and the clear Shirogane no Yu, the 'silver water', from a newer spring. The Ikaho open-air bath has separate baths for men and women. It makes a winter onsen night or a long day trip from Tokyo: a highway bus from Shinjuku takes about 2.5 hours; or take the Limited Express Kusatsu from Ueno to Shibukawa (about 1 hr 40 min) or the Shinkansen to Takasaki and on to Shibukawa, then about 25 minutes by bus.",
    "Half a day", ["onsen", "town", "history", "walk", "winter", "daytrip", "beyond", "nocar"], al=["Ikaho Onsen", "Ikaho", "Ikaho stone steps", "Ikaho Ishidan-gai", "Ikaho Shrine", "伊香保温泉", "伊香保石段街"],
    t=150, tt="Highway bus from Busta Shinjuku about 2.5 hours; or Limited Express Kusatsu Ueno–Shibukawa about 1 hr 40 min, then about 25 min by bus",
    hl=["365 stone steps up through the town to Ikaho Shrine", "Named in the Manyoshu, around 759", "Two waters: iron-red Kogane no Yu and clear Shirogane no Yu", "Free footbath two-thirds of the way up; an open-air public bath", "About 2.5 hours by highway bus from Shinjuku"],
    av=dict(A(price="Footbath free; bath prices vary", hours="Town open all day; baths and shops keep their own hours", status="verified", checked="2026-12-29", src="kusatsu-onsen-from-tokyo-bus-or-train", note="History (Manyoshu, 759; shrine 9th century), 365 steps, the footbath, the two waters, the open-air bath and the three ways from Tokyo with times read on Gunma's official tourism site (visit-gunma.jp/en/discover/destinations/ikaho) on 29 Dec 2026. That page gives no bath hours or prices: check the bath before you go. Our Kusatsu guide notes the Shinjuku–Kusatsu highway bus runs via Ikaho."), src_url="https://www.visit-gunma.jp/en/discover/destinations/ikaho/"),
    q="伊香保温泉 石段街", img=("https://upload.wikimedia.org/wikipedia/commons/thumb/c/c5/Ikaho_Onsen_Stone_Steps.jpg/960px-Ikaho_Onsen_Stone_Steps.jpg", "Photo: Qurren, CC BY-SA 4.0, via Wikimedia Commons"))

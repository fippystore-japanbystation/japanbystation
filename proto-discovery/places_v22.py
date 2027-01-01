# V2.2: new places, experiences, events, stays and stations taken from our Hokkaido guides.
# Every fact is copied from the guide named in g (and its checked date). No coordinates are typed by hand:
# they come from OpenStreetMap (geo_v22.json) and are checked against the area the guide describes.
from avail_def import A, E
N = []
def add(id, n, ty, area, g, why, intro, v, tags, al=(), car=False, t=None, tt=None, season="All year", hl=(), av=None, geo=None, img=None, credit=None):
    N.append(dict(id=id, n=n, ty=ty, area=area, g=g, why=why, intro=intro, v=v, tags=list(tags), al=list(al), car=car, t=t, tt=tt, season=season, hl=list(hl), av=av or A(src=g), geo=geo, img=img, credit=credit))

OT = "otaru-from-sapporo-half-day-or-overnight"
# ---------------- Otaru: a complete destination ----------------
add("otaru-station", "Otaru Station", "station", "Otaru", OT,
    "41 minutes from Sapporo by Rapid Airport (¥800); Sankaku Market is across the road.",
    "JR Otaru is where most visits start. Rapid Airport trains reach it from Sapporo in about 41 minutes (¥800), some straight from New Chitose Airport in 73 minutes. Buses to the aquarium leave from stop 3 in front of the station, and the canal is about 10 minutes downhill on foot.",
    "Transit", ["nocar", "transport"], al=["JR Otaru", "Otaru Ekimae"], t=41, tt="Rapid Airport ~41 min, ¥800",
    hl=["Sapporo → Otaru: Rapid Airport ~41 min, local ~46 min, both ¥800 (sit on the right for the sea)", "Otaru → Sapporo: last train 23:08 on our sample weekday", "Highway bus Kosoku Otaru: ¥730, about an hour", "Aquarium bus: stop 3, route 10, about 20 min, ¥240"],
    av=A("station", status="verified", checked="2026-12-16", src=OT, note="Not every Rapid Airport runs to Otaru; some end at Teine, so check the board."))
add("sakaimachi", "Sakaimachi Street", "sight", "Otaru", OT,
    "Otaru's old merchant street: glassworks, music boxes and sweet shops in stone and timber shopfronts.",
    "A long street of old merchant shopfronts running from the canal to the Märchen crossroads, now full of glassworks, music boxes and Hokkaido sweet shops. Walk it mid-afternoon, then head back to the canal as the lamps come on at about four.",
    "1–2 hours", ["nocar", "free", "shopping", "photo"], al=["Sakaimachi", "Sakaimachi dori", "Märchen crossroads", "Marchen crossroads"], t=None,
    hl=["Kitaichi Glass Sangokan: 167 oil lamps lit by hand each morning", "Otaru Music Box Museum at the Märchen crossroads, free entry", "LeTAO's main shop for Double Fromage cheesecake", "Rokkatei: free coffee with a purchase"],
    av=A(hours="Most shops about 9:00–18:00", price="Free to walk", status="partial", checked="2026-11-25", src=OT, note="A public street; each shop keeps its own hours."))
add("kitaichi-glass", "Kitaichi Glass Sangokan", "sight", "Otaru", OT,
    "167 oil lamps lit by hand each morning inside an old Otaru warehouse.",
    "Kitaichi Glass's third hall is an old warehouse where 167 oil lamps are lit by hand every morning, so the room glows even on a grey winter day. It sits on Sakaimachi street, a short walk from the canal.",
    "30 min", ["nocar", "free", "shopping", "photo", "rainy", "indoor"], al=["Kitaichi Glass", "Kitaichi", "Kitaichi Hall"],
    av=A(hours="9:00–18:00", status="verified", checked="2026-11-25", src=OT))
add("music-box-museum", "Otaru Music Box Museum", "family", "Otaru", OT,
    "Music boxes at the Märchen crossroads at the end of Sakaimachi; free entry, 9:00–18:00.",
    "Otaru's music box museum stands at the Märchen crossroads at the end of Sakaimachi street. Entry is free, so it's an easy warm stop with kids before the canal lamps come on.",
    "30 min", ["nocar", "free", "kids", "indoor", "rainy", "shopping"], al=["Music Box Museum", "Orgel-do", "Otaru Orgel"],
    av=A(hours="9:00–18:00", price="Free entry", status="verified", checked="2026-11-25", src=OT))
add("canal-cruise", "Otaru Canal Cruise", "experience", "Otaru", OT,
    "A 40-minute night cruise on the canal, with heated seats and covers in winter; ¥2,000.",
    "See the gas lamps and warehouses from the water. The night cruises leave at 16:30, 17:00, 17:30 and 18:00 and take 40 minutes; in winter the boats have heated seats and covers. Tickets are sold online only, up to an hour before departure.",
    "40 min", ["nocar", "romantic", "night", "views"], al=["Canal Cruise", "canal cruise", "night canal cruise"],
    hl=["Night departures 16:30–18:00", "¥2,000 adults, ¥500 children", "Heated seats and covers in winter", "Online tickets only; counter sales suspended"],
    av=A("experience", closed=[["2026-12-31", "2027-01-01"]], hours="Night trips 16:30, 17:00, 17:30 and 18:00", price="¥2,000 · children ¥500", reserve="required", rnote="Tickets online only, up to an hour before departure.", status="partial", checked="2026-12-31", src=OT, note="Official timetable: closed 31 December and 1 January, back from 2 January 2027. On Thursday 7 January the 16:30–18:00 trips don't run."))
add("takinami", "Takinami Shokudo (Sankaku Market)", "food", "Otaru", OT,
    "The seafood-bowl restaurant inside Sankaku Market; take a numbered ticket early.",
    "Kita no Donburiya Takinami Shokudo is the seafood-bowl counter inside Sankaku Market, a minute from the station. There are no reservations: you take a same-day numbered ticket, and on busy days tickets can run out before closing, so go early.",
    "1 hour", ["nocar", "food", "local", "breakfast"], al=["Takinami", "Kita no Donburiya", "Donburiya Takinami", "Takinami Shokudo"], geo="sankaku-market",
    av=A(closed=[["2027-01-01", "2027-01-01"]], hours="7:00–17:00", price="Typical spend ¥3,000–3,999", reserve=None, rnote="No reservations: same-day numbered tickets.", status="verified", checked="2026-11-25", src=OT))
add("masazushi", "Otaru Masazushi Honten", "food", "Otaru", OT,
    "Sushi dinner on Sushi-ya-dori; about ¥6,000–9,999 a person.",
    "The classic sushi dinner in Otaru, on the street named after its sushi shops. It opens for lunch and dinner; reviewers spend about ¥6,000–9,999.",
    "1–2 hours", ["food", "nocar", "dinner"], al=["Masazushi", "Sushi-ya-dori", "Sushiya-dori", "sushi street"],
    av=A(weekly=[[3, None, None]], hours="11:00–15:00 · 17:00–21:00 (last order 20:30)", price="About ¥6,000–9,999", status="partial", checked="2026-11-25", src=OT, note="Closed Wednesdays and some other days."))
add("isezushi", "Isezushi", "food", "Otaru", OT,
    "Otaru's splurge sushi counter, 7 minutes from the station; book by phone up to two months ahead.",
    "The sushi dinner that makes staying the night in Otaru worth it. It's 7 minutes from the station (not on Sushi-ya-dori); dinner can pass ¥20,000, and phone bookings open up to two months ahead.",
    "2 hours", ["food", "nocar", "dinner", "special"], al=["Ise sushi"],
    av=A(weekly=[[3, None, None]], price="Dinner can pass ¥20,000", reserve="recommended", rnote="Phone bookings up to two months ahead.", status="partial", checked="2026-11-25", src=OT, note="Also closed the first to third Tuesday of the month."))
add("letao", "LeTAO Main Shop", "food", "Otaru", OT,
    "LeTAO's main shop at the Märchen crossroads, for the Double Fromage cheesecake.",
    "LeTAO's main shop at the Märchen crossroads is where to try its Double Fromage cheesecake, at the end of a Sakaimachi walk.",
    "30 min", ["food", "nocar", "sweets"], al=["LeTAO", "Le TAO", "Double Fromage"],
    av=A(hours="9:00–18:00", status="verified", checked="2026-11-25", src=OT))
add("rokkatei-otaru", "Rokkatei Otaru", "food", "Otaru", OT,
    "Rokkatei's Otaru shop on Sakaimachi; free coffee with a purchase.",
    "Rokkatei's shop on Sakaimachi street gives you a free coffee with a purchase, a warm pause on a cold afternoon.",
    "30 min", ["food", "nocar", "sweets"], al=["Rokkatei"],
    av=A(hours="10:00–18:00", status="verified", checked="2026-11-25", src=OT))
add("tenguyama", "Tenguyama Ropeway", "views", "Otaru", OT,
    "The night view over Otaru and the bay; last car up 19:48 in winter, ¥2,000 return.",
    "The ropeway up Mount Tengu gives the night view over Otaru's lights and the bay. In winter the cars run every 12 minutes, last up 19:48. During the Snow Light Path it's one of the four venues, with snow hearts and lanterns at the top.",
    "1–2 hours", ["views", "night", "romantic", "nocar"], al=["Tenguyama", "Mount Tengu", "Tengu Ropeway"],
    av=A(open=[["2026-11-28", "2027-03-28"]], hours="Cars every 12 min · last up 19:48", price="¥2,000 return", status="partial", checked="2026-11-25", src=OT, note="Winter season dates; shorter hours over New Year.", events=[E("Snow Light Path venue", "2027-02-06", "2027-02-13", "Snow hearts and lanterns at the top")]))
add("temiya-line", "Former Temiya Line", "sight", "Otaru", OT,
    "About 1.6 km of Hokkaido's first railway (1882), now a walk through town.",
    "The disused track of the Temiya Line, part of Hokkaido's first railway from 1882, runs about 1.6 km through the old bank district with its rails still in place. You can walk it any time; during the Snow Light Path it's lined with snow lanterns.",
    "30 min", ["free", "nocar", "photo", "history"], al=["Temiya Line", "Temiya"],
    av=A(price="Free", status="verified", checked="2026-11-25", src=OT, note="An open walkway.", events=[E("Snow Light Path venue", "2027-02-06", "2027-02-13", "Snow lanterns from 17:00")]))
add("boj-otaru", "Bank of Japan Otaru Museum", "sight", "Otaru", OT,
    "Step inside one of Otaru's grand old bank buildings and its vault; free.",
    "Otaru's old bank district is a few minutes from the canal, and the Bank of Japan Otaru Museum lets you inside one of its grand buildings, vault included. Entry is free: a warm, quiet half hour between Sakaimachi and the lamps coming on.",
    "30 min", ["free", "nocar", "indoor", "rainy", "history"], al=["Bank of Japan Otaru", "BOJ Otaru"],
    av=A(weekly=[[3, None, None]], hours="10:00–17:00 Dec–Mar (9:30–17:00 Apr–Nov)", price="Free", status="verified", checked="2026-11-25", src=OT))
add("otaru-art-base", "Otaru Art Base", "sight", "Otaru", "otaru-snow-light-path-2027",
    "Early-20th-century museum buildings; during the Snow Light Path, a courtyard snow slide.",
    "A cluster of early-20th-century museum buildings near the canal. During the Snow Light Path its courtyard gets a big snow slide (up to three on one tube) and evening performances.",
    "1 hour", ["nocar", "history", "indoor"], al=["Art Base", "Otaru Art Village"],
    av=A(status="unverified", src="otaru-snow-light-path-2027", events=[E("Snow Light Path: snow slide", "2027-02-06", "2027-02-13", "Courtyard slide and performances")], note="Museum hours aren't in our guide yet."))
add("omo5-otaru", "OMO5 Otaru (Hoshino Resorts)", "stay", "Otaru", OT,
    "In the former Otaru Chamber of Commerce building, about 3 minutes from the canal.",
    "A Hoshino Resorts hotel in the former Otaru Chamber of Commerce building, about 3 minutes from the canal: step out to the gas lamps after the day-trippers leave. It's 7–9 minutes' walk from the station with luggage.",
    "Overnight", ["stay", "nocar", "romantic"], al=["OMO5"],
    av=A("stay", status="partial", checked="2026-11-25", src=OT))
add("hotel-nord-otaru", "Hotel Nord Otaru", "stay", "Otaru", OT,
    "About a minute from the canal.", "A canal-side hotel about a minute from the water, for the lamps at night and the canal at dawn.",
    "Overnight", ["stay", "nocar", "romantic"], al=["Hotel Nord", "Nord Otaru"], av=A("stay", status="partial", checked="2026-11-25", src=OT))
add("dormy-inn-otaru", "Dormy Inn PREMIUM Otaru", "stay", "Otaru", OT,
    "A minute from the station, natural hot-spring baths; Sankaku Market across the road.",
    "About a minute from JR Otaru, with natural hot-spring baths; it reopened after renovation on 1 August 2026. Sankaku Market is across the road, so you can be first in the seafood-bowl queue. The canal is a 10-minute walk.",
    "Overnight", ["stay", "nocar", "onsen"], al=["Dormy Inn Otaru", "Dormy Inn"], av=A("stay", status="partial", checked="2026-11-25", src=OT))
add("yoichi-station", "Yoichi Station", "station", "Yoichi", "yoichi-whisky-distillery-from-otaru",
    "About 30 minutes past Otaru on the JR Hakodate Main Line; the distillery is 5 minutes' walk.",
    "JR Yoichi is about 30 minutes from Otaru by local train, and the Nikka distillery's stone gate is about 5 minutes' walk away. Few trains run on this line, so look up your train back before the tour.",
    "Transit", ["transport", "nocar"], al=["JR Yoichi", "Yoichi"],
    hl=["Otaru → Yoichi: local train about 30 min", "Backup: bus from Otaru Ekimae, about 40 min", "Few trains: check the return first"], av=A("station", status="verified", checked="2026-12-09", src="yoichi-whisky-distillery-from-otaru"))

# ---------------- Sapporo ----------------
SD = "sapporo-in-december-2026"
add("white-illumination", "Sapporo White Illumination", "event", "Sapporo", "sapporo-winter-activities-to-book",
    "Japan's first illumination, in Odori Park until 25 December; Ekimae-dori stays lit until 11 February.",
    "The organisers call it Japan's first illumination: it began in 1981 with about 1,000 bulbs. In 2026, its 46th year, Odori Park is lit until 25 December, and the lights along Ekimae-dori, above the Chi-Ka-Ho walkway, stay on until 11 February 2027. The Red Brick Office joins this year, lit in blue.",
    "Evening", ["free", "nocar", "illumination", "romantic", "night"], al=["White Illumination", "Sapporo White Illumination", "illumination"], geo="odori-park",
    av=A("event", open=[["2026-11-20", "2027-02-11"]], outside="closed", hours="Lights from about 16:30", price="Free", status="verified", checked="2026-11-25", src=SD, note="Odori venue to 25 Dec; Ekimae-dori to 11 Feb.", events=[E("Odori Park venue", "2026-11-20", "2026-12-25", ""), E("Ekimae-dori venue", "2026-11-20", "2027-02-11", "")]))
add("munich-xmas", "Munich Christmas Market", "event", "Sapporo", SD,
    "Wooden huts, German food and hot wine in Odori Park, 11:00–21:00 until 25 December.",
    "Sapporo and Munich are sister cities, and since 2002 the first two blocks of Odori Park have filled with wooden huts every December: German food, hot mulled wine in a mug you keep, and Christmas stalls. Free entry, 11:00–21:00.",
    "1–2 hours", ["free", "nocar", "food", "festival", "romantic", "kids"], al=["Christmas Market", "Munich Christmas Market"], geo="odori-park",
    av=A("event", open=[["2026-11-20", "2026-12-25"]], outside="closed", hours="11:00–21:00", price="Free entry", status="verified", checked="2026-11-25", src=SD))
add("snow-festival", "Sapporo Snow Festival", "event", "Sapporo", "sapporo-snow-festival-2027",
    "Giant snow sculptures in Odori Park and ice in Susukino, 4–11 February 2027.",
    "Sapporo's biggest week: giant snow sculptures along Odori Park, lit until 22:00, and ice carvings in Susukino, lit until 23:00. See Odori first and end in Susukino. Hotels fill up, so book early.",
    "Evening", ["festival", "free", "nocar", "illumination", "kids"], al=["Snow Festival", "Sapporo Snow Festival", "yuki matsuri"], geo="odori-park",
    av=A("event", open=[["2027-02-04", "2027-02-11"]], outside="closed", hours="Odori lit to 22:00 · Susukino to 23:00", price="Free", status="verified", checked="2026-12-10", src="sapporo-snow-festival-2027"))
add("hokkaido-shrine", "Hokkaido Shrine", "sight", "Sapporo", "hokkaido-cherry-blossom-may-goryokaku-matsumae",
    "Sapporo's main shrine in the Maruyama forest, with about 1,400 cherry trees.",
    "Hokkaido Shrine sits in the forest at Maruyama, on the site chosen in 1869 by the official sent to build Hokkaido's new capital. In early May its grounds hold about 1,400 cherry trees, running on from Maruyama Park.",
    "1 hour", ["nocar", "free", "history", "nature", "sakura"], al=["Hokkaido Jingu"],
    av=A(status="unverified", src="hokkaido-cherry-blossom-may-goryokaku-matsumae", events=[E("Cherry blossom", "2027-04-20", "2027-05-12", "Full bloom 24 Apr in 2026 (normal 6 May)", True)]))
add("maruyama-park", "Maruyama Park", "nature", "Sapporo", "hokkaido-cherry-blossom-may-goryokaku-matsumae",
    "Sapporo's hanami park on the edge of the forest, about 120 cherry trees.",
    "Sapporo's cherry-blossom picnic spot, on the edge of the Maruyama forest, with about 120 trees that run straight into Hokkaido Shrine's grounds. Maruyama-koen subway station is close by.",
    "1 hour", ["nocar", "free", "nature", "sakura"], al=["Maruyama", "Maruyama-koen"],
    av=A(price="Free", status="partial", src="hokkaido-cherry-blossom-may-goryokaku-matsumae", note="A public park.", events=[E("Cherry blossom", "2027-04-20", "2027-05-12", "Full bloom 24 Apr in 2026 (normal 6 May)", True)]))
add("nakajima-park", "Nakajima Park", "sight", "Sapporo", "sapporo-half-day-winter-ski-jump-sleigh-skiing",
    "In January, SNOWFISH: big balloon creatures that light up and react to people.",
    "A park south of Susukino. From 9 to 28 January 2027 it hosts SNOWFISH by the art group ENESS: big balloon creatures with large eyes whose light and sound react to people, some of which you can walk inside.",
    "1 hour", ["nocar", "free", "kids", "illumination"], al=["Nakajima Koen", "SNOWFISH"],
    av=A(price="Free", status="partial", checked="2026-11-25", src=SD, note="A public park.", events=[E("SNOWFISH light art", "2027-01-09", "2027-01-28", "10:00–20:00")]))
add("t38", "T38 Observation Deck (JR Tower)", "views", "Sapporo", "sapporo-station-which-exit",
    "Sapporo's night view from the 38th floor above the station, open until 22:00.",
    "The observation deck on the 38th floor of JR Tower, right above Sapporo Station. It stays open until 22:00, so you can see the city's lights and the snowy grid of streets on your first night without leaving the station.",
    "1 hour", ["views", "night", "nocar", "indoor", "rainy"], al=["T38", "JR Tower", "JR Tower observation"], t=3, tt="In the station building",
    av=A(hours="Until 22:00 (last entry 21:30)", status="partial", checked="2026-11-25", src="sapporo-station-which-exit"))
add("red-brick-office", "Red Brick Office (Former Hokkaido Government Office)", "sight", "Sapporo", "sapporo-winter-activities-to-book",
    "The former Hokkaido Government building, lit in blue for the 2026 illumination.",
    "The red-brick former Hokkaido Government building, a few minutes' walk from Sapporo Station. In winter 2026 it joins the White Illumination for the first time, lit in blue after dark, with Akapla, the plaza in front, wrapped in lights.",
    "30 min", ["free", "nocar", "photo", "history", "illumination"], al=["Red Brick Office", "Former Hokkaido Government Office", "Akarenga"],
    av=A(status="unverified", src=SD, events=[E("Lit in blue (White Illumination)", "2026-11-20", "2027-02-11", "", True)], note="Building opening hours aren't in our guide."))
add("susukino", "Susukino", "food", "Sapporo", "sapporo-everyday-eats-jingisukan-miso-ramen",
    "Sapporo's late-night food district: jingisukan, ramen alley and bars open late.",
    "Sapporo's nightlife district, one subway stop south of Odori. It's where to eat late: Daruma's jingisukan until 5 a.m., the Ramen Alley, and dessert bars. During the Snow Festival its ice carvings stay lit until 23:00.",
    "Evening", ["food", "nocar", "night", "dinner"], al=["Susukino", "Susukino Station"],
    av=A(status="verified", checked="2026-12-04", src="sapporo-everyday-eats-jingisukan-miso-ramen", note="A district: each shop keeps its own hours."))
add("ramen-yokocho", "Ganso Ramen Yokocho (Ramen Alley)", "food", "Sapporo", "sapporo-where-locals-eat",
    "A 42-metre alley in Susukino lined with 17 miso ramen shops.",
    "Susukino's original ramen alley: 42 metres, 17 miso ramen shops, and the way Sapporo finishes a night out.",
    "1 hour", ["food", "nocar", "night", "dinner"], al=["Ramen Alley", "Ramen Yokocho", "Ganso Ramen Yokocho", "Susukino Ramen Alley"],
    av=A(status="unverified", src="sapporo-where-locals-eat"))
add("daruma", "Daruma (jingisukan)", "food", "Sapporo", "sapporo-everyday-eats-jingisukan-miso-ramen",
    "Sapporo's grilled-mutton institution; the main branch is open 17:00–5:00, about ¥1,280 a plate.",
    "Jingisukan, mutton grilled on a domed pan, is the Sapporo dinner, and Daruma's main branch in Susukino is the classic: open every day from 17:00 to 5:00, about ¥1,280 a plate. Arrive at 17:00 for the shortest wait, or try the 4·4 branch, which also does lunch.",
    "1 hour", ["food", "nocar", "dinner", "local", "night"], al=["Daruma", "jingisukan"],
    av=A(hours="17:00–5:00 every day", price="About ¥1,280 a plate", status="verified", checked="2026-12-04", src="sapporo-everyday-eats-jingisukan-miso-ramen"))
add("sumire", "Sumire Nakanoshima (miso ramen)", "food", "Sapporo", "sapporo-everyday-eats-jingisukan-miso-ramen",
    "Sapporo miso ramen at Sumire's main shop, a few subway stops south of Susukino.",
    "Sumire's main shop sits in a quiet residential street south of the centre, a few stops down the Namboku Line from Susukino, and it's worth the ride for its miso ramen.",
    "1 hour", ["food", "nocar", "local", "dinner"], al=["Sumire", "miso ramen"],
    av=A(weekly=[[3, None, None]], status="partial", checked="2026-12-04", src="sapporo-everyday-eats-jingisukan-miso-ramen", note="Shorter hours in winter."))
add("snowmobile-land", "Snowmobile Land Sapporo", "experience", "Sapporo", "sapporo-snow-fun-without-skiing",
    "About 90 km of snowmobile course in the hills west of Sapporo; tours pick you up at your hotel.",
    "Ride a snowmobile through the hills west of the city on about 90 km of dedicated course, one of the longest in Japan. The easiest way is a tour with hotel pick-up; the operator emails your pick-up time the day before.",
    "Half day", ["snowplay", "kids", "winter"], al=["Snowmobile Land", "Wonderland Sapporo"], car=False, season="Late December to the end of March",
    av=A("experience", reserve="required", rnote="Book a tour with hotel pick-up.", status="unverified", src="sapporo-snow-fun-without-skiing"))
add("bibai-snow-park", "Bibai Snow Park", "family", "Bibai", "sapporo-winter-day-trips-to-book",
    "Sleds and tubes, no skiing needed; usually reached on a day tour that adds Otaru.",
    "A snow park on the other side of Sapporo with sleds and tubes, no skiing needed. Without a car the easy way is a day tour that starts here and goes on to Otaru and Shiroi Koibito Park (about 10 hours, minimum 4 people).",
    "Half day", ["snowplay", "kids", "winter"], al=["Bibai"], car=True,
    av=A(reserve="recommended", rnote="Day tours need at least 4 people to run; book a few days ahead.", status="unverified", src="sapporo-winter-day-trips-to-book"))
add("royce-world", "Royce' Chocolate World", "family", "New Chitose Airport", "new-chitose-airport-before-your-flight-home",
    "Watch chocolate being made, for free, between the airport's two terminals.",
    "On the 3rd floor of the building that joins New Chitose's two terminals, with windows onto the chocolate line. It's free and stops at 17:30, so do it before the sweets shopping on an evening flight.",
    "30 min", ["free", "kids", "food", "indoor", "rainy", "sweets"], al=["Royce", "ROYCE' Town", "Royce Chocolate"],
    av=A(hours="Factory windows until 17:30", price="Free", status="partial", checked="2026-12-08", src="new-chitose-airport-before-your-flight-home"))
add("airport-onsen", "New Chitose Airport Onsen", "onsen", "New Chitose Airport", "new-chitose-airport-before-your-flight-home",
    "A real hot spring on the 4th floor of the domestic terminal, open all night.",
    "A real hot-spring bath on the 4th floor of the domestic terminal, open from 10:00 until 9:00 the next morning. ¥2,600, plus ¥2,000 after 1:00, with reclining chairs rather than beds: a soft landing for a late arrival or an early flight.",
    "2 hours", ["onsen", "relax", "indoor"], al=["Airport Onsen", "airport hot spring"],
    av=A(hours="10:00–9:00 next morning (last entry 7:30)", price="¥2,600 · +¥2,000 after 1:00", status="verified", checked="2026-12-08", src="new-chitose-airport-before-your-flight-home"))

# ---------------- Biei, Furano, Sounkyo, Noboribetsu, Abashiri, Hakodate ----------------
FB = "furano-lavender-biei-blue-pond-from-sapporo"
add("shikisai", "Shikisai-no-Oka", "nature", "Biei", "biei-blue-pond-winter-from-sapporo",
    "Biei's flower hills: stripes of colour in summer, a snow park in winter.",
    "In summer Shikisai-no-Oka is long stripes of every colour across Biei's hills; in winter the flower farm turns into a snow park where you can run around. It needs a taxi from Biei, or comes as part of a tour.",
    "1–2 hours", ["nature", "kids", "photo", "snowplay"], al=["Shikisai", "Shikisai no Oka"], car=True,
    av=A(status="unverified", src="biei-blue-pond-winter-from-sapporo"))
add("farm-tomita", "Farm Tomita", "nature", "Furano", FB,
    "The lavender field everyone has seen in pictures; free, best in mid-July.",
    "The famous lavender farm in Nakafurano, just north of Furano. It's free; go in mid-July and arrive when it opens. It grows other flowers right through summer, but don't come in mid-August for purple hills.",
    "1–2 hours", ["nature", "free", "photo", "summer"], al=["Tomita", "Farm Tomita"], car=False,
    av=A(price="Free", status="unverified", src=FB, events=[E("Lavender", "2027-07-01", "2027-07-31", "Mid-July is the safest bet", True)]))
add("hinode-park", "Hinode Park, Kamifurano", "nature", "Furano", FB,
    "A hill covered in lavender with a view over the whole valley.",
    "A hill in Kamifurano covered in lavender, with a view over the whole Furano valley. In 2026 it was in full bloom by 14 July and stayed good until about 25 July.",
    "1 hour", ["nature", "free", "photo", "summer"], al=["Hinode Park", "Kamifurano"], car=True,
    av=A(price="Free", status="unverified", src=FB, events=[E("Lavender", "2027-07-01", "2027-07-25", "Full bloom by 14 Jul in 2026", True)]))
add("kurodake", "Kurodake Ropeway", "views", "Sounkyo", "sounkyo-ice-waterfall-festival-2027",
    "From Sounkyo village up to 1,300 m: the morning after the ice festival.",
    "If you stay the night in Sounkyo for the ice festival, the morning is for the Kurodake Ropeway, whose base station is in the village and which climbs to about 1,300 m.",
    "1–2 hours", ["views", "nature", "beyond"], al=["Kurodake"],
    av=A(status="unverified", src="sounkyo-ice-waterfall-festival-2027"))
add("noboribetsu-onsen", "Noboribetsu Onsen town", "onsen", "Noboribetsu", "noboribetsu-onsen-from-sapporo-day-trip-or-night",
    "Hokkaido's best-known onsen town, below Hell Valley; day baths or a night.",
    "The onsen town below Hell Valley. As a day trip by train you have about five and a half hours there: lunch, a day bath at one of the big hotels, and the valley. Stay the night and you can walk the lantern path, lit until 21:30.",
    "Half day", ["onsen", "relax", "daytrip", "nocar"], al=["Noboribetsu", "Noboribetsu Onsen"], t=116, tt="JR Hokuto + Donan bus, ~1h 56m in our sample",
    av=A(reserve="recommended", rnote="Highway bus from Sapporo: online reservation only, December–March.", status="verified", checked="2026-12-13", src="noboribetsu-onsen-from-sapporo-day-trip-or-night", note="A town: each bath keeps its own hours."))
add("oyunuma", "Lake Oyunuma", "nature", "Noboribetsu", "noboribetsu-onsen-from-sapporo-day-trip-or-night",
    "A steaming crater lake above Hell Valley, its surface about 40–50°C.",
    "A crater lake above Hell Valley whose surface stays at about 40–50°C and whose bottom reaches about 130°C. In winter the car park is closed and the trail to the free river footbath can be under snow.",
    "30 min", ["nature", "unreal", "free"], al=["Oyunuma"],
    av=A(status="partial", checked="2026-12-13", src="noboribetsu-onsen-from-sapporo-day-trip-or-night", note="Winter: car park closed; footbath trail may be under snow and is closed at night all year."))
add("lake-toya", "Lake Toya", "nature", "Lake Toya", "noboribetsu-onsen-from-sapporo-day-trip-or-night",
    "A deep caldera lake that almost never freezes: open water, snowy islands and Mount Yotei behind.",
    "A caldera lake with Nakajima island in the middle, inside Shikotsu-Toya National Park. It's about 180 m deep, so it almost never freezes: in winter you get open water with snowy islands and, on a clear day, Mount Yotei behind. To pair it with Hell Valley you need a car or a day tour (about 10 hours).",
    "Half day", ["nature", "views", "beyond"], al=["Toya", "Lake Toya"], car=True,
    av=A(status="unverified", src="noboribetsu-onsen-from-sapporo-day-trip-or-night"))
add("prison-museum", "Abashiri Prison Museum", "sight", "Abashiri", "abashiri-drift-ice-cruise-aurora",
    "On Abashiri's winter sightseeing bus loop with the icebreaker and the drift ice museum.",
    "One of the stops on Abashiri's winter sightseeing bus loop, which links the icebreaker terminal, the station, the Prison Museum and the Okhotsk Drift Ice Museum (¥1,100 day ticket in the 2026 season).",
    "1–2 hours", ["history", "indoor", "beyond"], al=["Prison Museum", "Abashiri Prison"],
    av=A(status="unverified", src="abashiri-drift-ice-cruise-aurora"))
add("drift-ice-museum", "Okhotsk Drift Ice Museum", "sight", "Abashiri", "abashiri-drift-ice-cruise-aurora",
    "On Abashiri's winter sightseeing bus loop with the icebreaker and the Prison Museum.",
    "One of the stops on Abashiri's winter sightseeing bus loop, with the icebreaker terminal, the station and the Prison Museum (¥1,100 day ticket in the 2026 season).",
    "1 hour", ["indoor", "kids", "beyond"], al=["Drift Ice Museum", "Ryuhyo-kan"],
    av=A(status="unverified", src="abashiri-drift-ice-cruise-aurora"))
add("hakodate-xmas", "Hakodate Christmas Fantasy", "event", "Hakodate", "sapporo-to-hakodate-hokuto",
    "A big tree floating in the bay by the Red Brick Warehouses, fireworks at 18:00 every evening.",
    "Every December Hakodate floats a big Christmas tree in the bay by the Red Brick Warehouses, with fireworks at 18:00 every evening, 1–25 December 2026.",
    "Evening", ["festival", "illumination", "night", "romantic", "beyond"], al=["Christmas Fantasy", "Red Brick Warehouses", "Kanemori"], geo="kanemori",
    av=A("event", open=[["2026-12-01", "2026-12-25"]], outside="closed", hours="Fireworks 18:00", status="verified", checked="2026-12-10", src="sapporo-to-hakodate-hokuto"))

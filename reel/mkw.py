import json,re
exec(open('/home/claude/rb/mkp.py').read().split("S='tokyo-to-kyoto-osaka-shinkansen'")[0])
r=json.load(open('/home/claude/rb/g10/ts_full.json'))
def Q(sub):
    k=[k for k in r if sub in k][0]; v=r[k]
    art=v['art'] if v['art'] and 'machine' not in v['art'] else 'Pet'
    lic=v['lic'] if v['lic']!='Public domain' else 'public domain'
    return re.sub(r'\?utm_.*','',v['url'].replace('thumb.wikimedia.org','upload.wikimedia.org'))+f"|{art} ({lic})"
DOH,KAB,YETI,YETI2,OMO,YAK,YAKIN,YAKOD=Q('Dohyo'),Q('Kabukicho'),Q('Snowtown Yeti.JPG'),Q('Shizuoka pref'),Q('Omoide'),Q('Sumida 1'),Q('Inside yakatabune'),Q('nearodaiba')
mk("p4","tokyo-winter-unique-things-to-book","tokyo-winter-4-unique-things","m_tokyostroll.mp3","TOKYO THIS WINTER","Tokyo this winter",
 (["In Tokyo this winter?","4 unique things","to book"],"In Tokyo this winter? Four unique things to book, and why they're worth it.","In Tokyo this winter? 4 unique things to book, and why they're worth it."),
 "Four unique things to book in Tokyo this winter: a sumo show in Shinjuku (there's no tournament in December) with a lottery to step into the ring; a snow day at the foot of Mt Fuji from Shinjuku, with sledding, a beginner ski lesson or skiing; a Shinjuku food night with 15 dishes at 4 local eateries and a guide who orders for you; for two, a dinner cruise on a traditional yakatabune boat with sukiyaki, live shamisen and Tokyo Tower after.",
 ["sumo","snow","15 dishes","for two"],["Shinjuku","sukiyaki","shamisen","sumo","yakatabune"],
 [YETI],
 [([DOH,KAB],[["One: a sumo show in Shinjuku.","One: a sumo show in Shinjuku."],["There's no tournament in December, so this is how you see sumo up close. You might even get to step into the ring.","There's no tournament in December, so this is how you see sumo up close. You might even get to step into the ring."]],("Sumo show, Shinjuku","no tournament in Dec")),
  ([YETI2,YETI],[["Two: a snow day under Mount Fuji.","Two: a snow day under Mount Fuji."],["A day trip from Shinjuku to sled, ski, or take a beginner lesson.","A day trip from Shinjuku to sled, ski, or take a beginner lesson."]],("Snow day under Fuji","sled, ski or a lesson")),
  ([OMO,KAB],[["Three: a food night in Shinjuku.","Three: a food night in Shinjuku."],["Fifteen dishes at four local spots, with a guide who orders for you.","15 dishes at 4 local spots, with a guide who orders for you."]],("Shinjuku food night","15 dishes, 4 local spots")),
  ([YAK,YAKIN,YAKOD],[["Four, for the two of you: a dinner cruise on a traditional boat.","Four, for the two of you: a dinner cruise on a traditional boat."],["Sukiyaki, live shamisen music, and Tokyo Tower after.","Sukiyaki, live shamisen music, and Tokyo Tower after."]],("For two: houseboat dinner cruise","sukiyaki + Tokyo Tower"))],
 [YAK,YETI2],
 ["Comment D M and we'll send you prices and how to book.","Comment DM and we'll send you prices and how to book."],
 "Follow us. Winter Tokyo is better with a plan.",
 "1️⃣ A sumo show in Shinjuku\n🤼 Live bouts, the rituals explained in English, and a lottery to step into the ring. (Tokyo's tournaments are in January, May and September.)\n\n2️⃣ A snow day under Mt Fuji\n❄️🗻 A day trip from Shinjuku: sledding, a beginner ski lesson, or skiing. The snow is machine-made, so it's open even when Tokyo is dry.\n\n3️⃣ A Shinjuku food night\n🍢 15 dishes at 4 local spots, with a guide who orders for you.\n\n4️⃣ For two: a dinner cruise on a traditional boat\n🏮 90 minutes on Tokyo Bay, sukiyaki and live shamisen, then Tokyo Tower.","#Tokyo #TokyoTravel #Sumo #MtFuji #JapanWinter")
PEN,PEN2,BIEI,OTA,OTA2,HELL,HELL2,ILL,ILL2=Q('Penguin 02'),Q('March 2015'),Q('Biei at Dawn'),Q('panoramio (4)'),Q('panoramio (3)'),Q('April 2023 10'),Q('April 2023 11'),Q('184517283'),Q('184517251')
mk("p5","sapporo-winter-day-trips-to-book","sapporo-winter-3-day-trips","m_petals.mp3","SAPPORO THIS WINTER","Sapporo this winter",
 (["In Sapporo this winter?","3 day trips","+ 1 free night out"],"In Sapporo this winter? Three day trips worth booking, plus one free night out.","In Sapporo this winter? 3 day trips worth booking, plus 1 free night out."),
 "Sapporo this winter: a day trip to Asahiyama Zoo's penguin walk (once there's snow, usually from mid to late December), the Blue Pond and Biei's snow fields; Otaru Canal with a snow park; Noboribetsu's steaming Hell Valley and Lake Toya; and for free, the White Illumination and Munich Christmas Market in Odori Park until 25 December.",
 ["penguins","Otaru","Hell Valley","free"],["Sapporo","Asahiyama","Biei","Otaru","Noboribetsu","Toya","Odori"],
 [OTA],
 [([PEN,BIEI,PEN2],[["One: penguins walking in the snow.","One: penguins walking in the snow."],["Asahiyama Zoo, the Blue Pond and Biei's white hills, in one day trip.","Asahiyama Zoo, the Blue Pond and Biei's white hills, in one day trip."]],("Penguins + Blue Pond","Asahiyama Zoo · Biei")),
  ([OTA2,OTA],[["Two: Otaru Canal and a snow park.","Two: Otaru Canal and a snow park."],["Sleds in the morning, the canal in the afternoon. An easy day.","Sleds in the morning, the canal in the afternoon. An easy day."]],("Otaru + snow park","the easy day")),
  ([HELL,HELL2],[["Three: a steaming volcanic valley.","Three: a steaming volcanic valley."],["Noboribetsu's Hell Valley, then Lake Toya.","Noboribetsu's Hell Valley, then Lake Toya."]],("Hell Valley + Lake Toya","volcanoes, south of Sapporo")),
  ([ILL,ILL2],[["And tonight, for free: the White Illumination.","And tonight, for free: the White Illumination."],["Lights and a German Christmas market in Odori Park, until December twenty-fifth.","Lights and a German Christmas market in Odori Park, until 25 December."]],("Free: lights + Xmas market","Odori Park, to 25 Dec"))],
 [ILL,OTA2],
 ["Comment D M and we'll send you prices and how to book.","Comment DM and we'll send you prices and how to book."],
 "Follow us for more Hokkaido tips.",
 "1️⃣ Penguins walking in the snow\n🐧 Asahiyama Zoo, the Blue Pond and Biei's snow fields in one day trip. (The penguin walk starts once there's snow, usually mid–late December, at 11:00 and 14:30.)\n\n2️⃣ Otaru Canal + a snow park\n⛄ Sleds in the morning, the canal in the afternoon. The easy day.\n\n3️⃣ Noboribetsu's Hell Valley + Lake Toya\n♨️ Steaming volcanic vents, then the lake.\n\n🆓 Tonight, free: the White Illumination\n✨ Lights and the Munich Christmas Market in Odori Park, until 25 December.","#Sapporo #Hokkaido #Otaru #AsahiyamaZoo #JapanWinter",kick=("1","2","3","FREE"))

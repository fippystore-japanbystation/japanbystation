# "Our Take" for Osaka and Tokyo (20 Dec 2026, daily Discover task, improvement of the day).
# Same rules as ourtake.py: ONLY from the place's own guide (its "We suggest"/verdict, Suits/Not for lines and checked facts).
# Keys: worth (who it suits / who should skip), best (when), long (how long), combo (combine with), watch (heads-up), src, checked.
OT_RG = {
 # ---------- Osaka ----------
 "osaka-castle": dict(
   worth="Go inside on a first trip: an 8-floor museum and the open deck for ¥1,200. Squeezing it into an afternoon? Skip the ticket: walk in through the Otemon Gate, see the keep from outside, and come back after dark for the lights.",
   best="Close to the 9:00 opening: the upper floors are narrow and get very crowded.", long="About 1.5 hours with the museum.",
   combo="The same ticket opens the Toyotomi Stone Wall Museum. In winter, Osaka Castle Illuminage in Nishinomaru Garden after dark (paid).",
   watch="Closed 28 Dec–1 Jan (the park stays open).", src="osaka-castle-inside-or-just-the-park", checked="6 Dec 2026"),
 "kuromon": dict(
   worth="Worth it before noon, Monday to Saturday, if you graze: tuna first, then the fish streets while the fishmongers are busy. On a Sunday, go one stop south to a local market on a weekday instead, or keep it short.",
   best="Exit 10 at about 9:00 on a weekday or Saturday.", long="1–2 hours.",
   combo="Tuna at Maguro no Entoki, then New Dalny's ¥900 katsu curry if you're still hungry; Kizu Market is one subway stop south.",
   watch="Many fishmongers close by 16:00–17:00 and on Sundays; busiest 26–31 December.", src="kuromon-market-osaka-worth-it", checked="14 Dec 2026"),
 "umeda-sky": dict(
   worth="An open-air roof between two towers, 11 minutes from Osaka Station: you stand outside for the sunset and stay for the city lights.",
   best="In December, be through the 3F entrance by about 16:30: the indoor 40th floor while it's light, the roof for the sunset (16:47–16:57), then the city lights.",
   long="About an hour.", combo="Wonder Christmas Marche at the foot of the building until 25 December.",
   watch="Osaka Amazing Pass covers it only 9:30–15:00 (10% off after), so the sunset slot is a paid visit.", src="umeda-sky-building-from-osaka-station", checked="17 Dec 2026"),
 "cup-noodles": dict(
   worth="For most visitors the ¥500 design-your-own cup is the right pick: no booking, fits half a day, and the museum itself is free. Book the 70-minute Chicken Ramen workshop only if you want real cooking.",
   best="Any day but Tuesday (closed); entry until 15:30.", long="Half a day including the train from Umeda.",
   combo="Itami Sky Park's runway views are on the same side of the city.",
   watch="Closed Tuesdays and over New Year.", src="cup-noodles-museum-ikeda", checked="23 Nov 2026"),
 "minoh-falls": dict(
   worth="Osaka's easiest forest escape for anyone fine with 45 minutes of gentle uphill. Not for a late-November weekend, when crowds slow the path.",
   best="The 13:00 train from Osaka-umeda: at the falls by about 14:15, back at Minoh Station around 15:30, before dark. On 24–27 December go later for the Christmas light-up (sunset to 21:00).",
   long="Half a day.", combo="Momiji tempura on the way up; Katsuo-ji's daruma temple is about 80 minutes further on foot.",
   watch="Leaving at 13:00 gives only about 20 minutes at the falls; leave Umeda by 11:00 if the waterfall is the priority.", src="minoh-falls-autumn-afternoon", checked="15 Dec 2026"),
 "kaiyukan": dict(
   worth="Osaka's big aquarium and the indoor pick for a rainy day. Plan dinner around it: the aquarium and the food court next door both close at 20:00.",
   best="From 17:00 for the night lighting, leaving by about 19:30.", long="2–3 hours.",
   combo="Dinner at CHIKKO YOKOCHO, 2 minutes from Osakako Station, open to 23:00 Tuesday to Saturday.",
   watch="On Sundays and holidays CHIKKO YOKOCHO's last order is 21:30, and it lists no Monday hours. Kaiyukan is closed 13–14 January 2027.", src="kaiyukan-dinner-after-the-aquarium", checked="9 Dec 2026"),
 "nifrel": dict(
   worth="Go when you can spend at least two hours on the whole outing from Umeda (more from Namba). Good for families and anyone already shopping at Expo City or visiting Expo '70 Commemorative Park.",
   best="A weekday after 15:00, when it's calmer and entry is no longer capped.", long="1–1.5 hours inside.",
   combo="Expo '70 Commemorative Park and the Tower of the Sun next door.",
   watch="Closed 19–20 January 2027.", src="nifrel-two-hours", checked="16 Dec 2026"),
 "arima-onsen": dict(
   worth="The easy winter hot-spring day from Osaka, with rust-brown 'gold' water. A soak at Kin no Yu is enough for most; a ryokan lunch-and-bath plan if you want a slow day.",
   best="A weekday, when Kin no Yu is ¥650 instead of ¥800, and not on its closed 2nd and 4th Tuesdays.", long="Half a day.",
   combo="Rokkosan Snow Park in the morning (December–early March), or Gin no Yu's clear water as a second bath.",
   watch="The last direct bus back to Umeda leaves around 17:33 on weekdays; trains run later.", src="arima-onsen-day-bath-or-overnight", checked="9 Dec 2026"),
 # ---------- Tokyo ----------
 "sensoji": dict(
   worth="Come after dinner if photos are the point: the gates, pagoda and main hall are lit and the paths are quieter. Come at opening if you want to go inside the main hall without crowds. Midday is for Nakamise snacks and souvenirs.",
   best="6:30 (October–March) for the hall, or after dark until about 23:00 for the lights.", long="About an hour.",
   combo="Breakfast at MISOJYU (¥850 miso soup set from 8:00) after an early visit.",
   watch="The main hall closes at 17:00, and the Nakamise stalls aren't open early.", src="sensoji-morning-or-evening", checked="23 Nov 2026"),
 "shibuya-sky": dict(
   worth="Tokyo's open-air rooftop over the Shibuya crossing. Worth the ¥3,400 sunset slot if you book it: when a slot sells out online, the counter can't sell it either.",
   best="The slot starting about 45 minutes before sunset (around 16:30 in December), booked online two weeks ahead.", long="About an hour.",
   combo="Hachiko Exit for the crossing at street level afterwards.",
   watch="The roof can close for wind or rain: keep the cancellation option. Closed 1 January. Wear a hooded coat.", src="shibuya-sky-tickets-sunset", checked="14 Dec 2026"),
 "teamlab-planets": dict(
   worth="One teamLab is enough for most trips, and we'd make it Planets: you walk barefoot through water up to your knees. Indoors, so it works on a cold or wet day.",
   best="An early slot.", long="About 2 hours.",
   watch="Wear trousers you can roll above the knee and leave the big bag at the hotel. Closed 14 January and 4 February 2027.", src="teamlab-planets-or-borderless", checked="12 Dec 2026"),
 "skytree": dict(
   worth="The highest view in Tokyo. Pick it over Tokyo Tower when the view itself is the point; Tokyo Tower suits a night view after dinner without a time slot.",
   best="Late afternoon, booked online the day before.", long="About 1.5 hours.",
   combo="Sumida Aquarium in the same complex, good with children.",
   watch="Counter tickets on the day cost ¥500 more and counter sales can stop when it's busy.", src="tokyo-skytree-or-tokyo-tower", checked="13 Dec 2026"),
 "meiji-jingu": dict(
   worth="Tokyo's great forest shrine, free, and an easy hour from Harajuku Station. The museum is worth adding on any day but Thursday.",
   best="Arrive at JR Harajuku around 9:00. In winter don't leave it for the afternoon: the gates shut at 16:00 in December.", long="1 hour, 2 with the Inner Garden and the museum.",
   combo="Takeshita Street once, then gyoza near Omotesando.",
   watch="Tokyo's busiest New Year shrine: open all night on 31 December and packed on 1 January.", src="meiji-jingu-harajuku-hours-how-long", checked="14 Dec 2026"),
 "tsukiji": dict(
   worth="Tsukiji's outer market for a seafood breakfast-to-lunch. On a Sunday or a Wednesday, make Ameyoko your market instead: it opens daily.",
   best="9:00–13:00 on a Monday, Tuesday, Thursday, Friday or Saturday.", long="1–2 hours.",
   combo="Fresh tamagoyaki at Tsukiji Yamachou first; Togoshi Ginza or Sunamachi for an afternoon that feels like a normal Tokyo day.",
   watch="Closed Sundays, holidays and most Wednesdays; over New Year open 27–30 December, closed 31 December–4 January.", src="tokyo-markets-tsukiji-ameyoko-togoshi-sunamachi", checked="11 Dec 2026"),
 "kamakura": dict(
   worth="A good half day out of Tokyo from a noon start: the Great Buddha and Hasedera, the winter sunset by the sea, then the big shrine. One train, no change.",
   best="Leave Tokyo at 11:36 on the JR Yokosuka Line; in winter the sun sets around 16:30, just as Hase closes, so the day flows on its own.", long="Half a day.",
   combo="Enoden to Hase, sunset at Inamuragasaki, then Tsurugaoka Hachimangu (gates open until 20:00).",
   watch="Great Buddha last entry 16:45 and Hasedera 16:30 from October to March.", src="kamakura-from-noon-temples-or-sunset", checked="24 Nov 2026"),
 "tocho": dict(
   worth="The free alternative to the paid towers. Best for a late afternoon or early evening; not for a rainy or very hazy day.",
   best="Late afternoon: sunset, then the city lights, and the projection on the building after dark.", long="About 45 minutes.",
   combo="Dinner on the west side of Shinjuku; Shinjuku Gyoen instead if your free time starts by 14:00 on a dry day.",
   watch="Expect a 20–30 minute lift queue; last entry 21:30.", src="shinjuku-two-hours-before-dinner", checked="23 Nov 2026"),
}

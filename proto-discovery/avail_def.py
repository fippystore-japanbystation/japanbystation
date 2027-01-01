# Unified availability for every place. One structure, used by Discover, Explore, Search, Map, Saved and Plan.
# kind: place | experience | event | stay | station
# open: list of [from, to] periods when it operates (None = not seasonal)
# outside: what we know outside `open`: "closed" (verified) or "unknown"
# closed: specific closed dates [from, to] (inclusive)
# weekly: recurring closures [[weekday 0=Sun..6=Sat, from or None, to or None]]
# events: things that happen AT the place; they never change whether the place itself is open
# reserve: None | "required" | "recommended", with rnote
# status: "verified" (opening info checked in our guide) | "partial" | "unverified"
# checked / src: last check date and the guide the facts come from
def A(kind="place", open=None, outside="unknown", closed=(), weekly=(), events=(), reserve=None, rnote="", hours="", price="", status="unverified", checked="", src="", note=""):
    return dict(kind=kind, open=[list(x) for x in open] if open else None, outside=outside, closed=[list(x) for x in closed], weekly=[list(x) for x in weekly],
                events=[dict(e) for e in events], reserve=reserve, rnote=rnote, hours=hours, price=price, status=status, checked=checked, src=src, note=note)
E = lambda name, d1, d2, note="", approx=False: dict(name=name, d=[d1, d2], note=note, approx=approx)

AV = {
"otaru-canal": A(hours="Lamps lit from dusk (about 16:00 in Dec)", price="Free", status="verified", checked="2026-11-25", src="otaru-from-sapporo-half-day-or-overnight",
   events=[E("Otaru Snow Light Path", "2027-02-06", "2027-02-13", "Candles along the canal, 17:00–21:00")], note="Public canal path, open at all hours."),
"otaru-snow-light": A("event", open=[["2027-02-06", "2027-02-13"]], outside="closed", hours="17:00–21:00", price="Free", status="verified", checked="2026-12-14", src="otaru-snow-light-path-2027"),
"sankaku-market": A(closed=[["2027-01-01", "2027-01-01"]], hours="6:00–17:00", status="verified", checked="2026-11-25", src="otaru-from-sapporo-half-day-or-overnight"),
"otaru-aquarium": A(open=[["2026-12-12", "2027-02-23"]], closed=[["2026-11-24", "2026-12-11"], ["2027-02-24", None]], hours="10:00–16:00 (last entry 15:30)", price="Adults ¥1,300 · school kids ¥500 · 3+ ¥300", status="verified", checked="2026-12-11", src="otaru-aquarium-in-winter-with-kids",
   events=[E("Penguin walk on the snow", "2026-12-12", "2027-02-23", "11:30, 12:40, 13:30, 14:40"), E("Winter Guide walk (grade 5+)", "2027-01-20", "2027-02-07", "Selected days, book ahead")], note="Closes from 24 February until the spring season; the 2027 reopening date isn't out yet."),
"nikka-yoichi": A(closed=[["2026-12-23", "2027-01-07"]], hours="Closes 16:15 (last walk-in 15:30)", price="Free tour and museum", reserve="required", rnote="Free guided tour: booking only, up to four weeks ahead. Walk-ins can still see the museum.", status="verified", checked="2026-12-09", src="yoichi-whisky-distillery-from-otaru"),
"asahiyama-zoo": A(open=[["2026-11-11", "2027-04-07"]], closed=[["2026-12-30", "2027-01-01"]], hours="10:30–15:30 (last entry 15:00)", price="Adults ¥1,000 · junior high and under free", status="verified", checked="2026-12-03", src="asahiyama-zoo-in-winter-from-sapporo",
   events=[E("Penguin walk", "2026-12-20", "2027-03-15", "11:00 and 14:30, once there's enough snow", True), E("Open after dark", "2027-02-05", "2027-02-07", "Until 20:30")], note="Winter season dates; the zoo is closed between seasons."),
"blue-pond": A(price="Free", status="partial", checked="2026-12-11", src="biei-blue-pond-winter-from-sapporo", events=[E("Winter light-up", "2026-10-22", "2027-04-21", "Every night, from 16:30 in December")], note="Light-up dates verified; access to the pond outside the light-up not checked."),
"shirahige-falls": A(status="unverified", src="biei-blue-pond-winter-from-sapporo"),
"ningle-terrace": A(status="unverified", src="furano-in-winter-from-sapporo", note="Best just as it gets dark; shop hours not in our guide."),
"furano-cheese": A(closed=[["2026-12-31", "2027-01-03"]], hours="Closes 16:00 in winter", price="Free entry", status="verified", checked="2026-12-10", src="furano-in-winter-from-sapporo"),
"furano-winery": A(closed=[["2026-12-26", "2027-01-05"]], weekly=[[0, "2027-01-01", "2027-01-31"]], price="Free tasting", status="verified", checked="2026-12-10", src="furano-in-winter-from-sapporo"),
"jigokudani": A(hours="Open at all hours · lantern path lit to 21:30", price="Free", status="verified", checked="2026-12-13", src="noboribetsu-onsen-from-sapporo-day-trip-or-night"),
"jozankei": A(price="Kappa Liner bus ¥1,700 one way (¥1,460 booked online)", reserve="recommended", rnote="Kappa Liner bus: reservations close at 17:00 the day before.", status="verified", checked="2026-12-08", src="sapporo-extra-day-otaru-jozankei-asahikawa",
   events=[E("Jozankei Yukitoro lights", "2027-01-20", "2027-02-28", "18:00–21:30, free")], note="An onsen town: always reachable; each hotel and bath keeps its own hours."),
"hoheikyo": A(hours="10:00–22:30 (last entry 21:45), open every day", price="Adults ¥1,300", reserve="recommended", rnote="Kappa Liner bus: reservations close at 17:00 the day before.", status="verified", checked="2026-12-08", src="sapporo-extra-day-otaru-jozankei-asahikawa"),
"shikotsu-ice": A("event", open=[["2027-01-30", "2027-02-23"]], outside="closed", hours="From 10:00 · lit 16:30–20:00", price="¥1,000 weekdays · ¥3,000 weekends", reserve="recommended", rnote="Blue Liner bus: all seats reserved, bookings close 20:30 the day before.", status="verified", checked="2026-12-12", src="lake-shikotsu-ice-festival-2027"),
"shiroi-koibito": A(closed=[["2027-01-01", "2027-01-02"]], hours="Factory last visitors 16:30 · lights from 16:00", price="Lights free", status="verified", checked="2026-12-05", src="shiroi-koibito-park-winter-illumination-2026",
   events=[E("Winter illumination", "2026-12-01", "2027-03-31", "Free, from 16:00")]),
"beer-museum": A(closed=[["2026-12-31", "2026-12-31"]], hours="11:00–18:00 (last entry 17:30)", price="¥1,000 self-guided · ¥2,000 tour with two beers", status="partial", checked="2026-12-04", src="sapporo-beer-museum-and-beer-garden", note="The museum also lists New Year closures and occasional days off."),
"beer-garden": A(closed=[["2026-12-31", "2026-12-31"]], price="From ¥4,500 for 120 minutes", reserve="recommended", rnote="You can book your table ahead.", status="partial", checked="2026-12-04", src="sapporo-beer-museum-and-beer-garden", note="Poplar Hall: renovation until 25 December, full reopening 1 January 2027."),
"odori-park": A(price="Free", status="verified", checked="2026-11-25", src="sapporo-in-december-2026", note="A public park: always open. Its events have their own dates.",
   events=[E("White Illumination", "2026-11-20", "2026-12-25", "Lights from about 16:30"), E("Munich Christmas Market", "2026-11-20", "2026-12-25", "11:00–21:00"), E("Sapporo Snow Festival", "2027-02-04", "2027-02-11", "Sculptures lit to 22:00")]),
"tv-tower": A(status="unverified", src="sapporo-where-to-stay-first-trip"),
"moiwa": A(closed=[["2026-12-31", "2027-01-01"], ["2027-03-29", "2027-04-28"]], hours="Last ride up 21:30", price="¥2,100 return", status="verified", checked="2026-12-06", src="mount-moiwa-ropeway-night-view"),
"nijo-market": A(hours="Restaurants to 21:00", status="verified", checked="2026-12-07", src="sapporo-where-locals-eat", note="Open every day."),
"curb-market": A(hours="Restaurants from 7:00 · closes 17:00", status="verified", checked="2026-12-07", src="sapporo-where-locals-eat", note="Open every day."),
"dome-snow": A(open=[["2026-12-19", "2027-02-28"]], outside="closed", price="¥2,200 with sleds and tubes", status="verified", checked="2026-12-09", src="sapporo-snow-fun-without-skiing"),
"takino": A(open=[["2026-12-23", "2027-03-31"]], outside="closed", price="Free entry", status="partial", checked="2026-12-09", src="sapporo-snow-fun-without-skiing", note="Season dates approximate; the 200 m tube course only opens once there's enough snow."),
"teine": A(open=[["2026-12-15", "2027-03-15"]], outside="closed", hours="Snow play 10:00–15:00", price="Snow-Land ¥2,300 · 1-day lift ¥9,800 (¥8,800 online)", status="partial", checked="2026-12-31", src="sapporo-teine-ski-snowboard-or-sled", note="Mid-December to about mid-March (approximate)."),
"tomamu-ice": A("event", open=[["2026-12-20", "2027-03-10"]], outside="closed", hours="17:00–22:00 (last entry 21:30)", price="¥600 · free for resort guests", status="verified", checked="2026-12-08", src="tomamu-ice-village-2026-2027", events=[E("Ice church and ice hotel open", "2027-01-20", "2027-03-10", "")]),
"sounkyo-ice": A("event", open=[["2027-01-23", "2027-03-07"]], outside="closed", hours="Until 21:30 (last entry 21:15)", price="¥1,000", status="verified", checked="2026-12-12", src="sounkyo-ice-waterfall-festival-2027"),
"abashiri-aurora": A("experience", open=[["2027-01-20", "2027-03-31"]], outside="closed", price="¥7,000", reserve="recommended", rnote="Book the boat and your room together in February.", status="verified", checked="2026-12-10", src="abashiri-drift-ice-cruise-aurora", note="No icebreaker sailings at all outside the season."),
"hakodate-asaichi": A(hours="Best 7:00–9:00", status="partial", checked="2026-12-05", src="hakodate-morning-market-breakfast", note="Open all year, but each shop has its own days off."),
"mt-hakodate": A(price="¥1,800 return", status="unverified", src="sapporo-to-hakodate-hokuto"),
"goryokaku": A(hours="Inside the moat 5:00–18:00 Nov–Mar, 5:00–19:00 Apr–Oct", status="unverified", src="hokkaido-cherry-blossom-may-goryokaku-matsumae", events=[E("Cherry blossom", "2027-04-15", "2027-05-10", "Full bloom 20 Apr in 2026 (normal 2 May)", True)], note="A park and fort: the blossom dates are for the trees, not opening hours."),
"matsumae-castle": A(status="unverified", src="hokkaido-cherry-blossom-may-goryokaku-matsumae", events=[E("Cherry blossom", "2027-04-18", "2027-05-10", "About 10,000 trees of 250 varieties", True)], hours="Castle museum 9:00–17:00 (last entry 16:30), 10 April to 10 December; closed in winter", price="Castle museum: adults ¥360, children ¥240", note="AUDIT 1 Jan 2027, town.matsumae.hokkaido.jp/bunkazai/detail/00001504.html: museum closed 11 Dec–9 Apr, reopens 10 Apr 2027; the park stays open."),
"park-hyatt-niseko": A("stay", status="partial", checked="2026-12-09", src="park-hyatt-niseko-hanazono-ski-stay", events=[E("Night skiing", "2026-12-12", "2027-03-22", "16:00–20:00")]),
"daimaru-sapporo": A(closed=[["2027-01-01", "2027-01-02"]], status="verified", checked="2026-12-05", src="daimaru-sapporo-food-hall"),
}

# V2.4 (17 Dec): Hokkaido first round completed from the queue. Every fact is copied from the guide in g.
from avail_def import A, E
N2 = []
def add(id, n, ty, area, g, why, intro, v, tags, al=(), car=False, t=None, tt=None, season="All year", hl=(), av=None, geo=None, img=None, credit=None):
    N2.append(dict(id=id, n=n, ty=ty, area=area, g=g, why=why, intro=intro, v=v, tags=list(tags), al=list(al), car=car, t=t, tt=tt, season=season, hl=list(hl), av=av or A(src=g), geo=geo, img=img, credit=credit))

SX = "sapporo-station-which-exit"
add("clock-tower", "Sapporo Clock Tower", "sight", "Sapporo", SX,
    "Sapporo's wooden clock tower, about 10 minutes on foot from the South exit; ¥350.",
    "The small wooden clock tower is one of Sapporo's best-known sights, about 10 minutes on foot from Sapporo Station's South exit. It's a short stop, so pair it with Odori Park or the TV Tower a few blocks away.",
    "30 min", ["nocar", "indoor", "photo"], al=["Clock Tower", "Tokeidai", "Sapporo Tokeidai"],
    hl=["South exit, then about 10 minutes on foot", "Open 8:45–17:10", "Entry ¥350"],
    av=A(hours="8:45–17:10", price="¥350", status="verified", checked="2026-11-25", src=SX))
add("yoshitsune", "Yoshitsune (jingisukan, North side)", "food", "Sapporo", SX,
    "A small jingisukan place about 330 m north of the station; online booking only, cash only.",
    "A small jingisukan (grilled lamb) restaurant at Kita 7 Nishi 5, about 330 m north of Sapporo Station. Tabelog lists about ¥4,000–4,999 a head. Seats are by online reservation only, so book before you fly. Cash only, and smoking is allowed inside.",
    "1–2 hours", ["nocar", "food", "local"], al=["Yoshitsune"],
    hl=["Kita 7 Nishi 5, about 330 m north of the station", "17:00–22:30", "Closed Wednesdays and Sundays", "Online reservations only · cash only · smoking allowed"],
    av=A(hours="17:00–22:30", weekly=[[3, None, None], [0, None, None]], price="About ¥4,000–4,999 a head", reserve="required", rnote="Online reservations only.", status="verified", checked="2026-11-25", src=SX))
WS = "sapporo-where-to-stay-first-trip"
add("meidai-nigirimeshi", "Meidai Nigirimeshi (Susukino Market)", "food", "Sapporo", WS,
    "Hand-made onigiri in a corner of Susukino Market, open around the clock.",
    "A tiny onigiri counter in a corner of Susukino Market that never closes. Order the soy-sauce style with cod roe and butter, the one Sapporo's tourism office recommends, with a bowl of tonjiru pork soup. It works after a late night out and before an early train.",
    "20 min", ["nocar", "food", "late", "breakfast", "local", "budget"], al=["Meidai Nigirimeshi", "Susukino Market"],
    hl=["Open 24 hours", "Order: soy-sauce onigiri with cod roe and butter, plus tonjiru"],
    av=A(hours="Open 24 hours", status="verified", checked="2026-11-23", src=WS))
NA = "new-chitose-airport-to-sapporo"
add("kikuyo-chitose", "Hakodate Kikuyo Shokudo (New Chitose Airport)", "food", "New Chitose Airport", NA,
    "Hakodate's 1956 seafood-bowl shop, on the 3rd floor of the domestic terminal; 11:00–20:00.",
    "Kikuyo Shokudo started at Hakodate's morning market in 1956 and is known for seafood rice bowls, especially the build-your-own Okonomi-Don. Its New Chitose branch is on the third floor of the domestic terminal, so it works as a first lunch on arrival or a last one before you fly.",
    "45 min", ["nocar", "food", "airport"], al=["Kikuyo Shokudo", "Kikuyo"],
    hl=["Domestic Terminal 3F", "11:00–20:00", "Try the build-your-own Okonomi-Don"],
    av=A(hours="11:00–20:00", status="verified", checked="2026-11-24", src=NA), geo="airport-onsen")
add("ramen-dojo-chitose", "Hokkaido Ramen Dojo (New Chitose Airport)", "food", "New Chitose Airport", "new-chitose-airport-before-your-flight-home",
    "A whole street of Hokkaido ramen shops on the domestic terminal's 3rd floor, before security.",
    "The third floor of New Chitose's domestic terminal has a street of ramen shops from around Hokkaido: Ebisoba Ichigen's shrimp ramen, Ajisai's clear Hakodate salt ramen and Baikoken's Asahikawa soy ramen. It's before security, so it fits the last hour before a flight.",
    "45 min", ["nocar", "food", "airport"], al=["Ramen Dojo", "Ebisoba Ichigen", "Ajisai", "Baikoken"],
    hl=["Domestic Terminal 3F, before security", "Shops open about 9:00–9:30, last orders 20:00", "Ebisoba Ichigen (shrimp) · Ajisai (Hakodate salt) · Baikoken (Asahikawa soy)"],
    av=A(hours="About 9:00–20:00 (last orders)", status="verified", checked="2026-12-10", src="new-chitose-airport-before-your-flight-home"), geo="airport-onsen")
NB = "noboribetsu-onsen-from-sapporo-day-trip-or-night"
add("sagiriyu", "Yumoto Sagiriyu (public bath)", "onsen", "Noboribetsu", NB,
    "Noboribetsu's public bath: the cheapest soak in town at ¥550, 9:00–21:00.",
    "Noboribetsu's public bathhouse uses the same hot spring as the big hotels for a fraction of the price. It's the easy choice on a day trip if you only want a soak, not a hotel spa.",
    "1 hour", ["onsen", "nocar", "budget", "daytrip"], al=["Sagiriyu", "Yumoto Sagiriyu"],
    hl=["¥550", "9:00–21:00", "In the onsen town, below Hell Valley"],
    av=A(hours="9:00–21:00", price="¥550", status="verified", checked="2026-12-09", src=NB), geo="noboribetsu-onsen")
add("onibi-no-michi", "Onibi no Michi (Hell Valley lanterns)", "experience", "Noboribetsu", NB,
    "After dark the path into Hell Valley is lit with flickering lanterns, every night, free.",
    "From sunset to 21:30 every day of the year, the path into Noboribetsu's Hell Valley becomes Onibi no Michi, lit with flickering lanterns. It's free, and it's the best reason to stay the night: the 16:18 bus back to the station leaves before it starts.",
    "30 min", ["onsen", "night", "free", "photo", "nocar"], al=["Onibi no Michi", "Onibi-no-michi"],
    hl=["Sunset to 21:30, every day", "Free", "Stay the night, or take the 19:10 bus (back in Sapporo 21:41)"],
    av=A(hours="Sunset–21:30", price="Free", status="verified", checked="2026-12-09", src=NB), geo="jigokudani")
SE = "sapporo-extra-day-otaru-jozankei-asahikawa"
add("yukitoro", "Jozankei Yukitoro 2027", "event", "Jozankei", SE,
    "A new light walk through Jozankei Gensen Park and Tsukimi Bridge, 20 Jan–28 Feb 2027, free.",
    "Jozankei's winter light walk lights up Gensen Park and Tsukimi Bridge in the onsen town. It's a new, quieter version: the handmade snow-candle event ran for 15 years and ended in February 2026, so don't expect the old candles.",
    "1 hour", ["winter", "illumination", "free", "night", "onsen", "plan-jan", "plan-feb"], al=["Yukitoro", "Yukitoro 2027", "Jozankei Gensen Park", "Tsukimi Bridge"],
    season="20 Jan – 28 Feb 2027",
    hl=["20 January – 28 February 2027", "18:00–21:30 (last entry 21:15)", "Free", "Not the old snow-candle event, which ended in 2026"],
    av=A("event", open=[["2027-01-20", "2027-02-28"]], outside="closed", hours="18:00–21:30 (last entry 21:15)", price="Free", status="verified", checked="2026-12-05", src=SE), geo="jozankei")
SF = "sapporo-snow-festival-2027"
add("snow-sports-park", "Sapporo Snow Sports Park 2027", "event", "Sapporo", SF,
    "A winter sports event at Daiwa House Premist Dome, 12–14 February 2027, right after the Snow Festival.",
    "One more event straight after the Snow Festival: Sapporo Snow Sports Park 2027 runs at Daiwa House Premist Dome (the Sapporo Dome) on 12–14 February.",
    "Half day", ["winter", "snowplay", "kids", "plan-feb"], al=["Snow Sports Park", "Premist Dome", "Sapporo Dome"],
    season="12–14 Feb 2027",
    hl=["12–14 February 2027", "Daiwa House Premist Dome"],
    av=A("event", open=[["2027-02-12", "2027-02-14"]], outside="closed", status="partial", checked="2026-12-14", src=SF, note="Hours and prices aren't in our guide yet."), geo="dome-snow")
SK = "sounkyo-ice-waterfall-festival-2027"
add("taisetsu-dam-lake", "Taisetsu Dam Lake winter park", "experience", "Sounkyo", SK,
    "A normally closed dam lake that opens for 30 days as a frozen-lake park: tubing, ice fishing, a 300 m slider.",
    "About 20 minutes by car from Sounkyo, Taisetsu Dam Lake is normally a restricted area. For 30 days it opens as a frozen-lake winter park with snow tubing, ice fishing in tents, fat bikes and a 300 m slider from the birch forest onto the ice. Play on the lake by day, then the ice festival in the village at night.",
    "Half day", ["winter", "snowplay", "kids", "unreal"], al=["Taisetsu Dam", "Taisetsu Dam Lake", "Taisetsuko"], car=True,
    season="13 Jan – 11 Feb 2027",
    hl=["13 January – 11 February 2027, 10:00–16:00", "Entry ¥3,000 for adults living overseas (¥2,000 Japan residents)", "Children 6–11 ¥2,000 / ¥1,000, under 6 free", "Slider ¥1,000 a ride or ¥2,000 a day", "About 20 minutes by car from Sounkyo"],
    av=A("event", open=[["2027-01-13", "2027-02-11"]], outside="closed", hours="10:00–16:00", price="¥3,000 adults from overseas · ¥2,000 Japan residents", status="verified", checked="2026-12-12", src=SK))
add("wakasagi-barato", "Wakasagi ice fishing (Barato River)", "experience", "Sapporo", "ice-fishing-near-sapporo-wakasagi",
    "Fishing for smelt through a hole in the ice, 30–40 minutes by car from Sapporo; easiest on a half-day tour.",
    "Barato River, on the Ishikari side of Sapporo, is the easy place for a first try at wakasagi (smelt) ice fishing, and it fills with colourful tents on winter weekends. Without a car a half-day tour is by far the easiest way. Lake Shinotsu, about an hour out, is the other well-known spot.",
    "Half day", ["winter", "snowplay", "kids", "local"], al=["Barato River", "Barato", "wakasagi", "ice fishing", "Lake Shinotsu"], car=True,
    season="Depends on the ice (last winter 27 Dec – 23 Mar)",
    hl=["30–40 minutes by car from Sapporo", "Last winter one operator ran 27 Dec 2025 – 23 Mar 2026", "In a mild winter the ice comes later and goes earlier: check the week you go"],
    av=A("experience", status="partial", checked="2026-12-13", src="ice-fishing-near-sapporo-wakasagi", note="Season depends on the ice; check your tour's dates the week you go."))
FL = "furano-lavender-biei-blue-pond-from-sapporo"
add("lavender-east", "Lavender East (Farm Tomita)", "nature", "Furano", FL,
    "One of Japan's largest lavender fields, grown for perfume oil, open only in the season.",
    "Lavender East belongs to Farm Tomita but sits 4 km away, with the Tokachi mountains behind it. It's one of the largest lavender fields in Japan, grown for perfume oil, and only opens in the season. A tractor bus does a 15–20 minute loop. Without a car, take a taxi from Nakafurano, about 7 minutes from the main farm.",
    "1 hour", ["summer", "views", "photo", "plan-jun", "plan-jul"], al=["Lavender East"], car=True,
    season="19 Jun – 19 Jul 2027",
    hl=["19 June – 19 July 2027, 9:30–16:30", "Tractor bus loop ¥500, 15–20 min", "Taxi from Nakafurano, about 7 min"],
    av=A("event", open=[["2027-06-19", "2027-07-19"]], outside="closed", hours="9:30–16:30", price="Tractor bus ¥500", status="verified", checked="2026-12-15", src=FL))
NS = "niseko-first-ski-trip-from-new-chitose"
add("niseko-united", "Niseko United (four ski areas)", "experience", "Niseko", NS,
    "Grand Hirafu, Hanazono, Niseko Village and Annupuri on one mountain and one lift pass.",
    "Niseko's four resorts share one mountain and one ticket, the Niseko United All Mountain pass. Multi-day passes are for consecutive days only, and passes are non-transferable: lift patrol checks the person using it bought it.",
    "Full day", ["winter", "ski"], al=["Niseko United", "Grand Hirafu", "Hanazono", "Niseko Village", "Annupuri", "All Mountain pass"],
    season="Ski season",
    hl=["12–23 Dec and 1–22 Mar: adults ¥12,600 a day, children 4–12 ¥7,600", "24 Dec – 28 Feb (peak): adults ¥13,500, children ¥8,100", "Ages 13–15 and 65+: ¥10,700 / ¥11,500", "Multi-day passes are consecutive days only; no swapping passes"],
    av=A("experience", price="All Mountain pass from ¥12,600 a day", status="verified", checked="2026-12-10", src=NS), geo="park-hyatt-niseko")
add("showa-shinzan", "Showa-shinzan", "nature", "Lake Toya", "sapporo-winter-day-trips-to-book",
    "A volcano that rose out of a wheat field in the 1940s, by Lake Toya.",
    "Showa-shinzan is a young volcano beside Lake Toya that rose out of a wheat field in the 1940s. Most visitors see it on the Noboribetsu Hell Valley and Lake Toya day tour from Sapporo, which stops here after the lake.",
    "30 min", ["nature", "views", "daytrip", "photo"], al=["Showa-shinzan", "Showa Shinzan"], car=True,
    hl=["Stop on the Hell Valley + Lake Toya day tour from Sapporo"], geo="lake-toya")
LX = "hokkaido-luxury-hotels-winter"
add("windsor-toya", "The Windsor Hotel Toya", "stay", "Lake Toya", LX,
    "A hilltop hotel above Lake Toya, with the lake on one side and the sea on the other.",
    "The Windsor stands alone on a ridge next to Shikotsu-Toya National Park; world leaders stayed here for the 2008 G8 summit. The lobby lounge is built around tall windows and there's a branch of the Kyoto restaurant Kitcho inside. In winter you can try cross-country skiing and snow tubing at the hotel.",
    "Overnight", ["stay", "views", "romantic", "luxury"], al=["Windsor Hotel Toya", "The Windsor"],
    hl=["Best for couples and anyone who doesn't ski", "Kitcho restaurant inside", "Remote: no popping out to town", "Hokuto limited express Sapporo → Toya about 1 h 55 min"],
    av=A("stay", src=LX), geo="lake-toya")
add("hilton-niseko", "Hilton Niseko Village", "stay", "Niseko", LX,
    "The easy family ski hotel at the base of Mount Niseko Annupuri, gondola beside it.",
    "The Hilton sits at the south base of Mount Niseko Annupuri, with the Niseko Village gondola right beside it. It has more than 500 rooms, so the restaurants, ski hire and space families need, and its hot-spring bath faces Mount Yotei.",
    "Overnight", ["stay", "ski", "kids", "onsen"], al=["Hilton Niseko", "Hilton Niseko Village"],
    hl=["Gondola to the top in about 10 minutes", "Onsen bath facing Mount Yotei; ask for the Yotei side", "Coaches from New Chitose or Sapporo about 2 hours"],
    av=A("stay", src=LX), geo="park-hyatt-niseko")
add("risonare-tomamu", "Risonare Tomamu", "stay", "Tomamu", LX,
    "All-suite ski hotel: every room 100 m² or more, with its own sauna and a jet bath by the window.",
    "Risonare Tomamu is Hoshino Resorts' all-suite tower at Tomamu. Every room is 100 m² or more, with a separate living room, a private sauna and a jet bath by the window. Winter means Ice Village, a dozen lit ice domes, and from 20 January an Ice Hotel for one party a night.",
    "Overnight", ["stay", "ski", "kids", "winter"], al=["Risonare", "Risonare Tomamu"],
    hl=["Suites of 100 m²+, private sauna", "Ice Village on winter nights", "Ski-in/ski-out, plenty for non-skiers"],
    av=A("stay", src=LX), geo="tomamu-ice")
add("akan-tsuruga", "Akan Yuku no Sato Tsuruga", "stay", "Lake Akan", LX,
    "Onsen hotel on the shore of frozen Lake Akan, with a rooftop bath and glass-domed sauna.",
    "Far out in eastern Hokkaido, Lake Akan is famous for marimo moss balls and for the Ainu. Tsuruga stands on the shore; the best rooms are in the Bekkan annex, some with their own hot-spring bath over the lake. On the 8th floor there's a rooftop bath with a glass-domed sauna, and the Ainu village Akanko Ainu Kotan is a few minutes' walk away.",
    "Overnight", ["stay", "onsen", "winter", "beyond"], al=["Tsuruga", "Akan Tsuruga", "Akanko Ainu Kotan", "Lake Akan"],
    hl=["Rooftop bath and glass-domed sauna on 8F", "Bekkan annex rooms with private onsen", "Akanko Ainu Kotan (craft shops, Ikor theatre) a few minutes' walk"],
    av=A("stay", src=LX))

# 19 Dec 2026 (daily Discover task, winter focus)
SJ = "sapporo-half-day-winter-ski-jump-sleigh-skiing"
add("okurayama", "Okurayama Ski Jump and Sapporo Olympic Museum", "views", "Sapporo", SJ,
    "Ride a chairlift up the 1972 Olympic ski jump to a 307 m viewpoint over Sapporo, then try the jump on a simulator.",
    "Okurayama is the large hill from the 1972 Winter Olympics, still used for World Cup events. A chairlift takes you up beside the slope to a viewpoint at 307 m, where you look down the ramp the jumpers see with the whole city behind it. The Sapporo Olympic Museum at the bottom has simulators: a ski jump, a full-size bobsled, a skating slide board and ice-hockey goalkeeping.",
    "About 3 hours with the trip", ["views", "winter", "kids", "sport", "photo", "nocar"], al=["Okurayama", "Okurayama ski jump", "Sapporo Olympic Museum"],
    tt="Tozai Line to Maruyama Koen, then Kuramaru bus from stop 4, about 15 min (¥240)",
    hl=["Chairlift ¥1,000 return; ¥1,370 with the Olympic Museum (museum only ¥670)", "Winter 9:00–17:00, museum 9:30–17:00", "Everything closed 31 Dec 2026 – 3 Jan 2027", "No lift on jump days: 8–9, 16–17, 20–24, 29–30 Jan; 10–11 Feb; 6–7, 12–13 Mar 2027", "Stops in strong wind: check the official status page that morning"],
    av=A(closed=[["2026-12-31", "2027-01-03"]], hours="9:00–17:00 (winter)", price="Lift ¥1,000 · with museum ¥1,370", status="verified", checked="2026-12-17", src=SJ, note="The lift doesn't run on ski jump days or in strong wind."))
add("historical-village", "Historical Village of Hokkaido (horse sleigh)", "experience", "Sapporo", SJ,
    "An open-air museum of old Hokkaido buildings where a horse pulls a sleigh down the main street on snowy weekends; ¥250.",
    "An open-air museum of real and rebuilt buildings from the late 1800s and early 1900s: a station, shops, farmhouses and a herring fisherman's house with a lit hearth. In winter a horse pulls a sleigh down the main street. Take a numbered ticket at the sleigh desk from 9:00 (same day only, nine people a ride), come back five minutes before your time and pay in cash.",
    "3–4 hours with the trip", ["history", "winter", "kids", "snowplay", "nocar"], al=["Historical Village of Hokkaido", "Kaitaku-no-Mura", "Kaitaku no Mura"],
    tt="JR Chitose Line or Tozai Line to Shin-Sapporo, then JR Hokkaido Bus from stop 10, about 20 min",
    hl=["Entry ¥1,000, free for junior high age and under", "Winter 9:00–16:30 (last entry 16:00), closed Mondays (open Mondays during the Snow Festival)", "Closed 28 Dec – 4 Jan", "Sleigh ¥250 cash (age 3+), weekends and holidays Dec–Mar when there's enough snow, plus 4–5 and 8–10 Feb 2027", "Rides 9:30–15:30; check the site, rides were paused for lack of snow on 17 Dec"],
    av=A(closed=[["2026-12-28", "2027-01-04"]], weekly=[[1, None, None]], hours="9:00–16:30 (last entry 16:00)", price="¥1,000 + sleigh ¥250", status="verified", checked="2026-12-17", src=SJ, note="The sleigh runs only when there's enough snow."))

# 21 Dec 2026 (daily Discover task, winter focus: 1 Hokkaido)
SA = "sapporo-winter-activities-to-book"
add("ishikari-snowshoe", "Ishikari coast snowshoe walk", "experience", "Ishikari", SA,
    "Snowshoe a wild winter beach north of Sapporo with a nature guide, reading animal tracks in the snow, then an onigiri picnic outside: hotel pick-up at 9:00, back about 14:00.",
    "North of Sapporo, the Ishikari coast in winter is grey sea, snow and almost nobody. With snowshoes on you walk where boots would sink, following a nature guide through the snow behind the beach and reading the tracks animals left overnight. Lunch is a picnic on the snow: onigiri rice balls from a local salmon factory, eaten outside in the cold air. It's the calm, nature pick of Sapporo's winter activities, a private group with hotel pick-up, so there's nothing to plan.",
    "About 5 hours with pick-up", ["nature", "winter", "snowplay", "walk", "nocar", "quiet"], al=["Ishikari", "Ishikari coast", "Ishikari beach", "snowshoe", "snowshoeing", "Sato Suisan", "Ishikari Hachiman Shrine"],
    tt="Hotel pick-up in Sapporo at 9:00; back at your hotel around 14:00",
    hl=["Pick-up 9:00, a 20-minute stop at the Sato Suisan salmon factory, then nearly 3 hours guided on the coast (about 2 on snowshoes)", "Private tour for 2–6 people; English-, Chinese- or Japanese-speaking guide", "Snowshoes, transport and the onigiri picnic included", "Ages 6 and up, at least 110 cm tall; bad weather can cancel it", "The coast is especially cold: wear snow gear, gloves and a hat"],
    av=A("experience", reserve="required", rnote="Book the private tour ahead; free cancellation up to 24 hours before.", status="verified", checked="2026-12-20", src=SA, note="Bad weather can cancel the walk."))

# 22 Dec 2026 (daily Discover task, winter focus: 1 Hokkaido)
HT = "hokkaido-winter-tours-to-book-beyond-sapporo"
add("garinko", "Garinko icebreaker at Mombetsu (with the Sounkyo ice falls)", "experience", "Mombetsu", HT,
    "Stand on deck at sunset while an icebreaker drills through the Sea of Okhotsk's drift ice, then walk through lit ice waterfalls at Sounkyo the same night: one long day from Sapporo.",
    "At Mombetsu, on the Sea of Okhotsk, the Garinko icebreaker drills into the sea ice with big screws at its bow, and you watch broken plates of ice roll up beside the ship. On some days sea eagles and seals turn up, and in the late afternoon the sun goes down in gold over the ice. Mombetsu is far from Sapporo, so the easy way is a day tour that adds the Sounkyo Ice Waterfall Festival after dark, towers and tunnels of ice in a mountain gorge, lit in blues and greens.",
    "Full day (about 12½ hours)", ["winter", "unreal", "nature", "boat", "nocar", "photo", "daytrip"], al=["Garinko", "Garinko Go", "Garinko Go III", "IMERU", "Mombetsu", "Monbetsu", "icebreaker", "drift ice", "Sea of Okhotsk"], season="15 Jan – 31 Mar 2027",
    tt="Day tour: meet 10:20 at the ANA Crowne Plaza Sapporo, back at Sapporo Station North Exit 22:30–23:00",
    hl=["Garinko season 15 January – 31 March 2027; drift ice most common late January to early March, never promised", "Tour: one-hour cruise at 16:30, then 40 min at the Sounkyo ice festival from 19:30", "Cruise, festival entry and English-speaking guide included; free cancellation up to 24 hours before", "Bring your passport (the ship asks for it); lunch not included", "If the ship can't sail: ¥5,000 back (children ¥4,000) and the Okhotsk Sea Ice Science Centre instead"],
    av=A("experience", open=[["2027-01-15", "2027-03-31"]], outside="closed", reserve="required", rnote="Book the day tour ahead; free cancellation up to 24 hours before.", status="verified", checked="2026-12-20", src=HT, note="The Sounkyo festival on the tour runs 23 January – 7 March 2027; drift ice is never guaranteed."))

# 23 Dec 2026 (daily Discover task, winter focus: 1 Hokkaido)
HF = "hokkaido-winter-festivals-2027"
add("asahikawa-winter-festival", "Asahikawa Winter Festival (a snow Godzilla 120 m wide)", "event", "Asahikawa", HF,
    "One enormous snow sculpture with a stage built into it, Godzilla in 2027, plus a street of lit ice sculptures from the station: free, 6–11 February, 1 h 25 from Sapporo.",
    "Sapporo spreads its effort over many large sculptures; Asahikawa builds one enormous one, so big that it has a stage inside it. For 2027 it's Godzilla, from the new film: about 120 m wide, 19 m deep and 12 m high, on the river bank below Asahibashi bridge. Walk there from the station up the Heiwa-dori shopping street, which is lined with ice sculptures lit at night, and take a bus or taxi back. Asahiyama Zoo in the morning fits the same day, and Asahikawa is a good place to sleep in the week Sapporo is full.",
    "Half day (with the ice street)", ["festival", "winter", "snowplay", "free", "night", "photo", "nocar", "daytrip"], al=["Asahikawa Winter Festival", "Asahikawa Fuyumatsuri", "Asahikawa snow festival", "Godzilla snow sculpture", "Asahibashi", "Heiwa-dori", "Asahikawa"], season="6–11 Feb 2027",
    t=85, tt="Lilac or Kamui limited express Sapporo → Asahikawa 1 h 25 (¥5,440 reserved); highway bus about 2 h 25 (¥2,500)",
    hl=["6–11 February 2027, free", "Main sculpture: Godzilla, about 120 m wide and 12 m high, below Asahibashi bridge", "About 20 min on foot from Asahikawa Station up Heiwa-dori, past lit ice sculptures; no shuttle bus in 2026, no visitor parking", "Food market on site 10:00–20:00 (last order 19:45); light-up and fireworks times not published yet", "Book trains early for the 11 Feb holiday; a blizzard can stop trains"],
    av=A("event", open=[["2027-02-06", "2027-02-11"]], outside="closed", hours="Food market 10:00–20:00", price="Free", status="verified", checked="2026-12-17", src=HF, note="The organiser hadn't published the light-up and fireworks times when we checked."))

GEOQ = {"clock-tower": "Sapporo Clock Tower", "yoshitsune": None, "meidai-nigirimeshi": None, "kikuyo-chitose": None,
        "taisetsu-dam-lake": "Taisetsu Dam", "wakasagi-barato": "Barato River Sapporo", "lavender-east": "Lavender East Kamifurano",
        "akan-tsuruga": "Akan Yuku no Sato Tsuruga"}

# 23 Dec 2026, second sprint run (daily Discover task, winter focus: 1 Hokkaido)
NT = "niseko-winter-tours-and-transfers-to-book"
add("niseko-snowshoe", "Grand Hirafu snowshoe walk to a frozen lake (Niseko)", "experience", "Niseko", NT,
    "The Niseko morning for non-skiers: snowshoe through quiet forest with Grand Hirafu's guides, hot tea on a frozen lake, then slide down the slopes on your bottom.",
    "Not everyone in a ski group skis, and this is the morning the non-skiers end up talking about. Grand Hirafu's own guides take you on snowshoes into the forest and across open snowfields, where the only sounds are the crunch underfoot and snow sliding off branches. You stop for hot tea and snacks on a frozen lake, and on the way back you slide down snowy slopes on your bottom. Snowshoes and snow boots are lent; bring ski-type clothes, gloves and a beanie.",
    "Morning (9:00–12:00)", ["snowplay", "nature", "winter", "kids", "quiet", "experience"], al=["Grand Hirafu snowshoe", "Niseko snowshoe", "snowshoe tour Niseko", "snowshoeing", "Grand Hirafu", "Hirafu", ".Base", "Ace Gondola"], season="Group walk 5 Jan – 5 Feb, 12 Feb – 18 Apr 2027",
    hl=["Group walk 9:00–12:00, ages 6 and up, minimum two people: ¥11,000 per person", "Snowshoes, snow boots, tea and snacks included; meet in front of .Base next to the Ace Gondola", "Book on Grand Hirafu's snowshoe page (English form) by 17:00 the day before", "Group walk skips 19 Dec – 4 Jan and 6–11 Feb; a private walk for up to six, with hotel pick-up, runs every day of the season", "Bring ski-type clothes, gloves and a beanie"],
    av=A("experience", open=[["2026-12-01", "2026-12-18"], ["2027-01-05", "2027-02-05"], ["2027-02-12", "2027-04-18"]], outside="closed", hours="9:00–12:00", price="¥11,000 (group walk)", reserve="required", rnote="Book on Grand Hirafu's snowshoe page by 17:00 the day before.", status="verified", checked="2026-12-20", src=NT, note="Dates are the group walk's; the private walk (whole group, hotel pick-up) runs every day of the season, New Year included."))

# 23 Dec 2026, third sprint run (daily Discover task, winter focus: 1 Hokkaido)
HF2 = "hokkaido-winter-festivals-2027"
add("hakodate-winter-fireworks", "Hakodate winter fireworks (10 minutes over the bay)", "event", "Hakodate", HF2,
    "Ten minutes of fireworks over the winter sea at 18:00 on Fridays and Saturdays: by the Yunokawa hot springs in January, at the port in February. A free bonus for a Hakodate night.",
    "On Friday and Saturday evenings in winter, Hakodate sets off ten minutes of fireworks at 18:00 over the sea. In January they go up by the Yunokawa hot-spring hotels, so you can watch from the beach road and go straight back into a hot bath; in February they move to the port near the old red-brick warehouses. Nobody should cross Hokkaido just for them, but if you're already spending a night in Hakodate on a Friday or Saturday, it's the one free thing to time dinner around.",
    "10 minutes (at 18:00)", ["festival", "night", "winter", "free", "photo", "onsen"], al=["Hakodate winter fireworks", "Hakodate fireworks", "Yunokawa fireworks", "winter fireworks"], season="Fri + Sat, 8 Jan – 27 Feb 2027",
    tt="Hakodate is about 4 h by train from Sapporo",
    hl=["Fridays and Saturdays, 8 January – 27 February 2027, at 18:00 for about 10 minutes", "January: by the Yunokawa hot springs; February: at the port", "Free in 2026", "A bonus for a night you're already in Hakodate, not a reason to go"],
    av=A("event", open=[["2027-01-08", "2027-02-27"]], outside="closed", weekly=[[0, None, None], [1, None, None], [2, None, None], [3, None, None], [4, None, None]], hours="18:00 (about 10 min)", price="Free", status="verified", checked="2026-12-17", src=HF2, note="Fridays and Saturdays only. Where in January (Yunokawa) and February (port) from our Hokkaido winter festivals guide."))

# 23 Dec 2026, fourth sprint run (daily Discover task, winter focus: 1 Hokkaido)
WA = "sapporo-winter-activities-to-book"
add("kiroro", "Kiroro powder day: first gondola from Sapporo", "experience", "Kiroro", WA,
    "Be on the Kiroro Gondola at 8:45, a quarter of an hour before everyone else, for first tracks in some of Hokkaido's deepest snow: bus and lift pass in one booking from Sapporo.",
    "Kiroro is a ski resort in the mountains between Sapporo and Otaru that sells itself on how much snow it gets. The joy of the Powder Express day is the start: the bus leaves Sapporo in the dark, arrives at 8:15, and your Fast Track lets you onto the Kiroro Gondola from 8:45, before it opens to everyone at 9:00, so your first run is on snow nobody has touched that morning. You get a 6-hour lift pass and are back in Sapporo by about 17:30. It's the simplest powder day without a car; rental gear and lunch are extra, so rent your skis in Sapporo the day before.",
    "Full day (6:45/7:00 – about 17:30)", ["ski", "snowplay", "winter", "nature", "nocar", "daytrip", "beyond"], al=["Kiroro", "Kiroro Resort", "Kiroro Gondola", "Kiroro Powder Express", "Kiroro ski"], season="Ski season",
    t=75, tt="Package bus Sapporo Station North Exit 7:00 → Kiroro 8:15 (from Susukino 6:45); back 15:30 → Sapporo about 17:00–17:30",
    hl=["Bus from Susukino 6:45 / Sapporo Station North Exit 7:00, at Kiroro 8:15", "Fast Track onto the gondola 8:45–8:59, before it opens at 9:00", "6-hour lift pass; bus back 15:30", "Rental gear and lunch not included; one piece of luggage or ski gear per person", "If the gondola is suspended there's no replacement for the Fast Track; free cancellation up to 7 days before"],
    av=A("experience", hours="Bus 6:45/7:00 – back about 17:30", reserve="required", rnote="Book the Powder Express package (bus + lift pass); free cancellation up to 7 days before.", status="verified", checked="2026-12-20", src=WA, note="Times from the Klook Kiroro Powder Express package page, checked 20 Dec 2026 in our Sapporo winter activities guide."))

# 23 Dec 2026, fifth sprint run (daily Discover task, winter focus: 1 Hokkaido)
add("onuma-snow-ice", "Onuma snow and ice festival (a 20 m slide of lake ice)", "event", "Onuma", HF2,
    "Ride a giant slide carved from the frozen lake's own ice, then try ice fishing or a snowmobile on Onuma: a free, small-town winter weekend north of Hakodate.",
    "Every February Onuma Park, the lake country north of Hakodate, holds a small snow and ice festival in the square by the station. The star is a jumbo slide about 20 m long, built from natural ice cut out of the frozen lake. Around it are snow sculptures made by local school children, ice carvings by the Hakodate ice-carving club, a snow hill for small children and food stalls with oden and yakitori, and on and around the lake you can try wakasagi ice fishing, snowmobiles and sleigh rides. It's free and only 5 minutes on foot from the station.",
    "2–3 hours", ["festival", "snowplay", "kids", "family", "winter", "free", "nature"], al=["Onuma Snow and Ice Festival", "Onuma Hakodate Snow and Ice Festival", "Onuma winter festival", "Onuma Park festival", "Onuma Koen"], season="6–7 Feb 2027",
    hl=["Saturday 6 – Sunday 7 February 2027", "Free entry", "Jumbo slide about 20 m long, made of ice cut from the lake", "Ice fishing, snowmobiles and sleigh rides around the lake; food stalls", "About 5 min on foot from JR Onuma-Koen Station"],
    av=dict(A("event", open=[["2027-02-06", "2027-02-07"]], outside="closed", price="Free", status="verified", checked="2026-12-23", src=HF2, note="Programme, venue and access read on the Hokkaido Tourism Organization page (visit-hokkaido.jp) on 23 Dec 2026; dates and the 5-minute walk also in our Hokkaido winter festivals guide. Times aren't listed yet."), src_url="https://www.visit-hokkaido.jp/event/detail_11030.html"))

# 23 Dec 2026, sixth sprint run (daily Discover task, winter focus: 1 Hokkaido)
add("moerenuma", "Moerenuma Park in the snow (Isamu Noguchi's sculpture park)", "family", "Sapporo", SJ,
    "Sled down the snowy slopes of a park that is one big sculpture by Isamu Noguchi, try cross-country skiing, and warm up inside its glass pyramid: free, on Sapporo's edge.",
    "Moerenuma Park was designed by the sculptor Isamu Noguchi as one work of art: hills, a glass pyramid called Hidamari and about 126 play structures, in a park about 12 km from central Sapporo. Its centre is Mt Moere, a 62 m man-made hill. In winter the slopes are covered in snow and people come for sledding and cross-country skiing, with sleds, snowshoes and skis to rent, so you need no gear of your own. The glass pyramid holds a Noguchi gallery, a shop and a French restaurant. Entry is free.",
    "2–3 hours", ["winter", "snowplay", "kids", "family", "free", "nature", "art"], al=["Moerenuma Park", "Moerenuma", "Moere Park", "Mt Moere", "Glass Pyramid Hidamari", "Isamu Noguchi park"],
    tt="Subway to Kanjo-dori Higashi, then bus about 25 min",
    hl=["Free entry and free parking", "Park 7:00–22:00 (gates close for entry at 21:00), open all year", "Winter: sledding and cross-country skiing; sleds, snowshoes and skis to rent", "Glass pyramid Hidamari: Noguchi gallery, shop, French restaurant", "Bus about 25 min from Kanjo-dori Higashi subway station"],
    av=dict(A(hours="7:00–22:00 (last entry 21:00)", price="Free", status="verified", checked="2026-12-23", src=SJ, note="Hours, fees, winter activities and access read on the Hokkaido Tourism Organization page (visit-hokkaido.jp) on 23 Dec 2026; designer, Mt Moere and the glass pyramid from Sapporo's official tourism site (sapporo.travel) the same day. Rental prices and the pyramid's hours aren't listed."), src_url="https://www.visit-hokkaido.jp/en/spot/detail_10024.html"))

# 23 Dec 2026, seventh sprint run (daily Discover task, winter focus: 1 Hokkaido)
SE = "sapporo-winter-evenings-to-book"
add("susukino-food-night", "Susukino food night with a local guide", "experience", "Sapporo", SE,
    "Go through the small doors of Susukino's eight-seat izakaya with a local guide: Hokkaido seafood, local beer or whisky, and a parfait or ramen to end the night the Sapporo way.",
    "Susukino after dark is neon, steam and small doors, and behind many of them are izakaya with eight seats and a menu only in Japanese. On a guided food night a small join-in group meets its guide at Minami 4-jo Nishi 3-chome and spends about three hours in a few izakaya picked by local guides, with seafood from Hokkaido's cold seas and local beer or whisky, then ends the Sapporo way, with a parfait or a bowl of ramen. Tours run in English or Japanese. It's most useful on your first night, before you know which door to open or how ordering works.",
    "About 3 hours", ["food", "night", "culture", "local", "winter"], al=["Susukino food tour", "Sapporo food tour", "Susukino izakaya tour", "Sapporo izakaya night"],
    hl=["About 3 hours: a few izakaya in one evening, in a small join-in group", "Meets in Susukino at Minami 4-jo Nishi 3-chome", "Hokkaido seafood, local beer or whisky, then a parfait or ramen to finish", "Guided in English or Japanese", "You must be 20 to drink in Japan: bring ID; winter pavements here are often icy"],
    av=A("experience", reserve="required", rnote="A guided tour, booked ahead.", status="partial", checked="2026-12-22", src=SE, note="From our Sapporo winter evenings guide (checked 22 Dec 2026). Start times and prices depend on the tour you pick."))

# 23 Dec 2026, eighth sprint run (daily Discover task, winter focus: 1 Hokkaido)
SX2 = "sapporo-station-which-exit"
add("chikaho", "Chi-Ka-Ho: Sapporo Station to Odori underground", "experience", "Sapporo", SX2,
    "Walk from Sapporo Station to Odori Park under the snow: a 520 m underground walkway with seats, free Wi-Fi and pop-up markets and art along the way.",
    "Chi-Ka-Ho, the Sapporo Ekimae-dori underground walkway, opened in 2011 and runs about 520 m in a straight line under the city's main street, linking Sapporo Station with Odori Station and Odori Park in about 10 minutes on foot. With the station's underground malls it gets you to Odori dry, which matters on icy pavements or with a suitcase. Along the way there are resting spaces with tables, chairs and free Wi-Fi, and its squares host pop-up stalls of Hokkaido products, tourism promotions and art exhibitions. It's open from early morning until after midnight.",
    "About 10 min on foot", ["walk", "indoor", "rainy", "winter", "free", "local"], al=["Chi-Ka-Ho", "Chikaho", "Sapporo Underground Pedestrian Space", "Sapporo Ekimae-dori underground walkway", "Sapporo underground walkway"],
    hl=["About 520 m, about 10 min on foot from Sapporo Station to Odori", "Open 5:45–24:30; free", "From the station's South exit side; leads straight to Odori Park", "Resting spaces with tables, chairs and free Wi-Fi", "Pop-up Hokkaido product stalls, tourism promotions and art exhibitions"],
    av=dict(A(hours="5:45–24:30", price="Free", status="verified", checked="2026-12-23", src=SX2, note="Length, walking time and hours from our Sapporo Station guide (checked 25 Nov 2026) and Sapporo's official tourism site (sapporo.travel), read 23 Dec 2026, which also lists the resting spaces, Wi-Fi and events."), src_url="https://www.sapporo.travel/en/spot/facility/chikaho/"))

# 24 Dec 2026, first run of the day (daily Discover task, winter focus: 1 Hokkaido)
SJ2 = "sapporo-half-day-winter-ski-jump-sleigh-skiing"
add("hitsujigaoka", "Hitsujigaoka Observation Hill (Clark's statue in the snow)", "views", "Sapporo", SJ2,
    "Stand next to Dr Clark's pointing statue on a snowy hill above Sapporo, look out over the city, then try tube sledding in the winter snow park.",
    "Hitsujigaoka Observation Hill, in Sapporo's Toyohira ward, was once a research farm with grazing sheep and is known for its view over the city towards the Ishikari Plain. On top stands the statue of Dr William S. Clark, the American teacher remembered for \"Boys, be ambitious!\", with his arm pointing into the distance; it was put up in 1976 for the centenary of his arrival in Hokkaido. In winter the observation area becomes a snow park with tube sledding, a small slide, ski walking and snow-hut building, with free equipment to borrow (but no clothing rental). There's also a small free Snow Festival museum and, on the hill, a restaurant serving grilled lamb.",
    "1.5–2 hours", ["views", "winter", "snowplay", "kids", "family", "photo"], al=["Hitsujigaoka Observation Hill", "Sapporo Hitsujigaoka Observation Hill", "Hitsujigaoka", "Clark statue", "Boys be ambitious statue", "Hitsujigaoka Snow Park"],
    tt="Subway Toho Line to Fukuzumi (about 20 min from Sapporo Station), then bus about 10 min",
    hl=["Admission: adults ¥600, elementary and junior high ¥300, preschoolers free", "Oct–May: 9:00–17:00, last entry 16:45", "Dr Clark's statue (1976) and a view over Sapporo", "Winter snow park: tube sledding, ski walking, snow huts; equipment free to borrow, no clothing rental", "Subway to Fukuzumi about 20 min from Sapporo Station, then about 10 min by bus"],
    av=dict(A(hours="9:00–17:00 (last entry 16:45)", price="Adults ¥600", status="partial", checked="2026-12-24", src=SJ2, note="Admission, hours and access read on the hill's own site (hitsujigaoka.jp) on 24 Dec 2026; the statue, view and snow-park activities on Sapporo's official tourism site (sapporo.travel) the same day. This winter's snow-park dates and hours aren't published yet."), src_url="https://www.hitsujigaoka.jp/"))

# 24 Dec 2026, second run of the day (daily Discover task, winter focus: 1 Hokkaido). Facts from official pages read 24 Dec (src_url).
NB2 = "noboribetsu-onsen-from-sapporo-day-trip-or-night"
add("upopoy", "Upopoy National Ainu Museum and Park (Shiraoi)", "sight", "Shiraoi", NB2,
    "Watch traditional Ainu dance, step inside reed-thatched houses and meet the culture of Hokkaido's Indigenous people at Japan's national Ainu museum, by a lake on the way to Noboribetsu.",
    "Upopoy opened in 2020 in Shiraoi, beside Lake Poroto, as Japan's first national museum dedicated to Ainu culture. The National Ainu Museum covers Ainu history, beliefs and daily life; outside, a recreated kotan (village) has chise, traditional houses, and a performance hall presents traditional Ainu dance, which is listed by UNESCO as Intangible Cultural Heritage. There are woodcarving and embroidery demonstrations, instruments such as the mukkuri and tonkori, paid programmes in the craft studio, workshop and archery space, and cafés serving dishes inspired by Ainu food. Most of it is indoors, so it works on a snowy day. It's about 10 minutes on foot from the North Exit of JR Shiraoi Station, and Shiraoi lies on the line between New Chitose Airport and Noboribetsu.",
    "2–3 hours", ["culture", "museum", "history", "indoor", "winter", "daytrip"], al=["Upopoy", "Upopoy National Ainu Museum and Park", "National Ainu Museum", "Ainu Museum", "Shiraoi", "Symbolic Space for Ethnic Harmony"],
    hl=["Japan's first national museum of Ainu culture (2020), beside Lake Poroto", "Adults ¥1,200, high school ¥600, junior high and under free (¥200 off online)", "Nov–Mar 9:00–17:00; last entry 1 hour before closing (museum 30 min before)", "Closed Mondays (next day if a holiday), 28 Dec – 4 Jan and 27 Feb – 8 Mar", "About 10 min on foot from JR Shiraoi Station (North Exit)"],
    av=dict(A(weekly=[[1, None, None]], closed=[["2026-12-28", "2027-01-04"], ["2027-02-27", "2027-03-08"]], hours="9:00–17:00 in winter", price="Adults ¥1,200", status="verified", checked="2026-12-24", src=NB2, note="Hours, closing days, entry rules and fees read on Upopoy's own visitor pages (ainu-upopoy.go.jp) on 24 Dec 2026; what's there (museum, village, dance, demonstrations, cafés) and the walk from JR Shiraoi on the Hokkaido tourism site (visit-hokkaido.jp) the same day. Some programmes cost extra."), src_url="https://ainu-upopoy.go.jp/en/guide/"))

# 24 Dec 2026, 20:20 run (1 Hokkaido). Facts from official pages read 24 Dec (src_url).
add("hokkaido-museum", "Hokkaido Museum (mammoths, Ainu life and the island's story)", "sight", "Sapporo", SJ,
    "Spend a snowy afternoon in a red-brick museum in Nopporo forest: mammoth skeletons in the lobby, Ainu clothes and dugout canoes, and 40 hands-on kits for kids.",
    "The Hokkaido Museum, nicknamed Mori no Charenga, is the prefecture's main history and nature museum, in a red-brick building in Nopporo Forest Park on Sapporo's eastern edge. In the lobby stand reconstructed skeletons of a mammoth and a Naumann's elephant. The main exhibition, 'Hokkaido in Northeast Asia', tells the island's story through its nature, wildlife, history and people's lives, with traditional Ainu clothing and wooden dugout canoes, and has multilingual boards and audio guides. Discovery Place has about 40 hands-on kits and specimens for all ages. It's indoors and warm, and it's on the same bus line as the Historical Village of Hokkaido, so the two fill a winter day: JR bus Shin 22 from Shin-Sapporo, 15 minutes.",
    "1.5–2 hours", ["museum", "history", "indoor", "rainy", "kids", "culture"], al=["Hokkaido Museum", "Hokkaido Hakubutsukan", "Mori no Charenga", "Nopporo Forest Park", "北海道博物館"],
    tt="JR Hokkaido Bus Shin 22 from Shin-Sapporo (stop 10), 15 min",
    hl=["Mammoth and Naumann's elephant skeletons in the lobby; Ainu clothing and dugout canoes", "Adults ¥800, students ¥300; junior high and under and 65+ free; special exhibitions extra", "Oct–Apr 9:30–16:30 (enter by 16:00)", "Closed Mondays (next weekday if a holiday) and 29 Dec – 3 Jan", "JR Hokkaido Bus Shin 22 from Shin-Sapporo, 15 min; same line as the Historical Village"],
    av=dict(A(weekly=[[1, None, None]], closed=[["2026-12-29", "2027-01-03"]], hours="9:30–16:30 (Oct–Apr)", price="Adults ¥800", status="verified", checked="2026-12-24", src=SJ, note="Hours, closing days, fees and the bus from Shin-Sapporo read on the museum's own visitor and access pages (hm.pref.hokkaido.lg.jp); exhibits on the Hokkaido tourism site (visit-hokkaido.jp), both 24 Dec 2026."), src_url="https://www.hm.pref.hokkaido.lg.jp/en/guide/visit/"))

# 24 Dec 2026, 22:20 run (1 Hokkaido). Facts from official pages read 24 Dec (src_url).
add("maruyama-zoo", "Sapporo Maruyama Zoo (polar bears and snow leopards in the snow)", "family", "Sapporo", SJ,
    "See polar bears, snow leopards and red pandas at their liveliest in the cold, at Sapporo's city zoo on the edge of Maruyama's forest, a short ride from Odori.",
    "Sapporo Maruyama Zoo is the city's zoo, on the wooded slopes behind Maruyama Park in western Sapporo, and the zoo itself says winter is a good time to come: polar bears, snow leopards, Sichuan red pandas, Japanese macaques, Hokkaido squirrels and mountain hares are among the animals most active in the cold. On snowy days most animals can still be seen, many of them indoors, and warm houses such as the tropical bird house, the elephant house, the upper floor of the giraffe house and the rest house above the macaque hill give you somewhere to thaw out. Adults pay ¥800, high school students ¥400, and junior high and under go free. From November to February it's open 9:30–16:00 (last entry 15:30), closed on the 2nd and 4th Wednesdays and 29–31 December. From Maruyama-koen Station on the Tozai Line it's about 15 minutes on foot, or about 5 minutes by bus from the bus terminal above the station.",
    "2–3 hours", ["animals", "kids", "winter", "nocar", "snowplay"], al=["Maruyama Zoo", "Sapporo Maruyama Zoo", "Maruyama Zoological Park", "円山動物園"],
    tt="Tozai Line to Maruyama-koen, then about 15 min on foot or about 5 min by bus (Maruyama Bus Terminal bay 4)",
    hl=["Polar bears, snow leopards, red pandas and Japanese macaques are most active in winter", "Warm-up spots: tropical bird house, elephant house, giraffe house upper floor", "Adults ¥800, high school ¥400, junior high and under free", "Nov–Feb 9:30–16:00, last entry 15:30; closed 2nd and 4th Wednesdays and 29–31 Dec", "Maruyama-koen Station (Tozai Line): 15 min on foot, or bus from bay 4, about 5 min"],
    av=dict(A(closed=[["2026-12-29", "2026-12-31"]], hours="9:30–16:00 Nov–Feb (last entry 15:30)", price="Adults ¥800", status="verified", checked="2026-12-24", src=SJ, note="Winter animals and warm-up spots on the zoo's own winter page; hours and closing days (2nd and 4th Wednesdays, 29–31 Dec) on its hours page; access on its transport page (city.sapporo.jp/zoo); fees on the Sapporo tourism site (sapporo.travel), all read 24 Dec 2026."), src_url="https://www.city.sapporo.jp/zoo/info/kaienzikan-kyuenbi/20210311.html"),
    )

# 25 Dec 2026, 00:20 run (1 Hokkaido). Facts from the operator's own page read 25 Dec (src_url).
add("tsurui-crane-sanctuary", "Tsurui-Ito Tancho Sanctuary (red-crowned cranes in the snow)", "nature", "Kushiro", LX,
    "Stand at a wooden fence in a snowy field in eastern Hokkaido and watch red-crowned cranes fly in, up to 300 at once at the height of winter.",
    "The Tsurui-Ito Tancho Sanctuary is run by the Wild Bird Society of Japan near the Kushiro Wetland in Tsurui village, eastern Hokkaido, to protect the red-crowned crane (tancho) and its habitat. In winter the society feeds the cranes here, from about mid-November to late March, so this is when they gather: the best viewing is from late November to mid-March, and at the peak more than 300 cranes can be in the field at once. From April to October they rarely come close. The viewing area is open at any time of year; you watch from behind a wooden fence with no shelter, so dress for standing still in the cold (there's a public toilet). The small nature centre is open October to March, 9:00–16:00, closed on Tuesdays and Wednesdays (except holidays) and from 26 December to 1 January; entry is free, and hot drinks are a ¥100 donation. It's about 1 hour by bus from Kushiro and then about 20 minutes on foot from the nearest stop, or about 50 minutes by car from Kushiro Tancho Airport.",
    "1–2 hours at the fence", ["nature", "animals", "winter", "photo", "free", "daytrip"], al=["Tsurui-Ito Tancho Sanctuary", "Tsurui Ito Tancho Crane Sanctuary", "Tsurui crane sanctuary", "Red-crowned cranes Tsurui", "Tancho cranes", "鶴居・伊藤タンチョウサンクチュアリ"],
    tt="About 1 hour by bus from Kushiro, then about 20 min on foot; about 50 min by car from Kushiro Tancho Airport",
    hl=["Best late November to mid-March; at the peak 300+ cranes at once", "Viewing area open at any time, free; behind a wooden fence with no shelter", "Nature centre Oct–Mar 9:00–16:00; closed Tue and Wed (except holidays) and 26 Dec – 1 Jan", "Hot drinks for a ¥100 donation", "About 1 hour by bus from Kushiro + 20 min on foot; 50 min by car from Kushiro Airport"],
    av=dict(A(hours="Viewing area at any time; nature centre 9:00–16:00 (Oct–Mar)", price="Free", status="verified", checked="2026-12-25", src=LX, note="Season, crane numbers, viewing area, nature centre hours and closing days, donation and access read on the Wild Bird Society of Japan's sanctuary page (wbsj.org) on 25 Dec 2026. The Kushiro tourism site gives slightly different centre hours (to 16:30) and New Year dates; we use the operator's. The closing days are the nature centre's: the viewing fence is open every day."), src_url="https://mobile.wbsj.org/en/tsurui/"))

# 25 Dec 2026, 02:20 run (1 Hokkaido). Facts from the ropeway's own site and visit-hokkaido.jp read 25 Dec (src_url).
add("asahidake-ropeway", "Asahidake Ropeway (up Hokkaido's highest mountain in deep snow)", "views", "Higashikawa", SE,
    "Ride a big gondola 500 m up the side of Mount Asahidake, Hokkaido's highest peak, into the snow fields of Daisetsuzan National Park.",
    "Mount Asahidake, 2,291 m, is the highest peak in Hokkaido, in the middle of Daisetsuzan National Park, and the Asahidake Ropeway lifts you from Sanroku Station at about 1,100 m to Sugatami Station at about 1,600 m in around 10 minutes. In winter skiers and snowboarders can take their gear up from mid-December, on courses B to C, and everyone else simply rides up for the view. Dress for real mountain cold and check the weather first: the ropeway's own site asks winter visitors to check weather and avalanche forecasts and bring proper winter gear. From late October to May cars run every 20 minutes; on the December day we checked, the first car was at 9:00 and the last one down at 15:40 (times change by season). A winter return ticket is ¥3,000 for junior high and older and ¥1,750 for primary school children; younger children ride free with an adult. It's about 1 hour 10 minutes by car from JR Asahikawa Station and about 60 minutes from Asahikawa Airport.",
    "2–3 hours", ["views", "nature", "winter", "snowplay", "ski", "photo", "daytrip"], al=["Asahidake Ropeway", "Daisetsuzan Asahidake Ropeway", "Asahidake", "Mount Asahidake", "Mt Asahidake", "Daisetsuzan", "旭岳ロープウェイ", "旭岳"],
    tt="About 1 h 10 min by car from JR Asahikawa Station; about 60 min from Asahikawa Airport",
    hl=["Mount Asahidake (2,291 m), Hokkaido's highest peak, in Daisetsuzan National Park", "About 10 min up, from ~1,100 m to ~1,600 m; cars every 20 min", "Winter return ¥3,000 (junior high and older), ¥1,750 primary; under school age free with an adult", "Skis and snowboards allowed up from mid-December (courses B–C)", "About 1 h 10 min by car from Asahikawa Station; 60 min from Asahikawa Airport"],
    av=dict(A(hours="Winter: about 9:00 to the last car down 15:40", price="Return ¥3,000", status="verified", checked="2026-12-25", src=SE, note="Winter fares, frequency, ski rule and driving times read on the ropeway's own site (asahidake.hokkaido.jp) on 25 Dec 2026, which showed 9:00 first car and 15:40 last car down for that day; elevations and ride time on the Hokkaido tourism site (visit-hokkaido.jp). The ropeway stops for maintenance at times and in bad weather."), src_url="https://www.asahidake.hokkaido.jp/"))

# 25 Dec 2026, 04:20 run (1 Hokkaido). Facts from the Hokkaido tourism organisation's page read 25 Dec (src_url).
HKD = "sapporo-to-hakodate-hokuto"
add("hakodate-british-consulate", "Former British Consulate of Hakodate (afternoon tea on Motoizaka)", "sight", "Hakodate", HKD,
    "Look round the rooms of Hakodate's old British consulate halfway up the Motoizaka slope, then warm up with afternoon tea in its tea room.",
    "Halfway up the Motoizaka slope in Hakodate's old Motomachi district, this building served as the British Consulate for 75 years and looks down over Hakodate Port. Its outside mixes Japanese roof tiles with chimneys; inside you walk through the Consul's office and the family's living quarters, with period furniture and old photographs, and the garden is planted with roses. The Victorian Rose Tea Room serves tea and a traditional afternoon tea set, which makes it a good stop on a cold afternoon on Motomachi's slopes. From November to March it's open 9:00–17:00 and it closes over New Year. Admission to the exhibition rooms is paid; one common ticket also covers the Old Public Hall of Hakodate Ward, the Hakodate City Museum of Northern Peoples and the Hakodate City Literary Museum. It's about 5 minutes on foot from the Suehirocho tram stop, or 20 minutes from JR Hakodate Station.",
    "About 1 hour", ["history", "indoor", "museum", "views", "rainy"], al=["Former British Consulate of Hakodate", "Old British Consulate Hakodate", "British Consulate Hakodate", "Victorian Rose", "旧イギリス領事館", "函館市旧イギリス領事館"],
    tt="Tram to Suehirocho, then about 5 min on foot; about 20 min on foot from JR Hakodate Station",
    hl=["The British Consulate for 75 years, halfway up Motoizaka above the port", "Consul's office and family rooms with period furniture and photos; rose garden", "Victorian Rose Tea Room: tea and a traditional afternoon tea set", "Nov–Mar 9:00–17:00; closed over New Year", "Suehirocho tram stop, about 5 min on foot; one common ticket with three other Motomachi museums"],
    av=dict(A(hours="9:00–17:00 (Nov–Mar)", status="partial", checked="2026-12-25", src=HKD, note="Description, hours, New Year closing, common ticket and access read on the Hokkaido tourism organisation's page (visit-hokkaido.jp) on 25 Dec 2026, which says admission is paid but gives no amount; check the consulate's own site (fbcoh.net) for the fee and New Year dates."), src_url="https://www.visit-hokkaido.jp/en/spot/detail_10202.html"))

# 25 Dec 2026, 06:20 run (1 Hokkaido). Facts from the Hokkaido tourism organisation's and Sapporo's official tourism pages read 25 Dec (src_url).
SLE = "sapporo-where-locals-eat"
add("tanukikoji", "Tanukikoji (Sapporo's covered shopping street, out of the snow)", "town", "Sapporo", SLE,
    "Walk nearly a kilometre of roofed shopping street in central Sapporo, about 200 shops of souvenirs, old cafes and restaurants, dry even in a blizzard.",
    "Tanukikoji is Sapporo's oldest shopping street: merchants and eateries gathered here after the Hokkaido Development Commission set up in Sapporo in 1869, and the name was in use by about 1873. Today it's a roofed arcade running east to west through downtown from 1-chome to 7-chome, about 900 m to 1 km long with around 200 shops, so it's the easy place to be on a snowy or very cold day. You'll find long-established restaurants and cafes, souvenir shops for Hokkaido gifts, fashion, everyday goods and karaoke, mixing old and new, plus the small Honjin Tanuki Daimyojin shrine with a raccoon-dog statue said to bring eight blessings. Hours depend on each shop. It's about 5 minutes on foot from Odori subway station.",
    "1–2 hours", ["shopping", "indoor", "rainy", "winter", "food", "free", "nocar"], al=["Tanukikoji", "Tanuki Koji", "Tanukikoji Shopping Street", "Tanukikoji Shopping Arcade", "Tanuki-koji", "狸小路", "狸小路商店街"],
    tt="About 5 min on foot from Odori Station",
    hl=["Sapporo's oldest shopping street, named by about 1873", "Roofed arcade of about 900 m–1 km, 1-chome to 7-chome: dry in snow and rain", "Around 200 shops: Hokkaido souvenirs, old restaurants and cafes, fashion, karaoke", "Tanuki shrine with a raccoon-dog statue said to bring eight blessings", "About 5 min on foot from Odori Station; hours vary by shop"],
    av=dict(A(price="Free to walk", hours="Varies by shop", status="verified", checked="2026-12-25", src=SLE, note="History, roof, 900 m length, about 200 shops, shop types, shrine and the 5-min walk from Odori read on the Hokkaido tourism organisation's page (visit-hokkaido.jp) on 25 Dec 2026; Sapporo's official tourism site (sapporo.travel) gives about 1 km and the 1869 start. Each shop keeps its own hours."), src_url="https://www.visit-hokkaido.jp/en/spot/detail_10003.html"))

# 25 Dec 2026, 08:20 run (1 Hokkaido). Facts from the Hokkaido tourism organisation's page and the Japan Guide to Leisure and Travel page read 25 Dec (src_url).
HKT = "sapporo-to-hakodate-hokuto"
add("hakodate-tropical-garden", "Hakodate Tropical Botanical Garden (snow monkeys in a hot-spring bath)", "family", "Yunokawa", HKT,
    "Watch Japanese macaques soak in a steaming hot-spring pool in Hakodate's onsen district, then warm up in the tropical greenhouse and the footbath.",
    "In Yunokawa, Hakodate's hot-spring district near the airport, this small botanical garden is known for one winter sight: from December to around May the Japanese macaques on its Monkey Mountain soak in a pool of hot-spring water, faces red, steam rising into the cold air. After watching them, step into the greenhouse with around 300 species and 3,000 tropical plants, among them the ice cream tree and the breadfruit tree, and warm your feet in the outdoor footbath fed by Yunokawa's natural hot spring. From November to March it's open 9:30–16:30, and it closes over the New Year (29 December to 1 January). Admission is ¥300 for adults, ¥100 for elementary and junior high students, and free for younger children; cards aren't accepted. It's about 15 minutes on foot from the Yunokawa tram stop, or about 15 minutes by car from JR Hakodate Station and 10 from Hakodate Airport.",
    "1 hour", ["animals", "onsen", "kids", "family", "winter", "indoor"], al=["Hakodate Tropical Botanical Garden", "Hakodate Tropical Garden", "Yunokawa monkeys", "Hakodate snow monkeys", "Hakodate monkey onsen", "函館市熱帯植物園"],
    tt="About 15 min on foot from the Yunokawa tram stop; about 15 min by car from JR Hakodate Station",
    hl=["Japanese macaques bathe in a hot-spring pool from December to around May", "Greenhouse with about 300 species and 3,000 tropical plants", "Outdoor footbath with Yunokawa's natural hot spring", "Nov–Mar 9:30–16:30; closed 29 Dec – 1 Jan", "Adults ¥300, school-age ¥100, preschool free; cash only"],
    av=dict(A(closed=[["2026-12-29", "2027-01-01"]], hours="9:30–16:30 (Nov–Mar)", price="Adults ¥300", events=[E("Monkeys in the hot spring", "2026-12-01", "2027-05-31", "December to around May", True)], status="verified", checked="2026-12-25", src=HKT, note="Monkeys' bathing months, plants, footbath, hours and driving times read on the Hokkaido tourism organisation's page (visit-hokkaido.jp) on 25 Dec 2026; fees, New Year dates, cash only and the walk from the Yunokawa tram stop on the Japan Guide to Leisure and Travel page (gltjp.com)."), src_url="https://visit-hokkaido.jp/en/spot/detail_10032.html"))

# 25 Dec 2026, 10:20 run (1 Hokkaido). Facts from the museum's own visit page and the Hokkaido tourism organisation page, read 25 Dec (src_url); exit from our Sapporo Station guide.
HKU = "sapporo-station-which-exit"
add("hokudai-museum", "Hokkaido University Museum (a mammoth and three million specimens, free)", "family", "Kita-ku, Sapporo", HKU,
    "Walk 10 minutes from Sapporo Station onto the snowy university campus and spend a free, warm hour with a life-size mammoth, fossils and meteorites in a 1929 science hall.",
    "The Hokkaido University Museum fills the university's old Faculty of Science building, completed in 1929, with a scratch-tile front and a central dome that rises through three floors. Inside are about three million specimens and research materials in biology, palaeontology, geology, archaeology and the history of science; the highlights include a life-size mammoth model and the skeleton of a Holstein bull, and in the Interactive Zone you can handle some of the specimens. A Museum Laboratory shows the work behind the displays, such as pottery restoration, meteorite analysis and making fossil replicas. Entry is free, it's open 10:00–17:00, and there's a cafe and shop on the ground floor, which makes it an easy warm stop on a cold Sapporo day. It's closed on Mondays (when Monday is a holiday it opens and closes on the Tuesday) and from 28 December to 4 January. The museum stands on the campus between the bust of Dr William S. Clark and the Poplar Avenue, about 10 minutes on foot from Sapporo Station's North exit (use the West gates); cars aren't allowed on campus.",
    "1–1.5 hours", ["museum", "indoor", "free", "kids", "rainy", "history", "nocar"], al=["Hokkaido University Museum", "Hokudai Museum", "Hokkaido University", "Hokudai", "Poplar Avenue", "Clark bust", "北海道大学総合博物館", "北海道大学"],
    tt="About 10 min on foot from Sapporo Station's North exit (West gates)",
    hl=["Free; in the university's 1929 science building with a three-storey dome", "About three million specimens; life-size mammoth model and a Holstein bull skeleton", "Hands-on Interactive Zone and a lab where you watch fossil replicas being made", "10:00–17:00; closed Mondays and 28 Dec – 4 Jan; cafe and shop", "About 10 min on foot from Sapporo Station's North exit"],
    av=dict(A(weekly=[[1, None, None]], closed=[["2026-12-28", "2027-01-04"]], hours="10:00–17:00", price="Free", status="verified", checked="2026-12-25", src=HKU, note="Hours, free entry, closing days, cafe and access read on the museum's own visit page (museum.hokudai.ac.jp) on 25 Dec 2026; building, collection and labs on the Hokkaido tourism organisation's page (visit-hokkaido.jp); the North exit and West gates from our Sapporo Station exits guide. Monday holidays: open, closed the next day."), src_url="https://www.museum.hokudai.ac.jp/english/visit/"))

# 27 Dec 2026, 18:21 run (1 Hokkaido). Facts from the Hokkaido tourism organisation's page read 27 Dec (src_url).
add("hakodate-motomachi", "Hachiman-zaka and Motomachi, Hakodate (old slopes down to the port)", "town", "Hakodate", HKD,
    "Walk Hakodate's old Motomachi hillside: stone-paved Hachiman-zaka running straight down to the harbour, with churches, the old ward hall and red-brick warehouses around it.",
    "Motomachi is the old hillside district at the foot of Mount Hakodate where the foreign consulates and churches stood, and Hachiman-zaka is its most famous slope: stone-paved and dead straight, it runs down towards Hakodate Port, with the red-funnelled Mashu Maru, an old Seikan ferry, at the end of the view and the Kanemori red-brick warehouses below. The name comes from Hachiman Shrine, which stood near the top until a big fire in 1880; a 1980s TV commercial made the view famous across Japan. Around it are the Old Public Hall of Hakodate Ward, the Catholic Motomachi Church, the Hakodate Orthodox Church and St. John's Church. In winter snow makes it quiet and the slope has road heating. It's about 5 minutes on foot from the Suehirocho tram stop.",
    "1–2 hours", ["walk", "history", "views", "photo", "free", "winter", "romantic", "nocar"], al=["Hachiman-zaka", "Hachimanzaka", "Hachiman-zaka Slope", "Motomachi Hakodate", "Hakodate Motomachi", "Motomachi", "八幡坂", "元町"],
    tt="About 5 min on foot from the Suehirocho tram stop; about 20 min by car from Hakodate Airport",
    hl=["Stone-paved slope running straight down to Hakodate Port", "View to the Mashu Maru ferry and the red-brick warehouses", "Named after Hachiman Shrine, moved after the 1880 fire", "Old Public Hall, Motomachi Catholic Church, Orthodox Church, St. John's nearby", "About 5 min on foot from Suehirocho tram stop; free"],
    av=dict(A(price="Free", hours="Any time", status="verified", checked="2026-12-27", src=HKD, note="Slope, view, history, churches, winter road heating and access read on the Hokkaido tourism organisation's page (visit-hokkaido.jp spot 10089) on 27 Dec 2026. Public streets; the churches and the Old Public Hall keep their own hours."), src_url="https://visit-hokkaido.jp/en/spot/detail_10089.html"))

# 28 Dec 2026, 00:20 run (1 Hokkaido). Facts from the Hokkaido tourism organisation's page read 28 Dec (src_url).
add("yunokawa-onsen", "Yunokawa Onsen, Hakodate (seaside hot-spring town)", "town", "Hakodate", HKD,
    "Soak by the sea at Hakodate's own hot-spring town: a free footbath on the street, inns with open-air baths looking out over the water, ten minutes from the airport.",
    "Yunokawa Onsen is Hakodate's seaside hot-spring resort, on the coast east of the city centre. Its story goes back to 1653, when a young son of the Matsumae lord is said to have recovered after bathing here, and in the late Edo period Enomoto Takeaki reportedly had wounded soldiers cared for here. The water is a chloride spring. There's a free public footbath in the street that locals and visitors use between walks, and places to stay run from old inns to modern hotels, many serving Hokkaido seafood, some with open-air baths over the sea. Hakodate Tropical Botanical Garden is nearby. It's about 30 minutes by tram from JR Hakodate Station, and about 10 minutes by car from Hakodate Airport.",
    "2–3 hours", ["onsen", "relax", "winter", "local", "free", "nocar"], al=["Yunokawa Onsen", "Yunokawa", "Yunokawa Hot Spring", "Yunokawa onsen Hakodate", "Hakodate onsen", "湯の川温泉", "湯の川"],
    tt="About 30 min by tram from JR Hakodate Station; about 10 min by car from Hakodate Airport",
    hl=["Hakodate's seaside hot-spring town; story goes back to 1653", "Chloride spring water", "Free public footbath in the street", "Old inns to modern hotels, some with open-air baths over the sea", "About 30 min by tram from JR Hakodate; 10 min by car from the airport"],
    av=dict(A(price="Footbath free; baths at each inn", hours="Varies by inn", status="verified", checked="2026-12-28", src=HKD, note="History (1653, Enomoto Takeaki), chloride spring, free footbath, inns and hotels, the Tropical Botanical Garden nearby and access read on the Hokkaido tourism organisation's page (visit-hokkaido.jp spa spot 10615) on 28 Dec 2026. Day-bath hours and fees differ by inn."), src_url="https://www.visit-hokkaido.jp/en/spa/spot/detail_10615.html"))

# 28 Dec 2026, 06:20 run (1 Hokkaido). Facts from the Hokkaido tourism organisation's and Kushiro Lake Akan tourism's pages read 28 Dec (src_url).
HLX = "hokkaido-luxury-hotels-winter"
add("akan-ainu-kotan", "Akan Ainu Kotan and Ainu Theater Ikor (Ainu dance by Lake Akan)", "experience", "Lake Akan", HLX,
    "Walk the Ainu village street at Lake Akan's hot-spring town, full of carved wooden crafts, then watch Ainu dance in Japan's first Ainu theatre.",
    "Akanko Ainu Kotan is the Ainu village inside the Lake Akan Onsen hot-spring town, in eastern Hokkaido: a street of shops selling Ainu crafts such as wood carvings, and restaurants serving Ainu dishes. At its centre is the Ainu Theater Ikor, described as Japan's first Ainu theatre. It stages three 30-minute programmes in turn: traditional Ainu dance, which is on UNESCO's list of Intangible Cultural Heritage; 'Lost Kamuy', which mixes traditional and contemporary dance with digital art around the theme of people living with wolves; and a play based on an Ainu epic about the fire god. Show times change with the season, so check the theatre's schedule. Tickets are ¥1,500 for the traditional dance (ages 7–12 ¥700), ¥2,200 for Lost Kamuy and ¥2,000 for the fire-god play; under 7 free. It's open all year apart from New Year. Lake Akan is about 80 minutes by car from JR Kushiro Station, 60 minutes from Kushiro Airport.",
    "1.5–2 hours", ["culture", "history", "shopping", "indoor", "show", "winter", "beyond"], al=["Akan Ainu Kotan", "Akanko Ainu Kotan", "Ainu Kotan", "Ainu Theater Ikor", "Ainu Theatre Ikor", "Ikor", "Lost Kamuy", "Lake Akan Ainu village", "阿寒湖アイヌコタン", "阿寒湖アイヌシアター イコㇿ", "イコㇿ"],
    tt="In Lake Akan Onsen town: about 80 min by car from JR Kushiro Station, 60 min from Kushiro Airport",
    hl=["Ainu village street in Lake Akan Onsen: crafts, wood carving, Ainu food", "Ainu Theater Ikor: Japan's first Ainu theatre", "Traditional dance (UNESCO Intangible Cultural Heritage), Lost Kamuy, fire-god play", "Each show 30 min; times change with the season", "Dance ¥1,500, Lost Kamuy ¥2,200, fire-god ¥2,000; ages 7–12 ¥700; under 7 free"],
    av=dict(A(price="Shows ¥1,500–2,200 (ages 7–12 ¥700, under 7 free)", hours="Theatre about 10:00–21:00; show times vary by season", status="verified", checked="2026-12-28", src=HLX, note="Theatre, the three 30-min programmes, prices and car times read on Kushiro Lake Akan tourism's IKor page (en.kushiro-lakeakan.com 2933) on 28 Dec 2026; village shops and food, open all year, closed over New Year and the 10:00–21:00 hours on the Hokkaido tourism organisation's page (visit-hokkaido.jp spot 11317) the same day. Check the theatre's own schedule for show times."), src_url="https://en.kushiro-lakeakan.com/things_to_do/2933"))
# 28 Dec 12:21 run (our guide, facts checked in it)
SHD = "sapporo-half-day-winter-ski-jump-sleigh-skiing"
add("nakajima-xc-ski", "Cross-country skiing in Nakajima Park, Sapporo (first time on skis)", "experience", "Sapporo", SHD,
    "Try cross-country skiing for the first time on a small course the city sets up every winter in Nakajima Park, just south of Susukino: rental ¥1,500, flat loops from 200 m.",
    "Every winter Sapporo lays a small cross-country ski course in Nakajima Park, just south of Susukino. It's walking on skis rather than racing down a hill, which makes it a gentle first time on snow. There are three loops: 200 m, flat and for beginners; 300 m, a step up; and 600 m, with slopes and trees. Skis, boots and poles are free for Sapporo residents; visitors pay ¥1,500, and minors and high school students don't pay. Popular sizes can run out when it's busy. The course runs from 4 January to 28 February 2027, 10:00–16:00, and from 23 January to 7 February it also opens in the evening until 20:00 (last rental 19:30), handy after an evening at the Snow Festival. You warm up fast, so wear thin layers and gloves rather than your thickest coat. Take the Namboku subway line to Horohira-bashi, Exit 1, then walk about 5 minutes to the Nakajima Sports Center, which has toilets and lockers.",
    "1–2 hours", ["ski", "snowplay", "winter", "kids", "family", "budget", "nocar", "outdoor"], al=["Nakajima Park cross-country skiing", "Nakajima Park ski course", "cross-country skiing Sapporo", "Nakajima Sports Center", "中島公園 歩くスキー", "歩くスキー", "中島体育センター"],
    tt="Namboku Line to Horohira-bashi, Exit 1, then about 5 min on foot to the Nakajima Sports Center",
    hl=["Three loops: 200 m flat, 300 m, 600 m with slopes", "4 Jan–28 Feb 2027, 10:00–16:00", "Evenings to 20:00 from 23 Jan to 7 Feb (last rental 19:30)", "Rental ¥1,500 for visitors; minors and high school students free", "Horohira-bashi Exit 1, about 5 min; toilets and lockers"],
    season="4 Jan – 28 Feb 2027",
    av=A("experience", open=[["2027-01-04", "2027-02-28"]], outside="closed", hours="10:00–16:00 (to 20:00 from 23 Jan to 7 Feb, last rental 19:30)", price="Rental ¥1,500 (visitors); minors and high school students free", status="verified", checked="2026-12-17", src=SHD, note="Popular sizes can run out when it's busy."),
    )
# 28 Dec 18:21 run (our guide, facts checked in it 14 Dec 2026 against JR Hokkaido's press release)
ADI = "abashiri-drift-ice-cruise-aurora"
add("ryuhyo-train", "Ryuhyo Monogatari, the sea-ice train (Abashiri to Shiretoko-Shari)", "experience", "Abashiri", ADI,
    "Ride JR Hokkaido's winter-only local train along the Okhotsk coast from Abashiri towards Shiretoko, watching the drift ice from your window.",
    "Every winter JR Hokkaido runs the Ryuhyo Monogatari ('drift ice story'), an all-reserved local train along the Okhotsk Sea coast from Abashiri to Shiretoko-Shari, passing Kitahama and Hama-Koshimizu on the way. It's a slow, inexpensive way to see the sea ice from land, and a good pairing with the Aurora icebreaker cruise from Abashiri. On a day when the boat is cancelled by wind or ice, the train may be your best view of the frozen coast. In 2027 it runs from 30 January to 28 February, leaving Abashiri at 9:50 and 13:04. All seats are reserved, so book a seat before the day.",
    "Half a day", ["train", "driftice", "winter", "views", "nature", "nocar", "beyond"], al=["Ryuhyo Monogatari", "Ryuhyo Monogatari train", "drift ice train", "sea ice train", "Senmo Line winter train", "流氷物語号", "流氷物語"],
    season="30 Jan – 28 Feb 2027",
    tt="Starts at JR Abashiri Station; runs along the coast to Shiretoko-Shari",
    hl=["Winter-only local train along the Okhotsk coast", "Abashiri to Shiretoko-Shari via Kitahama and Hama-Koshimizu", "2027: 30 Jan–28 Feb, leaves Abashiri 9:50 and 13:04", "All seats reserved", "A view of the ice from land, even when the icebreaker is cancelled"],
    av=A("experience", open=[["2027-01-30", "2027-02-28"]], outside="closed", hours="Leaves Abashiri at 9:50 and 13:04", price="", reserve="required", rnote="All-reserved train: book a seat.", status="verified", checked="2026-12-14", src=ADI, note="Dates, departures, route and all-reserved seating from our drift-ice guide, which took them from JR Hokkaido's winter 2026–27 press release (22 Oct 2026). Fare isn't in our guide."))
# 29 Dec 00:20 run (GOOD LUCK TRIP page read 29 Dec 2026; train time from our Noboribetsu guide)
add("nixe", "Noboribetsu Marine Park Nixe (an aquarium in a castle)", "family", "Noboribetsu", NB,
    "Walk into a Danish-style castle that's an aquarium inside: a fish-filled crystal tower, a shark tunnel, dolphin and sea lion shows and a penguin parade, by Noboribetsu Station.",
    "Noboribetsu Marine Park Nixe is an aquarium built inside a red-brick castle modelled on Egeskov Castle in Denmark, and the whole castle is aquarium. It keeps about 400 species and 20,000 creatures: at the entrance an 8 m 'Crystal Tower' tank with Napoleon fish, then a tunnel under sharks and rays, one of Hokkaido's largest touch pools and a jellyfish room with light and sound. Dolphin and sea lion shows run every day, and the penguins come out for a parade through the year. Outside there are small fairground rides (NixeLand) and a restaurant, with ramps and lifts for pushchairs. It's mostly indoors, so it's a good family stop on a snowy day, before or after the hot springs up the hill. Open 9:00–17:00, with occasional maintenance days. Junior high age and up ¥3,200; age 4 to elementary school ¥1,600. It's about 5 minutes on foot from JR Noboribetsu Station (about 1 hr 20 min by limited express from Sapporo) and about 15 minutes by car from Noboribetsu Onsen.",
    "2–3 hours", ["aquarium", "kids", "family", "indoor", "rainy", "winter", "nocar", "beyond"], al=["Noboribetsu Marine Park Nixe", "Marine Park Nixe", "Nixe", "Nixe aquarium", "Noboribetsu aquarium", "penguin parade Noboribetsu", "登別マリンパークニクス", "ニクス"],
    t=80, tt="About 5 min on foot from JR Noboribetsu Station (limited express from Sapporo about 1 hr 20 min); about 15 min by car from Noboribetsu Onsen",
    hl=["An aquarium inside a castle modelled on Denmark's Egeskov Castle", "About 400 species: 8 m Crystal Tower, shark-and-ray tunnel, touch pool, jellyfish", "Dolphin and sea lion shows daily; penguin parade through the year", "9:00–17:00; junior high and up ¥3,200, age 4–elementary ¥1,600", "5 min on foot from JR Noboribetsu Station"],
    av=A(hours="9:00–17:00 (some maintenance days)", price="Junior high and up ¥3,200; age 4 to elementary ¥1,600", status="verified", checked="2026-12-29", src=NB, note="Castle, species count, tanks, shows, penguin parade, NixeLand, hours, fees and access (5 min from JR Noboribetsu Station, 15 min by car from the onsen town) read on GOOD LUCK TRIP (gltjp.com 12778) on 29 Dec 2026; the Sapporo train time (Suzuran 17:05 → 18:23) from our Noboribetsu guide. Maintenance closing days aren't listed there: check the park's calendar. Show times aren't given either."),
    )
# 29 Dec 06:21 run (Japan Tourism Agency + Hokkaido official pages read 29 Dec 2026)
add("kussharo-sunayu", "Lake Kussharo and Sunayu (swans and a beach you dig for hot water)", "nature", "Lake Kussharo (Teshikaga)", HLX,
    "Scoop a hole in the sand on a lake shore in eastern Hokkaido and warm your feet as hot spring water seeps in, while whooper swans from Siberia float a few metres away.",
    "Lake Kussharo lies in Akan-Mashu National Park in eastern Hokkaido, and on its eastern shore is Sunayu, 'sand hot spring'. Dig a hole in the sandy beach and natural hot water wells up to fill it, so you can sit and soak your feet while you look across the lake. The ground is so warm here that in winter parts of the shore stay free of ice, and whooper swans fly in from Siberia to spend the season on the open water. Sunayu is used all year, with shops and toilets by the beach. On the lake's southern side is Kussharo Kotan, with an open-air bath right on the shore (its Ainu folklore museum is closed from November to late April). There's no train to the lake: it's about 60 minutes by car from Memanbetsu Airport, so it fits a winter drive or tour of eastern Hokkaido.",
    "1 hour", ["nature", "onsen", "winter", "animals", "photo", "unreal", "drive"], car=True, al=["Lake Kussharo", "Kussharo", "Kussyaro", "Sunayu", "Sunayu Onsen", "Kussharo swans", "whooper swans Hokkaido", "Kotan open-air bath", "屈斜路湖", "砂湯"],
    tt="About 60 min by car from Memanbetsu Airport; no train or bus details on the official pages",
    hl=["Dig into the beach and hot spring water wells up: a warm pool for your feet", "Whooper swans from Siberia winter on the ice-free shore", "In Akan-Mashu National Park, eastern Hokkaido", "Kussharo Kotan's open-air bath on the southern shore", "About 60 min by car from Memanbetsu Airport"],
    av=A(hours="Open shore, used all year", status="partial", checked="2026-12-29", src=HLX, note="Sunayu (dig the sand, hot water wells up, feet in the lake view), the whooper swans in winter, Kussharo Kotan's open-air bath and the Ainu folklore museum (closed Nov–late Apr), shops and toilets read on the Japan Tourism Agency's multilingual page (mlit.go.jp tagengo-db H30-00046) on 29 Dec 2026; Akan-Mashu National Park, ice-free shore, used all year and 60 min by car from Memanbetsu Airport on Hokkaido's official site (visit-hokkaido.jp spa 12084) the same day. No fees or public transport on either page."),
    )
# 29 Dec 12:20 run (Hokkaido official + JNTO pages read 29 Dec 2026)
add("lake-mashu", "Lake Mashu (the clear blue 'Lake of the Gods' in a snowy caldera)", "nature", "Lake Mashu (Teshikaga)", HLX,
    "Stand on the rim of a steep volcanic caldera in eastern Hokkaido and look down on one of the clearest lakes in the world, deep blue against the snow.",
    "Lake Mashu fills a caldera in Akan-Mashu National Park in eastern Hokkaido, about 20 km around, with steep cliffs on every side, so you look at it from viewpoints on the rim rather than walking down to the water. The Ainu called it Kamuito, the Lake of the Gods. It is known as one of the clearest lakes in the world, and in winter the sapphire-blue water stands out against the white slopes; in cold spells parts of the surface freeze into changing patterns, mist often drifts over it, and from late January to late February the trees around it can be coated in frost. The First Observatory is the easiest and most popular, with the Kamuy Terrace rest house (8:30–17:00, closed over New Year) and a car park that's free from November to April; the Third Observatory looks closer at the small island, Kamuishu. Looking is free. It's about 80–90 minutes by car from Memanbetsu or Kushiro Airport and about 20 minutes from JR Kawayu Onsen Station; buses from JR Mashu Station (about 30 minutes) start running in early February. Roads can be very slippery in snow.",
    "1 hour", ["nature", "views", "winter", "photo", "unreal", "free", "drive"], car=True, al=["Lake Mashu", "Lake Mashū", "Mashu-ko", "Mashuko", "Kamuito", "Lake of the Gods", "Mashu First Observatory", "Kamuy Terrace", "摩周湖"],
    tt="About 80–90 min by car from Memanbetsu or Kushiro Airport, 20 min from JR Kawayu Onsen; bus from JR Mashu Station (about 30 min) from early February",
    hl=["One of the clearest lakes in the world, in a steep-sided caldera", "Winter: deep blue water, ice patterns and mist; frost on the trees late Jan–late Feb", "First Observatory with Kamuy Terrace (8:30–17:00); car park free Nov–Apr", "Free to look; the Ainu called it Kamuito, Lake of the Gods", "About 80–90 min by car from Memanbetsu or Kushiro Airport"],
    av=A(hours="Viewpoints open at all hours; Kamuy Terrace 8:30–17:00 (closed over New Year)", price="Free; car park free Nov–Apr", status="partial", checked="2026-12-29", src=HLX, note="Caldera, ~20 km around, steep cliffs, Kamuito, the three observatories (First most popular, Third for Kamuishu Island), Kamuy Terrace, free, and the bus from JR Mashu Station (about 30 min) read on GOOD LUCK TRIP (gltjp.com 14720) on 29 Dec 2026; First Observatory hours 8:30–17:00, New Year closing, car park free Nov–Apr, 20 min by car from JR Kawayu Onsen and 80 min from Memanbetsu on Hokkaido's official site (visit-hokkaido.jp spot 10484) the same day; winter clarity, ice, mist, frost late Jan–late Feb, about 90 min from Kushiro or Memanbetsu and buses from Mashu Station from early February on JNTO's Lake Mashu winter page (japan.travel). Slippery roads: a reviewer note on GOOD LUCK TRIP."),
    )

# REEL FORMATS LEDGER (Ling 16 Dec 19:34: "需要你 proper 记录下哪一些 result…我不接受漏掉这回事")

**LENGTH (Ling 19 Dec 18:19): every format is now 30–40 s (max 45) with at least 2 points (usually 2). Enforced by reelkit + grader Q14/Q17.**
Every Reel format we have ever tried is listed here with its STATUS and RESULTS. A format is never dropped silently:
only Ling, or a self-review backed by numbers, can change ACTIVE → PAUSED/DROPPED, and the line must say who, when and why.
- The Reels producer sets "format": "<id>" (one id from the table) in every new reel/specs/*.json.
- The self-review (13:13 / 21:17) fills the RESULTS table below every run and CHECKS COVERAGE: every ACTIVE format with a daily target
  must have ≥1 Reel made or waiting in the last 48 h. A missing one is a FAILURE: say it first in the message to Ling and put it
  first in "MAKE NEXT".
- The nightly review (02:41, a separate session) audits the same coverage independently and reports any gap in its scorecard.

## Daily mix (of 13; Ling 16 Dec 19:34; changed 18 Dec 00:13)
FROM 18 DEC 12:31 (Ling: "我们还是 focus 冬天好了。现在一看到其他季节 view 超少，那我的目的是 affiliate，我必须要跟着当下最多人找的东西。内容。"): ALL 13 a day are WINTER, in the rotation below (daytrip 3 · contrast 1 · gohere 1 · list 2 · transport 1 · food 1, plus the rest winter day trips/activities and staycontrast). Spring and summer are PAUSED for Reels and new site content: their unposted Reels sit in reels-queue.json "parked" (parked_reason says so). Resume only when the data shows people searching (GSC/Trends rise for cherry blossom etc.), and propose that to Ling with the numbers first; the old 1 Jan / 15 Jan ramp is cancelled.
SUPERSEDED (Ling 18 Dec 00:13: "spring and summer weak so we still focus winter now but not losing spring and summer… focus on keyword like spring or month… not sure it works"): 1 spring + 1 summer a day (moderate cut from 2+2, never 0), the other 11 winter with the rotation below (+1 daytrip, +1 list). Spring/summer Reels now run the MONTH-KEYWORD TEST (format row "monthkw"): the spoken hook and cover name the month or season people search, e.g. "Japan in April? Three cherry blossom spots near Tokyo." / "Hokkaido in July? Three lavender farms worth the trip."; set "test":"monthkw" in the spec. Compare with the earlier spring/summer Reels (no month word) at the same age.
OLD (16–17 Dec): 2 spring + 2 summer (mainly activities; no plain "where to stay in spring" list yet — but a focused STAY CONTRAST is OK, see below) · 9 winter, rotating formats: day trip/activity 3 · contrast 1 · go-here-go-there 1 · list/first-timer 2 · airport/transport 1 · food/practical 1. Never two of the same format back to back.

## Formats
| id | what | status | target/day | decided |
|---|---|---|---|---|
| list | "N things to know / I wish I knew" v3 template (Otaru, Sapporo, Furano) | ACTIVE | 2 | Ling 8 Dec |
| daytrip | one Klook day trip/activity, titled like the tour, how the day works | ACTIVE | 3 (+spring/summer ones) | Ling 15 Dec 22:53 |
| contrast | "Don't X, do Y" / "Everyone goes to X, go here instead" (split or cut), v3 voice | ACTIVE (test, back 16 Dec) | 1 | Ling 16 Dec 19:32 |
| gohere | "From <base>: one free day, go here / go there" (3 options) | ACTIVE | 1 | self-review 16 Dec + Ling 16 Dec 19:34 |
| transport | airport / trains / passes / getting around in snow | ACTIVE | 1 | Ling 15 Dec 22:52 |
| food | food / practical answers (what to wear, etc.); since 21 Dec mostly "day-and-place food" (see PLAYBOOK FOOD = DAY + PLACE + WHAT YOU SEE) | ACTIVE | 3 (was 1; Ling 21 Dec 10:51) | Ling 16 Dec 00:45 · 21 Dec 10:51 |
| instead3 | USEFUL LIST: "Besides <the famous one everyone goes to>, 3 others worth it" / "<X> too busy? 3 instead" / "Going to <X>? 3 things changed": 1 name + why + one number each, real places only. A guiding pattern, not a fixed rule: use it where the topic fits | ACTIVE, favoured | ~4 (inside the existing counts, mainly from list/contrast/gohere) | Ling 21 Dec 13:28 |
| early5 | "BESIDES THE FAMOUS ONE" remakes + new ones (Ling 22:48: "osaka 除了 Kuromon Market 你必须知道的其他 market"): revised Kuromon→3 Osaka markets, Sapporo 3 foods besides lamb BBQ, Osaka 3 dishes never ordered, Snow Festival 3 instead; then new "besides X" lists (Nijo, Otaru Canal, Dotonbori, Nishiki, Tsukiji/Toyosu, Shibuya Sky, Asahiyama Zoo, Jozankei). "test":"early5" (+ "recut_of") | TEST from 21 Dec 22:48 | 3–4 (inside instead3) | Ling 21 Dec 22:40 + 22:48 |
| spring | spring activities (sakura spots, sakura day trips…) | PAUSED 18 Dec (Ling 12:31: focus winter, views too low) | 0 (paused 18 Dec) | Ling 16 Dec 19:32; 1/day from 18 Dec (Ling 00:13, weak so far) |
| summer | summer activities (lavender, festivals, fireworks, Fuji climb…) | PAUSED 18 Dec (Ling 12:31: focus winter, views too low) | 0 (paused 18 Dec) | Ling 16 Dec 19:32; 1/day from 18 Dec (Ling 00:13, weak so far) |
| days | "How many days in <Tokyo/Osaka/Hokkaido> in winter?" — the verdict by trip type (e.g. 3 days = city only, 5 = + 2 day trips, 7 = + one more area), each point = what that length gets you and who it suits. Needs a planning page with a day-by-day plan for each length + where to stay + day-trip booking lines. Pair with the "plan" CTA test | DONE 22 Dec: all 4 cities posted; keep only broad ones (Hokkaido/Tokyo level), NO more Kansai days | 1 a day until all 3 cities are done | Ling 18 Dec 18:28 |
| ctaplan | CTA TEST: Reel gives the decision (what/why), DM gives the doing (day-by-day plan, exact trains/times, where to stay, booking). End line names the concrete thing: "Comment DM and we'll send you the 3-, 5- and 7-day plans." — not "our full guide". No teasers, no holding back the 3 points. Set "test":"ctaplan"; compare comments per 1,000 views and DMs with same-age Reels | ADOPTED 22 Dec (was TEST 18 Dec (Ling 18:28) | on the "days" Reels + 1–2 other decision Reels a day | Ling 18 Dec 18:28 |
| monthkw | month/season keyword in hook + cover ("Japan in April?") on every spring/summer Reel; test flag "test":"monthkw" | PAUSED 18 Dec (no spring/summer Reels now) | the 2 seasonal ones | Ling 18 Dec 00:13 |
| staycontrast | "Most people stay in X. We'd pick Y, because <one concrete reason>. X works too if …" — never call X bad; CTA "DM for our full comparison"; needs an in-depth X-vs-Y web page with booking lines for both One clear point per video, not a list of areas. Any season; Trip.com/Expedia line in the DM if the guide has one | ACTIVE (allowed, no fixed target; can fill the contrast slot) | 0–1 | Ling 16 Dec 19:47 |
| zoom | footage-only zoom-in + soft ding at each point start (titles/subtitles still) | STANDARD on every Reel | all | Ling 16 Dec 20:56 |
| len30 | 30-s version of any of the above (test flag "test":"len30") | TEST | 3 total | self-review 16 Dec |
| planner | planner screen Reels | DROPPED | 0 | Ling 15 Dec 22:43 (nobody clicked affiliate) |
| pick123 | "pick 1/2/3" engagement Reels | DROPPED | 0 | Ling 15 Dec 21:17 (all looked worse) |
| external | remakes of external videos | DROPPED | 0 | Ling 15 Dec 08:42 |
| oldstyle | pre-v3 pill/text Reels | DROPPED | 0 | Ling 8 Dec (v3 ≈5× views) |
| shopkinetic | kinetic-typography shopping-guide Reel ("we did the homework"), 15–25 s, numbers count up, guide phone pages slide in; renderer reel/kinetic.py; keyword SHOPALL | TEST from 22 Dec | ~1 (inside the 2 shopping a day) | Ling 21 Dec 23:28 + 23:31 |
| vs | (WORDING CHANGED 22 Dec 21:32: tags are SKIP / GO HERE (A, test vs-skip) or OVERHYPED / WORTH IT (D, test vs-overhyped), alternate; and since 23 Dec 08:41 ALSO P "Packed vs worth it" (test vs) — Osaka #1 = 7,577 views / 332 saves / 121 shares at 13 h; rotate P, A, D) vs Reel: 3 pairs, red / green tag per shot (reelkit clip label), one fact with a number per alternative; #1 osaka-packed-vs-worth-it-1 (22 Dec) | TEST from 22 Dec | ~1 (2/day for 3 days per Ling) | Ling 22 Dec 12:22 + 12:27 |
| wrongway | (23 Dec 19:30: animated ones so far kushikatsu, dotonbori touts, hiroshima tram, soup curry; footage-only monjayaki) "First time at X? WRONG WAY / RIGHT WAY + why" etiquette Reel, real footage, 2 mistakes, 25–35 s (idea from @thejapanlogic, never their art) | PAUSED 29 Dec 22:53 (Ling: "不要说这种错误，不要这样做… 少人 DM 就算了"; 33 Reels, 51,587 views, 7 DMs = 0.14 per 1,000) | 0 | compare with vs after 6 |
| hotel | THREE TOKYO HOTELS Reels (brain/hotels/three-hotels.md): worry first, hotel last, own animation, no hotel photos, keyword TOKYOHOTEL; #1 room (tokyo-hotel-will-your-suitcases-open, 27 Dec), #2 convenience (tokyo-hotel-8-minutes-with-suitcases, made 27 Dec 12:20, queue index 233), ≥ 1 day apart | TEST from 27 Dec | 2 total, compare after 48 h | main chat 26 Dec 23:35 (Ling 23:34) |
| routes | route-card carousels | PAUSED | 0 | 3 reach (carousels only reach followers), 1 Dec |

## RESULTS (self-review fills this; median at ≥12 h old; views · avg watch % · comments/1k · DMs · saves · shares · n)
| format | latest numbers | updated |
|---|---|---|
| list | Suica in Hokkaido 4,123 at 36 h · 16.9 s · 4.4/1k · 9 DMs (best DM Reel); Snow Festival 1,716 at 17 h · 2.3/1k; 3 things changed 157 at 1 h (young) | 18 Dec 13:20 |
| daytrip | Hokkaido ~1,730 median (12–80 h): Beer 11,136, Moiwa 3,061, Biei 1,749; ice fishing 915 at 14 h with 24 s watch (best watch); Otaru snow park 202 at 10 h (weak start); outside Hokkaido 200–800 (Hiroshima 203) | 18 Dec 13:20 |
| transport | New Chitose flying home 6,915 at 23 h · 18.7 s · 2.6/1k · 8 DMs; Kansai by hotel 1,736 · 5.8/1k; train cancelled 641 at 16 h; New Chitose late landing 408 at 4 h (15.8 s, good start) | 18 Dec 13:20 |
| contrast | first-Hokkaido-winter 1,393 at 26 h · 16.1 s · 2 comments; Snow Festival too busy waiting | 18 Dec 13:20 |
| gohere | Sapporo half day 1,827 at 21 h · 3.3/1k · 2 DMs; Tokyo 246, Osaka 249 (stuck) → Hokkaido bases only | 18 Dec 13:20 |
| food | practical: Sapporo ice 2,934, Tokyo NYE 2,419; soup curry 379 at 9 h (young) | 18 Dec 13:20 |
| spring | dates 343 at 18.5 h (11 %, 1 DM), Kawazu 261 at 8.8 h (11 %): weak so far; 3 waiting | 17 Dec 21:25 |
| summer | lavender 429 at 13.7 h (10 %), Fuji climb 182 at 3.3 h (too young): weak so far; 2 waiting | 17 Dec 21:25 |
| len30 | Rail Pass 584 at 40 h (8.5 s), Osaka free day 249 at 33 h; plane or train next. Drop unless it beats ~1,500 at 24 h | 18 Dec 13:20 |

## Opening speed log
- 16 Dec 20:40: winners reach point 1 at ~3 s (hook 9 words); 16 Dec Reels ~4 s (10–12 words, empty pills) with lower watch time. Rule: hook ≤ 9 words (grader Q10/Q16). 12 of 14 waiting Reels re-cut.

| moretips | TEST from 19 Dec 18:33 | ending "<N> more … in our full guide. Comment DM" with N = guide <h2> headings not covered (spec "more", grader Q18) | about 1 in 3 new Reels | compare DMs/1k views vs normal ending after ~8 each |
| viral | TRY from 19 Dec 18:42 | Japan-wide topic everyone going to Japan would SEND to a travel mate (changed / not free / money mistakes / airport); 25–35 s, ≥2 points, best footage, "send this to …" line inside | 1 a day | KPI sends per reach ≥ 5%; goal one Reel > 100k |
| recut | TRY from 19 Dec 18:42 | new-opening 30–40 s re-cuts of top-share Reels (Otaru winter tips, New Chitose arrival, Beer Museum), slug "-v2" | max 1 a day | compare with the original at the same age |
- daytrip-timeline (a tour's day narrated hour by hour, e.g. "Mt Fuji's postcard day, hour by hour") — DROPPED 21 Dec 2026: Ling deleted the Mt Fuji one as useless. Daytrip Reels must lead with the viewer's question (worth it? tour or DIY? which one?), not the schedule.
- igcarousel "where to shop" — DROPPED 21 Dec 2026 (deleted by Ling). igcarousel "what-to-buy" (general, emotional: what you'd buy anyway → saves the most) — TESTING from 21 Dec.

## Opening clip log (7-day no-reuse rule, Ling 21 Dec 23:28)
- 22 Dec 00:40 MYT: pexels 17623715 (snow-monkeys-3-rules, c) · 6831076 (sapporo-ice-fishing-tempura, d) · 41119817 (tokyo-station-gifts, b) · 35468442 (mt-fuji-tour-2-things, a) · 36017334 (ginza-food-halls, d)
- 22 Dec 00:55 MYT: pexels 18672145 (shop-kinetic-we-checked-1599, b count-up)
- 22 Dec 02:30 MYT: commons Garinko2 (icebreaker redo, push-in) · commons Kinosaki Otani River 2026-02 (kinosaki redo) · pexels 34766461 (mt-fuji-5th redo, Fuji from ferry) · commons Kuromon-ichiba 201408 → pexels 30484176 (osaka-markets-v2) · pexels 28164172 (sapporo-foods-v2, lamb on iron pan)
- 22 Dec 04:30 MYT: commons Jonidan bout 2009 Sep → pexels 37606282 (osaka-sumo-show-before-march, d) · commons Asahiyama zoo Penguin (Keyaki) → pexels 37564964 (asahiyama-penguin-tour-pick-the-route, c) · commons Fukubukuro-5000yen-2010 → pexels 28869249 (tokyo-new-year-sales-go-on-the-2nd, b)
- 22 Dec 10:20 MYT: pexels 5775824 (japan-winter-dark-by-430, d) · 30484175 (osaka-january-plan-these-2-nights, a) · 12463020 (kyoto-station-gifts-go-on-a-saturday, d) · commons Asakusa Public Hall → pexels 18688462 (tokyo-january-passport-saves-3000, b)
- 22 Dec 14:10 MYT: commons Moiwa night view 20260703a → pexels 36392830 (sapporo-night-view-up-by-4, d) · pexels 31923752 (osaka-packed-vs-worth-it-1, f vs) · pexels 5855039 (nishiki-market-dont-eat-while-walking, c)
- 22 Dec 15:30 MYT: pexels 34183482 (tokyo-packed-vs-worth-it-1, f vs) · osaka vs re-cut keeps 31923752
- 23 Dec 01:20 MYT: pexels 31980668 (japan-new-year-these-places-close, b) · 10677739 (shop-kinetic-skip-the-research, c)
- 23 Dec 05:00 MYT: commons Shikotsu 2015 panoramio (1) → pexels 31257746 (lake-shikotsu-ice-festival-go-on-a-weekday, b, payoff1s) · commons Chankonabe (George N) → pexels 31053921 (tokyo-sumo-hot-pot-go-at-lunch, d)
- 22 Dec 16:50 MYT: pexels 32111756 (kyoto-bus-pass-skip-under-5-rides, b) · 31385441 (gion-side-lanes-10000-yen-sign, c) · 29006525 (osaka-amazing-pass-only-with-2-boats, a, payoff1s)

- 23 Dec 11:00 MYT: pexels 30835886 (tokyo-markets-skip-these-3, f vs-skip) · 20666407 (kyoto-packed-vs-worth-it-buses, f vs)
- 23 Dec 16:00 MYT: pexels 36601615 (osaka-night-views-overhyped-vs-worth-it, f vs-overhyped) · commons SuFlyer Yanaka Ginza from Yuyake Dandan → pexels 17418596 (yanaka-ginza-with-parents-walk-downhill, c, payoff1s)
- 23 Dec 17:00 MYT: pexels 34677977 (tokyo-in-february-snow-then-20-degrees, d, payoff1s) · 14184237 (osaka-in-february-land-on-the-15th, a) · 13598502 (monjayaki-first-time-dont-pour-it-all, c, wrongway #1)
- 24 Dec 00:10 MYT: pexels 8908333 (chopsticks-japan-never-do-these-2, c, wrongway animated) · 20666883 (kyoto-sights-packed-vs-worth-it, f vs P) · commons JR East Ueno Station Shinobazu Gate → pexels 34983118 (ueno-station-3-meals-from-560-yen, b)
- 24 Dec 03:20 MYT: pexels 36673718 (shrine-in-japan-dont-drink-from-the-ladle, c, wrongway animated) · 36672923 (shoes-off-in-japan-dont-do-these-2, c, wrongway animated)
- 24 Dec 07:10 MYT: pexels 31387474 (osaka-new-year-skip-these-3, f vs-skip) · 27974580 (japan-passport-and-lost-wallet-2-rules, c)
- 24 Dec 09:30 MYT: pexels 27626140 (tokyo-half-days-overhyped-vs-worth-it, f vs-overhyped) · 30246537 (hiroshima-besides-okonomiyaki-eat-these-2, e)
- 24 Dec 05:20 MYT: pexels 40852824 (ramen-shop-japan-dont-sit-down-first, c, wrongway animated) · 41447945 (card-in-japan-choose-yen-carry-cash, c, viral)
- 24 Dec 12:20 MYT: pexels 36326784 (sapporo-packed-vs-worth-it-1, f vs P) · 34183479 (asakusa-skip-nakamise-shop-kappabashi, a)
- 24 Dec 13:50 MYT: pexels 37565025 (otaru-winter-dark-by-4-book-these-2, d, payoff1s) · 39533079 → 19756871 (tokyo-snow-day-train-or-bus, a, direct) · 20666700 (kyoto-besides-matcha-eat-these-2, e, early5)

- 24 Dec 17:20 MYT: pexels 28883550 (japan-carry-your-passport-v2, c) · 34987892 (tokyo-tickets-skip-these-3-mistakes, f vs-skip, must-book) · 29006525 → commons SNW entrance (usj-ticket-wont-get-you-into-mario, d, must-book)
- 24 Dec 16:30 MYT: pexels 27132823 (hakone-one-night-leave-the-suitcase, c) · commons 251129 Yubatake Kusatsu 03 → pexels 41121554 (kusatsu-hot-springs-take-the-4000-yen-bus, b, direct) · pexels 37938554 (tokyo-old-sweets-3-for-under-1200-yen, d, payoff1s)

- 24 Dec 19:50 MYT: pexels 31385454 (kyoto-kimono-rental-back-by-530, d, payoff1s, must-book) · 36365140 (harajuku-shrine-before-the-shops, d, payoff1s, viral shopping) · 35535321 (japan-esim-install-before-you-fly, d, must-book) · re-titles keep their openings (otaru 37565025, hiroshima 30246537, kyoto 20666700, izakaya 34608546)
- 25 Dec 15:10 MYT: pexels 31387236 (nara-overhyped-vs-worth-it, f vs-overhyped) · 39183838 (tokyo-new-year-packed-vs-worth-it, f vs P)
- 25 Dec 17:20 MYT: pexels 41050702 (fukuoka-skip-these-3-go-here, f vs-skip)
- 25 Dec 19:10 MYT: pexels 30880166 (tokyo-dinner-cruise-worth-13200-yen, a, payoff1s, must-book)
- 26 Dec 00:20 MYT: pexels 37014907 (tokyo-rainy-day-2-plans-under-a-roof, a, viral shopping rainy-day)
- 26 Dec 05:00 MYT: pexels 31065547 (tokyo-8am-arrival-drop-your-bags-first, a, viral, direct a-or-b)
- 26 Dec 12:20 MYT: pexels 28316820 (shinjuku-station-soba-at-620-ramen-all-night, b, payoff1s, food list)
- 26 Dec 01:20 MYT: commons Kenrokuen in winter 01 → pexels 31150391 (kanazawa-winter-skip-these-3-go-here, f vs-skip)
- 26 Dec 18:00 MYT: commons Nagoya csl snow piled up → pexels 19714341 (nagoya-first-time-skip-these-3-go-here, f vs-skip) · kyoto gifts re-title keeps 12463020
- 26 Dec 23:55 MYT: pexels 32027895 (hiroshima-miyajima-packed-vs-worth-it, f vs P)
- 26 Dec 21:10 MYT: pexels 35282105 (okinawa-winter-skip-these-3-go-here, f vs-skip)
- 27 Dec 09:40 MYT: pexels 18996107 (tokyo-hotel-will-your-suitcases-open, d, Shinjuku towers moving low angle)
- 27 Dec 12:20 MYT: pexels 36848779 (tokyo-hotel-8-minutes-with-suitcases, d, Tokyo side street + level crossing)
- 27 Dec 16:00 MYT: pexels 31453316 (osaka-lunch-packed-vs-worth-it, f vs P, Dotonbori time-lapse) · 32603368 (japan-customs-cold-pills-and-jerky, c, viral shopping, J-AIR jet taxiing at dusk)
- 27 Dec 21:00 MYT: pexels 31150442 (sapporo-lamb-barbecue-all-you-can-eat-4500, b, Sapporo snowy night street, direct price-now, must-book) · 36017334 (osaka-gifts-two-food-halls-one-stop-apart, d, food-hall counter, payoff1s, shopping depachika; last opener use 22 Dec) · 31295805 (yokohama-chinatown-dinner-37-min-from-shibuya, d, Yokohama Chinatown gate at night, payoff1s, food)
- 28 Dec 01:50 MYT: pexels 39438148 (osaka-hotel-near-namba-which-namba, d, Dotonbori canal evening, hotel) · 29266034 → commons Ghibli Museum ivy wall (Jakub Hałun) (ghibli-museum-tickets-on-sale-the-10th, b, viral must-book) · 37590959 (shibuya-sky-sold-out-try-tokyo-city-view, a, Shibuya Crossing from above, direct a-or-b, must-book)
- 28 Dec 12:10 MYT: pexels 41567943 (osaka-rainy-day-2-covered-streets, a, rainy street with clear umbrellas, viral shopping rainy-day)
- 28 Dec 10:20 MYT: pexels 36777798 (dotonbori-boat-20-minutes-2000-yen-worth-it, a, Dotonbori canal at night with boats, direct price-now, must-book) · 40047465 (convenience-store-japan-3-mistakes-tourists-make, b, hand pulling an onigiri from a paper bag, dd-b shopping konbini; 36017334 was the 27 Dec opener so it moved inside) · 20085631 (shinjuku-food-tour-first-night-then-alone, d, skewers grilling over flames, payoff1s, must-book)
- 28 Dec 16:50 MYT: pexels 5854716 (hozu-river-boat-kyoto-winter-worth-it, a, boatman poling a wooden boat, payoff1s, must-book) · 35978144 (tokyo-trains-3-mistakes-tourists-make, b, Yamanote train sliding past, dd-b footage-only) · 37958905 (osaka-sunset-umeda-sky-or-harukas, a, Umeda Sky Building tilt, direct a-or-b, must-book)
- 28 Dec 21:30 MYT: pexels 31358765 (ginkakuji-now-1000-yen-walk-in-this-way, b, Ginkaku-ji garden slow move, direct price-now) · 35145857 (kobe-day-from-osaka-start-uphill-end-by-the-sea, d, Kobe harbour + boat, payoff1s, must-book) · Commons Cha Gayu 20141001 → pexels 37473036 (nara-day-trip-eat-these-2-local-dishes, e, food list, moretips)
- 25 Dec 11:20 MYT: pexels 37738769 (japan-send-your-suitcase-to-the-next-hotel, b, viral) · 32220756 (kyoto-sagano-train-off-in-winter-book-30-days-ahead, a, must-book)

- 29 Dec 01:20 MYT: pexels 20666879 (fushimi-inari-keep-climbing-past-the-first-gates, b, torii tunnel walk, viral, payoff1s) · 36232992 (ikebukuro-sweets-at-seibu-dinner-at-tobu, d, cream buns torched at a Japanese counter, viral shopping area-evening, payoff1s)
- 29 Dec 04:30 MYT: commons Koyasan-Okunoin-sando → pexels 37319618 (koyasan-day-trip-from-osaka-7-hours-up-top, d, cedar road) · commons Hanton rice → pexels 31387614 (kanazawa-2-local-lunches-hanton-rice-black-curry, e, payoff1s) · commons Arima Yumotozaka → pexels 41024231 (arima-onsen-650-yen-bath-or-7920-yen-lunch, a, direct a-or-b)

- 29 Dec 10:40 MYT: pexels 31387726 (conveyor-sushi-japan-3-mistakes-tourists-make, b, kaiten belt + menu board, dd-b) · 37564964 (sapporo-day-trips-2-plans-to-skip-in-winter, a, JR Hokkaido train in snow, vs-skip; last opener 22 Dec) · commons Depachika.jpg → pexels 36017334 inside (food-hall-japan-3-mistakes-tourists-make, b, dd-b shopping depachika)

- 29 Dec 16:00–16:45 MYT: pexels 41365481 (japan-rail-pass-3-mistakes-tourists-make, b, N700 nose at Kyoto Station, dd-b) · 29715106 (niseko-ski-rental-what-it-costs-per-day, a, chairlift POV with skis, direct price-now) · Commons Japan Kawagoe (Balabd) -> pexels 38702452 (kawagoe-from-tokyo-which-station, a, bell tower street -> Seibu train, direct a-or-b)
- 30 Dec 01:10 MYT: pexels 31150436 (sapporo-free-day-otaru-or-noboribetsu, b, old red-brick building in falling snow, direct a-or-b) · 31150440 (sapporo-in-january-lights-and-penguins, b, snowy Sapporo night with lit trees, payoff1s)
- 29 Dec 21:00 MYT: pexels 30683352 (daimaru-sapporo-thursday-sushi-dinner-v2, b, tuna loin sliced, recut, payoff1s) · 20162399 (tokyo-station-character-street-outside-the-gates, b, Tokyo Station tracks with Shinkansen, shopping souvenirs, payoff1s)

- 30 Dec 12:20 MYT (recuts, same slugs; never-posted versions replaced): commons Japan Kawagoe (Balabd) → pexels 36848779 (kawagoe-from-tokyo-which-station, b, bell tower then level-crossing train; 36848779 opened the withdrawn suitcase Reel, never posted) · pexels 31150440 graded (sapporo-in-january-lights-and-penguins, b, lit trees in snow; its own unposted 30 Dec opener) · 36232990 → 36017334 (daimaru-sapporo-thursday-sushi-dinner-v2, d, sushi-counter tuna cut; 36017334 opened 27 Dec so it moved second)
- 30 Dec 04:00 MYT: pexels 31150437 (sapporo-food-packed-vs-worth-it, f vs P, snowy Sapporo night street) · 29195779 (tokyo-winter-how-many-days-v2, b, Tokyo skyline + Skytree at sunset, recut)
- 30 Dec 16:20 MYT (recuts, same slugs): pexels 29195779 (tokyo-winter-how-many-days-v2, b, skyline at sunset, kept) · 35145857 (kobe-day-from-osaka-start-uphill-end-by-the-sea, d, Kobe harbour, kept) · Commons Cha Gayu 20141001 brightened → pexels 37473036 (nara-day-trip-eat-these-2-local-dishes, e, kept)
- 30 Dec 20:20 MYT: pexels 15985937 (hokkaido-first-time-skiing, b, busy beginner area + chairlift, kbyg-orig, ski angle H-A) · 15985936 (tokyo-ski-day-trip-3-places, b, ski angle T1) · 20179798 (hokkaido-powder-from-sapporo, d, snowboarder in fresh snow, ski angle H-B)
- 30 Dec 21:00 MYT: pexels 35119650 brightened (karuizawa-ski-from-tokyo, b, snowy fields past a train window, ski angle T2)
- 30 Dec 21:00–21:40 MYT: nk 35803567 (hokkaido-ski-base-niseko-furano-or-sapporo, b, Niseko gondola over busy slope, ski angle H-C) · pexels 35468483 (fuji-snow-day-from-tokyo-fujiten-or-yeti, b, Fuji in blue sky, ski angle T3) · 35803559 (osaka-kyoto-snow-day-rokko-or-biwako-valley, b, bright busy snow area, ski angle O1)

### RESULTS ctaplan + days (decided 22 Dec 20:10 MYT, 4 days of data)
- ctaplan Reels (5): Hokkaido days 3,275 views / 14.5 s / 7 DMs · Jan or Feb 2,808 / 14.2 s / 41 saves / 2 DMs · Tokyo days 1,835 / 9.7 s / 21 saves / 2 DMs · Kyoto 2 or 3 days 770 / 6.7 s / 2 DMs · Osaka 2 or 4 days 634 / 6.2 s / 1 DM.
- Same-age normal-CTA Reels (median per day): 19 Dec 1,987 views / 11.3 s / 0.97 comments per 1k; 20 Dec 1,889 / 8.5 s / 0.64; 21 Dec 1,147 / 7.2 s / 0.65.
- Comments per 1k on ctaplan: Tokyo 2.2, Jan/Feb 1.4, Osaka 3.2, Kyoto 5.2 (2–5x the normal CTA). DMs: 14 of the 57 unique DMs since 18 Dec 18:40 (25 %) came from these 5 Reels (~9 % of Reels posted); 1.5 DMs per 1k views.
- Views: Hokkaido-level questions beat the median, Tokyo about median, Kansai (Osaka, Kyoto) well under with 6–7 s watch.
- Pages: Tokyo, Osaka, Kyoto days pages live (3.7–5.1k words, booking links); Hokkaido 3-5-7 deepened (5.3k words, 20 sections).
- Affiliate clicks per page: NOT checked in this run (GA4/Travelpayouts) — goes into the 23 Dec daily report.
- DECISION: plan-style concrete ending ("Comment DM and we'll send you the <exact thing>") is now the default on every decision/planning Reel. "days" as a series is finished; no Osaka/Kyoto "how many days" again; new decision Reels stay broad (big city / whole Hokkaido).
- 31 Dec 01:30 MYT: pexels 20179800 (hokkaido-ski-with-kids, b, small skier far across bright slope, kbyg-orig, ski angle H-D) · 35669448 brightened (arashiyama-3-things-to-know-before-you-go, b, bamboo path walk, kbyg-orig, most-common #3)
- 31 Dec 05:20 MYT: pexels 35204080 (gala-yuzawa-3-things-to-know-before-you-go, b, E7 bullet train at a bright platform, kbyg-orig, ski angle T5) · 38772219 (hokkaido-ski-no-car-no-gear-from-sapporo, b, snowboarder on a bright open slope, kbyg-orig, ski angle H-E) · 31363771 (kyoto-first-trip-3-things-to-know-before-you-go, b, quiet lane to the Yasaka pagoda, kbyg-orig, most-common gateway)
- 31 Dec ~11:30 MYT: HU1 japan-trip-packed-or-loose (human, H1, re-rendered + queued for the 19:45 slot, no dm_strip) · sapporo-in-february-3-things-that-change (list, kbyg-orig, Commons Snow Festival 2007 photo opener, dm_strip ON "Comment DM · full guide") · HU4 first-hour-after-you-land-new-chitose (human, pexels 32604106 JAL jet opener, dm_strip ON "Comment DM · train, bus or taxi"). HU2 couples-argue-on-holiday-3-things-before-japan rendered, NOT queued (grader Q24, see REDO-REELS).
- 31 Dec ~16:45 MYT: HU3 what-you-remember-is-the-part-you-didnt-plan (human H3, approved script word for word, WANDER, pexels 20666700 Yasaka lane opener, dm_strip ON "Comment DM · places to just walk", not_before 2 Jan 11:40Z) · HU5 first-time-seeing-snow-you-dont-need-to-ski (human, SNOWFUN, pexels 31150391 snowfall on old Sapporo building, brightened; dm_strip OFF, not_before 1 Jan 11:40Z) · tokyo-2-local-shopping-streets-croquettes-and-oden (shopping area-day, viral, payoff1s, pexels 37564580 level-crossing side street opener, Commons Togoshi Ginza + Sunamachi oden photos; dm_strip OFF, not_before 1 Jan 12:45Z)
- 31 Dec ~22:40 MYT: pexels 35803570 (tokyo-snow-day-for-kids-3-places-no-skiing, b, busy bright Japanese snow area, kbyg-orig, ski angle T4, dm_strip ON "Comment DM · all 5 places") · 11309945 (last-day-of-a-trip-make-the-airport-the-plan, b, Mt Fuji from a plane window, human HU6, FLYHOME, dm_strip OFF) · 31150441 brightened (sapporo-snow-festival-week-3-things-to-book-first, b, snowy Sapporo night street with lit trees, kbyg-orig, MOST COMMON #13, SNOWFESTIVAL, dm_strip ON "Comment DM · rooms night by night")
- 1 Jan ~01:00–02:15 MYT: pexels 37989405 brightened (day-three-everybody-gets-tired-put-the-easy-day-in-the-middle, human HU7, WANDER, bright Tokyo street with people far, dm_strip ON "Comment DM · half-day trips from Tokyo") · 32604106 brightened (new-chitose-to-ski-resorts-how-to-get-to-each, b, JAL jet taxiing, kbyg-orig, ski angle H-F, not_before 2 Jan 16:00Z, dm_strip OFF) · 34987892 brightened (your-friends-went-there-so-you-feel-you-must, human HU8, SKYTREE, looking up at Skytree in blue sky, dm_strip OFF, not_before 2 Jan 16:00Z)

- 1 Jan ~05:00 MYT: pexels 30754957 (niseko-too-busy-3-hokkaido-resorts-instead, b, skier in powder between snowy trees, kbyg-orig instead3, ski angle H-H, dm_strip ON) · 20032436 (too-cold-for-your-parents-hokkaido-in-winter, b, people with umbrellas walking up a bright snowy slope, human HU10, SAPPOROWINTERTIPS, dm_strip OFF) · 36549264 (the-rainy-day-that-ruins-the-plan, b, bright rainy Japanese street, human HU9, TOKYORAIN, dm_strip ON)
- 1 Jan ~10:00–11:20 MYT: pexels 29018620 (couples-argue-on-holiday-3-things-before-japan, human HU2/H2, STAY, couple far on the Odaiba waterfront at sunset; replaced 4711774 = Akihabara flyer girl in costume mid-frame; dm_strip OFF; not_before 1 Jan 11:40Z = 19:45 MYT) · 27132823 (hakone-day-trip-from-tokyo-2-things-to-know-first, b, Lake Ashi blue water, daytrip kbyg-orig, FREEPASS, nightly-review test, dm_strip ON "Comment DM · every fare on the loop") · 41612412 (parents-say-anything-is-fine-one-base-osaka, human HU11, OSAKA, bright Umeda intersection with people far, dm_strip OFF, not_before 4 Jan 10:00Z = 18:00 MYT FB slot)
- 1 Jan ~16:00–17:30 MYT: commons @tamaina Disney Resort Line monorail video (tokyo-disney-3-things-before-you-buy-tickets, b, Mickey-window monorail sliding in, kbyg-orig list, MOST COMMON #1, DISNEY, dm_strip ON "Comment DM · which park for your group") · pexels 36667290 (cherry-blossom-2027-first-forecast-3-things-before-you-book, b, Tokyo Tower framed by sakura, kbyg-orig list, MOST COMMON #8, SAKURA2027, dm_strip OFF) · 34183481 (you-queued-an-hour-was-it-worth-it, b, Senso-ji pagoda crowd by day, human HU12, NIGHTWALKS, dm_strip ON "Comment DM · 4 night walks with maps", not_before 4 Jan 13:25Z = 21:30 MYT FB slot)
- 1 Jan ~22:30 MYT: commons Mount-Hakodate Night-view + Goryokaku Fort in winter photos inside; pexels 19857367 brightened (hakodate-in-winter-3-things-to-know-before-you-go, b, snowy rooftops to the sea at dusk, kbyg-orig list, Hokkaido gateway, HAKODATE, dm_strip OFF) · 37565025 brightened (best-day-last-hokkaido-winter-put-it-early, b, Otaru canal in snow, human HU13, HOKKAIDOTOURS, dm_strip ON; last opener use 24 Dec)

- 2 Jan ~03:00 MYT: pexels 38556435 brightened (kinkakuji-3-things-to-know-before-you-go, b, Golden Pavilion close by day, kbyg-orig list, MOST COMMON Kyoto, KINKAKU, dm_strip OFF) · 35535321 brightened (first-train-from-narita-pick-by-where-you-sleep, b, JAL jet in blue sky, human HU14, ARRIVE, dm_strip ON, not_before 5 Jan 13:25Z) · 11023781 (hiroshima-first-trip-3-things-to-know-before-you-go, b, Atomic Bomb Dome time-lapse, kbyg-orig list, gateway, HIROSHIMAFIRST, dm_strip OFF)

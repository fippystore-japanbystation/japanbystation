# Affiliates — the one list (started 2026-12-09, Ling asked "能够记住全部 affiliate 吗")
Read this before adding any booking link. Ling signs up / sets payout himself; we never create accounts or type passwords.

## Live
- Travelpayouts (account 810053, project 605155 "Japanbystation"). Payout method NOT set yet (Ling).
  - Klook: 5% (2% special activities), cookie 7–30 days, app counts. Links: site BOOK boxes (emrldtp.cc / Drive), DM links klook.tpx.lu with Sub ID "igdm" (Tools → Links). Targeted Offers OFF.
  - In the same catalog, not joined yet: Viator 8% (30 d, mobile web only), GetYourGuide 8% (31 d, mobile web only), Tripadvisor Experiences 8%, Booking.com (needs review, early Feb 2027), Agoda, Trip.com, KKday, Tiqets, Airalo, Yesim.

## Candidates (Ling 9 Dec, not applied)
- Awin publisher account: ID 3182493 (Ling, 9 Dec 22:35). API token NOT needed; never paste it in chat or the repo.
- MagicalTrip (small-group food / nightlife tours) — Ling applying via Awin 9 Dec; once approved, links = https://www.awin1.com/cread.php?awinmid=90267&awinaffid=3182493&clickref=<page-or-igdm>&ued=<url-encoded magical-trip.com page>: 8% per confirmed booking, 30-day cookie, monthly payouts via Awin (merchant 90267), claimed AOV $300 (merchant's own figure).
- byFood (restaurant booking, food tours, cooking classes): via Involve Asia (Malaysian network) or Impact; commission reported 4–5% (sources disagree, check on the offer page), 30-day cookie.
- Arigato Travel (food tours): 10% reported, $150 min payout (unverified).
- airKitchen (cooking classes): 10% reported, payout terms not public (unverified).

## Involve Asia (Malaysian network) — property "Japan by Station" approved 10 Dec 2026 (property id 1570507)
Links: Deeplink Generator (app.involve.asia/v2/publisher/deeplink-generator) → invl.me short links. Sub ID 1 = page slug (or "igdm" for DMs). Put site links in brain/aff-links.json (plain URL → invl.me); build.py swaps them and tags data-partner for GA.
Applied 10 Dec (Ling: "申请。所有适合的都做"):
- KKday Global — APPROVED instantly. Up to 14% (category-based), 30-day cookie, DMs/social allowed. Use ONLY where Klook doesn't sell the product (Klook stays the activities partner).
- Rakuten Travel — pending (ETA 2 working days). 4.2% on Japan hotels booked on travel.rakuten.com (English) after check-out; 0.7% if a Rakuten coupon is used. 30-day cookie, banners + DMs allowed. Best for ryokan / onsen pages.
- Trip.com — pending. Hotels up to 5.6%, trains 1.8%, airport transfer 3.5%, tours 2.5%; web cookie 30 days (app 7). Banners + DMs allowed.
- Booking.com (via IA) — pending. Hotels 2.8%, IN-SESSION only (no cookie), commission ONLY for visitors from Asian countries (MY, SG, PH, HK, TW, KR, TH, ID, VN, IN… not US/UK/EU/AU). NOT allowed: banners, social, DMs. Use only to wrap the existing booking.com buttons on pages.
- Tiqets — pending. 7% on all products, 30-day cookie, banners + DMs allowed. Backup for museum/attraction tickets Klook lacks.
- byFood is NOT on Involve Asia (checked 10 Dec) → only via Impact.
- Skipped: Agoda EU (EU-only), Hotels.com/Expedia/Traveloka (country sites), Go City (1.4%), Klook via IA (already via Travelpayouts), Pelago (overlaps Klook).

- STATUS 15 Dec: Rakuten Travel, Trip.com, Booking.com and Tiqets were all REJECTED on 11 Dec ("Property channel/promotional method is unsuitable for offer"; property = Blog, japanbystation.com). Reapply allowed from 19 Dec 2026. KKday is the only live IA program (3.5% base; 7% tours/experiences/transfers and 14% SIM for buyers from MY/SG/PH/TH/ID/VN/AU/NZ until 31 Dec) — not better than Klook overall, so no links placed yet.

## Placement plan (10 Dec, project lead)
- Hotels: the booking.com buttons on ~127 guides get wrapped with the IA Booking.com link once approved (earns from Asian visitors; today they earn nothing). The "also check hotels in CITY" line moves from Klook to Trip.com once approved (higher hotel rate, 30-day cookie). Ryokan / onsen / one-night pages (Hakone, Arima, Jozankei, Kawaguchiko Fuji-view, Ginzan, Kinosaki-type) get Rakuten Travel instead of Trip.com.
- Activities, passes, tickets: Klook stays. KKday/Tiqets only for a product Klook doesn't have.
- Banners: only partners that allow Display Banner (Rakuten, Trip.com, Tiqets, KKday); IA creatives only; one banner max per page, in the existing BOOK box area, never mid-story.
- DMs: rule unchanged (link only when the person asks for something bookable). Allowed in DMs: Klook (igdm), KKday, Trip.com, Rakuten, Tiqets. NOT Booking.com (IA forbids messenger traffic). Default DM reply still sends our guide page, which now carries the tracked links.

## Rules
- One partner per need on a page (don't show Klook AND Viator for the same tour). Max one BOOK box per page (2–4 options) + at most one in-text link where it answers the question.
- No affiliate links or wording in IG/FB posts, captions, Reels. DMs: only when the person asks for something bookable (Ling 9 Dec allowed it for Gigi's Niseko shuttle).
- Track: every new program gets a Sub ID / click_block so the nightly review can see clicks per program.

## 2026-12-10 14:30 Involve Asia status
- Property "Japan by Station" approved (email 13:24). Publisher ACCOUNT still under review: Apply/Promote show "only available to approved publishers, allow up to 48h". No links can be made yet.
- Already Pending in IA (Travel): Booking.com (up to 2.8%), Trip.com (up to 5.6%), Rakuten Travel (4.2%), Tiqets (7%).
- Ready once account approved: KKday Global (up to 14%, shows Promote), Pelago (up to 5.6%).
- byFood: NOT in IA directory (MY + International searched). Use byFood's own affiliate form instead if wanted.
- Plan when approved: hotels (Booking/Trip.com/Rakuten) on where-to-stay pages as a 2nd option next to existing box; one partner per need, one BOOK box per page; Sub ID per page / igdm.
- Re-check: scheduled 12 Dec 13:33.
- 2026-12-10 15:20: new page hokkaido-luxury-hotels-winter (5 luxury hotels). BOOK box uses Klook for now (Windsor hotel 270679, Risonare/Park Hyatt search, Niseko bus). When Trip.com is approved: swap the 3 hotel links to Trip.com hotel pages (Ling 10 Dec: Trip.com is the main hotel partner; Rakuten for ryokan/onsen like Akan Tsuruga). Photos: Wikimedia Commons, credited; hotel-owned photos are NOT used.
- 2026-12-11 11:56–11:57 (Ling's email screenshots): Involve Asia REJECTED Booking.com, Trip.com, Rakuten Travel, Tiqets — "property channel/promotional method unsuitable" (generic). byFood not in IA. Plan: apply Trip.com (5%) + Agoda (6%) via Travelpayouts (account 810053 already approved); Booking via TP only 4% one-session cookie. Awin logged out 10 Dec 23:40 → MagicalTrip status unknown until Ling signs in.

## Sakura Mobile (eSIM / pocket Wi-Fi) — APPROVED 14 Dec 2026 09:15 (Ling's email)
- Direct program, dashboard p.sakuramobile.jp/login.php (username lingcwei90; Ling signs in himself, never type the password).
- 14 Dec 09:17 link email arrived: https://www.sakuramobile.jp/lingcwei90-top (top page; one link). Added as 2nd option in the japan-esim-before-you-fly BOOK box. DM ESIM line stays Klook until we know Sakura's commission (check the dashboard).
- (earlier) Their email: affiliate links will come in a SEPARATE email "in a few days"; do NOT use the links shown in the dashboard until then. Banners: Dashboard → Marketing Materials → Banners.
- Plan once links arrive: japan-esim-before-you-fly (2nd option next to Klook eSIM, or swap if better terms) + DM booking line for ESIM; check commission/cookie in the dashboard first.

## GetYourGuide (15 Dec)
- Travelpayouts GYG connection request: DECLINED (link generator says so).
- Direct GYG Partner Program (partner.getyourguide.com, login fippystore@gmail.com, signed up 11 Dec): STILL UNDER REVIEW as of 16 Dec 00:11 (Opportunities page: "Your application is under review"). I wrongly called it active on 15 Dec because the dashboard and link builder open. Partner ID T68PPNS. Link format: https://www.getyourguide.com/<page>?partner_id=T68PPNS&utm_medium=online_publisher&cmp=<campaign>
- 22 Dec 19:28 email (Ling screenshot): GYG Creator Community membership DECLINED, reason: social account under 3,000 followers (we had ~830 on 21 Dec). The email still calls us "a GetYourGuide partner" and points to the Partner Portal, so the Partner Program links (T68PPNS) are a separate thing and stay. Re-apply to Creator Community once @japanbystation passes 3,000 followers.
- Ling 15 Dec 19:22: GYG for Japan too — Western trip planners use it (he does). Use on the WEBSITE (BOOK boxes, planner, day-trip guides) as the option next to Klook; DMs keep the one Klook line.

## Status check 16 Dec 00:20 (from the partners' own pages/emails)
- Trip.com direct: APPROVED — welcome email 11 Dec "start earning from TODAY", Alliance ID (AID) 11688076. Partner site not signed in in the built-in browser yet (Ling to log in).
- Agoda Global (CJ, advertiser 7865252, 4%): PENDING — CJ shows "Applied 11-12-2026", no active relationship. (CJ itself: Ling logged in 16 Dec.) Trip.com (Global) on CJ: not applied (we use Trip.com direct).
- GetYourGuide direct: UNDER REVIEW (see above). Expedia Creator: approved 11 Dec (email), browser needs Ling's sign-in. Partnerize (Marriott): browser needs Ling's sign-in.
- 16 Dec 00:22: Ling signed in to Trip.com partners (deeplink tool works), Expedia Creator, Partnerize. Partnerize: Marriott International + Homes & Villas by Marriott = "Pending request" (not joined; "Your campaigns" empty).
- Trip.com direct live 16 Dec 00:40: TRIPBOOK in build.py adds "<City> hotels on Trip.com" right after the hotel row on 9 where-to-stay pages (Sapporo 2, Osaka 3, Tokyo 3, Kyoto 1). Link = _TRIP(path, "web-<slug>"), AID 11688076, SID 338285263. GA4 partner "tripcom".

## Agoda (CJ) — APPROVED 16 Dec 2026 20:15 MYT
Welcome email from CJ "Agoda Global" to fippystore@gmail.com. Commission on DEPARTED accommodation bookings: 4% (up to 50/month), 4.5% (51–300), 5% (301+). Cookie only 1 DAY (Expedia 7 days). Brand bidding on search ads prohibited.
Links need CJ deep links (Ling signed out of CJ in the built-in browser on 16 Dec; he must sign in once). Use Agoda as an extra hotel option where Asian travellers book (Agoda is strong in Asia), not to replace Trip.com/Expedia lines.
Agoda live 16 Dec 20:40: CJ PID 101956438, evergreen deep link 17364407, format https://www.kqzyfj.com/click-101956438-17364407?url=<encoded agoda URL>&sid=<sub>. On 13 where-to-stay pages (AGODABOOK in build.py), row order Expedia → Agoda → Trip.com. DMs keep Expedia (7-day cookie). Commission paid only on DEPARTED (completed) stays.
- Klook via Travelpayouts (news of 29 Dec, read 22:20 MYT): raised rates EXTENDED to 31 March 2027: tours 12%, activities 12%, hotels 8%. Transport stayed 5% (airport transfer booking of 29 Dec: 14.42 on 288.78); car charters sit under Transport on Klook, so expect 5%. NO commission (EA/SA list, docs sheet linked on the program page): Food & Dining, Events, shopping vouchers, eSIM top-up, flights, and single products incl. Kaiyukan ticket 598, USJ Express Pass 3407, Sapporo Beer Garden 5012. The Special Activities (2%) tab was not read.

# Sapporo food batch (v2.3). Every attribute below is taken from one of our three checked Sapporo food guides.
# Attributes we couldn't find are left empty, never guessed.
# meals: b breakfast · l lunch · d dinner · n late night (open after 22:00)
# cz: cuisine keys used by search. fam: family suitability ONLY where a guide states it (kids price, tatami, etc.)
GS = "food-near-sapporo-station"; GL = "sapporo-where-locals-eat"; GE = "sapporo-everyday-eats-jingisukan-miso-ramen"
C1, C2, C3 = "2026-12-01", "2026-11-24", "2026-12-04"
F = []
def f(id, n, ja, cz, cuisine, dishes, meals, nbh, where, hours="", price="", g=GS, chk=C1, closed=(), weekly=(), lo="", pay="", reserve="", fam="", holnote="", hol=None, geo="", note="", tags=()):
    F.append(dict(id=id, n=n, ja=ja, cz=list(cz), cuisine=cuisine, dishes=dishes, meals=meals, nbh=nbh, where=where, hours=hours, price=price, g=g, chk=chk,
                  closed=[list(c) for c in closed], weekly=[list(w) for w in weekly], lo=lo, pay=pay, reserve=reserve, fam=fam, holnote=holnote, hol=hol, geo=geo or ja, note=note, tags=list(tags)))
# ---- Sapporo Station: breakfast ----
f("northern-terrace", "Northern Terrace Diner", "ノーザンテラスダイナー", ["breakfast", "buffet", "western", "japanese"], "Hotel breakfast buffet", "Western and Japanese 'Hokkaido breakfast' buffet", "b",
  "Sapporo Station South", "Sapporo Grand Hotel East Building 1F, about 10 min from the South exit", hours="6:30–10:00 breakfast", price="¥4,000 adults · ¥2,000 children",
  reserve="Public bookings online and by phone", fam="Children's price", geo="札幌グランドホテル", tags=["breakfast"])
f("cafe-de-crie-kita2", "Cafe de Crie (JR Inn Sapporo Kita 2-jo)", "カフェ・ド・クリエ", ["coffee", "cafe", "breakfast"], "Coffee shop", "Coffee and light breakfast", "bl",
  "Sapporo Station South", "JR Inn Sapporo Kita 2-jo, about 6 min", hours="7:00–18:00 every day", price="Under ¥1,000", pay="Cards and IC cards", geo="JRイン札幌北2条", tags=["breakfast"])
f("marumi-coffee", "Marumi Coffee Stand", "マルミコーヒースタンド", ["coffee", "cafe", "breakfast"], "Specialty coffee (take-away)", "Specialty coffee; soft serve with espresso", "b",
  "Sapporo Station South", "Kita 2 Nishi 3, B1, 3 min", hours="From 7:30", tags=["breakfast"])
f("cozy-corner", "Coffee Plaza Cozy Corner", "コーヒープラザ コージーコーナー", ["coffee", "kissaten", "breakfast", "cafe"], "Kissaten (old-style coffee shop)", "Kissaten morning set", "bl",
  "Sapporo Station South", "Sapporo Kokusai Building B2, by subway Exit 8", hours="8:00–20:30 (Sundays and holidays to 19:30)", price="Under ¥1,000", pay="Cash only",
  closed=[["2027-01-01", "2027-01-01"]], geo="札幌国際ビル", tags=["breakfast"])
f("paul-stellar", "PAUL (Stellar Place)", "PAUL 札幌ステラプレイス", ["bakery", "breakfast", "french"], "French bakery", "French bread and a morning set", "bl",
  "Sapporo Station", "Stellar Place East 1F, 2 min", hours="From 8:00", note="39 seats.", geo="札幌ステラプレイス", tags=["breakfast"])
f("boulange", "BOUL'ANGE", "ブーランジェ", ["bakery", "breakfast"], "Bakery (standing counter)", "Pastries; five-seat standing counter", "b",
  "Sapporo Station South", "Daido Life Building B1, 5 min", hours="From 8:00 weekdays and Saturdays, 9:00 Sundays", geo="大同生命札幌ビル", tags=["breakfast"])
# ---- Sapporo Station: lunch / soup curry / noodles ----
f("okushiba-shoten", "Soup Curry Okushiba Shoten (Ekimae Soseiji)", "奥芝商店 駅前創成寺", ["soup curry", "curry"], "Soup curry", "Rich shrimp-broth soup curry", "ld",
  "Sapporo Station South", "Hokuren Building B1 (Pearl Town), 2 min", hours="11:00–15:00 and 17:00–22:00", price="About ¥1,000–2,000", geo="ホクレンビル", tags=["indoor"])
f("samurai-apia", "Rojiura Curry SAMURAI. (APIA)", "路地裏カリィ SAMURAI. アピア店", ["soup curry", "curry"], "Soup curry", "Vegetable-heavy soup curry", "ld",
  "Sapporo Station", "APIA West B1, 3 min, connected to the station", hours="11:00–21:30", geo="アピア 札幌", tags=["indoor"])
f("suage4", "Soup Curry Suage4 (miredo)", "スープカレー すあげ4", ["soup curry", "curry"], "Soup curry", "Soup curry", "ld",
  "Sapporo Station South", "miredo 2F, off the Chi-Ka-Ho walkway, 5 min", hours="11:00–21:00", geo="ミレド 札幌", tags=["indoor"])
f("garaku-sitatte", "Soup Curry GARAKU (sitatte sapporo)", "GARAKU sitatte sapporo", ["soup curry", "curry"], "Soup curry", "Soup curry", "ld",
  "Sapporo Station South", "sitatte sapporo B1, off the Chi-Ka-Ho walkway, 5 min", hours="11:30–15:30 and 17:00–21:00", geo="sitatte sapporo", tags=["indoor"])
f("deno-tantanmen", "175°DENO Tantanmen (North exit)", "175°DENO担担麺 札幌北口店", ["ramen", "noodles", "tantanmen", "chinese"], "Tantanmen", "Tantanmen with Sichuan pepper", "ldn",
  "Sapporo Station North", "1 min from the North exit", hours="10:30–22:45 every day", price="Under ¥1,000", pay="No cards; PayPay works", geo="175°DENO担担麺 札幌北口")
f("kiri-no-shita", "Kiri no Shita (APIA)", "霧の下", ["soba", "noodles", "japanese"], "Soba", "Sit-down soba", "ld",
  "Sapporo Station", "APIA B1, 3 min", hours="11:00–21:30", price="Lunch under ¥1,000", geo="アピア 札幌", tags=["indoor"])
f("maruchoku", "Maruchoku", "まるチョク", ["soba", "noodles", "bento", "japanese"], "Stand-up soba and bento", "Stand-up soba, bento", "l",
  "Sapporo Station North", "Kita 7 Nishi 6, about 6 min", hours="10:00–17:00", weekly=[[0, None, None], [1, None, None]], geo="まるチョク 札幌")
f("ichiryuan", "Ramen Sapporo Ichiryuan", "らーめん 札幌 一粒庵", ["ramen", "miso ramen", "noodles"], "Miso ramen", "Miso ramen; a pork-free miso ramen; vegan ramen if booked ahead", "ld",
  "Sapporo Station South", "Hokuren Building B1, 2 min", price="From about ¥1,000", reserve="Online booking (same-day lunch by 10:00)", weekly=[[2, None, None]],
  closed=[["2027-01-01", "2027-01-03"]], note="Closed Tuesdays and Monday evenings. 14 seats. No halal certifier named: ask when you book.", geo="ホクレンビル", tags=["pork-free option", "vegan option"])
f("kushidori-north", "Kushidori (North exit)", "串鳥 札幌駅北口店", ["yakitori", "izakaya", "japanese"], "Yakitori", "Hokkaido yakitori chain; weekday lunch sets", "ldn",
  "Sapporo Station North", "3 min (lunch shop); Kita 7 Nishi 4 for evenings", hours="Weekday lunch 11:30–14:00 · evenings until 23:30", price="Lunch sets under ¥1,000", geo="串鳥 札幌駅北口")
f("kitchen-shushu", "Kitchen Shushu", "キッチン シュシュ", ["hamburg steak", "western", "yoshoku"], "Japanese hamburg steak", "Hamburg steak lunch sets", "l",
  "Sapporo Station North", "Asty 45 B1, 5 min", hours="11:00–14:00 (Saturday lunch only)", price="Under ¥1,000", pay="No cards; PayPay works", weekly=[[0, None, None]], geo="アスティ45")
# ---- Sapporo Station: seafood ----
f("michimaro", "Umi Sakura Michimaro & Ezo Umi", "海さくらミチマロ&蝦夷海", ["seafood", "seafood bowl", "kaisendon"], "Seafood bowls", "Seafood bowls", "ld",
  "Sapporo Station", "JR55 Building 7F", hours="From 10:00", reserve="First come, first served", geo="JR55 札幌")
f("dekitateya", "Dekitateya (Stellar Place)", "できたて屋", ["seafood", "seafood bowl", "kaisendon", "grilled fish"], "Seafood bowls and grilled-fish sets", "Seafood bowls; grilled dried-fish sets", "ld",
  "Sapporo Station", "Stellar Place 6F", hours="11:00–22:00", geo="札幌ステラプレイス", tags=["indoor"])
f("hanamaru-stellar", "Nemuro Hanamaru (Stellar Place)", "根室花まる JRタワーステラプレイス店", ["sushi", "kaiten sushi", "seafood"], "Kaiten (conveyor) sushi", "Hokkaido kaiten sushi", "ld",
  "Sapporo Station", "Stellar Place 6F, 3 min", hours="11:00–22:00 (last order 21:30)", reserve="No bookings: take a numbered ticket", geo="根室花まる ステラプレイス", tags=["indoor"])
f("uni-murakami-sapporo", "Hakodate Uni Murakami (Sapporo)", "函館うに むらかみ 札幌店", ["seafood", "uni", "seafood bowl"], "Sea urchin", "Additive-free raw sea urchin bowl", "l",
  "Sapporo Station South", "Nippon Life Building B1", hours="Lunch 11:30–14:00", price="About ¥2,000–3,000 at lunch", geo="日本生命札幌ビル")
# ---- Sapporo Station: dinner and late ----
f("matsuo-ekimae", "Matsuo Jingisukan (Sapporo Ekimae)", "松尾ジンギスカン 札幌駅前店", ["jingisukan", "lamb", "bbq"], "Jingisukan (grilled lamb)", "Marinated lamb on the dome grill", "ld",
  "Sapporo Station South", "Nippon Life Building B1, 4 min", hours="11:00–15:00 and 16:30–22:30 (food last order 21:30)", price="Dinner about ¥4,000–5,000", lo="Food 21:30",
  closed=[["2026-12-31", "2027-01-02"]], geo="日本生命札幌ビル")
f("fudo", "Horumon Sakaba Fudo", "ホルモン酒場 風土.", ["jingisukan", "horumon", "bbq", "izakaya"], "Charcoal jingisukan and horumon", "Charcoal jingisukan, horumon", "dn",
  "Sapporo Station", "Sapporo TR Building 2F, 2 min", hours="Weekdays 16:00–23:30 · weekends and holidays from 13:00", lo="23:00", pay="Cards, no IC cards", geo="札幌TRビル")
f("kuromugi", "Soba Kiri Kuromugi", "そば切り 黒むぎ", ["soba", "noodles", "sake", "japanese"], "Hand-cut soba", "Hand-cut soba with a sake list", "dn",
  "Sapporo Station North", "4 min from the North exit", hours="17:30–22:30 (last order 22:00)", price="About ¥4,000–5,000", weekly=[[0, None, None]], note="Closed Sundays and holidays.", geo="そば切り 黒むぎ")
f("kitatora", "Kitatora", "きたとら", ["seafood", "izakaya", "shabu-shabu"], "Hokkaido seafood and shabu-shabu", "Hokkaido seafood, shabu-shabu", "dn",
  "Sapporo Station South", "NCO Sapporo B1, 2 min (subway Exit 16)", hours="17:00–23:30 every day (food last order 22:30)", price="About ¥4,000–5,000",
  closed=[["2026-12-31", "2026-12-31"]], geo="NCO札幌")
f("saburo", "Hokkaido Seafood Izakaya Saburo", "さぶろう", ["seafood", "izakaya"], "Seafood izakaya", "Hokkaido seafood", "dn",
  "Sapporo Station North", "Kita 6 Nishi 6, 4 min", hours="17:00–24:00 (food until 23:00)", price="About ¥3,000–4,000", geo="さぶろう 札幌")
f("sengyoten", "Hokkaido Sengyoten", "北海道鮮魚店", ["seafood", "izakaya", "sashimi", "grilled fish"], "Seafood izakaya", "Sashimi and grilled fish", "dn",
  "Sapporo Station North", "Kita 8 Nishi 4, 5 min", hours="Until 23:30", weekly=[[0, None, None]], geo="北海道鮮魚店")
f("hyakuya", "Hyakuya (WEST6)", "ひゃくや", ["seafood", "izakaya", "sashimi", "grilled fish"], "Seafood izakaya", "Sashimi and grilled fish", "dn",
  "Sapporo Station North", "Under the JR tracks at WEST6, 4 min", hours="Until 23:30", closed=[["2026-12-31", "2027-01-02"]], geo="ひゃくや 札幌")
f("tecchan", "Tecchan", "てっちゃん", ["kushiage", "izakaya"], "Kushiage (fried skewers)", "Kushiage fried to order", "dn",
  "Sapporo Station North", "Kita 8 Nishi 5, 5 min", hours="Until 23:30", price="About ¥2,000–3,000", geo="てっちゃん 札幌")
f("zangi-honpo", "Sapporo Zangi Honpo", "札幌ザンギ本舗", ["zangi", "fried chicken"], "Zangi (Hokkaido fried chicken)", "Zangi in about ten flavours", "dn",
  "Sapporo Station North", "3 min from the North exit", hours="Until 23:30", pay="Cash only", geo="札幌ザンギ本舗")
f("gyozaya-603", "Hakata Gyozaya 603", "博多餃子舎603", ["gyoza", "izakaya"], "Gyoza", "Gyoza", "dn",
  "Sapporo Station", "Sapporo TR Building 2F, 2 min", hours="To 24:00 (1:00 on Fridays and Saturdays)", geo="札幌TRビル")
# ---- central / Susukino / further out (locals guide, everyday guide) ----
f("garaku", "Soup Curry Garaku (central)", "スープカレー GARAKU", ["soup curry", "curry"], "Soup curry", "Pork-bone and herb broth simmered for two days", "ld",
  "Odori", "Basement at Minami 2-jo Nishi 2-chome, near Odori", g=GL, chk=C2, note="Closes when the broth runs out: go early.", geo="スープカレーGARAKU")
f("picante", "Picante (Kotoni)", "ピカンティ", ["soup curry", "curry"], "Soup curry", "Each curry cooked in its own small pot", "ld",
  "Kotoni", "Under the elevated JR Kotoni Station", g=GL, chk=C2, geo="ピカンティ 琴似")
f("rakkyo", "Sapporo Rakkyo (Kotoni)", "札幌らっきょ", ["soup curry", "curry"], "Soup curry", "Classic chicken, pork and tomato broth", "ld",
  "Kotoni", "Near Kotoni Station", g=GL, chk=C2, note="Closes on the third Wednesday of the month.", geo="らっきょ 琴似")
f("keyaki", "Ramen Keyaki", "けやき", ["ramen", "miso ramen", "noodles"], "Miso ramen", "Sapporo miso ramen", "ldn",
  "Susukino", "Minami 6-jo Nishi 3-chome, 3 min from Susukino Station", hours="10:00–2:00 (last order 1:45), every day of the year", lo="1:45", g=GL, chk=C2,
  hol=["2026-12-28", "2027-01-05", ""], holnote="Open every day of the year, per Sapporo's tourism site.", geo="けやき すすきの")
f("arinko", "Arinko", "ありんこ", ["onigiri", "breakfast", "japanese"], "Handmade onigiri", "'Cheese katsuo' rice ball with tonjiru miso soup", "bl",
  "Sapporo", "Handmade onigiri shop since 1980", g=GL, chk=C2, note="The tourism office suggests a picnic in Odori Park.", geo="おにぎりのありんこ", tags=["breakfast"])
f("sandria", "Sandria", "さんどりあ", ["sandwiches", "breakfast", "take-away"], "Sandwiches (take-away)", "Over 40 kinds; the double egg sandwich is the most popular", "bldn",
  "Sapporo", "Take-away only", hours="Open 24 hours", g=GL, chk=C2, geo="さんどりあ 札幌", tags=["breakfast"])
f("kita-no-ryoba", "Kita no Ryoba (Curb Market)", "北のグルメ 北の漁場", ["seafood", "seafood bowl", "breakfast"], "Market seafood", "Seafood at the market", "bl",
  "Curb Market", "Curb Market, Nijuyonken", g=GL, chk=C2, reserve="Free shuttle from hotels and JR Sapporo Station if you book a day ahead", geo="北の漁場 場外市場", tags=["breakfast"])
f("kitano-gourmet", "Kaisen-Shokudo Kitano Gourmet-tei (Curb Market)", "海鮮食堂 北のグルメ亭", ["seafood", "seafood bowl", "breakfast"], "Market seafood", "Seafood at the market", "bl",
  "Curb Market", "Curb Market, Nijuyonken", g=GL, chk=C2, reserve="Free shuttle from hotels and JR Sapporo Station if you book a day ahead", geo="北のグルメ亭", tags=["breakfast"])
f("kinotoya-odori", "Kinotoya (Odori Park shop)", "きのとや 大通公園店", ["soft serve", "dessert", "sweets", "cafe"], "Soft serve and cakes", "Hokkaido milk soft serve", "ld",
  "Odori", "Odori BISSE 1F, connected to Odori Station's underground passage", hours="9:00–20:00", closed=[["2027-01-01", "2027-01-01"]], g=GE, chk=C3, geo="大通BISSE", tags=["sweets", "indoor"])
f("hotei", "Hotei (Red Brick Terrace)", "中国料理 布袋 赤れんがテラス店", ["zangi", "chinese", "fried chicken"], "Chinese, famous for zangi", "Big zangi fried three times", "ld",
  "Sapporo Station South", "Akarenga Terrace 3F, Kita 2 Nishi 4", hours="11:00–14:30 and 17:00–21:30, every day", g=GE, chk=C3, geo="赤れんがテラス")
f("shingen", "Ramen Shingen (Minami 6-jo)", "らーめん信玄 南6条店", ["ramen", "miso ramen", "noodles"], "Miso ramen", "Miso ramen", "ldn",
  "Susukino", "2 min from Higashi-Honganji-mae tram stop, 10 min from Susukino Station", hours="11:00–1:00 every day", price="About ¥1,000", pay="No cards; PayPay works", g=GE, chk=C3, geo="らーめん信玄")
f("milk-mura", "Milk Mura", "ミルク村", ["dessert", "ice cream", "sweets", "bar"], "Ice cream with liqueur", "Hokkaido milk ice cream with a liqueur poured over", "dn",
  "Susukino", "Minami 4 Nishi 3, 6F", hours="13:30–23:30 (last order 23:00); Wednesday 17:00–23:00", lo="23:00", pay="Cash", weekly=[[1, None, None]],
  holnote="Closed over New Year (dates not given).", g=GE, chk=C3, geo="ミルク村 すすきの", tags=["sweets"])

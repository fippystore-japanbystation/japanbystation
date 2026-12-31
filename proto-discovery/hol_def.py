# New Year holiday audit, 28 Dec 2026 – 5 Jan 2027, checked 17 Dec 2026.
# Merged on top of AV in build_data.py.
#   na=True        opening hours don't apply (public street, park, canal, station, town, hotel)
#   hol=[a,b,url]  the official New Year schedule for these dates was read: days in a..b that aren't closed are CONFIRMED open
#   closed+=[[a,b,"likely"]]  closure taken from last season's schedule (shown as "likely closed")
#   special=[[a,b,text]]      changed hours on those dates
#   holnote        what we found (or didn't) about New Year at this place
CHK = "2026-12-17"
BOJ = "https://www3.boj.or.jp/otaru-m/guide/index.html"
H = {
# ---------- Otaru ----------
"boj-otaru": dict(closed=[["2026-12-29", "2027-01-05"]], hol=["2026-12-28", "2027-01-05", BOJ], status="verified", src_url=BOJ,
    hours="10:00–17:00 Dec–Mar, last entry 16:30 (9:30–17:00 Apr–Nov)",
    holnote="Official: closed 29 December to 5 January, and on Wednesdays (open when a Wednesday is a public holiday). Can also close for exhibition changes."),
"otaru-canal": dict(na=True), "sakaimachi": dict(na=True, holnote="A shopping street: the street is always there, but many shops shorten hours or close around 1 January."),
"otaru-station": dict(na=True), "yoichi-station": dict(na=True), "temiya-line": dict(na=True),
"omo5-otaru": dict(na=True), "hotel-nord-otaru": dict(na=True), "dormy-inn-otaru": dict(na=True),
"kitaichi-glass": dict(holnote="Listed as having no regular closing day, but no New Year schedule is published. Check before visiting between 28 Dec and 5 Jan."),
"music-box-museum": dict(holnote="Listed as open every day; travel listings don't cover New Year closures. Check before visiting between 28 Dec and 5 Jan."),
"canal-cruise": dict(holnote="Our guide has no sailings on 1 January (restarting 2 January). Last season it also stopped on 31 December, so check before booking those days."),
"tenguyama": dict(hours="Winter 9:00–20:00, last car up 19:48", src_url="https://tenguyama.ckk.chuo-bus.co.jp/en/hours-and-fees/", hol=["2026-12-28", "2027-01-05", "https://tenguyama.ckk.chuo-bus.co.jp/en/hours-and-fees/"],
    special=[["2026-12-31", "2026-12-31", "Last car up 16:48, last car down 17:00"], ["2027-01-01", "2027-01-01", "Last car up 15:48, last car down 16:00"], ["2027-01-02", "2027-01-03", "Last car up 16:48, last car down 17:00"]],
    holnote="Official: on 31 December and 2–3 January the last car up is 16:48 (down 17:00); on 1 January 15:48 (down 16:00). Other winter days 19:48."),  # audit 31 Dec: read on the operator's hours page
"otaru-art-base": dict(weekly=[[3, "2026-11-01", "2027-04-30"]], status="partial", hours="About 10:00–16:00 in winter (sources differ)",
    holnote="Closed on Wednesdays from November to April (when a Wednesday is a holiday it opens and closes the next day). Closed over New Year; exact dates not published."),
"takinami": dict(hol=["2026-12-28", "2027-01-05", ""], special=[["2026-12-31", "2027-01-03", "Special New Year hours"]], holnote="Our guide: closed only on 1 January, with special hours over New Year."),
"sankaku-market": dict(holnote="Closed 1 January per our guide; individual stalls set their own New Year days."),
"otaru-aquarium": dict(hol=["2026-12-28", "2027-01-05", ""], holnote="Our winter guide lists the aquarium open every day of the winter season, New Year included."),
"nikka-yoichi": dict(hol=["2026-12-28", "2027-01-05", ""], holnote="Closed 23 December to 7 January for the year-end break."),
"letao": dict(holnote="No New Year schedule found. Check before visiting between 28 Dec and 5 Jan."),
"rokkatei-otaru": dict(holnote="No New Year schedule found. Check before visiting between 28 Dec and 5 Jan."),
"masazushi": dict(holnote="Closed Wednesdays. No New Year schedule found."), "isezushi": dict(holnote="Closed Wednesdays. No New Year schedule found."),
# ---------- Sapporo ----------
"tv-tower": dict(closed=[["2027-01-01", "2027-01-01"]], hol=["2026-12-30", "2027-01-02", "https://www.tv-tower.co.jp/news.html?n=235"], status="verified",
    hours="9:00–22:00 (last observation deck entry 21:50)", src_url="https://www.tv-tower.co.jp/news.html?n=235",
    holnote="Official: normal hours on 30–31 December and 2 January; the whole tower is closed on 1 January."),
"t38": dict(closed=[["2026-12-31", "2027-01-01", "likely"]], holnote="Closed on 31 December and 1 January last season (JR Tower notice for 2025–26). The 2026–27 schedule isn't out yet."),
"beer-garden": dict(hol=["2026-12-28", "2027-01-05", "https://sapporo-bier-garten.jp/"], src_url="https://sapporo-bier-garten.jp/",
    holnote="Official: the whole beer garden closes on 31 December only. Poplar Hall reopens after renovation on 1 January 2027; the other halls open as usual."),
"beer-museum": dict(holnote="The museum lists 'year-end and New Year' as closing days without exact dates. Our guide has 31 December; check the other days."),
"moiwa": dict(hol=["2026-12-28", "2027-01-05", ""]), "daimaru-sapporo": dict(hol=["2026-12-28", "2027-01-05", ""], special=[["2026-12-30", "2026-12-30", "Food hall 9:00–20:00"], ["2026-12-31", "2026-12-31", "Food hall 9:00–18:00"], ["2027-01-03", "2027-01-03", "Reopens 9:30–20:00"]]), "shiroi-koibito": dict(hol=["2026-12-28", "2027-01-05", ""], special=[["2026-12-31", "2026-12-31", "10:00–17:00, tickets until 15:30"], ["2027-01-03", "2027-01-03", "10:00–17:00, tickets until 15:30"]]),
"odori-park": dict(na=True), "susukino": dict(na=True, holnote="An entertainment district: always there, but individual bars and restaurants set their own New Year days."),
"maruyama-park": dict(na=True), "nakajima-park": dict(na=True), "hokkaido-shrine": dict(na=True, holnote="Shrine grounds. Expect large New Year crowds for first prayers in early January."),
"nijo-market": dict(holnote="Open every day, but shops set their own New Year days. Check before visiting between 31 Dec and 3 Jan."),
"curb-market": dict(holnote="Open every day, but shops set their own New Year days. Check before visiting between 31 Dec and 3 Jan."),
"ramen-yokocho": dict(holnote="Each shop in the alley sets its own hours and New Year days."),
"daruma": dict(holnote="Open every day per our guide; no New Year schedule found."), "sumire": dict(holnote="Closed Wednesdays. No New Year schedule found."),
"hoheikyo": dict(holnote="Listed as open every day; we haven't seen a New Year notice."),
"dome-snow": dict(holnote="Season dates verified; New Year days not confirmed."), "takino": dict(holnote="Season dates approximate; New Year days not confirmed."),
# ---------- elsewhere ----------
"asahiyama-zoo": dict(hol=["2026-12-28", "2027-01-05", ""]), "furano-cheese": dict(hol=["2026-12-28", "2027-01-05", ""]), "furano-winery": dict(hol=["2026-12-28", "2027-01-05", ""]),
"jigokudani": dict(na=True), "jozankei": dict(na=True), "noboribetsu-onsen": dict(na=True), "lake-toya": dict(na=True), "oyunuma": dict(na=True),
"goryokaku": dict(na=True, holnote="The fort park itself is open ground. For Goryokaku Tower, see its own page."),
"park-hyatt-niseko": dict(na=True),
"mt-hakodate": dict(hol=["2026-12-28", "2027-01-05", "https://334.co.jp/news/2026/1123-22350/"], status="verified", src_url="https://334.co.jp/",
    hours="Winter (1 Oct–19 Apr): last car up 20:30, last down 21:00", special=[["2026-12-31", "2027-01-03", "Shorter New Year hours from 10:00: see the ropeway's notice"]],
    holnote="Official: open through New Year with shorter hours on 31 December–3 January (last season: last car up 17:30, observatory to 19:00)."),
"hakodate-asaichi": dict(holnote="Open all year, but each shop sets its own days off; many take a break around 1 January."),
}

# audit 31 Dec 2026 (run 34): New Year closing days read on each place's OWN site today. These places said "closed over New Year"
# without dates, so the walks offered them as "good now" on 31 Dec – 3 Jan.
_NY31 = {
 "railway-museum": dict(closed=[["2026-12-28", "2027-01-01"]], src_url="https://www.railway-museum.jp/news/pdf/20261206_3.pdf",
    holnote="Official: open until 27 December 2026 and again from 2 January 2027."),
 "science-museum-tokyo": dict(closed=[["2026-12-28", "2027-01-03"]], src_url="https://www.jsf.or.jp/guide/",
    holnote="Official: closed 28 December to 3 January, and on some Wednesdays."),
 "osaka-science-museum": dict(closed=[["2026-12-28", "2027-01-04"]], src_url="https://www.sci-museum.jp/info/calendar/",
    holnote="Official: closed from 28 December to 4 January."),
 "cup-noodles": dict(closed=[["2026-12-28", "2027-01-02"], ["2027-01-12", "2027-01-15"]], src_url="https://www.cupnoodles-museum.jp/en/osaka_ikeda/news/18182/",
    holnote="Official: closed 28 December to 2 January for New Year, and 12–15 January 2027 for maintenance."),
 "okinawa-prefectural-museum": dict(closed=[["2026-12-28", "2027-01-04"]], src_url="https://okimu.jp/guide/information/",
    holnote="Official: closed 29 December 2026 to 3 January 2027; 28 December and 4 January are Mondays, its weekly closing day."),
 "osaka-fine-arts": dict(closed=[["2026-12-28", "2027-01-04"]], src_url="https://www.osaka-art-museum.jp/information",
    holnote="Official: closed 28 December to 4 January (the museum says the dates can change by year)."),
 # audit 31 Dec run 35 (S212): each read on the place's own site 31 Dec 2026
 "nezu-museum": dict(closed=[["2026-12-26", "2027-01-04"]], src_url="https://www.nezu-muse.or.jp/jp/exhibitions/current/",
    holnote="Official: closed for New Year from 26 December to 4 January."),
 "origami-kaikan": dict(closed=[["2026-12-27", "2027-01-03"]], src_url="https://origamikaikan.co.jp/info1.php",
    holnote="Official: closed from the afternoon of 26 December to 3 January; open again from 4 January, 9:30."),
 "teien-art-museum": dict(closed=[["2026-12-27", "2027-01-04"]], src_url="https://www.teien-art-museum.ne.jp/en/news/20261216/",
    holnote="Official: closed 27 December 2026 to 4 January 2027."),
 "cupnoodles-yokohama": dict(closed=[["2026-12-29", "2027-01-02"], ["2027-01-12", "2027-01-15"]], src_url="https://www.cupnoodles-museum.jp/en/yokohama/news/18755/",
    holnote="Official: closed 29 December to 2 January for New Year, and 12–15 January 2027 for maintenance."),
 "edo-tokyo-open-air": dict(closed=[["2026-12-25", "2027-01-01"]], src_url="https://www.tatemonoen.jp/news/special-news/?id=335",
    holnote="Official: closed 25 December to 1 January; open from 2 January, with free entry on 2 and 3 January."),
 "fukagawa-edo-museum": dict(closed=[["2026-12-28", "2027-01-01"]], src_url="https://www.kcf.or.jp/fukagawa/",
    holnote="Official: closed 28 December to 1 January; on 2 and 3 January only the permanent exhibition room is open."),
 "ghibli-museum": dict(closed=[["2026-12-27", "2027-01-02"]], src_url="https://www.ghibli-museum.jp/news/015660/",
    holnote="Official: winter closure 27 December 2026 to 2 January 2027; open again from 3 January."),
 "kobe-maritime-museum": dict(closed=[["2026-12-28", "2027-01-04"]], src_url="https://kobe-maritime-museum.com/news/news-1202/",
    holnote="Official: closed 28 December to 4 January; open again from 5 January, 10:00."),
 "koshien-museum": dict(closed=[["2026-12-28", "2027-01-03"]], src_url="https://koshien-rekishikan.hanshin.co.jp/news/detail/2758.html",
    holnote="Official: closed 28 December to 3 January; open again from 4 January, 10:00 (no stadium tour that day)."),
 "sakai-city-museum": dict(closed=[["2026-12-28", "2027-01-04"]], src_url="https://www.city.sakai.lg.jp/kanko/hakubutsukan/index.html",
    holnote="Official calendar: closed 28 December to 4 January."),
 "sakai-rishonomori": dict(closed=[["2026-12-29", "2027-01-03"]], src_url="https://sakai-rishonomori.com/pages/103?detail=1&b_id=575&r_id=745",
    holnote="Official: closed 29 December to 3 January; open again from 4 January, 9:00."),
 "akashi-planetarium": dict(closed=[["2026-12-27", "2026-12-31"], ["2027-01-04", "2027-01-07"]], src_url="https://www.am12.jp/",
    holnote="Official: closed 27–31 December and 4–7 January; open 1–3 January with short hours, 11:00–15:00 (last entry 14:30)."),
 "hakodate-british-consulate": dict(closed=[["2026-12-31", "2027-01-03"]], src_url="https://www.fbcoh.net/",
    holnote="Official: closed 31 December to 3 January; normal hours again from 4 January."),
 "kyoto-national-museum": dict(closed=[["2026-12-28", "2027-01-01"], ["2027-01-04", "2027-01-04"]], src_url="https://www.kyohaku.go.jp/jp/announcements/post_261202.html",
    holnote="Official: closed 28 December to 1 January; open 2 and 3 January, closed Monday 4 January."),
 "tokugawa-art-museum": dict(closed=[["2026-12-14", "2027-01-04"]], src_url="https://www.tokugawa-art-museum.jp/visitor-information/",
    holnote="Official: closed 14 December 2026 to 4 January 2027; open again from 5 January."),
 # audit 31 Dec run 36: read on each place's own site (beer-museum: the city's tourism site, the operator's site was down) 31 Dec 2026
 "edo-tokyo-museum": dict(closed=[["2026-12-25", "2027-01-01"]], src_url="https://www.edo-tokyo-museum.or.jp/en/news/news-new-year-2026-2027",
    holnote="Official: closed from 25 December 2026 to 1 January 2027; open on 2 and 3 January with the permanent floors free."),
 "tokyo-national-museum": dict(closed=[["2026-12-26", "2026-12-31"]], src_url="https://www.tnm.jp/modules/r_free_page/index.php?id=113",
    holnote="Official: closed 26 to 31 December 2026; open on 1 January 2027 from 12:00 to 20:00."),
 "ueno-zoo": dict(closed=[["2026-12-29", "2027-01-01"]], src_url="https://www.tokyo-zoo.net/zoo/ueno/hours.html",
    holnote="Official: closed from 29 December to 1 January every year."),
 "nmwa": dict(closed=[["2026-12-28", "2027-01-01"]], src_url="https://www.nmwa.go.jp/jp/visit/",
    holnote="Official: closed 28 December to 1 January. The permanent collection is planned to be closed from 12 January to 19 March 2027 for building work."),
 "sword-museum": dict(closed=[["2026-12-21", "2027-01-08"]], src_url="https://www.touken.or.jp/museum/exhibition/schedule.html",
    holnote="Official schedule: the last exhibition ended on 20 December 2026 and the next runs from 9 January to 7 March 2027. The museum is closed between exhibitions."),
 "beer-museum": dict(closed=[["2027-01-01", "2027-01-01"]], src_url="https://www.sapporo.travel/find/foods/sapporo_beer_garden/",
    holnote="Sapporo's tourism site lists 31 December and 1 January as closed."),
}
for _k, _v in _NY31.items():
    _h = H.setdefault(_k, {}); _h["closed"] = list(_h.get("closed", [])) + _v["closed"]
    _h["hol"] = ["2026-12-28", "2027-01-05", _v["src_url"]]; _h["src_url"] = _v["src_url"]; _h["holnote"] = _v["holnote"]

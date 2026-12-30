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
}
for _k, _v in _NY31.items():
    _h = H.setdefault(_k, {}); _h["closed"] = list(_h.get("closed", [])) + _v["closed"]
    _h["hol"] = ["2026-12-28", "2027-01-05", _v["src_url"]]; _h["src_url"] = _v["src_url"]; _h["holnote"] = _v["holnote"]

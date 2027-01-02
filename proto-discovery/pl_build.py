# Discover place pages: the full write-up from our guides (Ling 18 Dec 08:45: "most of the attraction 文字太短 根本无法形容活动 …
# 以这个post作为标准 (asahiyama-zoo-in-winter-from-sapporo#h-pond)… 说明一下这个配套，拿两三个重点说").
# For every place this writes site/pl/<id>.json with:
#   about: the guide section that is really about the place (or, for long list sections, only the part about it)
#   how:   for things to do (not food/stations/stays), the section of the same guide on getting there / tour or not / the day plan
# The text is our own guide text, unchanged apart from removing extra photos, so every fact stays checked.
# The app loads the file when the place page opens (keeps data.json small). Run after build_data.py; make_beta.py runs it.
import json, os, re, html, sys
SRC = os.environ.get("JBS_GUIDES", "/home/claude/jbs-studio/site/guides")
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
OUT = os.path.join(SITE, "pl")
D = json.load(open(os.path.join(SITE, "data.json")))
os.makedirs(OUT, exist_ok=True)
_cache = {}

def sections(slug):
    if slug in _cache: return _cache[slug]
    f = os.path.join(SRC, slug + ".html")
    res = []
    if os.path.exists(f):
        b = open(f).read()
        for m in re.finditer(r'<section\b[^>]*aria-labelledby="(h-[\w-]+)"[^>]*>(.*?)</section>', b, re.S):
            a, body = m.group(1), m.group(2)
            if a in ("h-faq", "h-more", "h-sources"): continue
            h = re.search(r'<h2[^>]*>(.*?)</h2>', body, re.S)
            title = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<span class="tnum">.*?</span>', '', h.group(1)))).strip() if h else ""   # 22 Dec: drop booking-page trip numbers
            inner = body[h.end():] if h else body
            res.append({"a": a, "t": title, "html": inner})
    _cache[slug] = res
    return res

def words(s): return len(re.sub(r'<[^>]+>', ' ', s).split())
def names(p):
    ns = {p["n"]} | set(p.get("al") or [])
    ns |= {re.sub(r'\s*\(.*?\)', '', n).strip() for n in list(ns)}
    ns |= {re.sub(r'^(Otaru|Sapporo|Osaka|Tokyo|Kyoto|Hakodate|Asahikawa|Furano|Biei)\s+', '', n) for n in list(ns)}
    return [n for n in ns if len(n) >= 4]
def hits(s, ns):
    t = html.unescape(re.sub(r'<[^>]+>', ' ', s)).lower()
    return sum(t.count(n.lower()) for n in ns)

BLOCK = re.compile(r'(<(p|ul|ol|table|h3|figure|div|blockquote)\b[^>]*>.*?</\2>)', re.S)
def blocks(s): return [m.group(1) for m in BLOCK.finditer(s)]

# Ling 23 Dec 20:26 (no "come on this date" advice): sentences of the guide that tell the visitor which day to arrive are left out of the place page
DATE_ADVICE = ["<div class=\"tipbox\"><b>We suggest:</b> unless you specifically want the midnight drums, go to Sumiyoshi on the morning of 2 or 3 January, when it opens at 6:00. You still get the stalls and the New Year buzz, the trains run normally, and you avoid the midnight crush on a night with no late Nankai trains.</div>", "<div class=\"tipbox\"><b>We suggest:</b> arrive on <b>Tuesday 12 January</b> and stay five nights. The long weekend is over, the sumo is on, and you're there for Boroichi on Friday the 15th or Saturday the 16th.</div>", " The catch: if you arrive on the 15th, all three are gone.", " So we'd aim for the middle two weeks of February and keep the date flexible."]
def clean(s, keep_fig=0):
    for _d in DATE_ADVICE: s = s.replace(_d, "")
    out, figs = [], 0
    for bl in blocks(s):
        if bl.startswith("<figure"):
            if figs >= keep_fig: continue
            figs += 1
        if 'class="midbook' in bl or 'class="howbook' in bl: continue
        out.append(bl)
    s = "\n".join(out)
    s = re.sub(r'href="/(?!/)', 'href="https://japanbystation.com/', s)
    s = re.sub(r'href="(?!https?:|#|mailto:)([\w-]+)(\.html)?(#[\w-]+)?"', lambda m: f'href="https://japanbystation.com/{m.group(1)}{m.group(3) or ""}"', s)
    s = re.sub(r'<a (?![^>]*target=)', '<a target="_blank" ', s)
    s = re.sub(r'src="pexels:(\d+):(\d+)"', lambda m: f'src="https://images.pexels.com/photos/{m.group(1)}/pexels-photo-{m.group(1)}.jpeg?auto=compress&cs=tinysrgb&w={min(int(m.group(2)),900)}"', s)
    s = re.sub(r'src="(?!https?:)/?([^"]+)"', r'src="https://japanbystation.com/\1"', s)
    s = re.sub(r'\s(id|style|onclick|class)="[^"]*"', '', s)
    return s

def focus(sec, ns, maxw=380):
    """A long list section: keep the intro paragraph + the sub-heading and blocks about this place."""
    bl = blocks(sec["html"])
    if words(sec["html"]) <= maxw:
        # audit 24 Dec: a short section that lists several separate things under h3 sub-headings (e.g. "Five more dates")
        # keeps only its intro and the items that name this place, so a place page never shows other places' news
        h3s = [i for i, b in enumerate(bl) if b.startswith("<h3")]
        if len(h3s) >= 3 and not hits(sec["t"], ns):
            grp = [(h3s[k], h3s[k + 1] if k + 1 < len(h3s) else len(bl)) for k in range(len(h3s))]
            hit = [g for g in grp if hits("".join(bl[g[0]:g[1]]), ns)]
            if hit and len(hit) < len(grp) and not hits("".join(bl[:h3s[0]]), ns):
                return "\n".join(bl[:h3s[0]] + [x for g in hit for x in bl[g[0]:g[1]]])
        return sec["html"]
    idx = [i for i, b in enumerate(bl) if hits(b, ns)]
    if not idx: return None
    keep = set()
    first = idx[0]
    h3 = max([i for i in range(first + 1) if bl[i].startswith("<h3")] or [-1])
    if h3 >= 0:
        keep.add(h3)
        j = h3 + 1
        while j < len(bl) and not bl[j].startswith("<h3") and words("".join(bl[k] for k in keep)) < maxw:
            keep.add(j); j += 1
    else:
        if bl and bl[0].startswith("<p") and 0 not in idx and words(bl[0]) < 90: keep.add(0)
        for i in idx[:3]:
            keep.add(i)
            if i + 1 < len(bl) and not bl[i + 1].startswith(("<h3", "<figure")) and words("".join(bl[k] for k in keep)) < maxw * 0.8: keep.add(i + 1)
    return "\n".join(bl[i] for i in sorted(keep))

def food_focus(sec, ns):
    out = []
    for b in blocks(sec["html"]):
        if b.startswith(("<ul", "<ol")):
            lis = [m.group(0) for m in re.finditer(r'<li\b[^>]*>.*?</li>', b, re.S) if hits(m.group(0), ns)]
            if lis: out.append("<ul>" + "".join(lis) + "</ul>")
        elif b.startswith(("<p", "<h3", "<div", "<blockquote")) and hits(b, ns):
            out.append(b)
        elif b.startswith("<table") and hits(b, ns):
            rows = [m.group(0) for m in re.finditer(r'<tr\b[^>]*>.*?</tr>', b, re.S)]
            keep = rows[:1] + [r for r in rows[1:] if hits(r, ns)]
            out.append("<table>" + "".join(keep) + "</table>")
    return "\n".join(out) or None

HOWRX = re.compile(r'getting there|get there|how to get|on your own|by tour|tour or|day tour|tour,|or a tour|one night|day trip|half a day|which way|ways|plan the day|the day|by train|by bus|without a car|book', re.I)

GT = {k: v.get("t", "") for k, v in D.get("guides", {}).items()}
STOP = {"sapporo", "osaka", "tokyo", "hokkaido", "kyoto", "japan", "otaru", "hakodate", "asahikawa", "furano", "kobe", "nara", "fukuoka", "museum", "garden", "tower", "festival", "night", "lights", "station", "winter", "park", "temple", "shrine", "market"}
# Hand-picked sections where the automatic pick lands on a page about something else (18 Dec).
OVR = {"odaiba": ("tokyo-half-day-kamakura-yokohama-kawagoe-odaiba", "~h-esc", "-"), "ryuhyo-train": ("abashiri-drift-ice-cruise-aurora", "h-one", "-"), "fuji-q-highland": ("fuji-q-highland-tickets-which-pass-to-buy-and-how-to-get-there-from-tokyo", "h-ride", "h-there"), "kabukiza": ("kabukiza-single-act-tickets-how-to-watch-kabuki-in-tokyo", "h-single", "h-access"), "tokyo-water-bus": ("tokyo-water-bus-asakusa-to-odaiba-which-boat-how-to-book", "h-which", "h-book"), "nakajima-xc-ski": ("sapporo-half-day-winter-ski-jump-sleigh-skiing", "h-ski", "-"),
       "toyota-commemorative-museum": ("toyota-museum-in-nagoya-or-toyota-plant-tour-which-one-and-how-to-book", "h-tcmit", "-"), "toyota-automobile-museum": ("toyota-museum-in-nagoya-or-toyota-plant-tour-which-one-and-how-to-book", "h-tam", "-"),
       "takayama-day-trip": ("takayama-day-trip-from-nagoya-train-or-bus", "h-plan", "h-jinya"), "nabana-no-sato": ("nabana-no-sato-illumination-2026", "h-what", "h-get"), "osu": ("nagoya-castle-and-osu-half-day", "h-osu", "-"),
       "nagoya-takashimaya-food-hall": ("jr-nagoya-takashimaya-food-hall", "h-b1", "h-1f"), "nagoya-morning-service": ("nagoya-station-breakfast-morning-service", "h-how", "h-one"),   # 26 Dec 2nd run
       "okinawa-soba": ("okinawa-food-beyond-taco-rice", "h-soba", "-"), "nagoya-castle": ("nagoya-castle-and-osu-half-day", "h-castle", "h-osu"),   # 26 Dec run
       "ghibli-park": ("ghibli-park-tickets-which-ticket-to-buy-and-when-they-go-on-sale", "h-areas", "h-time"), "legoland-japan": ("legoland-japan-nagoya-tickets-prices-how-to-get-there", "h-what", "h-there"),
       "nagoya-aquarium": ("nagoya-port-aquarium-tickets-show-times-how-to-get-there", "h-order", "h-access"), "scmaglev-railway-park": ("scmaglev-and-railway-park-nagoya-tickets-simulators-how-to-get-there", "h-see", "h-access"),
       "tokyo-go-kart": ("tokyo-street-go-kart-which-driving-permit-you-need", "h-road", "h-permit"),   # 25 Dec 10:20 run
       "kamakura": ("kamakura-from-noon-temples-or-sunset", "h-abc", "h-get"),   # 24 Dec 22:20: keep its own guide (the new Freepass guide had taken over the auto-match)
       "nankinmachi": ("kobe-kitano-and-waterfront-in-one-day", "!h-a", "-"), "maya-kikuseidai": ("mount-rokko-night-view-back-to-osaka", "!h-c", "-"), "isuien": ("nara-todaiji-kasuga-isuien-walking-loop", "h-one", "h-go"), "yasaka-shrine": ("gion-kyoto-rules-where-to-walk", "h-one", "h-get"), "snow-festival": ("sapporo-snow-festival-2027", "h-odori", "h-plan"),
       "asahiyama-zoo": ("asahiyama-zoo-in-winter-from-sapporo", "h-walk", "h-day"),   # Phase 1 run 1: the zoo page was fed from the "things I wish I knew" guide, not its own guide (DM keyword ASAHIYAMA)
       "hakodate-asaichi": ("hakodate-morning-market-breakfast", "h-get", "h-eat"),   # Phase 1 run 3: was fed from the 3/5/7-day guide (DM keywords ASAICHI / HAKODATEMARKET)
       "osaka-castle": ("osaka-castle-inside-or-just-the-park", "h-num", "h-get"),   # Phase 1 run 6: was fed from the cherry-blossom guide (DM keyword OSAKAJO)
       "nijo-market": ("sapporo-where-locals-eat", "h-mk", "-"),
       "spa-world": ("osaka-night-owls", "!h-gate2", "-"),   # audit run 43 (2 Jan): the whole "walks after dark" section (Namba, Tenma, Kyobashi) was shown on the Spa World page; keep only the Spa World lines   # Phase 1 run 3: was fed from the where-to-stay guide's Chi-Ka-Ho paragraph
       "komyo-ji": ("komyo-ji-nagaokakyo-without-a-car", "h-see", "h-a"), "okochi-sanso": ("arashiyama-without-the-crowds", "h-north", "h-route"),
       "gekkeikan": ("fushimi-inari-and-sake-district-which-order", "h-a", "h-go"),
       # 19 Dec
       "chureito": ("mt-fuji-lake-kawaguchi-one-day-from-tokyo", "h-pagoda", "h-plan"),
       "okurayama": ("sapporo-half-day-winter-ski-jump-sleigh-skiing", "h-jump", "h-plan"),
       "historical-village": ("sapporo-half-day-winter-ski-jump-sleigh-skiing", "h-sleigh", "h-plan"),
       "arima-onsen": ("arima-onsen-day-bath-or-overnight", "h-a", "h-go"),
       "snow-monkeys": ("jigokudani-snow-monkeys-from-tokyo", "h-rules", "h-plan"),
       # 20 Dec ("~" = keep only the part of that section about the place)
       "tokyo-national-museum": ("tokyo-in-january-2027", "~h-do", "-"),
       "nara-deer": ("nara-deer-rules-crackers-bowing", "h-yose", "h-rules"),
       # 21 Dec
       "himeji-castle": ("himeji-castle-and-garden-back-in-osaka-by-six", "h-a", "h-go"),
       "rokko-night-view": ("mount-rokko-night-view-back-to-osaka", "h-b", "h-go"),
       "kobe-kitano": ("kobe-kitano-and-waterfront-in-one-day", "h-a", "h-num"),
       "todaiji-kasuga": ("nara-todaiji-kasuga-isuien-walking-loop", "h-route", "h-go"),
       "kawaguchi-bike": ("lake-kawaguchi-half-day-cycling", "h-a", "h-b"),
       "gala-yuzawa": ("gala-yuzawa-ski-day-trip-from-tokyo", "h-gate", "h-train"),
       "lake-ashi": ("gora-to-lake-ashi-bus-or-ropeway", "h-route", "h-abc"),
       "ginzan-onsen": ("tokyo-winter-unique-things-to-book", "h-ginzan", "-"),
       "ishikari-snowshoe": ("sapporo-winter-activities-to-book", "h-ss", "-"),
       # 22 Dec
       "kinosaki-onsen": ("kinosaki-onsen-from-osaka-winter-crab", "h-baths", "h-train"),
       "kusatsu-onsen": ("kusatsu-onsen-from-tokyo-bus-or-train", "h-baths", "h-train"),
       "karuizawa-prince-snow": ("tokyo-snow-day-trips-to-book", "h-karui", "h-diff"),
       "tombori-cruise": ("namba-station-exit-for-dotonbori", "~h-do", "h-route"),
       "koyasan": ("koyasan-day-trip-or-temple-stay", "h-b", "h-a"),
       "wakayama-castle": ("wakayama-castle-and-kuroshio-market-without-a-car", "h-a", "h-c"),
       "omihachiman-boat": ("omihachiman-canal-boat-half-day", "h-a", "h-c"),
       "atami": ("atami-lunch-stop-tokyo-to-kyoto", "h-opt", "-"),
       "rainbow-bridge-walk": ("tokyo-half-day-kamakura-yokohama-kawagoe-odaiba", "~h-esc", "-"),
       "edo-tokyo-museum": ("tokyo-in-january-2027", "~h-do", "-"),
       "boroichi": ("tokyo-in-january-2027", "~h-do", "-"),
       "garinko": ("hokkaido-winter-tours-to-book-beyond-sapporo", "h-ice", "-"),
       # 23 Dec
       "akashi-uonotana": ("akashi-uonotana-at-2pm", "h-go", "h-a"),
       "takarazuka": ("takarazuka-half-day-without-a-theatre-ticket", "h-a", "h-go"),
       "naramachi": ("naramachi-at-4pm-still-worth-it", "h-b", "h-go"),
       "asuka": ("asuka-four-hours-walk-bike-or-ebike", "h-b", "h-a"),
       "kameido-uso": ("tokyo-in-january-2027", "~h-do", "-"),
       "asakusa-kabuki": ("tokyo-in-january-2027", "~h-do", "-"),
       "mukojima-hyakkaen": ("tokyo-in-february-2027", "~h-plum", "-"),
       "asahikawa-winter-festival": ("hokkaido-winter-festivals-2027", "h-asa", "-"),
       # 23 Dec, second sprint run
       "osaka-castle-plum": ("osaka-in-february-2027", "~h-plum", "-"),
       "michigan-cruise": ("lake-biwa-which-station-for-the-water", "~h-a", "h-num"),
       "wakakusa-yamayaki": ("nara-in-winter-2026-2027", "h-yama", "h-stay"),
       "koishikawa-korakuen": ("tokyo-in-february-2027", "~h-plum", "-"),
       "yushima-tenjin": ("tokyo-in-february-2027", "~h-plum", "-"),
       "oji-kite-market": ("tokyo-in-february-2027", "~h-do", "-"),
       "midtown-ice-rink": ("tokyo-in-january-2027", "~h-do", "-"),
       "niseko-snowshoe": ("niseko-winter-tours-and-transfers-to-book", "h-snowshoe", "-"),
       "osaka-central-market": ("osaka-local-markets", "h-central", "-"), "kiroro": ("sapporo-winter-activities-to-book", "h-ki", "-"),
       # 23 Dec, third sprint run
       "kobe-luminarie": ("osaka-in-february-2027", "~h-trips", "-"),
       "kasuga-mantoro": ("nara-in-winter-2026-2027", "h-man", "h-stay"),
       "nara-rurie": ("nara-in-winter-2026-2027", "h-rurie", "h-stay"),
       "domyoji-plum": ("osaka-in-february-2027", "~h-plum", "-"),
       "hari-kuyo": ("tokyo-in-february-2027", "h-one", "-"),
       "yeti": ("tokyo-snow-day-trips-to-book", "h-yeti", "-"),
       "fujiten": ("tokyo-snow-day-trips-to-book", "h-fujiten", "-"),
       "iwappara": ("tokyo-snow-day-trips-to-book", "~h-gala", "-"),
       "hakodate-winter-fireworks": ("hokkaido-winter-festivals-2027", "~h-far", "-"),
       # 23 Dec, fifth sprint run
       "aqua-liner": ("osaka-amazing-pass-worth-it", "~h-plan", "-"), "hankyu-valentine": ("osaka-in-february-2027", "~h-dates", "-"),
       "onuma-snow-ice": ("hokkaido-winter-festivals-2027", "~h-far", "-"),
       # 23 Dec, sixth sprint run
       "hozenji-yokocho": ("namba-station-exit-for-dotonbori", "!h-do", "-"), "kahaku": ("tokyo-with-kids-winter-indoor-days", "!h-ueno", "-"), "kanda-myojin": ("tokyo-in-january-2027", "!h-eat", "-"),
       # 23 Dec, seventh sprint run
       "susukino-food-night": ("sapporo-winter-evenings-to-book", "h-su", "-"),
       # 25 Dec, 20:20 run (Okinawa 2)
       "american-village": ("american-village-chatan-from-naha-without-a-car-is-it-worth-it", "h-what", "h-bus"), "umikaji-terrace": ("umikaji-terrace-from-naha-airport", "h-onsen", "h-bus"),
       "kouri-manzamo": ("northern-okinawa-in-one-day-bus-tour-or-rental-car", "h-tour", "h-car"), "tamaudun": ("shuri-castle-2026-seiden-reopened", "~h-route", "-"),
       # 25 Dec, 16:20 run (Okinawa 1)
       "churaumi-aquarium": ("churaumi-aquarium-from-naha-without-a-car", "h-aq", "h-board"), "okinawa-world": ("okinawa-world-gyokusendo-cave-from-naha-tickets-bus", "h-see", "h-bus"),
       "kerama-islands": ("kerama-islands-day-trip-from-naha-tokashiki-or-zamami", "h-beach", "h-book"), "zamami-whale-watching": ("kerama-islands-day-trip-from-naha-tokashiki-or-zamami", "h-whale", "-"),
       "shuri-castle": ("shuri-castle-2026-seiden-reopened", "h-route", "h-go"), "makishi-market": ("makishi-public-market-mochiage-how-it-works", "h-how", "h-go"),
       "okinawa-peace-park": ("okinawa-peace-memorial-park-and-himeyuri-museum-from-naha-by-bus", "h-what", "h-bus"),
       # 25 Dec, 14:20 run (Fukuoka 2)
       "kyushu-national-museum": ("dazaifu-tenmangu-from-fukuoka-how-to-get-there-how-long", "h-museum", "h-get"), "takeo-onsen": ("hakata-to-nagasaki-relay-kamome", "h-one", "h-how"), "nagasaki-day-trip": ("hakata-to-nagasaki-relay-kamome", "h-num", "h-arrive"), "hakata-hankyu-mentaiko": ("hakata-hankyu-iwataya-food-halls", "h-mentai", "-"),
       # 25 Dec, 00:20 run
       "tokyo-disneysea": ("tokyo-disneyland-or-disneysea-which-park-which-ticket", "h-pick", "h-there"),
       "fukuoka-tower": ("fukuoka-tower-tickets-hours-best-time-how-to-get-there", "h-see", "h-access"), "teamlab-forest-fukuoka": ("teamlab-forest-fukuoka-tickets-what-to-expect-boss-ezo", "h-inside", "h-there"), "dazaifu-tenmangu": ("dazaifu-tenmangu-from-fukuoka-how-to-get-there-how-long", "h-shrine", "h-get"), "nanzoin": ("nanzoin-reclining-buddha-from-hakata-dress-rules-fee", "h-see", "h-there"), "fukuoka-yatai": ("fukuoka-yatai-how-they-work", "h-how", "h-route"), "yanagawa-boat": ("fukuoka-half-day-dazaifu-yanagawa-itoshima", "h-yan", "-"), "itoshima-oyster-huts": ("fukuoka-half-day-dazaifu-yanagawa-itoshima", "h-ito", "-"), "yufuin": ("yufuin-day-trip-from-fukuoka-train-bus-or-tour", "h-do", "h-train"), "beppu-hells": ("hakata-to-beppu-sonic-or-bus", "h-day", "h-train"),
       "katsura-villa": ("kyoto-imperial-palace-katsura-shugakuin-how-to-book", "h-book", "h-there"), "shugakuin-villa": ("kyoto-imperial-palace-katsura-shugakuin-how-to-book", "h-book", "h-there"), "sento-palace": ("kyoto-imperial-palace-katsura-shugakuin-how-to-book", "h-book", "h-there"),
       # 28 Dec audit: the new guide kyoto-winter-experiences-to-book took these two over (kimono rental / matcha grinding first, then "Fushimi Inari's torii paths" as their details): back to their own guide parts
       "kiyomizu-dera": ("kiyomizu-dera-from-kyoto-station", "h-train", "h-numbers"), "byodoin": ("kyoto-half-day-uji-fushimi-ohara-kurama", "h-uji", "-")}
# Places whose best match is only a passing mention (exit guides, date tables): show the summary alone.
SUM_ONLY = {"chikatsu-asuka-museum", "panasonic-museum", "sorakuen", "akame-48-falls", "narusawa-ice-cave", "pola-museum", "tokyo-camii", "mother-farm", "rausu-drift-ice-cruise", "otsuka-museum-of-art", "hoshi-no-buranko", "omi-jingu", "awaji-yumebutai", "oya-history-museum", "jogasaki-coast", "tokyo-sea-life-park", "oarai-isosaki-shrine", "chitose-salmon-aquarium", "mikimoto-pearl-island", "awaji-ningyoza", "kuroshio-market", "national-museum-of-art-osaka", "yokosuka-naval-cruise", "legoland-tokyo", "anpanman-yokohama", "cosmo-world", "otokoyama-sake", "asahi-beer-suita", "nishinomiya-shrine", "koka-ninja-house", "la-collina", "hara-model-railway", "tama-zoo", "ashigakubo-icicles", "oyama-afuri", "noboribetsu-bear-park", "kurashiki-bikan", "oriental-ceramics-museum", "shirahige-shrine", "hyogo-art-museum", "izu-shaboten-zoo", "sawara", "fukuroda-falls", "ushiku-daibutsu", "banei-tokachi", "kawayu-senninburo", "kumano-hongu-taisha", "taiko-no-yu", "okayama-korakuen", "hokokuji", "saiko-nenba", "hakone-glass-museum", "asakusa-engei-hall", "sl-fuyu-no-shitsugen", "naruto-whirlpools", "ise-jingu", "toba-aquarium", "suma-sea-world", "nippara-cave", "tomioka-silk-mill", "mishima-skywalk", "shuzenji-onsen", "ice-pavilion", "yamazaki-distillery", "izushi", "tatsuno", "yunomine-onsen", "kidzania-tokyo", "moominvalley-park", "kamogawa-sea-world", "mikasa", "rusutsu", "himeji-central-park", "nijigen-no-mori", "sasayama", "nachi-falls", "tokyo-joypolis", "yokohama-air-cabin", "yunessun", "tokyo-dome-attractions", "date-jidaimura", "kaiyodo-miraiza", "keitakuen", "nagai-botanical-garden", "sakai-city-museum", "yebisu-brewery", "sword-museum", "science-museum-tokyo", "aqua-park-shinagawa", "sapporo-science-center", "kimono-rental-osaka", "kamigata-ukiyoe", "sakai-rishonomori", "sakuya-konohana", "teien-art-museum", "bunkyo-civic-lounge", "sengakuji", "origami-kaikan", "furano-ski", "sushi-class-tokyo", "sushi-class-osaka", "matcha-class-tokyo", "tea-ceremony-kyoto", "rickshaw-asakusa", "rickshaw-arashiyama", "sapporo-kokusai", "awaji-hanasajiki", "kairakuen", "shiretoko-ice-walk", "arimatsu", "shirotori-garden", "mirai-tower", "nagoya-science-museum", "tokugawa-art-museum", "meiji-mura", "fukuoka-strawberry-picking", "tateyama-snow-wall", "mii-dera", "hiyoshi-taisha", "chogosonshi-ji", "adventure-world", "nezu-museum", "omiya-bonsai", "mount-tsukuba", "kinugawa-onsen", "lake-mashu", "iga-ninja-museum", "shirahama-sakinoyu", "shigaraki", "awashima-shrine", "nokogiriyama", "tobu-world-square", "mount-mitake", "kussharo-sunayu", "akashi-planetarium", "kobe-maritime-museum", "minpaku", "lake-biwa-museum", "railway-museum", "tsukiji-hongwanji", "yokohama-red-brick", "ikaho-onsen", "nixe", "doguyasuji", "osaka-fine-arts", "nakanoshima-park", "koshien-museum", "naritasan", "odawara-castle", "zojoji", "edo-wonderland", "glion-museum", "ishiyama-dera", "kimiidera", "osaka-farmhouse-museum", "shimokitazawa", "gotokuji", "golden-gai", "kagurazaka", "sankeien", "naniwa-no-yu", "kishi-station", "osaka-natural-history", "biwako-valley", "akan-ainu-kotan", "omoide-yokocho", "ginza", "nakano-broadway", "senkyaku-banrai", "solaniwa-onsen", "gangoji", "atoa-kobe", "kurokabe-square", "yunokawa-onsen", "akihabara", "harajuku-takeshita", "ueno-park", "inokashira-park", "amerikamura", "shinsaibashi-suji", "shinsekai", "nakazakicho", "hakodate-motomachi", "atsuta-shrine", "inuyama-castle", "nakagusuku-castle", "southeast-botanical-gardens", "ryukyu-mura", "kokusai-dori", "okinawa-prefectural-museum", "naminoue-shrine", "nakijin-castle", "sefa-utaki", "canal-city", "mojiko-retro", "ohori-park", "kushida-shrine", "hakata-machiya", "marine-world", "nokonoshima-island-park", "hokudai-museum", "murin-an", "matsuo-taisha", "taizoin", "kimono-forest", "kyocera-museum", "museum-of-kyoto", "ujigami-shrine", "kurama-onsen", "fufu-no-yu", "jojakkoji", "gioji", "shorenin", "daitokuji", "kyoto-station-skyway", "zeniarai-benten", "hakodate-tropical-garden", "hasedera-nara", "muroji", "omiwa-shrine", "imaicho", "kashihara-jingu", "yamanobe-no-michi", "hozanji", "jindaiji", "tanukikoji", "honen-in", "otagi-nenbutsuji", "kyoto-zoo", "toji", "imperial-east-gardens", "hakodate-british-consulate", "kenninji", "kodaiji", "chion-in", "eikando", "kamigamo-shrine", "nishijin-textile-center", "horyuji", "nezu-shrine", "asahidake-ropeway", "monkey-park-iwatayama", "kyoto-national-museum", "shimogamo-shrine", "daigoji", "kyoto-botanical-garden", "uzumasa-kyoto-village", "ninnaji", "tsurui-crane-sanctuary", "ikuta-shrine", "kobe-harborland", "kobe-anpanman", "kobe-suma-seaworld", "kobe-earthquake-museum", "small-worlds", "maruyama-zoo", "kofukuji", "yoshikien", "heijo-palace", "yakushiji", "toshodaiji", "shin-yakushiji", "kawasaki-daishi", "hokkaido-museum", "tofukuji", "kyoto-manga-museum", "nishi-hongwanji", "higashi-honganji", "santa-maria-cruise", "kyoto-imperial-palace", "sanjusangendo", "kyoto-railway-museum", "kyoto-aquarium", "sannenzaka-ninenzaka", "kyoto-tower", "sakishima-observatory", "tokyo-city-view", "hikone-castle", "maiko-promenade", "den-den-town", "nakanoshima-museum", "oshino-hakkai", "sanrio-puroland", "fujiko-museum", "hakkeijima", "upopoy", "hep-five-wheel", "nunobiki-herb", "kobe-oji-zoo", "nara-national-museum", "hanayashiki", "nihon-minkaen", "raumen-museum", "nmwa", "hitsujigaoka", "prison-museum", "drift-ice-museum", "clock-tower", "t38", "tv-tower", "nakajima-park", "abeno-harukas", "tennoji-zoo",
            "sagiriyu", "umekita-lights", "red-brick-office", "omo5-otaru", "hotel-nord-otaru", "dormy-inn-otaru", "oyunuma", "imperial-new-year", "gozabune", "kobe-luminarie", "tempozan-wheel", "kids-plaza-osaka", "osaka-history-museum", "harry-potter-studio", "hokusai-museum", "shibamata", "moerenuma", "kobe-animal-kingdom", "engyoji", "osaka-science-museum", "daisen-kofun", "toyosu-market", "hamarikyu", "spa-laqua", "sunshine-aquarium", "kobe-port-tower", "kobe-lunar-new-year", "legoland-osaka", "namba-yasaka", "kappabashi", "cupnoodles-yokohama", "ashikaga-lights", "edo-tokyo-open-air", "chikaho"}  # 23 Dec: its guide section is a what-is-open table
def build(p):
    if p["id"] in SUM_ONLY: return None
    if p["id"] in OVR:
        g, a1, a2 = OVR[p["id"]]; S = {s["a"]: s for s in sections(g)}
        fo = a1.startswith("~"); st = a1.startswith("!"); a1 = a1.lstrip("~!")   # 23 Dec: "!" = only the rows/paragraphs that name the place
        out = {"about": {"g": g, "a": a1, "t": S[a1]["t"], "html": clean(food_focus(S[a1], names(p)) if st else focus(S[a1], names(p)) if fo else S[a1]["html"], keep_fig=1)}}
        if a2 in S: out["how"] = {"g": g, "a": a2, "t": S[a2]["t"], "html": clean(S[a2]["html"])}
        return out
    ns = names(p)
    toks = [w for w in re.findall(r"[A-Za-z]{5,}", p["n"]) if w.lower() not in STOP]
    own = p["ty"] != "food" and hits(GT.get(p["g"], ""), ns) > 0
    cands = []
    seen = set()
    order = [(p["g"], "")] + [(m[0], m[1]) for m in p.get("mentions", [])]
    for gi, (g, a) in enumerate(order):
        for s in sections(g):
            k = (g, s["a"])
            if k in seen: continue
            seen.add(k)
            if s["a"] in ("h-book", "h-one") and s["a"] != a: continue
            n = hits(s["html"], ns); inh = hits(s["t"], ns)
            if own and g == p["g"]:
                n += hits(s["html"], toks) // 2; inh += 1 if hits(s["t"], toks) else 0
            if not n and not inh: continue
            sc = n + 4 * inh + ((8 if own else 3) if g == p["g"] else 0) + (2 if a and a == s["a"] else 0) - (2 if words(s["html"]) > 900 else 0)
            cands.append((sc, g, s))
    if not cands: return None
    cands.sort(key=lambda x: -x[0])
    body = None
    for sc, g, s in cands[:4]:
        if not hits(s["html"] + s["t"], ns) and not (own and g == p["g"]): continue
        body = food_focus(s, ns) if (p["ty"] == "food" or p.get("kind") == "foodgroup") else focus(s, ns)
        if body and words(body) >= (45 if p["ty"] == "food" else 25): break
        body = None
    if not body: return None
    out = {"about": {"g": g, "a": s["a"], "t": s["t"], "html": clean(body, keep_fig=1)}}
    if p["ty"] not in ("food",) and p.get("kind") not in ("station", "stay", "foodgroup"):
        how = None
        for s2 in sections(g):
            if s2["a"] == s["a"] or not HOWRX.search(s2["t"]): continue
            w = words(s2["html"])
            if w < 40: continue
            hb = s2["html"] if w <= 520 else focus(s2, ns, 420)
            if not hb: continue
            how = {"g": g, "a": s2["a"], "t": s2["t"], "html": clean(hb, keep_fig=0)}
            break
        if how: out["how"] = how
    return out

# Ling 18 Dec 08:58: two short paragraphs that DESCRIBE the activity first (what it is, what you do, the 2-3 key points),
# then What it's like / How to do it, with the Klook box in the middle. Written from the guide text: summaries/*.json.
SUM = {}
for _f in sorted(os.listdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "summaries"))):
    if _f.endswith(".json"): SUM.update(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "summaries", _f))))
# Ling 18 Dec 09:13: 1-2 more good photos per place, between the paragraphs. photos.json = {id: [{u, a, c}]}, picked by eye.
PH = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photos.json"))) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photos.json")) else {}
n = 0; empty = []; tot = 0
for p in D["places"]:
    if p.get("kind") == "station": continue
    r = build(p)
    if p["id"] in SUM:
        r = r or {}
        r["sum"] = SUM[p["id"]]
    if p["id"] in PH and r is not None:
        _fn = lambda u: re.sub(r"^\d+px-", "", (u or "").split("?")[0].rstrip("/").split("/")[-1]).lower()
        _seen = {_fn(p.get("img"))} | {_fn(u) for u in re.findall(r'src="([^"]+)"', (r.get("about") or {}).get("html", "") + (r.get("how") or {}).get("html", ""))}
        r["ph"] = [x for x in PH[p["id"]] if _fn(x["u"]) not in _seen][:2]
    fn = os.path.join(OUT, p["id"] + ".json")
    if not r:
        empty.append(p["id"])
        if os.path.exists(fn): os.remove(fn)
        continue
    json.dump(r, open(fn, "w"), ensure_ascii=False)
    n += 1; tot += words(r.get("about", {}).get("html", "")) + words(r.get("how", {}).get("html", ""))
_miss = [p["id"] for p in D["places"] if p["ty"] != "food" and p.get("kind") != "station" and p["id"] not in SUM]
if _miss: print("MISSING SUMMARY (write 2 paragraphs in summaries/*.json before deploying):", _miss)
print(f"pl_build: {n} places with a full write-up, avg {tot // max(n, 1)} words; {len(empty)} without")
if "-v" in sys.argv: print("without:", empty[:40])

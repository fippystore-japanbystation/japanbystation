# 26 Dec 2026 (00:20 UTC run): adds the Nagoya region to site/app.js as a HIDDEN region (Ling 25 Dec 11:34: live only at 12+ places),
# and three new Okinawa areas (Nakagusuku, Okinawa City, Onna -> central). TO GO LIVE: delete `hidden: true` in REGIONS.nagoya.
import shutil
F = "/home/claude/proto/site/app.js"
shutil.copy(F, "/tmp/app.js.pre-nagoya.bak")
s = open(F).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
COLS = '''const COLS_NG = [
  { id: "kids", t: "Travel with Kids", s: "Ghibli Park, LEGOLAND, an orca and real trains", f: TAGF("kids", "family"), img: "ghibli-park" },
  { id: "history", t: "Castles and History", s: "Nagoya Castle's restored palace", f: TAGF("castle", "history"), img: "nagoya-castle" },
  { id: "rainy", t: "Rainy-Day Nagoya", s: "Things to do under a roof", f: TAGF("rainy", "indoor"), img: "nagoya-castle" },
  { id: "daytrip", t: "Day Trips from Nagoya", kick: "A day out", s: "Ghibli Park and beyond", f: p => p.tags.includes("daytrip") || isDay(p), img: "ghibli-park" },
];
const REGIONS = {'''
rep("const REGIONS = {", COLS)
REG = '''  nagoya: { name: "Nagoya", city: "Nagoya Station", hub: "st-nagoya", heroG: "nagoya-first-trip-how-many-days-how-to-get-there", cityAreas: [], walkKm: 2, hidden: true,
    START: { "st-nagoya": "Nagoya Station", "st-sakae": "Sakae" },
    AREAS: { "": "All of Nagoya", city: "Central Nagoya", bay: "The port and Kinjo-futo", out: "Out of town" },
    AREA_OF: p => ({ "Nagoya Castle": "city", Sakae: "city", Meieki: "city", Osu: "city", "Nagoyako (Garden Pier)": "bay", "Kinjo-futo": "bay" })[p.area] || "out",
    COLS: COLS_NG, SUBS: [["kids", "With kids"], ["history", "History"], ["rainy", "Rainy day"], ["daytrip", "Day trips"]],
    STEPS: [["days", "How many days do I need?", "", ["nagoya-first-trip-how-many-days-how-to-get-there"]],
      ["stay", "Where should I stay: Meieki or Sakae?", "", ["nagoya-worth-a-night-meieki-or-sakae"]],
      ["move", "Nagoya Station: which exit?", "", ["nagoya-station-which-exit"]],
      ["plan", "Half a day or a day out", "", ["nagoya-castle-and-osu-half-day", "nagoya-to-ghibli-park-linimo-or-bus", "takayama-day-trip-from-nagoya-train-or-bus"], "daytrip"]],
    HUBS: {},
    hero: { t: "Discover Nagoya", s: "A castle palace, Ghibli Park, LEGOLAND, an orca and belugas, and the trains of the Shinkansen line.", cta: "Explore Nagoya", img: "https://images.pexels.com/photos/39117477/pexels-photo-39117477.jpeg?auto=compress&cs=tinysrgb&w=1600", imgM: "https://images.pexels.com/photos/39117477/pexels-photo-39117477.jpeg?auto=compress&cs=tinysrgb&w=900", credit: "Photo: Pexels (Nagoya Castle)", pos: "50% 50%" },
    stories: [{ c: "kids", kick: "Family", t: "Nagoya with kids", s: () => `${colPlaces(COL("kids")).length} family days out from Nagoya Station.`, p: "ghibli-park", g: "legoland-japan-nagoya-tickets-prices-how-to-get-there" }],
    feel: ["kids", "history", "rainy"], beyond: ["daytrip"], beyondT: "A day out of Nagoya", beyondS: "Ghibli Park and more.",
    intents: [["#/guides?d=nagoya", "First time in Nagoya"], ["#/c/kids", "Nagoya with kids"], ["#/c/rainy", "It's raining"]],
    stSub: "Pick your base and see what's around it.", planSub: "How many days · Where to stay · Nagoya Station · Day trips",
    worth: ["nagoya-castle", "ghibli-park", "legoland-japan", "nagoya-aquarium", "scmaglev-railway-park"], tryQ: ["Ghibli Park", "LEGOLAND", "Nagoya Castle", "trains", "rainy day in Nagoya"],
    first: ["nagoya-first-trip-how-many-days-how-to-get-there", "nagoya-worth-a-night-meieki-or-sakae", "nagoya-station-which-exit", "nagoya-castle-and-osu-half-day"] },
};
let ALLP = [],'''
rep("};\nlet ALLP = [],", REG)
rep('"Senaga Island": "south", Chatan: "central",', '"Senaga Island": "south", Chatan: "central", Nakagusuku: "central", "Okinawa City": "central", Onna: "central",')
rep('fetch("data.json?v=54")', 'fetch("data.json?v=55")')
open(F, "w").write(s)
H = "/home/claude/proto/site/index.html"; h = open(H).read()
assert h.count("app.js?v=65") == 1; h = h.replace("app.js?v=65", "app.js?v=66"); open(H, "w").write(h)
print("app.js patched (Nagoya hidden region + Okinawa central areas)")

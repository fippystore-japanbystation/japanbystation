# 25 Dec 2026: adds the Fukuoka region to site/app.js as a HIDDEN region (Ling 25 Dec 11:34: a region goes live only at 12+ places).
# Place pages #/place/<id> work; Fukuoka is left out of the region pickers/tabs, the plan picker, the destination tiles and bare-name search until hidden is removed.
import shutil
F = "/home/claude/proto/site/app.js"
shutil.copy(F, "/tmp/app.js.pre-fukuoka.bak")
s = open(F).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
COLS = '''const COLS_FK = [
  { id: "eat", t: "Food Experiences", s: "Yatai street stalls and seaside oyster huts", f: p => p.ty === "food" || p.tags.includes("food"), img: "fukuoka-yatai" },
  { id: "daytrip", t: "Day Trips from Fukuoka", kick: "A day out", s: "Dazaifu, Yanagawa, Yufuin and Beppu", f: p => p.tags.includes("daytrip") || isDay(p), img: "dazaifu-tenmangu" },
  { id: "onsen", t: "Hot Springs", s: "Yufuin and Beppu", f: TAGF("onsen"), img: "beppu-hells" },
  { id: "kids", t: "Travel with Kids", s: "teamLab and more", f: TAGF("kids", "family"), img: "teamlab-forest-fukuoka" },
  { id: "rainy", t: "Rainy-Day Fukuoka", s: "Things to do under a roof", f: TAGF("rainy", "indoor"), img: "teamlab-forest-fukuoka" },
  { id: "free", t: "Free Things to Do", s: "Shrines and town walks", f: TAGF("free"), img: "dazaifu-tenmangu" },
];
const REGIONS = {'''
rep("const REGIONS = {", COLS)
REG = '''  fukuoka: { name: "Fukuoka", city: "Hakata Station", hub: "st-hakata", heroG: "fukuoka-first-trip-how-many-days-how-to-get-there", cityAreas: [], walkKm: 2, hidden: true,
    START: { "st-hakata": "Hakata Station", "st-tenjin": "Tenjin" },
    AREAS: { "": "All of Fukuoka", city: "Hakata, Tenjin & Nakasu", bay: "Momochi & the bay", out: "Day trips" },
    AREA_OF: p => ({ Hakata: "city", Tenjin: "city", "Nakasu / Tenjin": "city", Momochi: "bay", Jigyohama: "bay" })[p.area] || "out",
    COLS: COLS_FK, SUBS: [["food", "Food"], ["daytrip", "Day trips"], ["onsen", "Onsen"], ["rainy", "Rainy day"], ["free", "Free"]],
    STEPS: [["days", "How many days do I need?", "", ["fukuoka-first-trip-how-many-days-how-to-get-there"]],
      ["stay", "Where should I stay?", "", ["fukuoka-where-to-stay-first-trip"]],
      ["air", "How do I get from the airport?", "", ["hakata-station-to-fukuoka-airport"]],
      ["move", "Hakata Station: exits, lifts and lockers", "", ["hakata-station-which-exit", "hakata-station-step-free-lifts", "hakata-station-coin-lockers"]],
      ["plan", "Half a day or a day out", "", ["fukuoka-half-day-dazaifu-yanagawa-itoshima", "yufuin-day-trip-from-fukuoka-train-bus-or-tour", "hakata-to-beppu-sonic-or-bus"], "daytrip"]],
    HUBS: {},
    hero: { t: "Discover Fukuoka", s: "Street-food stalls by the river, the shrine of the god of learning, canal boats and hot-spring towns a train ride away.", cta: "Explore Fukuoka", img: "https://images.pexels.com/photos/39396659/pexels-photo-39396659.jpeg?auto=compress&cs=tinysrgb&w=1600", imgM: "https://images.pexels.com/photos/39396659/pexels-photo-39396659.jpeg?auto=compress&cs=tinysrgb&w=900", credit: "Photo: Pexels (Fukuoka across Hakata Bay)", pos: "50% 50%" },
    stories: [{ c: "daytrip", kick: "A day out", t: "Beyond Fukuoka", s: () => `${colPlaces(COL("daytrip")).length} escapes: Dazaifu, Yanagawa, Yufuin and Beppu.`, p: "dazaifu-tenmangu", g: "fukuoka-half-day-dazaifu-yanagawa-itoshima" }],
    feel: ["eat", "kids", "rainy", "free", "onsen"], beyond: ["daytrip"], beyondT: "A day out of Fukuoka", beyondS: "Dazaifu, Yanagawa, Itoshima, Yufuin and Beppu.",
    intents: [["#/guides?d=fukuoka", "First time in Fukuoka"], ["#/c/daytrip", "A day out of Fukuoka"], ["#/c/eat", "Yatai and food"], ["#/c/rainy", "It's raining"]],
    stSub: "Pick your base and see what's around it.", planSub: "How many days · Where to stay · From the airport · Hakata Station · Day trips",
    worth: ["fukuoka-yatai", "dazaifu-tenmangu", "fukuoka-tower", "yanagawa-boat", "teamlab-forest-fukuoka", "beppu-hells"], tryQ: ["yatai", "day trips from Fukuoka", "Dazaifu", "rainy day in Fukuoka", "onsen"],
    first: ["fukuoka-first-trip-how-many-days-how-to-get-there", "fukuoka-where-to-stay-first-trip", "hakata-station-which-exit", "hakata-station-to-fukuoka-airport", "fukuoka-yatai-how-they-work"] },
};
let ALLP = [],'''
rep("};\nlet ALLP = [],", REG)
rep("Object.entries(REGIONS).map(", "Object.entries(REGIONS).filter(([, r]) => !r.hidden).map(", 5)
rep('if (REGIONS[qb]) { location.hash = "#/r/" + qb; return }', 'if (REGIONS[qb] && !REGIONS[qb].hidden) { location.hash = "#/r/" + qb; return }')
rep('  if (REGIONS[slug] && slug !== RGN) setRegion(slug);\n  if (REGIONS[slug] && slug !== "hokkaido") return regionHub(slug);', '  if (REGIONS[slug] && !REGIONS[slug].hidden && slug !== RGN) setRegion(slug);\n  if (REGIONS[slug] && !REGIONS[slug].hidden && slug !== "hokkaido") return regionHub(slug);')
rep('fetch("data.json?v=46")', 'fetch("data.json?v=47")')
open(F, "w").write(s)
H = "/home/claude/proto/site/index.html"; h = open(H).read()
assert h.count("app.js?v=56") == 1; h = h.replace("app.js?v=56", "app.js?v=57"); open(H, "w").write(h)
print("app.js patched (Fukuoka hidden region)")

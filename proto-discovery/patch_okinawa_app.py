# 25 Dec 2026 (16:20 run): adds the Okinawa region to site/app.js as a HIDDEN region (Ling 25 Dec 11:34: live only at 12+ places).
# Same pattern as patch_fukuoka_app.py; the hidden filters already exist. TO GO LIVE: delete `hidden: true` in REGIONS.okinawa.
import shutil
F = "/home/claude/proto/site/app.js"
shutil.copy(F, "/tmp/app.js.pre-okinawa.bak")
s = open(F).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
COLS = '''const COLS_OK = [
  { id: "sea", t: "Islands, Boats and Whales", s: "The Kerama Islands and winter whale watching", f: TAGF("island", "boat", "whales"), img: "kerama-islands" },
  { id: "daytrip", t: "Day Trips from Naha", kick: "A day out", s: "Churaumi Aquarium, the south and the islands", f: p => p.tags.includes("daytrip") || isDay(p), img: "churaumi-aquarium" },
  { id: "history", t: "Ryukyu History", s: "Shuri Castle and the Battle of Okinawa memorials", f: TAGF("castle", "history", "memorial"), img: "shuri-castle" },
  { id: "kids", t: "Travel with Kids", s: "Whale sharks and a cave", f: TAGF("kids", "family"), img: "churaumi-aquarium" },
  { id: "rainy", t: "Rainy-Day Okinawa", s: "Things to do under a roof", f: TAGF("rainy", "indoor"), img: "churaumi-aquarium" },
  { id: "eat", t: "Food Experiences", s: "Naha's market and Okinawan food", f: p => p.ty === "food" || p.tags.includes("food"), img: "makishi-market" },
];
const REGIONS = {'''
rep("const REGIONS = {", COLS)
REG = '''  okinawa: { name: "Okinawa", city: "Naha", hub: "st-kenchomae", heroG: "okinawa-first-trip-how-many-days-naha-or-a-resort-how-to-get-there", cityAreas: [], walkKm: 2, hidden: true,
    START: { "st-kenchomae": "Kokusai-dori (Kenchomae)", "st-naha-airport": "Naha Airport" },
    AREAS: { "": "All of Okinawa", naha: "Naha", south: "The south", north: "The north", islands: "Islands" },
    AREA_OF: p => ({ "Kokusai-dori (Naha)": "naha", "Shuri (Naha)": "naha", "Naha Airport": "naha", Nanjo: "south", Itoman: "south", Motobu: "north", "Kerama Islands": "islands", Zamami: "islands" })[p.area] || "out",
    COLS: COLS_OK, SUBS: [["sea", "Islands & whales"], ["daytrip", "Day trips"], ["history", "History"], ["rainy", "Rainy day"], ["eat", "Food"]],
    STEPS: [["days", "How many days do I need?", "", ["okinawa-first-trip-how-many-days-naha-or-a-resort-how-to-get-there"]],
      ["stay", "Where should I stay, and do I need a car?", "", ["naha-where-to-stay-do-you-need-a-car"]],
      ["air", "How do I get from the airport?", "", ["naha-airport-to-kokusai-dori-yui-rail"]],
      ["season", "Is Okinawa worth it in winter?", "", ["naha-okinawa-in-winter"]],
      ["plan", "A day out", "", ["churaumi-aquarium-from-naha-without-a-car", "kerama-islands-day-trip-from-naha-tokashiki-or-zamami", "northern-okinawa-in-one-day-bus-tour-or-rental-car"], "daytrip"]],
    HUBS: {},
    hero: { t: "Discover Okinawa", s: "Whale sharks, white-sand islands a boat ride from Naha, the red palace of the Ryukyu kings and humpback whales in winter.", cta: "Explore Okinawa", img: "https://images.pexels.com/photos/26612928/pexels-photo-26612928.jpeg?auto=compress&cs=tinysrgb&w=1600", imgM: "https://images.pexels.com/photos/26612928/pexels-photo-26612928.jpeg?auto=compress&cs=tinysrgb&w=900", credit: "Photo: Pexels (a beach in Naha)", pos: "50% 50%" },
    stories: [{ c: "sea", kick: "Winter", t: "Islands and whales", s: () => `${colPlaces(COL("sea")).length} ways out onto the sea from Naha.`, p: "kerama-islands", g: "kerama-islands-day-trip-from-naha-tokashiki-or-zamami" }],
    feel: ["sea", "history", "kids", "rainy", "eat"], beyond: ["daytrip"], beyondT: "A day out of Naha", beyondS: "Churaumi Aquarium, the south and the Kerama Islands.",
    intents: [["#/guides?d=okinawa", "First time in Okinawa"], ["#/c/daytrip", "A day out of Naha"], ["#/c/sea", "Islands and whales"], ["#/c/rainy", "It's raining"]],
    stSub: "Pick your base and see what's around it.", planSub: "How many days · Where to stay · From the airport · Winter · Day trips",
    worth: ["churaumi-aquarium", "shuri-castle", "kerama-islands", "zamami-whale-watching", "okinawa-world", "makishi-market"], tryQ: ["Churaumi", "whale watching", "Shuri Castle", "rainy day in Okinawa", "Kerama"],
    first: ["okinawa-first-trip-how-many-days-naha-or-a-resort-how-to-get-there", "naha-where-to-stay-do-you-need-a-car", "naha-airport-to-kokusai-dori-yui-rail", "naha-okinawa-in-winter"] },
};
let ALLP = [],'''
rep("};\nlet ALLP = [],", REG)
rep('fetch("data.json?v=50")', 'fetch("data.json?v=51")')
open(F, "w").write(s)
H = "/home/claude/proto/site/index.html"; h = open(H).read()
assert h.count("app.js?v=61") == 1; h = h.replace("app.js?v=61", "app.js?v=62"); open(H, "w").write(h)
print("app.js patched (Okinawa hidden region)")

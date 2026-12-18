# 18 Dec 2026: adds the Kyoto region to site/app.js (run once; keeps app.js.v18.bak).
import shutil
F = "/home/claude/proto/site/app.js"
shutil.copy(F, F + ".v18.bak")
s = open(F).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
rep('osaka|umeda|namba|shin-osaka|tennoji|tokyo|shinjuku|shibuya|ueno|asakusa|ikebukuro)\\b/)', 'osaka|umeda|namba|shin-osaka|tennoji|tokyo|shinjuku|shibuya|ueno|asakusa|ikebukuro|kyoto station|kyoto|kawaramachi|gion|karasuma)\\b/)')
rep('(free day|one day in|day in) (tokyo|osaka|sapporo)', '(free day|one day in|day in) (tokyo|osaka|sapporo|kyoto)')
rep('["Kyoto", /\\b(kyoto|arashiyama|gion|fushimi)\\b/]', '["Kyoto", /\\b(kyoto|arashiyama|gion|fushimi|uji|kiyomizu|kinkaku-?ji|ginkaku-?ji|nishiki|ohara|kurama|kibune|amanohashidate)\\b/]')
rep('const AREA_WORDS = { namba: "Namba",', 'const AREA_WORDS = { gion: "Gion", arashiyama: "Arashiyama", uji: "Uji", fushimi: "Fushimi", ohara: "Ohara", kurama: "Kurama", higashiyama: "Higashiyama", namba: "Namba",')
rep('const ORIGIN = { tokyo: "st-tokyo",', 'const ORIGIN = { kyoto: "st-kyoto", "kyoto station": "st-kyoto", kawaramachi: "st-kawaramachi", gion: "st-kawaramachi", karasuma: "st-karasuma", tokyo: "st-tokyo",')
rep('["Asakusa", /asakusa/, p => p.area === "Asakusa"]];', '["Asakusa", /asakusa/, p => p.area === "Asakusa"],\n  ["Gion", /\\bgion\\b|hanamikoji/, p => p.area === "Gion"], ["Arashiyama", /arashiyama|sagano/, p => p.area === "Arashiyama"], ["Higashiyama", /higashiyama/, p => p.area === "Higashiyama"], ["Uji", /\\buji\\b/, p => p.area === "Uji"]];')
rep('const others = ["Kyoto", "Fukuoka",', 'const others = ["Fukuoka",')
rep('<a href="#/dest/kyoto"><span>Kyoto<small>Guides by topic</small></span></a>', '')
rep('// ---------- REGIONS (v3, 17 Dec 2026): Hokkaido, Osaka, Tokyo ----------', '// ---------- REGIONS (v3, 17 Dec 2026): Hokkaido, Osaka, Tokyo; Kyoto added 18 Dec ----------')
rep('const REGIONS = {', open("/home/claude/proto/regions_kyoto_cols.txt").read().rstrip() + "\nconst REGIONS = {")
rep('};\nlet ALLP = [],', open("/home/claude/proto/regions_kyoto.txt").read().rstrip() + "\n};\nlet ALLP = [],")
rep('fetch("data.json?v=15")', 'fetch("data.json?v=16")')
open(F, "w").write(s)
print("app.js patched")

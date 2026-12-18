# Guide <-> Discover integration (Ling 17 Dec 19:04, doc B). PREVIEW ONLY: build.py calls run(OUT) when JBS_PREVIEW=1.
# Production builds (jbs.py deploy-site) never set the flag, so live guides, URLs and DM links stay exactly as they are.
import os, re, json, html
from urllib.parse import quote

DATA = "/home/claude/proto/site/data.json"
REG = {"Hokkaido": "hokkaido", "Osaka": "osaka", "Tokyo": "tokyo", "Kyoto": "kyoto"}
RNAME = {"hokkaido": "Hokkaido", "osaka": "Osaka", "tokyo": "Tokyo", "kyoto": "Kyoto"}
# "Explore more like this": tag on the guide's places -> (collection id, label), per region; only ids that exist in Discover
MORE = {
 "hokkaido": [("snowplay", "snow-no-ski", "More snow experiences"), ("winter", "snow-no-ski", "More snow experiences"), ("onsen", "relax", "Onsen and slow days"),
              ("nocar", "nocar", "Hokkaido without a car"), ("kids", "kids", "Family-friendly activities"), ("beyond", "beyond", "Worth the journey"),
              ("daytrip", "oneday", "Day trips from Sapporo"), ("unreal", "unreal", "Places that look unreal"), ("views", "views", "Best views")],
 "osaka": [("daytrip", "daytrip", "Day trips from Osaka"), ("kids", "kids", "Family-friendly activities"), ("rainy", "rainy", "Rainy-day ideas"),
           ("local", "local", "Osaka beyond Dotonbori"), ("free", "free", "Free things to do"), ("illumination", "lights", "Winter lights"),
           ("views", "views", "Best views"), ("sakura", "sakura", "Cherry blossoms"), ("market", "markets", "Markets")],
 "tokyo": [("daytrip", "daytrip", "Day trips from Tokyo"), ("kids", "kids", "Family-friendly activities"), ("rainy", "rainy", "Rainy-day ideas"),
           ("local", "local", "A different side of Tokyo"), ("temple", "temples", "Temples and shrines"), ("free", "free", "Free things to do"),
           ("illumination", "lights", "Winter lights"), ("views", "views", "Best views"), ("sakura", "sakura", "Cherry blossoms")],
 "kyoto": [("daytrip", "daytrip", "Day trips from Kyoto"), ("quiet", "quiet", "Kyoto without the crowds"), ("temple", "temples", "Temples and gardens"),
           ("rainy", "rainy", "Rainy-day ideas"), ("local", "local", "Local Kyoto"), ("free", "free", "Free things to do"), ("kids", "kids", "Family-friendly activities"),
           ("sakura", "sakura", "Cherry blossoms"), ("tea", "eat", "Food and tea experiences"), ("market", "local", "Local Kyoto")],
}
FALLBACK = {"hokkaido": ["snow-no-ski", "nocar", "kids", "unreal"], "osaka": ["daytrip", "kids", "local", "rainy"], "tokyo": ["daytrip", "local", "kids", "rainy"], "kyoto": ["daytrip", "quiet", "temples", "rainy"]}
LBL = {(r, c): l for r, v in MORE.items() for _, c, l in v}
BANNER_IMG = {"hokkaido": "/discover/img/hero-hokkaido-m.jpg", "osaka": "/discover/img/hero-osaka-m.jpg", "tokyo": "/discover/img/hero-tokyo-m.jpg", "kyoto": "/discover/img/hero-kyoto-m.jpg", None: "/discover/img/hero-tokyo-m.jpg"}

CSS = """<style>
.dtop{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:10px;margin-bottom:-4px;font:500 13px/1.3 Inter,system-ui,sans-serif}
.dtop .dpill{display:inline-flex;align-items:center;gap:5px;padding:6px 11px;border-radius:999px;background:#1d1b18;color:#fff!important;text-decoration:none!important;font-weight:700}
.dtop .dcr{color:#6b655c}.dtop .dcr a{color:#6b655c!important}.dtop .dcr i{font-style:normal;margin:0 5px;opacity:.6}
.dplaces h2,.dmore h2{margin-bottom:4px}.dplaces .dsub,.dmore .dsub{color:#6b655c;margin:0 0 12px;font-size:15px}
.dgrid{display:grid;grid-template-columns:1fr;gap:12px}@media(min-width:720px){.dgrid{grid-template-columns:1fr 1fr}}
.dcard{display:flex;gap:12px;border:1px solid #e8e0d4;border-radius:14px;padding:10px;background:#fff}
.dcard img,.dcard .dno{width:92px;height:92px;flex:0 0 92px;border-radius:10px;object-fit:cover;background:#efe7db}
.dcard .dt{min-width:0;flex:1}.dcard b{display:block;font-size:16px;line-height:1.25}.dcard small{display:block;color:#6b655c;font-size:12.5px;margin:2px 0 4px}
.dcard p{margin:0 0 8px;font-size:14px;line-height:1.4;color:#3b3833}
.dact{display:flex;gap:6px;flex-wrap:wrap}.dact a,.dact button{font:600 13px/1 Inter,system-ui,sans-serif;padding:7px 10px;border-radius:999px;border:1px solid #ddd3c5;background:#fff;color:#1d1b18!important;text-decoration:none!important;cursor:pointer}
.dact .dsv.on{background:#c8102e;border-color:#c8102e;color:#fff!important}
.dsaveall{margin-top:12px;font:700 14px/1 Inter,system-ui,sans-serif;padding:11px 16px;border-radius:999px;border:0;background:#1d1b18;color:#fff;cursor:pointer}
.dsaveall.on{background:#c8102e}
.dchips{display:flex;flex-wrap:wrap;gap:8px}.dchips a{padding:9px 13px;border-radius:999px;background:#FFF4EA;border:1px solid #F3C9A5;color:#1d1b18!important;text-decoration:none!important;font-weight:600;font-size:14px}
.dban{position:relative;display:block;border-radius:18px;overflow:hidden;min-height:210px;color:#fff!important;text-decoration:none!important;margin-top:8px}
.dban img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.dban:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.05),rgba(0,0,0,.65))}
.dban span{position:absolute;left:18px;right:18px;bottom:16px;z-index:1}.dban b{display:block;font-size:22px;line-height:1.2;margin-bottom:4px}.dban em{display:inline-block;margin-top:10px;font-style:normal;font-weight:700;background:#fff;color:#1d1b18;padding:8px 14px;border-radius:999px;font-size:14px}
.dban small{position:absolute;right:10px;top:8px;z-index:1;font-size:10px;opacity:.85}
.dtoast{position:fixed;left:50%;bottom:22px;transform:translateX(-50%);background:#1d1b18;color:#fff;padding:10px 16px;border-radius:999px;font:600 14px Inter,system-ui,sans-serif;z-index:80;display:none}
</style>"""

JS = """<script>(function(){function S(){try{return JSON.parse(localStorage.getItem("jbs_saved"))||{places:[],guides:[]}}catch(e){return{places:[],guides:[]}}}
function W(v){try{localStorage.setItem("jbs_saved",JSON.stringify(v));return true}catch(e){return false}}
function T(m){var t=document.getElementById("dtoast");if(!t){t=document.createElement("div");t.id="dtoast";t.className="dtoast";document.body.appendChild(t)}t.textContent=m;t.style.display="block";clearTimeout(t._h);t._h=setTimeout(function(){t.style.display="none"},2200)}
function G(n,p){try{gtag("event",n,p)}catch(e){}}var sl=location.pathname.replace(/^\\//,"").replace(/\\.html$/,"");
function paint(){var s=S().places;[].forEach.call(document.querySelectorAll(".dsv"),function(b){var on=s.indexOf(b.dataset.id)>-1;b.classList.toggle("on",on);b.textContent=on?"\\u2665 Saved":"\\u2661 Save"});var a=document.querySelector(".dsaveall");if(a){var ids=a.dataset.ids.split(","),all=ids.every(function(i){return s.indexOf(i)>-1});a.classList.toggle("on",all);a.textContent=all?"\\u2665 All saved":"\\u2661 Save all "+ids.length+" places"}}
document.addEventListener("click",function(e){var b=e.target.closest(".dsv,.dsaveall");if(b){e.preventDefault();var v=S(),ids=b.classList.contains("dsaveall")?b.dataset.ids.split(","):[b.dataset.id];var add=ids.some(function(i){return v.places.indexOf(i)<0});
ids.forEach(function(i){var k=v.places.indexOf(i);if(add&&k<0)v.places.push(i);if(!add&&k>-1&&ids.length==1)v.places.splice(k,1)});if(!W(v)){T("Saving isn't available in this browser");return}paint();
T(add?(ids.length>1?"Saved "+ids.length+" places · find them in Discover → Saved":"Saved · find it in Discover → Saved"):"Removed from Saved");G(ids.length>1?"guide_save_all":"guide_save_place",{guide:sl,place:ids.length>1?"all":ids[0],add:add?1:0});return}
var a=e.target.closest("a[data-dg]");if(a){G(a.dataset.dg,{guide:sl,block:a.dataset.b||"",target:a.getAttribute("href").slice(0,90),transport_type:"beacon"})}},true);
try{if(/utm_source=ig|utm_medium=dm|[?&]src=dm/.test(location.search))G("ig_dm_landing",{guide:sl})}catch(e){}paint()})();</script>"""


def _a(href, txt, ev="guide_to_discover", block="", cls=""):
    return f'<a href="{href}" data-dg="{ev}" data-b="{block}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{txt}</a>'


def run(OUT):
    dp = os.path.join(OUT, "discover", "data.json")
    D = json.load(open(dp if os.path.exists(dp) else DATA))
    P = [p for p in D["places"] if not p.get("rest") and p.get("kind") not in ("station",)]
    byg = {}
    for p in P:
        ms = p.get("mentions") or []
        if isinstance(ms, str):
            try: ms = eval(ms)
            except Exception: ms = []
        gs = [p.get("g")] + [m[0] for m in ms if len(m) > 2 and m[1] not in ("h-more",) and not str(m[2]).startswith(("Keep planning", "More around", "More for"))]
        for g in dict.fromkeys(x for x in gs if x):
            byg.setdefault(g, []).append(p)
    n = [0, 0]
    for f in sorted(os.listdir(OUT)):
        if not f.endswith(".html"): continue
        pth = os.path.join(OUT, f); t = open(pth, encoding="utf-8").read()
        if '<header class="hero' not in t or 'class="kicker"' not in t or "dtop" in t or "</main>" not in t or 'hero-lite' in t: continue
        sl = f[:-5]
        city = (D["guides"].get(sl) or {}).get("city") or ""
        if not city:
            km = re.search(r'<span class="kicker">([^<·]+)', t); city = km.group(1).strip() if km else ""
        r = REG.get(city)
        own = sorted(byg.get(sl, []), key=lambda p: (p.get("g") != sl, not p.get("img"), -(p.get("nment") or 0)))[:8]
        own = [p for p in own if not r or p["region"] == r]
        dsc = f"/discover/?r={r}" if r else "/discover/"
        # 1) top: real link back to Discover + region crumb (replaces the old Home / City / Topic crumbs in preview)
        area = own[0]["area"] if own else ""
        crumb = f'<span class="dcr">{_a("/discover/", "Discover Japan", block="crumb")}'
        if r: crumb += f'<i>→</i>{_a(dsc + "#/", html.escape(RNAME[r]), block="crumb")}'
        if r and area and area != RNAME[r]: crumb += f'<i>→</i>{_a(dsc + "#/search?q=" + quote(area), html.escape(area), block="crumb")}'
        crumb += "</span>"
        if not r: crumb = ""
        top = f'<nav class="dtop wrap" aria-label="Discover">{_a("/discover/" + (f"?r={r}" if r else ""), "← Discover Japan", block="top", cls="dpill")}{crumb}</nav>'
        # keep the original Home / City / Topic crumbs (internal links to city hubs matter for SEO); Discover row goes above them
        if '<nav class="crumbs wrap"' in t: t = t.replace('<nav class="crumbs wrap"', top + '<nav class="crumbs wrap"', 1)
        else: t = t.replace('<header class="hero', top + '<header class="hero', 1)
        # 2) places in this guide
        blk = ""
        if own:
            cards = ""
            for p in own:
                img = f'<img src="{html.escape(p["img"])}" alt="{html.escape(p["n"] + ", " + p["area"] + ", " + RNAME.get(p["region"], "Japan"))}" width="92" height="92" loading="lazy" onerror="this.style.visibility=\'hidden\'">' if p.get("img") else '<div class="dno"></div>'
                ttl = html.escape(p.get("xt") or p["n"]); sub = (html.escape(p["n"]) + " · " if p.get("xt") else "") + html.escape(p["area"]) + (" · " + html.escape(p.get("v") or "") if p.get("v") else "")
                acts = _a(f'{dsc}#/place/{p["id"]}', "View details", block="places") + f'<button class="dsv" data-id="{p["id"]}">♡ Save</button>'
                if p.get("ll"): acts += _a(f'{dsc}#/map?p={p["id"]}', "View on map", ev="guide_map_open", block="places")
                cards += f'<div class="dcard">{img}<div class="dt"><b>{ttl}</b><small>{sub}</small><p>{html.escape(p.get("why") or "")}</p><div class="dact">{acts}</div></div></div>'
            sa = f'<button class="dsaveall" data-ids="{",".join(p["id"] for p in own)}">♡ Save all {len(own)} places</button>' if len(own) > 1 else ""
            blk = f'<section class="wrap sec dplaces" id="d-places"><h2>Explore the places in this guide</h2><p class="dsub">Save them to your list, see them on the map, or open more details in Discover.</p><div class="dgrid">{cards}</div>{sa}</section>'
        if '<section class="more"' in t: t = t.replace('<section class="more"', blk + '<section class="more"', 1)
        elif '<div class="wrap sec keep-reading"' in t: t = t.replace('<div class="wrap sec keep-reading"', blk + '<div class="wrap sec keep-reading"', 1)
        else: t = t.replace("</main>", blk + "</main>", 1)
        # 3) bottom: You might also enjoy (existing related guides), More to discover, Explore more like this, banner
        t = re.sub(r'(<div class="wrap sec keep-reading"><h2>)Keep reading: more [^<]*(</h2>)', r'\1You might also enjoy\2', t, count=1)
        bot = ""
        if r:
            ids = {p["id"] for p in own}; tags = {x for p in own for x in p["tags"]}
            more = [p for p in P if p["region"] == r and p["id"] not in ids and p.get("xt") and p.get("img") and p.get("kind") != "foodgroup"]
            more.sort(key=lambda p: (-len(tags & set(p["tags"])), -(p.get("nment") or 0)))
            more = more[:4]
            if more:
                bot += f'<section class="wrap sec dmore"><h2>More to discover in {RNAME[r]}</h2><p class="dsub">Picked from places our guides have checked.</p><div class="dgrid">'
                for p in more:
                    bot += f'<div class="dcard"><img src="{html.escape(p["img"])}" alt="{html.escape(p["n"] + ", " + p["area"] + ", " + RNAME.get(p["region"], "Japan"))}" width="92" height="92" loading="lazy" onerror="this.style.visibility=\'hidden\'"><div class="dt"><b>{html.escape(p["xt"])}</b><small>{html.escape(p["n"])} · {html.escape(p["area"])}</small><p>{html.escape(p.get("why") or "")}</p><div class="dact">{_a(dsc + "#/place/" + p["id"], "View details", block="more")}<button class="dsv" data-id="{p["id"]}">♡ Save</button></div></div></div>'
                bot += "</div></section>"
            cols = []
            for tg, c, l in MORE[r]:
                if tg in tags and c not in cols: cols.append(c)
            for c in FALLBACK[r]:
                if len(cols) >= 4: break
                if c not in cols: cols.append(c)
            bot += f'<section class="wrap sec dmore"><h2>Explore more like this</h2><div class="dchips">' + "".join(_a(f"{dsc}#/c/{c}", html.escape(LBL[(r, c)]), block="like") for c in cols[:4]) + "</div></section>"
        bot += (f'<section class="wrap sec dmore"><a class="dban" href="{dsc}" data-dg="guide_to_discover" data-b="banner"><img src="{BANNER_IMG.get(r)}" alt="Discover Japan" width="1000" height="600" loading="lazy">'
                f'<span><b>There\'s more to discover in Japan.</b>Find new places, unforgettable experiences and ideas for your next trip.<br><em>Start Exploring →</em></span><small>Photo: Pexels</small></a></section>')
        t = t.replace("</main>", bot + "</main>", 1)
        t = t.replace("</head>", CSS + "</head>", 1).replace("</body>", JS + "</body>", 1)
        open(pth, "w", encoding="utf-8").write(t); n[0] += 1; n[1] += bool(own)
    print(f"discover integration: {n[0]} guides, {n[1]} with a places block")
    return n

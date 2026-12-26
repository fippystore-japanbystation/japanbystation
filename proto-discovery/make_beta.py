# Copy the discovery prototype into the main site as the public Hokkaido Beta at /discover/ (Ling 17 Dec 07:29: "可以开启beta for hokkaido").
# Kept noindex (hash pages aren't indexable; no thin pages in Google). GA4 + Pinterest tags are added by build.py like every page.
import os, re, shutil
import sys
SRC = "/home/claude/proto/site"; DST = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/jbs-studio/site/discover"; PREVIEW = len(sys.argv) > 1
os.makedirs(DST, exist_ok=True)
for f in ("app.js", "app.css", "data.json", "report.json", "content_report.json"): shutil.copy(os.path.join(SRC, f), os.path.join(DST, f))
shutil.copytree(os.path.join(SRC, "img"), os.path.join(DST, "img"), dirs_exist_ok=True)
# Ling 20 Dec 21:38: booking box straight on the place page when the place's own guide has none (place_books.json)
import json as _j
_pb=_j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"place_books.json")))["map"]
_dp=os.path.join(DST,"data.json"); _D=_j.load(open(_dp)); _P=_D["places"]; _P=_P if isinstance(_P,list) else list(_P.values())
for _p in _P:
    if _p.get("id") in _pb and _pb[_p["id"]] in _D.get("books",{}): _p["bk"]=_pb[_p["id"]]
    elif _pb.get(_p.get("id"))=="-": _p["bk"]="-"   # 21 Dec: the guide's booking line is for another product
# Phase 1 sprint (24 Dec): the place's OWN tracked Klook product (place_books.json "own") wins over the guide's line
_own=_j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"place_books.json"))).get("own",{})
for _p in _P:
    if _p.get("id") in _own: _D.setdefault("books",{})["pb-"+_p["id"]]=_own[_p["id"]]; _p["bk"]="pb-"+_p["id"]
_pi=_j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"place_imgs.json")))["map"]   # Ling 20 Dec 22:24: photos for places that had none
for _p in _P:
    if not _p.get("img") and _p.get("id") in _pi: _p["img"],_p["credit"]=_pi[_p["id"]]
# audit 25 Dec 14:00 (S144): gg=1 when the place's guide never names it (a general guide) -> the button says "More for your trip:" instead of "Read the full guide:"
def _gtxt(_s,_c={}):
    if _s not in _c:
        _f="/root/jbs/main/%s.html"%_s
        _c[_s]=re.sub(r"<[^>]+>"," ",open(_f).read()).lower() if os.path.exists(_f) else None
    return _c[_s]
for _p in _P:
    if _p.get("ty") in ("food","station") or not _p.get("g"): continue
    _t=_gtxt(_p["g"])
    if _t is None: continue
    _w=set([re.sub(r"\s*\(.*","",_p["n"])]+list(_p.get("al",[])))
    if not any(len(_x)>3 and _x.lower() in _t for _x in _w): _p["gg"]=1
_j.dump(_D,open(_dp,"w"),ensure_ascii=False,separators=(",",":"))
import subprocess; subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "pl_build.py")], check=True)   # 18 Dec: full write-ups
for _f in __import__("glob").glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),"pl_custom","*.json")): shutil.copy(_f,os.path.join(SRC,"pl",os.path.basename(_f)))   # 25 Dec: hand-written pages (hotels Ling picks) replace the fed-in guide text
# Phase 1 sprint (24 Dec, audit S20): plain klook.com/activity/<id> links inside the fed-in guide text -> our tracked /go/klook/<slug> when affiliate/links.csv has that product
import csv as _csv, glob as _glob
_act={}
for _r in _csv.DictReader(open("/home/claude/jbs-studio/affiliate/links.csv")):
    _m=re.search(r"klook\.com/(?:[a-zA-Z-]+/)?activity/(\d+)",_r.get("destination_url") or "")
    if _m and _r.get("status")=="active" and _r["slug"].startswith("klook/"): _act.setdefault(_m.group(1),_r["slug"])
for _f in _glob.glob(os.path.join(SRC,"pl","*.json")):
    _t=open(_f).read(); _n=re.sub(r"https://www\.klook\.com/(?:[a-zA-Z-]+/)?activity/(\d+)[^\"\\ ]*", lambda m: ("https://japanbystation.com/go/"+_act[m.group(1)]) if m.group(1) in _act else m.group(0), _t)
    if _n!=_t: open(_f,"w").write(_n)
# Phase 1 sprint run 4 (24 Dec): the guides' UNTRACKED hotel-search call-to-action links (booking.com search, Klook hotel search/destination) are left out of the
# fed-in text on Discover place pages: links there must be tracked, nothing else sends people out of Discover (Ling 23 Dec 20:06), and slot 2 carries the booking box.
# The sentences of the guide stay. To bring them back (e.g. once tracked hotel links exist), delete this block.
def _nocta(h):
    h=re.sub(r'<p>\s*Prices can differ between sites, so also check <a [^>]*href="https://www\.klook\.com/(?:search|destination)[^"]*"[^>]*>.*?</a>\.?\s*</p>','',h,flags=re.S)
    h=re.sub(r';?\s*<a [^>]*href="https://www\.booking\.com/searchresults[^"]*"[^>]*>[^<]*[→↗]\s*</a>','',h)
    # run 6: a whole call-to-action sentence built on an untracked booking.com search link ("You can <a>find an onsen night…</a> and compare it with your Kyoto dates.") goes the same way
    h=re.sub(r'\s*You can <a [^>]*href="https://www\.booking\.com/searchresults[^"]*"[^>]*>[^<]*</a>[^.<]*\.','',h)
    h=re.sub(r'<p>\s*</p>','',h); h=re.sub(r'(\w)\s*</li>',r'\1.</li>',h) if False else h
    return h
def _walk(o):
    if isinstance(o,dict): return {k:_walk(v) for k,v in o.items()}
    if isinstance(o,list): return [_walk(v) for v in o]
    if isinstance(o,str) and ("booking.com/searchresults" in o or "klook.com/search" in o or "klook.com/destination" in o): return _nocta(o)
    return o
for _f in _glob.glob(os.path.join(SRC,"pl","*.json")):
    _t=open(_f).read()
    if "booking.com/searchresults" in _t or "klook.com/search" in _t or "klook.com/destination" in _t:
        _d=_j.loads(_t); _n=_walk(_d)
        if _n!=_d: _j.dump(_n,open(_f,"w"),ensure_ascii=False,separators=(",",":"))
shutil.copytree(os.path.join(SRC, "pl"), os.path.join(DST, "pl"), dirs_exist_ok=True)
h = open(os.path.join(SRC, "index.html")).read()
h = h.replace('<meta name="robots" content="noindex, nofollow">', '<meta name="robots" content="noindex, follow">\n<meta name="description" content="Explore Hokkaido, Osaka, Tokyo and Kyoto. Search places, food and day plans from our checked guides, with opening info for your dates.">')
h = re.sub(r"<title>.*?</title>", "<title>Discover Japan · Japan by Station</title>", h)
# Ling 20 Dec 21:26: no "Beta" pill any more. 21:32: the Shopping Guide must stay reachable from inside Discover.
h = h.replace('<span class="bt">Japan <em>by Station</em></span></a>', '<span class="bt">Japan <em>by Station</em></span></a><a class="allg" href="https://japanbystation.com/">All guides</a><a class="shopg" href="/shopping-guide/" onclick="try{gtag(\'event\',\'shop_entry\',{from:\'discover\',pos:\'top\'})}catch(e){}">🛍️ Shopping Guide <small>Free</small></a>')
h = h if PREVIEW else h.replace("</head>", '<script>(function(){try{if(localStorage.getItem("jbs_team"))return}catch(e){}(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","zj80uizxew")})();</script></head>', 1)   # 17 Dec: Clarity on Discover too
h = h.replace('<button class="demo" id="demoBtn">Journeys</button>', '<button class="demo" id="demoBtn" hidden>Journeys</button>')
if not PREVIEW:   # 26 Dec (Ling: the city worlds replace the Discover home): the app lives in /discover/all/; /discover/index.html belongs to brain/discover-worlds/make.py, never write it here
    h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<script>/* 26 Dec: the app is served from /discover/all/ but keeps its old address */if(location.pathname.indexOf(\'/discover/all\')===0)history.replaceState(null,\'\',\'/discover/\'+location.search+(location.hash||\'#/\'))</script>', 1).replace('class="brand" href="#/"', 'class="brand" href="/discover/"').replace('href="app.css', 'href="/discover/app.css').replace('src="app.js', 'src="/discover/app.js')
    h = h.replace("(location.hash||'#/'))</script>", "(location.hash||'#/'))</script>"+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"to_new.html"),encoding="utf-8").read(), 1)   # places open in the new standard
    os.makedirs(os.path.join(DST, "all"), exist_ok=True)
open(os.path.join(DST, "index.html" if PREVIEW else "all/index.html"), "w").write(h)
css = open(os.path.join(DST, "app.css")).read()
css += "\n/* public beta */\n.demo{display:none!important}.betapill{font:700 11px/1 Inter,system-ui,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:#9A4A00;background:#FFE9D6;border-radius:999px;padding:5px 8px;margin-left:8px;white-space:nowrap}.allg{font-size:13px;color:#6b6257;margin-left:10px;text-decoration:underline;white-space:nowrap}@media(max-width:600px){.allg{display:none}.betapill{font-size:10px;padding:4px 6px}}\n.shopg{margin-left:10px;white-space:nowrap;text-decoration:none;font:700 13px/1 Inter,system-ui,sans-serif;color:#7a1d14;background:linear-gradient(90deg,#FFE7B8,#FFD2C8);border-radius:999px;padding:7px 11px}.shopg small{font-size:10px;background:#fff;border-radius:999px;padding:2px 6px;margin-left:4px;color:#b3261e}@media(max-width:600px){.shopg{font-size:12px;padding:6px 9px;margin-left:6px}.shopg small{display:none}}\n.alsolike{margin:22px 0;padding:16px;border-radius:16px;background:#FFF7EC;border:1px solid #f0dcc4}.alsolike .th{font-weight:800;font-size:17px}.alsolike p{margin:4px 0 10px;color:#6b6257;font-size:14px}\n"
open(os.path.join(DST, "app.css"), "w").write(css)
print("beta files ->", DST, sorted(os.listdir(DST)))

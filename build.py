import json as _json_aff, re, os, html
HERE=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.join(HERE,"site"); OUT=os.environ.get("JBS_OUT") or os.path.join(HERE,"live")
P={"hero":28608380,"dotonbori":34729040,"shinsaibashi":32459950,"kuromon":2450697,"yasaka":27516858,"umeda_head":30037377,
   "umeda_sky":39459443,"station_city":20020111,"tennoji_head":34924739,"harukas":30944530,"zoo":32733152,"shinsekai":30999644,
   "glico":35183439,"crab":7631463,"takoyaki":12759815,"kix":32108257,"izumisano":39466513,"tokyo":5905666,"kyoto":40884563,"hokkaido":36595972,"nara":31047839}
def purl(k,w=1200):
    i=P[k]
    if str(i).startswith("http"): return str(i)  # 6 Dec SEO: Wikimedia hero URLs (og:image, JSON-LD) stay as they are
    return f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w={w}"
def fiximg(s):
    s=re.sub(r'src="pexels:(\d+)(?::(\d+))?"', lambda m: f'src="https://images.pexels.com/photos/{m.group(1)}/pexels-photo-{m.group(1)}.jpeg?auto=compress&cs=tinysrgb&w={m.group(2) or 1200}"', s)
    s=re.sub(r'src="img/([a-z_]+)\.jpg"', lambda m: f'src="{purl(m.group(1), 1600 if m.group(1) in ("hero","glico","kix") else 1000)}"', s)
    return s
FAV="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='30' fill='%23ff6a4d'/%3E%3Ccircle cx='32' cy='32' r='12' fill='white'/%3E%3C/svg%3E"
NAV_CITIES=[]   # filled after guides are discovered: [(city, slug, count)]
def cslug(c): return re.sub(r"[^a-z0-9]+","-",c.lower()).strip("-")
def nav(active):
    def a(k,u,n): return f'<a href="{u}">{"<b>"+n+"</b>" if k==active else n}</a>'
    _top=[(c,sl) for c,sl,n in NAV_CITIES if c in ("Tokyo","Osaka","Kyoto","Hokkaido")]
    # Ling 20 Dec 17:57: Discover Japan + the Shopping guide are the main ways in; cities and All guides move to the side (smaller, after a divider)
    def b(k,u,n): return f'<a class="nav-sec" href="{u}">{"<b>"+n+"</b>" if k==active else n}</a>'
    links=a("home","index.html","Home")+'<a href="/discover/" class="nav-disc" onclick="try{gtag(\'event\',\'discover_entry\',{from:\'nav\',pos:\'top\'})}catch(e){}">Discover Japan</a>'
    links+='<a href="/shopping-guide/" class="nav-shop" onclick="try{gtag(\'event\',\'shop_entry\',{from:\'nav\',pos:\'top\'})}catch(e){}">Shopping Guide <small class="ns-b">Free</small></a>'
    links+='<span class="nav-div" aria-hidden="true"></span>'+"".join(b("city-"+sl,sl+".html",c) for c,sl in _top)
    links+=b("guides","guides.html","All guides")+b("stations","stations.html","Stations")   # How we check / About live in the footer (one nav row on desktop)
    return '<nav class="nav" aria-label="Site"><a class="brand" href="index.html" style="text-decoration:none"><img src="/icons/favicon-96.png?v=2" alt="Japan by Station logo" width="34" height="34" class="brand-ic">Japan <i>by</i> Station</a><a href="japan-what-to-book-before-you-go.html" class="hungry-pill book-pill" onclick="try{gtag(\'event\',\'nav_book_click\')}catch(e){}" style="margin:0 0 0 auto">What to book</a><span class="links">'+links+'</span></nav>'
FOOT='''<a href="hungry.html" class="hfab" id="hfab" aria-label="Hungry? Get 3 food picks near your station" onclick="try{gtag('event','hungry_fab')}catch(e){}"><span class="hfab-i">🍜</span><span class="hfab-t">Hungry?</span></a>
<div class="hbub" id="hbub" hidden role="status"><button type="button" class="hbub-x" aria-label="Close">×</button><b>Hungry near a station?</b><span>Tap for 3 food picks near you, open right now.</span><span class="hbub-ar" aria-hidden="true">👇</span></div>
<style>
.hfab{position:fixed;right:14px;bottom:16px;z-index:60;display:flex;align-items:center;gap:6px;background:#FFD23F;color:#221D19;border:2.5px solid #221D19;border-radius:999px;padding:10px 16px 10px 12px;font-weight:900;font-size:16px;text-decoration:none;box-shadow:3px 3px 0 #221D19;animation:hfab-pop .5s ease-out 1.2s both, hfab-wig 3.5s ease-in-out 3s infinite;transition:bottom .25s}
.hfab-i{font-size:24px;line-height:1}
.hfab:active{transform:translate(2px,2px);box-shadow:1px 1px 0 #221D19}
@keyframes hfab-pop{0%{transform:scale(0)}70%{transform:scale(1.15)}100%{transform:scale(1)}}
@keyframes hfab-wig{0%,88%,100%{transform:rotate(0)}91%{transform:rotate(-8deg)}94%{transform:rotate(8deg)}97%{transform:rotate(-4deg)}}
.hbub{position:fixed;right:14px;bottom:76px;z-index:61;max-width:250px;background:#fff;color:#221D19;border:2.5px solid #221D19;border-radius:16px;padding:12px 30px 12px 14px;box-shadow:4px 4px 0 #221D19;font-size:14px;line-height:1.35;display:flex;flex-direction:column;gap:3px;animation:hbub-in .35s ease-out both}
.hbub[hidden]{display:none}
.hbub b{font-size:15px}
.hbub-x{position:absolute;top:4px;right:8px;background:none;border:0;font-size:20px;cursor:pointer;color:#221D19}
.hbub-ar{position:absolute;bottom:-26px;right:34px;font-size:22px;animation:hbub-b 1s ease-in-out infinite}
@keyframes hbub-in{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@keyframes hbub-b{0%,100%{transform:translateY(0)}50%{transform:translateY(5px)}}
@media(prefers-reduced-motion:reduce){.hfab,.hbub,.hbub-ar{animation:none}}
</style>
<script>(function(){try{var f=document.getElementById("hfab"),b=document.getElementById("hbub");if(!f)return;if(/hungry/.test(location.pathname)){f.remove();b.remove();return}
var tt=document.getElementById("tiptoast");function lift(){var up=tt&&!tt.hidden;f.style.bottom=up?"104px":"16px";b.style.bottom=up?"164px":"76px"}setInterval(lift,700);
var seen=false;try{seen=!!sessionStorage.getItem("jbs_hb")}catch(e){}
if(!seen)setTimeout(function(){if(tt&&!tt.hidden)return;b.hidden=false;try{sessionStorage.setItem("jbs_hb","1")}catch(e){}try{if(getComputedStyle(b).display!=="none")gtag("event","hungry_bubble")}catch(e){}setTimeout(function(){b.hidden=true},9000)},12000);
b.querySelector(".hbub-x").onclick=function(){b.hidden=true};b.onclick=function(e){if(e.target.className!=="hbub-x")location.href="hungry.html"}}catch(e){}})();</script>
<footer>
  <div class="wrap">
    <p><b>Japan by Station</b> · Checked Japan travel answers, quick to read.</p>
    <p>Times are approximate, for the fastest regular train, and don't include waiting or walking inside big stations. We check them against operators and tourism bureaus and re-check every three months.</p>
    <p>Some links earn us a commission if you book, at no extra cost to you. <a href="how-we-check.html">How we check</a> · <a href="disclosure.html">How we make money</a> · <a href="about.html">About</a> · <a href="privacy.html">Privacy</a> · <a href="credits.html">Photo credits</a></p>
    <p>Photos: Pexels contributors and Wikimedia Commons / Flickr photographers (CC licences), credited on each page.</p>
  </div>
</footer>
</body>
</html>'''
def head(title,desc):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title if (len(title)+19>65 or "Japan by Station" in title) else title+" | Japan by Station"}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:site_name" content="Japan by Station">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="96x96" href="/icons/favicon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icons/favicon-192.png?v=2">
<link rel="apple-touch-icon" href="/icons/apple-touch-icon.png?v=2">
<link rel="preconnect" href="https://images.pexels.com">
<link rel="preload" as="font" type="font/woff2" href="/fonts/source-serif-4-latin-600-normal.woff2" crossorigin><link rel="preload" as="font" type="font/woff2" href="/fonts/source-sans-3-latin-400-normal.woff2" crossorigin>
<style>@font-face{{font-family:"Nunito Fallback";src:local("Arial");size-adjust:101.5%;ascent-override:99.6%;descent-override:34.8%;line-gap-override:0%}}.hero{{position:relative;overflow:hidden}}.hero>img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}</style>
<link rel="stylesheet" href="style.css?v={CSSV}">
<script nowprocket data-noptimize="1" data-cfasync="false" data-wpfc-render="false" seraph-accel-crit="1" data-no-defer="1" data-cmp-ab="2">
  (function () {{
      function go(){{
      var script = document.createElement("script");
      script.async = 1;
      script.setAttribute("data-cmp-ab","2");
      script.src = 'https://emrldtp.cc/NjA1MTU1.js?t=605155';
      document.head.appendChild(script);
      }}
      function later(){{ if (window.requestIdleCallback) requestIdleCallback(go,{{timeout:2500}}); else setTimeout(go,1200); }}
      if (document.readyState === "complete") later(); else window.addEventListener("load", later);
  }})();
  /* Microsoft Clarity (Ling 25 Nov): heatmaps + session recordings, loaded after the page */
  (function(){{
      function cl(){{ try{{if(localStorage.getItem("jbs_team"))return}}catch(e){{}} (function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","zj80uizxew"); }}
      if (document.readyState === "complete") setTimeout(cl,0); else window.addEventListener("DOMContentLoaded", function(){{ setTimeout(cl,0); }});   /* 17 Dec: load earlier so quick visitors from IG count too */
  }})();
</script>
</head>
<body>
'''
def body_of(fn):
    s=open(f"{SRC}/{fn}").read()
    a=s.index('<header class="hero">'); b=s.index('<footer>')
    return fiximg(s[a:b])
def relink(s):
    return s.replace('href="index.html#','href="osaka-where-to-stay.html#').replace('href="index.html"','href="osaka-where-to-stay.html"')
# CSS version = hash of the CSS sources, so phones never keep an old style.css after a change (Ling 17 Dec: "手机没变动")
import hashlib as _hl
CSSV = "31-"+_hl.md5(b"".join(open(os.path.join(HERE,_f),"rb").read() for _f in ("site/style.css","theme.css","editorial.css") if os.path.exists(os.path.join(HERE,_f)))+open(__file__,"rb").read()).hexdigest()[:8]
pages={}
# ---- Osaka where to stay with traveller filter
osaka=relink(body_of("index.html"))
FILTER='''
<section class="wrap finder" aria-labelledby="h-finder">
  <h2 id="h-finder">Who's travelling?</h2>
  <p class="finder-sub">Pick the one that fits. We'll tell you where to stay and what to look for in the room.</p>
  <div class="chips" role="tablist" aria-label="Traveller type">
    <button role="tab" class="chip" data-k="first" aria-selected="true">First time in Japan</button>
    <button role="tab" class="chip" data-k="couple" aria-selected="false">Couple</button>
    <button role="tab" class="chip" data-k="family" aria-selected="false">Family with kids</button>
    <button role="tab" class="chip" data-k="group" aria-selected="false">4 friends</button>
    <button role="tab" class="chip" data-k="solo" aria-selected="false">Solo, on a budget</button>
    <button role="tab" class="chip" data-k="trips" aria-selected="false">Day trips</button>
  </div>
  <div class="answer-card" id="answer" aria-live="polite">
    <div class="ac-top"><span class="ac-eyebrow">Stay in</span><h3 id="ac-area">Namba</h3><p id="ac-why">The airport train ends here and Dotonbori is a 3–5 minute walk. The easiest first base.</p></div>
    <div class="ac-cols">
      <div><h4>Good</h4><ul id="ac-pros"><li>Kansai Airport in 34–39 min, no change</li><li>Food and nightlife on foot</li><li>Lots of hotels at every price</li></ul></div>
      <div><h4>Not so good</h4><ul id="ac-cons"><li>Kyoto day trips need one change</li><li>Busy and loud at night</li></ul></div>
    </div>
    <p class="ac-room"><b>Look for:</b> <span id="ac-room">A hotel within 5 minutes of Namba Station, so luggage day is easy.</span></p>
    <a class="btn ac-btn" id="ac-btn" href="#namba">See where to stay in Namba ↓</a>
  </div>
</section>
<script>
(function(){
var D={
 first:{a:"Namba",h:"#namba",why:"The airport train ends here and Dotonbori is a 3–5 minute walk. The easiest first base.",p:["Kansai Airport in 34–39 min, no change","Food and nightlife on foot","Lots of hotels at every price"],c:["Kyoto day trips need one change","Busy and loud at night"],r:"A hotel within 5 minutes of Namba Station, so luggage day is easy."},
 couple:{a:"Namba",h:"#namba",why:"Evenings are the best part of Osaka, and Namba is where they happen. Walk home from dinner along the canal.",p:["Dotonbori and Hozenji Yokocho on foot","Bars and late food everywhere","Direct airport train"],c:["Crowded on weekends","Rooms are often compact"],r:"A double room on a higher floor, away from the main street, for a quieter night."},
 family:{a:"Tennoji",h:"#tennoji",why:"30 minutes from the airport with no change, with a zoo and a park next door.",p:["Kansai Airport in 30 min, no change","Tennoji Zoo 5–10 min on foot","Abeno Harukas for rainy days"],c:["Kyoto needs a change at Osaka Station","Less nightlife (fine with kids)"],r:"An apartment-style hotel or family room with separate beds, so everyone gets some privacy. Ask about cots before booking."},
 group:{a:"Namba",h:"#namba",why:"Four people can split an apartment-style hotel and still walk to everything. Splitting a bigger room often beats two doubles.",p:["Easy to meet up and split up","Food for every budget","Direct airport train"],c:["Apartment rooms book out early","Weekends are busy"],r:"An apartment hotel with two bedrooms or four real beds, not sofa beds. Check the bed layout in the room photos."},
 solo:{a:"Tennoji",h:"#tennoji",why:"A direct airport train, direct trains to Nara, and Namba only 5–6 minutes away by subway when you want the neon.",p:["Three January nights from about ¥12,650","Kansai Airport in 30 min","Nara direct in 30–36 min"],c:["¥240 each way to Dotonbori uses up the saving","Kyoto needs one change"],r:"A compact single near Tennoji Station. Being close to the station matters more than room size when you're alone."},
 trips:{a:"Umeda",h:"#umeda",why:"JR Osaka Station is here, with direct trains to Kyoto in 29 minutes and Universal Studios in about 15.",p:["Kyoto 29 min, direct","Universal Studios ≈15 min","Airport express stops here"],c:["Dotonbori is a subway ride away","The station is huge"],r:"A hotel on the same side of Osaka Station as the JR gates, so early trains are easy."}
};
var chips=document.querySelectorAll('.finder .chip');
function li(a){return a.map(function(x){return '<li>'+x+'</li>'}).join('')}
function show(k){var d=D[k];if(!d)return;
 chips.forEach(function(c){c.setAttribute('aria-selected',c.dataset.k===k?'true':'false')});
 document.getElementById('ac-area').textContent=d.a;document.getElementById('ac-why').textContent=d.why;
 document.getElementById('ac-pros').innerHTML=li(d.p);document.getElementById('ac-cons').innerHTML=li(d.c);
 document.getElementById('ac-room').textContent=d.r;var b=document.getElementById('ac-btn');b.href=d.h;b.textContent='See where to stay in '+d.a+' ↓';
 document.getElementById('answer').dataset.area=d.a.toLowerCase();}
chips.forEach(function(c){c.addEventListener('click',function(){show(c.dataset.k)})});
var h=(location.hash||'').replace('#for-','');if(D[h]){show(h);setTimeout(function(){document.getElementById('h-finder').scrollIntoView({behavior:'smooth',block:'start'})},150);}
})();
</script>
'''
osaka=osaka.replace('<p class="byline wrap">Times checked 22 November 2026 · room prices compared 17 December 2026</p>','<p class="byline wrap">Times checked 22 November 2026 · room prices compared 17 December 2026</p>'+FILTER,1)
osaka=osaka.replace('<span class="kicker">Osaka · Where to stay</span>','<span class="kicker">Osaka · Where to stay</span>')
ONEMORE_OSAKA='<div class="onemore" style="margin:28px auto"><h2 id="h-one" style="margin-top:0;font-size:24px">One more thing: a 1920s street under a skyscraper</h2><p>If you stay in Umeda, go down to the basement of the Umeda Sky Building to <b>Takimi Koji</b>, a food alley built to look like an Osaka street from the early Showa era, with cobblestones, tiled roofs, old posters and a small shrine. Around 20 restaurants serve okonomiyaki, kushikatsu and other Osaka staples, and you can wander it for free after the sunset from the rooftop.</p><p class="small">Takimi Koji, Umeda Sky Building B1F, 1-1-88 Oyodonaka, Kita-ku; about 7–9 min from JR Osaka Station. Hours vary by restaurant. Sources: Osaka Convention &amp; Tourism Bureau (osaka-info.jp), GLTJP. Checked 23 November 2026.</p></div>'
osaka=osaka.replace('<h2 style="margin-top:28px;font-size:26px">Keep planning Osaka',ONEMORE_OSAKA+'<h2 style="margin-top:28px;font-size:26px">Keep planning Osaka',1)
pages["osaka-where-to-stay.html"]=(head("Where to Stay in Osaka: Namba, Umeda or Tennoji","Namba: Dotonbori 3–5 min on foot, Kansai Airport direct in 34–39 min. Umeda: Kyoto direct in 29 min. Tennoji: the zoo and Shinsekai. All within 15 min."),"city-osaka",osaka)
HANDFAQ={"namba.html":[
 ("Are Namba and Dotonbori the same place?","Not quite. Namba is the wider district around Namba Station, and Dotonbori is the canal street inside it, 3–5 minutes on foot from Exit 14 of Osaka Metro Namba Station. Kuromon Market, the Shinsaibashi-suji arcade and the Doguyasuji kitchen street are all part of the same walkable area. Not sure which Namba you're at? Here are <a href='namba-station-which-namba.html'>the four Namba stations and their exits</a>."),
 ("What is Namba famous for?","Street food and neon. Namba is where you eat takoyaki along the Dotonbori canal under the giant moving signs, graze at Kuromon Market (about 150 shops, best before noon) and shop the covered Shinsaibashi-suji arcade. A quieter local favourite is Namba Yasaka Shrine, with its 12-metre lion-head stage, free to visit."),
 ("Is Namba a good area to stay in Osaka?","Yes, for a first trip. Trains from Kansai Airport reach Namba in 34–39 minutes with no change, and Dotonbori is 3–5 minutes on foot. The trade-offs: it is busy and loud at night, and Kyoto day trips need one change. If Kyoto matters more, Umeda has direct trains in about 29 minutes; compare both in <a href='osaka-where-to-stay.html'>where to stay in Osaka</a>."),
 ("Is Namba the same as Osaka-Namba?","Not exactly. Osaka-Namba is one of four stations in Namba: the one shared by Kintetsu trains to Nara and Hanshin trains to Kobe. The airport trains use Nankai Namba, and the subway uses Osaka Metro Namba. All four are linked on foot, mostly underground; here is <a href='namba-station-which-namba.html'>which Namba station you need</a>."),
 ("How far is Kuromon Market from Namba Station?","About 8 minutes on foot. Kuromon is a covered market of about 150 shops selling grilled seafood, wagyu skewers and fruit, and it is at its best before noon. For more to eat right by the gates, see <a href='food-near-namba-station.html'>food near Namba Station</a>."),
],
 "osaka-where-to-stay.html":[
 ("Is it better to stay in Namba or Umeda?","Namba for a first trip, because you can walk home from dinner: Dotonbori is 3–5 minutes on foot. Umeda if you'll take day trips or arrive on the HARUKA, since Kyoto is 29 minutes away with no change. They're only 8 minutes apart on the Midosuji Line, so either base covers both. More on <a href='osaka-station-vs-umeda.html'>Osaka Station and Umeda</a>."),
 ("Is Tennoji cheaper than Namba?","Only slightly. For three nights from 25 to 28 January 2027, a double near Tennoji was ¥12,654 and a single in Namba ¥13,468 (one adult, Booking.com, checked 17 December 2026). Three evening trips to Dotonbori and the airport trains cost more than that difference. Here are <a href='namba-or-tennoji-30000-yen.html'>the full sums for Namba and Tennoji</a>."),
 ("Where should families stay in Osaka?","Tennoji is the calm choice: one direct train from Kansai Airport in about 30 minutes, and the zoo is 5–10 minutes on foot. Look for a family room or an apartment-style hotel with real beds for everyone. If Universal Studios is most of your trip, the hotels by the park gate save you the ride back."),
 ("Which area of Osaka is best for day trips to Kyoto and Nara?","It depends which one you'll do more. Umeda is best for Kyoto: 29 minutes direct from JR Osaka Station. Namba is best for Nara: a Kintetsu train goes straight to Kintetsu-Nara, 5 minutes from the park, in about 41 minutes for ¥680. Going to both? Stay in Umeda, where the Nara trip takes about an hour."),
 ]}
_NAMBA_FAQ='<section class="wrap sec faq" aria-labelledby="h-faq"><h2 id="h-faq">Quick answers</h2>'+''.join(f'<details><summary>{html.escape(q)}</summary><p>{a}</p></details>' for q,a in HANDFAQ["namba.html"])+'</section>'
_OSAKA_FAQ='<div class="wrap faq" aria-labelledby="h-faq" style="margin:28px 0;padding:0"><h2 id="h-faq" style="font-size:26px">Quick answers</h2>'+''.join(f'<details><summary>{html.escape(q)}</summary><p>{a}</p></details>' for q,a in HANDFAQ["osaka-where-to-stay.html"])+'</div>'
pages["osaka-where-to-stay.html"]=(pages["osaka-where-to-stay.html"][0],"city-osaka",pages["osaka-where-to-stay.html"][2].replace(ONEMORE_OSAKA,_OSAKA_FAQ+ONEMORE_OSAKA,1))
assert 'id="h-faq"' in pages["osaka-where-to-stay.html"][2]
pages["namba.html"]=(head("Things to Do Near Namba Station, Osaka: All Walkable","From Namba Station Exit 14, Dotonbori is 3–5 minutes on foot, Kuromon Market about 8, and the Shinsaibashi-suji arcade starts right at the canal."),"city-osaka",relink(body_of("namba.html")).replace('<div class="wrap"><section class="more"',_NAMBA_FAQ+'<div class="wrap"><section class="more"',1))
pages["kansai-airport-to-osaka.html"]=(head("Kansai Airport to Osaka: Which Train for Your Hotel","Namba: Nankai Airport Express, ¥970, 43 min. Umeda, Tennoji, Shin-Osaka: JR Haruka, no change. Terminal 2: shuttle bus first."),"city-osaka",relink(body_of("kansai-airport-to-osaka.html")))
# ---- Home
import re as _re
home=open(os.path.join(HERE,"home.html")).read()
home=_re.sub(r"\{img:([a-z_]+):(\d+)\}", lambda m: purl(m.group(1), int(m.group(2))), home)
pages["index.html"]=(head("Japan by Station: Independent Guide to What to Do, Eat & Stay","Independent Japan travel guides, checked against official sources: what to do, where to eat and where to stay in Tokyo, Osaka, Kyoto and Hokkaido."),"home",home)
def simple(title,h1,inner):
    return f'''
<main class="wrap doc">
  <h1>{h1}</h1>
  {inner}
</main>
'''
pages["about.html"]=(head("About Japan by Station (japanbystation.com)","100+ Japan trip questions, each answered in the first line: which exit, which train, where to stay. Times and prices from the operators, dated."),"about",simple("About","About Japan by Station",'''
  <p><b>Japan by Station</b> (japanbystation.com) answers 100+ real Japan trip questions in the first line: which exit, which train, where to stay, in Tokyo, Osaka, Kyoto, Sapporo, Fukuoka and beyond. It is an independent English guide. We do the checking so you don't have to, and we keep it short, so you can decide in a minute and get back to planning the fun part. We're on Instagram, Facebook and Pinterest as <b>@japanbystation</b>.</p>
  <p>Every guide starts with the quick answer to one real trip question: where to stay, what to eat near the station, which train, what to do with a free afternoon. Then come the details that make it work, and the things most lists miss: the lunch counter locals queue for, the quieter exit, the free view at sunset.</p>
  <h2>How we check our facts</h2>
  <p>Train times come from the operators themselves, the airports and city tourism bureaus wherever they publish them. When we can only find a figure in travel guides, we say so. Each guide shows the date we checked it, and we re-check every three months.</p>
  <p>We have not stayed in every area or hotel we write about, and we don't pretend to. Our guides are built from published timetables, maps and official sources, not from paid stays.</p>
  <h2>Photos</h2>
  <p>Our photos come from Pexels and, for real photos of a specific market, shop or dish, from Wikimedia Commons and Flickr under Creative Commons licences. Each photo is credited to its photographer, with its licence, on the page where it appears.</p>
  <h2>Contact</h2>
  <p>Spotted a wrong time or a closed attraction? Send us a message on Instagram at <b>@japanbystation</b> and we'll fix it.</p>
'''))
pages["disclosure.html"]=(head("How We Make Money","Japan by Station earns commissions from some hotel and ticket booking links. How it works, and why it never changes your price or our picks."),"",simple("","How we make money",'''
  <p>Some links on Japan by Station go to booking sites such as Agoda, Booking.com, Klook, KKday, Trip.com and Rakuten Travel. If you book through one of those links, we may earn a small commission. You pay the same price either way.</p>
  <p>Commissions never decide which area we recommend. We recommend areas based on train times, walking distances and who is travelling. If an area isn't a good fit for you, we say so, even when it would be easier to sell.</p>
  <p>These commissions pay for keeping our guides checked and up to date.</p>
'''))
pages["how-we-check.html"]=(head("How We Check and Update Our Japan Guides","How we check Japan train times, prices and dates: official sources first, the check date on every page, how we use AI tools, photos, and how we make money."),"check",simple("","How we check and update our guides",'''
  <p class="lede">Every guide on Japan by Station answers one real trip question, and the answer is only useful if it's right on the day you travel. This is how we make sure of that.</p>
  <h2>1. Official sources first</h2>
  <p>Train times and fares come from the operators themselves (JR companies, Tokyo Metro, Osaka Metro, private railways), airports and city tourism bureaus. Opening hours, ticket prices and event dates come from the venue's or organiser's own site. Every guide lists its sources at the bottom of the page. When we can only find a figure in a travel guide or on a booking site, we say so.</p>
  <h2>2. The check date is on every page</h2>
  <p>Each guide shows the date we last checked it. Seasonal pages (lights, festivals, Christmas markets, snow) are re-checked every season, and everything else at least every three months. Prices and ratings from booking sites change daily, so we show them as "about" and name the day we saw them.</p>
  <h2>3. How we use AI tools</h2>
  <p>We're a small independent site, and we use AI tools to help us research, draft and lay out pages. A guide only goes up after its times, prices and dates have been checked against the sources listed on it. We never invent authors, reviews or first-hand stories.</p>
  <h2>4. Photos</h2>
  <p>Photos come from Wikimedia Commons and Flickr photographers under Creative Commons licences (credited under each photo) and from Pexels. We don't use AI-generated pictures of real places.</p>
  <h2>5. How we make money</h2>
  <p>Some links to booking sites (for example Klook, hotels and eSIMs) earn us a small commission if you book, at no extra cost to you. Nobody pays to be included, and if a ticket or an area isn't worth it for most people, we say so. More in <a href="disclosure.html">How we make money</a>.</p>
  <h2>6. Found a mistake?</h2>
  <p>Tell us on <a href="https://www.instagram.com/japanbystation/">Instagram @japanbystation</a> or <a href="https://www.facebook.com/1512969825226649">Facebook</a>. We fix it, and the check date on the page changes when we do.</p>
'''))
pages["credits.html"]=(head("Photo credits","Credits and licences for the photos used on Japan by Station: the city photos on the home page, from Wikimedia Commons photographers and Pexels contributors."),"",simple("","Photo credits",'''
  <p>Thank you to the photographers whose work we use. Photos inside each guide are credited under the photo or in the byline.</p>\n  <h2>Pexels</h2>\n  <p>Home page photos on Pexels: Royce Ho, Talha Resitoglu, Julien, MacroLingo LLC, Glen Zi, Imani Williams, Arnaud Audoin, Iban Lopez Luna.</p>
  <h2>Home page</h2>
  <p>@@CITYCRED@@</p>
'''))
# LINK-IN-BIO PAGE v2 (Ling 11 Dec 22:16): clean and short. Booking buttons first (what earns), then one link to the
# main site (the home page already lists the cities). Standalone page: no site nav, no footer, no Hungry button.
# TRIP_PACK_URL stays empty until the Gumroad product exists; the pack button only shows once it is set.
TRIP_PACK_URL="/shop/hokkaido-winter/"  # Ling 12 Dec: published on Gumroad (US$5.80); the links page features it first
_LBN=[0]  # Ling 17 Dec 08:00: every links-page button gets its own bright colour so it's easy to tap
def _lb(href,title,sub="",cls="",ext=True,ic="",tag=""):
    rel=' target="_blank" rel="sponsored noopener"' if ext else ''
    cls=(cls+f" c{_LBN[0]%9}").strip(); _LBN[0]+=1
    return (f'<a class="lb {cls}" href="{href}"{rel}><span class="lbi" aria-hidden="true">{ic}</span><span class="lbt">'+(f'<em>{tag}</em>' if tag else '')+f'<b>{title}</b>'
            +(f'<i>{sub}</i>' if sub else '')+'</span></a>')
# v3 (Ling 22:34): soft green background that stands out, guides first, lively descriptions, an icon on every button.
_LB_CSS=("<style>html,body{background:linear-gradient(180deg,#d9f2e1 0%,#b9e4c9 100%)!important;min-height:100%}"
 "body{margin:0;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif!important;color:#1f2a24}"
 ".lbw{max-width:440px;margin:0 auto;padding:18px 18px 28px;text-align:center}"
 ".lbw .lhd{display:flex;align-items:center;gap:12px;text-align:left;margin:0 2px 16px}.lbw .lhd .lead{margin:2px 0 0!important}"
 ".lbw .lg{width:56px;height:56px;flex:0 0 56px;border-radius:50%;display:block;margin:0;border:3px solid #fff;box-shadow:0 2px 6px rgba(0,0,0,.12)}"
 ".lbw h1{font-size:21px!important;margin:0;font-weight:800;color:#163a26;line-height:1.2}"
 ".lbw .lead{font-size:15px;line-height:1.4;color:#2f5a41;margin:4px 0 20px}"
 ".lbw a.lb{display:flex!important;align-items:center!important;gap:12px;width:auto!important;text-align:left!important;"
 "background:#fff!important;color:#1f2a24!important;border:2.5px solid #163a26!important;border-radius:22px!important;padding:10px 14px 10px 10px!important;margin:0 0 13px!important;"
 "box-shadow:4px 4px 0 #163a26!important;text-decoration:none!important;font-weight:400!important}"
 ".lbw a.lb::after,.lbw a.lb::before{content:none!important;display:none!important}"
 ".lbw a.lb:active{transform:translate(2px,2px);box-shadow:2px 2px 0 #163a26!important}"
 ".lbw .lbi{flex:0 0 48px;height:48px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:25px;background:#eaf6ee}"
 ".lbw .lbt b{display:block;font-size:16.5px;font-weight:700;color:#163a26;line-height:1.25}.lbw .lbt i{display:block;font-style:normal;font-size:13.5px;color:#4d6457;margin-top:2px;line-height:1.35}"
 ".lbw a.lb.main{background:#ffe27a!important}.lbw a.lb.main .lbi{background:#fff}.lbw a.lb.main .lbt em{display:inline-block;font-size:13px;letter-spacing:.04em;text-transform:none;color:#fff;background:#c8553d;border-radius:999px;padding:2px 10px;margin-bottom:5px}"
 ".lbw a.lb.shop{background:linear-gradient(135deg,#1b1712 0%,#3a2a1c 100%)!important}.lbw a.lb.shop .lbi{background:#f6f2ea}.lbw a.lb.shop .lbt b{color:#fff}.lbw a.lb.shop .lbt i{color:#e4ddd1}.lbw a.lb.shop .lbt em{display:inline-block;color:#fff;background:#d8412f;border-radius:999px;padding:2px 10px;margin-bottom:5px;letter-spacing:.06em}"
 ".lbw a.lb.pack{background:#d6ebfb!important}.lbw a.lb.pack .lbi{background:#fff}.lbw a.lb.pack .lbt b{color:#123a5c}.lbw a.lb.pack .lbt i{color:#3d5f7c}.lbw a.lb.pack .lbt em{color:#1f6fb0}.lbw .lbt em{display:block;font-style:normal;font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#2f7a4f;margin-bottom:1px}"
 ".lbw a.lb.c0{background:radial-gradient(120% 90% at 15% 0%,rgba(255,255,255,.75) 0%,rgba(255,255,255,0) 55%),linear-gradient(135deg,#FFE4E4 0%,#FFCFCF 100%)!important}.lbw a.lb.c1{background:radial-gradient(120% 90% at 15% 0%,rgba(255,255,255,.75) 0%,rgba(255,255,255,0) 55%),linear-gradient(135deg,#FFF3C4 0%,#FFE38A 100%)!important}.lbw a.lb.c2{background:radial-gradient(120% 90% at 15% 0%,rgba(255,255,255,.75) 0%,rgba(255,255,255,0) 55%),linear-gradient(135deg,#EFE7FF 0%,#DCCEFF 100%)!important}.lbw a.lb.c3{background:radial-gradient(120% 90% at 15% 0%,rgba(255,255,255,.75) 0%,rgba(255,255,255,0) 55%),linear-gradient(135deg,#E3F1FF 0%,#C9E3FA 100%)!important}.lbw a.lb.c4{background:radial-gradient(120% 90% at 15% 0%,rgba(255,255,255,.75) 0%,rgba(255,255,255,0) 55%),linear-gradient(135deg,#E0F6E8 0%,#C3ECD2 100%)!important}.lbw a.lb.c5{background:radial-gradient(120% 90% at 15% 0%,rgba(255,255,255,.75) 0%,rgba(255,255,255,0) 55%),linear-gradient(135deg,#FFE9D9 0%,#FFD3B3 100%)!important}.lbw a.lb.c6{background:radial-gradient(120% 90% at 15% 0%,rgba(255,255,255,.75) 0%,rgba(255,255,255,0) 55%),linear-gradient(135deg,#DFF6F5 0%,#BDEAE8 100%)!important}.lbw a.lb.c7{background:radial-gradient(120% 90% at 15% 0%,rgba(255,255,255,.75) 0%,rgba(255,255,255,0) 55%),linear-gradient(135deg,#F7F1DF 0%,#EADFBC 100%)!important}.lbw a.lb.c8{background:radial-gradient(120% 90% at 15% 0%,rgba(255,255,255,.75) 0%,rgba(255,255,255,0) 55%),linear-gradient(135deg,#FAE4F2 0%,#F0CBE4 100%)!important}.lbw a.lb[class*=' c']{border:2px solid rgba(22,58,38,.45)!important;box-shadow:3px 3px 0 rgba(22,58,38,.35)!important}.lbw a.lb[class*=' c'] .lbt b{color:#0f1f17!important;font-size:16px!important;font-weight:700!important;letter-spacing:-.01em;line-height:1.25!important;margin:1px 0 3px}.lbw a.lb[class*=' c'] .lbt i{color:#5b665f!important;font-size:13px!important}.lbw a.lb[class*=' c'] .lbt em{display:inline-block!important;color:#3d4a42!important;background:rgba(255,255,255,.8)!important;border-radius:999px;padding:2px 9px!important;margin-bottom:4px;font-size:10.5px!important}.lbw a.lb[class*=' c'] .lbi{background:rgba(255,255,255,.85)!important}"
 ".lbw a.feat{display:block;text-decoration:none!important;background:#0b1828;color:#eaf2fa!important;border:2.5px solid #163a26;border-radius:22px;overflow:hidden;margin:0 0 18px;box-shadow:4px 4px 0 #163a26;text-align:left}"
 ".lbw a.feat::after,.lbw a.feat::before{content:none!important;display:none!important}.lbw a.feat:active{transform:translate(2px,2px);box-shadow:2px 2px 0 #163a26}"
 ".lbw .fimg img{display:block;width:100%;height:auto}.lbw .fbody{display:block;padding:12px 16px 16px}"
 ".lbw .fbody em{display:inline-block;font-style:normal;font-size:11.5px;font-weight:700;letter-spacing:.06em;color:#2a1a00;background:#f2c46d;border-radius:999px;padding:2px 10px;margin-bottom:6px}"
 ".lbw .fbody b{display:block;font-size:18px;font-weight:800;line-height:1.25;color:#fff}.lbw .fbody i{display:block;font-style:normal;font-size:13.5px;color:#b9cadb;margin:4px 0 12px;line-height:1.4}"
 ".lbw .fbtn{display:inline-block;background:#f2c46d;color:#2a1a00;font-weight:800;font-size:15px;border-radius:999px;padding:9px 16px}"
 ".lbw .fine{font-size:12.5px;color:#2f5a41;margin-top:16px;line-height:1.5}.lbw .fine a{color:#163a26;font-weight:600}</style>")
# Ling 12 Dec 00:50: the big card was too big. Now a normal-size button right under the main-site button, in its own colour.
_lb_pack=(_lb("/shop/hokkaido-winter/","First-Timer Hokkaido Trip Pack","Your Hokkaido winter trip planned for you: getting around, food and ready-made day plans in one PDF",cls="pack",ext=False,ic="❄️",tag="For first-timers") if TRIP_PACK_URL else "")  # Ling 15 Dec 22:59: bio button = the Trip Pack, named for first-timers; no "free planner" wording
# Ling 24 Dec 14:53 job 3a: 5 tracked booking links near the top. Redesigned 26 Dec 08:10 (Ling: too ugly): photo rows in one card.
# The class rules need !important: site/style.css paints every a[rel~=sponsored] as a red button with an arrow.
_MB=[("/go/klook/usj-tickets-what-to-book","Universal Studios Japan","Tickets and Express Pass","usj","usj2"),("/go/klook/teamlab-planets","teamLab Planets Tokyo","Walk through water and light","teamlab-planets","teamlab2"),("/go/klook/shibuya-sky-tickets-sunset","Shibuya Sky","Sunset times go first","shibuya-sky","sky"),("/go/klook/mt-fuji-winter-day-tour-which-to-book","Mt Fuji day tour","By bus from Tokyo","mt-fuji-tour","fuji2"),("/go/klook/narita-limousine-bus","Narita Airport bus","Straight to central Tokyo","narita-limousine","narita")]
_mb_css=("<style>.lbw .mbk{background:#fff;border:2.5px solid rgba(22,58,38,.5);border-radius:22px;box-shadow:4px 4px 0 rgba(22,58,38,.35);margin:0 0 13px;padding:14px 14px 4px;text-align:left}"
 "html body .lbw .mbk h2{font-size:17px!important;line-height:1.25!important;font-weight:700!important;color:#163a26;margin:0 0 4px 2px!important;font-family:inherit!important}"
 "html body .lbw .mbk a.mb{display:flex!important;align-items:center;gap:13px;background:none!important;border:0!important;border-top:1px solid #e3ede6!important;border-radius:0!important;box-shadow:none!important;padding:9px 2px!important;margin:0!important;color:#163a26!important;font-weight:400!important;line-height:1.3!important;text-decoration:none!important}"
 "html body .lbw .mbk h2+a.mb{border-top:0!important}html body .lbw .mbk a.mb::after,html body .lbw .mbk a.mb::before{content:none!important}html body .lbw .mbk a.mb:active{opacity:.6}"
 ".lbw .mb img{flex:0 0 56px;width:56px;height:56px;border-radius:14px;object-fit:cover;display:block;margin:0}.lbw .mb span{flex:1;min-width:0}.lbw .mb b{display:block;font-size:16px;font-weight:700}.lbw .mb i{display:block;font-style:normal;font-size:13.5px;color:#4d6457;margin-top:1px}.lbw .mb svg{flex:0 0 20px;color:#c8553d}</style>")
_mb_block=(_mb_css+'<section class="mbk"><h2>Worth booking ahead</h2>'
 +"".join(f'<a class="mb" href="{u}" rel="sponsored noopener" target="_blank" onclick="try{{gtag(\'event\',\'affiliate_click\',{{block:\'links_most_booked\',item:\'{k}\'}})}}catch(e){{}}"><img src="/icons/mb-{im}.jpg" alt="" width="56" height="56"><span><b>{t}</b><i>{s}</i></span><svg viewBox="0 0 20 20" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7.5 4l6 6-6 6"/></svg></a>' for u,t,s,k,im in _MB)
 +'</section>')
_links_inner=(_LB_CSS+'<main class="lbw"><div class="lhd"><img class="lg" src="/icons/favicon-96.png?v=2" alt="Japan by Station" width="56" height="56">'
 +'<div><h1>Japan by Station</h1><p class="lead">Japan trips, minus the guesswork 🇯🇵</p></div></div>'
 +_lb("/discover/","Discover Japan","Skip the hours of research. We guide you step by step to a trip plan that suits you",cls="main",ext=False,ic="✨",tag="New")
 +_lb("/shopping-guide/","Ultimate Shopping Guide in Japan","What's really worth buying in Japan: we compare the prices with other countries for you",cls="shop",ext=False,ic="🛍️",tag="Shopping · Free")  # Ling 20 Dec 13:02: shopping section, more products later
 +_mb_block
 +_lb("https://expedia.com/affiliate/hfHYLXQ","Book a Stay You'll Love","Comfort and convenience, at a price that fits",ic="🏨",tag="Hotels")  # Ling 26 Dec 08:10: hotels above the Sapporo day trips
 # Ling 17 Dec 08:18: Trip Pack button removed (people now plan spring/summer); one eSIM only (Klook, our main programme; Sakura Mobile dropped from here); order below is his
   # Ling 17 Dec 07:40: a place people can click straight into the Beta
 +_lb("/sapporo-winter-day-trips-to-book","Sapporo Day Trips, Compared","Three one-day tours: the penguin zoo and Biei, Otaru with a snow park, or Noboribetsu's Hell Valley",ext=False,ic="🐧",tag="Hokkaido this winter")  # Ling 16 Dec: nightly review #1
 +_lb("https://klook.tpx.lu/p5bSJwgi","Experience the Real Japan","Hands-on tours and activities that turn a trip into memories",ic="🎟️",tag="Tours & activities")
 +_lb("https://tpx.lu/zuoweYi4","Pre-book Your Airport Transfer","Hassle-free from the gate to your hotel door, fixed price",ic="🚖",tag="Airport")
 +_lb("https://klook.tpx.lu/8HEpdIOt","Stay Connected Instantly","Online the moment you land, no Wi-Fi hunting",ic="📶",tag="eSIM")
 +'<p class="fine">Questions? <a href="https://www.instagram.com/japanbystation/">DM us on Instagram</a>, we read every message<br>Some links earn us a small commission at no extra cost to you.<br>Photos: Tokumeigakarinoaoshima (CC BY-SA 4.0), Sasa0403 (CC BY-SA 4.0) and 名古屋太郎 (CC BY-SA 3.0) via Wikimedia Commons; Pexels.</p></main></body></html>')
pages["links.html"]=(head("Japan by Station · Links","Book Japan hotels, tours, eSIM and airport pick-ups with the sites we use, or read our free checked travel guides for Tokyo, Osaka, Kyoto and Hokkaido."),"",_links_inner)
pages["privacy.html"]=(head("Privacy Policy","How Japan by Station handles your data on japanbystation.com and on Instagram: site analytics, booking-site cookies, Instagram comments and messages."),"",simple("","Privacy Policy",'''
  <p><i>Last updated 25 November 2026.</i> Japan by Station runs japanbystation.com and the Instagram account <b>@japanbystation</b>. This policy explains what data we handle and why.</p>
  <h2>On this website</h2>
  <p>We don't ask you to create an account, and we don't collect your name or email on this site. We use Cloudflare Web Analytics, which counts visits without cookies and without identifying you, and Google Analytics, which uses cookies to show us anonymous totals such as which countries visitors come from and which pages they read. We don't use it for advertising. We also use Microsoft Clarity to see, without identifying you, how pages are used (where people scroll and tap, and anonymised recordings of visits) so we can make the guides easier to read; Clarity masks text you type and uses cookies. See <a href="https://privacy.microsoft.com/privacystatement" rel="noopener">Microsoft's privacy statement</a>. You can opt out with Google's <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Analytics opt-out add-on</a> or by blocking cookies in your browser. Our hosting provider, Cloudflare, may log basic technical data such as IP addresses to keep the site secure.</p>
  <p>When you click a booking link, the booking site may set cookies so it can tell that you came from us. That is how affiliate commissions are tracked. Those cookies belong to the booking site and are covered by its own privacy policy.</p>
  <h2>On Instagram (comments and direct messages)</h2>
  <p>Our Reels invite you to comment "DM" (older Reels: a keyword such as AIRPORT) to receive the guide for that Reel. When you do, our app "Japan by Station DM" uses the Instagram API to read comments on our own posts, check whether the comment says DM or contains one of our keywords, and send you one direct message with the link to that guide. We may also reply publicly under your comment.</p>
  <p>To do this we process your Instagram username, the comment ID, the comment text and the time it was posted. We keep a record of which comment IDs we have already answered so you don't get the same message twice. We do not sell this data, use it for advertising, or share it with anyone except Meta, which delivers the message. Records of answered comments are deleted automatically when they are no longer needed, and at the latest after 12 months.</p>
  <p>If you reply to our message, we read your reply in our Instagram inbox to answer your question.</p>
  <h2>Deleting your data</h2>
  <p>You can ask us to delete any data we hold about you at any time. See <a href="data-deletion.html">how to request data deletion</a>.</p>
  <h2>Contact</h2>
  <p>Questions about this policy? Send a direct message to <b>@japanbystation</b> on Instagram.</p>
'''))
pages["data-deletion.html"]=(head("Data Deletion Instructions","How to ask Japan by Station to delete the data we hold about you from Instagram comments and messages. We delete it within 7 days and confirm."),"",simple("","Data deletion instructions",'''
  <p>Japan by Station keeps very little data: if you commented a keyword on one of our Instagram posts, we keep your Instagram username and the ID of that comment so we don't message you twice.</p>
  <h2>How to request deletion</h2>
  <ol>
    <li>Send a direct message to <b>@japanbystation</b> on Instagram with the words <b>"Delete my data"</b>.</li>
    <li>We delete every record linked to your Instagram username within 7 days and reply to confirm.</li>
  </ol>
  <p>You can also delete your own comment on our post at any time. Deleting the comment does not delete the message we already sent you; you can delete that conversation in your Instagram inbox.</p>
  <p>See our <a href="privacy.html">privacy policy</a> for details.</p>
'''))

# ---- Auto guides: site/guides/<slug>.html with a <!--meta {json} --> header
import json as _jj, glob as _glob
GMETA={}
for _f in sorted(_glob.glob(f"{SRC}/guides/*.html")):
    _raw=open(_f).read()
    _m=re.match(r"\s*<!--meta\s*(\{.*?\})\s*-->\s*", _raw, re.S)
    if not _m: continue
    _meta=_jj.loads(_m.group(1)); _slug=os.path.basename(_f)
    _meta["slug"]=_slug; GMETA[_slug]=_meta
    _body=fiximg(_raw[_m.end():])
    # GEO (24 Nov, Ling: must not change what readers see): "keyfacts" are NOT shown on the page; they go into the Article JSON-LD "abstract" and llms.txt / llms-full.txt only.
    if _meta.get("faq"):
        _body+='<section class="wrap sec faq" aria-labelledby="h-faq"><h2 id="h-faq">Quick answers</h2>'+''.join(f'<details><summary>{html.escape(q)}</summary><p>{a}</p></details>' for q,a in _meta["faq"])+'</section>'
    if _meta.get("sources"):
        _body+=f'<section class="wrap sec sources"><p class="small">Sources: {_meta["sources"]}</p></section>'
    pages[_slug]=(head(_meta.get("seo_title",_meta["title"]),_meta.get("seo_desc",_meta["desc"])),"city-"+cslug(_meta["city"]),_body)
# ---- Station clusters (Ling 25 Nov: social visitors open station pages; keep them exploring the same station)
try: _ST=_jj.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"stations.json")))
except Exception: _ST={}
_CL={}
for _s,_m in GMETA.items():
    for _st in (_m.get("stations") or _ST.get(_s[:-5]) or []): _CL.setdefault(_st,[]).append(_s)
# Ling 1 Dec 17:18: events first, then things to do, then food, getting around, where to stay LAST
def _rank(sl):
    m=GMETA.get(sl,{}); t=(sl+" "+m.get("cat","")+" "+m.get("title","")).lower()
    if "christmas" in t: return 8   # Ling 30 Dec: Christmas is over, its guides go under everything but hotels
    if any(w in t for w in ("illumination","lights","festival","event","january","february","march","winter")): return 0
    if any(w in t for w in ("things to do","walk","day trip","temple","park","view","museum","falls","snow")): return 1
    if any(w in t for w in ("food","eat","ramen","market","depachika","breakfast","sweets","cake","chicken")): return 2
    if any(w in t for w in ("stay","hotel","room","ryokan","hostel","sleep","where to stay")): return 9
    return 4
for _st in _CL: _CL[_st].sort(key=_rank)
for _s,_m in GMETA.items():
    _blocks=""
    for _st in (_m.get("stations") or _ST.get(_s[:-5]) or [])[:2]:
        _others=[o for o in _CL.get(_st,[]) if o!=_s][:4]
        if not _others: continue
        _lis="".join(f'<li><a href="{o}"><b>{html.escape(GMETA[o]["title"])}</b><span>{html.escape(GMETA[o].get("card",GMETA[o].get("desc",""))[:110])}</span></a></li>' for o in _others)
        _lab=_st if any(w in _st for w in ("Airport","Station","Day trips")) else _st+" Station"
        _hd=_lab if _lab.startswith("Day trips") else "More around "+_lab
        _blocks+=f'<section class="wrap sec around" aria-label="{html.escape(_hd)}"><h2>{html.escape(_hd)}</h2><ul class="around-list">{_lis}</ul></section>'
    if _blocks:
        _h,_c,_b=pages[_s]
        _i=_b.find('<section class="wrap sec faq"')
        pages[_s]=(_h,_c,(_b[:_i]+_blocks+_b[_i:]) if _i>=0 else _b+_blocks)
# ---- KEEP READING (Ling, 1 Dec: "focus: can people read 3 pages?") — station chips under the quick answer + one photo "Next up" card mid-article + photo thumbs in "More around"
def _emo(sl):
    sl=sl.lower()
    for k,e in (("food","🍜"),("eat","🍜"),("local-market","🍢"),("depachika","🍡"),("food-hall","🍡"),("locker","🧳"),("luggage","🧳"),("exit","🚪"),("which","🚪"),("stay","🛏"),("hotel","🛏"),("room","🛏"),("christmas","🎄"),("market","🎄"),("day-trip","🚆"),("airport","✈️"),("to-","🚆")):
        if k in sl: return e
    return "📍"
def _short(t):
    t=re.split(r'[:?(]',t)[0].strip(); return t if len(t)<=34 else t[:32].rsplit(' ',1)[0]+'…'
def _thumb(m,w=400):
    h=str(m.get("hero",""));return h if h.startswith("http") else f'https://images.pexels.com/photos/{h}/pexels-photo-{h}.jpeg?auto=compress&cs=tinysrgb&w={w}'
_KR_CSS='<style>.kr-chips{display:flex;gap:8px;overflow-x:auto;max-width:calc(100vw - 40px);min-width:0;scrollbar-width:none;margin:14px 0 2px;padding-bottom:4px}.kr-chips::-webkit-scrollbar{display:none}.kr-chips a{flex:0 0 auto;background:#fff;border:2px solid #221D19;border-radius:999px;padding:7px 12px;font-weight:800;font-size:14px;color:#221D19;text-decoration:none;box-shadow:2px 2px 0 #221D19;white-space:nowrap}.kr-chips a.y{background:#FFD23F}.kr-lab{font-size:13px;font-weight:700;opacity:.7;margin:12px 0 0}.kr-next{display:flex;gap:12px;align-items:center;background:#fff;border:2px solid #221D19;border-radius:18px;padding:10px;margin:26px 0;text-decoration:none;color:#221D19;box-shadow:4px 4px 0 #F0806A}.kr-next img{width:96px;height:96px;object-fit:cover;border-radius:12px;flex:0 0 auto}.kr-next small{display:block;font-weight:800;color:#C9553E;font-size:12px;letter-spacing:.04em;text-transform:uppercase}.kr-next b{display:block;font-size:16px;line-height:1.3;margin:3px 0}.kr-next span{font-size:13px;opacity:.8}.around-list img{width:64px;height:64px;object-fit:cover;border-radius:10px;float:left;margin:0 12px 4px 0}.around-list li{overflow:hidden}</style>'
# ---- HOW TO BOOK boxes (Ling 5 Dec, research report: plain wording, links only where the page is about something people book ahead,
# placed after the first section, disclosure next to the links; Klook links are switched to tracked links by the Travelpayouts Drive script)
try: AFF={k:v for k,v in _json_aff.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"brain","aff-links.json"))).get("links",{}).items() if v.get("to")}
except Exception: AFF={}
_KS=lambda q:"https://www.klook.com/en-US/search/result/?query="+q.replace(" ","%20")
BOOK={
 "tokyo-night-walks.html":[("MAG8 rooftop ticket on Klook","The roof above Shibuya Crossing: ¥1,800 with one drink, cashless, last entry 21:30.","https://www.klook.com/en-US/activity/150840-crossing-view-rooftop-lounge-mag8-ticket/"),("Shibuya Sky ticket on Klook","A timed slot on the open roof 229 m above Shibuya; book about 30 minutes before sunset and stay into the night.","https://klook.tpx.lu/LPNifjyt"),("Tokyo Subway Ticket on Klook","24, 48 or 72 hours on every Tokyo Metro and Toei line, for two walks in one evening.","https://klook.tpx.lu/yEWKT8kX")],   # 1 Jan 2027 17:41 UPDATE NIGHTWALKS
 "osaka-night-owls.html":[("Osaka bar-hopping food tour on Klook","About 2.5 hours with an English-speaking guide: 12 dishes and 2 drinks, evening starts 17:30 or 18:30, small group.","https://www.klook.com/en-US/activity/149852-local-bar-hopping-food-tour-in-osaka/"),("Dotonbori river cruises on Klook","About 20 minutes under the neon and the Dotonbori bridges before the bars.","https://klook.tpx.lu/XQZMNB9c"),("Hotels in Osaka on Klook","Namba, Tenma or Kyobashi: sleep where you can walk home after the last train.","https://www.klook.com/destination/c29-osaka/3-hotel/")],   # 31 Dec 17:41 UPDATE NIGHT
 "tokyo-rainy-day-indoor-things-to-book.html":[("teamLab Planets timed tickets on Klook","Walk barefoot through water and light in Toyosu; no tickets at the door, open 8:00–22:00.","https://klook.tpx.lu/fE4JyQsL"),("Harry Potter Studio Tour Tokyo tickets on Klook","The real sets, costumes and the Hogwarts Express; allow 3–4 hours, entry at a set time.","https://klook.tpx.lu/cfSjbTB1"),("Sumida Aquarium tickets on Klook","Penguins and jellyfish under Tokyo Skytree, all indoors; about 1.5 hours.","https://klook.tpx.lu/QHE5XOPq"),("Spa LaQua admission on Klook","Hot-spring baths at Tokyo Dome City, open until 9:00 the next morning; no tattoos, no under-6s.","https://klook.tpx.lu/h7ehXVVe")],   # 25 Dec BK10 TOKYORAIN
 "tokyo-winter-evenings-to-book.html":[("Shibuya Sky ticket on Klook","A timed slot on the open roof 229 m above Shibuya; book about 30 minutes before sunset and stay into the night.","https://klook.tpx.lu/LPNifjyt"),("Tokyo Tower ticket on Klook (Top Deck Tour option)","Up to 250 m inside the tower at a booked time; last entry 22:15.","https://klook.tpx.lu/zbyyPD27"),("Yakatabune sukiyaki cruise on Klook","About 90 minutes on Tokyo Bay from Etchujima, sukiyaki and live shamisen.","https://klook.tpx.lu/0se9TE2d"),("Shinjuku food tour on Klook","About 3 hours, around 15 dishes at 4 local eateries with an English-speaking guide.","https://www.klook.com/en-US/activity/135817-tokyo-shinjuku-food-tour-13-dishes-and-4-local-eateries/")],   # 26 Dec BK11 TOKYONIGHT
 "tokyo-hands-on-experiences-to-book.html":[("Asakusa sushi class on Klook","About 2 hours in English a minute from Asakusa Station: nigiri with four kinds of fish and a roll, eaten as your lunch; ages 4-90.","https://klook.tpx.lu/81jxyIA7"),("Asakusa matcha class on Klook","One hour: whisk your own matcha with real tea tools, then drink it with Japanese sweets.","https://klook.tpx.lu/X9MYGfQH"),("Asakusa rickshaw ride on Klook","A private ride of 30 minutes to 2 hours from Kaminarimon with an English- or Japanese-speaking puller.","https://klook.tpx.lu/5Ijr99qV"),("Akihabara street go-kart on Klook","About an hour past Tokyo Station and Ginza; a valid licence or 1949-type IDP is required.","https://klook.tpx.lu/aV2FYNYr")],   # 31 Dec BK16 TOKYOCLASS
 "private-car-with-driver-japan-when-it-beats-a-tour-bus.html":[("Tokyo car with an English-speaking driver on Klook","5 or 10 hours from your Tokyo hotel to Mt Fuji, Hakone or Nikko; tolls and the first child seat included; cars for 6, 9 or 13.","https://klook.tpx.lu/q64Oe1BZ"),("Osaka car with a driver on Klook","A 10-hour day to Kyoto, Nara or Kobe in a car sized for 1 to 28 people; driver speaks Mandarin or Japanese with a translation device.","https://klook.tpx.lu/cANmC8C1"),("Sapporo car charter on Klook","Biei, Furano or Lake Toya between 06:00 and 20:00, in cars sized for your group and your luggage.","https://klook.tpx.lu/zzt79xmN")],   # 1 Jan 2027 BK17 DRIVER
 "osaka-winter-evenings-to-book.html":[("Umeda Sky observatory ticket on Klook","The open-air rooftop 173 m up; go about 30 minutes before sunset and stay into the night (last entry 22:00).","https://klook.tpx.lu/MO1IcfRw"),("Harukas 300 ticket on Klook","Osaka's highest deck, about 300 m up; skip the same-day counter on 16F (last entry 21:30).","https://klook.tpx.lu/Sz9EZgUw"),("Dotonbori river cruises on Klook","About 20 minutes under the neon and nine bridges of Dotonbori.","https://klook.tpx.lu/XQZMNB9c"),("Kaiyukan tickets on Klook","The aquarium switches to its night lighting from 17:00; closed 13–14 Jan 2027.","https://klook.tpx.lu/wt64QsrT")],   # 27 Dec BK12 OSAKANIGHT
 "hakodate-winter-things-to-book.html":[("Goryokaku Tower ticket on Klook","See the star-shaped fort whole from the deck, snow in the moat; open 9:00-18:00, keep your GTK booking number.","https://www.klook.com/en-US/activity/45064-goryokaku-tower-ticket-hokkaido/"),("Mt Hakodate night-view bus tour on Klook","About 2.5 hours with a Japanese-speaking guide, for the night view without the trams.","https://www.klook.com/en-US/activity/23077-mt-hakodate-night-view-sightseeing-bus-hokkaido/"),("Morning market private food walk on Klook","1.5 hours with an English-speaking local, food and drink up to 3,000 yen included, 2-6 people.","https://www.klook.com/en-US/activity/224036-hakodate-morning-market-1-5-hour-private-food-tour/"),("2-day Lake Toya + Hakodate tour from Sapporo on Klook","Lake Toya, Showa Shinzan and Hell Valley on the way, the night view, the market next morning; hotel not included.","https://www.klook.com/en-US/activity/198570-2days-sapporo-hakodate-no-hotel-lakes-volcanoes-night-views-seafood/")],   # 29 Dec BK14 HAKODATEWINTER
 "noboribetsu-lake-toya-winter-things-to-book.html":[("Noboribetsu + Lake Toya day tour from Sapporo on Klook","About 10 hours: Hell Valley, 100 minutes at Showa Shinzan (Usuzan Ropeway or Bear Ranch), the Lake Toya viewpoint and a snow park.","https://klook.tpx.lu/qxxaLJV2"),("Noboribetsu Marine Park Nixe ticket on Klook","The castle aquarium 5 minutes from JR Noboribetsu; penguin parade 11:00 and 14:15 until 31 March.","https://klook.tpx.lu/p0erHqYs"),("Noboribetsu Bear Park ticket on Klook","Ropeway included; winter tickets 9:30-15:50.","https://www.klook.com/en-US/activity/38936-noboribetsu-bear-park-ticket/"),("Ice Festival + Lake Toya + Hell Valley day on Klook","For 30 January to 23 February 2027: the blue ice halls at Lake Shikotsu, the Toya viewpoint and Hell Valley.","https://www.klook.com/en-US/activity/176544-lake-shikotsu-ice-festival-lake-toya-snow-world-toya-day-tour/")],   # 30 Dec BK15 TOYA
 "kyoto-winter-experiences-to-book.html":[("Hozugawa river boat ticket on Klook","Two hours down the Hozu gorge from Kameoka to Arashiyama on an open wooden boat; winter boats 10:00, 11:30, 13:00, 14:30.","https://klook.tpx.lu/dxGpTtAq"),("Kimono rental at Yumeyakata Gojo on Klook","A day in kimono up the lanes to Kiyomizu-dera; winter shawls, capes and boots to rent, back by 17:30.","https://klook.tpx.lu/ehHgahS6"),("Uji matcha experiences on Klook","Grind matcha on a stone mill at Chazuna, whisk it and drink it, with the tea museum.","https://klook.tpx.lu/ePmbAedk"),("Fushimi sake walks on Klook","Brewery streets, the canal and the season's sake with a guide.","https://klook.tpx.lu/jwkrV2pF")],   # 28 Dec BK13 KYOTOWINTER
 "tokyo-snow-day-trips-to-book.html":[("Karuizawa Prince 1-day lift ticket on Klook","Bullet train to Karuizawa, then about 10 minutes on foot from the South Exit; primary-school kids ride free.","https://www.klook.com/en-US/activity/82221-1-day-join-skiing-nagano/"),("Yeti snow day from Shinjuku on Klook","Sledding, a 2-hour first lesson or a ski pass at the foot of Mt Fuji, with the round-trip bus.","https://www.klook.com/en-US/activity/101175-fujiyama-snow-resort-yeti-skiing-day-tour-tokyo/"),("Fujiten snow play + Oishi Park tour on Klook","Ski, board or sled on Fuji's north side, then Fuji across Lake Kawaguchi; about 11 hours.","https://www.klook.com/en-US/activity/181777-with-mt-fuji-view-snow-fun-at-fujiten-oishi-park-sightseeing-tou/"),("GALA Yuzawa lift ticket on Klook","The Shinkansen stops inside the ski centre; book once the slopes are open.","https://www.klook.com/en-US/activity/99585-everyone-beginners-experts-adults-children-enjoy-playing-snow/")],   # 23 Dec BK08 SNOWTOKYO
 "kusatsu-onsen-from-tokyo-bus-or-train.html":[("Kusakaru bus Karuizawa ↔ Kusatsu Onsen on Klook","One-way ticket booked in English; get off and on at stops such as Shiraito Falls on the way; if a bus is full, take the next one.","https://www.klook.com/en-US/activity/218795-kusakaru-kotsu-karuizawa-kusatsu-onsen-route-bus-one-way-ticket/")],   # 22 Dec KUSATSU
 "kinosaki-onsen-from-osaka-winter-crab.html":[("Kounotori train tickets Osaka ↔ Kinosaki Onsen on Klook","Reserved seats as a QR code, booked in English; check whether your train leaves from Osaka or Shin-Osaka.","https://klook.tpx.lu/IXYD8ovE"),("Kinosaki Onsen crab lunch day tour on Klook","07:30 to 18:45 from Osaka, tagged Kasumi crab lunch in Hamasaka plus 1 h 20 in Kinosaki; Japanese-speaking guide, bath tickets extra.","https://www.klook.com/en-US/activity/228410-osaka-kinosaki-onsen-full-day-tour-with-kasumi-crab-meal/")],   # 21 Dec KINOSAKI
 "hokkaido-winter-tours-to-book-beyond-sapporo.html":[("Icebreaker at sunset + Sounkyo ice falls day tour on Klook","About 12½ hours from Sapporo; cruise and festival entry included, bring lunch and your passport number.","https://www.klook.com/en-US/activity/170418-magic-sunset-cruise-on-garinko-go-sounkyo-ice-festival-day-tour/"),("Asahiyama Zoo + Abashiri icebreaker 2-day tour on Klook","Hotel night in Abashiri, the Aurora cruise and the prison museum included; from 20 January 2027.","https://www.klook.com/en-US/activity/231936-abashiri-icebreaker-asahiyama-zoo-multi-day-tour/"),("Blue Pond + Ningle Terrace light-up tour on Klook","From Sapporo 10:30, back about 21:30; running from 21 December 2026.","https://www.klook.com/en-US/activity/210810-sapporo-biei-shirogane-blue-pond-winter-illumination-tour/"),("Lake Shikotsu Ice Festival half-day tour on Klook","15:00 from Sapporo, back about 20:00, festival entry included.","https://www.klook.com/en-US/activity/136930-lake-shikotsu-illumination-and-ice-festival-half-day-from-sapporo/")],   # 20 Dec BK03
 "sapporo-winter-activities-to-book.html":[("Snowmobile ride with Sapporo hotel pick-up on Klook","60 or 90 minutes, gear for adults included; book at least two snowmobiles.","https://www.klook.com/en-US/activity/8173-sapporo-snowmobile-land-hokkaido/"),("Ishikari coast snowshoe walk on Klook","Private group of 2-6, hotel pick-up at 9:00, onigiri picnic, back at 14:00.","https://www.klook.com/en-US/activity/137482-winter-coastal-scenic-snowshoeing-experience/"),("Ice fishing half-day with tempura on Klook","Lake Shinotsu, pick-up in Sapporo, rods, boots and warm wear lent.","https://www.klook.com/en-US/activity/184104-half-day-smelt-fishing-experience-with-sapporo-transfer/"),("Kiroro bus + 6-hour lift pass on Klook","7:00 from Sapporo Station, Fast Track on the gondola before it opens.","https://www.klook.com/en-US/activity/103774-6-hour-join-kiroro-ski-resort-lift-pass-round-trip-shuttle-sapporo-hokkaido/")],   # 20 Dec BK04
 "osaka-kyoto-winter-day-trips-to-book.html":[("Amanohashidate + Ine boathouses day tour on Klook","From Osaka or Kyoto, 08:00 to about 18:00; pick a package with the lift and boat tickets if you don't want to buy them on the day.","https://www.klook.com/en-US/activity/146607-amanohashidate-funaya-ine-bay-beautiful-scenery-tour-osaka-kyoto/"),("Kinosaki Onsen crab lunch day on Klook","07:30 to 18:45 from Osaka, Kasumi crab course included; Japanese-speaking guide.","https://www.klook.com/en-US/activity/228410-osaka-kinosaki-onsen-full-day-tour-with-kasumi-crab-meal/"),("Himeji Castle + Arima Onsen + Mt Rokko tour on Klook","From Namba, 07:50 to 18:30; castle ticket not included, and the castle is closed 29-30 December.","https://www.klook.com/en-US/activity/94348-himeji-castle-arima-onse-mt-rokko-day-tour-osaka/"),("Nara + Uji day tour on Klook","Choose the English-guide package; Uji sightseeing or a hot spring in the afternoon.","https://www.klook.com/en-US/activity/89617-nara-uji-day-tour-osaka/")],   # 20 Dec BK02
 "japan-tax-free-refund-at-the-airport.html":[("Japan eSIM on Klook","Refund apps and Visit Japan Web need data in the departure lobby; an eSIM means you aren't hunting for Wi-Fi with a queue behind you.",_KS("japan esim")),("Narita airport transfers on Klook","A fixed pick-up time to the airport, so the extra 30 minutes for the kiosk is built in.",_KS("narita airport transfer")),("Haneda airport transfers on Klook","The same for Haneda, handy with big shopping bags.",_KS("haneda airport transfer"))],
 "hokkaido-what-changed-this-winter.html":[("Sapporo-Furano Area Pass on Klook","Four days of JR trains, express seats and the airport train included. Worth it if you do Asahikawa or Furano by train.",_KS("sapporo furano area pass")),("Winter day tours from Sapporo on Klook","A bus seat instead of a train booking, for the zoo, Biei or Lake Toya.",_KS("sapporo winter day tour")),("Hotels in Sapporo on Klook","Check whether the accommodation tax is already in the price.",_KS("sapporo hotel"))],
 "hokkaido-winter-festivals-2027.html":[("Asahiyama Zoo winter day tour from Sapporo on Klook","For the Asahikawa day: the zoo plus Ningle Terrace or the Blue Pond, with the driving done. Pick the route.","https://www.klook.com/en-US/activity/111119-shikisai-hill-shirogane-blue-pond-farm-tomita-tour-from-sapporo/"),("Icebreaker + Sounkyo ice festival day tour on Klook","About 12.5 hours from Sapporo with the boat included; ice isn't promised and lunch isn't included.","https://www.klook.com/en-US/activity/170418-magic-sunset-cruise-on-garinko-go-sounkyo-ice-festival-day-tour/"),("Shikotsu Ice Festival tours on Klook","A seat from Sapporo with the return included, so you can stay for the lights.",_KS("shikotsu ice festival")),("Hotels in Asahikawa on Klook","For festival week, when Sapporo is full.",_KS("asahikawa hotel"))],
 "sapporo-soup-curry-how-to-order.html":[("Sapporo food tour on Klook","An English-speaking guide orders with you the first time, then you know how it works.",_KS("sapporo food tour")),("Hotels near Susukino on Klook","Garaku and Suage+ are both within walking distance.",_KS("susukino hotel")),("Japan eSIM on Klook","Check the shop's notice that morning and find the new address on the map.",_KS("japan esim"))],
 "sapporo-odori-beer-garden-summer.html":[("Sapporo Beer Garden buffet on Klook","The year-round one: all-you-can-eat grilled lamb, some plans with free-flow beer, and a table you can book whatever the month.","https://klook.tpx.lu/bNJYHrEh"),("Sapporo bar hopping food tour on Klook","A guided evening around the bars, for after the beer garden shuts at 21:00 or if you miss the dates.","https://www.klook.com/en-US/activity/94038-sapporo-join-half-day-food-tour-bar-hopping/"),("Furano, Biei and Blue Pond day tour from Sapporo on Klook","The lavender and flower fields, for the other half of a July trip.","https://www.klook.com/en-US/activity/89271-furano-biei-blue-pond-shikisai-no-oka-one-day-tour-sapporo/"),("Hotels near Odori on Klook","Walk home afterwards instead of catching the subway.",_KS("odori sapporo hotel"))],
 "tokyo-night-sakura-illuminations.html":[("Tokyo Subway Ticket on Klook","24, 48 or 72 hours of Tokyo Metro and Toei lines: Naka-Meguro, Kudanshita and Roppongi are all on it, so one evening of three light-ups is covered.",_KS("tokyo subway ticket")),("Tokyo cherry blossom tours on Klook","An evening walk or river cruise, if you'd rather someone else plans the route.",_KS("tokyo cherry blossom night")),("Hotels in Roppongi on Klook","Close to the light-up that stays on the latest.",_KS("roppongi hotel"))],
 "hokkaido-in-summer-june-july-or-august.html":[("Furano, Biei and Blue Pond day tour from Sapporo on Klook","For July and August: Farm Tomita in lavender season, the Shikisai-no-Oka flower hills and the Blue Pond in about 10 hours. Needs 6 people to run.","https://www.klook.com/en-US/activity/89271-furano-biei-blue-pond-shikisai-no-oka-one-day-tour-sapporo/"),("Hotels at Lake Toya on Klook","The fireworks end after 21:00, so a night by the lake makes sense.",_KS("lake toya hotel")),("Hokkaido rail passes on Klook","Worth pricing if you do Furano and Lake Toya by train in one trip.",_KS("hokkaido rail pass")),("Hotels in Sapporo on Klook","The base for all three months; Odori is next to the festivals.",_KS("sapporo hotel"))],
 "furano-lavender-biei-blue-pond-from-sapporo.html":[("Furano, Biei and Blue Pond day tour from Sapporo on Klook","About 10 hours with Farm Tomita in lavender season, Shikisai-no-Oka and the Blue Pond; 4.8 stars from 1,200 reviews, needs 6 people to run.","https://www.klook.com/en-US/activity/89271-furano-biei-blue-pond-shikisai-no-oka-one-day-tour-sapporo/"),("Hokkaido rail passes on Klook","The 4-day Sapporo-Furano Area Pass covers the direct summer train, seat included.",_KS("hokkaido rail pass")),("Hotels in Furano on Klook","One night puts you at the field at 8:30, before the day tours from Sapporo.",_KS("furano hotel")),("Japan eSIM on Klook","Check the bloom report and the trains on the day.",_KS("japan esim"))],
 "how-many-days-in-tokyo-winter.html":[("Mt Fuji + Lake Kawaguchiko day tours from Tokyo on Klook","For day 5 of the plan without working out trains and buses; pick one with free cancellation so you can move it to a clear day.",_KS("mt fuji day tour")),("Hakone Freepass on Klook","For the 7-day plan's Hakone night: trains, ropeway, boats and buses on one ticket (the Romancecar seat is extra).",_KS("hakone freepass")),("Tokyo Subway Ticket on Klook","24, 48 or 72 hours of Tokyo Metro and Toei lines for the city days.",_KS("tokyo subway ticket")),("Hotels in Shinjuku on Klook","The 5-day base: Fuji trains, Kawaguchiko buses and the Romancecar all leave from Shinjuku.",_KS("shinjuku hotel"))],
 "how-many-days-in-kyoto-winter.html":[("Nara day tours from Kyoto on Klook","For day 3 if you'd rather not plan it; check whether temple entry is included.",_KS("nara day tour kyoto")),("Arashiyama tours on Klook","For day 2: the bamboo grove and Tenryu-ji with a guide, if you'd like the history explained.",_KS("arashiyama tour")),("Uji matcha experiences on Klook","For the 4-day plan: a tea-making session in Uji after Byodoin.",_KS("uji matcha")),("Hotels near Kyoto Station on Klook","The base for every plan: Inari, Arashiyama, Nara and Uji are all direct on JR.",_KS("kyoto station hotel"))],
 "how-many-days-in-osaka-winter.html":[("Nara day tours from Osaka on Klook","For day 4 if you'd rather not plan it; check whether temple entry is included.",_KS("nara day tour osaka")),("Himeji Castle tickets on Klook","For day 5 of the 6-day plan: the castle is ¥2,500 for visitors since March 2026.",_KS("himeji castle")),("Kobe day tours on Klook","Kobe and Arima on one booking, for day 6.",_KS("kobe day tour")),("Hotels in Umeda on Klook","The 4- and 6-day base: Kyoto, Kobe and Himeji trains all leave from Osaka Station.",_KS("umeda hotel"))],
 "hokkaido-winter-3-5-or-7-days.html":[("Asahiyama Zoo winter day tour from Sapporo on Klook","The penguin walk plus Ningle Terrace or the Blue Pond, so two of the 5-day plan's trips fit in one day. Pick the route.","https://www.klook.com/en-US/activity/111119-shikisai-hill-shirogane-blue-pond-farm-tomita-tour-from-sapporo/"),("Hokkaido rail passes on Klook","Pays from the 5-day plan, not for three days.",_KS("hokkaido rail pass")),("Niseko shuttle bus on Klook","For the ski-first week: a reserved seat straight from the airport.","https://www.klook.com/en-US/activity/82391-niseko-ski-resort-shuttle-bus/"),("Hotels in Sapporo on Klook","One base near Sapporo Station or Odori for the whole trip.",_KS("sapporo hotel"))],
 "climb-mt-fuji-from-tokyo-gate-hut-gear.html":[("Mt Fuji climbing tours from Tokyo on Klook","The bus, a mountain hut bed and a guide in one booking; the ¥4,000 trail fee is usually extra. New summer dates appear in spring.",_KS("mt fuji climbing tour")),("Mt Fuji day tours from Tokyo on Klook","The view without the climb, all year.","https://www.klook.com/en-US/activity/93901-mtfuji-one-day-tour-tokyo/"),("Hotels at Lake Kawaguchi on Klook","A night near the mountain before or after the climb, about an hour by bus from the 5th Station.",_KS("kawaguchiko hotel"))],
 "cherry-blossom-japan-quiet-spots-no-crowds.html":[("Kimono rental in Kyoto on Klook","Kyoto Gyoen's wide paths are easy to walk in a kimono, and there's room for photos.",_KS("kyoto kimono rental")),("Hotels in Kyoto on Klook","Blossom weeks sell out first; near the Karasuma subway you're minutes from Kyoto Gyoen.",_KS("kyoto hotel")),("Japan eSIM on Klook","For checking the bloom map on the morning you go.",_KS("japan esim"))],
 "shirakawa-go-light-up-2027.html":[("Shirakawa-go + Takayama day tour from Nagoya on Klook","About 10 hours with the driving done; some routes stop at the observation deck, so compare the options.","https://www.klook.com/en-US/activity/200465-shirakawa-go-day-tour-optional-access-to-the-observation-deck/"),("Shirakawa-go light-up tours from Nagoya on Klook","For 11, 17, 24 or 31 January only; they need the village's event ticket, so check that it's included.",_KS("shirakawa-go light up")),("Hotels in Takayama on Klook","A night in Takayama puts you 50 minutes from the village by bus.",_KS("takayama hotel"))],
 "japan-rail-pass-when-it-pays.html":[("Shinkansen tickets on Klook","Single tickets in English, for the trips where the pass doesn't pay.",_KS("shinkansen ticket")),("Kansai-Hiroshima Area Pass on Klook","5 days for ¥17,000: Himeji, Hiroshima and the Miyajima ferry in one pass.",_KS("kansai hiroshima area pass")),("Hokkaido rail passes on Klook","The 4-day Sapporo-Furano pass is ¥1,000 less bought before you arrive.",_KS("hokkaido rail pass"))],
 "tokyo-to-sapporo-plane-or-train.html":[("Hokkaido rail passes on Klook","The 4-day Sapporo-Furano pass includes the airport train both ways.",_KS("hokkaido rail pass")),("Private airport van on Klook","For a group with ski bags: New Chitose to your hotel door, no suitcases through the snow.","https://www.klook.com/en-US/airport-transfers/service/cts-new-chitose-airport/"),("Hotels in Sapporo on Klook","One base near Sapporo Station or Odori for the whole trip.",_KS("sapporo hotel"))],
 "tokyo-in-february-2027.html":[("Kawazu cherry blossom day tours from Tokyo on Klook","The pink trees by the sea, 6 February to 7 March: the coach handles the 2 h 40 each way.",_KS("kawazu cherry blossom")),("Tokyo Subway Ticket on Klook","24, 48 or 72 hours of Tokyo Metro and Toei lines, for a day with two or three plum spots.",_KS("tokyo subway ticket")),("Hotels in Tokyo on Klook","The 23rd is a holiday and the marathon is on 7 March, so fix those nights first.",_KS("tokyo hotel"))],
 "yoshino-and-nara-park-cherry-blossom.html":[("Yoshino cherry blossom day tours on Klook","A coach from Osaka or Kyoto in season, if you'd rather not plan the trains and buses.",_KS("yoshino cherry blossom")),("Kintetsu Rail Pass on Klook","Two days on the Kintetsu lines to Yoshino and Nara, with the buses around Nara Park.",_KS("kintetsu rail pass")),("Hotels in Nara on Klook","Wake up near the park, before the day trips arrive.",_KS("nara hotel"))],
 "tokyo-in-january-2027.html":[("Sumo shows and stable visits in Tokyo on Klook","The January tournament is sold out except resale; a show or a morning practice visit is the bookable way to see wrestlers close up.",_KS("tokyo sumo")),("Mt Fuji day tours from Tokyo on Klook","January has more sun than any other month in Tokyo; a day tour does the driving.",_KS("mt fuji day tour")),("Hotels in Tokyo on Klook","9–11 January is a holiday weekend and the sumo starts on the 10th, so fix those nights first.",_KS("tokyo hotel"))],
 "osaka-in-february-2027.html":[("Osaka Castle Illuminage ticket on Klook","Until 14 February: the gate sells same-day tickets for cash only, so a QR code saves that stop.","https://www.klook.com/activity/98072-osaka-castle-illuminage/"),("Mt Rokko snow + Arima Onsen day trip on Klook","Snow from Osaka without the train, bus and cable car changes, and a hot spring after.","https://www.klook.com/en-US/activity/177190-from-osaka-ski-snow-play-at-mt-rokko-arima-onsen-one-day-tour/"),("Hotels in Osaka on Klook","The marathon is on 28 February and the 6th starts Lunar New Year, so fix those nights first.",_KS("osaka hotel"))],
 "osaka-in-january-2027.html":[("Mt Rokko snow + Arima Onsen day trip on Klook","The easy way to snow from Osaka: the train, bus and cable car changes are done for you, with a hot spring after.","https://www.klook.com/en-US/activity/177190-from-osaka-ski-snow-play-at-mt-rokko-arima-onsen-one-day-tour/"),("Osaka food tour, 12 dishes + 2 drinks, on Klook","A warm evening indoors; small group, 12:00 or 17:30.","https://www.klook.com/en-US/activity/149852-local-bar-hopping-food-tour-in-osaka/"),("Hotels in Osaka on Klook","9–11 January is a holiday weekend and the festival, so fix that one first.",_KS("osaka hotel"))],
 "namba-station-to-kyoto-station.html":[("ICOCA card on Klook","Works on the subway, JR, Hankyu and Keihan, so either route is just a tap.",_KS("ICOCA")),("Kyoto day tours from Osaka on Klook","If you'd rather not change trains: a coach does the far-apart sights in one day.",_KS("kyoto day tour from osaka")),("Japan eSIM on Klook","Check the next Special Rapid while you walk between the gates.",_KS("japan esim"))],
 "mt-fuji-lake-kawaguchi-one-day-from-tokyo.html":[("Mt Fuji day tour from Tokyo on Klook","Usually the red pagoda, Oishi Park and Oshino Hakkai with the driving done; meets at Tokyo or Shinjuku Station.","https://www.klook.com/en-US/activity/93901-mtfuji-one-day-tour-tokyo/"),("Mt Fuji Panoramic Ropeway on Klook","The return ticket ahead, if you swap the lake park for the ropeway.","https://www.klook.com/activity/89462-mt-fuji-panoramic-ropeway-round-trip-ticket-yamanashi/"),("Hotels in Kawaguchiko on Klook","One night gives you a second morning if Fuji hides.",_KS("kawaguchiko hotel")),("Japan eSIM on Klook","Check the live Fuji cameras from the train.",_KS("japan esim"))],
 "new-chitose-airport-before-your-flight-home.html":[("Private airport van on Klook","For a group with big bags: hotel door to airport, no suitcases through the snow. Enter people AND cases.","https://www.klook.com/en-US/airport-transfers/service/cts-new-chitose-airport/"),("Hotels near New Chitose Airport on Klook","For an early winter flight, a bed close to the terminal beats the first train.",_KS("new chitose airport hotel")),("Lake Shikotsu tours on Klook","If you have a whole last day: the lake is under an hour from the airport.",_KS("lake shikotsu"))],
 "japan-cherry-blossom-2027-when-and-where.html":[("Japan eSIM on Klook","Data from the airport, for checking the bloom forecasts and park notices each morning.",_KS("japan esim")),("Shinkansen tickets on Klook","Tokyo first, Kyoto and Osaka next: the bullet train between them, booked in English.",_KS("shinkansen ticket"))],
 "tokyo-cherry-blossom-spots-by-station.html":[("Tokyo Subway Ticket on Klook","24, 48 or 72 hours of Tokyo Metro and Toei lines: Kudanshita, Naka-Meguro, Shinjuku-Gyoemmae and Asakusa on one pass.",_KS("tokyo subway ticket")),("Tokyo cherry blossom tours on Klook","A guided hanami walk or river cruise, if you'd rather someone else plans the route.",_KS("tokyo cherry blossom"))],
 "osaka-cherry-blossom-spots-by-station.html":[("Osaka Amazing Pass on Klook","A day of unlimited subway rides: Tenmabashi for the river and the Mint, Tanimachi 4-chome for the castle.",_KS("osaka amazing pass")),("Osaka cherry blossom cruises and tours on Klook","See the Okawa riverside trees from the water, if you'd rather not walk the crowded banks.",_KS("osaka cherry blossom"))],
 "kawazu-zakura-early-cherry-blossom-february.html":[("Kawazu cherry blossom day tours on Klook","Coach from Tokyo and back with festival time built in, no seat reservations to juggle.",_KS("kawazu cherry blossom")),("Japan eSIM on Klook","Data on the train for checking the festival's bloom report on the morning you go.",_KS("japan esim"))],
 "hokkaido-cherry-blossom-may-goryokaku-matsumae.html":[("Hokkaido Rail Pass on Klook","Sapporo to Hakodate on the Hokuto and back; price it against single tickets first.",_KS("hokkaido rail pass")),("Hakodate tours on Klook","A guided day around Hakodate, if you'd rather not plan the trams and the tower yourself.",_KS("hakodate tour"))],
 "kyoto-cherry-blossom-spots-by-station.html":[("Kyoto Subway & Bus 1-Day Pass on Klook","The Tozai Line to Keage in the morning and the bus to Maruyama at night on one ticket.",_KS("kyoto subway bus pass")),("Kyoto cherry blossom tours on Klook","A guided sakura walk through Higashiyama, if you want the history with the blossom.",_KS("kyoto cherry blossom"))],
 "otaru-snow-light-path-2027.html":[("Otaru tours from Sapporo on Klook","Transport to Otaru sorted on a snowy day; check the return time leaves you the candles after 17:00.",_KS("otaru tour from sapporo")),("Japan eSIM on Klook","Train times and the map on your phone while you walk the venues after dark.",_KS("japan esim"))],
 "shibuya-sky-tickets-sunset.html":[("Shibuya Sky tickets on Klook","A timed slot booked in English, paid in your currency; compare with the official price before you buy.","https://www.klook.com/activity/70672-shibuya-sky-tokyo/"),("Tokyo Subway Ticket on Klook","24, 48 or 72 hours of Tokyo Metro and Toei lines, handy if Shibuya is one of several stops that day.",_KS("tokyo subway ticket"))],
 "abashiri-drift-ice-cruise-aurora.html":[("Aurora icebreaker cruise on Klook","The one-hour Abashiri drift-ice cruise booked in English; check its cancellation terms against the official free-until-the-night-before rule.","https://www.klook.com/activity/154593-hokkaido-shiretoko-sightseeing-cruise-aurora/"),("Hokkaido rail passes on Klook","Worth pricing if Abashiri is one stop on a longer Hokkaido loop: the Okhotsk is about 5 h 20 and ¥10,870 each way.",_KS("hokkaido rail pass")),("Icebreaker + Sounkyo ice festival day tour on Klook","One day from Sapporo, about 12.5 hours: the Garinko icebreaker at Mombetsu, then the ice festival. Lunch isn't included.","https://www.klook.com/en-US/activity/170418-magic-sunset-cruise-on-garinko-go-sounkyo-ice-festival-day-tour/"),("Aurora + Asahiyama Zoo 2-day tour on Klook","From Sapporo with a night in between, so there's no rush back.","https://www.klook.com/en-US/activity/231936-abashiri-icebreaker-asahiyama-zoo-multi-day-tour/")],
 "meiji-jingu-harajuku-hours-how-long.html":[("Tokyo Subway Ticket on Klook","Covers Meiji-jingumae and the rest of the Metro for 24–72 hours, handy for a Harajuku–Shibuya–Shinjuku day.",_KS("tokyo subway ticket")),("Harajuku and Meiji Jingu tours on Klook","A guide for the shrine, Takeshita Street and Omotesando if you'd like the stories behind them.",_KS("meiji jingu harajuku tour"))],
 "ginkakuji-philosophers-path-winter.html":[("Kyoto Subway & Bus 1-Day Pass on Klook","The subway to Keage and the bus back from Ginkaku-ji on one ticket, EX100 included.",_KS("kyoto subway bus pass")),("Kyoto walking tours on Klook","Ginkaku-ji and the Philosopher's Path with a guide, for the history of the gardens.",_KS("kyoto philosopher's path tour"))],
 "nijo-castle-kyoto-hours-tickets.html":[("Kyoto Subway & Bus 1-Day Pass on Klook","Covers the subway to Nijojo-mae and, used on the day, takes ¥100 off the castle ticket.",_KS("kyoto subway bus pass")),("Kyoto day tours on Klook","Nijo Castle with other central Kyoto sights and a guide, if you'd like the stories behind the paintings.",_KS("kyoto day tour nijo castle"))],
 "hakodate-morning-market-breakfast.html":[("Hakodate day tours on Klook","The market, Goryokaku and the Mount Hakodate night view in one day with transport sorted.",_KS("hakodate tour")),("Hokkaido rail passes on Klook","Worth pricing if Hakodate is one stop on a loop with Sapporo; for one return trip, normal tickets are simpler.",_KS("hokkaido rail pass")),("Japan eSIM on Klook","Check the squid price on the market's Facebook page and the tram times as you go.",_KS("japan esim"))],
 "sapporo-beer-museum-and-beer-garden.html":[("Sapporo Beer Garden buffet on Klook","All-you-can-eat Genghis Khan lamb next to the museum, some plans with crab and free-flow beer; a booked table saves queuing at dinner time.","https://klook.tpx.lu/bNJYHrEh"),("Sapporo Beer Museum tours on Klook","The museum with transport and other Sapporo stops, if you'd rather not take buses after a few beers.",_KS("sapporo beer museum")),("Sapporo city tours on Klook","A day of Sapporo sights with a guide, for a first trip in the snow.",_KS("sapporo tour")),("Japan eSIM on Klook","Find bus 188's stop and your table booking on the move.",_KS("japan esim"))],
 "noboribetsu-onsen-from-sapporo-day-trip-or-night.html":[("Noboribetsu day tours from Sapporo on Klook","Hell Valley and usually Lake Toya in one day with the transport handled, for a day without train and bus changes.",_KS("noboribetsu day tour")),("Hokkaido rail passes on Klook","Worth it only if your trains add up: the Sapporo-Noboribetsu Area Pass also covers the airport and Otaru.",_KS("hokkaido rail pass")),("Japan eSIM on Klook","Book the Onsen-go online and check bus times from the onsen town.",_KS("japan esim"))],
 "nishiki-market-kyoto-hours-what-to-eat.html":[("Nishiki Market food tours on Klook","A guide walks the lane, orders for you and tells the stories behind each stall.",_KS("nishiki market food tour")),("Kyoto Subway & Bus 1-Day Pass on Klook","Shijo for Nishiki, then buses on to Kiyomizu-dera or Gion; it pays from about the 4th or 5th ride.",_KS("kyoto subway bus pass")),("Japan eSIM on Klook","Check each stall's closing day on the move: they differ.",_KS("japan esim"))],
 "tokyo-skytree-or-tokyo-tower.html":[("Tokyo Skytree tickets on Klook","Pick your date in English before you go; skips the ¥500 on-site surcharge, like the official site.",_KS("tokyo skytree ticket")),("Tokyo Tower tickets on Klook","Main Deck or Top Deck Tour; the Main Deck costs the same at the counter, so this is about convenience.",_KS("tokyo tower ticket")),("Tokyo Subway Ticket on Klook","Oshiage and Akabanebashi are both on the subway; useful if you're riding all day.",_KS("tokyo subway ticket"))],
 "kinkakuji-from-kyoto-station.html":[("Kyoto Subway & Bus 1-Day Pass on Klook","Covers the subway to Kitaoji, bus 204/205 and bus 59 to Ryoan-ji; it pays from about the 4th or 5th ride.",_KS("kyoto subway bus pass")),("Kyoto day tours on Klook","Kinkaku-ji with Arashiyama or Fushimi Inari and the transport arranged.",_KS("kinkakuji tour")),("Japan eSIM on Klook","Check the temple's live camera for snow before you set off.",_KS("japan esim"))],
 "sapporo-half-day-winter-ski-jump-sleigh-skiing.html":[("Mt. Moiwa Ropeway ticket on Klook","A fourth half day: go up at dusk for the night view, then back down for dinner.","https://www.klook.com/activity/99611-mt-moiwa-ropeway/"),("Otaru + snow park day tour on Klook","If you find a whole free day: snow play, Otaru and the cookie factory, 10 hours; needs 4+ people to run.","https://www.klook.com/en-US/activity/135910-otaru-canal-shiroi-koibito-park-bibai-snowland-tour-from-sapporo/"),("Hotels in Sapporo on Klook","All three places start from the subway, so stay near Sapporo Station, Odori or Susukino.",_KS("sapporo hotel"))],
 "mount-moiwa-ropeway-night-view.html":[("Mt. Moiwa Ropeway ticket on Klook","The ropeway and mini cable car ticket sorted before you get on the tram; on a quiet weekday the window at the base station is just as quick.","https://www.klook.com/activity/99611-mt-moiwa-ropeway/"),("Sapporo night tours on Klook","A guided evening with the transport arranged, if you'd rather not time the tram, shuttle and queues yourself.",_KS("sapporo night view tour")),("Japan eSIM on Klook","Check the summit live camera and the last tram on your phone.",_KS("japan esim"))],
 "teamlab-planets-or-borderless.html":[("teamLab Planets tickets on Klook","A timed slot at Planets in English; there are no door sales.",_KS("teamlab planets")),("teamLab Borderless tickets on Klook","A timed slot at Azabudai Hills; weekend slots go first.",_KS("teamlab borderless")),("Tokyo Subway Ticket on Klook","Worth it if you're doing both museums and more in a day of subway rides.",_KS("tokyo subway ticket"))],
 "kiyomizu-dera-from-kyoto-station.html":[("Kyoto Subway & Bus 1-Day Pass on Klook","Covers the 206, the 100 and the weekend EX100; it only pays from about the 5th ride.",_KS("kyoto subway bus pass")),("Kyoto walking tours on Klook","Kiyomizu-dera, the slopes and Gion with a guide, if you'd like the stories as well as the views.",_KS("kiyomizu dera tour")),("Kimono rental in Kyoto on Klook","Higashiyama is where most visitors wear one; book a slot near Kiyomizu-dera.",_KS("kimono rental kyoto"))],
 "daimaru-sapporo-food-hall.html":[("Sapporo food tours on Klook","A local guide orders with you at the markets and ramen counters a food hall only hints at.",_KS("sapporo food tour")),("Hotels near Sapporo Station on Klook","Stay within a few minutes of Daimaru and the Thursday sushi is a hotel-room dinner.",_KS("sapporo station hotel"))],   # 19 Dec, DAIMARU Reel
 "sapporo-station-to-jozankei-onsen-bus.html":[("Jozankei day trips on Klook","If you'd rather not book buses at all: day tours from Sapporo with the onsen included and the ride back sorted.",_KS("jozankei")),("Jozankei ryokan on Klook","Sleep by the river and skip the last-bus question altogether.",_KS("jozankei hotel")),("Japan eSIM on Klook","Check Jotetsu's live bus tracker at a snowy stop without hunting for Wi-Fi.",_KS("japan esim"))],   # 19 Dec, KAPPA Reel
 "sounkyo-ice-waterfall-festival-2027.html":[("Icebreaker + Sounkyo ice festival day tour on Klook","About 12.5 hours from Sapporo: the Garinko icebreaker at Mombetsu, then the lit ice at night. Lunch isn't included and drift ice isn't promised.","https://www.klook.com/en-US/activity/170418-magic-sunset-cruise-on-garinko-go-sounkyo-ice-festival-day-tour/"),("Sounkyo sightseeing transfers on Klook","Shared transfers between Sapporo, Asahikawa and Sounkyo, so the bags and the bus timetable aren't your problem; check the dates against the festival.","https://www.klook.com/activity/18603-shared-sightseeing-bus-transfers-sounkyo-sapporo-asahikawa-hokkaido/"),("Hokkaido rail passes on Klook","Worth pricing if Sounkyo is one stop on a longer loop by train (Sapporo, Asahikawa, Kamikawa, Biei); for one return trip, normal tickets are simpler.",_KS("hokkaido rail pass")),("Japan eSIM on Klook","Check the last Dohoku bus and the festival's weather from the hotel.",_KS("japan esim"))],
 "hakata-station-step-free-lifts.html":[("Fukuoka Airport transfers on Klook","A car to your hotel if lifts and gate changes with big cases sound like too much.",_KS("fukuoka airport transfer")),("Japan eSIM on Klook","Check lift locations and train times as you go.",_KS("japan esim"))],
 "umeda-sky-building-from-osaka-station.html":[("Umeda Sky Building tickets on Klook","The web ticket the building's own site links to, bought before you walk over.","https://www.klook.com/activity/78669-umeda-sky-building-kuchu-teien-observatory-ticket/"),("Osaka Amazing Pass on Klook","Free entry here before 15:00, plus boats and other towers; only worth it on a busy sightseeing day.",_KS("osaka amazing pass")),("Japan eSIM on Klook","The walk from the station is easier with a map on your phone.",_KS("japan esim"))],
 "shinsekai-kushikatsu-where-to-eat.html":[("Osaka food tours on Klook","A guided evening through Shinsekai and the old counters, if you'd like someone to order for you the first time.",_KS("osaka food tour shinsekai")),("Tsutenkaku tickets on Klook","The tower deck above Shinsekai after dinner; evening time slots can sell out.",_KS("tsutenkaku")),("ICOCA card on Klook","Tap through the gates at Dobutsuen-mae and Ebisucho; the skewer counters themselves still want cash.",_KS("icoca"))],
 "shiroi-koibito-park-winter-illumination-2026.html":[("Shiroi Koibito Park day tours on Klook","Otaru's canal, a snow park and Shiroi Koibito Park in one day from Sapporo, if you'd rather not juggle the subway and buses.",_KS("shiroi koibito park")),("Sapporo day tours on Klook","Other winter days out from Sapporo, booked in English.",_KS("sapporo day tour")),("Japan eSIM on Klook","Subway times and the park's last-entry time at a glance.",_KS("japan esim"))],
 "lake-shikotsu-ice-festival-2027.html":[("Shikotsu Ice Festival bus on Klook","A seat to the festival from Sapporo or Chitose with the return included, so you can stay for the lights.",_KS("shikotsu ice festival")),("Hokkaido winter tours on Klook","Day tours from Sapporo to the snow sights that are hard to reach by train.",_KS("hokkaido winter tour")),("Japan eSIM on Klook","Bus times and the festival's weather updates on your phone.",_KS("japan esim"))],
 "kyoto-station-step-free-lifts.html":[("Kansai Airport to Kyoto transfers on Klook","A door-to-door car or shared van if lifts and transfers with big cases sound like too much.",_KS("kansai airport kyoto transfer")),("ICOCA card on Klook","Tap through the gates without stopping at a ticket machine with your bags.",_KS("icoca")),("Japan eSIM on Klook","Check lift locations and train times as you go.",_KS("japan esim"))],
 "new-chitose-airport-to-furano-winter.html":[("Furano lift passes on Klook","Buy the lift ticket for your dates before you land, so the bus can drop you at the slopes and you go straight up.",_KS("furano lift pass")),("Hokkaido rail passes on Klook","Only worth it if you land late and take the train, or add Biei, Asahikawa or Sapporo on other days.",_KS("hokkaido rail pass")),("Hotels in Furano on Klook","Compare rooms near Kitanomine and the New Furano Prince Hotel, the two ski stops on the airport bus.",_KS("furano hotel")),("Japan eSIM on Klook","Book the bus and check the train change at Takikawa from the arrivals hall.",_KS("japan esim"))],
 "jigokudani-snow-monkeys-from-tokyo.html":[("Snow monkey day tours from Tokyo on Klook","A guided day with the transport arranged, if you'd rather not juggle the Shinkansen, the bus pass and the trail.",_KS("snow monkey tour")),("Japan eSIM on Klook","Check the park's live camera and the bus times on the way up.",_KS("japan esim"))],
 "osaka-to-kanazawa-thunderbird-tsuruga.html":[("ICOCA card on Klook","The e5489 ticketless fares need a transport IC card linked to the booking.",_KS("icoca")),("Kanazawa day tours on Klook","Kenrokuen, Higashi Chaya and Omicho with a guide once you arrive.",_KS("kanazawa tour"))],
 "sapporo-snow-festival-2027.html":[("Day tours from Sapporo on Klook","Otaru, Jozankei or Asahiyama on a festival-week day off, booked in English.",_KS("sapporo day tour")),("Japan eSIM on Klook","Maps and subway times while you move between the three sites.",_KS("japan esim"))],
 "new-year-in-tokyo-2026-2027.html":[("Tokyo food tours on Klook","Many small restaurants close over 31 Dec–3 Jan; a food walk in the days before is an easy way to eat local first.",_KS("tokyo food tour")),("Mt Fuji day tours on Klook","If you want a New Year view of Fuji without planning the early trains, a day tour does the transport.",_KS("mt fuji day tour")),("Japan eSIM on Klook","All-night train times, shrine queues and sale hours all live on your phone this week.",_KS("japan esim"))],
"new-year-in-osaka-2026-2027.html":[("Kyoto New Year night tours on Klook","If you'd rather not plan the all-night trains yourself, a guided evening covers the shrines and the ride.",_KS("kyoto new year")),("Osaka food tours on Klook","Many small restaurants close on 1–3 January; a food walk in the days before is a good way to eat local first.",_KS("osaka food tour")),("Japan eSIM on Klook","Last trains, shrine hours and sale times all live on your phone this week.",_KS("japan esim"))],
 "tomamu-ice-village-2026-2027.html":[("Tomamu shuttle bus from Sapporo on Klook","A bus to the resort instead of two reserved trains; check the dates and the return time against the ice village hours.",_KS("tomamu shuttle bus")),("Hokkaido rail passes on Klook","Worth pricing if Tomamu is one of several long train trips; for one return, a normal reserved ticket is simpler.",_KS("hokkaido rail pass")),("Hokkaido winter tours on Klook","Day tours from Sapporo for the snow sights you can't easily reach by train.",_KS("hokkaido winter tour"))],
 "kenrokuen-in-winter-yukitsuri-hours.html":[("Kanazawa day tours on Klook","Kenrokuen, Higashi Chaya and Omicho with a guide, if you'd rather not juggle the bus routes.",_KS("kanazawa tour")),("Shirakawa-go tours from Kanazawa on Klook","The snow village is the classic next stop from Kanazawa in winter.",_KS("shirakawa-go tour")),("Japan eSIM on Klook","Bus times and the garden's early-entry gates are easier with data on your phone.",_KS("japan esim"))],
 "otaru-aquarium-in-winter-with-kids.html":[("Hotels in Otaru on Klook","Stay the night and you can do the aquarium in the morning and the lit canal at dusk without watching the last train.","https://www.klook.com/destination/c135922-otaru/3-hotel/"),("Otaru winter day tour from Sapporo on Klook","No car and no bus timetables: Otaru's canal and a snow park in one day from Sapporo (it doesn't stop at the aquarium).","https://www.klook.com/activity/229684-otaru-bibai-winter-fun-day-tour/"),("Japan eSIM on Klook","Check the winter bus times back from the aquarium without hunting for Wi-Fi.",_KS("japan esim"))],
 "tokyo-last-train-times-and-where-to-stay.html":[("Hotels in Shinjuku on Klook","Sleep where the trains run latest and walk home if you miss the last one.",_KS("shinjuku hotel")),("Hotels in Shibuya on Klook","If your nights are in Shibuya, a room near the station beats any taxi.",_KS("shibuya hotel")),("Japan eSIM on Klook","The last-train check takes two seconds when your phone has data all night.",_KS("japan esim"))],
 "tokyo-markets-tsukiji-ameyoko-togoshi-sunamachi.html":[("Tsukiji food walks on Klook","A guide picks the stalls and explains what you're tasting; check the tour runs on a market day.",_KS("tsukiji food tour")),("Tokyo food tours on Klook","Evening walks through Ueno or the old shitamachi streets with dinner included.",_KS("tokyo food tour")),("Tokyo Subway Ticket on Klook","Tsukiji, Monzen-nakacho and Toyocho are all subway stops; the 24-hour ticket pays off on a three-stop market day.",_KS("tokyo subway ticket"))],
 "tokyo-with-kids-winter-indoor-days.html":[("Sumida Aquarium tickets on Klook","Skip the ticket counter with tired kids; useful on Mondays when the Ueno sights are closed.",_KS("sumida aquarium")),("Tokyo Skytree tickets on Klook","The aquarium is in the same complex, so the two make one afternoon.",_KS("tokyo skytree")),("Hotels in Ueno on Klook","Wake up a short walk from the zoo gate and the science museum.",_KS("ueno hotel"))],
 "tokyo-four-friends-two-rooms-or-apartment.html":[("Hotels in Asakusa on Klook","Compare quad and family rooms near Senso-ji for your dates.",_KS("asakusa hotel")),("Airport transfers for groups on Klook","One van for four people and four suitcases to the door.",_KS("tokyo airport transfer")),("Japan eSIM on Klook","One data plan each keeps the group in touch when you split up for the day.",_KS("japan esim"))],
 "niseko-first-ski-trip-from-new-chitose.html":[("Niseko shuttle bus from New Chitose on Klook","A reserved seat from the airport or Sapporo to the Niseko resorts, booked in English before you fly.","https://www.klook.com/en-US/activity/82391-niseko-ski-resort-shuttle-bus/"),("Niseko lift passes on Klook","All Mountain passes for your dates, so you skip the ticket queue on day one.",_KS("niseko lift pass")),("Hotels in Niseko on Klook","Compare places in Hirafu village, close to the Welcome Center bus stop and the night-ski lifts.",_KS("niseko hotel")),("Japan eSIM on Klook","Check the bus, lift and weather updates on the mountain.",_KS("japan esim"))],
 "sensoji-morning-or-evening.html":[("Kimono rental in Asakusa on Klook","Book an early slot if you're going for the quiet morning photos.",_KS("asakusa kimono")),("Hotels in Asakusa on Klook","Stay a short walk from Kaminarimon for an easy 6:30 start and a late walk after dinner.",_KS("asakusa hotel")),("Tokyo Subway Ticket on Klook","Asakusa is a subway area: the 72-hour ticket pays off if you ride about three times a day.",_KS("tokyo subway ticket"))],
 "tokyo-ic-card-or-subway-pass.html":[("Tokyo Subway Ticket (24/48/72 h) on Klook","Only if your days are subway-heavy: it covers Tokyo Metro and Toei, not JR.",_KS("tokyo subway ticket")),("Japan eSIM on Klook","Route planning and Suica in Apple Wallet both need data from the first minute.",_KS("japan esim")),("Narita or Haneda airport transfers on Klook","If you'd rather not start with trains and a big suitcase.",_KS("tokyo airport transfer"))],
 "biei-blue-pond-winter-from-sapporo.html":[("Blue Pond night illumination tour on Klook","An evening tour that ends at the lit pond after dark, so you don't have to plan around the last bus.","https://www.klook.com/en-US/activity/171966-shirogane-blue-pond-forest-elf-terrace-night-illumination-experience/"),("Furano + Biei winter day tour on Klook","Blue Pond, Biei and Furano in one day from Sapporo, with someone else driving on the snow.","https://www.klook.com/en-US/activity/111119-shikisai-hill-shirogane-blue-pond-farm-tomita-tour-from-sapporo/"),("Hotels in Asahikawa on Klook","Sleep closer: Biei is about 35 minutes away, so the last bus back from the pond stops being a problem.",_KS("asahikawa hotel")),("Japan eSIM on Klook","Check the bus and train times at the pond without hunting for Wi-Fi.",_KS("japan esim"))],
 "hakone-freepass-ryokan-one-night.html":[("Hakone Freepass on Klook","Buy the 2-day pass ahead if your plan includes the ropeway and the Lake Ashi boat.",_KS("hakone freepass")),("Hakone day tours on Klook","Ropeway, boat and Owakudani with transport sorted, if you'd rather not plan the loop yourself.",_KS("hakone day tour")),("Hotels and ryokan in Hakone on Klook","Compare ryokan in Hakone-Yumoto, Gora and by Lake Ashi.",_KS("hakone ryokan")),("Japan eSIM on Klook","Check the ropeway and replacement bus notices on the day.",_KS("japan esim"))],
 "amanohashidate-day-trip-from-osaka-how-much-time.html":[("Amanohashidate day tour on Klook","Transport from Kyoto or Osaka sorted, and many tours add Ine's boathouses, which are hard to fit in by train.",_KS("amanohashidate")),("JR Kansai Wide Area Pass on Klook","Worth pricing if Amanohashidate is one of several long JR trips; check what it covers on the Kyoto Tango Railway before you buy.",_KS("kansai wide area pass")),("Amanohashidate stays on Klook","A night by the bay turns the rush into two viewpoints and a calm morning.",_KS("amanohashidate hotel"))],
 "asuka-four-hours-walk-bike-or-ebike.html":[("ICOCA card on Klook","One tap for Kintetsu from Abenobashi and the Midosuji Line; the bike shop is cash only.",_KS("icoca")),("Nara day tours on Klook","If you'd rather have a guide for the tombs and temples, or combine Asuka with Nara Park.",_KS("nara day tour")),("Kintetsu Rail Pass on Klook","Worth pricing if Asuka is one of several Kintetsu trips (Nara, Yoshino, Ise) in a few days.",_KS("kintetsu rail pass"))],
 "lake-biwa-which-station-for-the-water.html":[("ICOCA card on Klook","One tap for JR to Yamashina and the Keihan line to Biwako-hamaotsu.",_KS("icoca")),("Lake Biwa tours on Klook","Day tours and cruises around the lake, if you'd rather not plan the boat days yourself.",_KS("lake biwa")),("Hotels in Kyoto on Klook","Otsu is about 10 minutes from Kyoto by train, so a Kyoto base works well.","https://www.klook.com/destination/c30-kyoto/3-hotel/")],
 "omihachiman-canal-boat-half-day.html":[("ICOCA card on Klook","JR from Osaka or Kyoto to Omihachiman without ticket queues.",_KS("icoca")),("Shiga day tours on Klook","Guided days that combine Omihachiman, Lake Biwa or Hikone, if you'd rather not juggle buses.",_KS("shiga")),("JR Kansai Area Pass on Klook","Worth pricing if Omihachiman is one of several JR day trips in a few days.",_KS("kansai area pass"))],
 "wakayama-castle-and-kuroshio-market-without-a-car.html":[("ICOCA card on Klook","Tap through the Nankai gates both ways without buying tickets.",_KS("icoca")),("Wakayama tours on Klook","Day tours around Wakayama, if you'd rather not plan around an hourly bus.",_KS("wakayama")),("Kansai rail passes on Klook","Compare passes if Wakayama is one of several day trips; check whether Nankai is included.",_KS("kansai rail pass"))],
 "wakayama-ramen-hayazushi-and-kuroshio-tuna.html":[("Kansai rail passes on Klook","Compare passes if Wakayama is one of several day trips; check whether Nankai or JR is included.",_KS("kansai rail pass")),("Wakayama tours on Klook","Day tours and tickets around Wakayama, if you'd rather not juggle the buses.",_KS("wakayama")),("Osaka food tour on Klook","Back in Osaka for dinner? A local guide for the evening's eating.",_KS("osaka food tour"))],
 "takarazuka-half-day-without-a-theatre-ticket.html":[("Hankyu Tourist Pass on Klook","Unlimited Hankyu rides for a day or two: Takarazuka, Minoh and Arima's side of the line.",_KS("hankyu tourist pass")),("Takarazuka Revue tickets on Klook","If you'd rather see the show after all, check what's on sale for your dates.",_KS("takarazuka revue")),("Hotels in Osaka on Klook","Umeda is the easy base: Hankyu trains to Takarazuka leave from there.","https://www.klook.com/destination/c29-osaka/3-hotel/")],
 "arashiyama-overnight-for-first-light.html":[("Hotels in Kyoto on Klook","Compare Arashiyama rooms with a base near Kyoto Station before you decide on the extra night.","https://www.klook.com/destination/c30-kyoto/3-hotel/"),("Arashiyama tours on Klook","A guided morning in the bamboo and Tenryu-ji, if you'd rather not plan the trains.",_KS("arashiyama")),("Kyoto eSIM on Klook","Maps and train times on your phone from the moment you land.",_KS("japan esim"))],
 "komyo-ji-nagaokakyo-without-a-car.html":[("ICOCA IC card on Klook","One card for JR, the Hankyu Bus to Komyo-ji and Hankyu back to Osaka.",_KS("icoca")),("Kyoto day tours on Klook","Temples outside the centre with transport sorted, if the bus times don't fit your day.",_KS("kyoto day tour")),("Hotels in Kyoto on Klook","Nagaokakyo is about 11 minutes from Kyoto Station on JR.","https://www.klook.com/destination/c30-kyoto/3-hotel/")],
 "uji-tea-food-beyond-matcha-ice-cream.html":[("Uji matcha experiences on Klook","Grind or whisk your own matcha with a host at a set time.",_KS("uji matcha")),("Kyoto food tours on Klook","Eat your way through Kyoto with a local guide who orders for you.",_KS("kyoto food tour")),("Uji day tours on Klook","Byodoin and the tea street with transport sorted.",_KS("uji tour"))],
 "uji-noon-start-byodoin-or-matcha-first.html":[("Uji matcha experiences on Klook","Grind or whisk your own matcha with a host, booked ahead.",_KS("uji matcha")),("Uji day tours on Klook","Byodoin and the tea street with transport sorted, if you'd rather not watch the clock.",_KS("uji tour")),("Hotels in Kyoto on Klook","Kyoto Station is 24 minutes from Uji on the JR Nara Line.","https://www.klook.com/destination/c30-kyoto/3-hotel/")],
 "fushimi-inari-and-sake-district-which-order.html":[("Fushimi sake tours on Klook","An English-speaking guide and more breweries than the self-guided museum.",_KS("fushimi sake")),("Fushimi Inari tours on Klook","A guide on the mountain loop, the part most people turn back from.",_KS("fushimi inari tour")),("Hotels in Kyoto on Klook","Stay in Kyoto and the shrine is two stops from Kyoto Station on the JR Nara Line.","https://www.klook.com/destination/c30-kyoto/3-hotel/")],
 "himeji-castle-and-garden-back-in-osaka-by-six.html":[("Himeji Castle tickets on Klook","Skip the ticket-counter line in the morning; the gate's own machines work too.",_KS("himeji castle")),("Himeji day tour from Osaka on Klook","Castle and garden with transport sorted, if you'd rather not watch the train times.",_KS("himeji day tour")),("JR Kansai Area Pass on Klook","Covers Osaka–Himeji and stops in Kobe or Akashi on the way back.",_KS("kansai area pass"))],
 "tokyo-sweets-taiyaki-ningyo-yaki-anmitsu.html":[("Tokyo food tours on Klook","A guide explains the old sweet shops and what you're eating.",_KS("tokyo food tour")),("Wagashi-making class on Klook","Make Japanese sweets yourself after tasting the classics.",_KS("wagashi tokyo")),("Hotels in Tokyo on Klook","Ningyocho and Asakusa are quiet bases close to these shops.","https://www.klook.com/destination/c28-tokyo/3-hotel/")],
 "tokyo-station-step-free-lifts.html":[("Japan eSIM on Klook","A live map helps you find the lift letters in a station this size.",_KS("japan esim")),("Narita Express tickets on Klook","Reserved seats for the airport train from Tokyo Station's deep platforms.",_KS("narita express")),("Tokyo airport private transfer on Klook","Door to door with big cases, if the station is too much on arrival day.",_KS("tokyo airport transfer"))],
 "suica-in-hokkaido-where-it-works.html":[("Hokkaido rail passes on Klook","For Furano, Biei or Niseko, where Suica stops working: a pass covers those trains, and it's ¥1,000 less bought before you arrive.",_KS("hokkaido rail pass")),("Furano and Biei day tour on Klook","No tickets to sort out at all: the bus takes you from Sapporo and back.",_KS("furano biei tour")),("Japan eSIM on Klook","Mobile Suica and train times both need data from the moment you land at New Chitose.",_KS("japan esim"))],
 "hokkaido-rental-car-in-winter.html":[("Hokkaido car rental on Klook","Compare cars picked up at New Chitose or Sapporo; check that winter tyres, 4WD and the winter fee are in the price, and add the Expressway Pass and ETC card if you're doing long motorway days.",_KS("hokkaido car rental")),("Asahiyama Zoo winter day tour on Klook","If you'd rather not drive on ice: 10 hours from Sapporo with the zoo plus Ningle Terrace or the Blue Pond. Pick the route when you book.","https://www.klook.com/en-US/activity/111119-shikisai-hill-shirogane-blue-pond-farm-tomita-tour-from-sapporo/"),("Noboribetsu + Lake Toya day tour on Klook","The other day that's hard by train: Hell Valley and the lake, someone else driving.","https://www.klook.com/en-US/activity/125981-hokkaido-winter-snow-noboribetsu-lake-toya-bear-ranch-one-day-tour/")],   # 19 Dec Reels run
 "hokkaido-without-a-car-in-winter.html":[("Asahiyama Zoo penguin day tour on Klook","10 hours from Sapporo; pick the route with Ningle Terrace or the Blue Pond when you book.","https://www.klook.com/en-US/activity/111119-shikisai-hill-shirogane-blue-pond-farm-tomita-tour-from-sapporo/"),("Noboribetsu Hell Valley + Lake Toya tour on Klook","The lake and the hot springs each need a train and a bus, so a tour joins them up in one day.","https://www.klook.com/en-US/activity/125981-hokkaido-winter-snow-noboribetsu-lake-toya-bear-ranch-one-day-tour/"),("Hokkaido rail passes on Klook","The 4-day Sapporo-Furano pass is ¥1,000 less bought before you arrive.",_KS("hokkaido rail pass")),("Hotels in Sapporo on Klook","One base near Sapporo Station for the whole trip.",_KS("sapporo hotel"))],
 "hokkaido-rail-pass-which-one-pays.html":[("Hokkaido rail passes on Klook","Bought before you arrive, the area pass is ¥1,000 less than at the station; bring the passport to exchange it.",_KS("hokkaido rail pass")),("Asahiyama Zoo and Biei day tour on Klook","Only going to Asahikawa once and no pass? Compare a tour from Sapporo with the ¥10,880 express return.",_KS("asahiyama zoo biei")),("Hotels in Sapporo on Klook","Stay near Sapporo Station when the pass days start with an early express.",_KS("sapporo hotel")),("Japan eSIM on Klook","Check delays and rebook seats from your phone when snow hits the line.",_KS("japan esim"))],
 "shin-osaka-vs-osaka-station.html":[("Shinkansen tickets on Klook","Tokyo to Shin-Osaka seats booked in English before the trip; the station machines work too.",_KS("shinkansen tokyo osaka")),("ICOCA & Haruka set on Klook","An IC card for the subway plus the airport train, if you fly out of Kansai Airport.",_KS("icoca haruka")),("Hotels in Shin-Osaka on Klook","Worth it for one night before an early bullet train; for longer stays compare Umeda.",_KS("shin osaka hotel")),("Japan eSIM on Klook","A live map for the walk from the bullet train gates to the red subway.",_KS("japan esim"))],
 "shin-osaka-station-which-exit.html":[("ICOCA & Haruka set on Klook","An IC card plus the airport limited express from Shin-Osaka, picked up in English.",_KS("icoca haruka")),("Hotels in Osaka on Klook","Pick the side first: exit 7 for the south-side hotels, exits 1–2 for the north.","https://www.klook.com/destination/c29-osaka/3-hotel/"),("Japan eSIM on Klook","Live maps help most in a station stacked on three floors.",_KS("japan esim"))],
 "osaka-castle-which-side-to-stay.html":[("Osaka Castle keep tickets on Klook","Buy the ¥1,200 keep entry in English before your morning walk; the ticket office at the keep works too.",_KS("osaka castle")),("Osaka Amazing Pass on Klook","Covers the castle keep and other sights if you're doing several paid stops in a day.",_KS("osaka amazing pass")),("Hotels in Osaka on Klook","Compare the Temmabashi, Morinomiya and Osakajokoen sides for your dates.","https://www.klook.com/destination/c29-osaka/3-hotel/")],
 "kansai-airport-8am-flight-where-to-sleep.html":[("Nankai rapi:t tickets on Klook","Reserved seats from Namba for later flights; for an 8 a.m. flight the 5:15 Airport Express is earlier.",_KS("rapi:t")),("Kansai Airport private transfer on Klook","A car from your hotel when the first train is too late, with room for big cases.",_KS("kansai airport transfer")),("Japan eSIM on Klook","Check the Terminal 2 shuttle and your gate on the way.",_KS("japan esim"))],
 "kobe-beef-8000-yen-lunch-or-dinner.html":[("Kobe beef lunch on Klook","Reserve a Kobe beef table in English for a set time; Mouriya's own online booking works too.",_KS("kobe beef")),("Kobe day tour from Osaka on Klook","Kitano, the harbour and a beef meal with transport sorted.",_KS("kobe day tour")),("Hotels in Kobe on Klook","Stay near Sannomiya and dinner is a short walk from bed.","https://www.klook.com/destination/c135-kobe/3-hotel/")],
 "nada-sake-two-breweries-after-lunch.html":[("Nada sake brewery tour on Klook","A guide explains each tasting in English; the museums are free without one.",_KS("nada sake")),("Kobe sake tasting on Klook","Other Kobe sake experiences if Tuesday closures get in the way.",_KS("kobe sake")),("Hotels in Kobe on Klook","Base in Kobe and the breweries are 10 minutes away on Hanshin.","https://www.klook.com/destination/c135-kobe/3-hotel/")],
 "akashiyaki-vs-osaka-takoyaki.html":[("Osaka street-food tour on Klook","Takoyaki and other Osaka snacks with someone who knows the stalls.",_KS("osaka food tour")),("JR Kansai Area Pass on Klook","Covers the JR train to Akashi plus Kobe, Kyoto and Nara.",_KS("kansai area pass")),("ICOCA card on Klook","One tap for JR to Akashi and the Osaka subway.",_KS("icoca"))],
 "kobe-kitano-and-waterfront-in-one-day.html":[("Kobe day tour from Osaka on Klook","Kitano, Chinatown and the harbour with a guide and transport sorted.",_KS("kobe day tour")),("Kobe beef lunch on Klook","Reserve a Kobe beef meal in English for a set time, so the long lunch is fixed.",_KS("kobe beef")),("Kobe Port Tower tickets on Klook","Observation floor and rooftop deck; the door ticket works too.",_KS("kobe port tower"))],
 "kaiyukan-dinner-after-the-aquarium.html":[("Kaiyukan tickets on Klook","Pick an entry time that fits your dinner plan; prices change by date.",_KS("kaiyukan")),("Santa Maria harbour cruise on Klook","A sailing-ship-style cruise from the pier beside Kaiyukan before dinner.",_KS("santa maria osaka")),("Hotels in Osaka on Klook","Compare bay-side rooms with a base in the city for the same dates.","https://www.klook.com/destination/c29-osaka/3-hotel/")],
 "shibuya-ikebukuro-food-halls-tokyu-seibu-tobu.html":[("Tokyo food tours on Klook","A guide orders and explains, so the food-hall labels make sense afterwards.",_KS("tokyo food tour")),("Hotels in Tokyo on Klook","Stay near Shibuya or Ikebukuro and the late markdowns are a short walk away.","https://www.klook.com/destination/c28-tokyo/3-hotel/"),("Japan eSIM on Klook","Maps that work in Shibuya's and Ikebukuro's underground passages.",_KS("japan esim"))],
 "asahiyama-zoo-in-winter-from-sapporo.html":[("Asahiyama Zoo + Biei winter day tour on Klook","If the train-and-bus timing is too tight: a day from Sapporo with the zoo and Biei's snow fields, the penguin walk once there's snow.","https://www.klook.com/en-US/activity/111119-shikisai-hill-shirogane-blue-pond-farm-tomita-tour-from-sapporo/"),("Hotels in Asahikawa on Klook","Sleep near Asahikawa Station and you're at the zoo for the 11:00 walk without an 8:00 train.",_KS("asahikawa hotel")),("Japan eSIM on Klook","Check the zoo's same-day notices and the bus times from the platform.",_KS("japan esim"))],
 "food-near-sapporo-station.html":[("Sapporo food tour on Klook","An evening with a guide if you'd rather not queue alone: soup curry, ramen and Hokkaido seafood stops.",_KS("sapporo food tour")),("Hotels near Sapporo Station on Klook","Sleep by the station and the late picks here are a short walk away, even in snow.",_KS("sapporo hotel")),("Japan eSIM on Klook","Check opening hours and the sushi queue from the platform.",_KS("japan esim"))],
 "kawaguchiko-cloudy-fuji-forecast.html":[("Mt. Fuji day tour from Tokyo on Klook","Book once the forecast is clearer, and check each tour's free-cancellation deadline.",_KS("mt fuji day tour")),("Hotels in Kawaguchiko on Klook","Filter for free cancellation so the night can move with the weather.",_KS("kawaguchiko hotel")),("Japan eSIM on Klook","Check the live Fuji cameras from the train before you get off.",_KS("japan esim"))],
 "osaka-station-vs-umeda.html":[("ICOCA & HARUKA on Klook","An IC card plus the airport train from the underground track 21, picked up in English.",_KS("icoca haruka")),("Hotels near Osaka Station on Klook","Pick the side first, then compare rooms around Umeda for the same dates.","https://www.klook.com/destination/c29-osaka/3-hotel/"),("Kansai Airport private transfer on Klook","For big groups or lots of bags, a car instead of the limousine bus.",_KS("kansai airport transfer"))],
 "sapporo-where-locals-eat.html":[("Sapporo market + seafood food tour on Klook","An English-speaking guide shows you how ordering at the market stalls works before you go it alone.",_KS("sapporo food tour")),("Hotels near Odori on Klook","Walk to Nijo Market and take the Tozai Line straight to the Curb Market in the morning.",_KS("sapporo odori hotel")),("Japan eSIM on Klook","Maps and the subway app work from the moment you land at New Chitose.",_KS("japan esim"))],
 "osaka-local-markets.html":[("Osaka food tours on Klook","A local guide orders for you at the market stalls and explains what you're eating.",_KS("osaka food tour")),("Hotels near Namba on Klook","Kizu Market is one subway stop away and Tsuruhashi is one line away.",_KS("namba hotel")),("ICOCA / Osaka transport on Klook","Tap in on the Midosuji and Sennichimae lines without buying tickets each time.",_KS("osaka icoca"))],
 "tokyo-where-to-stay-first-trip.html":[("Hotels in Shinjuku on Klook","The base we'd pick for a mixed first trip; check the walk to the exit you'll use.",_KS("shinjuku hotel")),("Hotels near Tokyo Station on Klook","For two or more Shinkansen day trips: an early train is a short walk.",_KS("tokyo station hotel")),("Hotels in Asakusa on Klook","Usually the cheaper base, with the Keisei Access Express from Narita.",_KS("asakusa hotel")),("Japan eSIM on Klook","Set it up at home so maps and train times work from Narita or Haneda.",_KS("japan esim"))],
 "yoichi-whisky-distillery-from-otaru.html":[("Otaru + Yoichi day tours on Klook","If the free tour slots are gone or the train times don't fit: day tours from Sapporo that stop at the distillery.",_KS("yoichi distillery")),("Hotels in Otaru on Klook","Sleep in Otaru: Yoichi is 30 minutes away in the morning, and the canal lamps are on your doorstep at dusk.",_KS("otaru hotel")),("Japan eSIM on Klook","Check the next train back from Yoichi without hunting for Wi-Fi.",_KS("japan esim"))],
 "nara-deer-rules-crackers-bowing.html":[("Nara day tours from Osaka or Kyoto on Klook","A guide who knows where the deer gather, plus Todai-ji and Kasuga Taisha in one morning.",_KS("nara day tour")),("Kintetsu Rail Pass on Klook","Covers the Kintetsu line into Nara from Osaka or Kyoto, so you just walk through the gates.",_KS("kintetsu rail pass")),("Hotels near Nara Park on Klook","Stay the night and see the park before the day-trippers arrive.",_KS("nara hotel"))],
 "namba-station-exit-for-dotonbori.html":[("Dotonbori river cruise on Klook","A short boat ride under the Dotonbori bridges, a few minutes from Exit 14.",_KS("dotonbori river cruise")),("Osaka food tours on Klook","Namba and Dotonbori evening walks with a guide who orders for you.",_KS("osaka food tour")),("Hotels in Namba on Klook","Stay a few minutes from Exit 14 and Dotonbori is your evening walk.",_KS("namba hotel"))],
 "hokkaido-luxury-hotels-winter.html":[("The Windsor Hotel Toya on Klook","The hilltop resort over Lake Toya; book the free Toya Station shuttle when you book the room.","https://www.klook.com/hotels/detail/270679-the-windsor-hotel-toya/"),("Risonare Tomamu on Klook","All-suite tower with a private sauna in every room; Ice Village is a short walk away.",_KS("risonare tomamu")),("Park Hyatt Niseko Hanazono on Klook","Ski-in/ski-out at Hanazono, with a ski valet.",_KS("park hyatt niseko")),("Niseko airport bus on Klook","New Chitose Airport to Niseko without driving on snow.",_KS("niseko shuttle"))],
 "park-hyatt-niseko-hanazono-ski-stay.html":[("Park Hyatt Niseko Hanazono on Klook","Check which room types still have a private onsen for your dates.",_KS("park hyatt niseko")),("Niseko lift passes on Klook","All Mountain or Hanazono & Hirafu, bought before you fly.",_KS("niseko lift pass")),("Niseko airport bus on Klook","New Chitose Airport to Niseko without driving on snow.",_KS("niseko shuttle"))],
 "furano-in-winter-from-sapporo.html":[("Furano + Biei winter day tour on Klook","Someone else drives on the snow; Shikisai-no-Oka and Ningle Terrace, with a Blue Pond route too (pick it when you book).","https://www.klook.com/en-US/activity/111119-shikisai-hill-shirogane-blue-pond-farm-tomita-tour-from-sapporo/"),("Ningle Terrace evening tours on Klook","Later departures that reach Ningle Terrace after dark, when the lights are on.",_KS("ningle terrace")),("Hotels in Furano on Klook","Stay one night: winery and cheese factory at an easy pace, Ningle Terrace at dusk.",_KS("furano hotel")),("Japan eSIM on Klook","Maps and taxi apps work in Furano without hunting for Wi-Fi.",_KS("japan esim"))],
 "sapporo-snow-fun-without-skiing.html":[("DOME Snow Zone tickets on Klook","Snow park at Sapporo Dome, 19 Dec–28 Feb; add snow rafting or a snowmobile ride.","https://www.klook.com/en-US/activity/239791-hokkaido-sapporo-dome-snow-zone/"),("Snowmobile Land tour with hotel pick-up on Klook","60 or 90 minutes, gear lent, no licence needed; lamb BBQ option. Minimum 2 people.","https://www.klook.com/en-US/activity/8173-sapporo-snowmobile-land-hokkaido/"),("Takino Snow World with clothes rental on Klook","Entry is free; this package adds snow-wear rental, so you can go in normal clothes.","https://www.klook.com/en-US/activity/106291-1-day-join-snow-fun-takino-snow-world-sapporo-clothes-rental/"),("Japan eSIM on Klook","Check snow and opening updates on the day without Wi-Fi.",_KS("japan esim"))],
 "shibuya-station-which-exit.html":[("SHIBUYA SKY tickets on Klook","A set time slot booked ahead; sunset slots go first.",_KS("shibuya sky")),("Hotels in Shibuya on Klook","Pick the side first: Mark City for the Haneda bus, the south side for quieter nights.","https://www.klook.com/en-US/search/result/?query=shibuya%20hotel"),("Japan eSIM on Klook","Shibuya's exits keep changing; live maps keep up when signs don't.",_KS("japan esim"))],
 "sapporo-where-to-stay-first-trip.html":[("Hotels in Sapporo on Klook","Compare Odori, Sapporo Station and Susukino rooms for the same dates.","https://www.klook.com/en-US/search/result/?query=sapporo%20hotel"),("Sapporo day tours on Klook","Snow days out from a station-side base: Otaru, Jozankei and more.",_KS("sapporo day tour")),("Japan eSIM on Klook","Set it up at home so maps work from New Chitose onwards.",_KS("japan esim"))],
 "hirakata-park-after-lunch-pass-or-pay-per-ride.html":[("Hirakata Park tickets on Klook","An English e-ticket for entry; ride tickets are still bought inside on the day.","https://www.klook.com/activity/49191-hirakata-park/"),("Kansai rail passes on Klook","Only if you're also doing Kyoto or Nara that week; for Hirakata alone, Keihan's own park ticket is simpler.",_KS("kansai rail pass")),("Hotels in Osaka on Klook","Stay on the Keihan line (Kyobashi, Kitahama) for a direct ride to the park.","https://www.klook.com/destination/c29-osaka/3-hotel/")],
 "shinsaibashi-15000-yen-room-two-suitcases.html":[("Hotels in Osaka on Klook","Compare room sizes in Shinsaibashi and Honmachi for your own dates.","https://www.klook.com/destination/c29-osaka/3-hotel/"),("Kansai Airport transfers on Klook","A car to the hotel door is easier than two big cases on the train.",_KS("kansai airport transfer")),("Japan eSIM on Klook","Install it at home so maps work in the Shinsaibashi underground passages.",_KS("japan esim"))],
 "namba-shinsaibashi-food-halls-takashimaya-or-daimaru.html":[("Osaka food tours on Klook","Namba and Shinsaibashi evening walks with a guide who orders for you.",_KS("osaka food tour")),("Hotels in Osaka on Klook","Stay near Namba or Shinsaibashi and both food halls are a short walk.","https://www.klook.com/destination/c29-osaka/3-hotel/"),("Japan eSIM on Klook","Maps that work in the Namba and Shinsaibashi underground.",_KS("japan esim"))],
 "noda-osaka-base-for-umeda.html":[("Hotels in Osaka on Klook","Compare Umeda and Noda-side rooms for the same dates before you pick.","https://www.klook.com/destination/c29-osaka/3-hotel/"),("ICOCA card on Klook","One card for JR Noda, Hanshin Noda and the subway.",_KS("icoca")),("Japan eSIM on Klook","Install it at home on Wi-Fi so maps work in the Noda-Hanshin underground.",_KS("japan esim"))],
 "ginza-food-halls-mitsukoshi-matsuya-ginza-six.html":[("Tokyo food tours on Klook","A guide picks the snacks and tells you what you're eating.",_KS("tokyo food tour")),("Hotels in Tokyo on Klook","Stay near Ginza and the food halls are a short walk away.","https://www.klook.com/destination/c28-tokyo/3-hotel/"),("Japan eSIM on Klook","Maps that work in Ginza's underground passages.",_KS("japan esim"))],
 "isetan-shinjuku-food-hall-what-to-buy.html":[("Tokyo food tours on Klook","A guide picks the snacks and tells you what you're eating.","https://klook.tpx.lu/Gvz0p9Ds"),("Hotels in Tokyo on Klook","Stay near Shinjuku-sanchome and the B1 doors are a short walk away.","https://www.klook.com/destination/c28-tokyo/3-hotel/")],
 "sapporo-extra-day-otaru-jozankei-asahikawa.html":[("Jozankei day trips on Klook","If you'd rather not book the bus yourself: day tours from Sapporo with the onsen included.",_KS("jozankei")),("JR Hokkaido passes on Klook","Only worth it if you add Asahikawa or a longer trip; for Otaru alone, normal tickets are cheaper.",_KS("jr hokkaido pass")),("Hotels in Sapporo on Klook","Compare rooms near Sapporo Station, where the Kappa Liner and the Otaru trains leave.","https://www.klook.com/en-US/search/result/?query=sapporo%20hotel")],
 "shinjuku-station-which-exit.html":[("Narita Express (N'EX) tickets on Klook","A reserved seat sorted before you reach Japan's busiest station; the machines by the New South gate sell it too.",_KS("narita express")),("Hotels in Shinjuku on Klook","Pick the side first: south for buses and the airport train, west for the skyscraper hotels.","https://www.klook.com/en-US/search/result/?query=shinjuku%20hotel"),("Japan eSIM on Klook","Maps that work underground help more here than anywhere.",_KS("japan esim"))],
 "osaka-dishes-visitors-never-order.html":[("Osaka food tours on Klook","Shinsekai and Namba walks where a guide orders the local dishes with you.",_KS("osaka food tour")),("Hotels in Osaka on Klook","Stay near Namba or Shinsaibashi and kitsune udon's birthplace is a short walk.","https://www.klook.com/destination/c29-osaka/3-hotel/"),("Japan eSIM on Klook","Install it at home so you can find small shops down side streets.",_KS("japan esim"))],
 "umeda-food-halls-hankyu-or-hanshin.html":[("Osaka food tours on Klook","An evening walk where a guide orders the local snacks with you.",_KS("osaka food tour")),("Hotels in Osaka on Klook","Stay near Umeda and both food halls are a few minutes underground.","https://www.klook.com/destination/c29-osaka/3-hotel/"),("Japan eSIM on Klook","Install it at home on Wi-Fi so maps work in the Umeda underground.",_KS("japan esim"))],
 "kitahama-sunday-breakfast-by-the-river.html":[("Hotels in Osaka on Klook","Compare rooms by the river in Kitahama and around Yodoyabashi.","https://www.klook.com/destination/c29-osaka/3-hotel/"),("Osaka river cruise on Klook","See Nakanoshima and the old bank buildings from the water.",_KS("osaka river cruise")),("Japan eSIM on Klook","Maps that work when you're looking for the café that opens first.",_KS("japan esim"))],
 "settsukyo-half-day-from-osaka.html":[("JR Kansai Area Pass on Klook","Covers the JR train to Takatsuki plus Kyoto, Nara and Kobe; the city bus is extra.",_KS("kansai area pass")),("ICOCA card on Klook","One tap for the JR train and the Takatsuki city bus.",_KS("icoca")),("Hotels in Osaka on Klook","Stay near Osaka Station and Takatsuki is 15 minutes away.","https://www.klook.com/destination/c29-osaka/3-hotel/")],
 "otaru-from-sapporo-half-day-or-overnight.html":[("Otaru + snow park day tour on Klook","Otaru canal, Shiroi Koibito Park and a snow park in one day from Sapporo; needs 4+ people to run.","https://www.klook.com/en-US/activity/135910-otaru-canal-shiroi-koibito-park-bibai-snowland-tour-from-sapporo/"),("Hotels in Otaru on Klook","Staying the night means you see the canal lamps without rushing for the last train.","https://www.klook.com/destination/c135922-otaru/3-hotel/"),("Japan eSIM on Klook","Install it at home on Wi-Fi so maps work from the airport.",_KS("japan esim"))],
 "sapporo-in-december-2026.html":[("Asahiyama Zoo penguin day tour on Klook","A full day out of Sapporo; pick the route with Ningle Terrace or the one with the Blue Pond. The penguin walk starts once there's snow.","https://www.klook.com/en-US/activity/111119-shikisai-hill-shirogane-blue-pond-farm-tomita-tour-from-sapporo/"),("Hotels near Sapporo Station on Klook","Close to the airport train and the underground walkway to Odori.","https://www.klook.com/destination/c133938-sapporo/3-hotel/"),("Private airport van on Klook","Door to door from New Chitose; enter your people AND suitcases.","https://www.klook.com/en-US/airport-transfers/service/cts-new-chitose-airport/")],
 "sapporo-winter-things-i-wish-i-knew.html":[("Asahiyama Zoo penguin day tour on Klook","About 10 hours from Sapporo; routes with Ningle Terrace or the Blue Pond, penguin walk once there's snow.","https://www.klook.com/en-US/activity/111119-shikisai-hill-shirogane-blue-pond-farm-tomita-tour-from-sapporo/"),("Japan eSIM on Klook","Install it at home on Wi-Fi, so maps work when you land at New Chitose.",_KS("japan esim")),("Otaru Canal + snow park tour on Klook","Snow play, Otaru and Shiroi Koibito Park in one easy day; needs 4+ people to run.","https://www.klook.com/en-US/activity/135910-otaru-canal-shiroi-koibito-park-bibai-snowland-tour-from-sapporo/"),("Hotels near Sapporo Station on Klook","Compare rooms a few minutes from the airport train and the underground walkway.","https://www.klook.com/destination/c133938-sapporo/3-hotel/")],
 "sapporo-station-which-exit.html":[("Asahiyama Zoo penguin day tour on Klook","About 10 hours from central Sapporo; routes with Ningle Terrace or the Blue Pond, penguin walk once there's snow.","https://www.klook.com/en-US/activity/111119-shikisai-hill-shirogane-blue-pond-farm-tomita-tour-from-sapporo/"),("Otaru Canal + snow park tour on Klook","Sledding, Otaru and Shiroi Koibito Park in one easy day.","https://www.klook.com/en-US/activity/135910-otaru-canal-shiroi-koibito-park-bibai-snowland-tour-from-sapporo/"),("Hotels near Sapporo Station on Klook","Compare prices for rooms a few minutes from the airport train.","https://www.klook.com/destination/c133938-sapporo/3-hotel/"),("Japan eSIM on Klook","Install it at home on Wi-Fi, so maps work when you land at New Chitose.",_KS("japan esim"))],
 "tokyo-winter-unique-things-to-book.html":[("Ginzan Onsen + Zao snow monsters, 2 days, on Klook","Snowy hot-spring street, frozen trees from the ropeway, a hot-spring hotel night.","https://www.klook.com/en-US/activity/166498-tohoku-winter-escape-ginzan-onsen-zao-ouchi-juku-2-day-tour/"),("Mt Fuji day tour from Tokyo on Klook","Lake Kawaguchi and the classic views; clearest skies in winter.","https://www.klook.com/en-US/activity/93901-mtfuji-one-day-tour-tokyo/"),("Mt Fuji + Hakone day trip on Klook","Pirate ship, ropeway over Owakudani, Hakone Shrine torii.","https://www.klook.com/en-US/activity/151386-day-trip-from-tokyo-mt-fuji-hakone-tour-ropeway-ride-owakud/"),("Yakatabune dinner cruise for two on Klook","90 minutes on Tokyo Bay, sukiyaki and live shamisen.","https://www.klook.com/en-US/activity/119258-tokyo-experience-a-night-cruise-on-a-yakatabune-in-tokyo-bay-in/")],
 "mt-fuji-winter-day-tour-which-to-book.html":[("Classic Mt Fuji photo-spot day tour on Klook","Chureito Pagoda, Oshino Hakkai and Lake Kawaguchi; leaves Tokyo Station at 08:00, choose the English guide option.","https://www.klook.com/en-US/activity/93901-mtfuji-one-day-tour-tokyo/"),("Small-group Fuji day with hotel pick-up on Klook","Up to 9 people, English driver-guide, pick-up in central Tokyo wards.","https://www.klook.com/en-US/activity/216776-tokyo-mount-fuji-lake-kawaguchiko-full-day-private-tour/"),("Mt Fuji + Hakone day tour on Klook","Lake Ashi torii, ropeway ticket included; the ropeway is a bus 12 Jan – 26 Feb 2027.","https://www.klook.com/en-US/activity/124332-hakone-shrine-lake-ashi-owakudani-yamanakako-day-tour-from-tokyo/")],
 "sapporo-winter-evenings-to-book.html":[("Mt Moiwa ropeway ticket on Klook","Up into the city lights at sunset; last ride up 21:30, closed 31 Dec and 1 Jan.","https://www.klook.com/en-US/activity/99611-mt-moiwa-ropeway/"),("Sapporo Beer Garden lamb buffet on Klook","Genghis Khan lamb and drinks in the brick hall; dinner start times 17:00–19:50.","https://klook.tpx.lu/bNJYHrEh"),("Susukino bar-hopping food tour on Klook","Three hours of local izakaya with a guide, ending with a parfait or ramen; 20+ to drink.","https://www.klook.com/en-US/activity/94038-sapporo-join-half-day-food-tour-bar-hopping/"),("Jozankei hot-spring day package on Klook","A day of Jotetsu buses plus one hot spring; collect it at New Chitose Airport.","https://www.klook.com/en-US/activity/86391-hokkaido-join-bus-trip-jozankei-hot-spring/")],   # 22 Dec BK07 SAPPORONIGHT
 "otaru-winter-things-to-book.html":[("Tenguyama ropeway return ticket on Klook","Up to Otaru's night view over the harbour; winter last car up 19:48, valid 5 days.","https://klook.tpx.lu/t7Dd4mTy"),("Otaru Aquarium admission on Klook","Gentoo penguins walk on the snow at 11:30, 12:40, 13:30 and 14:40 in the winter season.","https://klook.tpx.lu/WvS8KlqT"),("Otaru + Bibai snow-park day tour on Klook","Snow tubing and bikes near Bibai, then Otaru and Shiroi Koibito Park; meets 07:50 at Sapporo TV Tower.","https://klook.tpx.lu/hquvQ46j")],   # 24 Dec BK09 OTARUWINTER
 "niseko-winter-tours-and-transfers-to-book.html":[("Niseko resort bus from New Chitose or Sapporo on Klook","About 3 hours to your Niseko hotel; one suitcase plus ski gear each.","https://www.klook.com/en-US/activity/82391-niseko-ski-resort-shuttle-bus/"),("Niseko ski day from Sapporo with lift ticket on Klook","Round-trip bus and a 6-hour Grand Hirafu ticket; free cancellation until 5 days before.","https://www.klook.com/en-US/activity/98450-6-hour-niseko-hirafu-lift-pass-bus-package-hokkaido/"),("Niseko ski lessons on Klook","Half-day group from 09:00 or 13:00, or private for up to 4.","https://www.klook.com/en-US/activity/245557-niseko-ski-lesson-private-group-lessons-on-powder-snow/")],
 "sapporo-winter-day-trips-to-book.html":[("Asahiyama Zoo penguin day tour on Klook","10 hours from Sapporo; routes with Ningle Terrace or the Blue Pond (check which when you book), penguin walk once there's snow.","https://www.klook.com/en-US/activity/111119-shikisai-hill-shirogane-blue-pond-farm-tomita-tour-from-sapporo/"),("Otaru Canal + Bibai Snow Park tour on Klook","10 hours; snow play, Otaru, Shiroi Koibito Park. Needs 4+ people to run.","https://www.klook.com/en-US/activity/135910-otaru-canal-shiroi-koibito-park-bibai-snowland-tour-from-sapporo/"),("Noboribetsu Hell Valley + Lake Toya tour on Klook","10 hours, English/Chinese guide, meets at Odori Park or Sapporo Station.","https://www.klook.com/en-US/activity/125981-hokkaido-winter-snow-noboribetsu-lake-toya-bear-ranch-one-day-tour/")],
 "tokyo-winter-day-trips-to-book.html":[("Snow monkey day tour from Shinjuku on Klook","12 hours with a sukiyaki lunch and the park ticket; costs less than doing it yourself without a JR Pass.","https://www.klook.com/en-US/activity/28811-snow-monkey-tour-tokyo/"),("Mt Fuji + Lake Kawaguchi day tour on Klook","Chureito Pagoda, Oshino Hakkai and the lake from Tokyo Station or Shinjuku; lunch not included.","https://www.klook.com/en-US/activity/93901-mtfuji-one-day-tour-tokyo/"),("Nikko + Kegon Falls day tour on Klook","Toshogu, Lake Chuzenji and the falls; from January on Tuesdays, Thursdays and Saturdays.","https://www.klook.com/en-US/activity/161643-nikko-classic-one-day-tour-depart-from-tokyo/"),("Hakone Freepass on Klook","For Hakone on your own this winter, with the ropeway replacement buses included.","https://www.klook.com/en-US/search/result/?query=hakone%20freepass")],   # 20 Dec BK01
 "osaka-winter-what-to-wear.html":[("Mt Rokko snow + Arima Onsen day trip on Klook","The one day you'd need waterproof shoes: about 10 hours from Osaka, snow play or a beginner ski lesson, then a hot spring.","https://www.klook.com/en-US/activity/177190-from-osaka-ski-snow-play-at-mt-rokko-arima-onsen-one-day-tour/"),("Osaka food tour, 12 dishes + 2 drinks, on Klook","A warm way to spend a cold evening; small group, 12:00 or 17:30.","https://www.klook.com/en-US/activity/149852-local-bar-hopping-food-tour-in-osaka/"),("Japan eSIM on Klook","Check the weather and the next underground exit from your phone.",_KS("japan esim"))],
 "osaka-winter-unique-things-to-book.html":[("Osaka Sumo Show in Shinsekai on Klook","Former sumo wrestlers, step into the ring, snacks and a drink included.","https://www.klook.com/en-US/activity/208451-sumo-show-experience-in-osaka-with-anime-ukiyo-e-gallery/"),("Mt Rokko snow + Arima Onsen day trip on Klook","About 10 hours from Osaka; snow play, sledding or a beginner ski lesson, then a hot spring.","https://www.klook.com/en-US/activity/177190-from-osaka-ski-snow-play-at-mt-rokko-arima-onsen-one-day-tour/"),("Osaka food tour, 12 dishes + 2 drinks, on Klook","Small group, 12:00 or 17:30, free cancellation up to 24 hours before.","https://www.klook.com/en-US/activity/149852-local-bar-hopping-food-tour-in-osaka/"),("Mochi pounding class on Klook","About an hour, indoors; eat it fresh with five toppings.","https://www.klook.com/en-US/activity/146179-for-adult-traditional-mochi-pounding-experience-with-tasting/")],
 "japan-what-to-book-before-you-go.html":[("Shinkansen tickets on Klook","Worth it for peak dates, big suitcases or a Fuji-side seat; otherwise the station is fine.",_KS("shinkansen")),("Shibuya Sky tickets on Klook","Pick your time slot; sunset goes first. The official site sells them too.",_KS("shibuya sky")),("Universal Studios Japan tickets on Klook","Only if USJ is in your plan; earlier is usually cheaper for your date.",_KS("universal studios japan")),("Japan eSIM plans on Klook","Data-only plans you install at home on Wi-Fi before you fly.",_KS("japan esim"))],
 "usj-tickets-what-to-book.html":[("Universal Studios Japan tickets on Klook","E-tickets for your date. USJ's own web store sells them too; either way, earlier is usually cheaper.",_KS("universal studios japan")),("USJ Express Pass on Klook","Some Express Passes come with a set entry time for Super Nintendo World.",_KS("universal studios japan express pass"))],
 "japan-esim-before-you-fly.html":[("Japan eSIM plans on Klook","Data-only plans you install at home on Wi-Fi; check the network and the daily full-speed amount.",_KS("japan esim")),("Sakura Mobile eSIM, SIM or pocket Wi-Fi","A Japan-based company on the docomo network, with unlimited-data plans and English support from its team in Japan, including airport counters.","https://www.sakuramobile.jp/lingcwei90-top")],

 "ikebukuro-station-which-exit.html":[("Sunshine Aquarium tickets on Klook","For Exit 35: buy the day ahead at weekends, when entry can be limited.",_KS("sunshine aquarium")),("Airport limousine bus tickets on Klook","The one-seat ride from Haneda or Narita with a big case; the bus counter sells them too.",_KS("limousine bus tokyo")),("Japan eSIM on Klook","Old and new exit names don't match here; a live map settles it.",_KS("japan esim"))],
 "ueno-station-which-exit.html":[("Keisei Skyliner tickets on Klook","The fast train from Narita to Keisei Ueno, booked in English; the station counter sells it too.",_KS("skyliner")),("Hotels in Ueno on Klook","Pick the side first: Asakusa exit for the Skyliner and lifts, Park side for the museums.","https://www.klook.com/en-US/search/result/?query=ueno%20hotel"),("Japan eSIM on Klook","JR and Keisei are separate stations; live maps make the 300 m change easy.",_KS("japan esim"))],
 "sapporo-everyday-eats-jingisukan-miso-ramen.html":[("Sapporo food tours on Klook","A Susukino evening with someone who orders the lamb barbecue and ramen with you.",_KS("sapporo food tour")),("Hotels in Sapporo on Klook","Stay near Susukino or Odori and Daruma is a short walk, even in snow.","https://www.klook.com/en-US/search/result/?query=sapporo%20hotel"),("Japan eSIM on Klook","Install it at home so maps work on Susukino's side streets.",_KS("japan esim"))],

 "kansai-airport-to-kyoto.html":[("HARUKA tickets on Klook","Buy online and pick up at the airport, or just use the ticket machines at Kansai Airport station.",_KS("haruka")),
   ("Japan eSIM on Klook","Set it up before you fly so maps work the moment you land.",_KS("japan esim"))],
 "tokyo-station-coin-lockers.html":[("Narita or Haneda airport transfers on Klook","A car from the airport straight to your hotel, so the big case never needs a locker at all.",_KS("tokyo airport transfer")),("Narita Express (N'EX) tickets on Klook","If you are coming in from Narita: a reserved seat with luggage space, arriving on the underground platforms where the quieter B4 lockers are.",_KS("narita express")),("Japan eSIM on Klook","Check live locker availability and book the hotel delivery from the platform.",_KS("japan esim"))],
 "tokyo-airport-which-train.html":[("Narita Express (N'EX) tickets on Klook","Handy if you want a reserved seat sorted before you land.",_KS("narita express")),
   ("Keisei Skyliner tickets on Klook","The fastest train from Narita to Ueno.",_KS("skyliner")),
   ("Japan eSIM on Klook","Set it up before you fly so maps work the moment you land.",_KS("japan esim"))],
 "tokyo-to-kyoto-osaka-shinkansen.html":[("Shinkansen tickets on Klook","Compare e-tickets before your trip; station ticket machines also sell them on the day. Over New Year, every Nozomi is reserved-only.",_KS("shinkansen tokyo osaka")),("Hotels near Kyoto Station on Klook","Arrive with big bags and sleep a few minutes from the Shinkansen gates.",_KS("kyoto station hotel")),("Japan eSIM on Klook","Change your seat or check delays on the smartEX app on the move.",_KS("japan esim"))],
 "new-chitose-airport-to-sapporo.html":[("Private airport van on Klook","Door to door from New Chitose; enter your number of people AND large suitcases when you book.","https://www.klook.com/en-US/airport-transfers/service/cts-new-chitose-airport/"),("Japan eSIM on Klook","Set it up before you fly so maps work the moment you land.",_KS("japan esim"))],
 "haneda-late-arrival-first-night.html":[("Japan eSIM on Klook","Set it up before you fly, so you can call a taxi or check the last train the moment you land.",_KS("japan esim"))],
}
_BOOK_CSS='<style>.ctabook{display:block!important;width:100%!important;max-width:640px;margin:18px auto 6px!important;box-sizing:border-box;background:#C9553E;color:#fff!important;text-decoration:none!important;text-align:center;font-weight:800;font-size:17px!important;line-height:1.3!important;padding:15px 14px;border-radius:14px}.ctabook::after{content:none!important;display:none!important}.ctabook small{display:block;font-weight:600;font-size:13px!important;opacity:.9;margin-top:3px}.ctanote{font-size:12px;opacity:.7;text-align:center;margin:0 0 18px}.howbook{background:#FFF8EC;border:2px solid #221D19;border-radius:18px;padding:14px 16px;margin:24px 0;box-shadow:4px 4px 0 #FFD23F}.howbook b.t{display:block;font-size:17px;margin-bottom:6px}.howbook ul{list-style:none;padding:0;margin:0}.howbook li{padding:8px 0;border-top:1px dashed #d8cbb5}.howbook li:first-child{border-top:0}.howbook a{font-weight:800;color:#C9553E}.howbook span{display:block;font-size:14px;opacity:.85}.howbook small{display:block;font-size:12px;opacity:.7;margin-top:8px}.howbook.top{margin:18px 0 8px;background:#fff;border-color:#C9553E;box-shadow:4px 4px 0 #C9553E}.howbook.top b.t{font-size:19px}.howbook a.bk{display:inline-block;background:#C9553E;color:#fff!important;text-decoration:none!important;padding:9px 14px;border-radius:12px;font-size:15.5px;margin-bottom:4px}.howbook.top li{padding:10px 0}</style>'
# Ling 12 Dec: soft Trip Pack card at the end of every Hokkaido guide (before FAQ / keep-reading). No hard sell.
_HKD=("sapporo","otaru","niseko","hokkaido","furano","biei","asahiyama","yoichi","jozankei","chitose","hakodate")
_PACKCARD=('<div class="packcard"><a href="/shop/hokkaido-winter/"><img src="/shop/hokkaido-winter/img/feat.jpg" alt="Hokkaido in Winter: The Trip Pack" width="900" height="506" loading="lazy">'
 '<span><em>Going to Hokkaido this winter?</em><b>Hokkaido in Winter: The Trip Pack</b><i>Everything from this site and more in one PDF for your phone: survival tips, getting around, the crab guide and ready-made plans.</i><u>See inside · US$5.80 →</u></span></a></div>'
 '<style>.packcard{max-width:680px;margin:26px auto}.packcard a{display:block;background:#0b1828;color:#eaf2fa!important;border-radius:18px;overflow:hidden;text-decoration:none!important;box-shadow:4px 4px 0 #FFD23F;border:2px solid #221D19}'
 '.packcard a::after{content:none!important;display:none!important}.packcard img{display:block;width:100%;height:auto;margin:0;border-radius:0}.packcard span{display:block;padding:14px 18px 18px}'
 '.packcard em{display:block;font-style:normal;font-size:13px;color:#f2c46d;font-weight:700}.packcard b{display:block;font-size:19px;color:#fff;margin:2px 0 4px}.packcard i{display:block;font-style:normal;font-size:14.5px;color:#b9cadb;line-height:1.45}'
 '.packcard u{display:inline-block;text-decoration:none;background:#f2c46d;color:#2a1a00;font-weight:800;border-radius:999px;padding:8px 15px;margin-top:12px;font-size:15px}</style>')
if TRIP_PACK_URL:
    for _s in list(pages):
        if not any(k in _s for k in _HKD) or _s=="hokkaido.html" and False: continue
        _h,_c,_b=pages[_s]
        if 'class="packcard"' in _b: continue
        _cands=[mm.start() for mm in re.finditer(r'<section[^>]*aria-labelledby="h-(?:faq|more)"|<h2[^>]*id="h-(?:faq|more)"',_b)]
        _i=min(_cands) if _cands else _b.rfind('</main>')
        if _i>0: pages[_s]=(_h,_c,_b[:_i]+_PACKCARD+_b[_i:])
# Ling 20 Dec 18:26/18:31: bring the shopping guide into the Tokyo + Osaka guides (they already get Google traffic). One soft card before FAQ / keep-reading.
def _SHOPCARD(city):
    return ('<div class="shopcard"><a href="/shopping-guide/branded-luxury/?from=guide" onclick="try{gtag(\'event\',\'shop_entry\',{from:\'guide\',pos:\'card\',page:location.pathname})}catch(e){}">'
     '<span class="sc-ph" style="background-image:url(/shopping-guide/branded-luxury/img/'+("ginza.jpg" if city=="Tokyo" else "shinsaibashi-day.jpg")+')"></span>'
     '<span class="sc-tx"><em>Shopping in '+city+'?</em><b>Things Cheaper in Japan</b><i>Designer pieces that cost less here than in the US, and a few that don\'t. We checked 1,599 so you don\'t have to.</i><u>Free list of 50, no email →</u></span></a></div>'
     '<style>.shopcard{max-width:680px;margin:26px auto}.shopcard a{display:flex;background:#FFF7EC;color:#1d1915!important;border-radius:18px;overflow:hidden;text-decoration:none!important;border:2px solid #221D19;box-shadow:4px 4px 0 #E2382B}'
     '.shopcard a::after{content:none!important;display:none!important}.shopcard .sc-ph{flex:0 0 34%;background-size:cover;background-position:center;min-height:170px}.shopcard .sc-tx{display:block;padding:14px 18px 16px}'
     '.shopcard em{display:block;font-style:normal;font-size:13px;color:#E2382B;font-weight:800}.shopcard b{display:block;font-size:19px;margin:2px 0 4px}.shopcard i{display:block;font-style:normal;font-size:14.5px;color:#4A4037;line-height:1.45}'
     '.shopcard u{display:inline-block;text-decoration:none;background:#E2382B;color:#fff;font-weight:800;border-radius:999px;padding:8px 15px;margin-top:10px;font-size:15px}@media(max-width:520px){.shopcard a{flex-direction:column}.shopcard .sc-ph{min-height:140px}}</style>')
for _s in list(pages):
    _h,_c,_b=pages[_s]
    _city={"city-tokyo":"Tokyo","city-osaka":"Osaka"}.get(_c)
    if not _city or 'class="shopcard"' in _b or 'shopping-guide/branded-luxury' in _b: continue
    _cands=[mm.start() for mm in re.finditer(r'<section[^>]*aria-labelledby="h-(?:faq|more)"|<h2[^>]*id="h-(?:faq|more)"',_b)]
    _i=min(_cands) if _cands else _b.rfind('</main>')
    if _i>0: pages[_s]=(_h,_c,_b[:_i]+_SHOPCARD(_city)+_b[_i:])
TOPBOOK={"private-car-with-driver-japan-when-it-beats-a-tour-bus.html","tokyo-hands-on-experiences-to-book.html","noboribetsu-lake-toya-winter-things-to-book.html","hakodate-winter-things-to-book.html","kyoto-winter-experiences-to-book.html","osaka-winter-evenings-to-book.html","tokyo-winter-evenings-to-book.html","tokyo-rainy-day-indoor-things-to-book.html","otaru-winter-things-to-book.html","tokyo-snow-day-trips-to-book.html","sapporo-winter-evenings-to-book.html","hokkaido-winter-tours-to-book-beyond-sapporo.html","sapporo-winter-activities-to-book.html","mt-fuji-winter-day-tour-which-to-book.html","niseko-winter-tours-and-transfers-to-book.html","osaka-kyoto-winter-day-trips-to-book.html","tokyo-winter-day-trips-to-book.html","osaka-winter-unique-things-to-book.html","tokyo-winter-unique-things-to-book.html","sapporo-winter-day-trips-to-book.html","japan-what-to-book-before-you-go.html","usj-tickets-what-to-book.html","japan-esim-before-you-fly.html"}
# Ling 15 Dec 19:29 "直接做 getyourguide direct": GYG direct partner (T68PPNS; the Travelpayouts GYG request was declined).
# Western trip planners book on GYG, so it sits second in the website booking box, next to Klook. DMs keep the one Klook line.
# Ling 16 Dec 00:11: GYG application is STILL UNDER REVIEW (my mistake on 15 Dec). Keep everything, but OFF until approved.
GYG_ON=False
def _GYG(path,cmp): return f"https://www.getyourguide.com{path}?partner_id=T68PPNS&utm_medium=online_publisher&cmp={cmp}"
GYGBOOK={
 "asahiyama-zoo-in-winter-from-sapporo.html":("Asahiyama Zoo + Ningle Terrace winter bus tour on GetYourGuide","The same kind of day on GetYourGuide: about 10 hours from Sapporo in a small group, with the zoo and Furano's Ningle Terrace.","/sapporo-l32644/sapporo-biei-and-furano-flower-fields-and-blue-pond-tour-t695416/"),
 "sapporo-winter-day-trips-to-book.html":("Asahiyama Zoo + Ningle Terrace winter bus tour on GetYourGuide","If you usually book on GetYourGuide: about 10 hours from Sapporo in a small group, the zoo plus Ningle Terrace.","/sapporo-l32644/sapporo-biei-and-furano-flower-fields-and-blue-pond-tour-t695416/"),
 "sapporo-in-december-2026.html":("Asahiyama Zoo + Ningle Terrace winter bus tour on GetYourGuide","A full day out of Sapporo in a small group, if you prefer booking on GetYourGuide.","/sapporo-l32644/sapporo-biei-and-furano-flower-fields-and-blue-pond-tour-t695416/"),
 "furano-in-winter-from-sapporo.html":("Asahiyama Zoo + Ningle Terrace winter bus tour on GetYourGuide","No driving on snow: about 10 hours from Sapporo in a small group, ending at Ningle Terrace.","/sapporo-l32644/sapporo-biei-and-furano-flower-fields-and-blue-pond-tour-t695416/"),
 "biei-blue-pond-winter-from-sapporo.html":("Biei photo spots day tour on GetYourGuide","Biei's best-known stops in one day of about 10 hours from Sapporo, without working out the winter buses.","/sapporo-l32644/sapporo-hokkaido-biei-best-5-photo-spots-day-tour-t1175046/"),
 "noboribetsu-onsen-from-sapporo-day-trip-or-night.html":("Lake Toya, Noboribetsu + snowmobile day tour on GetYourGuide","Hell Valley and Lake Toya in one day from Sapporo, with a snowmobile stop.","/sapporo-l32644/hokkaido-seasonal-lake-toya-noboribetsu-jigokudani-valley-t912174/"),
 "otaru-from-sapporo-half-day-or-overnight.html":("Otaru + Hokkaido Shrine day trip on GetYourGuide","A guided day from Sapporo that covers Otaru and Hokkaido Shrine, for when you'd rather not plan the trains.","/sapporo-l32644/from-sapporo-otaru-and-hokkaido-shrine-day-trip-t1263702/"),
 "yoichi-whisky-distillery-from-otaru.html":("Nikka Yoichi guided tour + tasting on GetYourGuide","A 2-hour private guided visit with a tasting, if the free tour slots are full.","/yoichi-l155981/yoichi-whisky-heritage-tour-on-nikka-s-historic-coast-t1081095/"),
 "ice-fishing-near-sapporo-wakasagi.html":("Ice fishing + tempura tour on GetYourGuide","About 3.5 hours from Sapporo, your catch fried as tempura, with a pick-up option.","/sapporo-l32644/sapporo-ice-fishing-tour-with-tempura-pickup-option-t1376995/"),
 "lake-shikotsu-ice-festival-2027.html":("Lake Shikotsu Ice Festival tour on GetYourGuide","About 5.5 hours from Sapporo with festival admission included.","/chitose-l153746/from-sapporo-lake-shikotsu-ice-festival-tour-with-izakaya-t1547842/"),
 "sapporo-teine-ski-snowboard-or-sled.html":("Teine private ski or snowboard class on GetYourGuide","An all-inclusive private class at Teine with pick-up available, good for a first time on snow.","/sapporo-l32644/sapporo-teine-premium-small-group-all-inclusive-ski-day-t1164649/"),
 "sounkyo-ice-waterfall-festival-2027.html":("Icebreaker + Sounkyo Ice Festival day tour on GetYourGuide","A 12-hour day that pairs the Garinko icebreaker with the Sounkyo ice festival, with the long drives handled.","/monbetsu-l150917/hokkaido-icebreaker-garinko-gosounkyo-ice-festival-day-tour-t1460573/"),
 "sapporo-where-locals-eat.html":("Sapporo guided food tour on GetYourGuide","About 4 hours in a small group with 10+ dishes and drinks, then you know where to go back on your own.","/sapporo-l32644/sapporo-guided-food-tour-with-10-dishes-and-drinks-t1122901/"),
 "sapporo-everyday-eats-jingisukan-miso-ramen.html":("Sapporo ramen tasting tour on GetYourGuide","Three mini bowls of ramen with a guide, an easy way to try more than one style.","/sapporo-l32644/sapporo-ramen-tasting-tour-with-3-mini-bowls-of-ramen-t1206513/"),
}
for _s,(_t,_n,_p) in (GYGBOOK.items() if GYG_ON else []):
    _row=(_t,_n,_GYG(_p,"web-"+_s[:-5][:40]))
    if _s in BOOK: BOOK[_s]=list(BOOK[_s][:1])+[_row]+list(BOOK[_s][1:])
    else: BOOK[_s]=[_row]
# Ling 16 Dec 00:31 ("也可以，多一个选择"): Trip.com direct (approved 11 Dec, AID 11688076, SID 338285263) as one more hotel
# option on where-to-stay pages, after the Expedia/Klook rows. Link format from the Trip.com deeplink tool.
def _TRIP(path,sub): return f"https://www.trip.com{path}?Allianceid=11688076&SID=338285263&trip_sub1={sub}&trip_sub3=D22233514"
_TRIPCITY={"sapporo":("Sapporo","/hotels/sapporo-hotels-list-641/"),"osaka":("Osaka","/hotels/osaka-hotels-list-219/"),
 "tokyo":("Tokyo","/hotels/tokyo-hotels-list-228/"),"kyoto":("Kyoto","/hotels/kyoto-hotels-list-734/")}
TRIPBOOK={"sapporo-where-to-stay-first-trip.html":"sapporo","sapporo-in-december-2026.html":"sapporo",
 "osaka-hotels-by-budget.html":"osaka","nakazakicho-vs-umeda-hotel.html":"osaka","noda-osaka-base-for-umeda.html":"osaka",
 "tokyo-where-to-stay-first-trip.html":"tokyo","shibuya-quiet-base-yoyogi.html":"tokyo","tokyo-last-train-times-and-where-to-stay.html":"tokyo",
 "kyoto-where-to-stay-first-trip.html":"kyoto"}
# Ling 16 Dec 20:21 ("也可以开始放agoda了，priority agoda / expedia"): Agoda via CJ (approved 16 Dec; PID 101956438, evergreen
# deep link 17364407; 4% on departed stays, 1-day cookie). Website hotel rows: Expedia first, Agoda second, Trip.com after.
# DMs keep Expedia (7-day cookie suits people who book days after reading).
from urllib.parse import quote as _q
def _AGODA(path,sub): return "https://www.kqzyfj.com/click-101956438-17364407?url="+_q("https://www.agoda.com"+path,safe="")+"&sid="+_q(sub,safe="")
_AGCITY={"sapporo":"Sapporo","osaka":"Osaka","tokyo":"Tokyo","kyoto":"Kyoto","fukuoka":"Fukuoka","naha":"Naha","kanazawa":"Kanazawa","hakone":"Hakone"}
AGODABOOK=dict(TRIPBOOK); AGODABOOK.update({"fukuoka-where-to-stay-first-trip.html":"fukuoka","naha-where-to-stay-do-you-need-a-car.html":"naha",
 "kanazawa-where-to-stay-station-korinbo-higashi-chaya.html":"kanazawa","hakone-base-yumoto-gora-lake-ashi.html":"hakone"})
for _s,_c in TRIPBOOK.items():
    _nm,_pp=_TRIPCITY[_c]
    _row=(f"{_nm} hotels on Trip.com",f"One more place to compare {_nm} hotels, with prices and guest reviews; handy if you already use Trip.com.",_TRIP(_pp,"web-"+_s[:-5][:40]))
    _rs=list(BOOK.get(_s,[])); _hi=[i for i,r in enumerate(_rs) if re.search(r'\b(hotels?|stays?|rooms?)\b',r[0],re.I)]
    _rs.insert((_hi[0]+1) if _hi else len(_rs),_row); BOOK[_s]=_rs   # right after the first hotel row
for _s,_c in AGODABOOK.items():
    _nm=_AGCITY[_c]
    _row=(f"{_nm} hotels on Agoda",f"Compare {_nm} hotels and apartments with guest reviews; Agoda often has good rates for Asian travellers.",_AGODA(f"/city/{_c}-jp.html","web-"+_s[:-5][:40]))
    _rs=list(BOOK.get(_s,[])); _hi=[i for i,r in enumerate(_rs) if re.search(r'\b(hotels?|stays?|rooms?|ryokan)\b',r[0],re.I) and "Trip.com" not in r[0]]
    _rs.insert((_hi[0]+1) if _hi else len(_rs),_row); BOOK[_s]=_rs   # Expedia row, then Agoda, then Trip.com
# Ling 17 Dec 22:17: JRPass.com affiliate approved (HasOffers, aff_id 2587). Offers: 19 = JR Pass USD (1% national pass,
# 3% regional, 10% pocket wifi, 15% SIM; 28-day cookie), 20 = Regional Passes USD (3%). aff_sub = page slug.
# JRPass.com is a reseller (agency price, e.g. 7 days US$346 ≈ the ¥53,000 overseas-agency price); never call it official.
def _JRP(offer,sub): return f"https://click.jrpass.com/aff_c?offer_id={offer}&aff_id=2587&aff_sub={sub}"
JRPBOOK={
 "japan-rail-pass-when-it-pays.html":[("Japan Rail Pass on JRPass.com","For the trips where it pays (Tokyo to Hiroshima or Fukuoka and back inside 7 days). 7 days is US$346 there, the overseas-agency price; the official site sells it for ¥50,000.",19,1),
   ("Regional JR passes on JRPass.com","Kansai-Hiroshima, Hokkaido and Kyushu passes in one place, if you stay in one area.",20,99)],
 "tokyo-to-kyoto-osaka-shinkansen.html":[("Japan Rail Pass on JRPass.com","Only if you go on to Hiroshima or Fukuoka within 7 days; for Tokyo, Kyoto and Osaka alone, single tickets are cheaper.",19,1)],
 "shin-osaka-to-hiroshima-shinkansen.html":[("Japan Rail Pass on JRPass.com","Only if this ride is part of a longer loop from Tokyo inside 7 days; for one trip, a single ticket is cheaper.",19,99),
   ("Regional JR passes on JRPass.com","The Kansai-Hiroshima Area Pass covers this train and the Miyajima ferry for 5 days.",20,99)],
 "shin-osaka-to-hakata-shinkansen.html":[("Japan Rail Pass on JRPass.com","Only if this ride is part of a longer loop from Tokyo inside 7 days; for one trip, a single ticket is cheaper.",19,99)],
 "hakata-to-hiroshima-shinkansen-or-bus.html":[("Regional JR passes on JRPass.com","If you're riding more trains around Kyushu or Hiroshima, compare the area passes here.",20,99)],
 "japan-what-to-book-before-you-go.html":[("Japan Rail Pass on JRPass.com","Only for long loops like Tokyo to Hiroshima or Fukuoka and back in 7 days; check our pass guide first.",19,1)],
 "hokkaido-rail-pass-which-one-pays.html":[("Hokkaido Rail Pass on JRPass.com","Another place to buy the Hokkaido passes, priced in US dollars (5 days US$161).",20,1)],
 "hiroshima-miyajima-one-day.html":[("Regional JR passes on JRPass.com","The Kansai-Hiroshima Area Pass covers the bullet train and the Miyajima ferry for 5 days.",20,99)],
}
for _s,_lst in JRPBOOK.items():
    _rs=list(BOOK.get(_s,[]))
    for _t,_d,_o,_pos in _lst:
        _row=(_t,_d,_JRP(_o,"web-"+_s[:-5][:40]))
        _rs.insert(min(_pos,len(_rs)),_row)
    BOOK[_s]=_rs
for _s,_rows in BOOK.items():
    if _s not in pages: continue
    _h,_c,_b=pages[_s]
    if 'class="howbook"' in _b: continue
    _box='<div class="howbook"><b class="t">How to book</b><ul>'+"".join(f'<li><a href="{u}" rel="sponsored noopener" target="_blank">{html.escape(t)}</a><span>{html.escape(n)}</span></li>' for t,n,u in _rows)+'</ul><small>Booking through us helps keep these guides free. Same price for you, a coffee for us ☕ Thank you!</small></div>'
    if _s in TOPBOOK:
        # Ling 6 Dec: strong booking box at the top (right under the lede) and again at the end
        _top='<div class="wrap"><div class="howbook top"><b class="t">Book before you go</b><ul>'+"".join(f'<li><a class="bk" href="{u}" rel="sponsored noopener" target="_blank">{html.escape(t)}</a><span>{html.escape(n)}</span></li>' for t,n,u in _rows)+'</ul><small>Booking through us helps keep these guides free. Same price for you, a coffee for us ☕ Thank you!</small></div></div>'
        _bi=_b.find('<p class="byline wrap">'); _be=_b.find('</p>',_bi)+4 if _bi>=0 else -1
        _end=_b.rfind('</main>')
        if _be>4 and _end>0:
            _b=_b[:_be]+_top+_b[_be:_end]+'<div class="wrap">'+_box.replace('How to book','Ready to book?')+'</div>'+_b[_end:]
            pages[_s]=(_h,_c,_b+_BOOK_CSS); continue
    # Ling 11 Dec 22:54: the box after section 1 felt random ("突然跳出 how to book"). It now sits at the END of the
    # article, after the reader has the full picture, with a lead-in line; before the FAQ / keep-reading blocks.
    _box=_box.replace('<b class="t">How to book</b>','<b class="t">Ready to book?</b><p class="lead-in">If you\'d rather have it sorted before you fly, these are the ones we\'d pick for this trip:</p>')
    _cands=[mm.start() for mm in re.finditer(r'<section[^>]*aria-labelledby="h-(?:faq|more)"|<h2[^>]*id="h-(?:faq|more)"',_b)]
    _i=min(_cands) if _cands else _b.rfind('</main>')
    if _i>0:
        _b=_b[:_i]+_box+_b[_i:]
        _rows_end_button=False
        # Ling 11 Dec "December must monetize": ONE clear button at the end, where the reader has finished deciding.
        # Only the first (best) option; pages that already end with their own button (ctabook) are left alone.
        _end=_b.rfind('</main>')
        if False and 'class="ctabook' not in _b and _end>0:   # box is at the end now; no second button
            _t,_n,_u=_rows[0]
            _b=_b[:_end]+f'<div class="wrap endbook"><a class="ctabook" href="{_u}" rel="sponsored noopener" target="_blank">{html.escape(_t)} →<small>{html.escape(_n)}</small></a><p class="ctanote">Booking through this link helps keep our guides free, at no extra cost to you.</p></div>'+_b[_end:]
        pages[_s]=(_h,_c,_b+_BOOK_CSS)
# ---- MID-ARTICLE CTA (Ling 18 Dec 08:29: "看到价格这些了就穿插着 klook 活动 / CTA… 不然中间都没有CTA"):
# 236 of 268 guides only had booking links at the very end. Each guide now gets a booking card right after the
# section where the reader sees the prices (first table or ¥ figures), and a second one about two thirds down on
# longer guides, with a different offer. Offers come from the page's BOOK rows, else from the page's own affiliate
# lines. Pages that already have a booking link in the first half are left alone. No urgency wording.
_MB_CSS=('<style>.midbook{max-width:640px;margin:22px auto 26px;background:#FFF8EC;border:2px solid #221D19;border-radius:18px;padding:14px 16px 12px;box-shadow:4px 4px 0 #F0806A}'
 '.midbook small.l{display:block;font-weight:800;color:#C9553E;font-size:12px;letter-spacing:.05em;text-transform:uppercase}'
 '.midbook b{display:block;font-size:18px!important;line-height:1.3;margin:4px 0 4px;color:#221D19}.midbook p{margin:0 0 10px!important;font-size:15px!important;line-height:1.45!important;color:#4a403a}'
 '.midbook a.go{display:block;background:#C9553E;color:#fff!important;text-decoration:none!important;text-align:center;font-weight:800;font-size:16px;padding:12px 10px;border-radius:12px}'
 '.midbook a.go::after{content:none!important;display:none!important}.midbook i{display:block;font-style:normal;font-size:11.5px;opacity:.65;text-align:center;margin-top:6px}</style>')
def _mb_partner(t,u):
    m=re.search(r'\bon ([A-Z][\w.]*(?: ?[A-Z][\w.]*)?)\s*$',t)
    if m: return m.group(1)
    for k,v in (("klook","Klook"),("tpx.lu","Klook"),("expedia","Expedia"),("agoda","Agoda"),("trip.com","Trip.com"),("jrpass","JRPass.com"),("airalo","Airalo"),("kkday","KKday"),("radicalstorage","Radical Storage"),("ecbo","ecbo cloak"),("welcomepickups","Welcome Pickups")):
        if k in u.lower(): return v
    return "the booking site"
def _mb_kind(t):
    tl=t.lower()
    if re.search(r'esim|sim card|pocket wifi|wifi',tl): return "esim"
    if re.search(r'tour|day trip|guided|cruise|excursion',tl): return "tour"
    if re.search(r'\bhotels?\b|ryokans?|where to stay|\bstays? (in|near)|-hotel|hotel(%20|\+|/)',tl): return "hotel"
    if re.search(r'rail pass|\bpass(es)?\b|shinkansen|train|skyliner|express|transfer|airport van|limousine|bus ticket|ferry',tl): return "move"
    if re.search(r'buffet|dinner|lunch|restaurant|table|bbq|course|omakase|kaiseki',tl): return "food"
    return "ticket"
_MB_NOTE={"hotel":"Compare prices, locations and guest reviews before you book.","esim":"Set it up before you fly, so maps and train apps work the moment you land.",
 "tour":"A guided option with the transport sorted, if you'd rather not plan this part yourself.","ticket":"Check prices, dates and what's included before you go.",
 "food":"Check prices, times and what's included before you go.","move":"Check prices, times and what's included before you go."}
_MB_RANK={"tour":0,"ticket":0,"food":0,"move":1,"hotel":2,"esim":3}
_MB_LAB={"tour":"Prefer someone else to plan it?","food":"Book a table","ticket":"Book ahead","hotel":"Where to stay","move":"Getting there","esim":"Before you fly"}
_MB_BTN={"hotel":"Check prices on {p} →","esim":"See plans on {p} →"}
def _mb_offers(slug,b):
    out=[]
    for t,n,u in BOOK.get(slug,[]):
        if "getyourguide" in u and not GYG_ON: continue
        out.append((re.sub(r'\s+on [A-Z][\w.]*(?: ?[A-Z][\w.]*)?\s*$','',t),n,u,_mb_partner(t,u)))
    if out: return out
    for m in re.finditer(r'<(p|li)\b[^>]*>(.*?)</\1>',b,re.S):
        blk=m.group(2)
        if '<p' in blk or '<li' in blk: continue
        for a in re.finditer(r'<a href="([^"]+)" rel="sponsored[^"]*"[^>]*>(.*?)</a>',blk,re.S):
            at=html.unescape(re.sub(r'<[^>]+>','',a.group(2))).strip()
            if at.endswith('→') or len(at)<8: continue        # hotel teaser lines without a name
            u=html.unescape(a.group(1)); p=_mb_partner(at,u)
            t=re.sub(r'\s+on [A-Z][\w.]*(?: ?[A-Z][\w.]*)?\s*$','',at); t=re.sub(r'^(a|an|the)\s+','',t,flags=re.I); t=t[:1].upper()+t[1:]
            k=_mb_kind(at+" "+u); n=_MB_NOTE[k]
            if blk.count('<a ')==1 and k not in ("esim","hotel"):
                rest=html.unescape(re.sub(r'<[^>]+>','',blk)).strip()
                rest=re.sub(r'^[^\w¥(]+','',rest).strip(" :—-")
                if 30<=len(rest)<=200 and not re.search(r'\b(also check|see our|see the|here|below|above)\s*$',rest,re.I): n=rest if rest[-1:] in '.!?' else rest+'.'
            out.append((t,n,u,p))
    seen=set(); res=[]
    for o in out:
        if o[2] in seen: continue
        seen.add(o[2]); res.append(o)
    return res
def _mb_card(o):
    t,n,u,p=o; k=_mb_kind(t+" "+u)
    btn=_MB_BTN.get(k,"See prices on {p} →").format(p=p)
    return (f'<div class="wrap"><div class="midbook" data-kind="{k}"><small class="l">{_MB_LAB[k]}</small><b>{html.escape(t)}</b>'
            +(f'<p>{html.escape(n)}</p>' if n else '')
            +f'<a class="go" href="{html.escape(u)}" rel="sponsored noopener" target="_blank" data-partner="{_MB_PT.get(p,re.sub(r"[^a-z]","",p.lower()))}">{html.escape(btn)}</a>'
            +'<i>Affiliate link: same price for you, and it helps keep these guides free.</i></div></div>')
# ---- TRIP SECTIONS (Ling 20 Dec ~18:50: "title / header 可以有点颜色…分段，容易看…一些highlight也能做点不同…不是一个tone密密麻麻"):
# booking pages mark each trip as <section class="wrap sec trip tN"> with <span class="tnum">N</span> in the h2, labels <b class="lab how|tour|know">
# and highlights <mark class="hl">; this CSS is added to any page that uses them.
_TRIP_CSS=('<style>.sec.trip{--tc:#C9553E;--tb:#FFF4EE;background:var(--tb)!important;border-radius:20px;border-top:6px solid var(--tc);padding:22px 20px 12px!important;margin:30px auto!important}'
 '.sec.trip.t2{--tc:#2A7F8E;--tb:#EEF7F8}.sec.trip.t3{--tc:#5B5FB0;--tb:#F2F2FB}.sec.trip.t4{--tc:#4E8A3E;--tb:#F1F7EE}'
 '.sec.trip h2{color:var(--tc)!important;display:flex;align-items:flex-start;gap:10px}.sec.trip h2 .tnum{flex:0 0 34px;height:34px;border-radius:50%;background:var(--tc);color:#fff;font-size:18px;line-height:34px;text-align:center;margin-top:2px}'
 'b.lab{display:inline-block;font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;padding:3px 10px;border-radius:999px;margin-right:6px;color:#fff;background:#221D19;vertical-align:1px}'
 'b.lab.how{background:var(--tc,#C9553E)}b.lab.tour{background:#221D19}b.lab.know{background:#F2B33D;color:#221D19}'
 'mark.hl{background:linear-gradient(transparent 50%,#FFE08A 50%);color:inherit;padding:0 2px}</style>')
for _s in list(pages):
    _h,_c,_b=pages[_s]
    if 'class="wrap sec trip' in _b and '.sec.trip{' not in _b: pages[_s]=(_h,_c,_b+_TRIP_CSS)
_MB_PT={"Klook":"klook","Expedia":"expedia","Agoda":"agoda","Trip.com":"tripcom","JRPass.com":"jrpass","Airalo":"esim","KKday":"kkday"}
MIDBOOK_LOG=[]
for _s in list(pages):
    _h,_c,_b=pages[_s]
    if 'class="midbook' in _b:
        if '.midbook{' not in _b: pages[_s]=(_h,_c,_b+_MB_CSS)   # 20 Dec: pages with hand-placed per-trip cards still need the card CSS
        continue
    _sec=[mm.start() for mm in re.finditer(r'<section class="wrap sec"[^>]*aria-labelledby="h-(?!faq|more|one|book)',_b)]
    if len(_sec)<3: continue
    _ends=[_b.find(x) for x in ('aria-labelledby="h-book"','class="onemore','class="howbook','class="packcard','aria-labelledby="h-more"','aria-labelledby="h-faq"') if _b.find(x)>_sec[0]]
    _endz=min(_ends) if _ends else _b.rfind('</main>')
    _sec=[x for x in _sec if x<_endz]
    if len(_sec)<3: continue
    _aff=[mm.start() for mm in re.finditer(r'rel="sponsored',_b)]
    _half=_sec[len(_sec)//2]
    if any(_sec[0]<=a<_half for a in _aff): continue           # already has a booking link in the first half
    _off=_mb_offers(_s,_b)
    if not _off: continue
    if not re.search(r'where-to-stay|hotel|ryokan|stay',_s): _off=sorted(_off,key=lambda o:_MB_RANK[_mb_kind(o[0]+" "+o[2])])
    _main=[o for o in _off if _mb_kind(o[0]+" "+o[2])!="esim"] or _off
    _bounds=_sec+[_endz]
    def _secbody(i): return _b[_bounds[i]:_bounds[i+1]]
    # slot A: after the first section showing prices
    _ia=next((i for i in range(len(_sec)) if re.search(r'<table|¥\s?\d',_secbody(i))),1)
    _ia=min(_ia,len(_sec)-2)
    _slots=[(_ia,_main[0])]
    if len(_sec)>=5:
        _ib=max(_ia+2,round(len(_sec)*0.65))
        _rest=[o for o in _off if o[2]!=_main[0][2]]
        _rest=[o for o in _rest if _mb_kind(o[0]+" "+o[2])!="esim"] or _rest
        if _ib<=len(_sec)-2 and _rest: _slots.append((_ib,_rest[0]))
    for _i,_o in sorted(_slots,reverse=True):
        _p=_bounds[_i+1]
        _b=_b[:_p]+_mb_card(_o)+_b[_p:]
    MIDBOOK_LOG.append((_s,len(_sec),[(i,o[0],o[3]) for i,o in _slots]))
    pages[_s]=(_h,_c,_b+_MB_CSS)
_HUNG={x["food"]+".html" for x in (_HST if "_HST" in dir() else [])}
for _s,_m in list(GMETA.items()):
    if _s not in pages: continue
    _h,_c,_b=pages[_s]
    if 'kr-chips' in _b: continue
    _sts=(_m.get("stations") or _ST.get(_s[:-5]) or [])
    _pool=[]
    for _st in _sts[:2]:
        for o in _CL.get(_st,[]):
            if o!=_s and o not in _pool: _pool.append(o)
    _same=[k for k,g in sorted(GMETA.items(),key=lambda kv:kv[1].get("date",""),reverse=True) if g.get("city")==_m.get("city") and k!=_s and k not in _pool]
    _pool.sort(key=_rank); _same.sort(key=_rank)
    _chips=""
    if _pool:
        _lab=_sts[0] if any(w in _sts[0] for w in ("Airport","Station","Day trips")) else _sts[0]+" Station"
        _chips='<p class="kr-lab">More for '+html.escape(_lab)+'</p><div class="kr-chips">'
        _hdone=False
        for o in _pool[:5]:
            if not _hdone and _rank(o)>=3: _chips+='<a class="y" href="hungry.html">Food near the station</a>'; _hdone=True
            _chips+=f'<a href="{o}">{html.escape(_short(GMETA[o]["title"]))}</a>'
        if not _hdone: _chips+='<a class="y" href="hungry.html">Food near the station</a>'
        _chips+='</div>' 
    elif _same:
        _chips='<p class="kr-lab">More in '+html.escape(_m.get("city",""))+'</p><div class="kr-chips">'+"".join(f'<a href="{o}">{html.escape(_short(GMETA[o]["title"]))}</a>' for o in _same[:5])+'</div>'
    if _chips:
        _qm=re.search(r'<div class="quick-answer">.*?</div>',_b,re.S)
        _i=_qm.end() if _qm else (_b.find('</h1>')+5 if _b.find('</h1>')>0 else -1)
        if _i>0: _b=_b[:_i]+_chips+_b[_i:]
    _nx=[o for o in (_pool+_same) if _rank(o)<9][:1]
    if _nx:
        o=_nx[0]; g=GMETA[o]
        _card=f'<a class="kr-next" href="{o}"><img src="{_thumb(g)}" alt="{html.escape(g.get("hero_alt",g["title"]))}" width="96" height="96" loading="lazy"><span><small>Next up</small><b>{html.escape(g["title"])}</b><span>{html.escape((g.get("card") or g.get("desc",""))[:90])}</span></span></a>'
        _hs=[mm.start() for mm in re.finditer(r'<h2[\s>]',_b)]
        _hdr=_b.find('kr-chips')
        _hs=[x for x in _hs if x>_hdr]
        if len(_hs)>=3: _b=_b[:_hs[2]]+_card+_b[_hs[2]:]
    # thumbs in "More around" lists
    def _addimg(mm):
        o=mm.group(1)
        return f'<li><a href="{o}"><img src="{_thumb(GMETA[o],200)}" alt="{html.escape(GMETA[o].get("hero_alt") or GMETA[o]["title"])}" width="64" height="64" loading="lazy">' if o in GMETA else mm.group(0)
    _b=re.sub(r'<li><a href="([a-z0-9-]+\.html)">',_addimg,_b)
    # Ling 5 Dec: more related reading at the end of every guide
    _used=set(_pool[:5] if _pool else _same[:5])|set(_nx)
    _kr=[o for o in dict.fromkeys(_pool+_same) if o not in _used and o in GMETA][:6]
    if len(_kr)<6: _kr+=[o for o in dict.fromkeys(_pool+_same) if o in GMETA and o not in _kr][:6-len(_kr)]
    if len(_kr)>=3 and 'keep-reading' not in _b:
        _kh='<div class="wrap sec keep-reading"><h2>Keep reading: more '+html.escape(_m.get("city","") or "Japan")+' guides</h2><div class="kgrid">'+"".join(f'<a href="{o}"><img src="{_thumb(GMETA[o])}" alt="{html.escape(GMETA[o].get("hero_alt") or GMETA[o]["title"])}" width="400" height="250" loading="lazy"><b>{html.escape(GMETA[o]["title"])}</b></a>' for o in _kr)+'</div></div>'
        _fi=_b.find('<div class="wrap sec follow-us"')
        if _fi<0: _fi=_b.rfind('</main>')
        if _fi>0: _b=_b[:_fi]+_kh+_b[_fi:]
    pages[_s]=(_h,_c,_b+_KR_CSS)
_CITYK={"city-osaka":"Osaka","city-tokyo":"Tokyo","city-kyoto":"Kyoto","city-kanazawa":"Kanazawa","city-sapporo":"Sapporo","city-fukuoka":"Fukuoka"}
for _s,(_h,_c,_b) in list(pages.items()):
    if 'keep-reading' in _b or _s.split('.')[0] in ("osaka","tokyo","kyoto","kanazawa","sapporo","fukuoka","hokkaido","hiroshima","nagoya","nara","okinawa","japan","index","guides","stations","hungry","about","privacy","disclosure","data-deletion","404"): continue
    _cy=_CITYK.get(_c) or (GMETA.get(_s,{}).get("city"))
    if not _cy: continue
    _kr=[k for k,g in sorted(GMETA.items(),key=lambda kv:_rank(kv[0])) if g.get("city")==_cy and k!=_s][:6]
    if len(_kr)<3: _kr+=[k for k in sorted(GMETA,key=_rank) if k!=_s and k not in _kr][:6-len(_kr)]
    _kh='<div class="wrap sec keep-reading"><h2>Keep reading: more '+html.escape(_cy)+' guides</h2><div class="kgrid">'+"".join(f'<a href="{o}"><img src="{_thumb(GMETA[o])}" alt="{html.escape(GMETA[o].get("hero_alt") or GMETA[o]["title"])}" width="400" height="250" loading="lazy"><b>{html.escape(GMETA[o]["title"])}</b></a>' for o in _kr)+'</div></div>'
    _fi=_b.find('<div class="wrap sec follow-us"')
    if _fi<0: _fi=_b.rfind('</main>')
    if _fi>0: pages[_s]=(_h,_c,_b[:_fi]+_kh+_b[_fi:])
# ---- Follow block (Ling 25 Nov: grow FB to 5,000 followers; turn website readers into followers)
_FOLLOW=('<section class="wrap sec follow-us" aria-label="Follow Japan by Station"><p><b>Planning Japan?</b> We share one useful station tip a day, plus December markets and lights. '
         '<a class="fb" href="https://www.facebook.com/1512969825226649" target="_blank" rel="noopener">Follow on Facebook</a> '
         '<a class="ig" href="https://www.instagram.com/japanbystation/" target="_blank" rel="noopener">Instagram</a></p></section>')
for _s in GMETA:
    _h,_c,_b=pages[_s]
    if 'follow-us' in _b: continue
    _i=_b.find('<section class="wrap sec faq"')
    pages[_s]=(_h,_c,(_b[:_i]+_FOLLOW+_b[_i:]) if _i>=0 else _b+_FOLLOW)
# ---- First-screen value + tip toast + scroll tracking (Ling 25 Nov: avg engagement ~1 s from social clicks)
_TTJS='<script>(function(){try{var t=document.getElementById("tiptoast");if(t){var shown=false;function show(){if(shown)return;shown=true;try{if(sessionStorage.getItem("jbs_tt"))return}catch(e){}t.hidden=false;try{sessionStorage.setItem("jbs_tt","1")}catch(e){};if(window.gtag&&getComputedStyle(t).display!=="none")gtag("event","tip_shown")}setTimeout(function(){if((document.documentElement.scrollTop||0)<200)show()},7000);window.addEventListener("scroll",function(){if(shown&&(document.documentElement.scrollTop||0)>600)t.hidden=true},{passive:true});t.querySelector(".tt-x").onclick=function(){t.hidden=true}}var marks=[25,50,75],done={};window.addEventListener("scroll",function(){var h=document.documentElement,p=(h.scrollTop+innerHeight)/h.scrollHeight*100;marks.forEach(function(m){if(p>=m&&!done[m]){done[m]=1;if(window.gtag)gtag("event","scroll_depth",{percent:m})}})},{passive:true});setTimeout(function(){if(window.gtag)gtag("event","engaged_15s")},15000)}catch(e){}})();</script>'
def _plain(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x))).strip()
def _first_sents(t,n=2,maxc=230):
    ss=re.split(r'(?<=[.!?])\s+',t); out=''
    for x in ss[:n]:
        if len(out)+len(x)>maxc and out: break
        out=(out+' '+x).strip()
    # never end the quick answer on a question with its answer cut off (SEO audit 6 Dec)
    if out.endswith('?') and len(ss)>n and ss[n-1] in out:
        nxt=ss[n]
        if len(out)+len(nxt)<=maxc+140: out=(out+' '+nxt).strip()
        else: out=out[:out.rfind(ss[n-1])].strip() or out
    return out
for _s,_m in GMETA.items():
    _h,_c,_b=pages[_s]
    if 'quick-answer' in _b: continue
    _q=''
    _mv=re.search(r'id="h-v".*?class="tipbox"[^>]*>(.*?)</div>',_b,re.S)
    if _mv: _q=re.sub(r'^We suggest:\s*','',_plain(_mv.group(1)))
    if not _q:
        _ml=re.search(r'<p class="lede[^"]*">(.*?)</p>',_b,re.S)
        if _ml: _q=_plain(_ml.group(1))
    _q=_first_sents(_q) if _q else ''
    if _q: _q=_q[0].upper()+_q[1:]
    _tip=''
    _mb=re.search(r'id="h-book".*?<li>(.*?)</li>',_b,re.S)
    if _mb: _tip=_first_sents(_plain(_mb.group(1)),1,170)
    elif _m.get("keyfacts"): _tip=_first_sents(_plain(str(_m["keyfacts"][0])),1,170)
    if len(_tip)>120:   # keep the toast small: cut at a natural break
        _cut=max(_tip.rfind(x,0,118) for x in (': ',', ',' (',' — ',' – '))
        _tip=(_tip[:_cut] if _cut>40 else _tip[:115].rsplit(' ',1)[0]).rstrip(' :,(–—')+'…'
    _tiplink='<a href="#h-book">More ↓</a>' if 'id="h-book"' in _b else ''

    if _q:
        _more='<a href="#h-v">Why we say this ↓</a>' if 'id="h-v"' in _b else ''
        _card=f'<div class="quick-answer"><b>In short</b><p>{html.escape(_q)}</p>{_more}</div>'
        _i=_b.find('</h1>')
        if 0<_i<_b.find('</header>'):
            _b=_b[:_i+5]+_card+_b[_i+5:]
    if _tip:
        _b+=f'<div class="tiptoast" id="tiptoast" hidden><button class="tt-x" aria-label="Close tip" type="button">×</button><b>Good to know</b><span>{html.escape(_tip)} {_tiplink}</span></div>'
    _b+=_TTJS
    pages[_s]=(_h,_c,_b)
# older hand-built guides, so they show in lists
LEGACY=[{"slug":"osaka-where-to-stay.html","title":"Where to stay in Osaka: Namba, Umeda or Tennoji?","card":"Three areas on one red subway line. What's outside each door, and who each one suits.","city":"Osaka","cat":"Where to stay","tag":"coral","hero":30037377,"date":"2026-11-22","keyword":"OSAKA"},
        {"slug":"namba.html","title":"Things to do around Namba, all within a 15-minute walk","card":"The canal, the food streets and the shopping arcades, with walking times from Exit 14.","city":"Osaka","cat":"Things to do","tag":"sun","hero":35183439,"date":"2026-11-22","keyword":"NAMBA"},
        {"slug":"kansai-airport-to-osaka.html","title":"Kansai Airport to Osaka: which train for your hotel","card":"Nankai or JR? Pick the line that stops at your hotel and skip the transfer.","city":"Osaka","cat":"Getting there","tag":"sky","hero":39466513,"date":"2026-11-22","keyword":"AIRPORT"}]
ALLG=sorted(list(GMETA.values())+LEGACY, key=lambda g:(g.get("date",""),g.get("order",0)), reverse=True)
def _card(g):
    img=_thumb(g,900)  # 6 Dec SEO: hero can be a full URL (Wikimedia), not only a Pexels id
    d=g.get("date",""); 
    try:
        import datetime as __d; dd=__d.date.fromisoformat(d).strftime("%-d %b %Y")
    except Exception: dd=d
    return (f'<a class="post" href="{g["slug"]}"><div class="post-img"><img src="{img}" alt="{html.escape(g.get("hero_alt",g["title"]))}" loading="lazy"></div>'
            f'<div class="post-tx"><span class="tag tag-{g.get("tag","coral")}">{html.escape(g["cat"])}</span><h3>{html.escape(g["title"])}</h3><p>{html.escape(g["card"])}</p><small>{g["city"]} · checked {dd}</small></div></a>')
# home: "Start with your situation" (3 hand-picked guides) + latest 6 (excluding those 3) + city counts
SITUATIONS=[("namba-5000-yen-private-room.html","My hotel budget is ¥5,000 a night.",31728406,"A compact hotel room","What ¥5,000 really buys near Namba on a weeknight vs a Saturday."),
            ("osaka-night-owls.html","We'll be out late and want to walk back to the hotel.",37619882,"People walking through an Osaka izakaya street at night","Where to sleep so the last train doesn't matter."),
            ("osaka-four-friends.html","We're 4 friends. Can we all stay together?",11062799,"Three beds in one apartment room","One apartment or two hotel rooms: how we'd decide.")]
_live=set(GMETA)|{g["slug"] for g in LEGACY}
_sit=[x for x in SITUATIONS if x[0] in _live]
_sith=""
if _sit:
    _sith='<section class="wrap sec" aria-labelledby="h-sit"><div class="sec-h"><span class="tape t-coral">Start here</span><h2 id="h-sit">Start with your situation</h2></div><div class="situations">'
    for slug,q,ph,alt,sub in _sit:
        _sith+=(f'<a class="sit" href="{slug}"><div class="sit-img"><img src="https://images.pexels.com/photos/{ph}/pexels-photo-{ph}.jpeg?auto=compress&cs=tinysrgb&w=700" alt="{html.escape(alt)}" loading="lazy"></div>'
                f'<div class="sit-tx"><q>{html.escape(q)}</q><p>{html.escape(sub)}</p><span class="sit-go">Read the answer →</span></div></a>')
    _sith+='</div></section>'
_used={x[0] for x in _sit}
_latest=[g for g in ALLG if g["slug"] not in _used][:6]
_h=pages["index.html"]
_body=re.sub(r'(<div class="posts">).*?(</div>\s*</section>)', lambda m: m.group(1)+''.join(_card(g) for g in _latest)+m.group(2), _h[2], count=1, flags=re.S)
_body=_body.replace('{{SITUATIONS}}',_sith)
def _cnt(c):
    n=sum(1 for g in ALLG if g["city"]==c); return f"{n} guide{'s' if n!=1 else ''} →"
_cities=[]
for _g in ALLG:
    if _g["city"] not in _cities and _g["city"]!="Japan": _cities.append(_g["city"])
_CITYIMG={"Osaka":"dotonbori","Tokyo":"tokyo","Kyoto":"kyoto","Hokkaido":"hokkaido","Nara":"nara"}
_cc=""
for _c,_sl,_n in sorted([(c,cslug(c),sum(1 for g in ALLG if g["city"]==c)) for c in _cities], key=lambda x:-x[2]):
    _hh=str(next(g["hero"] for g in ALLG if g["city"]==_c))
    _im=purl(_CITYIMG[_c],800) if _c in _CITYIMG else (_hh if _hh.startswith("http") else f'https://images.pexels.com/photos/{_hh}/pexels-photo-{_hh}.jpeg?auto=compress&cs=tinysrgb&w=800')
    _cc+=f'<a class="city2 live" href="{_sl}.html"><img src="{_im}" alt="Travel guides for {_c}, Japan" loading="lazy"><span><b>{_c}</b><small>{_cnt(_c)}</small></span></a>'
for _c,_lab in (("Kyoto","Up next"),("Hokkaido","On our list")):
    if _c not in _cities: _cc+=f'<div class="city2"><img src="{purl(_CITYIMG[_c],800)}" alt="Travel guides for {_c}, Japan" loading="lazy"><span><b>{_c}</b><small>{_lab}</small></span></div>'
_body=re.sub(r'<div class="cities2">.*?</div>\s*</section>', lambda m:'<div class="cities2">'+_cc+'</div>\n  </section>', _body, count=1, flags=re.S)
_tok=sum(1 for g in ALLG if g["city"]=="Tokyo")
_tc=(f'<a class="city2 live" href="guides.html#tokyo"><img src="{purl("tokyo",800)}" alt="Shibuya Crossing at twilight" loading="lazy"><span><b>Tokyo</b><small>{_cnt("Tokyo")}</small></span></a>' if _tok else
     f'<div class="city2"><img src="{purl("tokyo",800)}" alt="Shibuya Crossing at twilight" loading="lazy"><span><b>Tokyo</b><small>Writing now</small></span></div>')

# HOME REDESIGN (Ling, 30 Nov 19:37: "the main website shouldn't be a wall of text; give it a spot that pops out")
def _himg(g,w=1000):
    h=str(g.get("hero",""))
    return h if h.startswith("http") else f'https://images.pexels.com/photos/{h}/pexels-photo-{h}.jpeg?auto=compress&cs=tinysrgb&w={w}'
# Ling 30 Dec 18:47: Christmas is over: evergreen + what can be booked + January to March first
SPOTLIGHT=[("japan-what-to-book-before-you-go","Book before you go"),("hokkaido-winter-festivals-2027","January to March"),("japan-cherry-blossom-2027-when-and-where","Spring 2027"),("nabana-no-sato-illumination-2026","Winter lights")]
_sp=[(GMETA[s+".html"],b) for s,b in SPOTLIGHT if (s+".html") in GMETA]
_spot=""
if _sp:
    _slides="".join(f'<a class="sl" href="{g["slug"]}" style="background-image:linear-gradient(180deg,rgba(20,14,30,0) 30%,rgba(20,14,30,.88) 100%),url(\'{_himg(g,1100)}\')"><span class="sl-b">{html.escape(b)}</span><b class="sl-t">{html.escape(g["title"])}</b><span class="sl-p">{html.escape(g.get("card",""))}</span><span class="sl-go">Read in 2 min →</span></a>' for g,b in _sp)
    _dots="".join(f'<i data-i="{i}"></i>' for i in range(len(_sp)))
    _spot=f'''<section class="wrap sec spot" aria-label="This month in Japan"><div class="sec-h"><span class="tape t-sun">December in Japan</span><h2>This month in Japan</h2></div><div class="slides" id="slides">{_slides}</div><div class="dots" id="dots">{_dots}</div></section>
<section class="wrap sec tools" aria-label="Quick tools"><a class="tool t1" href="hungry.html"><span class="tool-i">🍜</span><b>Hungry at the station?</b><small>3 food picks near you, right now</small><span class="tool-go">Show me →</span></a><a class="tool t2" href="stations.html"><span class="tool-i">🚉</span><b>Station cheat sheets</b><small>Which exit, food and lockers</small><span class="tool-go">Open →</span></a></section>'''
_hcss='''<style>
.spot .slides{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:none;padding:4px 2px 8px}
.spot .slides::-webkit-scrollbar{display:none}
.spot .sl{flex:0 0 88%;max-width:560px;min-height:420px;scroll-snap-align:start;border-radius:22px;background-size:cover;background-position:center;color:#fff;text-decoration:none;display:flex;flex-direction:column;justify-content:flex-end;padding:22px;box-shadow:0 10px 30px rgba(40,25,60,.18);position:relative}
.spot .sl-b{position:absolute;top:16px;left:16px;background:#FFD23F;color:#221D19;font-weight:800;font-size:13px;padding:6px 12px;border-radius:999px;border:2px solid #221D19}
.spot .sl-t{font-size:25px;line-height:1.2;margin-bottom:8px;text-shadow:0 2px 10px rgba(0,0,0,.35)}
.spot .sl-p{font-size:15px;opacity:.92;line-height:1.45;margin-bottom:14px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.spot .sl-go{align-self:flex-start;background:#fff;color:#221D19;font-weight:800;padding:10px 16px;border-radius:999px;font-size:15px}
.spot .dots{display:flex;gap:8px;justify-content:center;margin-top:6px}.spot .dots i{width:8px;height:8px;border-radius:50%;background:#d9cfe6;display:block}.spot .dots i.on{background:#F0806A;width:22px;border-radius:6px}
.tools{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.tool{border:2px solid #221D19;border-radius:18px 14px 20px 13px/14px 19px 13px 18px;padding:16px 14px;text-decoration:none;color:#221D19;display:flex;flex-direction:column;gap:4px;box-shadow:4px 4px 0 #221D19}
.tool.t1{background:#FFD23F}.tool.t2{background:#BFEAE6}
.tool-i{font-size:30px}.tool b{font-size:17px;line-height:1.2}.tool small{font-size:13px;opacity:.8}.tool-go{margin-top:6px;font-weight:800;font-size:14px}
.home-rail .posts{display:flex!important;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;padding:4px 2px 10px;grid-template-columns:none!important}
.home-rail .posts::-webkit-scrollbar{display:none}
.home-rail .post{flex:0 0 74%;max-width:340px;scroll-snap-align:start}
.home-rail .post p{display:none}
.home-rail .post h3{font-size:17px}
.home-rail .sec-h .swipe{font-size:13px;font-weight:700;opacity:.6;margin-left:auto}
.situations{display:flex!important;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;grid-template-columns:none!important}
.situations::-webkit-scrollbar{display:none}
.situations .sit{flex:0 0 78%;max-width:360px;scroll-snap-align:start}
.team-card p.short{font-size:15px}
@media(min-width:900px){.spot .sl{flex-basis:48%}.home-rail .post{flex-basis:31%}.situations .sit{flex-basis:32%}}
</style>
<script>(function(){var s=document.getElementById("slides"),d=document.getElementById("dots");if(!s||!d)return;var n=s.children.length,i=0,t;function mark(){var w=s.children[0].getBoundingClientRect().width+12;i=Math.round(s.scrollLeft/w);[].forEach.call(d.children,function(x,k){x.classList.toggle("on",k===i)})}s.addEventListener("scroll",function(){clearTimeout(t);t=setTimeout(mark,80)});mark();
var auto=setInterval(function(){if(document.hidden)return;var w=s.children[0].getBoundingClientRect().width+12;i=(i+1)%n;s.scrollTo({left:i*w,behavior:"smooth"})},5000);["touchstart","mousedown","wheel"].forEach(function(e){s.addEventListener(e,function(){clearInterval(auto)},{passive:true})})})();</script>'''
_latest10=[g for g in ALLG if g["slug"] not in _used][:10]
_body=re.sub(r'(<div class="posts">).*?(</div>\s*</section>)', lambda m: m.group(1)+''.join(_card(g) for g in _latest10)+m.group(2), _body, count=1, flags=re.S)
_body=_body.replace('<section class="wrap sec" aria-labelledby="h-posts">','<section class="wrap sec home-rail" aria-labelledby="h-posts">',1)
_body=_body.replace('<h2 id="h-posts">Latest guides</h2></div>','<h2 id="h-posts">Latest guides</h2><span class="swipe">Swipe →</span></div>',1)
_body=re.sub(r'<p>Every guide starts with the quick answer.*?</p>\s*<p>Some links.*?</p>','<p class="short">Quick answer first, every time and price checked with the train company, shop or tourism bureau, and the check date on the page. Some links earn us a small commission; it never changes what we tell you.</p>',_body,count=1,flags=re.S)
_body=_body.replace('<main>','<main>'+_spot,1)+_hcss
pages["index.html"]=(_h[0],_h[1],_body)
# HOME v3 (Ling 5 Dec 14:01): cities higher with photos people recognise, a visible "Book before you go", a stronger Start here
_CITYLOCAL={"Nagoya":"nagoya","Sapporo":"sapporo","Fukuoka":"fukuoka","Hiroshima":"hiroshima","Hokkaido":"hokkaido","Kanazawa":"kanazawa"}
_CITYCRED="City photos: Nagoya Castle by Tomio344456 (CC BY-SA 4.0), Sapporo TV Tower by LR0725 (CC BY-SA 4.0), Nakasu yatai by Yoshikazu Takada (CC BY 2.0), Itsukushima torii by Bernard Gagnon (CC BY-SA 3.0), Otaru Canal by Suicasmo (CC BY-SA 4.0), Kenrokuen by そらみみ (CC BY-SA 4.0), all via Wikimedia Commons; others Pexels."
_pc=pages["credits.html"]; pages["credits.html"]=(_pc[0],_pc[1],_pc[2].replace("@@CITYCRED@@",html.escape(_CITYCRED)))
_b=pages["index.html"][2]
for _c,_f in _CITYLOCAL.items():
    _b=re.sub(r'(<a class="city2 live" href="[^"]*"><img src=")[^"]*(" alt="Travel guides for '+_c+r', Japan")', r'\g<1>/img/cities/'+_f+r'.jpg\g<2>', _b)
    try:   # explicit width/height for the local city photos (SEO audit 6 Dec: CLS + image SEO)
        from PIL import Image as _PI
        _cw,_ch=_PI.open(os.path.join(HERE,"site","img","cities",_f+".jpg")).size
        _b=re.sub(r'(<img src="/img/cities/'+_f+r'\.jpg" alt="[^"]*")(?![^>]*width=)', r'\g<1> width="'+str(_cw)+'" height="'+str(_ch)+'"', _b)
    except Exception: pass
_cm=re.search(r'<section class="wrap sec" aria-labelledby="h-cities">.*?</section>',_b,re.S)
_sm=re.search(r'<section class="wrap sec" aria-labelledby="h-sit">.*?</section>',_b,re.S)
if _cm:
    _citysec=_cm.group(0).replace("Where we've written about","Pick a city")
    _b=_b.replace(_cm.group(0),'',1)
    if _sm: _b=_b.replace(_sm.group(0),'',1)
    def _gl(sl,lab): return f'<a href="{sl}">{lab}</a>' if (sl+".html") in GMETA or (sl+".html") in pages else ''
    def _gimg(sl):
        g=GMETA.get(sl+".html"); return _thumb(g,500) if g else purl("tokyo",500)
    _steps=[("tokyo-where-to-stay-first-trip","Pick where to sleep","Stay near the right station and everything is 15 minutes away.",[("tokyo-where-to-stay-first-trip","Tokyo"),("osaka-where-to-stay","Osaka"),("kyoto-where-to-stay-first-trip","Kyoto")]),
            ("tokyo-airport-which-train","Airport to your hotel","Which train goes to your area, so you don't change with luggage.",[("tokyo-airport-which-train","Tokyo"),("kansai-airport-to-osaka","Osaka"),("kansai-airport-to-kyoto","Kyoto")]),
            ("tokyo-ic-card-or-subway-pass","Card or pass?","When a Suica is enough and when a pass actually saves money.",[("tokyo-ic-card-or-subway-pass","Tokyo: IC card or pass")]),
            ("tokyo-to-kyoto-osaka-shinkansen","Tokyo to Kyoto and Osaka","Which Shinkansen, which seat side for Fuji, and what it costs.",[("tokyo-to-kyoto-osaka-shinkansen","Shinkansen guide")])]
    _st='<section class="wrap sec start3" aria-labelledby="h-start"><div class="sec-h"><span class="tape t-coral">Start here</span><h2 id="h-start">First trip? Do these 4 things in order</h2></div><ol class="steps3">'
    for _i,(_sl,_t,_d,_ls) in enumerate(_steps,1):
        _lk=" ".join(x for x in (_gl(a,b) for a,b in _ls) if x)
        _st+=f'<li><a class="s3img" href="{_sl}"><img src="{_gimg(_sl)}" alt="{html.escape(_t)}" loading="lazy"><span class="s3n">{_i}</span></a><div class="s3tx"><b>{html.escape(_t)}</b><p>{html.escape(_d)}</p><div class="s3l">{_lk}</div></div></li>'
    _st+='</ol>'
    if _sit: _st+='<p class="s3or">Or start from your situation: '+" · ".join(f'<a href="{s}">{html.escape(q)}</a>' for s,q,_a,_b2,_c2 in _sit)+'</p>'
    _st+='</section>'
    _bk=[("📶","Japan eSIM","Set it up before you fly so maps work the moment you land.",_KS("japan esim"),"japan-esim-before-you-fly"),
         ("🚄","Shinkansen tickets","Tokyo to Kyoto or Osaka, reserved seats.",_KS("shinkansen"),"tokyo-to-kyoto-osaka-shinkansen"),
         ("✈️","Tokyo airport trains","Narita Express or Skyliner into the city.",_KS("narita express"),"tokyo-airport-which-train"),
         ("🚆","Kansai Airport HARUKA","Kansai Airport to Kyoto or Shin-Osaka.",_KS("haruka"),"kansai-airport-to-kyoto")]
    _bks='<section class="wrap sec book3" aria-labelledby="h-book"><div class="sec-h"><span class="tape t-sun">Book</span><h2 id="h-book">Book before you go</h2></div><div class="book3g">'
    for _e,_t,_d,_u,_g in _bk:
        _gg=f'<a class="b3g" href="{_g}">Which one? Our guide</a>' if _g and ((_g+".html") in GMETA or (_g+".html") in pages) else ''
        _bks+=f'<div class="b3"><span class="b3e">{_e}</span><b>{_t}</b><p>{_d}</p><a class="b3go" rel="sponsored noopener" target="_blank" href="{_u}">See prices on Klook</a>{_gg}</div>'
    _bks+='</div><p class="b3d">Booking through us helps keep these guides free. Same price for you, a coffee for us ☕ Thank you!</p></section>'
    _h3css='''<style>
.cities2{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:8px!important}
.city2{position:relative!important;display:block!important;border:0!important;border-radius:12px!important;overflow:hidden!important;height:112px!important;box-shadow:none!important;padding:0!important;background:#ddd!important}
.city2 img{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;object-fit:cover!important;border:0!important;border-radius:0!important;margin:0!important}
.city2 span{position:absolute!important;left:0!important;right:0!important;bottom:0!important;top:auto!important;background:linear-gradient(transparent,rgba(0,0,0,.75))!important;padding:20px 9px 7px!important;margin:0!important;border-radius:0!important;width:auto!important;box-shadow:none!important;backdrop-filter:none!important}
.city2 b{color:#fff!important;font-size:15px!important;line-height:1.15!important;display:block!important}
.city2 small{color:#fff!important;opacity:.9;font-size:11.5px!important;display:block!important}
.ccred{font-size:11px;color:var(--muted);margin-top:8px;line-height:1.4}
@media(min-width:900px){.cities2{grid-template-columns:repeat(6,minmax(0,1fr))!important}.city2{height:140px!important}}
.steps3{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:1fr;gap:12px;counter-reset:none}
.steps3 li{display:flex;gap:12px;background:#fff;border:1px solid var(--rule);border-radius:14px;padding:10px;align-items:flex-start}
.s3img{position:relative;flex:0 0 96px;height:96px;border-radius:10px;overflow:hidden;display:block}
.s3img img{width:100%;height:100%;object-fit:cover;display:block}
.s3n{position:absolute;top:6px;left:6px;background:#C9553E;color:#fff;font-weight:800;width:26px;height:26px;border-radius:50%;text-align:center;line-height:26px;font-size:15px}
.s3tx b{display:block;font-size:17px;line-height:1.25}.s3tx p{font-size:14px;line-height:1.45;margin:3px 0 6px;color:var(--muted)}
.s3l{display:flex;flex-wrap:wrap;gap:6px}.s3l a{background:#FBEDE8;color:#C9553E!important;font-weight:800;font-size:13.5px;padding:4px 10px;border-radius:999px;text-decoration:none!important}
.s3or{font-size:14px;margin-top:12px}
main .start3>.steps3,main .start3>.s3or,main .book3>.b3d,main .book3>p{max-width:none!important;margin-left:0!important;margin-right:0!important}
@media(min-width:900px){.steps3{grid-template-columns:1fr 1fr}}
.book3g{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.b3{background:#fff;border:1px solid var(--rule);border-radius:14px;padding:12px;display:flex;flex-direction:column;gap:4px}
.b3e{font-size:24px}.b3 b{font-size:15.5px;line-height:1.25}.b3 p{font-size:13px;line-height:1.4;color:var(--muted);margin:0 0 6px;flex:1}
.b3 a.b3go{background:#C9553E;color:#fff!important;font-weight:800;font-size:13.5px;text-align:center;padding:8px 6px;border-radius:10px;text-decoration:none!important;display:block}
.b3 a.b3go::after{content:" ↗"}
.b3 a.b3g{font-size:12.5px;color:#C9553E!important;font-weight:700;text-align:center;margin-top:4px}
.b3d{font-size:11.5px;color:var(--muted);margin-top:8px}
@media(min-width:900px){.book3g{grid-template-columns:repeat(4,1fr)}}
</style>'''
    _b=_b.replace('<main>','<main>'+_st+_citysec+_bks,1)+_h3css   # Ling 7 Dec 13:14: Start here first, Book lower
pages["index.html"]=(_h[0],_h[1],_b)
# HOME v4 (Ling 7 Dec 13:09): the seasonal highlights straight under the hero (one big + 4 small), the old swipe carousel removed.
# Edit FEATURED each season: the first one is the big card. Picks follow the Reels data (Hokkaido winter + "things to know" lead).
FEATURED=[("sapporo-winter-things-i-wish-i-knew","Sapporo this winter"),("otaru-from-sapporo-half-day-or-overnight","Hokkaido"),("hokkaido-winter-festivals-2027","January to March"),("sapporo-winter-day-trips-to-book","Day trips"),("osaka-winter-unique-things-to-book","Osaka")]
_fe=[(GMETA[s+".html"],lab) for s,lab in FEATURED if (s+".html") in GMETA]
if len(_fe)>=3:
    _b=pages["index.html"][2]
    _b=re.sub(r'<section class="wrap sec spot".*?</section>','',_b,count=1,flags=re.S)
    _g0,_l0=_fe[0]
    # Ling 17 Dec 10:34: the home page must lead into Discover (until Discover becomes the home page itself)
    _disc=('<section class="wrap"><a class="disc-home" href="/discover/" onclick="try{gtag(\'event\',\'discover_entry\',{from:\'home\',pos:\'top\'})}catch(e){}">'
           '<span class="dh-tag">New</span><b>Discover Japan</b><span class="dh-sub">Things to do in Hokkaido, Osaka and Tokyo: day trips, snow, onsen, rainy-day ideas and more. Save the ones you like and open the full guides.</span>'
           '<span class="dh-btn">Open Discover →</span></a></section>'
           '<style>.disc-home{display:block;margin:6px 0 26px;padding:22px 22px 20px;border-radius:20px;text-decoration:none!important;color:#fff!important;'
           'background:radial-gradient(120% 90% at 85% 0%,rgba(255,255,255,.18),rgba(255,255,255,0) 55%),linear-gradient(135deg,#1f3b57 0%,#2f5f82 55%,#6f9cbd 100%);box-shadow:0 8px 24px rgba(31,59,87,.22)}'
           '.disc-home .dh-tag{display:inline-block;font:700 11px/1 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;background:#ffe9d6;color:#9a4a00;border-radius:999px;padding:5px 9px}'
           '.disc-home b{display:block;font-family:Fraunces,Georgia,serif;font-size:30px;line-height:1.15;margin:10px 0 6px;color:#fff}'
           '.disc-home .dh-sub{display:block;font-size:15.5px;line-height:1.5;color:rgba(255,255,255,.9);max-width:560px}'
           '.disc-home .dh-btn{display:inline-block;margin-top:14px;background:#fff;color:#1f3b57;font-weight:800;font-size:15px;border-radius:999px;padding:10px 16px}</style>')
    # Ling 20 Dec 17:57: the Shopping guide sits next to Discover as the second main way in
    _shopc=('<a class="shop-home" href="/shopping-guide/" onclick="try{gtag(\'event\',\'shop_entry\',{from:\'home\',pos:\'top\'})}catch(e){}">'
           '<span class="sh-tag">Free download</span><b>Things Cheaper in Japan</b><span class="sh-sub">Designer and luxury pieces that cost less in Tokyo and Osaka, checked piece by piece. US prices or the Asia Edition with Singapore prices. Start with our free list of 50.</span>'
           '<span class="sh-btn">Free download, no email →</span></a>'
           '<style>.home-duo{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:6px 0 26px}.home-duo .disc-home{margin:0}'
           '.shop-home{display:block;padding:22px 22px 20px;border-radius:20px;text-decoration:none!important;color:#fff!important;position:relative;overflow:hidden;'
           'background:linear-gradient(180deg,rgba(23,19,15,.55) 0%,rgba(23,19,15,.85) 100%),url(/shopping-guide/branded-luxury/img/ginza.jpg) center/cover;box-shadow:0 8px 24px rgba(23,19,15,.25)}'
           '.shop-home .sh-tag{display:inline-block;font:700 11px/1 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;background:#FFD23F;color:#17130F;border-radius:999px;padding:5px 9px}'
           '.shop-home b{display:block;font-family:Fraunces,Georgia,serif;font-size:30px;line-height:1.15;margin:10px 0 6px;color:#fff}'
           '.shop-home .sh-sub{display:block;font-size:15.5px;line-height:1.5;color:rgba(255,255,255,.92);max-width:560px}'
           '.shop-home .sh-btn{display:inline-block;margin-top:14px;background:#E63B2E;color:#fff;font-weight:800;font-size:15px;border-radius:999px;padding:10px 16px}'
           '@media(max-width:760px){.home-duo{grid-template-columns:1fr}}</style>')
    _disc=_disc.replace('<section class="wrap"><a class="disc-home"','<section class="wrap"><div class="home-duo"><a class="disc-home"',1).replace('<span class="dh-btn">Open Discover →</span></a></section>','<span class="dh-btn">Open Discover →</span></a>'+_shopc+'</div></section>',1)
    _fh=_disc+('<section class="wrap feat" aria-labelledby="h-feat"><div class="sec-h"><span class="tape t-sun">This month</span><h2 id="h-feat">Popular right now</h2></div><div class="feat-g">'
         f'<a class="feat-big" href="{_g0["slug"]}"><img src="{_himg(_g0,1200)}" alt="{html.escape(_g0.get("hero_alt",_g0["title"]))}" loading="lazy"><span class="feat-tx"><small>{html.escape(_l0)}</small><b>{html.escape(_g0["title"])}</b><span>{html.escape(_g0.get("card",""))}</span></span></a><div class="feat-side">')
    for _g,_l in _fe[1:5]:
        _fh+=f'<a class="feat-s" href="{_g["slug"]}"><img src="{_himg(_g,400)}" alt="{html.escape(_g.get("hero_alt",_g["title"]))}" loading="lazy"><span><small>{html.escape(_l)}</small><b>{html.escape(_g["title"])}</b></span></a>'
    _fh+='</div></div></section>'
    _fh+='''<style>
.feat{margin-top:26px}
.feat-g{display:grid;grid-template-columns:1fr;gap:14px}
.feat-big{display:block;position:relative;border-radius:var(--r,6px);overflow:hidden;min-height:320px;color:#fff!important;text-decoration:none!important;background:#222}
.feat-big img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.feat-big .feat-tx{position:absolute;left:0;right:0;bottom:0;padding:22px;background:linear-gradient(transparent,rgba(0,0,0,.78))}
.feat-big small,.feat-s small{display:block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#f3c9bd;margin-bottom:6px}
.feat-big b{display:block;font-family:var(--display);font-size:clamp(22px,2.6vw,30px);line-height:1.2;margin-bottom:6px}
.feat-big .feat-tx>span{display:block;font-size:15.5px;opacity:.92;max-width:52ch}
.feat-side{display:grid;grid-template-columns:1fr;gap:10px}
.feat-s{display:flex;gap:12px;align-items:center;text-decoration:none!important;color:var(--ink)!important;background:#fff;border:1px solid var(--rule);border-radius:var(--r,6px);padding:8px}
.feat-s img{width:92px;height:72px;object-fit:cover;border-radius:4px;flex:0 0 auto}
.feat-s small{color:var(--coral)}
.feat-s b{font-size:15.5px;line-height:1.3;font-weight:600}
@media(min-width:900px){.feat-g{grid-template-columns:1.45fr 1fr}.feat-big{min-height:100%}.feat-side{grid-template-rows:repeat(4,1fr)}}
</style>'''
    _b=_b.replace('<div class="wrap">\n    <p class="concerns-hint"','</div><div class="wrap">'+_fh+'</div><div class="wrap">\n    <p class="concerns-hint"',1) if False else _b
    _ci=_b.find('<p class="concerns-hint"')
    if _ci>0:
        _wi=_b.rfind('<div class="wrap">',0,_ci)
        _b=_b[:_wi]+_fh+_b[_wi:]
    pages["index.html"]=(_h[0],_h[1],_b)
# all-guides index grouped by city
_cities=[]
for g in ALLG:
    if g["city"] not in _cities: _cities.append(g["city"])
_gi=f'<header class="hero hero-lite"><div class="wrap"><span class="kicker">All guides</span><h1>Every Japan by Station guide</h1><p>{len(ALLG)} guides in {len(_cities)} cities: where to stay, airport trains with fares, free station exit maps, local food and day trips. Each one answers its question first. Newest first.</p></div></header><main>'  # SEO 8 Dec: Google used this line as the brand-query snippet
for c in _cities:
    _gi+=f'<section class="wrap sec" id="{c.lower()}" aria-labelledby="h-{c.lower()}"><div class="sec-h"><h2 id="h-{c.lower()}">{c}</h2></div><div class="posts">'+''.join(_card(g) for g in ALLG if g["city"]==c)+'</div></section>'
_gi+='</main>'
pages["guides.html"]=(head("All Japan Travel Guides","100+ Japan guides by city: where to stay in Tokyo, Osaka, Kyoto and Sapporo, airport trains with fares, free station exit maps, local food, day trips."),"guides",_gi)

import re as _hre
_CORE=_hre.compile(r"(?i)first trip|which area should you stay|where to stay in|where to stay:|airport to|narita or haneda|getting around|kansai airport")
_AWAY=_hre.compile(r"(?i)hakone|kawaguchi|fuji|minoh|nara|nikko|kamakura|miyajima|otaru")
def _hub_groups(gs):
    core=[g for g in gs if _CORE.search(g["title"]) and "¥" not in g["title"] and g["cat"] in ("Where to stay","Getting there","Getting around")]
    core.sort(key=lambda g:(0 if _hre.search(r"(?i)first trip|which area|namba, umeda or tennoji",g["title"]) else 1 if g["cat"]=="Where to stay" else 2 if g["cat"]=="Getting there" else 3))
    rest=[g for g in gs if g not in core]
    away=[g for g in rest if g["cat"] in ("Day trip","Day trips") or _AWAY.search(g["title"])]
    away.sort(key=lambda g:0 if _hre.search(r"(?i)hakone|fuji|kawaguchi|minoh|nara|cup noodles",g["title"]) else 1)
    rest=[g for g in rest if g not in away]
    eat=[g for g in rest if g["cat"] in ("Food","Local food","Neighbourhood guide","Things to do")]
    rest=[g for g in rest if g not in eat]
    return [("big","Start here","t-coral","The big questions first","Where to stay, how to get in from the airport and how to get around. Read these before anything else.",core),
            ("eat","Eat & explore","t-mint","Eat and explore like a local","Food streets, neighbourhoods and the things worth your time.",eat),
            ("away","Day trips","t-sun","Day trips and nights away","Easy escapes from the city, with the train times worked out.",away),
            ("tips","Small questions","t-lilac","Smart answers for specific situations","Budget, groups, late nights, big suitcases and the little decisions that make a trip smoother.",rest)]
HUBMETA={  # Ling 25 Nov: hub snippets must answer straight away, no "Every Japan by Station guide..."
 "Osaka":("Osaka Travel Guide: Where to Stay, Airport Trains, Food","Stay in Namba for food and the 34-min rapi:t to Kansai Airport, or Umeda for trains to Kyoto. Plus Tenma's local izakaya, Minoh and Nara day trips."),
 "Tokyo":("Tokyo Travel Guide: Where to Stay, Airports, Getting Around","Stay in Shinjuku on a first trip: every line plus the Narita Express. From Haneda, Keikyu or the Monorail reach most hotels in under 45 min for under ¥600."),
 "Kyoto":("Kyoto Travel Guide: Where to Stay, Airport, Kyoto Station","Stay near Shijo-Karasuma, 3 min from Kyoto Station by subway. From Kansai Airport, the JR Haruka takes 75–80 min, ¥2,700. Plus Fushimi Inari timing."),
 "Hokkaido":("Sapporo Travel Guide: Where to Stay, Airport Train, Food","Stay in Odori on a first Sapporo trip, 10 min underground from the station. New Chitose Airport: JR Rapid Airport, 33 min, ¥1,230. Plus Otaru and food."),
 "Nara":("Nara Day Trip: Deer, Temples and Trains","Kintetsu from Osaka-Namba reaches Kintetsu-Nara Station in about 40 min (¥680), near the deer park. Which Nara station, temple hours, deer rules."),
 "Okinawa":("Naha, Okinawa Guide: Where to Stay, Do You Need a Car?","Stay near Kokusai-dori and skip the car in Naha: the Yui Rail monorail reaches the airport in 13–16 min. Rent a car only for Churaumi and the north."),
 "Hiroshima":("Hiroshima Travel Guide: Miyajima, Trams, Station Exits","Hiroshima Station trams now leave from 2F, ¥240 a ride or ¥700 a day. Miyajima: JR 25–30 min plus a 10-min ferry, last boat back 22:14. Museum ¥200."),  # SEO 4 Dec run 1: hub now 8 guides; was "Hiroshima and Miyajima in One Day: Base, Tram or Train"
 "Nagoya":("Nagoya Travel Guide: Station Exits, Local Food, Nabana","At Nagoya Station, use the Sakura-dori exit for the subway, Meitetsu and Kintetsu. Plus free toast with a ¥500 coffee, Meieki or Sakae, Nabana no Sato."),  # SEO 1 Dec run 6: hub now 4 guides (exit, food, stopover, Nabana); was "Nagoya Day Trips: Nabana no Sato Illumination 2026"
 "Japan":("Japan Travel Guide: What to Book Before You Go, by Season","Skip the JR Pass for Tokyo–Kyoto–Osaka (¥50,000 vs about ¥28,800 in tickets). Set up an eSIM at home. Plus cherry blossom 2027 and seasonal guides."),   # 30 Dec: was the Christmas food title
 "Kanazawa":("Kanazawa Travel Guide: Where to Stay, Kenrokuen, Omicho","Stay in Korinbo: Kenrokuen is 7 min on foot, the station 10 min by ¥220 bus. Tokyo is 2 h 34 min by Kagayaki. Plus hanton rice and crab oden."),
 "Shiga":("Shiga Day Trips from Kyoto and Osaka: Lake Biwa, Canal Boats","Biwako-hamaotsu puts you 3 min from the Lake Biwa shore (Osaka 54 min, ¥1,120). Omihachiman's 30-min canal boat is ¥1,500, every day 10:00–16:00."),  # 10 Dec run6: new hub
 "Nagano":("Nagano: Snow Monkeys From Tokyo in Winter","Shinkansen to Nagano (about 80 min), then the Ex24 express bus to the Jigokudani snow monkeys: ¥6,800 with park entry, ticket required from 5 Dec 2026."),  # 11 Dec: new hub
 "Wakayama":("Wakayama Day Trip from Osaka: Ramen and the Tuna Show","Nankai from Namba reaches Wakayamashi in about an hour (¥970). Wakayama ramen with hayazushi on the table, then Kuroshio Market's tuna show at 12:30 or 15:00."),  # 10 Dec run5: new hub (1 guide)
 "Kobe":("Kobe Day Trip from Osaka: Kitano and the Harbour","Kobe is 22 min from JR Osaka (¥420) or 28 min by Hankyu (¥330). See Kitano's old houses by noon, have lunch, then walk downhill to the harbour."),  # SEO 9 Dec run 5: new hub (1 guide); was the generic fallback
 "Fukuoka":("Fukuoka Travel Guide: Where to Stay, Yatai, Local Food","Stay in Hakata for trains or Tenjin for shopping, 6 min apart by subway; the airport subway reaches Hakata in 5 min. How yatai stalls work, what to eat."),
}
for _c in _cities:
    _gs=[g for g in ALLG if g["city"]==_c]; _sl=cslug(_c)
    NAV_CITIES.append((_c,_sl,len(_gs)))
    _grp=[x for x in _hub_groups(_gs) if x[5]]
    _jump='<nav class="hubjump" aria-label="Sections">'+''.join(f'<a href="#{k}">{lab}</a>' for k,lab,_t,_h2,_p,_l in _grp)+'</nav>' if len(_grp)>1 else ''
    _secs=''
    for k,lab,tcls,h2,p,lst in _grp:
        _secs+=(f'<section class="wrap sec hubsec hub-{k}" id="{k}" aria-labelledby="h-{k}"><div class="sec-h"><span class="tape {tcls}">{lab}</span><h2 id="h-{k}">{h2}</h2></div>'
                f'<p class="hubsub">{p}</p><div class="posts{" posts-big" if k=="big" else ""}">'+''.join(_card(g) for g in lst)+'</div></section>')
    _hb=(f'<header class="hero hero-lite"><div class="wrap"><span class="kicker">{_c} · {len(_gs)} guide{"s" if len(_gs)!=1 else ""}</span><h1>{_c} travel guides</h1>'
         f'<p>{html.escape(HUBMETA[_c][1]) if _c in HUBMETA else "Start with the big questions, then the food, day trips and smaller details. Every time and price is checked, with the date on each guide."}</p>{_jump}</div></header>'
         f'<main>{_secs}'
         f'<div class="wrap"><section class="more"><p><a href="guides.html">All guides</a></p></section></div></main>')
    _ht,_hd=HUBMETA.get(_c,(f"{_c} Travel Guide: Where to Stay, Trains, Food", f"{_c} travel guide: "+"; ".join(g["title"] for g in _gs[:3])))
    if len(_hd)>158: _hd=_hd[:155].rsplit(" ",1)[0]+"…"
    pages[_sl+".html"]=(head(_ht,_hd),"city-"+_sl,_hb)
NAV_CITIES.sort(key=lambda x:-x[2])
os.makedirs(OUT,exist_ok=True)
import json as _json, datetime as _dt
SITE="https://japanbystation.com"
OGIMG={"index.html":"glico","osaka-where-to-stay.html":"hero","namba.html":"glico","kansai-airport-to-osaka.html":"kix"}
for _s,_g in GMETA.items(): P["g_"+_s]=_g["hero"]; OGIMG[_s]="g_"+_s
_HUBSET={cslug(c)+".html" for c in {g["city"] for g in ALLG}}
for _fn in list(pages):  # SEO 25 Nov: hubs get their own hero as og:image; about/guides the home photo
    if _fn in OGIMG: continue
    _mm=re.search(r'<img\b[^>]*?(?:pexels:|photos/)(\d+)',pages[_fn][2])
    if _mm and _fn not in ("about.html","guides.html","privacy.html","disclosure.html","data-deletion.html","how-we-check.html","credits.html","links.html"): P["p_"+_fn]=int(_mm.group(1)); OGIMG[_fn]="p_"+_fn
    elif _fn in ("about.html","guides.html","privacy.html","disclosure.html","data-deletion.html","how-we-check.html","credits.html","links.html"): OGIMG[_fn]="glico"
    elif _fn in _HUBSET:  # SEO 9 Dec run 5: hubs whose first photo is a Wikimedia hero (Kobe) had no og:image
        _wm=re.search(r'<img\b[^>]*?src="(https://upload\.wikimedia\.org/[^"]+)"',pages[_fn][2])
        if _wm: P["p_"+_fn]=_wm.group(1); OGIMG[_fn]="p_"+_fn
GUIDES={"osaka-where-to-stay.html","namba.html","kansai-airport-to-osaka.html"}|set(GMETA)
_MON={m:i+1 for i,m in enumerate(["January","February","March","April","May","June","July","August","September","October","November","December"])}
def _mod(fn):
    """SEO 24 Nov: last real change = newest 'Checked D Month YYYY' in the sources line, else the publish date."""
    g=GMETA.get(fn,{}); best=g.get("modified") or g.get("date","2026-11-22")
    for d,m,y in _re.findall(r"[Cc]hecked (?:on )?(\d{1,2}) (January|February|March|April|May|June|July|August|September|October|November|December) (20\d\d)", g.get("sources","")):
        iso=f"{y}-{_MON[m]:02d}-{int(d):02d}"
        if iso>best and iso<=_dt.date.today().isoformat(): best=iso
    return best
_HUBS={cslug(c)+".html":c for c in {g["city"] for g in ALLG}}
# IMAGE SEO (25 Nov): real Pexels sizes (pexels-dims.json) -> width/height, og:image size, ImageObject, image sitemap
try: _DIM={k:v for k,v in _jj.load(open(os.path.join(HERE,"pexels-dims.json")))["w1200"].items()}
except Exception: _DIM={}
try: _URLDIM=_jj.load(open(os.path.join(HERE,"pexels-dims.json"))).get("urls",{})
except Exception: _URLDIM={}
def _imgh(pid,w=1200):
    d=_DIM.get(str(pid)); return round(w*d[1]/d[0]) if d else None
def _page_imgs(body):
    """[(absolute url, width, height, caption)] for the photos in a page body: Pexels photos + /exitcards cards."""
    out=[]; seen=set()
    caps={}
    for fig in re.findall(r"<figure\b.*?</figure>",body,re.S):
        im=re.search(r'<img\b[^>]*src="([^"]+)"',fig); fc=re.search(r"<figcaption>(.*?)</figcaption>",fig,re.S)
        if im and fc: caps[im.group(1)]=html.unescape(re.sub("<[^>]+>","",fc.group(1))).strip()
    for tag in re.findall(r"<img\b[^>]*>",body):
        sm=re.search(r'src="([^"]+)"',tag); am=re.search(r'alt="([^"]*)"',tag)
        if not sm: continue
        src=sm.group(1); alt=html.unescape(am.group(1)) if am else ""
        pm=re.search(r"images\.pexels\.com/photos/(\d+)/",src)
        if pm:
            pid=pm.group(1); u=f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=1200"; w,h=1200,_imgh(pid)
        elif "exitcards/" in src:
            u=SITE+"/exitcards/"+src.split("exitcards/")[1]; w,h=1080,1440
        elif "carousels/" in src:   # 26 Nov: route-card maps on WALK pages
            u=SITE+"/carousels/"+src.split("carousels/")[1]; w,h=1080,1350
        else: continue
        if u in seen: continue
        seen.add(u); out.append((u,w,h,caps.get(src) or alt))
    return out
def _ldimgs(fn):
    hero=purl(OGIMG.get(fn,"hero"),1200)
    lst=_page_imgs(pages[fn][2]) if fn in pages else []
    lst=[x for x in lst if x[0]==hero]+[x for x in lst if x[0]!=hero]
    if not lst or lst[0][0]!=hero: lst=[(hero,*(_URLDIM.get(hero) or (1200,_imgh(P[OGIMG.get(fn,"hero")])))[:2],(GMETA.get(fn,{}).get("hero_alt") or ""))]+lst
    return [{"@type":"ImageObject","url":u,"contentUrl":u,"width":w,**({"height":h} if h else {}),**({"caption":c} if c else {})} for u,w,h,c in lst[:12]]
def seo(fn,h):
    url=SITE+"/" if fn=="index.html" else SITE+"/"+fn[:-5]
    title=_re.search(r"<title>(.*?)(?: \| Japan by Station)?</title>",h).group(1)
    desc=_re.search(r'<meta name="description" content="(.*?)">',h).group(1)
    tags=f'<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">\n<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">\n<meta property="og:type" content="{"article" if fn in GUIDES else "website"}">\n'
    if fn in OGIMG:
        _ou=purl(OGIMG[fn],1200); _oh=_imgh(P[OGIMG[fn]]); _ow=1200
        if _ou in _URLDIM: _ow,_oh=_URLDIM[_ou]  # 6 Dec SEO: real size of full-URL heroes
        tags+=f'<meta property="og:image" content="{_ou}">\n<meta property="og:image:secure_url" content="{_ou}">\n<meta property="og:image:type" content="image/jpeg">\n<meta property="og:image:width" content="{_ow}">\n'
        if _oh: tags+=f'<meta property="og:image:height" content="{_oh}">\n'
        tags+=f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="{_ou}">\n'
    if fn in GMETA and GMETA[fn].get("hero_alt"): tags+=f'<meta property="og:image:alt" content="{html.escape(GMETA[fn]["hero_alt"])}">\n<meta name="twitter:image:alt" content="{html.escape(GMETA[fn]["hero_alt"])}">\n'
    title=html.unescape(title); desc=html.unescape(desc)
    org={"@type":"Organization","@id":SITE+"/#org","name":"Japan by Station","alternateName":["JapanByStation","JbS"],"url":SITE+"/",
         "logo":{"@type":"ImageObject","url":SITE+"/icons/favicon-512.png","width":512,"height":512},
         "description":"Japan by Station is an independent English guide to Japan: quick, carefully checked answers to real trip questions, plus the local places most lists miss.",
         "sameAs":["https://www.instagram.com/japanbystation/","https://www.facebook.com/1512969825226649","https://www.pinterest.com/japanbystation/"]}
    if fn=="index.html":
        ld={"@context":"https://schema.org","@graph":[{"@type":"WebSite","@id":SITE+"/#website","name":"Japan by Station","alternateName":"JapanByStation","url":SITE+"/","inLanguage":"en","description":desc,"publisher":{"@id":SITE+"/#org"}},org]}
    elif fn in GUIDES:
        ld={"@context":"https://schema.org","@graph":[
          {"@type":"Article","headline":title,"description":desc,"url":url,"datePublished":GMETA.get(fn,{}).get("date","2026-11-22"),"dateModified":_mod(fn),
           "author":{"@type":"Organization","name":"Japan by Station team","url":SITE+"/about"},"publisher":org,
           "image":_ldimgs(fn),**({"abstract":" ".join(_re.sub("<[^>]+>","",k) for k in GMETA[fn]["keyfacts"])} if GMETA.get(fn,{}).get("keyfacts") else {}),"about":([{"@type":e.get("type","Place"),"name":e["name"],**({"sameAs":e["sameAs"]} if e.get("sameAs") else {})} for e in GMETA[fn]["about"]] if GMETA.get(fn,{}).get("about") else {"@type":"Place","name":GMETA.get(fn,{}).get("city","Osaka")+", Japan"})},
          {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"},{"@type":"ListItem","position":2,"name":GMETA.get(fn,{}).get("city","Osaka"),"item":SITE+"/guides#"+GMETA.get(fn,{}).get("city","Osaka").lower()},{"@type":"ListItem","position":3,"name":title,"item":url}]}]}
    elif fn in _HUBS:
        _gs=[g for g in ALLG if g["city"]==_HUBS[fn]]
        ld={"@context":"https://schema.org","@graph":[{"@type":"CollectionPage","name":title,"description":desc,"url":url,"publisher":org,"about":{"@type":"Place","name":_HUBS[fn]+", Japan"}},
            {"@type":"ItemList","name":title,"itemListElement":[{"@type":"ListItem","position":k+1,"url":SITE+"/"+g["slug"].replace(".html",""),"name":g["title"]} for k,g in enumerate(_gs)]}]}
    else:
        ld={"@context":"https://schema.org","@type":"WebPage","name":title,"url":url,"publisher":org}
    _fq=GMETA.get(fn,{}).get("faq") or HANDFAQ.get(fn)
    if _fq:
        ld.setdefault("@graph",[]).append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":html.unescape(q),"acceptedAnswer":{"@type":"Answer","text":html.unescape(_re.sub("<[^>]+>","",a))}} for q,a in _fq]})
    tags+='<script type="application/ld+json">'+_json.dumps(ld,ensure_ascii=False)+'</script>\n'
    return h.replace('<link rel="stylesheet"',tags+'<link rel="stylesheet"',1), url
# HUNGRY TOOL + STATIONS HUB (Ling 25 Nov: in-Japan travellers, food + luggage near stations; built 29 Nov)
# Station centres: approximate WGS84 coordinates of each station (Wikipedia), used only in the reader's browser for "nearest station".
_ST=[("tokyo","Tokyo Station","Tokyo",35.6812,139.7671,"food-near-tokyo-station","tokyo-station-coin-lockers","tokyo-station-which-exit","tokyo-where-to-stay-first-trip"),
 ("ueno","Ueno Station","Tokyo",35.7138,139.7773,"food-near-ueno-station","ueno-station-coin-lockers",None,"tokyo-where-to-stay-first-trip"),
 ("shinjuku","Shinjuku Station","Tokyo",35.6896,139.7006,"food-near-shinjuku-station","shinjuku-station-coin-lockers","shinjuku-which-station","tokyo-where-to-stay-first-trip"),
 ("shibuya","Shibuya Station","Tokyo",35.6580,139.7016,"food-near-shibuya-station",None,None,None),
 ("kyoto","Kyoto Station","Kyoto",34.9858,135.7588,"food-near-kyoto-station","kyoto-station-coin-lockers","kyoto-station-which-exit","kyoto-where-to-stay-first-trip"),
 ("umeda","Osaka / Umeda Station","Osaka",34.7025,135.4959,"food-near-osaka-umeda-station","osaka-station-coin-lockers","osaka-station-vs-umeda","osaka-where-to-stay"),
 ("namba","Namba Station","Osaka",34.6664,135.5010,"food-near-namba-station","namba-station-coin-lockers","namba-station-which-namba","osaka-where-to-stay"),
 ("shinosaka","Shin-Osaka Station","Osaka",34.7334,135.5002,"shin-osaka-station-food-and-lockers","shin-osaka-station-food-and-lockers","shin-osaka-vs-osaka-station",None),
 ("hakata","Hakata Station","Fukuoka",33.5897,130.4207,"food-near-hakata-station",None,"hakata-station-which-exit","fukuoka-where-to-stay-first-trip"),
 ("sapporo","Sapporo Station","Hokkaido",43.0687,141.3508,"food-near-sapporo-station","sapporo-station-coin-lockers","sapporo-station-which-exit","sapporo-where-to-stay-first-trip")]
def _live(sl): return bool(sl) and ((sl+".html") in GMETA or (sl+".html") in pages)
_HST=[]
for _k,_n,_c,_la,_lo,_fd,_lk,_ex,_stay in _ST:
    _pk=(GMETA.get(_fd+".html",{}) or {}).get("picks") or []
    _pk=[{k:p.get(k) for k in ("name","name_ja","meal","exit","walk_min","order","price","hours","hook","map","cash_only","veg","halal","photos")} for p in _pk if p.get("rated4",True)]
    if len(_pk)>=3: _HST.append({"k":_k,"n":_n,"c":_c,"la":_la,"lo":_lo,"food":_fd,"picks":_pk})
if len(_HST)>=3:
    _hjson=_json.dumps(_HST,ensure_ascii=False).replace("</","<\\/")
    _hcss='''<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=M+PLUS+Rounded+1c:wght@500;800;900&display=swap" rel="stylesheet">
<style>
.hg{background:#EEE7DA;color:#221D19;font-family:"M PLUS Rounded 1c",system-ui,sans-serif;font-weight:800;padding:0 0 40px}
.hg .hg-band{height:14px;border-radius:0;background:repeating-linear-gradient(90deg,#F0806A 0 25%,#3FB8AF 25% 50%,#FFD23F 50% 75%,#B9A4E8 75% 100%)}
.hg .in{max-width:620px;margin:0 auto;padding:22px 16px}
.hg h1{font-family:"Dela Gothic One",system-ui,sans-serif;font-weight:400;font-size:clamp(30px,8vw,46px);line-height:1.15;margin:8px 0 6px}
.hg h1 span{background:linear-gradient(transparent 55%,#FFD23F 55% 92%,transparent 92%);padding:0 4px}
.hg p.sub{font-weight:500;margin:0 0 18px;font-size:16px}
.hg .btn{display:inline-block;background:#FFD23F;color:#221D19;border:2px solid #221D19;border-radius:14px 10px 16px 9px/10px 15px 9px 14px;padding:14px 22px;font:900 18px "M PLUS Rounded 1c",system-ui,sans-serif;cursor:pointer;box-shadow:3px 3px 0 #221D19;text-decoration:none}
.hg .btn:active{transform:translate(2px,2px);box-shadow:1px 1px 0 #221D19}
.hg .btn.big{font-size:22px;padding:18px 28px;width:100%}
.hg .btn.ghost{background:#fff}
.hg .card{background:#fff;border:2px solid #221D19;border-radius:16px 12px 18px 11px/12px 17px 11px 16px;padding:16px;margin:14px 0;box-shadow:4px 4px 0 #221D19}
.hg .chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.hg .chip{border:2px solid #221D19;border-radius:999px;padding:8px 14px;background:#fff;cursor:pointer;font:800 15px "M PLUS Rounded 1c",system-ui,sans-serif;color:#221D19}
.hg .chip.on{background:#3FB8AF;color:#fff}
.hg .st{display:block;width:100%;text-align:left;margin:8px 0}
.hg select{font:800 16px "M PLUS Rounded 1c",system-ui,sans-serif;border:2px solid #221D19;border-radius:12px;padding:10px;width:100%;background:#fff;color:#221D19}
.hg .pick h3{font-family:"Dela Gothic One",system-ui,sans-serif;font-weight:400;margin:0 0 4px;font-size:21px}
.hg .pick .hook{font-weight:900;color:#C9553E;margin:2px 0 8px}
.hg .hgr{font-weight:500;margin:4px 0;font-size:15px;line-height:1.45}
.hg .pick .ja{font-weight:500;color:#6b625a;font-size:14px}
.hg .muted{font-weight:500;color:#6b625a;font-size:14px}
.hg .tog{display:flex;align-items:center;gap:8px;margin:10px 0;font-weight:800}
.hg .ph{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:4px 0 10px}.hg .ph img{width:100%;height:auto;aspect-ratio:1;object-fit:cover;border:2px solid #221D19;border-radius:10px;display:block}.hg .phc{font-weight:500;font-size:11px;color:#6b625a;margin:-4px 0 8px}
.hg .num{display:inline-block;background:#F0806A;color:#fff;border:2px solid #221D19;border-radius:50%;width:30px;height:30px;text-align:center;line-height:26px;margin-right:6px;font-size:16px}
</style>'''
    _hbody=_hcss+'''<main class="hg"><div class="hg-band"></div><div class="in">
<p class="muted">Japan by Station · food tool</p>
<h1><span>Hungry</span> at the station?</h1>
<p class="sub">Tell us where you are, pick a meal, and get 3 places worth the walk. Every pick was rated 4★+ on Google Maps when we checked it.</p>
<div class="card" id="hg-loc"><button class="btn big" id="hg-find" type="button">📍 Find my nearest station</button>
<p class="muted" style="margin:10px 0 0">Your location stays in your browser. We don't store or send it.</p>
<div id="hg-near"></div>
<p class="muted" style="margin:12px 0 6px">Or choose a station:</p><select id="hg-sel" aria-label="Choose a station"><option value="">Choose a station…</option></select></div>
<div id="hg-step2" hidden><div class="card"><p style="margin:0 0 4px" id="hg-stname"></p>
<div class="chips" id="hg-meals"></div>
<label class="tog"><input type="checkbox" id="hg-open"> Open right now (Japan time)</label>
<button class="btn big" id="hg-spin" type="button">🍜 Show me 3</button></div>
<div id="hg-out"></div>
<div id="hg-more" hidden style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn" id="hg-again" type="button">🎲 Spin again</button><button class="btn ghost" id="hg-share" type="button">🔗 Share my 3 picks</button></div>
<p class="muted" id="hg-food"></p></div>
<p class="muted" style="margin-top:24px">Hours and prices change. We list where each detail came from on the station's food page; check the shop's own page before a special trip.</p>
</div></main>
<script>(function(){var D='''+_hjson+''';
var M=[["breakfast","Breakfast"],["lunch","Lunch"],["dinner","Dinner"],["late","Late night"]];
var cur=null,meal="lunch",last=[];function $(i){return document.getElementById(i)}function ev(n,p){try{if(window.gtag)gtag("event",n,p||{})}catch(e){}}
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}
D.forEach(function(s){var o=document.createElement("option");o.value=s.k;o.textContent=s.n+" ("+s.c+")";$("hg-sel").appendChild(o)});
function dist(a,b,c,d){var R=6371e3,r=Math.PI/180,x=(c-a)*r,y=(d-b)*r,h=Math.sin(x/2)*Math.sin(x/2)+Math.cos(a*r)*Math.cos(c*r)*Math.sin(y/2)*Math.sin(y/2);return 2*R*Math.asin(Math.sqrt(h))}
function fmt(m){return m<1000?Math.round(m/10)*10+" m":(m/1000).toFixed(1)+" km"}
function choose(k){cur=D.filter(function(s){return s.k===k})[0];if(!cur)return;$("hg-step2").hidden=false;$("hg-stname").innerHTML="<b>"+esc(cur.n)+"</b> · what are you after?";$("hg-food").innerHTML='All '+cur.picks.length+' picks with sources: <a href="/'+cur.food+'">Food near '+esc(cur.n)+'</a>';$("hg-sel").value=k;$("hg-out").innerHTML="";$("hg-more").hidden=true;$("hg-step2").scrollIntoView({behavior:"smooth",block:"start"})}
$("hg-sel").onchange=function(){if(this.value)choose(this.value)};
$("hg-find").onclick=function(){var b=this;if(!navigator.geolocation){$("hg-near").innerHTML='<p class="muted">Location isn\\'t available here. Choose a station below.</p>';return}b.textContent="📍 Finding you…";
navigator.geolocation.getCurrentPosition(function(p){ev("hungry_locate",{ok:1});var la=p.coords.latitude,lo=p.coords.longitude;var l=D.map(function(s){return{s:s,d:dist(la,lo,s.la,s.lo)}}).sort(function(a,b){return a.d-b.d});b.textContent="📍 Find my nearest station";
if(l[0].d>3000){$("hg-near").innerHTML='<p class="muted">You\\'re more than 3 km from the stations we cover (nearest: '+esc(l[0].s.n)+', '+fmt(l[0].d)+'). Choose one below.</p>';return}
$("hg-near").innerHTML=l.slice(0,3).filter(function(x){return x.d<=3000}).map(function(x){return '<button class="btn ghost st" type="button" data-k="'+x.s.k+'">'+esc(x.s.n)+' · '+fmt(x.d)+'</button>'}).join("");
[].forEach.call($("hg-near").querySelectorAll("button"),function(x){x.onclick=function(){choose(x.getAttribute("data-k"))}})},
function(){ev("hungry_locate",{ok:0});b.textContent="📍 Find my nearest station";$("hg-near").innerHTML='<p class="muted">No problem. Choose a station below.</p>'},{timeout:10000,maximumAge:300000})};
M.forEach(function(m){var c=document.createElement("button");c.type="button";c.className="chip"+(m[0]===meal?" on":"");c.textContent=m[1];c.onclick=function(){meal=m[0];[].forEach.call($("hg-meals").children,function(x){x.classList.remove("on")});c.classList.add("on")};$("hg-meals").appendChild(c)});
function jst(){var p=new Intl.DateTimeFormat("en-GB",{timeZone:"Asia/Tokyo",weekday:"short",hour:"2-digit",minute:"2-digit",hourCycle:"h23"}).formatToParts(new Date()),o={};p.forEach(function(x){o[x.type]=x.value});return{d:o.weekday.toLowerCase().slice(0,3),m:+o.hour*60+ +o.minute}}
var DAYS=["sun","mon","tue","wed","thu","fri","sat"];
function openNow(h){if(!h)return true;var t=jst(),i=DAYS.indexOf(t.d),prev=DAYS[(i+6)%7];function inR(str,mm){if(!str||/closed/i.test(str))return false;return String(str).split(/[,;]/).some(function(r){var m=r.match(/(\\d{1,2}):(\\d{2})\\s*-\\s*(\\d{1,2}):(\\d{2})/);if(!m)return false;var a=+m[1]*60+ +m[2],b=+m[3]*60+ +m[4];if(b<=a)b+=1440;return mm>=a&&mm<b})}
return inR(h[t.d],t.m)||inR(h[prev],t.m+1440)}
function isMeal(p){var ms=p.meal||[];if(meal==="late")return ms.indexOf("late")>-1||ms.indexOf("late night")>-1||ms.indexOf("night")>-1;return ms.indexOf(meal)>-1}
function hoursToday(h){if(!h)return "";var v=h[jst().d];return v?("Today "+v):""}
function photos(p){var a=(p.photos||[]).slice(0,3);if(!a.length)return '';var dish=a.some(function(x){return x.kind==='this dish'});return '<div class="ph">'+a.map(function(x){return '<img loading="lazy" width="300" height="300" src="'+esc(x.src)+'" alt="'+esc(x.alt||p.order||p.name)+'">'}).join('')+'</div><p class="phc">'+(dish?'The dish, not this shop’s own plate. ':'')+'Photos: '+a.map(function(x){return esc(x.credit)+(x.licence?' ('+esc(x.licence)+')':'')}).join(', ')+'</p>'}
function card(p,i){return '<div class="card pick"><h3><span class="num">'+(i+1)+'</span>'+esc(p.name)+'</h3>'+(p.name_ja?'<div class="ja">'+esc(p.name_ja)+'</div>':'')+'<p class="hook">'+esc(p.hook)+'</p>'+photos(p)+
'<p class="hgr">🚪 '+esc(p.exit)+(p.walk_min!=null?' · '+(p.walk_min?p.walk_min+' min walk':'inside the station'):'')+'</p><p class="hgr">🍽 '+esc(p.order)+'</p><p class="hgr">💴 '+esc(p.price)+(p.cash_only?' · cash only':'')+'</p><p class="hgr">🕒 '+esc(hoursToday(p.hours))+'</p>'+
'<p class="hgr">⭐ 4★+ on Google Maps when we checked</p><p style="margin:10px 0 0"><a class="btn ghost" href="'+esc(p.map)+'" target="_blank" rel="noopener" data-map="1">📷 Real photos + map</a></p></div>'}
function spin(){if(!cur)return;var pool=cur.picks.filter(isMeal);if($("hg-open").checked)pool=pool.filter(function(p){return openNow(p.hours)});
if(!pool.length){$("hg-out").innerHTML='<div class="card"><p style="margin:0">Nothing that matches right now. Try another meal or switch off "open right now".</p></div>';$("hg-more").hidden=true;return}
window.__seen=window.__seen||{};var key=cur.k+meal;var seen=window.__seen[key]=window.__seen[key]||[];var fresh=pool.filter(function(p){return seen.indexOf(p.name)<0});if(fresh.length<Math.min(3,pool.length)){seen.length=0;fresh=pool.slice()}var a=fresh.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}last=a.slice(0,3);last.forEach(function(p){seen.push(p.name)});
$("hg-out").innerHTML=last.map(card).join("")+(pool.length<3?'<p class="muted">Only '+pool.length+' of our picks match this so far. We are adding more.</p>':'');$("hg-more").hidden=false;
[].forEach.call($("hg-out").querySelectorAll("[data-map]"),function(x){x.onclick=function(){ev("hungry_map",{station:cur.k})}});ev("hungry_spin",{station:cur.k,meal:meal})}
$("hg-spin").onclick=spin;$("hg-again").onclick=spin;
$("hg-share").onclick=function(){var u=location.origin+location.pathname+"?s="+cur.k+"&m="+meal+"&p="+last.map(function(p){return encodeURIComponent(p.name)}).join("|");ev("hungry_share",{station:cur.k});
var done=function(){$("hg-share").textContent="✅ Link copied"};if(navigator.share){navigator.share({title:"3 places to eat near "+cur.n,url:u}).catch(function(){})}else if(navigator.clipboard){navigator.clipboard.writeText(u).then(done)}else{prompt("Copy this link:",u)}};
try{var q=new URLSearchParams(location.search);if(q.get("s")){choose(q.get("s"));if(q.get("m")){meal=q.get("m");[].forEach.call($("hg-meals").children,function(x,i){x.classList.toggle("on",M[i][0]===meal)})}
if(q.get("p")&&cur){var names=q.get("p").split("|");last=cur.picks.filter(function(p){return names.indexOf(p.name)>-1}).slice(0,3);if(last.length){$("hg-out").innerHTML=last.map(card).join("");$("hg-more").hidden=false}}}}catch(e){}
})();</script>'''
    pages["hungry.html"]=(head("Hungry at the Station? 3 Food Picks Near You","3 food picks rated 4★+ on Google Maps at your nearest Japan station, for breakfast, lunch, dinner or late night, with the exit, price and hours."),"hungry",_hbody)
# Stations hub: every station with exit card, food, luggage and where to stay
_hubst=[x for x in _ST if sum(1 for s in (x[5],x[6]) if _live(s))>=2]
if len(_hubst)>=4:
    def _ttl(sl): g=GMETA.get(sl+".html") or {}; return html.escape(g.get("title") or sl.replace("-"," ").capitalize())
    _rows=""; _items=[]
    for i,(_k,_n,_c,_la,_lo,_fd,_lk,_ex,_stay) in enumerate(_hubst):
        _links=[]
        if _live(_ex): _links.append(f'<li>🚪 <b>Which exit?</b> <a href="{_ex}.html">{_ttl(_ex)}</a></li>')
        if _live(_fd): _links.append(f'<li>🍜 <b>Food:</b> <a href="{_fd}.html">{_ttl(_fd)}</a></li>')
        if _live(_lk) and _lk!=_fd: _links.append(f'<li>🧳 <b>Luggage:</b> <a href="{_lk}.html">{_ttl(_lk)}</a></li>')
        if _live(_stay): _links.append(f'<li>🛏 <b>Where to stay:</b> <a href="{_stay}.html">{_ttl(_stay)}</a></li>')
        _rows+=f'<section class="card" style="padding:16px 18px;margin:14px 0"><h2 style="margin:0 0 6px">{html.escape(_n)} <span style="font-weight:400;color:#777;font-size:.8em">· {html.escape(_c)}</span></h2><ul style="margin:0;padding-left:18px;line-height:1.8">{"".join(_links)}</ul></section>'
        _items.append({"@type":"ListItem","position":i+1,"name":_n,"url":f"https://japanbystation.com/{_fd}"})
    _ld='<script type="application/ld+json">'+_json.dumps({"@context":"https://schema.org","@type":"ItemList","name":"Japan station guides: exits, food, luggage","itemListElement":_items},ensure_ascii=False)+'</script>'
    pages["stations.html"]=(head("Japan Station Guides: Exits, Food and Lockers","Tokyo, Shinjuku, Kyoto, Osaka/Umeda, Namba, Shin-Osaka, Hakata and Sapporo stations: which exit, where to eat, coin lockers and where to stay, on one page."),"stations",simple("","Station guides: exits, food and lockers",'<p>Arriving with bags and an empty stomach? Each big station we cover has a saveable exit map, food picks by meal, and where to leave your luggage. <a href="hungry.html">Hungry right now? Get 3 picks near you →</a></p>'+_rows+_ld))

for _fn in ("stations.html","hungry.html"):  # SEO 30 Nov: these were added after the OGIMG loop and had no og/twitter image
    if _fn in pages: OGIMG.setdefault(_fn,"glico")
urls=[]
_CITYHUB={c:fn for fn,c in _HUBS.items() if fn in pages}
# ===== SITE ORGANISATION v1 (Ling 10 Dec 13:12): Home link, organised All-guides page, latest by city, IG banner between sections, no text over busy photos =====
_CITY_ORDER=["Tokyo","Osaka","Hokkaido","Kyoto","Fukuoka","Hiroshima","Kobe","Nagoya","Nara","Okinawa","Kanazawa","Japan"]
def _corder(c): return _CITY_ORDER.index(c) if c in _CITY_ORDER else 50
_TOPICS=[("stay","Where to stay",("Where to stay","Budget stays","Groups")),
         ("trains","Airports & trains",("Getting there","Getting around","Station guide","Luggage")),
         ("food","Food",("Food","Local food","Eat and explore")),
         ("trips","Day trips",("Day trips","Day trip","Day plans")),
         ("do","Things to do",("Things to do","Nightlife","Neighbourhood guide")),
         ("season","Seasonal",("Season","Seasonal"))]
def _topic(g):
    for k,lab,cats in _TOPICS:
        if g.get("cat") in cats: return k
    return "do"
def _fcard(g):
    c=_card(g); return c.replace('<a class="post" ',f'<a class="post" data-city="{cslug(g["city"])}" data-topic="{_topic(g)}" data-t="{html.escape(g["title"].lower())}" ',1)
_IGBAN=('<div class="wrap"><aside class="igban" aria-label="Ask us on Instagram"><div><b>Planning a trip and stuck on something?</b>'
        '<span>DM us on Instagram. We love to chat Japan and read every message.</span></div>'
        '<a href="https://www.instagram.com/japanbystation/" target="_blank" rel="noopener" onclick="try{gtag(\'event\',\'ig_banner_click\')}catch(e){}">💬 Message @japanbystation</a></aside></div>')
_ORGCSS='''<style>
.igban{display:flex;gap:16px;align-items:center;justify-content:space-between;flex-wrap:wrap;margin:8px 0 8px;padding:18px 22px;border-radius:12px;background:linear-gradient(90deg,#fff1ec,#eef6ff);border:1px solid #f1d9cf}
.igban b{display:block;font-family:var(--display);font-size:19px;margin-bottom:2px}.igban span{font-size:15px;opacity:.85}
.igban a{background:#221D19;color:#fff!important;text-decoration:none!important;padding:11px 16px;border-radius:999px;font-weight:700;font-size:14.5px;white-space:nowrap}
.gfilter{position:sticky;top:0;z-index:20;background:rgba(250,248,244,.97);backdrop-filter:blur(6px);border-bottom:1px solid #ece6dd;padding:12px 0 10px}
.gfilter .wrap{max-width:1100px}.gf-row{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding:0 0 8px;border:0;margin:0}.gf-row::-webkit-scrollbar{display:none}@media(min-width:900px){.gf-row{flex-wrap:wrap;overflow:visible}}
.gfilter button{flex:0 0 auto;border:1px solid #ddd3c7;background:#fff;border-radius:999px;padding:7px 13px;font-size:14px;cursor:pointer;color:#221D19}
.gfilter button small{opacity:.6;margin-left:4px}
.gfilter button.on{background:#221D19;color:#fff;border-color:#221D19}
.gfilter input{width:100%;max-width:360px;border:1px solid #ddd3c7;border-radius:999px;padding:8px 14px;font-size:15px;margin-top:2px;background:#fff}
.gsec .sec-h{display:flex;align-items:baseline;gap:12px}.gsec .sec-h a{font-size:14px;margin-left:auto}
.gsec:not(.filt) .post.more-hide{display:none}
.gshow{margin:14px 0 0;border:1px solid #221D19;background:#fff;border-radius:999px;padding:9px 16px;font-weight:700;cursor:pointer}
.gnone{display:none;padding:30px 0;font-size:16px}
.lat-chips{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;margin:0 0 14px}.lat-chips::-webkit-scrollbar{display:none}
.lat-chips button{flex:0 0 auto;border:1px solid #ddd3c7;background:#fff;border-radius:999px;padding:7px 13px;font-size:14px;cursor:pointer}
.lat-chips button.on{background:#221D19;color:#fff;border-color:#221D19}
.latest2 .posts{display:grid!important;grid-template-columns:1fr;gap:16px}
@media(min-width:700px){.latest2 .posts{grid-template-columns:1fr 1fr}}
@media(min-width:1000px){.latest2 .posts{grid-template-columns:1fr 1fr 1fr}}
.latest2 .post.lhide{display:none}
.latest2 .allg{display:inline-block;margin-top:16px;font-weight:700}
.feat-big .feat-tx{background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.62) 32%,rgba(0,0,0,.9))!important;padding-top:70px!important}
.feat-big .feat-tx b,.feat-big .feat-tx span,.feat-big small{text-shadow:0 1px 3px rgba(0,0,0,.6)}
@media(max-width:699px){.feat-big{min-height:0!important;display:flex!important;flex-direction:column;background:#221D19}.feat-big img{position:static!important;height:210px!important}.feat-big .feat-tx{position:static!important;background:#221D19!important;padding:16px 18px 18px!important}}
</style>'''
# 1) All guides page
_gcs=sorted({g["city"] for g in ALLG},key=_corder)
_cnt_c={c:sum(1 for g in ALLG if g["city"]==c) for c in _gcs}
_cnt_t={k:sum(1 for g in ALLG if _topic(g)==k) for k,_l,_c in _TOPICS}
_gi=(f'<header class="hero hero-lite"><div class="wrap"><span class="kicker">All guides</span><h1>Every Japan by Station guide</h1><p>{len(ALLG)} guides in {len(_gcs)} areas: where to stay, airport trains with fares, free station exit maps, local food and day trips. Pick a city or a topic below, or search.</p></div></header>'
     '<div class="gfilter"><div class="wrap"><div class="gf-row" id="gcity"><button class="on" data-v="">All cities</button>'+''.join(f'<button data-v="{cslug(c)}">{"Japan-wide" if c=="Japan" else c}<small>{_cnt_c[c]}</small></button>' for c in _gcs)+'</div>'
     '<div class="gf-row" id="gtopic"><button class="on" data-v="">All topics</button>'+''.join(f'<button data-v="{k}">{l}<small>{_cnt_t[k]}</small></button>' for k,l,_c in _TOPICS if _cnt_t[k])+'</div>'
     '<input id="gq" type="search" placeholder="Search guides, e.g. Narita, ramen, Kyoto Station" aria-label="Search guides"></div></div><main>')
for i,c in enumerate(_gcs):
    _gs=[g for g in ALLG if g["city"]==c]
    _cards=''.join(_fcard(g).replace('<a class="post" ','<a class="post more-hide" ',1) if j>=6 else _fcard(g) for j,g in enumerate(_gs))
    _hub=f'<a href="{cslug(c)}.html">{c} guide hub →</a>' if c!="Japan" else ''
    _gi+=(f'<section class="wrap sec gsec" id="{cslug(c)}" data-city="{cslug(c)}" aria-labelledby="h-{cslug(c)}"><div class="sec-h"><h2 id="h-{cslug(c)}">{"Japan-wide" if c=="Japan" else c} <small style="font-size:15px;opacity:.6">{len(_gs)} guides</small></h2>{_hub}</div>'
          f'<div class="posts">{_cards}</div>'+(f'<button class="gshow" type="button">Show all {len(_gs)} {"Japan-wide" if c=="Japan" else c} guides</button>' if len(_gs)>6 else '')+'</section>')
    if i==1: _gi+=_IGBAN
_gi+='<div class="wrap"><p class="gnone" id="gnone">No guide matches yet. Try another word, or DM us on Instagram and we will point you to the right one.</p></div></main>'
_gi+='''<script>(function(){var city="",topic="",q="";function sel(id,cb){var r=document.getElementById(id);r.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;[].forEach.call(r.children,function(x){x.classList.toggle("on",x===b)});cb(b.getAttribute("data-v"));apply()})}
sel("gcity",function(v){city=v});sel("gtopic",function(v){topic=v});
var qi=document.getElementById("gq");qi.addEventListener("input",function(){q=qi.value.trim().toLowerCase();apply()});
[].forEach.call(document.querySelectorAll(".gshow"),function(b){b.addEventListener("click",function(){var s=b.closest("section");s.classList.add("open");[].forEach.call(s.querySelectorAll(".post.more-hide"),function(p){p.classList.remove("more-hide")});b.remove()})});
function apply(){var any=false,filt=city||topic||q;[].forEach.call(document.querySelectorAll(".gsec"),function(s){var n=0;s.classList.toggle("filt",!!filt);[].forEach.call(s.querySelectorAll(".post"),function(p){var ok=(!city||p.dataset.city===city)&&(!topic||p.dataset.topic===topic)&&(!q||p.dataset.t.indexOf(q)>-1||p.textContent.toLowerCase().indexOf(q)>-1);p.style.display=ok?"":"none";if(ok)n++});s.style.display=n?"":"none";var b=s.querySelector(".gshow");if(b)b.style.display=filt?"none":"";if(n)any=true});document.getElementById("gnone").style.display=any?"none":"block";try{if(filt)gtag("event","guides_filter",{city:city,topic:topic})}catch(e){}}
var h=location.hash.slice(1);if(h){var bb=document.querySelector('#gcity button[data-v="'+h+'"]');if(bb){bb.click();}}})();</script>'''
pages["guides.html"]=(pages["guides.html"][0],"guides",_gi+_ORGCSS)
# 2) Home: latest guides by city
_hb=pages["index.html"][2]
_lm=re.search(r'<section class="wrap sec home-rail"[^>]*>.*?</section>',_hb,re.S)
if _lm:
    _lat=[g for g in ALLG][:30]
    _lcs=[c for c in ["Tokyo","Osaka","Hokkaido","Kyoto"] if any(g["city"]==c for g in _lat)]
    _lsec=('<section class="wrap sec latest2" aria-labelledby="h-posts"><div class="sec-h"><span class="kicker">Fresh from us</span><h2 id="h-posts">Latest guides</h2></div>'
           '<div class="lat-chips" id="latc"><button class="on" data-v="">All</button>'+''.join(f'<button data-v="{cslug(c)}">{c}</button>' for c in _lcs)+'<button data-v="more">Other cities</button></div>'
           '<div class="posts">'+''.join(_fcard(g) for g in _lat)+'</div><a class="allg" href="guides.html">See all guides, by city and topic →</a></section>'
           '<script>(function(){var r=document.getElementById("latc");if(!r)return;var main=["tokyo","osaka","hokkaido","kyoto"];function show(v){var n=0;[].forEach.call(document.querySelectorAll(".latest2 .post"),function(p){var c=p.dataset.city;var ok=!v||(v==="more"?main.indexOf(c)<0:c===v);if(ok&&n<6){p.classList.remove("lhide");n++}else p.classList.add("lhide")})}r.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;[].forEach.call(r.children,function(x){x.classList.toggle("on",x===b)});show(b.getAttribute("data-v"))});show("")})();</script>')
    _hb=_hb.replace(_lm.group(0),_lsec,1)
pages["index.html"]=(pages["index.html"][0],pages["index.html"][1],_hb+_ORGCSS)
# 3) Hubs: IG banner after the first section
for _c in _gcs:
    _sl=cslug(_c)+".html"
    if _sl in pages:
        _p=pages[_sl]; _b=_p[2]
        _i=_b.find('</section>',_b.find('class="wrap sec hubsec'))
        if _i>0 and 'class="igban"' not in _b: _b=_b[:_i+10]+_IGBAN+_b[_i+10:]
        pages[_sl]=(_p[0],_p[1],_b+_ORGCSS)

for fn,(h,active,b) in pages.items():
    # EDITORIAL v1 (Ling 6 Dec): breadcrumb above every guide + "How we check" in the byline (trust layer)
    if fn in GMETA and '<header class="hero' in b and 'class="crumbs' not in b:
        _c=GMETA[fn].get("city",""); _cat=GMETA[fn].get("cat","Guide"); _hb=_CITYHUB.get(_c)
        _cr='<nav class="crumbs wrap" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span>'+(f'<a href="{_hb}">{html.escape(_c)}</a><span aria-hidden="true">/</span>' if _hb else '')+f'<span>{html.escape(_cat)}</span></nav>'
        b=b.replace('<header class="hero',_cr+'<header class="hero',1)
        b=_re.sub(r'(<p class="byline wrap"[^>]*>)(.*?)(</p>)', lambda m: m.group(1)+m.group(2)+(' · <a href="how-we-check.html">How we check</a>' if 'how-we-check' not in m.group(2) else '')+m.group(3), b, count=1, flags=_re.S)
    # SIDE RAIL (Ling 7 Dec 12:31: too much empty space left/right on desktop, and no way back up after scrolling):
    # a sticky "On this page" list + more guides from the same city, shown only on wide screens (CSS hides it below 1240px).
    if fn in GMETA and '<header class="hero' in b and 'side-rail' not in b:
        _toc=[(mm.group(1),_re.sub(r'<[^>]+>','',mm.group(2)).strip()) for mm in _re.finditer(r'<h2[^>]*\bid="([^"]+)"[^>]*>(.*?)</h2>',b,_re.S)]
        _toc=[(i,_re.sub(r'^\s*\d+\s*·\s*','',t)) for i,t in _toc if t and i not in ('h-more','h-faq','h-book') and not t.startswith(('Keep planning','More around','📅'))][:9]
        _cty=GMETA[fn].get("city","")
        _rel=[k for k,g in sorted(GMETA.items(),key=lambda kv:kv[1].get("date",""),reverse=True) if g.get("city")==_cty and k!=fn and k in pages][:5]
        _rail='<aside class="side-rail" aria-label="On this page">'
        if len(_toc)>=2: _rail+='<p class="sr-lab">On this page</p><ol class="sr-toc">'+''.join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i,t in _toc)+'</ol>'
        if _rel: _rail+='<p class="sr-lab">More in '+html.escape(_cty)+'</p><ul class="sr-more">'+''.join(f'<li><a href="{k}">{html.escape(_short(GMETA[k]["title"]))}</a></li>' for k in _rel)+'</ul>'
        _rail+='<a class="sr-top" href="#" onclick="window.scrollTo({top:0,behavior:\'smooth\'});return false">↑ Back to top</a></aside>'
        _rail+='<script>(function(){var r=document.querySelector(".side-rail");if(!r||!("IntersectionObserver" in window))return;var ls=[].slice.call(r.querySelectorAll(".sr-toc a"));var m={};ls.forEach(function(a){var t=document.getElementById(a.getAttribute("href").slice(1));if(t)m[t.id]=a});var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&m[e.target.id]){ls.forEach(function(a){a.classList.remove("on")});m[e.target.id].classList.add("on")}})},{rootMargin:"0px 0px -70% 0px"});Object.keys(m).forEach(function(id){io.observe(document.getElementById(id))});var f=document.querySelector("footer");if(f)new IntersectionObserver(function(es){r.classList.toggle("hide",es[0].isIntersecting)}).observe(f)})();</script>'
        b=b+_rail
    h,url=seo(fn,h); urls.append((url,fn))
    _page=(h+b) if fn=="links.html" else (h+nav(active)+b+FOOT)
    # Clean internal URLs (25 Nov): Cloudflare Pages 308-redirects /x.html -> /x, so link straight to /x (no redirect hop)
    _page=_re.sub(r'href="(?:https://japanbystation\.com/|/)?index\.html(#[^"]*)?"', lambda m: 'href="/'+(m.group(1) or '')+'"', _page)
    _page=_re.sub(r'href="(?:https://japanbystation\.com/|/)?([a-z0-9][a-z0-9-]*)\.html((?:[?#][^"]*)?)"', lambda m: 'href="/'+m.group(1)+m.group(2)+'"', _page)
    _page=_re.sub(r'"([a-z0-9][a-z0-9-]*)\.html(#[^"]*)?"', lambda m: '"/'+m.group(1)+(m.group(2) or '')+'"', _page)   # link targets inside inline scripts
    # AFFILIATE LINK MAP (10 Dec, Involve Asia approved): brain/aff-links.json maps a plain partner URL used in a page
    # (e.g. a booking.com search link) to its tracked Involve Asia short link; partner is kept in data-partner for GA.
    # Ling 11 Dec: hotels on Klook for now (Klook hotels 8% until 31 Dec; Booking/Trip.com/Agoda not open to us yet: Travelpayouts
    # needs 3 months of traffic, Involve Asia rejected). Every Booking.com area search becomes the same Klook search "<area> hotel".
    def _bk2kl(m):
        from urllib.parse import unquote_plus, quote
        q=unquote_plus(m.group(1)).replace(",", " ")
        q=_re.sub(r"\s+"," ",q).strip()+" hotel"
        return 'href="https://www.klook.com/en-US/search/result/?query='+quote(q)+'" data-partner="klook"'
    _page=_re.sub(r'href="https://www\.booking\.com/searchresults\.html\?ss=([^"&]+)[^"]*"',_bk2kl,_page)
    _page=_page.replace(">Opens Booking.com, already searched. Pick your dates.<",">Opens Klook, already searched. Pick your dates.<").replace("on Booking.com</a>","on Klook</a>")
    for _o,_t in AFF.items():
        if _o in _page: _page=_page.replace(f'href="{_o}"',f'href="{_t["to"]}" data-partner="{_t["p"]}"')
    open(f"{OUT}/{fn}","w").write(_page)
# 404 (26 Nov): without a 404.html, Cloudflare Pages served the home page with HTTP 200 for ANY unknown URL (soft 404s; Cloudflare even pinged bot probes like /backup.tar.gz to Bing). A real 404.html makes Pages answer 404. Not in the sitemap, noindex, absolute asset paths (it is served at any depth).
_h404=head("Page not found","This page doesn't exist on Japan by Station. Try our checked guides instead: where to stay in Tokyo, Osaka and Kyoto, airport trains and food near stations.").replace('<link rel="stylesheet"','<meta name="robots" content="noindex">\n<link rel="stylesheet"',1)
_p404=_h404+nav("")+simple("","Sorry, that page doesn't exist",'''
  <p>The link may be old, or the address has a typo. These are a good place to start:</p>
  <ul><li><a href="index.html">Home</a></li><li><a href="guides.html">All guides</a></li><li><a href="osaka.html">Osaka</a> · <a href="tokyo.html">Tokyo</a> · <a href="kyoto.html">Kyoto</a></li></ul>
''')+FOOT
_p404=_re.sub(r'href="(?:https://japanbystation\.com/|/)?index\.html(#[^"]*)?"', lambda m: 'href="/'+(m.group(1) or '')+'"', _p404)
_p404=_re.sub(r'href="(?:https://japanbystation\.com/|/)?([a-z0-9][a-z0-9-]*)\.html((?:[?#][^"]*)?)"', lambda m: 'href="/'+m.group(1)+m.group(2)+'"', _p404)
_p404=_re.sub(r'(href|src)="(?!https?:|/|#|data:|mailto:)([^"]+)"', lambda m: m.group(1)+'="/'+m.group(2)+'"', _p404)
open(f"{OUT}/404.html","w").write(_p404)
# Ling 21 Dec 22:40: Discover published for Google: one static page per place + /discover/places/ (discover_static.py)
import discover_static as _dst
import subprocess as _spw, sys as _sysw   # 26 Dec: Discover home + six city worlds, rebuilt from data.json on every build
_wr=_spw.run([_sysw.executable, os.path.join("brain","discover-worlds","make.py")], cwd=os.path.dirname(os.path.abspath(__file__)), capture_output=True, text=True)
print("discover worlds:", "ok" if _wr.returncode==0 else "FAILED, using the last built pages: "+_wr.stderr[-400:])
urls+=[("https://japanbystation.com/discover/"+_c, "discover/"+_c+"index.html") for _c in ("osaka/","kyoto/","tokyo/","hokkaido/","fukuoka/","okinawa/")]
import glob as _gsh  # hotel pages (main page + six cities)
urls+=[("https://japanbystation.com/"+_p.replace(os.sep,"/")[len("site/"):-len("index.html")], _p.replace(os.sep,"/")[len("site/"):]) for _p in sorted(_gsh.glob("site/discover/where-to-stay/index.html")+_gsh.glob("site/discover/*/where-to-stay/index.html"))]
urls+= _dst.build(os.path.join(SRC,"discover"), os.path.join(OUT,"discover"), {k:v.get("title") for k,v in GMETA.items()})
today=_dt.date.today().isoformat()
urls.append(("https://japanbystation.com/shopping-guide/branded-luxury/","shopping-guide/branded-luxury/index.html"))  # Ling 20 Dec: shopping guide landing page in the sitemap
urls.append(("https://japanbystation.com/shopping-guide/branded-luxury-asia/","shopping-guide/branded-luxury-asia/index.html"))  # Ling 21 Dec 21:52: Asia Edition (Singapore prices)
urls.append(("https://japanbystation.com/shopping-guide/travel-gear-accessories-asia/","shopping-guide/travel-gear-accessories-asia/index.html"))  # Ling 25 Dec 23:13: Singapore prices, free 40-piece PDF
urls.append(("https://japanbystation.com/shopping-guide/travel-gear-accessories/","shopping-guide/travel-gear-accessories/index.html"))  # Ling 23 Dec 20:05: 999 Sunglasses, Wallets & Travel Gear (free 40-piece PDF in the folder, full edition on Gumroad)
urls.append(("https://japanbystation.com/shopping-guide/","shopping-guide/index.html"))  # Ling 21 Dec: shopping guide hub (Luxury: US + Asia Edition)
def _smimg(f):
    if f not in GUIDES: return ""
    return "".join(f'<image:image><image:loc>{html.escape(u)}</image:loc></image:image>' for u,w,h,c in _page_imgs(pages[f][2]))
open(f"{OUT}/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'+''.join(f'  <url><loc>{u}</loc><lastmod>{_mod(f) if f in GUIDES else today}</lastmod>{_smimg(f)}</url>\n' for u,f in urls)+'</urlset>\n')
# GEO: say plainly that search and AI-answer crawlers are welcome (Ling wants to be cited by ChatGPT, Claude, Perplexity, Gemini)
_bots=["Googlebot","Bingbot","GPTBot","OAI-SearchBot","ChatGPT-User","ClaudeBot","Claude-SearchBot","Claude-User","PerplexityBot","Perplexity-User","Google-Extended","Applebot","Applebot-Extended","DuckDuckBot"]
open(f"{OUT}/robots.txt","w").write("".join(f"User-agent: {b}\nAllow: /\nDisallow: /go/\n\n" for b in _bots)+"User-agent: *\nAllow: /\nDisallow: /go/\n\nSitemap: https://japanbystation.com/sitemap.xml\n")
_ll="# Japan by Station\n\n> Carefully checked English guides to Japan travel, quick answer first: where to stay, what is within walking distance, local markets, nightlife, and how many minutes it takes to reach the airport, day trips and sights. Every time and price is checked against operators, airports and tourism bureaus, with the check date shown on each page.\n"
# GEO (24 Nov): station hubs first, with their key facts, so answer engines find the direct answers
_hubs=[g for g in ALLG if g.get("keyfacts") and "station" in g["slug"]]
if _hubs:
    _ll+="\n## Station guides (start here)\n"+"".join(f"- [{g['title']}](https://japanbystation.com/{g['slug'][:-5]}): {g['card']} Key facts (checked {_mod(g['slug'])}): "+" ".join(re.sub(r'<[^>]+>','',k) for k in g['keyfacts'])+"\n" for g in _hubs)
for _c in _cities:
    _ll+=f"\n## {_c}\n"+"".join(f"- [{g['title']}](https://japanbystation.com/{g['slug'][:-5]}): {g['card']}\n" for g in ALLG if g['city']==_c)
_ll+="\n## About\n- [About and how we check facts](https://japanbystation.com/about)\n- [How we make money](https://japanbystation.com/disclosure)\n- [All guides](https://japanbystation.com/guides)\n"
open(f"{OUT}/llms.txt","w").write(_ll)

css=open(f"{SRC}/style.css").read()
css=_re.sub(r"@media \(prefers-color-scheme: dark\)\{.*?\}\s*\}", "", css, flags=_re.S)
css=_re.sub(r":root\[data-theme=\"dark\"\]\{[^}]*\}", "", css)
css+='''
/* finder */
.finder{margin-top:36px}
.finder h2{font-size:clamp(28px,5vw,36px)}
.finder-sub{color:var(--muted);margin:6px 0 16px}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chip{font:inherit;font-weight:700;font-size:15.5px;border:2px solid var(--rule);background:var(--bg);color:var(--ink);border-radius:999px;padding:8px 16px;cursor:pointer}
.chip[aria-selected="true"]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.chip:focus-visible{outline:3px solid var(--namba);outline-offset:2px}
.answer-card{margin-top:18px;border-radius:26px;background:var(--soft);padding:24px;border-left:8px solid var(--namba)}
.answer-card[data-area="umeda"]{border-left-color:var(--umeda)} .answer-card[data-area="tennoji"]{border-left-color:var(--tennoji)}
.ac-eyebrow{font-size:13px;font-weight:800;text-transform:uppercase;letter-spacing:.08em;color:var(--muted)}
.ac-top h3{font-size:clamp(36px,7vw,52px);margin-top:2px}
.ac-top p{margin:6px 0 0;font-size:18px;max-width:60ch}
.ac-cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;margin-top:18px}
.ac-cols h4{margin:0 0 6px;font-size:15px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.ac-cols ul{margin:0;padding-left:20px}
.ac-room{margin:16px 0 0;background:var(--bg);border-radius:16px;padding:12px 16px}
.ac-btn{background:var(--ink);color:var(--bg);display:inline-block;margin-top:18px}
/* home */
.how{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px;margin-top:16px}
.how div{background:var(--soft);border-radius:20px;padding:18px}
.how span{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--namba);color:#2a2730;font-weight:800}
.how h3{font-size:20px;margin-top:10px}
.how p{margin:4px 0 0;color:var(--muted);font-size:15.5px}
.cities{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin-top:16px}
.city{position:relative;border-radius:22px;overflow:hidden;min-height:180px;display:flex;align-items:flex-end;text-decoration:none;background:var(--soft)}
.city img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.city.live::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 40%,rgba(0,0,0,.7))}
.city span{position:relative;z-index:1;padding:16px 18px}
.city.live span{color:#fff}
.city b{display:block;font-size:24px}
.city small{color:inherit;opacity:.85}
.city.soon{color:var(--muted)}
/* home hero finder */
.home-hero{min-height:560px}
.quick{margin-top:22px;background:rgba(255,255,255,.95);color:#2a2730;border-radius:22px;padding:16px;display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;max-width:640px}
.quick label{font-weight:700;font-size:15.5px}
.quick select{font:inherit;font-weight:800;font-size:16px;border:2px solid #e3ddd3;border-radius:12px;padding:8px 10px;background:#fff;color:#2a2730}
.quick .q-go{flex:1 1 100%;margin-top:6px;background:var(--namba);color:#2a2730;border:0;cursor:pointer;font:inherit;font-weight:800;font-size:17px}
.trust{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:20px;position:relative;z-index:2}
@media(min-width:760px){.trust{gap:12px;margin-top:-34px}}
.trust div{background:var(--bg);border:1px solid var(--rule);border-radius:16px;padding:10px 12px;box-shadow:0 8px 24px rgba(0,0,0,.06)}
@media(max-width:520px){.trust b{font-size:14px}.trust span{font-size:12.5px;line-height:1.4;display:block}}
.trust b{display:block;font-size:16.5px}
.trust span{font-size:14.5px;color:var(--muted)}
.tens{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-top:16px}
.ten{display:flex;flex-direction:column;gap:2px;text-decoration:none;border-radius:22px;padding:18px 20px;color:#2a2730}
.ten small{font-weight:800;font-size:13px;opacity:.75;text-transform:uppercase;letter-spacing:.05em}
.ten b{font-size:34px;line-height:1.1;margin:2px 0 8px}
.ten span{font-size:16px}
.ten em{font-style:normal;font-weight:800}
.t-namba{background:var(--namba)} .t-umeda{background:var(--umeda)} .t-tennoji{background:var(--tennoji)}
.soon-img img{filter:grayscale(.35) brightness(.8)}
/* docs */
.doc{max-width:720px;padding-top:40px}
.doc h1{font-size:clamp(34px,6vw,46px)}
.doc h2{font-size:24px;margin-top:30px}
.doc p{max-width:64ch}
footer a{color:var(--muted)}
/* image SEO 25 Nov: width/height attributes only reserve the ratio */
img{height:auto}
'''
css+=open(os.path.join(HERE,"theme.css")).read()
css+=open(os.path.join(HERE,"editorial.css")).read()   # EDITORIAL v1 (Ling 6 Dec 23:13): quiet editorial design system
open(f"{OUT}/style.css","w").write(css)
for f in sorted(os.listdir(OUT)): print(f, os.path.getsize(f"{OUT}/{f}"))

# DMBOOK (Ling 11 Dec: "December must monetize; balance spam and affiliate"): ONE bookable line added to the keyword DM,
# only for guides with a real ticket/tour/stay to book. Tracked Travelpayouts short links, Sub ID igdm-<topic>. Never in posts or captions.
# DMBOOK (Ling 11 Dec: "December must monetize; balance spam and affiliate"; 08:17 "更有趣、人化"): ONE booking line after the guide
# link, only for guides with something real to book. Tracked Travelpayouts short links, Sub ID igdm-<topic>. Never in posts or captions.
# n8n picks one of DMBOOK_LINES at random, so repeat followers don't get the same sentence.
# Custom booking lines for tours (Ling 11 Dec 15:47): describe the trip and the planning it saves first, then the link. Facts only from the Klook product page.
# Ling 15 Dec 19:34: GetYourGuide DM lines for the Klook-vs-GYG test (facts from the GYG listing; same pattern: what it is + why, then the link)
DMBOOK_GYG={
 "asahiyama-zoo-in-winter-from-sapporo.html":(["If you'd rather not drive on the snowy roads: there's a small-group winter bus day from Sapporo with the Asahiyama Zoo and Ningle Terrace, about 10 hours. It's on GetYourGuide here if it helps:"],'/sapporo-l32644/sapporo-biei-and-furano-flower-fields-and-blue-pond-tour-t695416/'),
 "sapporo-winter-day-trips-to-book.html":(["If you'd rather not drive on the snowy roads: there's a small-group winter bus day from Sapporo with the Asahiyama Zoo and Ningle Terrace, about 10 hours. It's on GetYourGuide here if it helps:"],'/sapporo-l32644/sapporo-biei-and-furano-flower-fields-and-blue-pond-tour-t695416/'),
 "sapporo-in-december-2026.html":(["If you'd rather not drive on the snowy roads: there's a small-group winter bus day from Sapporo with the Asahiyama Zoo and Ningle Terrace, about 10 hours. It's on GetYourGuide here if it helps:"],'/sapporo-l32644/sapporo-biei-and-furano-flower-fields-and-blue-pond-tour-t695416/'),
 "furano-in-winter-from-sapporo.html":(["If you'd rather not drive on the snowy roads: there's a small-group winter bus day from Sapporo with the Asahiyama Zoo and Ningle Terrace, about 10 hours. It's on GetYourGuide here if it helps:"],'/sapporo-l32644/sapporo-biei-and-furano-flower-fields-and-blue-pond-tour-t695416/'),
 "sapporo-winter-things-i-wish-i-knew.html":(["If you'd rather not drive on the snowy roads: there's a small-group winter bus day from Sapporo with the Asahiyama Zoo and Ningle Terrace, about 10 hours. It's on GetYourGuide here if it helps:"],'/sapporo-l32644/sapporo-biei-and-furano-flower-fields-and-blue-pond-tour-t695416/'),
 "biei-blue-pond-winter-from-sapporo.html":(["Btw getting to Biei in winter takes a bit of planning. There's a day tour from Sapporo that covers Biei's best-known photo spots in about 10 hours, so no winter buses to work out. It's on GetYourGuide here if it helps:"],"/sapporo-l32644/sapporo-hokkaido-biei-best-5-photo-spots-day-tour-t1175046/"),
 "noboribetsu-onsen-from-sapporo-day-trip-or-night.html":(["If you'd rather not juggle the train and the onsen bus in the snow: there's a day tour from Sapporo with Noboribetsu's Hell Valley, Lake Toya and a snowmobile stop. It's on GetYourGuide here if it helps:"],"/sapporo-l32644/hokkaido-seasonal-lake-toya-noboribetsu-jigokudani-valley-t912174/"),
 "otaru-from-sapporo-half-day-or-overnight.html":(["If you'd rather have it guided: there's a day trip from Sapporo that does Otaru and Hokkaido Shrine with the transport sorted. It's on GetYourGuide here if it helps:"],"/sapporo-l32644/from-sapporo-otaru-and-hokkaido-shrine-day-trip-t1263702/"),
}
# Ling 16 Dec 08:40: different tour per place (not one tour everywhere); Klook 111119 routes checked 16 Dec (zoo+Ningle / zoo+Blue Pond / late lighting).
# Ling 16 Dec 08:47 ("multiple choice…一日游的可以有几个配套"): guides that compare day trips get a few options in one booking block.
_OI="If you'd rather have the day sorted, these are on Klook, pick the one that fits:"
DMBOOK_OPTS={
 "tokyo-rainy-day-indoor-things-to-book.html":("If it helps, these rainy-day Tokyo bookings are on Klook, pick the one that fits:",[("teamLab Planets, walk through water and light","https://klook.tpx.lu/fE4JyQsL"),("Harry Potter Studio Tour Tokyo","https://klook.tpx.lu/cfSjbTB1"),("Sumida Aquarium, penguins under Skytree","https://klook.tpx.lu/QHE5XOPq")]),   # 25 Dec BK10
 "tokyo-winter-evenings-to-book.html":("If it helps, these Tokyo evenings are on Klook, pick the one that fits:",[("Shibuya Sky, for the sunset","https://klook.tpx.lu/LPNifjyt"),("Tokyo Tower, with the Top Deck Tour option","https://klook.tpx.lu/zbyyPD27"),("A yakatabune dinner cruise on Tokyo Bay","https://klook.tpx.lu/0se9TE2d"),("A Tokyo food tour","https://klook.tpx.lu/Gvz0p9Ds")]),   # 26 Dec BK11
 "tokyo-hands-on-experiences-to-book.html":("If it helps, these hands-on Tokyo bookings are on Klook, pick the one that fits:",[("Make sushi in Asakusa (it's your lunch)","https://klook.tpx.lu/81jxyIA7"),("Whisk your own matcha, 1 hour","https://klook.tpx.lu/X9MYGfQH"),("A rickshaw ride from Kaminarimon","https://klook.tpx.lu/5Ijr99qV"),("A street go-kart from Akihabara (IDP needed)","https://klook.tpx.lu/aV2FYNYr")]),   # 31 Dec BK16
 "osaka-winter-evenings-to-book.html":("If it helps, these Osaka evenings are on Klook, pick the one that fits:",[("Umeda Sky, for the sunset on the open roof","https://klook.tpx.lu/MO1IcfRw"),("Harukas 300, the highest deck","https://klook.tpx.lu/Sz9EZgUw"),("A Dotonbori river cruise","https://klook.tpx.lu/XQZMNB9c"),("Kaiyukan, for the night lighting","https://klook.tpx.lu/wt64QsrT")]),   # 27 Dec BK12
 "hakodate-winter-things-to-book.html":("If it helps, these Hakodate winter bookings are on Klook, pick the one that fits:",[("Goryokaku Tower above the snowy star fort","https://www.klook.com/en-US/activity/45064-goryokaku-tower-ticket-hokkaido/"),("The morning market with a local guide","https://www.klook.com/en-US/activity/224036-hakodate-morning-market-1-5-hour-private-food-tour/"),("2 days from Sapporo via Lake Toya","https://www.klook.com/en-US/activity/198570-2days-sapporo-hakodate-no-hotel-lakes-volcanoes-night-views-seafood/")]),   # 29 Dec BK14
 "noboribetsu-lake-toya-winter-things-to-book.html":("If it helps, these Noboribetsu and Lake Toya bookings are on Klook, pick the one that fits:",[("Hell Valley + Lake Toya in one day from Sapporo","https://klook.tpx.lu/qxxaLJV2"),("Nixe's penguin parade, 5 minutes from the station","https://klook.tpx.lu/p0erHqYs"),("A private car from Sapporo, for families","https://klook.tpx.lu/zzt79xmN")]),   # 30 Dec BK15
 "kyoto-winter-experiences-to-book.html":("If it helps, these Kyoto winter experiences are on Klook, pick the one that fits:",[("The Hozu River by wooden boat","https://klook.tpx.lu/dxGpTtAq"),("A kimono day in Higashiyama","https://klook.tpx.lu/ehHgahS6"),("Stone-ground matcha in Uji","https://klook.tpx.lu/ePmbAedk"),("A Fushimi sake walk","https://klook.tpx.lu/jwkrV2pF")]),   # 28 Dec BK13 KYOTOWINTER
 "sapporo-winter-evenings-to-book.html":("If it helps, these Sapporo evenings are on Klook, pick the one that fits:",[("Mt Moiwa ropeway, for the night view","https://klook.tpx.lu/krokaDnF"),("Sapporo Beer Garden lamb buffet","https://klook.tpx.lu/bNJYHrEh"),("A Sapporo food tour","https://klook.tpx.lu/cvRC4PP9")]),   # 22 Dec BK07
 "otaru-winter-things-to-book.html":("If it helps, these Otaru winter bookings are on Klook, pick the one that fits:",[("Tenguyama ropeway, for the night view","https://klook.tpx.lu/t7Dd4mTy"),("Otaru Aquarium, for the penguin walk","https://klook.tpx.lu/WvS8KlqT"),("Snow park + Otaru day tour from Sapporo","https://klook.tpx.lu/hquvQ46j")]),   # 24 Dec BK09
 "otaru-snow-light-path-2027.html":("If you have another day free that week, these day tours from Sapporo are on Klook, pick the one that fits:",[("Penguins at Asahiyama Zoo (route with Ningle Terrace or the Blue Pond)","https://klook.tpx.lu/aFC9Hrzb"),("Noboribetsu Hell Valley + Lake Toya","https://klook.tpx.lu/qxxaLJV2"),("Icebreaker + Sounkyo ice festival (about 12.5 hours, bring lunch)","https://klook.tpx.lu/CDMZs6hR")]),   # 18 Dec, with the Snow Light Path Reel
 "abashiri-drift-ice-cruise-aurora.html":("If you'd rather have the transport sorted, these are on Klook, pick the one that fits:",[("One day from Sapporo: icebreaker + Sounkyo ice festival (about 12.5 hours, bring lunch)","https://klook.tpx.lu/CDMZs6hR"),("Two days from Sapporo: Aurora icebreaker + Asahiyama Zoo","https://klook.tpx.lu/Gg87fsQ7"),("Only the Aurora icebreaker ticket in Abashiri","https://klook.tpx.lu/OIDyjkSW")]),   # 17 Dec, igdm-driftice (Klook 170418, 231936, 154593)
 "hokkaido-winter-festivals-2027.html":("If you'd rather have the transport sorted, these day tours from Sapporo are on Klook, pick the one that fits:",[("Icebreaker + Sounkyo ice festival (about 12.5 hours, bring lunch)","https://klook.tpx.lu/CDMZs6hR"),("Asahiyama Zoo (route with Ningle Terrace or the Blue Pond)","https://klook.tpx.lu/aFC9Hrzb"),("Snow park + Otaru canal + Shiroi Koibito Park","https://klook.tpx.lu/RUKcyS8N")]),   # 17 Dec
 "sapporo-snow-festival-2027.html":("If you have a day outside the city that week, these day tours from Sapporo are on Klook, pick the one that fits:",[("Penguins at Asahiyama Zoo (route with Ningle Terrace or the Blue Pond)","https://klook.tpx.lu/aFC9Hrzb"),("Noboribetsu Hell Valley + Lake Toya","https://klook.tpx.lu/qxxaLJV2"),("Snow park + Otaru canal + Shiroi Koibito Park","https://klook.tpx.lu/RUKcyS8N")]),   # 17 Dec, with the Snow Festival Reel
 "how-many-days-in-tokyo-winter.html":(_OI,[("Mt Fuji + Lake Kawaguchiko day tour","https://klook.tpx.lu/JvSsmMdx"),("Hakone Freepass, for the 7-day plan","https://klook.tpx.lu/QWSt8hvG"),("Snow monkeys day tour from Tokyo","https://klook.tpx.lu/6AiFUnBd")]),   # 19 Dec, DAYS Tokyo
 "how-many-days-in-kyoto-winter.html":(_OI,[("Nara day tour","https://klook.tpx.lu/iXjpRfzo"),("Arashiyama tour","https://klook.tpx.lu/CR2KIfcT"),("Uji matcha experience","https://klook.tpx.lu/ePmbAedk")]),   # 20 Dec, DAYS Kyoto
 "how-many-days-in-osaka-winter.html":(_OI,[("Nara day tour","https://klook.tpx.lu/iXjpRfzo"),("Himeji Castle tickets","https://klook.tpx.lu/9LvogwsA"),("Kobe day tour","https://klook.tpx.lu/eXIEXdnK")]),   # 19 Dec, DAYS Osaka
 "hokkaido-winter-3-5-or-7-days.html":(_OI,[("Penguins at Asahiyama Zoo (route with Ningle Terrace or the Blue Pond)","https://klook.tpx.lu/aFC9Hrzb"),("Snow park + Otaru canal + Shiroi Koibito Park","https://klook.tpx.lu/RUKcyS8N"),("Sapporo-Furano rail pass, for the 5-day plan","https://klook.tpx.lu/qqpA7lK9")]),
 "japan-rail-pass-when-it-pays.html":("If the big pass doesn't pay for your route, these are on Klook, pick the one that fits:",[("Single Shinkansen tickets, booked in English","https://klook.tpx.lu/ytdg4nXP"),("Kansai-Hiroshima Area Pass (Miyajima ferry included)","https://klook.tpx.lu/CS8pOCzP"),("Sapporo-Furano Area Pass, for Hokkaido","https://klook.tpx.lu/qqpA7lK9")]),
 "hokkaido-rental-car-in-winter.html":(_OI,[("Penguins at Asahiyama Zoo (route with Ningle Terrace or the Blue Pond)","https://klook.tpx.lu/aFC9Hrzb"),("Noboribetsu Hell Valley + Lake Toya","https://klook.tpx.lu/qxxaLJV2"),("Sapporo-Furano rail pass, if you go by train","https://klook.tpx.lu/qqpA7lK9")]),   # 19 Dec Reels run: for people who'd rather not drive
 "hokkaido-without-a-car-in-winter.html":(_OI,[("Penguins at Asahiyama Zoo (route with Ningle Terrace or the Blue Pond)","https://klook.tpx.lu/aFC9Hrzb"),("Noboribetsu Hell Valley + Lake Toya","https://klook.tpx.lu/qxxaLJV2"),("Sapporo-Furano rail pass, if you go by train","https://klook.tpx.lu/qqpA7lK9")]),
 "sapporo-winter-day-trips-to-book.html":(_OI,[("Penguins at Asahiyama Zoo (route with Ningle Terrace or the Blue Pond)","https://klook.tpx.lu/aFC9Hrzb"),("Snow park + Otaru canal + Shiroi Koibito Park","https://klook.tpx.lu/RUKcyS8N"),("Noboribetsu Hell Valley + Lake Toya","https://klook.tpx.lu/qxxaLJV2")]),
 "tokyo-winter-day-trips-to-book.html":(_OI,[("Snow monkeys + sukiyaki lunch from Shinjuku (park ticket included)","https://klook.tpx.lu/6AiFUnBd"),("Mt Fuji + Lake Kawaguchiko day tour","https://klook.tpx.lu/JvSsmMdx"),("Hakone Freepass, for Hakone on your own","https://klook.tpx.lu/QWSt8hvG")]),   # 20 Dec BK01
 "sapporo-extra-day-otaru-jozankei-asahikawa.html":(_OI,[("Otaru + Yoichi whisky day tour","https://klook.tpx.lu/A4AZKrnF"),("Asahiyama Zoo penguins day tour","https://klook.tpx.lu/aFC9Hrzb"),("Snow park + Otaru canal + Shiroi Koibito Park","https://klook.tpx.lu/RUKcyS8N")]),
 "tokyo-one-extra-day-nikko-hakone-fuji-kamakura.html":(_OI,[("Mt Fuji + Lake Kawaguchiko day tour","https://klook.tpx.lu/JvSsmMdx"),("Snow monkeys day tour from Tokyo","https://klook.tpx.lu/6AiFUnBd"),("Hakone Freepass, if you go on your own","https://klook.tpx.lu/QWSt8hvG")]),
 "osaka-one-extra-day-kobe-nara-kyoto-himeji.html":(_OI,[("Nara day tour","https://klook.tpx.lu/iXjpRfzo"),("Kobe day tour","https://klook.tpx.lu/eXIEXdnK"),("Himeji Castle tickets","https://klook.tpx.lu/9LvogwsA")]),
}
DMBOOK_CUSTOM={
 "okinawa-first-trip-how-many-days-naha-or-a-resort-how-to-get-there.html":["If Churaumi is on your list and you won't drive: a bus day tour from Naha does the aquarium, Kouri Island and Cape Manzamo in one day, back in Naha by evening, with no rental car or permit needed. Check the stop list and pick-up point before you book. It's on Klook here if it helps:"],   # 26 Dec self-review #22 OKINAWAFIRST
 "hakone-big-suitcase-forward-carry-store.html":["If your Hakone night includes the ropeway and the lake boat: the Hakone Freepass covers the Odakyu train from Shinjuku and back plus Hakone's buses, ropeway and boat for 2 days (¥7,100 from Shinjuku). For a ryokan-only night, single IC fares come out cheaper. It's on Klook here if it helps:"],   # 26 Dec self-review #21 HAKONE
 "tokyo-rainy-day-indoor-things-to-book.html":["The one to book first on a rainy day: teamLab Planets in Toyosu. It sells no tickets at the door, and wet days fill up (open 8:00–22:00, 20:30 from 31 Dec to 2 Jan, closed 14 Jan). Timed tickets are on Klook here if it helps:"],   # 25 Dec BK10 TOKYORAIN
 "tokyo-winter-evenings-to-book.html":["The one to book first: a Shibuya Sky slot about 30 minutes before sunset (sunset is about 16:30 in December), then stay into the night view; there's no time limit once you're in. Tickets go on sale two weeks ahead and are on Klook here if it helps:"],   # 26 Dec BK11 TOKYONIGHT
 "tokyo-hands-on-experiences-to-book.html":["The one most people pick first: the Asakusa sushi class, about 2 hours in English a minute from the station, where you shape nigiri and roll a maki and eat it all as lunch. Kids from 4 can join. It's on Klook here if it helps:"],   # 31 Dec BK16 TOKYOCLASS
 "private-car-with-driver-japan-when-it-beats-a-tour-bus.html":["For a family or a group, the easy Mt Fuji day is a car with an English-speaking driver from your Tokyo hotel: 5 or 10 hours, tolls included, and you stop where you want. It's on Klook here if it helps:"],   # 1 Jan 2027 BK17 DRIVER
 "osaka-winter-evenings-to-book.html":["The one to book first: Umeda Sky about 30 minutes before sunset (sunset is about 16:55 around New Year), then stay on the open roof into the night; last entry is 22:00 and there's no re-entry. It's on Klook here if it helps:"],   # 27 Dec BK12 OSAKANIGHT
 "hakodate-winter-things-to-book.html":["The one to book first in Hakodate: a Goryokaku Tower ticket for about 15:30, so you see the star fort white with snow from above, then walk the moat as the Hoshi no Yume lights come on (sunset to 19:00, until 28 February). It's on Klook here if it helps:"],   # 29 Dec BK14 HAKODATEWINTER
 "noboribetsu-lake-toya-winter-things-to-book.html":["The easy way to see both in one winter day: a 10-hour tour from Sapporo with Hell Valley steaming in the snow, 100 minutes at Showa Shinzan and the Lake Toya viewpoint with Mt Yotei, no train and bus changes. It's on Klook here if it helps:"],   # 30 Dec BK15 TOYA
 "kyoto-winter-experiences-to-book.html":["The one to book first: the Hozu River boat on an early winter boat (10:00 or 11:30), two hours down the gorge on an open wooden boat to Arashiyama. Dress warm: no heating on board, and no boats 29 Dec to 4 Jan. It's on Klook here if it helps:"],   # 28 Dec BK13 KYOTOWINTER
 "tokyo-night-walks.html":["For hopping between night spots (Asakusa, Shinjuku, Shibuya): the Tokyo Subway Ticket covers every Tokyo Metro and Toei line for 24, 48 or 72 hours (¥1,000 / ¥1,500 / ¥2,000), so you just tap through. It's on Klook here if it helps:"],   # 22 Dec self-review #14 NIGHTWALKS
 "sapporo-winter-evenings-to-book.html":["The one to do first: the ropeway up Mt Moiwa at about 4 pm, so you see Sapporo in daylight, at sunset and lit up (last ride up 21:30, closed 31 Dec and 1 Jan). The ticket is on Klook here if it helps:"],   # 22 Dec BK07 SAPPORONIGHT
 "otaru-winter-things-to-book.html":["The one to time right: the ropeway up Tenguyama in the last half hour of daylight (sunset about 16:05 in late December; last car up 19:48), so you watch Otaru's harbour light up. The ticket is on Klook here if it helps:"],   # 24 Dec BK09 OTARUWINTER
 "hokkaido-winter-tours-to-book-beyond-sapporo.html":["If you want the big one: there's a day tour from Sapporo on the Garinko icebreaker at sunset, then the Sounkyo ice falls lit up at night, back around 23:00. Bring lunch and your passport number. It's on Klook here if it helps:"],   # 20 Dec BK03 HOKKAIDOTOURS
 "sapporo-winter-activities-to-book.html":["The one people talk about afterwards: a half-day ice fishing trip from Sapporo, with the rods, boots and warm gear lent, and your catch fried as tempura on the ice. It's on Klook here if it helps:"],   # 20 Dec BK04 SAPPOROSNOW
 "osaka-kyoto-winter-day-trips-to-book.html":["If the coast day is the one: there's a day tour from Osaka or Kyoto to Ine's boathouses (with the boat ride and the seagulls) and the Amanohashidate viewpoint, about 08:00 to 18:00, no working out rural buses. It's on Klook here if it helps:"],   # 20 Dec BK02 KANSAITRIPS
 "mt-fuji-winter-day-tour-which-to-book.html":["If you'd rather have the Fuji day sorted: the classic tour leaves Tokyo Station at 08:00 for the Chureito Pagoda, Oshino Hakkai and Lake Kawaguchi, back in the early evening, with free cancellation up to 24 hours before (pick the English guide option). It's on Klook here if it helps:"],
 "niseko-winter-tours-and-transfers-to-book.html":["The first thing to book for Niseko is the bus: about 3 hours from New Chitose Airport or Sapporo straight to your Niseko hotel, one suitcase plus ski gear each. It's on Klook here if it helps:"],
 "japan-tax-free-refund-at-the-airport.html":["You'll need mobile data at the airport for the refund app and Visit Japan Web, so if you don't have a plan yet, a Japan eSIM is on Klook here if it helps:"],
 "sounkyo-ice-waterfall-festival-2027.html":["If you'd rather not do the buses: there's a 12-hour day tour from Sapporo with the Garinko icebreaker and the Sounkyo ice festival. Lunch isn't included and drift ice isn't promised. It's on Klook here if it helps:"],
 "kansai-airport-8am-flight-where-to-sleep.html":["If your flight is later in the day: the rapi:t from Namba is the comfortable way to the airport, reserved seat included. It's on Klook here if it helps:"],
 "hokkaido-what-changed-this-winter.html":["If you're going to Asahikawa or Furano by train: the Sapporo-Furano Area Pass covers four days of JR trains, the express seats and the airport train too, and it's cheaper bought before you arrive. It's on Klook here if it helps:"],
 "sapporo-station-which-exit.html":["If you're a family or a group with big bags: there's a private van between New Chitose Airport and your Sapporo hotel door, booked ahead. Pick \"Airport pick-up\" or \"Airport drop-off\" when you book. It's on Klook here if it helps:"],
 "new-chitose-airport-before-your-flight-home.html":["If you're a family or a group with big bags: there's a private van from your hotel door in Sapporo to New Chitose Airport, so no dragging suitcases through snow or busy trains. Just pick \"Airport drop-off\" when you book. It's on Klook here if it helps:"],
 "sapporo-soup-curry-how-to-order.html":["If you'd like company for the first bowl: there are Sapporo food tours where an English-speaking guide takes you round and orders with you. It's on Klook here if it helps:"],
 "sapporo-odori-beer-garden-summer.html":["If your dates don't match the summer weeks: the Sapporo Beer Garden by the beer museum is open all year, with all-you-can-eat lamb BBQ (some plans with free-flow beer) and a table you can book ahead. It's on Klook here if it helps:"],
 "tokyo-night-sakura-illuminations.html":["If you're doing two or three light-ups in one evening: the Tokyo Subway Ticket covers Naka-Meguro, Kudanshita and Roppongi, so you can just hop on. It's on Klook here if it helps:"],
 "sapporo-half-day-winter-ski-jump-sleigh-skiing.html":["If you have one more evening: the Mt. Moiwa ropeway is the night view we'd add. You just swap the voucher at the counter, and bring a warm jacket, it's a lot colder at the top. It's on Klook here if it helps:"],
 "otaru-aquarium-in-winter-with-kids.html":["If you have one more day with the kids: there's a day tour from Sapporo with a snow park, Otaru canal and Shiroi Koibito Park, so no trains or buses to plan. It needs 4 or more people to run. It's on Klook here if it helps:"],
 "hokkaido-in-summer-june-july-or-august.html":["If you land on July or August: there's a day tour from Sapporo, about 10 hours, with Farm Tomita in lavender season, the Shikisai-no-Oka flower hills and the Blue Pond, so you don't need a car. It's on Klook here if it helps:"],
 "furano-lavender-biei-blue-pond-from-sapporo.html":["If you want the lavender and the Blue Pond on the same day: there's a day tour from Sapporo, about 10 hours, with Farm Tomita in lavender season, the Shikisai-no-Oka flower hills and the Blue Pond. It's on Klook here if it helps:"],
 "japan-cherry-blossom-2027-when-and-where.html":["If you're doing Tokyo first, then Kyoto and Osaka: you can get the bullet train tickets in English ahead, and it's worth doing for blossom weekends. They're on Klook here if it helps:"],
 "climb-mt-fuji-from-tokyo-gate-hut-gear.html":["If you'd rather not book the hut and the bus one by one: there are 2-day climbing tours from Tokyo with the bus, a hut bed and a guide in one booking. Summer dates open in spring, so it's one to save for later. It's on Klook here if it helps:"],
 "kawazu-zakura-early-cherry-blossom-february.html":["If you'd rather not plan the trains: there are day tours from Tokyo in February that do the Kawazu river and strawberry picking, some with a stop in Shuzenji. They leave before the night lights, so pick the train if you want those. It's on Klook here if it helps:"],
 "sapporo-beer-museum-and-beer-garden.html":["If you want dinner after the museum: the beer garden next door does an all-you-can-eat Genghis Khan lamb BBQ (some plans with crab and free-flow beer), and you can book your table ahead. It's on Klook here if it helps:"],
 "shirakawa-go-light-up-2027.html":["If you'd rather not plan the buses: there's a day tour from Nagoya that does Takayama's old town and Shirakawa-go in about 10 hours, and some routes stop at the viewpoint. Check which option you pick. It's on Klook here if it helps:"],
 "tokyo-to-sapporo-plane-or-train.html":["Once you land in Sapporo: the Sapporo-Furano Area Pass gives you 4 days of JR trains, the airport train included, and it's cheaper bought before you arrive. It's on Klook here if it helps:"],
 "tokyo-one-extra-day-nikko-hakone-fuji-kamakura.html":["If Mt Fuji is your pick and you'd rather not work out the trains and buses: there are day tours from Tokyo that do the driving. Check the forecast and the free cancellation deadline before you book. It's on Klook here if it helps:"],
 "mt-fuji-lake-kawaguchi-one-day-from-tokyo.html":["If you'd rather not plan the trains and buses: there are Mt Fuji day tours from Tokyo that do the driving for you. Book once the forecast looks clearer and check the free cancellation deadline. It's on Klook here if it helps:"],
 "shiroi-koibito-park-winter-illumination-2026.html":["If you want to go inside: the park ticket covers the paid area with the factory and the chocolate exhibits, and the winter lights outside are free anyway. It's on Klook here if it helps:"],
 "mount-moiwa-ropeway-night-view.html":["If you're going up for the night view: there's a round-trip ticket for the ropeway and the mini cable car, you just swap the voucher at the counter. Bring a warm jacket, it's a lot colder at the top. It's on Klook here if it helps:"],
 "shibuya-sky-tickets-sunset.html":["If you want a sunset slot: Shibuya Sky tickets are for a set entry time and the sunset ones go first, so book once your date is fixed. Bring your passport, they check it at the door now. It's on Klook here if it helps:"],
 "namba-station-which-namba.html":["If you're flying into Kansai and staying around Namba: the Rapi:t is the reserved-seat train straight to Namba in about 35 minutes, with space for your bags. It's on Klook here if it helps:"],
 "osaka-castle-inside-or-just-the-park.html":["If you decide to go inside: with a ticket bought ahead you walk past the ticket counter queue, which gets long on busy days. It's on Klook here if it helps:"],
 "kansai-airport-to-kyoto.html":["If you're taking the HARUKA: you can buy the ticket in English before you land, so there's one less queue at the airport after a long flight. It's on Klook here if it helps:"],
 "new-chitose-airport-to-sapporo.html":["If you're a family or a group with big bags: there's a private van that takes you from New Chitose Airport straight to your hotel door in Sapporo, so no dragging suitcases through snow or busy trains. It's on Klook here if it helps:"],
 "usj-tickets-what-to-book.html":["If Super Nintendo World is a must: there are Express Passes that include timed entry to it and cut the long ride queues, and they can sell out on busy days, so check your date early. It's on Klook here if it helps:"],
 "japan-esim-before-you-fly.html":["If you go with an eSIM: you install it at home before you fly, and maps work the moment you land. No SIM swap and no pocket Wi-Fi to return. It's on Klook here if it helps:"],
 "hiroshima-day-trip-from-osaka-or-kyoto.html":["If you're doing it as a day trip: you can book the Shin-Osaka to Hiroshima bullet train in English ahead and pick your train. It's on Klook here if it helps:"],
 "hiroshima-miyajima-one-day.html":["If you're also doing Kyoto or Osaka trips: the Kansai-Hiroshima Area Pass covers the bullet train to Hiroshima and the JR ferry to Miyajima, so one pass does the whole day. It's on Klook here if it helps:"],
 "park-hyatt-niseko-hanazono-ski-stay.html":["If Park Hyatt is the one: you can check rooms and prices for your dates there, right at the Hanazono side of the mountain. It's on Klook here if it helps:"],
 "tokyo-to-kyoto-osaka-shinkansen.html":["If you're taking the bullet train: you can book your Shinkansen seat in English ahead and pick your train, handy around weekends and holidays when seats go fast. It's on Klook here if it helps:"],
 "shin-osaka-vs-osaka-station.html":["If you're taking the bullet train: you can book your Shinkansen seat in English ahead and pick your train, handy around weekends and holidays when seats go fast. It's on Klook here if it helps:"],
 "suica-in-hokkaido-where-it-works.html":["If you're heading to Furano, Biei or Asahikawa, where your card alone won't do: the Sapporo-Furano Area Pass covers 4 days of JR trains around Sapporo, the airport train included, and it's cheaper bought before you arrive. It's on Klook here if it helps:"],
 "hokkaido-rail-pass-which-one-pays.html":["If you're doing a day trip to Asahikawa or Furano: the Sapporo-Furano Area Pass gives you 4 days of JR trains around Sapporo, the airport train included, and it's cheaper bought before you arrive. You swap the voucher at New Chitose Airport or Sapporo Station. It's on Klook here if it helps:"],
 "tokyo-ic-card-or-subway-pass.html":["If you'll ride the subway 4 or more times a day: the Tokyo Subway Ticket gives you unlimited Tokyo Metro and Toei rides for 24, 48 or 72 hours (not JR), and there's a QR e-ticket option. It's on Klook here if it helps:"],
 "sapporo-in-december-2026.html":["If you want a snow day without planning it: there's a day tour that leaves from the TV Tower in Odori with a snow park, Otaru's canal and Shiroi Koibito Park. It's on Klook here if it helps:"],
 "osaka-winter-drives-with-kids.html":["If Hirakata is the one: you can get the park entry e-ticket in English before you go. It's on Klook here if it helps:"],
 "tokyo-winter-drives-fuji-hakone-nikko.html":["If you'd rather not drive the Fuji day yourself: there are Mt Fuji day tours from Tokyo, book once the forecast looks clearer. It's on Klook here if it helps:"],
 "osaka-winter-drives-kobe-omihachiman-nara.html":["If Kobe is the one: you can get the Rokkosan Snow Park ticket ahead, with a sled, ski or snowboard rental plan included. It's on Klook here if it helps:"],
 "ice-fishing-near-sapporo-wakasagi.html":["If you'd rather not sort transport and gear: there's a half-day ice fishing tour with hotel pick-up in Sapporo, a tent on the ice, a guide, and your catch fried as tempura on the spot. It's on Klook here if it helps:"],
 "sapporo-teine-ski-snowboard-or-sled.html":["If you'd rather not sort the bus and tickets yourself: there's a Teine ski day from Sapporo with hotel pick-up, the bus and your lift ticket in one booking. It's on Klook here if it helps:"],
 "sapporo-where-to-stay-first-trip.html":["Once you've picked the area, you can compare rooms around Odori, Sapporo Station and Susukino for your dates in one search, with the map view to check the walk to the station. It's on Expedia here if it helps:"],
 "tokyo-where-to-stay-first-trip.html":["Once you know which area suits you, you can compare rooms there for your dates in one search, and the map view shows how far each one is from the station. It's on Expedia here if it helps:"],
 "kyoto-where-to-stay-first-trip.html":["Once you've picked the area, you can compare rooms for your dates in one search. The map view helps a lot in Kyoto, since the bus stop matters more than the address. It's on Expedia here if it helps:"],
 "fukuoka-where-to-stay-first-trip.html":["Once you've picked Hakata or Tenjin, you can compare rooms there for your dates in one search. It's on Expedia here if it helps:"],
 "kanazawa-where-to-stay-station-korinbo-higashi-chaya.html":["Once you've picked the area, you can compare rooms for your dates in one search, with the map to check the walk to the station or the bus stop. It's on Expedia here if it helps:"],
 "hakone-base-yumoto-gora-lake-ashi.html":["Once you know which part of Hakone suits you, you can compare ryokan and hotels there for your dates in one search. Worth filtering for rooms with a private bath if that matters to you. It's on Expedia here if it helps:"],
 "osaka-hotels-by-budget.html":["When you've got your budget and area, you can compare rooms for your dates in one search and sort by price. It's on Expedia here if it helps:"],
 "nakazakicho-vs-umeda-hotel.html":["Whichever side you pick, you can compare rooms around Umeda for your dates in one search, with the map to check the walk to your train. It's on Expedia here if it helps:"],
 "noda-osaka-base-for-umeda.html":["If you want to compare Noda with Umeda for your dates, one search on the map shows both side by side. It's on Expedia here if it helps:"],
 "naha-where-to-stay-do-you-need-a-car.html":["Once you know whether you're driving, you can compare rooms for your dates in one search and check parking in the filters. It's on Expedia here if it helps:"],
 "shibuya-quiet-base-yoyogi.html":["If you want to compare the quieter side with central Shibuya for your dates, the map view in one search shows both. It's on Expedia here if it helps:"],
 "tokyo-last-train-times-and-where-to-stay.html":["If you'd rather not race the last train, you can compare rooms near where you'll be in the evening for your dates in one search. It's on Expedia here if it helps:"],
 "niseko-first-ski-trip-from-new-chitose.html":["If you'd rather not fly with skis, Rhythm in Niseko rents ski or snowboard gear and ski wear for your dates, so you can book it before you land. It's on Klook here if it helps:"],
 "biei-blue-pond-winter-from-sapporo.html":["Btw getting to the Blue Pond in winter takes a bit of planning. There's a day tour from Sapporo that does the Blue Pond when it's lit up, plus Ningle Terrace and the Shikisai-no-Oka snow fields, so you don't have to work out any buses in the snow. It's on Klook here if it helps:"],
 "furano-in-winter-from-sapporo.html":["If you want Ningle Terrace lit up without driving on snow: there's a later-start tour from Sapporo with Shikisai-no-Oka, the Blue Pond lit up and Ningle Terrace after dark. It's on Klook here if it helps:"],
 "sapporo-snow-fun-without-skiing.html":["Easiest one in the city: the snow park at Sapporo Dome runs 19 Dec to 28 Feb, and you can add snow rafting or a snowmobile ride. You just book a time and show up. It's on Klook here if it helps:"],
 "otaru-from-sapporo-half-day-or-overnight.html":["If you're a group and want some snow play too: there's a day tour from Sapporo with Otaru canal, Shiroi Koibito Park and a snow park in one day. It needs 4 or more people to run. It's on Klook here if it helps:"],
 "yoichi-whisky-distillery-from-otaru.html":["If the free distillery tour slots are gone or the train times don't fit, there are day tours from Sapporo that stop at the Yoichi distillery with transport sorted. It's on Klook here if it helps:"],
 "sapporo-winter-day-trips-to-book.html":["If the zoo day is the one: the tour from Sapporo has a few routes, zoo + Ningle Terrace or zoo + the Blue Pond, so pick the one you want when you book. It's on Klook here if it helps:"],
 "tokyo-winter-day-trips-to-book.html":["If the snow monkeys are the one: the day tour from Shinjuku includes a sukiyaki lunch and the park ticket, about 12 hours, and it costs less than the bullet train and bus pass on your own. It's on Klook here if it helps:"],   # 20 Dec BK01
 "sapporo-winter-things-i-wish-i-knew.html":["If you want one easy day out of the city: there's a Noboribetsu + Lake Toya day tour from Sapporo, the steaming Hell Valley and the lake without working out the trains. It's on Klook here if it helps:"],
 "sapporo-where-locals-eat.html":["If you'd like someone to show you around first: there are Sapporo food tours where an English-speaking guide takes you through the market and orders with you, then you can go back on your own. It's on Klook here if it helps:"],
 "food-near-sapporo-station.html":["If you'd rather not queue alone: there are evening food tours in Sapporo with soup curry, ramen and seafood stops, with a guide who orders for you. It's on Klook here if it helps:"],
 "sapporo-everyday-eats-jingisukan-miso-ramen.html":["If you want the easy version: there are Susukino evening food tours where a guide orders the lamb barbecue and ramen with you. It's on Klook here if it helps:"],
 "sapporo-extra-day-otaru-jozankei-asahikawa.html":["For Jozankei, if you'd rather not book the bus yourself: there are day tours from Sapporo with the onsen included. It's on Klook here if it helps:"],
 "sapporo-station-to-jozankei-onsen-bus.html":["If you'd rather not juggle bus times at all: there are Jozankei day tours from Sapporo with the onsen included and the ride back sorted. It's on Klook here if it helps:"],   # 19 Dec, KAPPA Reel
 "daimaru-sapporo-food-hall.html":["If you'd like someone to take you round the food in Sapporo: there are evening food tours where an English-speaking guide orders with you (seafood, ramen, soup curry). It's on Klook here if it helps:"],   # 19 Dec, DAIMARU Reel
 "namba-station-exit-for-dotonbori.html":["Fun one while you're there: a short boat ride under the Dotonbori bridges, a few minutes from the exit. It's on Klook here if it helps:"],
 "new-year-in-osaka-2026-2027.html":["Many small Osaka restaurants close on 1–3 January, so the days before are the time to eat local: there are Osaka food tours where a local guide takes you round the counters and orders with you. It's on Klook here if it helps:"],   # 24 Dec 21:20 self-review #18, OSAKANEWYEAR
 "shinsekai-kushikatsu-where-to-eat.html":["If you'd like someone with you for your first kushikatsu night: there are Osaka food tours where a local guide orders for you and explains the house rules as you go. It's on Klook here if it helps:"],   # 23 Dec 21:20 self-review #16, SHINSEKAI (kushikatsu do/don't Reel)
 "food-near-namba-station.html":["If you'd rather not pick a place off the street around Dotonbori: there are Osaka food tours where a local guide takes you to the places and orders for you. It's on Klook here if it helps:"],   # 23 Dec 21:20 self-review #16, TAKOYAKI (Dotonbori touts do/don't Reel)
 "osaka-live-like-a-local.html":["If you'd like a local to show you the food side of Osaka first: there are Osaka food tours where a guide orders for you and explains what you're eating, then you can go back on your own. It's on Klook here if it helps:"],   # 23 Dec self-review, LOCAL (Osaka packed vs worth it, 10 DMs/24 h)
 "osaka-local-markets.html":["If you want someone to show you how the stalls work: there are Osaka food tours where a local guide orders for you and explains what you're eating. It's on Klook here if it helps:"],
 "osaka-dishes-visitors-never-order.html":["If you'd like someone to order for you: there are Osaka food tours through Shinsekai and Namba with a guide who knows these dishes. It's on Klook here if it helps:"],
 "akashiyaki-vs-osaka-takoyaki.html":["If you want to try a bunch of them in one go: there are Osaka street-food tours with someone who knows the stalls. It's on Klook here if it helps:"],
 "osaka-winter-unique-things-to-book.html":["The fun one: a sumo show in Shinsekai with former sumo wrestlers, you can step into the ring, and snacks and a drink are included. It's on Klook here if it helps:"],
 "osaka-castle-which-side-to-stay.html":["You can get the castle keep ticket in English before your morning walk, so no queue at the ticket office. It's on Klook here if it helps:"],
 "hirakata-park-after-lunch-pass-or-pay-per-ride.html":["You can get the entry e-ticket in English before you go (ride tickets are still bought inside on the day). It's on Klook here if it helps:"],
 "kobe-beef-8000-yen-lunch-or-dinner.html":["If you want the table sorted before you go: you can reserve a Kobe beef meal in English for a set time. It's on Klook here if it helps:"],
 "kobe-kitano-and-waterfront-in-one-day.html":["If you'd rather not plan the trains: there are Kobe day tours from Osaka with Kitano, Chinatown and the harbour, guide and transport sorted. It's on Klook here if it helps:"],
 "nada-sake-two-breweries-after-lunch.html":["If you want the tastings explained: there's a sake brewery walking tour in Nada with an English-speaking guide. The museums are free without one too. It's on Klook here if it helps:"],
 "amanohashidate-day-trip-from-osaka-how-much-time.html":["Easier way: day tours from Osaka or Kyoto with the transport sorted, and many add Ine's boathouses, which are hard to fit in by train. It's on Klook here if it helps:"],
 "fushimi-inari-and-sake-district-which-order.html":["If you want more than the museum: there are Fushimi sake tours with an English-speaking guide and more breweries. It's on Klook here if it helps:"],
 "uji-noon-start-byodoin-or-matcha-first.html":["Nice add-on in Uji: you can grind or whisk your own matcha with a host, booked ahead for a set time. It's on Klook here if it helps:"],
 "uji-tea-food-beyond-matcha-ice-cream.html":["Nice add-on in Uji: you can grind or whisk your own matcha with a host, booked ahead for a set time. It's on Klook here if it helps:"],
 "arashiyama-overnight-for-first-light.html":["If you'd rather not plan the trains: there are guided mornings in the bamboo grove and Tenryu-ji. It's on Klook here if it helps:"],
 "nara-deer-rules-crackers-bowing.html":["If you want it easy: Nara day tours from Osaka or Kyoto with a guide who knows where the deer gather, plus Todai-ji and Kasuga Taisha in one morning. It's on Klook here if it helps:"],
 "tokyo-markets-tsukiji-ameyoko-togoshi-sunamachi.html":["If you want someone to pick the stalls for you: there are Tsukiji food walks with a guide who explains what you're tasting. Just check the tour runs on a market day. It's on Klook here if it helps:"],
 "tokyo-sweets-taiyaki-ningyo-yaki-anmitsu.html":["Fun one after tasting them: you can make Japanese sweets yourself at a wagashi class in Tokyo. It's on Klook here if it helps:"],
 "ginza-food-halls-mitsukoshi-matsuya-ginza-six.html":["If you'd like a guide to pick the snacks: there are Tokyo food tours that tell you what you're eating as you go. It's on Klook here if it helps:"],
 "tokyo-with-kids-winter-indoor-days.html":["Handy with tired kids: you can get Sumida Aquarium tickets ahead and skip the counter. It's in the Skytree complex, so the two make one afternoon. It's on Klook here if it helps:"],
 "sensoji-morning-or-evening.html":["If you want the kimono photos: you can book a kimono rental in Asakusa, early slots are best for the quiet morning. It's on Klook here if it helps:"],
 "shibuya-station-which-exit.html":["SHIBUYA SKY works on set time slots, and the sunset ones go first, so it's worth booking ahead. It's on Klook here if it helps:"],
 "kawaguchiko-cloudy-fuji-forecast.html":["If you'd rather not plan the buses: there are Mt Fuji day tours from Tokyo. Book once the forecast looks clearer and check the free cancellation deadline. It's on Klook here if it helps:"],
 "hakone-freepass-ryokan-one-night.html":["If your plan has the ropeway and the Lake Ashi boat, you can get the 2-day Freepass ahead in English. It's on Klook here if it helps:"],
 "tokyo-winter-unique-things-to-book.html":["The one we'd look at: a 2-day trip with Ginzan Onsen's snowy hot-spring street, the frozen snow monster trees from the Zao ropeway and a night at a hot-spring hotel. Hard to plan yourself in winter. It's on Klook here if it helps:"],
 "kaiyukan-dinner-after-the-aquarium.html":["You can pick a Kaiyukan entry time that fits your dinner plan, so no queue at the gate. It's on Klook here if it helps:"],
 "himeji-castle-and-garden-back-in-osaka-by-six.html":["You can get the Himeji Castle ticket ahead and skip the counter line in the morning. It's on Klook here if it helps:"],
 "tokyo-skytree-or-tokyo-tower.html":["If Skytree is your pick: you can get the Tembo Deck ticket for your date in English before you go, so you skip the ticket counter on the 4th floor. It's on Klook here if it helps:"],
 "jigokudani-snow-monkeys-from-tokyo.html":["If you'd rather skip the bullet train, the bus pass and the icy trail planning: there's a day coach tour from Shinjuku with an English guide that includes the park ticket, about 2 hours with the monkeys and a beef sukiyaki lunch, back in Shinjuku around 20:00. It's on Klook here if it helps:"],
 "noboribetsu-onsen-from-sapporo-day-trip-or-night.html":["If you'd rather not juggle the train and the onsen bus in the snow: there's a one-day bus tour from Sapporo that does Noboribetsu's Hell Valley and Lake Toya with the snowy view of Mt Yotei, back the same evening. It's on Klook here if it helps:"],
 "umeda-sky-building-from-osaka-station.html":["If you're going for sunset: you can get the Kuchu Teien Observatory ticket ahead (the building's own site points to this one), so you go straight up instead of queuing at the counter. It's on Klook here if it helps:"],
 "kansai-airport-to-osaka.html":["If your hotel is in Umeda, Tennoji or near Shin-Osaka: the HARUKA gets you there with no change, and you can buy the ticket in English before you land, so there's one less queue after the flight. It's on Klook here if it helps:"],
 "asahiyama-zoo-in-winter-from-sapporo.html":["If you'd rather not juggle the train and the bus: there's a day tour from Sapporo with the zoo and the penguin walk, then Ningle Terrace or the Blue Pond depending on the route you pick. It's on Klook here if it helps:"],
}
DMBOOK_LINES=["If it helps, here's the direct link on Klook to book {x}:",
 "Some people like to book {x} in advance, so here's the Klook link in case that's you:",
 "In case you'd rather sort out {x} before the trip, this is the Klook link we'd use:",
 "Not a must, but if you like having things booked ahead, {x} is on Klook here:",
 "A small tip from us: booking {x} in advance means one less thing to figure out on the day. Here's the Klook link:",
 "We get asked where to book {x} a lot, so here's the Klook link:",
 "Whenever you're ready, {x} is on Klook here:"]
DMBOOK={
 "osaka-night-owls.html":("an evening bar-hopping food tour in Osaka","https://www.klook.com/en-US/activity/149852-local-bar-hopping-food-tour-in-osaka/"),   # 31 Dec 17:41 UPDATE NIGHT = Klook 149852
 "okinawa-first-trip-how-many-days-naha-or-a-resort-how-to-get-there.html":("a Churaumi and northern Okinawa bus day tour from Naha","https://klook.tpx.lu/bL9addZ1"),   # 26 Dec self-review #22: OKINAWAFIRST Reel (okinawa-winter-skip-these-3-go-here), link already used on northern-okinawa page
 "hakone-big-suitcase-forward-carry-store.html":("the Hakone Freepass","https://klook.tpx.lu/QWSt8hvG"),   # 26 Dec self-review #21: HAKONE Reel (hakone-one-night-leave-the-suitcase), link already used for FREEPASS
 "hokuriku-arch-pass-is-it-worth-it-tokyo-kanazawa-kyoto-osaka.html":("the Hokuriku Arch Pass","https://klook.tpx.lu/PzHiczfl"),   # main chat 25 Dec 15:35
 "kanazawa-first-trip-how-many-days-how-to-get-there-from-tokyo-osaka-kyoto.html":("the Shirakawa-go and Takayama day tour from Kanazawa","https://klook.tpx.lu/IY6ktdUe"),   # main chat 25 Dec 15:35
 "jr-tokyo-wide-pass-is-it-worth-it-which-trips-make-it-pay.html":("the JR Tokyo Wide Pass","https://klook.tpx.lu/hLGyREds"),   # main chat 25 Dec 13:40
 "kinosaki-onsen-from-osaka-winter-crab.html":("the Kounotori train from Osaka to Kinosaki Onsen","https://klook.tpx.lu/IXYD8ovE"),   # main chat 25 Dec 13:40
 "fuji-q-highland-tickets-which-pass-to-buy-and-how-to-get-there-from-tokyo.html":("a highway bus seat from Tokyo to Fuji-Q Highland","https://klook.tpx.lu/bpTOFV6x"),   # 25 Dec guides sprint run 10: FUJIQ = klook/tokyo-fuji-highway-bus
 "nikko-pass-world-heritage-area-or-all-area-which-one-is-it-worth-it.html":("the NIKKO PASS as a digital ticket","https://klook.tpx.lu/58maYW7O"),   # 25 Dec guides sprint run 10: NIKKOPASS = klook/nikko (tour; the pass itself needs a tracked link)
 "fukuoka-tower-tickets-hours-best-time-how-to-get-there.html":("a Fukuoka Tower ticket","https://klook.tpx.lu/Ss6k7Jdz"),   # 25 Dec guides sprint run 10: wired klook/fukuoka-tower (link made 25 Dec 09:40)
 "haruka-one-way-ticket-from-kansai-airport-is-it-worth-it-how-to-buy.html":("a JR Haruka airport express ticket","https://klook.tpx.lu/pGa8q3nC"),   # 25 Dec guides sprint run 10: wired klook/haruka-express (link made 25 Dec 09:40)
 "yufuin-day-trip-from-fukuoka-train-bus-or-tour.html":("the JR Kyushu Rail Pass for Northern Kyushu (only if Yufuin is not your only long train ride)","https://klook.tpx.lu/VQLxPKle"),   # 25 Dec guides sprint run 10: wired klook/kyushu-rail-pass (link made 25 Dec 09:40)
 "kerama-islands-day-trip-from-naha-tokashiki-or-zamami.html":("a Kerama snorkelling day tour from Naha","https://klook.tpx.lu/eldlubvu"),   # 25 Dec guides sprint run 10: wired klook/kerama-snorkel-tour (link made 25 Dec 09:40)
 "legoland-japan-nagoya-tickets-prices-how-to-get-there.html":("LEGOLAND Japan tickets in Nagoya","https://klook.tpx.lu/zAgY8ZmJ"),   # 25 Dec guides sprint run 10: wired klook/legoland-japan (link made 25 Dec 09:40)
 "northern-okinawa-in-one-day-bus-tour-or-rental-car.html":("a northern Okinawa bus day tour from Naha","https://klook.tpx.lu/bL9addZ1"),   # 25 Dec guides sprint run 10: wired klook/churaumi-bus-tour (link made 25 Dec 09:40)
 "okinawa-world-gyokusendo-cave-from-naha-tickets-bus.html":("an Okinawa World ticket","https://klook.tpx.lu/zf9SCYhe"),   # 25 Dec guides sprint run 10: wired klook/okinawa-world (link made 25 Dec 09:40)
 "nagoya-port-aquarium-tickets-show-times-how-to-get-there.html":("a Port of Nagoya Public Aquarium ticket","https://klook.tpx.lu/a5g98PhT"),   # 25 Dec guides sprint run 10: wired klook/nagoya-aquarium (link made 25 Dec 09:40)
 "fukuoka-first-trip-how-many-days-how-to-get-there.html":("your Shinkansen ticket from Osaka to Hakata","https://klook.tpx.lu/ry1hjyY1"),   # 25 Dec guides sprint run 10: wired klook/sanyo-shinkansen (link made 25 Dec 09:40)
 "tokyo-street-go-kart-which-driving-permit-you-need.html":("a street go-kart ride in Tokyo (bring the right paper driving permit)","https://klook.tpx.lu/aV2FYNYr"),   # 25 Dec guides sprint run 10: wired klook/tokyo-go-kart (link made 25 Dec 09:40)
 "teamlab-forest-fukuoka-tickets-what-to-expect-boss-ezo.html":("a teamLab Forest Fukuoka ticket","https://klook.tpx.lu/JWOsOnc2"),   # 25 Dec guides sprint run 10: wired klook/teamlab-forest-fukuoka (link made 25 Dec 09:40)
 "tokyo-rainy-day-indoor-things-to-book.html":("a teamLab Planets timed ticket","https://klook.tpx.lu/fE4JyQsL"),   # 25 Dec BK10 TOKYORAIN = klook/teamlab-planets (Klook 25300)
 "tokyo-winter-evenings-to-book.html":("a Shibuya Sky ticket","https://klook.tpx.lu/LPNifjyt"),   # 26 Dec BK11 TOKYONIGHT = klook/shibuya-sky-tickets-sunset
 "tokyo-hands-on-experiences-to-book.html":("the Asakusa sushi class","https://klook.tpx.lu/81jxyIA7"),   # 31 Dec BK16 TOKYOCLASS = klook/sushi-class-tokyo
 "private-car-with-driver-japan-when-it-beats-a-tour-bus.html":("the Tokyo car with an English-speaking driver","https://klook.tpx.lu/q64Oe1BZ"),   # 1 Jan 2027 BK17 DRIVER = klook/car-driver-tokyo-fuji
 "osaka-winter-evenings-to-book.html":("an Umeda Sky observatory ticket","https://klook.tpx.lu/MO1IcfRw"),   # 27 Dec BK12 OSAKANIGHT = Klook 78669 (official partner page)
 "hakodate-winter-things-to-book.html":("a Goryokaku Tower ticket","https://www.klook.com/en-US/activity/45064-goryokaku-tower-ticket-hokkaido/"),   # 29 Dec BK14 HAKODATEWINTER (Klook 45064, untracked: no tpx link yet)
 "noboribetsu-lake-toya-winter-things-to-book.html":("the Noboribetsu + Lake Toya day tour","https://klook.tpx.lu/qxxaLJV2"),   # 30 Dec BK15 TOYA (tracked)
 "kyoto-winter-experiences-to-book.html":("a Hozugawa river boat ticket","https://klook.tpx.lu/dxGpTtAq"),   # 28 Dec BK13 KYOTOWINTER = klook/hozugawa-boat (Klook 74947)
 "nikko-and-lake-chuzenji-in-one-day.html":("a Nikko day tour from Tokyo","https://klook.tpx.lu/BeAf8nug"),   # 25 Dec Reels producer: CHUZENJI Reel (nikko winter) = klook/nikko
 "hiroshima-first-trip-how-many-days-where-to-stay-how-to-get-there.html":("the JR Kansai-Hiroshima Area Pass (only if you come from Osaka or Kyoto and go back)","https://klook.tpx.lu/CS8pOCzP"),   # 25 Dec guides sprint run 9: HIROSHIMAFIRST = klook/japan-rail-pass-when-it-pays-2 (Kansai-Hiroshima pass)
 "tokyo-to-mt-fuji-highway-bus-how-to-book-which-stop-to-get-off.html":("a Tokyo to Mt Fuji highway bus seat","https://klook.tpx.lu/bpTOFV6x"),   # 25 Dec guides sprint run 9: FUJIBUS = klook/tokyo-fuji-highway-bus
 "kobe-port-tower-tickets-is-it-worth-going-up.html":("a Kobe Port Tower ticket","https://klook.tpx.lu/p8hk2Xsh"),   # 25 Dec guides sprint run 8: PORTTOWER = klook/kobe-port-tower
 "kobe-animal-kingdom-tickets-how-to-get-there-is-it-worth-the-trip.html":("a Kobe Animal Kingdom ticket","https://klook.tpx.lu/zWPySW9x"),   # 25 Dec guides sprint run 8: KINGDOM = klook/kobe-animal-kingdom
 "osaka-river-cruises-which-one-tombori-aqua-liner-or-castle-boat.html":("the Osaka Amazing Pass","https://klook.tpx.lu/5HaFwUOW"),   # 25 Dec guides sprint run 8: TOMBORI = klook/osaka-amazing-pass (pass covers the three boats)
 "nagoya-first-trip-how-many-days-how-to-get-there.html":("your Shinkansen tickets","https://klook.tpx.lu/ytdg4nXP"),   # 25 Dec guides sprint run 7: NAGOYAFIRST = klook/tokyo-to-kyoto-osaka-shinkansen
 "tokyo-bay-yakatabune-dinner-cruise-is-it-worth-it-how-to-book.html":("a yakatabune dinner cruise on Tokyo Bay","https://klook.tpx.lu/0se9TE2d"),   # 25 Dec guides sprint run 7: YAKATABUNE = klook/yakatabune
 "tempozan-ferris-wheel-and-santa-maria-cruise-osaka-are-they-worth-it.html":("a Tempozan Ferris Wheel ticket","https://klook.tpx.lu/0OS4VHSL"),   # 25 Dec guides sprint run 7: TEMPOZAN = klook/tempozan-wheel
 "kansai-rail-pass-which-one-jr-kansai-area-wide-or-kansai-hiroshima.html":("the JR Kansai-Hiroshima Area Pass","https://klook.tpx.lu/CS8pOCzP"),   # 25 Dec guides sprint run 7: KANSAIPASS = klook/japan-rail-pass-when-it-pays-2
 "spa-laqua-tokyo-dome-is-it-worth-it-prices-hours-tattoo-rule.html":("Spa LaQua admission at Tokyo Dome","https://klook.tpx.lu/h7ehXVVe"),   # 25 Dec guides sprint run 6: LAQUA = klook/spa-laqua
 "legoland-discovery-center-osaka-or-kids-plaza-osaka-which-one.html":("LEGOLAND Discovery Center Osaka tickets","https://klook.tpx.lu/G6i4fdx2"),   # 25 Dec guides sprint run 6: LEGOLAND = klook/legoland-osaka
 "tsutenkaku-tower-tickets-is-it-worth-going-up.html":("Tsutenkaku tower tickets","https://klook.tpx.lu/hg6AH92u"),   # 25 Dec guides sprint run 5: TSUTENKAKU = klook/tsutenkaku
 "mt-fuji-panoramic-ropeway-kawaguchiko-worth-it-queue.html":("the Mt Fuji Panoramic Ropeway round-trip ticket","https://klook.tpx.lu/0UzUr8r5"),   # 24 Dec guides sprint run 4: KACHIKACHI = klook/fuji-panoramic-ropeway
 "shibuya-sky-sold-out-tokyo-city-view-roppongi-hills.html":("Tokyo City View tickets at Roppongi Hills","https://klook.tpx.lu/yFjn9DJ3"),   # 24 Dec guides sprint run 4: ROPPONGI = klook/roppongi-hills-view
 "tokyo-disneyland-or-disneysea-which-park-which-ticket.html":("Tokyo Disney park tickets","https://klook.tpx.lu/2FawIgGJ"),   # 24 Dec guides sprint: DISNEY = links.csv klook/tokyo-disneyland
 "sagano-romantic-train-tickets-arashiyama.html":("Sagano Romantic Train tickets","https://klook.tpx.lu/dKZwN4QC"),   # 24 Dec guides sprint run 2: TOROKKO = klook/sagano-romantic-train
 "kyoto-kimono-rental-where-to-rent-what-it-costs.html":("a Kyoto kimono rental","https://klook.tpx.lu/ehHgahS6"),   # 24 Dec guides sprint run 2: KIMONO = klook/kimono-kyoto
 "narita-or-haneda-limousine-bus-or-train-to-your-hotel.html":("the airport limousine bus from Narita","https://klook.tpx.lu/Tr8byokJ"),   # 24 Dec guides sprint run 2: AIRPORTBUS = klook/narita-limousine-bus
 "osaka-observation-decks-harukas-300-umeda-sky-or-sakishima.html":("the Umeda Sky observatory ticket","https://klook.tpx.lu/MO1IcfRw"),   # 24 Dec guides sprint run 2: OSAKAVIEW = klook/umeda-sky-building-from-osaka-station
 "sumida-aquarium-or-sunshine-aquarium-which-one-to-pick.html":("Sumida Aquarium tickets","https://klook.tpx.lu/QHE5XOPq"),   # 24 Dec guides sprint run 3: SUMIDA = klook/sumida-aquarium
 "enoshima-kamakura-freepass-worth-it-from-shinjuku.html":("the Enoshima-Kamakura Freepass","https://klook.tpx.lu/Nz6hTdVc"),   # 24 Dec guides sprint run 3: ENODEN = klook/enoshima-kamakura-pass
 "harry-potter-studio-tour-tokyo-tickets-how-to-book.html":("Harry Potter Studio Tour Tokyo tickets","https://klook.tpx.lu/cfSjbTB1"),   # 24 Dec guides sprint run 3: POTTER = klook/harry-potter-studio-tour
 "hozugawa-river-boat-ride-kameoka-to-arashiyama.html":("the Hozugawa river boat ride","https://klook.tpx.lu/dxGpTtAq"),   # 24 Dec guides sprint run 3: HOZUGAWA = klook/hozugawa-boat
 "kaiyukan-tickets-best-time-to-visit.html":("Kaiyukan tickets","https://klook.tpx.lu/oftdoOnC"),   # 24 Dec guides sprint: WHALESHARK = klook/kaiyukan
 "kyoto-first-trip-how-many-days-where-to-stay-how-to-get-there.html":("your Shinkansen tickets","https://klook.tpx.lu/ytdg4nXP"),   # 24 Dec guides sprint: KYOTOFIRST = klook/tokyo-to-kyoto-osaka-shinkansen
 "tokyo-night-walks.html":("the Tokyo Subway Ticket","https://klook.tpx.lu/rGXFlBSM"),   # 22 Dec self-review #14 NIGHTWALKS (Tokyo packed-vs-worth-it Reel), same link as SUICA
 "sapporo-winter-evenings-to-book.html":("the Mt. Moiwa ropeway ticket","https://klook.tpx.lu/krokaDnF"),   # 22 Dec BK07 SAPPORONIGHT
 "otaru-winter-things-to-book.html":("the Tenguyama ropeway ticket","https://klook.tpx.lu/t7Dd4mTy"),   # 24 Dec BK09 OTARUWINTER = Klook 50815
 "hokkaido-winter-tours-to-book-beyond-sapporo.html":("the icebreaker + Sounkyo ice festival day tour","https://klook.tpx.lu/CDMZs6hR"),   # 20 Dec BK03 = Klook 170418
 "sapporo-winter-activities-to-book.html":("the ice fishing half-day","https://klook.tpx.lu/dpLazXVx"),   # 20 Dec BK04 = Klook 184104
 "osaka-kyoto-winter-day-trips-to-book.html":("the Amanohashidate + Ine day tour","https://klook.tpx.lu/xY1POObD"),   # 20 Dec BK02 KANSAITRIPS (Klook search link for Amanohashidate tours)
 "mt-fuji-winter-day-tour-which-to-book.html":("the classic Mt Fuji day tour","https://klook.tpx.lu/fQf24JRu"),   # 20 Dec BK05, igdm-fujitour = Klook 93901
 "niseko-winter-tours-and-transfers-to-book.html":("the Niseko resort bus","https://klook.tpx.lu/E2e8slpa"),   # 20 Dec BK06, igdm-nisekotours = Klook 82391
 "sounkyo-ice-waterfall-festival-2027.html":("the icebreaker + Sounkyo ice festival day tour","https://klook.tpx.lu/CDMZs6hR"),   # 19 Dec Reels run, same tour link as WINTERFESTIVAL
 "kansai-airport-8am-flight-where-to-sleep.html":("the rapi:t airport train ticket","https://klook.tpx.lu/IPIxOBQm"),   # 19 Dec Reels run, same link as NAMBA rapi:t
 "japan-tax-free-refund-at-the-airport.html":("a Japan eSIM","https://klook.tpx.lu/LSRU3Zbv"),   # 19 Dec Reels run, same link as ESIM
 "hokkaido-what-changed-this-winter.html":("the Sapporo-Furano Area Pass","https://klook.tpx.lu/qqpA7lK9"),   # 18 Dec, same link as RAILPASS
 "otaru-snow-light-path-2027.html":("the Asahiyama Zoo day tour","https://klook.tpx.lu/aFC9Hrzb"),   # 18 Dec
 "abashiri-drift-ice-cruise-aurora.html":("the icebreaker day tour from Sapporo","https://klook.tpx.lu/CDMZs6hR"),   # 17 Dec, igdm-driftice
 "hokkaido-winter-festivals-2027.html":("the icebreaker + Sounkyo ice festival day tour","https://klook.tpx.lu/CDMZs6hR"),   # 17 Dec
 "sapporo-soup-curry-how-to-order.html":("a Sapporo food tour","https://klook.tpx.lu/cvRC4PP9"),   # 17 Dec, same link as SOUPCURRY
 "sapporo-odori-beer-garden-summer.html":("the Sapporo Beer Garden buffet","https://klook.tpx.lu/bNJYHrEh"),   # 17 Dec, same link as BEER
 "tokyo-night-sakura-illuminations.html":("the Tokyo Subway Ticket","https://klook.tpx.lu/rGXFlBSM"),   # 17 Dec, same link as SUICA
 "sapporo-half-day-winter-ski-jump-sleigh-skiing.html":("the Mt. Moiwa ropeway ticket","https://klook.tpx.lu/krokaDnF"),   # 17 Dec, with the half-day Reel
 "otaru-aquarium-in-winter-with-kids.html":("the snow park + Otaru day tour","https://klook.tpx.lu/RUKcyS8N"),
 "hokkaido-in-summer-june-july-or-august.html":("the Furano, Biei and Blue Pond day tour","https://klook.tpx.lu/GQ9TiXJJ"),   # 17 Dec: same tour + link as LAVENDER (igdm-lavender)
 "furano-lavender-biei-blue-pond-from-sapporo.html":("the Furano, Biei and Blue Pond day tour","https://klook.tpx.lu/GQ9TiXJJ"),   # 16 Dec, igdm-lavender (Klook 89271)
 "japan-cherry-blossom-2027-when-and-where.html":("your Shinkansen tickets","https://klook.tpx.lu/ytdg4nXP"),
 "hokkaido-winter-3-5-or-7-days.html":("the Asahiyama Zoo day tour","https://klook.tpx.lu/aFC9Hrzb"),
 "climb-mt-fuji-from-tokyo-gate-hut-gear.html":("a Mt Fuji climbing tour","https://klook.tpx.lu/OHG3BRdJ"),   # 16 Dec, igdm-fujiclimb
 "kawazu-zakura-early-cherry-blossom-february.html":("a Kawazu cherry blossom day tour","https://klook.tpx.lu/xQtvu1eA"),   # 16 Dec, igdm-kawazu
 "sapporo-beer-museum-and-beer-garden.html":("the Sapporo Beer Garden buffet","https://klook.tpx.lu/bNJYHrEh"),
 "shirakawa-go-light-up-2027.html":("the Shirakawa-go + Takayama day tour","https://klook.tpx.lu/9CAkv7vJ"),   # 16 Dec, igdm-shirakawago
 "japan-rail-pass-when-it-pays.html":("your Shinkansen tickets","https://klook.tpx.lu/ytdg4nXP"),
 "tokyo-to-sapporo-plane-or-train.html":("the Sapporo-Furano Area Pass","https://klook.tpx.lu/qqpA7lK9"),
 "tokyo-one-extra-day-nikko-hakone-fuji-kamakura.html":("a Mt Fuji day tour","https://klook.tpx.lu/JvSsmMdx"),  # Ling 16 Dec: nightly review #4 (keyword NIKKO)
 "mt-fuji-lake-kawaguchi-one-day-from-tokyo.html":("a Mt Fuji day tour","https://klook.tpx.lu/JvSsmMdx"),
 "suica-in-hokkaido-where-it-works.html":("the Sapporo-Furano Area Pass","https://klook.tpx.lu/qqpA7lK9"),
 "hokkaido-rail-pass-which-one-pays.html":("the Sapporo-Furano Area Pass","https://klook.tpx.lu/qqpA7lK9"),
 "tokyo-ic-card-or-subway-pass.html":("the Tokyo Subway Ticket","https://klook.tpx.lu/rGXFlBSM"),
 "shin-osaka-vs-osaka-station.html":("your Shinkansen tickets","https://klook.tpx.lu/ytdg4nXP"),
 "sapporo-in-december-2026.html":("the snow park + Otaru day tour","https://klook.tpx.lu/RUKcyS8N"),
 "sapporo-where-to-stay-first-trip.html":("a room","https://expedia.com/affiliate/seFpGKP"),
 "tokyo-where-to-stay-first-trip.html":("a room","https://expedia.com/affiliate/gxL9qRg"),
 "kyoto-where-to-stay-first-trip.html":("a room","https://expedia.com/affiliate/NOe3Qyf"),
 "fukuoka-where-to-stay-first-trip.html":("a room","https://expedia.com/affiliate/D3ZV3T3"),
 "kanazawa-where-to-stay-station-korinbo-higashi-chaya.html":("a room","https://expedia.com/affiliate/D8dhdWz"),
 "hakone-base-yumoto-gora-lake-ashi.html":("a room","https://expedia.com/affiliate/sQqQTeQ"),
 "osaka-hotels-by-budget.html":("a room","https://expedia.com/affiliate/3QjdegA"),
 "nakazakicho-vs-umeda-hotel.html":("a room","https://expedia.com/affiliate/IWfUmPR"),
 "noda-osaka-base-for-umeda.html":("a room","https://expedia.com/affiliate/IWfUmPR"),
 "naha-where-to-stay-do-you-need-a-car.html":("a room","https://expedia.com/affiliate/obzguVm"),
 "shibuya-quiet-base-yoyogi.html":("a room","https://expedia.com/affiliate/46Y99Jo"),
 "tokyo-last-train-times-and-where-to-stay.html":("a room","https://expedia.com/affiliate/gxL9qRg"),
 "niseko-first-ski-trip-from-new-chitose.html":("Niseko ski gear rental (Rhythm)","https://klook.tpx.lu/SiQerLTF"),
 "sapporo-winter-things-i-wish-i-knew.html":("the Noboribetsu + Lake Toya day tour","https://klook.tpx.lu/qxxaLJV2"),
 "sapporo-where-locals-eat.html":("a Sapporo food tour","https://klook.tpx.lu/cvRC4PP9"),
 "food-near-sapporo-station.html":("a Sapporo food tour","https://klook.tpx.lu/cvRC4PP9"),
 "sapporo-everyday-eats-jingisukan-miso-ramen.html":("a Sapporo food tour","https://klook.tpx.lu/cvRC4PP9"),
 "sapporo-extra-day-otaru-jozankei-asahikawa.html":("a Jozankei day trip","https://klook.tpx.lu/CoMCi6GP"),
 "sapporo-station-to-jozankei-onsen-bus.html":("a Jozankei day trip","https://klook.tpx.lu/CoMCi6GP"),   # 19 Dec, KAPPA Reel
 "daimaru-sapporo-food-hall.html":("a Sapporo food tour","https://klook.tpx.lu/cvRC4PP9"),   # 19 Dec, DAIMARU Reel, same link as SOUPCURRY
 "namba-station-exit-for-dotonbori.html":("a Dotonbori river cruise","https://klook.tpx.lu/XQZMNB9c"),
 "new-year-in-osaka-2026-2027.html":("an Osaka food tour","https://klook.tpx.lu/WovzW3ZA"),   # 24 Dec 21:20 self-review #18, OSAKANEWYEAR
 "shinsekai-kushikatsu-where-to-eat.html":("an Osaka food tour","https://klook.tpx.lu/WovzW3ZA"),   # 23 Dec 21:20 self-review #16, SHINSEKAI
 "food-near-namba-station.html":("an Osaka food tour","https://klook.tpx.lu/WovzW3ZA"),   # 23 Dec 21:20 self-review #16, TAKOYAKI
 "osaka-live-like-a-local.html":("an Osaka food tour","https://klook.tpx.lu/WovzW3ZA"),   # 23 Dec self-review, LOCAL
 "osaka-local-markets.html":("an Osaka food tour","https://klook.tpx.lu/WovzW3ZA"),
 "osaka-dishes-visitors-never-order.html":("an Osaka food tour","https://klook.tpx.lu/WovzW3ZA"),
 "akashiyaki-vs-osaka-takoyaki.html":("an Osaka food tour","https://klook.tpx.lu/WovzW3ZA"),
 "osaka-winter-unique-things-to-book.html":("the sumo show","https://klook.tpx.lu/WC8kJzNI"),
 "osaka-castle-which-side-to-stay.html":("Osaka Castle tickets","https://klook.tpx.lu/3MGm7wI3"),
 "hirakata-park-after-lunch-pass-or-pay-per-ride.html":("Hirakata Park tickets","https://klook.tpx.lu/yzv99Uz1"),
 "kobe-beef-8000-yen-lunch-or-dinner.html":("a Kobe beef meal","https://klook.tpx.lu/LtiMJQFy"),
 "kobe-kitano-and-waterfront-in-one-day.html":("a Kobe day tour","https://klook.tpx.lu/eXIEXdnK"),
 "nada-sake-two-breweries-after-lunch.html":("a Nada sake brewery tour","https://klook.tpx.lu/UvXCZzh6"),
 "amanohashidate-day-trip-from-osaka-how-much-time.html":("an Amanohashidate day tour","https://klook.tpx.lu/xY1POObD"),
 "fushimi-inari-and-sake-district-which-order.html":("a Fushimi sake tour","https://klook.tpx.lu/jwkrV2pF"),
 "uji-noon-start-byodoin-or-matcha-first.html":("an Uji matcha experience","https://klook.tpx.lu/ePmbAedk"),
 "uji-tea-food-beyond-matcha-ice-cream.html":("an Uji matcha experience","https://klook.tpx.lu/ePmbAedk"),
 "arashiyama-overnight-for-first-light.html":("an Arashiyama tour","https://klook.tpx.lu/CR2KIfcT"),
 "nara-deer-rules-crackers-bowing.html":("a Nara day tour","https://klook.tpx.lu/iXjpRfzo"),
 "tokyo-markets-tsukiji-ameyoko-togoshi-sunamachi.html":("a Tsukiji food walk","https://klook.tpx.lu/Uc4TZHxr"),
 "tokyo-sweets-taiyaki-ningyo-yaki-anmitsu.html":("a wagashi-making class","https://klook.tpx.lu/khgEaBCb"),
 "ginza-food-halls-mitsukoshi-matsuya-ginza-six.html":("a Tokyo food tour","https://klook.tpx.lu/Gvz0p9Ds"),
 "isetan-shinjuku-food-hall-what-to-buy.html":("a Tokyo food tour","https://klook.tpx.lu/Gvz0p9Ds"),   # 28 Dec 17:41 run, ISETAN update
 "tokyo-with-kids-winter-indoor-days.html":("Sumida Aquarium tickets","https://klook.tpx.lu/qtrBvtIw"),
 "sensoji-morning-or-evening.html":("a kimono rental in Asakusa","https://klook.tpx.lu/vH2CAbV3"),
 "shibuya-station-which-exit.html":("SHIBUYA SKY tickets","https://klook.tpx.lu/PkjDLefa"),
 "kawaguchiko-cloudy-fuji-forecast.html":("a Mt Fuji day tour","https://klook.tpx.lu/JvSsmMdx"),
 "hakone-freepass-ryokan-one-night.html":("the Hakone Freepass","https://klook.tpx.lu/QWSt8hvG"),
 "tokyo-winter-unique-things-to-book.html":("the Zao snow monsters trip","https://klook.tpx.lu/Edfgp4Xw"),
 "kansai-airport-to-kyoto.html":("your HARUKA tickets","https://klook.tpx.lu/w4hQIzX0"),
 "new-chitose-airport-to-sapporo.html":("a private van from the airport","https://klook.tpx.lu/AoS4YEPb"),
 "new-chitose-airport-before-your-flight-home.html":("a private van to the airport","https://klook.tpx.lu/AoS4YEPb"),
 "sapporo-station-which-exit.html":("a private van to the airport","https://klook.tpx.lu/AoS4YEPb"),   # 19 Dec Reels run, same link as CHITOSE/FLYHOME (Klook New Chitose transfers: pick-up and drop-off)   # 17 Dec self-review, same link as CHITOSE (Klook New Chitose transfers: pick-up and drop-off)
 "usj-tickets-what-to-book.html":("USJ tickets and Express Passes","https://klook.tpx.lu/LTHKC5Ug"),
 "japan-esim-before-you-fly.html":("a Japan eSIM","https://klook.tpx.lu/LSRU3Zbv"),
 "hiroshima-day-trip-from-osaka-or-kyoto.html":("the Osaka to Hiroshima bullet train","https://klook.tpx.lu/xiJebZN8"),
 "hiroshima-miyajima-one-day.html":("the Kansai-Hiroshima pass (it covers the Miyajima ferry too)","https://klook.tpx.lu/CS8pOCzP"),
 "sapporo-snow-fun-without-skiing.html":("DOME Snow Zone tickets","https://klook.tpx.lu/bKVHxE7V"),
 "sapporo-teine-ski-snowboard-or-sled.html":("a Teine ski day","https://klook.tpx.lu/Z8XaHKfv"),
 "ice-fishing-near-sapporo-wakasagi.html":("an ice fishing half-day","https://klook.tpx.lu/dpLazXVx"),
 "osaka-winter-drives-kobe-omihachiman-nara.html":("a Rokko Snow Park ticket","https://klook.tpx.lu/GzGQ8R6Y"),
 "osaka-winter-drives-with-kids.html":("Hirakata Park e-tickets","https://klook.tpx.lu/yzv99Uz1"),
 "tokyo-winter-drives-fuji-hakone-nikko.html":("a Mt Fuji day tour","https://klook.tpx.lu/JvSsmMdx"),
 "asahiyama-zoo-in-winter-from-sapporo.html":("the Asahiyama Zoo day tour","https://klook.tpx.lu/aFC9Hrzb"),
 "furano-in-winter-from-sapporo.html":("the Blue Pond + Ningle Terrace evening tour","https://klook.tpx.lu/ytKp5f26"),
 "sapporo-winter-day-trips-to-book.html":("the Asahiyama Zoo day tour","https://klook.tpx.lu/aFC9Hrzb"),
 "tokyo-winter-day-trips-to-book.html":("the snow monkey day tour from Tokyo","https://klook.tpx.lu/6AiFUnBd"),   # 20 Dec BK01
 "yoichi-whisky-distillery-from-otaru.html":("an Otaru + Yoichi day tour","https://klook.tpx.lu/A4AZKrnF"),
 "kaiyukan-dinner-after-the-aquarium.html":("Kaiyukan tickets","https://klook.tpx.lu/wt64QsrT"),
 "himeji-castle-and-garden-back-in-osaka-by-six.html":("Himeji Castle tickets","https://klook.tpx.lu/9LvogwsA"),
 "otaru-from-sapporo-half-day-or-overnight.html":("the Otaru day tour from Sapporo","https://klook.tpx.lu/RUKcyS8N"),
 "park-hyatt-niseko-hanazono-ski-stay.html":("a room at Park Hyatt Niseko","https://klook.tpx.lu/OqufHuNR"),
 "biei-blue-pond-winter-from-sapporo.html":("the Blue Pond night tour","https://klook.tpx.lu/ytKp5f26"),
 "tokyo-to-kyoto-osaka-shinkansen.html":("your Shinkansen tickets","https://klook.tpx.lu/ytdg4nXP"),
 # 15 Dec 2026 (nightly review #3, Ling OK): Reel keywords that had no booking line. OTARUAQUARIUM + MOIWA skipped: no exact product on Klook.
 "tokyo-skytree-or-tokyo-tower.html":("Tokyo Skytree tickets","https://klook.tpx.lu/dOiYqvdV"),
 "jigokudani-snow-monkeys-from-tokyo.html":("the snow monkey day tour from Tokyo","https://klook.tpx.lu/6AiFUnBd"),
 "noboribetsu-onsen-from-sapporo-day-trip-or-night.html":("the Noboribetsu + Lake Toya day tour","https://klook.tpx.lu/qxxaLJV2"),
 "umeda-sky-building-from-osaka-station.html":("Umeda Sky Building tickets","https://klook.tpx.lu/MO1IcfRw"),
 "kansai-airport-to-osaka.html":("your HARUKA tickets","https://klook.tpx.lu/K3CSvt1a"),
 # Ling 15 Dec 19:08: every bookable guide gets a booking line, cheap tickets too (Reel keywords first)
 "shiroi-koibito-park-winter-illumination-2026.html":("the Shiroi Koibito Park ticket","https://klook.tpx.lu/UQF29uhx"),
 "mount-moiwa-ropeway-night-view.html":("the Mt. Moiwa ropeway ticket","https://klook.tpx.lu/krokaDnF"),
 "shibuya-sky-tickets-sunset.html":("Shibuya Sky tickets","https://klook.tpx.lu/LPNifjyt"),
 "namba-station-which-namba.html":("the Rapi:t airport train ticket","https://klook.tpx.lu/IPIxOBQm"),
 "osaka-castle-inside-or-just-the-park.html":("the Osaka Castle ticket","https://klook.tpx.lu/JCJshOOY"),
}

# keywords.json for the Instagram comment -> DM workflow (one unique keyword per guide)
_kw={}
import json as _json_dmh
try: _DMDISC={k:(("c/"+v["collection"]) if v.get("collection") else ("place/"+v["place"])) for k,v in _json_dmh.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"proto-discovery","tools","dm_discover_map.json"),encoding="utf-8"))["map"].items() if isinstance(v,dict) and v.get("ready") is True and v.get("reviewed") and (v.get("place") or v.get("collection"))}
except Exception: _DMDISC={}
try: _DMW=_json_dmh.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"brain","discover-worlds","dm_out.json"),encoding="utf-8"))
except Exception: _DMW={"guides":{},"keywords":{}}
try: _DMH={k:v for k,v in _json_dmh.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"brain","dm-human-lines.json"),encoding="utf-8")).items() if not k.startswith("_")}
except Exception: _DMH={}
for g in sorted(ALLG,key=lambda g:g.get("date","")):
    k=g.get("keyword")
    if not k: continue
    assert k not in _kw, f"duplicate keyword {k}"
    _kw[k]={"url":"https://japanbystation.com/"+g["slug"][:-5],"title":g["title"]}
    # TEASER (Ling 11 Dec 16:19): one short line between the guide link and the booking line, saying what's in the guide, so the DM isn't a hard sell.
    _card=(g.get("card") or "").strip()
    if _card: _kw[k]["teaser"]={"lines":[f"{_l} {_card}" for _l in ("Here's what we get into:","A little of what's inside:","What you'll find in there:")]}   # Ling 23 Dec 22:29: no more "What's in it:" label
    # Ling 23 Dec 22:29: the hint must sound like a person ("we cover 3 places, quiet streets…"). Hand-written lines win (brain/dm-human-lines.json).
    _dsc1=_DMDISC.get(k)   # Ling 23 Dec 22:33/22:39: DMs send the Discover place page when Phase 1 says it is ready (proto-discovery/tools/dm_discover_map.json)
    if _dsc1: _kw[k]["disc"]="https://japanbystation.com/discover/#/"+_dsc1
    _dsc2=_DMW["keywords"][k] if k in _DMW["keywords"] else _DMW["guides"].get(g["slug"][:-5])   # Ling 26 Dec 11:42: every DM (old Reels too) opens that place's pop-up or its page in the city worlds (brain/discover-worlds/dm_links.json, make.py)
    if _dsc2: _kw[k]["disc"]="https://japanbystation.com/discover/"+_dsc2
    _dmh1=_DMH.get(k)
    if _dmh1:
        _kw[k]["teaser"]={"lines":[_dmh1[0]]}
        _kw[k]["dml"]={"short":_dmh1[1]} if _dmh1[1] else {}
    if g["slug"] in DMBOOK:
        _lines=DMBOOK_CUSTOM.get(g["slug"]) or [t.replace("{x}",DMBOOK[g["slug"]][0]) for t in DMBOOK_LINES]
        _kw[k]["book"]={"text":_lines[0],"lines":_lines,"url":DMBOOK[g["slug"]][1]}
        if GYG_ON and g["slug"] in DMBOOK_GYG:   # Ling 15 Dec 19:34: A/B test, half the DMs get the GetYourGuide line instead of Klook
            _gl,_gp=DMBOOK_GYG[g["slug"]]
            _kw[k]["book"]["alt"]={"partner":"gyg","lines":_gl,"url":_GYG(_gp,"igdm-"+g["slug"][:-5][:40])}
    if g["slug"] in DMBOOK_OPTS:   # Ling 16 Dec 08:47: day-trip guides offer a few options (n8n renders book.opts)
        _i,_o=DMBOOK_OPTS[g["slug"]]
        _kw[k]["book"]={"text":_i,"lines":[_i],"url":_o[0][1],"opts":[list(x) for x in _o]}
    for _al in (g.get("keyword_aliases") or []):   # Ling 25 Nov: area words like SHIBUYA can also trigger the guide
        assert _al not in _kw, f"duplicate keyword alias {_al}"
        _kw[_al]=_kw[k]
# City hubs (26 Nov, route-card carousels: "Comment TOKYO for our free guides to all 4 walks" -> the city's hub page with
# every guide). Only where the city word isn't already a guide keyword (OSAKA/KYOTO stay on their guides).
HUBSTART={"tokyo":"tokyo-where-to-stay-first-trip","hokkaido":"sapporo-winter-things-i-wish-i-knew","fukuoka":"fukuoka-where-to-stay-first-trip","okinawa":"naha-where-to-stay-do-you-need-a-car","nara":"nara-day-trip-or-one-night","nagoya":"nagoya-worth-a-night-meieki-or-sakae","hiroshima":"hiroshima-first-trip-how-many-days-where-to-stay-how-to-get-there"}
for _hub in ("tokyo","osaka","kyoto","hokkaido","fukuoka","nara","okinawa","hiroshima","nagoya"):
    _K=_hub.upper()
    if _K not in _kw and os.path.exists(f"{OUT}/{_hub}.html"):
        # Ling 16 Dec 16:16: a city directory leaves people not knowing where to start -> send ONE starter guide
        # (with its teaser + booking line); the hub page only if no starter guide exists.
        _st=[v for v in _kw.values() if v.get("url")=="https://japanbystation.com/"+HUBSTART.get(_hub,"-")]
        _kw[_K]=_st[0] if _st else {"url":"https://japanbystation.com/"+_hub,"title":f"All our {_hub.capitalize()} guides"}
# Ling 12 Dec 10:28: the free Hokkaido planner is the current lead. Comment DM on a planner Reel -> the planner link,
# a line about the website, and a soft ask for feedback (no booking line).
# Ling 12 Dec 10:28: Comment DM on a planner Reel -> the planner link + a soft ask for feedback (no booking line).
# Ling 15 Dec 22:52: anyone who asks for the planner still gets the FREE planner (never swap it for the paid pack).
_kw["PLANNER"]={"url":"https://japanbystation.com/plan/hokkaido-winter/","title":"Free Hokkaido Winter Trip Planner",
 "teaser":{"lines":[
  "It's free: a few quick choices and you get your own day-by-day plan. All our Hokkaido guides are on japanbystation.com/hokkaido too. If anything could be better, or if it helped, just reply here and tell us, we read every message.",
  "Takes about a minute, and every stop links to our checked guide on japanbystation.com. We'd love to hear what you think: if something's missing or it helped your trip, reply here anytime.",
  "Pick your days, pace and food, and it builds your plan. More Hokkaido guides at japanbystation.com/hokkaido. Tell us how it went: any idea to make it better, or if it helped, just reply here."]}}
for _a in ("HOKKAIDOPLAN","PLAN","TRIPPLAN"): _kw.setdefault(_a,_kw["PLANNER"])
# Ling 20 Dec 13:02: shopping Reels ("Comment DM") send the shopping guide page; it offers the free 50-item PDF (no booking line).
_kw["SHOPPING"]={"url":"https://japanbystation.com/shopping-guide/branded-luxury/","title":"Japan Shopping Guide",
 "teaser":{"lines":[
  "What's in it: designer and luxury pieces worth buying in Tokyo and Osaka, the ones that aren't, and how tax-free works. Grab the free list of 50 there, no email needed.",
  "Quick look at what's inside: what's worth buying in Japan by category, the tax-free steps, and a free list of 50 to start with, no email needed.",
  "What's in it: the pieces that cost less in Japan, the brands that don't, and a free list of 50 you can download straight away, no email needed."]}}
# Ling 21 Dec 08:10: auto DMs must not compare with US prices ("自动 DM 这一些不要"); website wording changes later.
# Ling 26 Dec 23:20: three Tokyo hotels page (brain/hotels/three-hotels.md). Hotel Reels use this keyword.
_hl3=["If none of the three is free on your dates, you can compare other Tokyo hotels in one search, with the map open. It's on Expedia here if it helps:"]
# Ling 30 Dec 19:19: Hokkaido ski series. Every Reel of the series (keyword HOKKAIDOSKI) opens the 5-resort page + one Klook line.
_kw["HOKKAIDOSKI"]={"url":"https://japanbystation.com/discover/hokkaido/ski/","disc":"https://japanbystation.com/discover/hokkaido/ski/","title":"Skiing in Hokkaido: which resort fits you","region":"hokkaido",
 "teaser":{"lines":["We compare 5 resorts: who each one suits, how to get there from Sapporo or the airport, and what a day costs.","There are 5 resorts in there, each with who it suits, the lift price and how to get there."]},
 "dm":{"short":"Hokkaido ski resorts","pick":"for a first day on snow, Sapporo Teine is the closest to the city.","label":"Full guide"},
 "book":{"text":"Easiest way to try it from Sapporo: a day trip to Sapporo Kokusai with the return transfer and ski gear rental, and you can add a beginner lesson. It's on Klook here if it helps:","lines":["Easiest way to try it from Sapporo: a day trip to Sapporo Kokusai with the return transfer and ski gear rental, and you can add a beginner lesson. It's on Klook here if it helps:"],"url":"https://japanbystation.com/go/klook/kokusai-ski-day"}}
for _a in ("SKIHOKKAIDO","SKIRESORT","POWDER","HOKKAIDOSNOWBOARD"): _kw.setdefault(_a,_kw["HOKKAIDOSKI"])
# Ling 30 Dec 19:31: Tokyo ski series (keyword TOKYOSKI) opens the 5-place page + one Klook line. Times are "from Tokyo" (the city), never "from Tokyo Station".
_kw["TOKYOSKI"]={"url":"https://japanbystation.com/discover/tokyo/ski/","disc":"https://japanbystation.com/discover/tokyo/ski/","title":"Skiing near Tokyo: which snow day fits you","region":"tokyo",
 "teaser":{"lines":["We compare 5 ski and snow days from Tokyo: how long each takes, who it suits and what it costs.","There are 5 places in there, each with how long it takes from Tokyo, who it suits and the price."]},
 "dm":{"short":"ski days from Tokyo","pick":"for the least effort, GALA Yuzawa: the bullet train stops inside the ski centre.","label":"Full guide"},
 "book":{"text":"The GALA Yuzawa lift ticket, with gear rental options, is on Klook here if it helps:","lines":["The GALA Yuzawa lift ticket, with gear rental options, is on Klook here if it helps:"],"url":"https://japanbystation.com/go/klook/gala-yuzawa"}}
for _a in ("SKITOKYO","TOKYOSNOW","SNOWTOKYO","TOKYOSNOWBOARD"): _kw.setdefault(_a,_kw["TOKYOSKI"])
# Ling 30 Dec 19:31: Osaka = one Reel + a small page (snow day, not a ski series).
_kw["OSAKASNOW"]={"url":"https://japanbystation.com/discover/osaka/snow/","disc":"https://japanbystation.com/discover/osaka/snow/","title":"Snow near Osaka and Kyoto: where to go for a day","region":"osaka",
 "teaser":{"lines":["We cover 2 places you can reach in a day from Osaka or Kyoto: how long each takes, who it suits and what it costs.","There are 2 places in there, each with how long it takes, who it suits and the price."]},
 "dm":{"short":"snow days from Osaka and Kyoto","pick":"with small children, Rokkosan Snow Park is the closest: about an hour from Osaka.","label":"Full guide"},
 "book":{"text":"Rokkosan Snow Park admission is on Klook here if it helps:","lines":["Rokkosan Snow Park admission is on Klook here if it helps:"],"url":"https://japanbystation.com/go/klook/rokko-snow"}}
for _a in ("SNOWOSAKA","OSAKASKI","SKIOSAKA","KYOTOSNOW"): _kw.setdefault(_a,_kw["OSAKASNOW"])
# Ling 30 Dec 23:33: "human" Reel 3 (what you remember is the part you didn't plan) -> places to just walk. Two guide links, no booking line.
_kw["WANDER"]={"url":"https://japanbystation.com/discover/tokyo/half-day-trips/","disc":"https://japanbystation.com/discover/tokyo/half-day-trips/","title":"Half a day free in Tokyo? Go here","region":"tokyo",
 "teaser":{"lines":["It's two places near Tokyo where half a day with no list works well: Kamakura and Kawagoe.","We cover Kamakura and Kawagoe, two places near Tokyo you can do in half a day with no list."]},
 "dm":{"short":"places near Tokyo where you can just walk","pick":"with half a day, Kawagoe's old streets are the easiest to wander.","label":"Full guide"},
 "book":{"text":"And for Kyoto, the quiet side of Arashiyama is here:","lines":["And for Kyoto, the quiet side of Arashiyama is here:"],"url":"https://japanbystation.com/discover/kyoto/arashiyama/"}}
for _a in ("JUSTWALK","NOPLAN","NOLIST"): _kw.setdefault(_a,_kw["WANDER"])
_kw["TOKYOHOTEL"]={"url":"https://japanbystation.com/discover/tokyo/where-to-stay/","disc":"https://japanbystation.com/discover/tokyo/where-to-stay/","title":"Three Tokyo hotels where your suitcases fit","region":"tokyo",
 "teaser":{"lines":["We picked three: one for big suitcases, one for a family of four, and one on a quiet local street.","There's a short list of what to check before you book, then three hotels, each for a different kind of trip."]},
 "book":{"text":_hl3[0],"lines":_hl3,"url":"https://japanbystation.com/go/expedia/tokyo-where-to-stay-first-trip","partner":"hotel"}}
# Ling 27 Dec 08:55: the same three-hotel pages for Osaka and Kyoto
for _hk,_hc,_hg,_ht in (("OSAKAHOTEL","osaka","osaka-hotels-by-budget",["We picked three: one right above the airport train, one for a family of four, and one for good dinners without the Dotonbori crowd.","First how to tell which Namba your hotel means, then three hotels, each for a different kind of trip."]),
                        ("KYOTOHOTEL","kyoto","kyoto-where-to-stay-first-trip",["We picked three you can reach without a bus: one inside the station, one for a family of four, and one with tatami and a wooden bath.","There's a short list of what to check before you book, then three hotels, each for a different kind of trip."]),
                        # Ling 27 Dec 09:14: Hokkaido, Fukuoka, Okinawa + the main page (/discover/where-to-stay/)
                        ("SAPPOROHOTEL","hokkaido","sapporo-where-to-stay-first-trip",["We picked three: one you reach from the train without going outside, one for a family of four, and one with a big hot bath on the top floor.","First what to check when there's snow on the street, then three hotels, each for a different kind of trip."]),
                        ("FUKUOKAHOTEL","fukuoka","fukuoka-where-to-stay-first-trip",["We picked three: one next to the station for day trips, one with four big beds for a family, and one two minutes from the food stalls.","First which side of the city fits your days, then three hotels, each for a different kind of trip."]),
                        ("OKINAWAHOTEL","okinawa","naha-where-to-stay-do-you-need-a-car",["We picked three that work without a car: one in the middle of Naha, one like a flat by the sea for four, and one with a beach and dinner on foot.","First how to check if the airport bus stops at your hotel, then three hotels, each for a different kind of trip."])):
    _hn2={"hokkaido":"Sapporo"}.get(_hc,_hc.capitalize()); _hl4=[f"If none of the three is free on your dates, you can compare other {_hn2} hotels in one search, with the map open. It's on Expedia here if it helps:"]
    _hu=f"https://japanbystation.com/discover/{_hc}/where-to-stay/"
    _kw[_hk]={"url":_hu,"disc":_hu,"title":f"Three {_hn2} hotels for three kinds of trip","region":_hc,"teaser":{"lines":_ht},"book":{"text":_hl4[0],"lines":_hl4,"url":"https://japanbystation.com/go/expedia/"+_hg,"partner":"hotel"}}
_kw["HOKKAIDOHOTEL"]=_kw["SAPPOROHOTEL"]
_kw["JAPANHOTEL"]={"url":"https://japanbystation.com/discover/where-to-stay/","disc":"https://japanbystation.com/discover/where-to-stay/","title":"Where to stay in Japan","teaser":{"lines":["Pick your city there. For each one we wrote down what to check before you book, and three hotels for three kinds of trip.","Six cities in it, with three hotels each, and the one thing people only notice when they arrive with suitcases."]},
 "book":{"text":"Going somewhere that's not on the list? You can search the rest of Japan on Expedia here if it helps:","lines":["Going somewhere that's not on the list? You can search the rest of Japan on Expedia here if it helps:"],"url":"https://japanbystation.com/go/expedia/hotels-anywhere","partner":"hotel"}}
for _a in ("SHOP","CHEAPER","LUXURY","SHOPPINGGUIDE","THINGSCHEAPER"): _kw.setdefault(_a,_kw["SHOPPING"])
# Ling 21 Dec 23:28: kinetic "we did the homework" shopping-guide Reels for everyone incl. Asia: DM goes to the hub (US + Asia Edition, both free lists, no email)
_kw["SHOPALL"]={"url":"https://japanbystation.com/shopping-guide/","title":"Japan Shopping Guides",
 "teaser":{"lines":[
  "Pick your edition there (US prices or the Asia Edition with Singapore prices). The free list of 50 downloads straight away, no email needed.",
  "Two editions there: Japan vs US prices, and the Asia Edition vs Singapore prices. Each has a free list of 50, no email needed."]}}
# Ling 17 Dec 08:57: DM opens with one useful tip, then a direct link ("Here's the Otaru guide you asked for. My pick: …\nFull route from Sapporo: <link>")
_picks=_json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"dm_picks.json")))
for _k,(_sh,_pk,_lb2) in _picks.items():
    if _k in _kw: _kw[_k]=dict(_kw[_k],dm={"short":_sh,"pick":_pk,"label":_lb2})   # copy: several keywords can share one guide dict
_dmurl={v["url"]:v["dm"] for v in _kw.values() if isinstance(v,dict) and v.get("dm")}
for _k,_v in list(_kw.items()):
    if isinstance(_v,dict) and not _v.get("dm") and _v.get("url") in _dmurl: _kw[_k]=dict(_v,dm=_dmurl[_v["url"]])
# Ling 18 Dec 00:02: Discover test in DMs. Each guide keyword carries its Discover region (only Hokkaido/Osaka/Tokyo exist).
_REGC={"Hokkaido":"hokkaido","Osaka":"osaka","Tokyo":"tokyo","Kyoto":"kyoto","Fukuoka":"fukuoka","Okinawa":"okinawa","Nagoya":"nagoya"}
_cityof={"https://japanbystation.com/"+g["slug"][:-5]:g.get("city","") for g in ALLG}
for _k,_v in list(_kw.items()):
    if isinstance(_v,dict) and _REGC.get(_cityof.get(_v.get("url"),"")): _kw[_k]=dict(_v,region=_REGC[_cityof[_v["url"]]])
for _k,_r in (("TOKYO","tokyo"),("HOKKAIDO","hokkaido"),("OSAKA","osaka")):
    if _k in _kw: _kw[_k]=dict(_kw[_k],region=_r,hub=1)
# Ling 18 Dec 11:11: DM booking links go out as our own japanbystation.com/go/... links (trustworthy, one tap straight in).
import importlib.util as _ilu2
_gs2=_ilu2.spec_from_file_location("gen_redirects2",os.path.join(os.path.dirname(os.path.abspath(__file__)),"affiliate","gen_redirects.py")); _gm2=_ilu2.module_from_spec(_gs2); _gs2.loader.exec_module(_gm2)
_bk={}
for _v in _kw.values():
    if not isinstance(_v,dict) or not _v.get("book"): continue
    _b=_v["book"]; _gslug=_v["url"].rsplit("/",1)[-1]
    for _u in [_b.get("url"),(_b.get("alt") or {}).get("url")]+[o[1] for o in _b.get("opts",[])]:
        if _u: _bk[_u]=min(_bk.get(_u,_gslug),_gslug)
_gomap=_gm2.golinks(_bk,today)
# Ling 19 Dec 20:16 (DM showed "Asahiyama Zoo" with a /go/klook/otaru-snow-light-path-2027 link): DM links are named after
# the guide the DM is about (golink_for alias), so the link never shows another page's name.
def _gosub(_b,_gslug):
    _b=dict(_b)
    def _gl(u):
        if not u: return u
        return _gm2.golink_for(u,_gslug,today) or _gomap.get(u,u)
    if _b.get("url"): _b["url"]=_gl(_b["url"])
    if _b.get("alt"): _b["alt"]=dict(_b["alt"],url=_gl(_b["alt"].get("url")))
    if _b.get("opts"): _b["opts"]=[[o[0],_gl(o[1])]+list(o[2:]) for o in _b["opts"]]
    return _b
for _k,_v in list(_kw.items()):
    if isinstance(_v,dict) and _v.get("book"): _kw[_k]=dict(_v,book=_gosub(_v["book"],_v["url"].rsplit("/",1)[-1]))
for _k9,_u9 in _DMW["keywords"].items():   # aliases copy their guide's keyword: the exact keyword wins; empty = keeps the guide
    if _k9 in _kw:
        _kw[_k9]=dict(_kw[_k9]); _kw[_k9].pop("disc",None)
        if _u9: _kw[_k9]["disc"]="https://japanbystation.com/discover/"+_u9
# HOTEL LINE (Ling 26 Dec 22:01): a DM with nothing to book gets ONE booking line too: the place's own ticket/tour if Discover has one, else hotels in that town (Expedia). Only in keywords.json (n8n), so Facebook posts are unchanged.
_HOTL=["Still need a place to stay in {c}? You can compare rooms for your dates in one search, with the map to check the walk to the station. It's on Expedia here if it helps:",
       "If you haven't booked your hotel in {c} yet: one search shows the rooms for your dates, and you can sort them by price or area. It's on Expedia here if it helps:"]
_HOTU={"osaka":("Osaka","osaka-hotels-by-budget"),"kyoto":("Kyoto","kyoto-where-to-stay-first-trip"),"tokyo":("Tokyo","tokyo-where-to-stay-first-trip"),"hokkaido":("Sapporo","sapporo-where-to-stay-first-trip"),"fukuoka":("Fukuoka","fukuoka-where-to-stay-first-trip"),"okinawa":("Naha","naha-where-to-stay-do-you-need-a-car"),"kanazawa":("Kanazawa","kanazawa-where-to-stay-station-korinbo"),"hakone":("Hakone","hakone-base-yumoto-gora-lake-ashi")}
def _hotc(_s,_r):   # which town's hotels; None = no fitting link, the DM keeps the Discover line
    if re.search(r"^(plan|shopping-guide)|hiroshima|miyajima|itsukushima|onomichi|okunoshima|nagoya|toyota|ghibli-park|takayama|nabana|scmaglev|hakodate|matsumae|tomamu|luxury-hotels|kawaguchi|kusatsu|atami|gala-yuzawa|disney-hotel|japan-luggage|japan-what-to-book|christmas-in-japan|japanese-christmas|quiet-spots",_s): return None
    if "hakone" in _s or _s.startswith("gora-"): return "hakone"
    if re.search("kanazawa|kenrokuen|higashi-chaya",_s): return "kanazawa"
    if re.search("lake-biwa|omihachiman",_s): return "kyoto"
    if re.search("nara|kobe|arima|akashi|asuka|takarazuka|wakayama|koyasan|yoshino|rokko",_s): return "osaka"
    return _r if _r in _HOTU else None
_dj=_json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"site","discover","data.json"))); _djp={p["id"]:p for p in _dj["places"]}
_NOOWN={"tokyo-ic-card-or-subway-pass","pb-kawaguchi-bike","pb-nagasaki-day-trip","pb-beppu-hells","pb-kusatsu-onsen"}   # not about the place itself, or our own text says it is dearer
_kwout={}; _hn=[0,0]
for _k,_v in _kw.items():
    _kwout[_k]=_v
    if not isinstance(_v,dict) or _v.get("book") or not _v.get("url"): continue
    _d=_v.get("disc") or ""; _i=_d.split("see=")[1] if "?see=" in _d else _d.rstrip("/").split("/")[-1]
    _b=_djp.get(_i,{}).get("bk"); _B=_dj["books"].get(_b) if _b and _b not in _NOOWN else None
    if _B and _B.get("opts") and "/go/klook/" in _B["opts"][0][1]:
        _x=_B["t"].rstrip()+(" Here it is if it helps:" if "on Klook" in _B["t"] else " It's on Klook here if it helps:")
        _kwout[_k]=dict(_v,book={"text":_x,"lines":[_x],"url":_B["opts"][0][1]}); _hn[0]+=1; continue
    _c=_hotc(_v["url"].split(".com/")[-1],_v.get("region"))
    if _c: _l=[x.replace("{c}",_HOTU[_c][0]) for x in _HOTL]; _kwout[_k]=dict(_v,book={"text":_l[0],"lines":_l,"url":"https://japanbystation.com/go/expedia/"+_HOTU[_c][1],"partner":"hotel"}); _hn[1]+=1
print("DM booking lines added: own ticket",_hn[0],"hotel",_hn[1],"| still none",sum(1 for v in _kwout.values() if isinstance(v,dict) and not v.get("book")))
# HOKKAIDO DAY-TOUR TEST (Ling OK 28 Dec 08:48, compare 1 Jan, then 8 Jan): the booking line of these guides goes to OUR compare page, not straight to Klook
# (Dec: 37 website clicks -> 2 bookings, ~145 clicks with a SubID -> 0). Greeting, hint and the "when are you going?" closer stay: he wants the engagement kept.
# Undo: delete this block. n8n still counts these lines under S.ab.klook.
_HT={"asahiyama-zoo-in-winter-from-sapporo":"penguins","biei-blue-pond-winter-from-sapporo":"penguins","furano-in-winter-from-sapporo":"penguins",
 "otaru-from-sapporo-half-day-or-overnight":"otaru","sapporo-in-december-2026":"otaru","otaru-aquarium-in-winter-with-kids":"otaru",
 "noboribetsu-onsen-from-sapporo-day-trip-or-night":"noboribetsu","sapporo-winter-things-i-wish-i-knew":"","sapporo-extra-day-otaru-jozankei-asahikawa":"",
 "sapporo-snow-festival-2027":"","hokkaido-without-a-car-in-winter":"","hokkaido-rental-car-in-winter":"","otaru-snow-light-path-2027":""}
_HL={"penguins":["Thinking of doing it as a day tour? We compared the 3 we'd book from Sapporo, the penguins and Blue Pond one is first, with what you see and the price:"],
 "otaru":["Want Otaru and some snow play in one day? We compared the 3 day tours we'd book from Sapporo, this one is in there with what you see and the price:"],
 "noboribetsu":["Rather not plan the trains and buses in the snow? We compared the 3 day tours we'd book from Sapporo, Hell Valley and Lake Toya is one of them:"],
 "":["Got a free day around Sapporo? We compared the 3 day tours we'd book, with what you see, how long and the price, so you can pick the one that fits:"]}
_htn=0
HOKKAIDO_PAGE_TEST=False   # Ling 29 Dec 14:10: a DM Klook link brought a booking -> booking lines go straight to Klook again
for _k,_v in (list(_kwout.items()) if HOKKAIDO_PAGE_TEST else []):
    _sl=(_v.get("url") or "").rsplit("/",1)[-1] if isinstance(_v,dict) else ""
    if _sl in _HT and _v.get("book"):
        _a=_HT[_sl]; _v=dict(_v); _v["book"]={"text":_HL[_a][0],"lines":_HL[_a],"url":"https://japanbystation.com/sapporo-winter-day-trips-to-book"+("#"+_a if _a else ""),"partner":"page"}
        _kwout[_k]=_v; _htn+=1
print("hokkaido day-tour test keywords:",_htn)
open(f"{OUT}/keywords.json","w").write(_json.dumps(_kwout,ensure_ascii=False,indent=1))
print("keywords:",len(_kw))

# designed Facebook images (fbimg.py) are published at /fbimg/<id>.jpg
import shutil as _sh
if os.path.isdir(os.path.join(SRC,"fbimg")): _sh.copytree(os.path.join(SRC,"fbimg"), os.path.join(OUT,"fbimg"), dirs_exist_ok=True)
if os.path.isdir(os.path.join(SRC,"pinimg")): _sh.copytree(os.path.join(SRC,"pinimg"), os.path.join(OUT,"pinimg"), dirs_exist_ok=True)
if os.path.isdir(os.path.join(SRC,"icons")):
    _sh.copytree(os.path.join(SRC,"icons"), os.path.join(OUT,"icons"), dirs_exist_ok=True); _sh.copy(os.path.join(SRC,"icons","favicon.ico"), os.path.join(OUT,"favicon.ico"))
if os.path.isdir(os.path.join(SRC,"exitcards")): _sh.copytree(os.path.join(SRC,"exitcards"), os.path.join(OUT,"exitcards"), dirs_exist_ok=True)  # Ling 25 Nov: saveable "Which exit?" cheat sheets
if os.path.isdir(os.path.join(SRC,"fonts")): _sh.copytree(os.path.join(SRC,"fonts"), os.path.join(OUT,"fonts"), dirs_exist_ok=True)
if os.path.isdir(os.path.join(SRC,"img")): _sh.copytree(os.path.join(SRC,"img"), os.path.join(OUT,"img"), dirs_exist_ok=True)  # 13 Dec SEO: whole site/img (heroes like /img/teine-ski.jpg were 404 when only cities/ was copied)
# Ling 12 Dec: standalone snowy sales page for the paid Trip Pack (site/shop/<slug>/index.html + images)
if os.path.isdir(os.path.join(SRC,"shop")): _sh.copytree(os.path.join(SRC,"shop"), os.path.join(OUT,"shop"), dirs_exist_ok=True)
if os.path.isdir(os.path.join(SRC,"shopping-guide")): _sh.copytree(os.path.join(SRC,"shopping-guide"), os.path.join(OUT,"shopping-guide"), dirs_exist_ok=True)  # Ling 20 Dec: "Things Cheaper in Japan" shopping guide landing page
if os.path.isdir(os.path.join(SRC,"plan")): _sh.copytree(os.path.join(SRC,"plan"), os.path.join(OUT,"plan"), dirs_exist_ok=True)  # Ling 12 Dec: interactive trip planner page
if os.path.isdir(os.path.join(SRC,"discover")): _sh.copytree(os.path.join(SRC,"discover"), os.path.join(OUT,"discover"), dirs_exist_ok=True)  # Ling 17 Dec 07:29: Hokkaido discovery Beta at /discover/ (source: proto-discovery, make_beta.py)
_dix=os.path.join(OUT,"discover","index.html")  # Ling 21 Dec 22:40: Discover goes to Google now (was noindex)
if os.path.exists(_dix): _dxt=open(_dix).read(); open(_dix,"w").write(_dxt.replace('<meta name="robots" content="noindex, follow">','<meta name="robots" content="index, follow">'))
# Ling 17 Dec 09:51: coming from Discover to a guide must be easy to go back from. Guides opened from Discover (?from=discover, or
# later pages in the same tab) show a small "Back to Discover" pill that returns to the exact Discover view the reader left.
_BACK=('<style>.dback{position:fixed;left:14px;bottom:18px;z-index:60;display:none;align-items:center;gap:6px;background:#1d1b18;color:#fff!important;'
 'text-decoration:none!important;font:700 14px/1 Inter,system-ui,sans-serif;padding:11px 15px;border-radius:999px;box-shadow:0 4px 14px rgba(0,0,0,.22)}</style>'
 '<a class="dback" id="dback" href="/discover/">← Back to Discover</a><script>(function(){try{var q=/[?&]from=discover/.test(location.search);'
 'if(q)sessionStorage.setItem("jbs_in_disc","1");if(!sessionStorage.getItem("jbs_in_disc"))return;var b=document.getElementById("dback");'
 'var u=sessionStorage.getItem("jbs_disc_back");if(u&&u.indexOf("/discover/")>-1)b.href=u;b.style.display="inline-flex";'
 'b.onclick=function(){try{gtag("event","discover_back",{from:location.pathname})}catch(e){}};'
 'if(q&&history.replaceState)history.replaceState(null,"",location.pathname+location.hash)}catch(e){}})();</script>')
_BN=[0]
for _f in os.listdir(OUT):
    if not _f.endswith(".html") or _f in ("links.html","404.html"): continue
    _pth=os.path.join(OUT,_f); _t=open(_pth,encoding="utf-8").read()
    if 'id="dback"' in _t or "</body>" not in _t: continue
    open(_pth,"w",encoding="utf-8").write(_t.replace("</body>",_BACK+"</body>",1)); _BN[0]+=1
print("back-to-discover pill on pages:",_BN[0])
# Entry points into the Beta from every Hokkaido guide: one chip in the top "More for…" row and one line in "Keep planning Hokkaido". No pop-ups.
_DISC_N=[0]
for _f in os.listdir(OUT):
    if not _f.endswith(".html"): continue
    _pth=os.path.join(OUT,_f); _t=open(_pth,encoding="utf-8").read()
    continue  # 17 Dec launch: replaced by discover_preview.run (Discover Japan integration)
    if '<span class="kicker">Hokkaido' not in _t or "/discover/" in _t: continue
    _sl=_f[:-5]; _o=_t
    _chip=f'<a href="/discover/" class="disc-chip" onclick="try{{gtag(\'event\',\'discover_entry\',{{from:\'{_sl}\',pos:\'top\'}})}}catch(e){{}}">✨ Discover Hokkaido</a>'
    _t=re.sub(r'(<p class="kr-lab">[^<]*</p><div class="kr-chips">)', lambda m: m.group(1)+_chip, _t, count=1)
    _line=f'<p class="disc-line">New: <a href="/discover/" onclick="try{{gtag(\'event\',\'discover_entry\',{{from:\'{_sl}\',pos:\'bottom\'}})}}catch(e){{}}">Discover Hokkaido</a>: search places and food, save them and plan your days.</p>'
    _t=re.sub(r'(<section class="more" aria-labelledby="h-more"><h2 id="h-more">[^<]*</h2>)', lambda m: m.group(1)+_line, _t, count=1)
    if _t!=_o:
        _t=_t.replace("</head>","<style>.disc-chip{background:#FFF4EA!important;border-color:#F3C9A5!important}.disc-line{margin:0 0 10px}</style></head>",1)
        open(_pth,"w",encoding="utf-8").write(_t); _DISC_N[0]+=1
print("discover beta entry links on Hokkaido guides:",_DISC_N[0])
# Ling 25 Dec 16:34: people land on the long guides (e.g. Kuromon); a guide that has its own ready Discover page shows a big "quick version" card right under its first paragraph.
_QV_N=[0]
import html as _html_qv
_esc_qv=lambda s:_html_qv.escape(s or 'This place')
try: _qvm={v["guide"]:(v["place"],v.get("place_name") or "") for v in _json_dmh.load(open(os.path.join(HERE,"proto-discovery","tools","dm_discover_map.json"),encoding="utf-8"))["map"].values() if isinstance(v,dict) and v.get("ready") is True and v.get("reviewed") and v.get("place") and v.get("guide")}
except Exception as _e: _qvm={}; print("quick-version cards skipped:",_e)
_QVCSS='<style>.qv{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:14px auto 18px;padding:15px 18px;border-radius:16px;background:#C8102E;color:#fff!important;text-decoration:none!important;box-shadow:0 6px 18px rgba(200,16,46,.22)}.qv b{display:block;font-size:17px;line-height:1.3;color:#fff}.qv small{display:block;font-size:13.5px;opacity:.92;margin-top:2px;color:#fff}.qv i{font-style:normal;font-size:22px;color:#fff}</style>'
for _g,(_pl,_pn) in _qvm.items():
    _pth=os.path.join(OUT,_g if _g.endswith(".html") else _g+".html")
    if not os.path.exists(_pth): continue
    _t=open(_pth,encoding="utf-8").read()
    if 'class="qv"' in _t: continue
    _q=f'<div class="wrap"><a class="qv" href="/discover/#/place/{_pl}" data-dg="guide_to_discover" data-b="quick"><span><b>Short on time? See the quick version</b><small>{_esc_qv(_pn)}: key points, photos and places nearby</small></span><i>→</i></a></div>'
    _ki=_t.find('<p class="kr-lab">',_t.find('In short<')) if 'In short<' in _t else -1   # right under the "In short" box (the lede sits two screens down on a phone)
    _n=_t[:_ki]+_q.replace('<div class="wrap">','<div>',1)+_t[_ki:] if _ki>0 else re.sub(r'(<p class="lede wrap">.*?</p>)',lambda m:m.group(1)+_q,_t,count=1,flags=re.S)
    if _n!=_t: open(_pth,"w",encoding="utf-8").write(_n.replace("</head>",_QVCSS+"</head>",1)); _QV_N[0]+=1
print("quick-version Discover cards on guides:",_QV_N[0])
# Hokkaido hub page: one calm card under the jump links
_hp=os.path.join(OUT,"hokkaido.html")
if os.path.exists(_hp):
    _t=open(_hp,encoding="utf-8").read()
    if "/discover/" not in _t:
        _t=_t.replace('<a href="#tips">Small questions</a></nav>','<a href="#tips">Small questions</a></nav><a class="disc-hub" href="/discover/" onclick="try{gtag(\'event\',\'discover_entry\',{from:\'hokkaido-hub\',pos:\'top\'})}catch(e){}"><b>✨ New: Discover Japan</b><span>Things to do across Hokkaido, save them and open the guides</span></a>',1)
        _t=_t.replace("</head>","<style>.disc-hub{display:block;margin:14px 0 0;padding:12px 16px;border-radius:14px;background:#fff;color:#1d1d1b!important;text-decoration:none!important;border:1.5px solid #e2d6c6;max-width:560px}.disc-hub b{display:block;font-size:16px}.disc-hub span{display:block;font-size:13.5px;color:#6b6257;margin-top:2px}</style></head>",1)
        open(_hp,"w",encoding="utf-8").write(_t)
# 17 Dec 19:52 Ling approved launch: Discover Japan (Beta) integration now runs on every build.
import discover_preview; discover_preview.run(OUT)
# fb-queue.json for the Facebook text-post workflow (site/fbposts/*.json, posted in "order")

# Pinterest website claim (p:domain_verify) on every page's <head>
_PIN='<meta name="p:domain_verify" content="eb3483b0c99319fb04a7c61ccba32038"/>'
for _r,_d,_fs in os.walk(OUT):
    for _f in _fs:
        if _f.endswith(".html"):
            _pth=os.path.join(_r,_f); _t=open(_pth,encoding="utf-8").read()
            if "p:domain_verify" not in _t and "<head>" in _t:
                open(_pth,"w",encoding="utf-8").write(_t.replace("<head>","<head>\n"+_PIN,1))

# Ling 24 Nov: early Pins linked to /guides/<slug>.html, but pages live at /<slug>.html, so those links fell back to the
# home page. Cloudflare Pages redirect keeps every old link landing on the right guide.
open(os.path.join(OUT, "_redirects"), "w").write("/discover/links-try/* /links 301\n/discover/v3/* /discover/:splat 301\n/discover/v2/* /discover/ 301\n/shopping-guide/things-cheaper-in-japan/ /shopping-guide/branded-luxury/ 301\n/shopping-guide/v2/* /shopping-guide/:splat 301\n/shopping-guide/sunglasses-wallets-travel-gear/ /shopping-guide/travel-gear-accessories/ 301\n/shopping-guide/sunglasses-wallets-travel-gear /shopping-guide/travel-gear-accessories/ 301\n/shopping-guide/luxury-brand/ /shopping-guide/branded-luxury/ 301\n/branded-luxury /shopping-guide/branded-luxury/ 301\n/branded-luxury/ /shopping-guide/branded-luxury/ 301\n/discover/sapporo /discover/#/dest/sapporo 302\n/discover/otaru /discover/#/dest/otaru 302\n/discover/hakodate /discover/#/dest/hakodate 302\n/guides/:slug /:slug 301\n/guides/:slug.html /:slug.html 301\n/hakone-ropeway-closed-plan-b /gora-to-lake-ashi-bus-or-ropeway 301\n/hakone-ropeway-closed-plan-b.html /gora-to-lake-ashi-bus-or-ropeway.html 301\n/park-hyatt-niseko-vs-hilton-niseko-village /park-hyatt-niseko-hanazono-ski-stay 301\n/park-hyatt-niseko-vs-hilton-niseko-village.html /park-hyatt-niseko-hanazono-ski-stay.html 301\n")
# Branded affiliate links /go/<merchant>/<item> (Ling 18 Dec): fixed table from affiliate/links.csv, active rows only, 302
import importlib.util as _ilu
_gs=_ilu.spec_from_file_location("gen_redirects",os.path.join(os.path.dirname(os.path.abspath(__file__)),"affiliate","gen_redirects.py")); _gm=_ilu.module_from_spec(_gs); _gs.loader.exec_module(_gm)
# /go/ links are served by a Pages Function (functions/go/[[path]].js, written at the end of the build):
# Cloudflare only applied the first 100 lines of _redirects (18 Dec: rows 101+ answered 404).
# The lines stay in _redirects as a fallback in case Functions are ever off (the Function wins when it runs).
_GO=_gm.lines()
if _GO: open(os.path.join(OUT,"_redirects"),"a").write("\n".join(_GO)+"\n")

# Google Analytics 4 (Ling, 24 Nov; property "Japan by Station", same Google account as Search Console) on every page
# LINKS PAGE = STATION DEPARTURE BOARD (Ling 26 Dec 08:37 "good 可以了"): replaces the v3 card page built above. Delete this block to go back.
_lpb=os.path.join(os.path.dirname(os.path.abspath(__file__)),"brain","links-page","links.html")
if os.path.exists(_lpb): open(os.path.join(OUT,"links.html"),"w",encoding="utf-8").write(open(_lpb,encoding="utf-8").read())
_GA='<script async src="https://www.googletagmanager.com/gtag/js?id=G-G13XXKV55G"></script>\n<script>try{if(/[?&]team=(1|0)/.test(location.search)){if(/team=1/.test(location.search))localStorage.setItem("jbs_team","1");else localStorage.removeItem("jbs_team")}if(localStorage.getItem("jbs_team"))window["ga-disable-G-G13XXKV55G"]=true}catch(e){}window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());gtag("config","G-G13XXKV55G",{content_group:(function(){try{var k=document.querySelector(".kicker");return k?k.textContent.split("·")[0].trim():(location.pathname=="/"?"Home":"Other")}catch(e){return "Other"}})()});document.addEventListener("click",function(e){try{var a=e.target.closest("a");if(!a)return;var h=a.href||"";if(/klook|emrldtp|booking\\.com|agoda|airalo|saily|getyourguide|tp\\.st|travelpayouts|invl\\.me|kkday|tiqets|rakuten|trip\\.com|expedia/i.test(h)||/sponsored/.test(a.rel)){var bl=a.closest(".midbook")?"mid_card":a.closest(".pdeep")?"discover_deep":a.closest(".bookbox")?"discover_book":a.closest(".endbook")?"end_button":a.closest(".howbook.top")?"top_box":a.closest(".howbook")?"bottom_box":a.closest(".book3")?"home_book":a.closest(".card")?"card":"inline";var pt=a.getAttribute("data-partner")||(/klook|emrldtp/i.test(h)?"klook":/booking/i.test(h)?"booking":/agoda/i.test(h)?"agoda":/airalo|saily/i.test(h)?"esim":/kkday/i.test(h)?"kkday":/getyourguide/i.test(h)?"gyg":/tiqets/i.test(h)?"tiqets":/rakuten/i.test(h)?"rakuten":/trip\\.com/i.test(h)?"tripcom":/expedia/i.test(h)?"expedia":/jrpass/i.test(h)?"jrpass":"other");gtag("event","affiliate_click",{partner:pt,block:bl,link_text:(a.textContent||"").trim().slice(0,80),transport_type:"beacon"});return}if(a.host==location.host&&/^\\/plan\\//.test(a.pathname)){gtag("event","planner_open",{from_page:location.pathname,block:a.closest(".lbw")?"links_page":a.closest(".packcard")?"guide_card":"other",transport_type:"beacon"});return}if(a.host==location.host&&/^\\/shop\\//.test(a.pathname)){gtag("event","pack_click",{from_page:location.pathname,block:a.closest(".lbw")?"links_page":a.closest(".packcard")?"guide_card":"other",link_text:(a.textContent||"").trim().slice(0,80),transport_type:"beacon"});return}if(a.host==location.host){var b2=a.closest(".kgrid")?"keep_reading":a.closest(".kr-next")?"next_up":a.closest(".kr-chips")?"chips":a.closest(".crumbs")?"breadcrumb":a.closest(".nav")?"nav":a.closest(".city2")?"city_tile":a.closest(".quick-answer")?"quick_answer":a.closest("main")?"in_text":"";if(b2)gtag("event","next_step_click",{block:b2,link_text:(a.textContent||"").trim().slice(0,80)})}}catch(_){}},true);</script>'
for _r,_d,_fs in os.walk(OUT):
    for _f in _fs:
        if _f.endswith(".html"):
            _pth=os.path.join(_r,_f); _t=open(_pth,encoding="utf-8").read()
            if "G-G13XXKV55G" not in _t and "<head>" in _t:
                open(_pth,"w",encoding="utf-8").write(_t.replace("<head>","<head>\n"+_GA,1))


# EXPEDIA HOTELS (Ling 11 Dec 18:07, Expedia Creator approved): hotel/area links go to Expedia (hotel specialist,
# trusted by US/EU readers); Klook stays for tours, tickets, passes and transfers. Links made in the Creator Hub
# link builder (Hotel-Search?destination=...), tracking checked (affcid=US.DIRECT.PHG...). Named single hotels stay on Klook.
EXPEDIA={"osaka":"3QjdegA","tokyo":"gxL9qRg","kyoto":"NOe3Qyf","fukuoka":"D3ZV3T3","hiroshima":"3dilqBW","nara":"wlYboth",
 "nagoya":"oy0pO7T","okinawa":"obzguVm","sapporo":"seFpGKP","hakone":"sQqQTeQ","kawaguchiko":"E029956","takayama":"WKdcLUY",
 "kamakura":"bakpKxN","amanohashidate":"Jrwfnsf","kanazawa":"D8dhdWz","otaru":"08tWCMt","kobe":"npNBSau","hakodate":"lFFrcDq",
 "ueno":"yl0VNqG","asakusa":"QqWx7qY","niseko":"YLMASar","asahikawa":"kUz5OLo","shinjuku":"IM1wdAM","tokyo station":"vWniMwN",
 "furano":"IuvjQ14","shibuya":"46Y99Jo","odori":"MmYs4nV","sapporo station":"dh1Z5Dm","kyoto station":"7FbwaSV",
 "osaka station":"IWfUmPR","umeda":"IWfUmPR","nara park":"ISZYWYq","namba":"SgEPmsB"}
_EXK=sorted(EXPEDIA,key=len,reverse=True)
def _exp_key(text,href):
    t=text.lower(); h=href.lower().replace("%20"," ").replace("-"," ")
    for k in _EXK:
        if re.search(r"\b"+k+r"\b",t): return k
    for k in _EXK:
        if re.search(r"\b"+k+r"\b",h): return k
    if "lake kawaguchi" in h: return "kawaguchiko"
    return None
_exp_n=[0]
def _to_expedia(m):
    a,href,mid,text,end=m.group(1),m.group(2),m.group(3),m.group(4),m.group(5)
    if "klook" not in href: return m.group(0)
    if not re.match(r"\s*(hotels?|stays|hotels and ryokan)\b",text,re.I) or "on Klook" not in text: return m.group(0)
    k=_exp_key(text,href)
    if not k: return m.group(0)
    _exp_n[0]+=1
    return a+"https://expedia.com/affiliate/"+EXPEDIA[k]+mid.replace('target="_blank"','target="_blank" data-partner="expedia"')+text.replace("on Klook","on Expedia")+end
for _r,_d,_fs in os.walk(OUT):
    for _f in _fs:
        if not _f.endswith(".html"): continue
        _pth=os.path.join(_r,_f); _t=open(_pth,encoding="utf-8").read(); _o=_t
        _t=re.sub(r'(<a\b[^>]*?href=")([^"]+)("[^>]*>)([^<]{0,120})(</a>)',_to_expedia,_t)
        if _t!=_o: open(_pth,"w",encoding="utf-8").write(_t)
print("expedia hotel links:",_exp_n[0])

# SEO/GEO pass (24 Nov): faster first image (Core Web Vitals LCP p90 was ~7.8 s), responsive Pexels images,
# a full-text llms-full.txt for AI answer engines, and an IndexNow key so Bing (which feeds ChatGPT search) can be pinged.
_IDX="6c1f0b2e9a7d4c58b3e1f2a0d9c8b7a6"
open(os.path.join(OUT, _IDX+".txt"),"w").write(_IDX)
def _srcset(m):
    tag=m.group(0)
    if "srcset=" in tag or "images.pexels.com/photos/" not in tag: return tag
    u=re.search(r'src="(https://images\.pexels\.com/photos/\d+/pexels-photo-\d+\.jpeg\?auto=compress&cs=tinysrgb)&w=\d+"',tag)
    if not u: return tag
    b=u.group(1)
    return tag.replace(" src=", f' srcset="{b}&w=640 640w, {b}&w=1000 1000w, {b}&w=1600 1600w" sizes="(max-width: 700px) 100vw, 1100px" src=',1)
def _wh(m):
    """IMAGE SEO 25 Nov: explicit width/height (real ratio) so the browser reserves space; CSS keeps height:auto."""
    tag=m.group(0)
    if re.search(r"\swidth=",tag): return tag
    u=re.search(r'src="https://images\.pexels\.com/photos/(\d+)/[^"]*?&w=(\d+)"',tag)
    if not u:  # 6 Dec SEO: full-URL heroes (Wikimedia) measured into pexels-dims.json "urls"
        s2=re.search(r'src="([^"]+)"',tag); dd=_URLDIM.get(s2.group(1)) if s2 else None
        return tag.replace("<img ",f'<img width="{dd[0]}" height="{dd[1]}" ',1) if dd else tag
    h=_imgh(u.group(1),int(u.group(2)))
    return tag.replace("<img ",f'<img width="{u.group(2)}" height="{h}" ',1) if h else tag
for _r,_d,_fs in os.walk(OUT):
    for _f in _fs:
        if not _f.endswith(".html"): continue
        _pth=os.path.join(_r,_f); _t=open(_pth,encoding="utf-8").read(); _o=_t
        _t=re.sub(r'<img\b[^>]*>', _srcset, _t)
        _t=re.sub(r'<img\b[^>]*>', _wh, _t)
        _t=re.sub(r'(<header class="hero">\s*<img)(?![^>]*fetchpriority)', r'\1 fetchpriority="high" decoding="async"', _t, count=1)
        if _t!=_o: open(_pth,"w",encoding="utf-8").write(_t)
_full=["# Japan by Station: full text of every guide","","> Carefully checked English Japan travel guides, quick answer first. Each guide shows the date its facts were checked. Source: https://japanbystation.com",""]
for g in ALLG:
    _fp=os.path.join(OUT, g["slug"])
    if not os.path.exists(_fp): continue
    _t=open(_fp,encoding="utf-8").read()
    _m=re.search(r"<main>(.*?)</main>",_t,re.S)
    if not _m: continue
    _x=re.sub(r"<(script|style)[^>]*>.*?</\1>","",_m.group(1),flags=re.S)
    _x=re.sub(r"</(p|li|h2|h3|h4|figcaption|div|section)>","\n",_x); _x=re.sub(r"<[^>]+>","",_x)
    _x="\n".join(l.strip() for l in html.unescape(_x).splitlines() if l.strip())
    _kfl=["Key facts:"]+["- "+re.sub(r"<[^>]+>","",k) for k in g.get("keyfacts",[])]+[""] if g.get("keyfacts") else []
    _full+=[f"## {g['title']}", f"URL: {SITE}/{g['slug'].replace('.html','')}", f"City: {g['city']} · Facts checked: {_mod(g['slug'])}", ""]+_kfl+[_x, ""]
open(os.path.join(OUT,"llms-full.txt"),"w",encoding="utf-8").write("\n".join(_full))


# SEO lint (24 Nov): written to SEO-LINT.txt in the studio folder (not published) for the SEO task to work through.
_lint=[]
for _f in sorted(os.listdir(OUT)):
    if not _f.endswith(".html"): continue
    _t=open(os.path.join(OUT,_f),encoding="utf-8").read()
    _ti=html.unescape((re.search(r"<title>(.*?)</title>",_t) or [None,""])[1]); _de=html.unescape((re.search(r'<meta name="description" content="(.*?)">',_t) or [None,""])[1])
    if len(_ti)>65: _lint.append(f"{_f}\ttitle {len(_ti)} chars (aim <=60; add \"seo_title\" to the guide meta)")
    if not 110<=len(_de)<=160: _lint.append(f"{_f}\tdescription {len(_de)} chars (aim 120-160; add \"seo_desc\")")
    for _im in re.findall(r"<img\b[^>]*>",_t):
        if 'aria-hidden' in _t[max(0,_t.find(_im)-1200):_t.find(_im)]: continue
        _a=re.search(r'alt="([^"]*)"',_im)
        if not _a or len(_a.group(1).strip())<10: _lint.append(f"{_f}\timage alt missing/short: {_im[-120:]}")
    if _t.count("<h1")!=1: _lint.append(f"{_f}\th1 count {_t.count('<h1')}")
if os.environ.get("JBS_PREVIEW")!="1": open(os.path.join(HERE,"SEO-LINT.txt"),"w").write("\n".join(_lint)+"\n")
print("seo lint:", len(_lint), "items -> SEO-LINT.txt")

# fb-queue.json is built LAST (Ling 18 Dec 20:07), after the Expedia/mid-article links are in the guide pages.
_go2raw={g:r for r,g in _gomap.items()}
_fb_braw={}
for _v in _kw.values():
    if isinstance(_v,dict) and _v.get("book"):
        _b=_v["book"]; _u=_b.get("url") or ((_b.get("opts") or [[None,None]])[0][1])
        if _u: _fb_braw.setdefault(_v["url"].rsplit("/",1)[-1], _go2raw.get(_u,_u))
_FB_MER={"klook":"Link to activity: 👉🏻","tp":"Link to activity: 👉🏻",   # Ling 18 Dec 20:26: plain lines, no "Interested?" / no "affiliate"
         "expedia":"Book your stay directly at: 👉🏻","agoda":"Book your stay directly at: 👉🏻","trip":"Book your stay directly at: 👉🏻"}
def _fb_aff(guide, txt):
    if not guide or "japanbystation.com/go/" in txt: return txt
    raw=_fb_braw.get(guide)
    if not raw:   # else the first TRACKED booking link on the guide page (Klook via tpx.lu first, then Expedia)
        _gp=os.path.join(OUT,guide+".html")
        if os.path.exists(_gp):
            _hs=[re.search(r'href="([^"]+)"',_t).group(1) for _t in re.findall(r'<a [^>]*sponsored[^>]*>', open(_gp).read()) if 'href="' in _t]
            raw=next((h for h in _hs if re.match(r'https://(klook\.tpx\.lu|tpx\.lu)/',h)),None) or next((h for h in _hs if h.startswith("https://expedia.com/affiliate/")),None)
    if not raw: return txt
    u=_gm2.golink_for(raw, guide, today)
    if not u: return txt
    mer=u.split("/go/",1)[1].split("/",1)[0]; lab=_FB_MER.get(mer,"Link to activity: 👉🏻")
    gl=SITE+"/"+guide+"?utm_source=facebook&utm_medium=social&utm_campaign=fb_post"
    block=f"{lab} {u}"
    if (SITE+"/"+guide) not in txt: block+=f"\n\n📖 We wrote it all up here:\n{gl}"
    paras=txt.rstrip("\n").split("\n\n")
    idx=next((i for i,pp in enumerate(paras) if "japanbystation.com/" in pp or pp.lstrip().startswith("Follow Japan by Station") or pp.lstrip().startswith("#")), len(paras))
    return "\n\n".join(paras[:idx]+[block]+paras[idx:])+("\n" if txt.endswith("\n") else "")
_fb=[]
for _f in sorted(os.listdir(os.path.join(SRC,"fbposts"))) if os.path.isdir(os.path.join(SRC,"fbposts")) else []:
    if _f.endswith(".json"):
        _p=_json.load(open(os.path.join(SRC,"fbposts",_f)))
        if _p.get("skip") or _p.get("rewrite"): continue  # Ling 24 Nov: retired posts (e.g. hotel/booking) stay on disk but never post
        _fbtxt=re.sub(r'(https://japanbystation\.com/[A-Za-z0-9\-./]*)(?=[\s)\]]|$)', lambda m: m.group(1)+("&" if "?" in m.group(1) else "?")+"utm_source=facebook&utm_medium=social&utm_campaign=fb_post", _p["text"])  # Ling 25 Nov: tell FB visits apart
        # Ling 18 Dec 20:07: every FB text post carries the related booking link (our /go/ link) before the website link.
        _fbtxt=_fb_aff(_p.get("guide"), _fbtxt)
        # Ling 3 Dec: after the title image, 3-5 more REAL photos of the place (taken from the guide page, already checked and credited)
        _ex=[]; _cred=[]
        _gp=os.path.join(OUT,(_p.get("guide") or "")+".html")
        if _p.get("guide") and not _p.get("no_extra_photos") and os.path.exists(_gp):
            _seen={str(_p.get("photo") or "")}
            for _m in re.finditer(r'<figure class="photo(?: [^"]*)?"[^>]*>(.*?)</figure>', open(_gp).read(), flags=re.S):
                _b=_m.group(1); _u=re.search(r'(?:srcset|src)="([^" ]+)', _b)
                if not _u: continue
                _u=_u.group(1)
                if _u.startswith("/exitcards/") or _u.startswith("/carousels/"): continue
                _pid=re.search(r'/photos/(\d+)/', _u)
                _key=_pid.group(1) if _pid else _u
                if _key in _seen: continue
                _seen.add(_key)
                if "pexels.com" in _u: _u=re.sub(r'\?.*$', '', _u)+"?auto=compress&cs=tinysrgb&w=1600"
                elif not _u.startswith("http"): continue
                _cap=re.search(r'<figcaption>(.*?)</figcaption>', _b, flags=re.S)
                _cap=html.unescape(re.sub(r'<[^>]+>', '', _cap.group(1))).strip() if _cap else ""
                _cm=re.search(r'Photo:\s*([^,]+),\s*(CC[^,]*|Public domain|CC0)', _cap)
                if "wikimedia" in _u or "flickr" in _u:
                    if not _cm: continue   # no credit we can repeat = don't use it
                    _cred.append(f"{_cm.group(1).strip()} ({_cm.group(2).strip()})")
                _ex.append({"url":_u, "caption":re.sub(r'\s*Photo:.*$', '', _cap).strip()})
                if len(_ex)>=5: break
            if _cred: _fbtxt+="\n\n📷 More photos: "+", ".join(_cred)+", via Wikimedia Commons; others Pexels"
        if _p.get("extra_images"):   # Ling 20 Dec: designed infographic slides as the extra photos (credits are on the images)
            _ex=[{"url":SITE+"/"+_u,"caption":""} for _u in _p["extra_images"]]
        _fb.append({"id":_p["id"],"order":_p.get("order",999),"guide":_p["guide"],"text":_fbtxt,"extra_photos":_ex,
                    "photo_url":(SITE+"/"+_p["image"]) if _p.get("image") else f"https://images.pexels.com/photos/{_p['photo']}/pexels-photo-{_p['photo']}.jpeg?auto=compress&cs=tinysrgb&w=1600"})
_fb.sort(key=lambda x:(x["order"],x["id"]))
open(f"{OUT}/fb-queue.json","w").write(_json.dumps({"items":_fb},ensure_ascii=False,indent=1))
# /go/<merchant>/<item>: Pages Function with a FIXED table from affiliate/links.csv (active rows only).
# 302 to the full tracking URL; unknown slug = 404; no query pass-through, no open redirect. Built last so alias rows are included.
# BOT STOP (Ling OK 28 Dec 21:09): since 27 Dec a bot on China desktop opens every /go/ link one by one (60 of 63 clicks on 28 Dec).
# China + not a phone = a small page with a "Continue to <partner>" button (a POST, so a bot that only opens links stops there). Everyone else: 302 as before.
_GOJS=r"""
const NAMES = { klook: 'Klook', expedia: 'Expedia', agoda: 'Agoda', trip: 'Trip.com' };
const find = params => {
  const slug = (Array.isArray(params.path) ? params.path : [params.path]).join('/').toLowerCase();
  return { slug, to: Object.prototype.hasOwnProperty.call(MAP, slug) ? MAP[slug] : null };
};
const missing = () => new Response('Not found', { status: 404, headers: { 'content-type': 'text/plain', 'x-robots-tag': 'noindex' } });
const go = (to, status) => new Response(null, { status, headers: { 'location': to, 'cache-control': 'no-store', 'x-robots-tag': 'noindex, nofollow', 'referrer-policy': 'no-referrer-when-downgrade' } });
// 30 Dec (Ling 11:50: keep bots out of the click count, no extra tap for real people):
// a browser jumps straight on by script; a program that only reads links never reaches the partner, so it is not counted.
// Link-preview robots of the chat apps keep the plain 302, so DM preview cards look the same as before.
const PREVIEW = /facebookexternalhit|facebookcatalog|Twitterbot|WhatsApp|TelegramBot|Slackbot|Discordbot|LinkedInBot|Pinterest/i;
const cnDesk = request => {
  const c = (request.cf && request.cf.country) || request.headers.get('cf-ipcountry') || '';
  return c === 'CN' && !/Mobi|Android|iPhone|iPad/i.test(request.headers.get('user-agent') || '');
};
export function onRequestGet({ params, request }) {
  const { slug, to } = find(params);
  if (!to) return missing();
  if (PREVIEW.test(request.headers.get('user-agent') || '')) return go(to, 302);
  const n = NAMES[slug.split('/')[0]] || 'the booking site';
  const wait = cnDesk(request);
  const js = wait ? '' : `<script>(function(){var m=document.querySelector('main');function show(){m.style.visibility='visible'}if(navigator.webdriver){show();return}setTimeout(show,2500);location.replace(atob('${btoa(to)}'))})()</script>`;
  return new Response(`<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Continue to ${n}</title><style>body{margin:0;min-height:100vh;display:grid;place-items:center;font:17px/1.5 system-ui,sans-serif;background:#f7f5f0;color:#222;text-align:center}main{padding:24px}button{font:600 17px system-ui,sans-serif;background:#c8452d;color:#fff;border:0;border-radius:10px;padding:14px 26px;cursor:pointer}</style>${wait ? '' : '<noscript><style>main{visibility:visible!important}</style></noscript>'}</head><body><main${wait ? '' : ' style="visibility:hidden"'}><p>You're leaving Japan by Station.</p><form method="post"><button type="submit">Continue to ${n}</button></form></main>${js}</body></html>`, { status: 200, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex, nofollow', 'referrer-policy': 'no-referrer-when-downgrade' } });
}
export function onRequestPost({ params }) {
  const { to } = find(params);
  return to ? go(to, 303) : missing();
}
"""
_gomap_all={l.split(" ")[0][len("/go/"):]: l.split(" ")[1] for l in _gm.lines()}
os.makedirs(os.path.join(OUT,"functions","go"),exist_ok=True)
open(os.path.join(OUT,"functions","go","[[path]].js"),"w").write(
 "// Generated by build.py from affiliate/links.csv. Do not edit by hand.\n"
 "const MAP = "+_json.dumps(_gomap_all,indent=0)+";\n"
 +_GOJS)
print("go links (function):",len(_gomap_all))
# 30 Dec: pages must not carry raw klook.tpx.lu links (programs that copy links from the page go straight to the partner). Known ones become our /go/ link.
_rev={}
for _k2,_u2 in _gomap_all.items():
    if "tpx.lu/" in _u2: _rev.setdefault(_u2,"https://japanbystation.com/go/"+_k2)
_nr=[0,set()]
for _r,_d,_fs in os.walk(OUT):
    if "functions" in _r.split(os.sep) or ".git" in _r.split(os.sep): continue
    for _f in _fs:
        if not _f.endswith((".html",".json")): continue
        _p2=os.path.join(_r,_f); _t2=open(_p2,encoding="utf-8").read()
        if "tpx.lu/" not in _t2: continue
        def _sw(m):
            if m.group(0) in _rev: _nr[0]+=1; return _rev[m.group(0)]
            _nr[1].add(m.group(0)); return m.group(0)
        _n2=re.sub(r"https://(?:klook\.)?tpx\.lu/[A-Za-z0-9]+",_sw,_t2)
        if _n2!=_t2: open(_p2,"w",encoding="utf-8").write(_n2)
print("raw partner links -> /go/:",_nr[0],"| no /go/ row yet:",sorted(_nr[1]))

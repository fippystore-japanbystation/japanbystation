"""Static, indexable Discover place pages (Ling 21 Dec 22:40: "现在所有 discover 都可以开始 publish 给 Google … discover 也必须要相当完整的").
The Discover app lives at /discover/ (one page, #/place/<id> routes Google can't index). This writes one real HTML page per
place at /discover/place/<id>/ from the same data (site/discover/data.json + pl/<id>.json), plus /discover/places/ (all
places by region). Called from build.py before the sitemap; returns [(url, relpath)] for the sitemap.
Content only from the Discover data (already verified there); nothing new is written here."""
import json, os, html, re

E = html.escape
REG = [("tokyo", "Tokyo & around"), ("osaka", "Osaka & around"), ("kyoto", "Kyoto"), ("hokkaido", "Hokkaido")]
SKIP_TY = {"food", "station", "stay"}

CSS = """
:root{--bg:#F6F2EA;--ink:#1d1915;--soft:#6E675C;--line:#E2DACC;--red:#E2382B;--green:#1F5A43;--card:#fff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Inter,system-ui,sans-serif}
.wrap{max-width:760px;margin:0 auto;padding:0 20px}
.top{border-bottom:1px solid var(--line)}.top .wrap{display:flex;justify-content:space-between;align-items:center;padding-block:10px;gap:10px;flex-wrap:wrap}
.top a{color:inherit;text-decoration:none}.wm{font-weight:700}.top nav a{margin-left:14px;font-size:15px}
.crumb{font-size:14px;color:var(--soft);margin:18px 0 6px}.crumb a{color:inherit}
h1{font-family:'Cormorant Garamond',Georgia,serif;font-size:clamp(34px,6vw,48px);line-height:1.05;margin:4px 0 10px}
.meta{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px}.meta span{background:var(--card);border:1px solid var(--line);border-radius:999px;padding:3px 12px;font-size:14px}
figure{margin:0 0 18px}figure img{width:100%;border-radius:14px;display:block;max-height:460px;object-fit:cover}figcaption{font-size:12px;color:var(--soft);margin-top:4px}
h2{font-family:'Cormorant Garamond',Georgia,serif;font-size:30px;margin:28px 0 8px}
.box{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 18px;margin:18px 0}
.take b{color:var(--green)}
ul.hl{padding-left:20px}ul.hl li{margin-bottom:6px}
.book{background:#FFF7EC;border:2px solid #221D19;border-radius:16px;padding:16px 18px;margin:22px 0;box-shadow:3px 3px 0 var(--red)}
.book a.bb{display:inline-block;background:var(--red);color:#fff;font-weight:600;border-radius:999px;padding:9px 18px;text-decoration:none;margin:8px 8px 0 0}
.book small{display:block;color:var(--soft);margin-top:8px;font-size:13px}
.cta{display:flex;flex-wrap:wrap;gap:10px;margin:22px 0}.cta a{display:inline-block;border-radius:999px;padding:10px 18px;font-weight:600;text-decoration:none}
.cta .d{background:var(--ink);color:#fff}.cta .g{border:1.5px solid var(--ink);color:var(--ink)}
.prose img{max-width:100%;height:auto;border-radius:12px}.prose figcaption{font-size:12px;color:var(--soft)}
.more{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px;padding:0;list-style:none}
.more a{display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 12px;text-decoration:none;color:inherit;font-size:15px}
.more small{display:block;color:var(--soft);font-size:13px}
footer{border-top:1px solid var(--line);margin-top:40px;padding:20px 0 60px;font-size:13px;color:var(--soft)}
"""


def _head(title, desc, canon, img=None, ld=None):
    t = (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n'
         f'<title>{E(title)}</title>\n<meta name="description" content="{E(desc)}">\n<link rel="canonical" href="{canon}">\n'
         f'<meta property="og:type" content="article"><meta property="og:site_name" content="Japan by Station"><meta property="og:title" content="{E(title)}">'
         f'<meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}">')
    if img: t += f'<meta property="og:image" content="{E(img)}"><meta name="twitter:card" content="summary_large_image">'
    t += ('\n<link rel="icon" href="/favicon.ico"><link rel="apple-touch-icon" href="/icons/apple-touch-icon.png">'
          '\n<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">'
          f'\n<style>{CSS}</style>')
    if ld: t += '\n<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'
    return t + '\n</head>\n'


TOP = ('<body>\n<header class="top"><div class="wrap"><a class="wm" href="/">Japan <i>by</i> Station</a>'
       '<nav><a href="/discover/">Discover Japan</a><a href="/guides.html">All guides</a><a href="/shopping-guide/">Shopping Guide</a></nav></div></header>\n')
FOOT = ('<footer><div class="wrap">Japan by Station checks every detail on official pages or on the ground. Prices and hours change; check before you go. '
        'Booking links may earn us a commission at no cost to you. © 2026 Japan by Station</div></footer>\n</body>\n</html>\n')


def _clean_inner(h):
    # the pl html is our own, already published inside the Discover app; keep it, but make guide-relative links absolute
    return re.sub(r'href="(?!https?:|/|#|mailto:)([^"]+)"', lambda m: 'href="/' + m.group(1) + '"', h or "")


def build(src_discover, out_discover, guide_titles=None):
    data = json.load(open(os.path.join(src_discover, "data.json")))
    books = data.get("books", {})
    places = [p for p in data["places"] if p.get("kind") == "place" and p.get("ty") not in SKIP_TY and not p.get("rest") and not p.get("hidden")]
    byreg = {}
    for p in places: byreg.setdefault(p.get("region") or "other", []).append(p)
    urls = []
    gt = guide_titles or {}
    for p in places:
        pid = p["id"]
        try: pl = json.load(open(os.path.join(src_discover, "pl", pid + ".json")))
        except Exception: pl = {}
        title = p.get("xt") or p["n"]
        reg = dict(REG).get(p.get("region"), (p.get("region") or "").title())
        desc = (p.get("hook") or p.get("why") or "")[:300]
        canon = f"https://japanbystation.com/discover/place/{pid}/"
        img = p.get("img")
        b = [_head(f"{title} | Discover Japan | Japan by Station", desc, canon, img,
                   {"@context": "https://schema.org", "@type": "TouristAttraction", "name": p["n"], "description": desc,
                    "url": canon, **({"image": img} if img else {}),
                    **({"geo": {"@type": "GeoCoordinates", "latitude": p["ll"][0], "longitude": p["ll"][1]}} if p.get("ll") and not p.get("approx") else {}),
                    "address": {"@type": "PostalAddress", "addressLocality": p.get("area", ""), "addressCountry": "JP"}}), TOP, '<main class="wrap">']
        b.append(f'<p class="crumb"><a href="/discover/">Discover Japan</a> › <a href="/discover/places/#{E(p.get("region") or "")}">{E(reg)}</a> › {E(p.get("area", ""))}</p>')
        b.append(f'<h1>{E(title)}</h1>')
        if p.get("xt") and p["xt"] != p["n"]: b.append(f'<p style="margin:-4px 0 12px;color:var(--soft)">{E(p["n"])} · {E(p.get("area", ""))}</p>')
        meta = [x for x in (p.get("v"), p.get("season")) if x]
        b.append('<div class="meta">' + "".join(f"<span>{E(str(x))}</span>" for x in meta) + "</div>")
        if img: b.append(f'<figure><img src="{E(img)}" alt="{E(p["n"])}" loading="eager"><figcaption>{E(p.get("credit", ""))}</figcaption></figure>')
        summ = pl.get("sum") or ([p["intro"]] if p.get("intro") else [p.get("why", "")])
        b.append("".join(f"<p>{E(s)}</p>" for s in summ if s))
        if p.get("hl"): b.append('<h2>Key points</h2><ul class="hl">' + "".join(f"<li>{E(x)}</li>" for x in p["hl"]) + "</ul>")
        ot = p.get("ot") or {}
        if ot.get("worth") or ot.get("best"):
            b.append('<div class="box take"><b>Our take.</b> ' + E(ot.get("worth", "")) + (f' <b>Best:</b> {E(ot["best"])}' if ot.get("best") else "") + "</div>")
        bk = None
        for key in (p.get("bk"), p.get("g")):
            if key and books.get(key, {}).get("opts"): bk = books[key]; break
        if bk:
            opts = "".join(f'<a class="bb" href="{E(u)}" rel="sponsored noopener" target="_blank">{E(l if l != "Book it" else "Book it")}</a>' for l, u in bk["opts"][:2])
            b.append(f'<div class="book"><b>Rather book it?</b><p style="margin:6px 0 0">{E(bk.get("t", ""))}</p>{opts}<small>Booking through these links helps keep our guides free. Same price for you.</small></div>')
        if pl.get("about"):
            a = pl["about"]; at = re.sub(r"^[A-Z0-9]+\.\s*", "", a.get("t") or "What it is like")
            b.append(f'<h2>{E(at)}</h2><div class="prose">{_clean_inner(a.get("html"))}</div>')
        if pl.get("how") or p.get("tt"):
            b.append("<h2>Getting there</h2>")
            if p.get("tt"): b.append(f"<p><b>{E(p['tt'])}</b>{(' · ' + E(p['walk'])) if p.get('walk') else ''}</p>")
            if pl.get("how"): b.append(f'<div class="prose">{_clean_inner(pl["how"].get("html"))}</div>')
        av = p.get("av") or {}
        info = [(k, av.get(k)) for k in ("hours", "price") if av.get(k)]
        if info: b.append('<div class="box">' + "".join(f"<p style='margin:4px 0'><b>{k.title()}:</b> {E(v)}</p>" for k, v in info) + (f"<small style='color:var(--soft)'>Checked {E(av['checked'])}</small>" if av.get("checked") else "") + "</div>")
        for ph in (pl.get("ph") or [])[:2]:
            b.append(f'<figure><img src="{E(ph["u"])}" alt="{E(ph.get("a", ""))}" loading="lazy"><figcaption>{E(ph.get("c", ""))}</figcaption></figure>')
        cta = f'<div class="cta"><a class="d" href="/discover/#/place/{pid}">Open in Discover Japan ›</a>'
        if p.get("g"): cta += f'<a class="g" href="/{p["g"]}">Read our full guide{(": " + E(gt[p["g"]])) if gt.get(p["g"]) else ""} ›</a>'
        b.append(cta + "</div>")
        near = [q for q in byreg.get(p.get("region"), []) if q["id"] != pid][:0]
        sib = [q for q in byreg.get(p.get("region"), []) if q["id"] != pid and q.get("area") == p.get("area")][:6]
        if len(sib) < 6: sib += [q for q in byreg.get(p.get("region"), []) if q["id"] != pid and q not in sib][:6 - len(sib)]
        if sib: b.append(f'<h2>More in {E(reg)}</h2><ul class="more">' + "".join(f'<li><a href="/discover/place/{q["id"]}/">{E(q.get("xt") or q["n"])}<small>{E(q.get("area", ""))}</small></a></li>' for q in sib) + "</ul>")
        b.append("</main>\n" + FOOT)
        d = os.path.join(out_discover, "place", pid); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write("".join(b))
        urls.append((canon, f"discover/place/{pid}/index.html"))
    # all places, by region
    canon = "https://japanbystation.com/discover/places/"
    b = [_head("Things to do in Japan this winter: every Discover place | Japan by Station",
               f"{len(places)} things to do in Tokyo, Osaka, Kyoto and Hokkaido, each checked: what it is, how to get there, hours and prices.", canon),
         TOP, '<main class="wrap"><p class="crumb"><a href="/discover/">Discover Japan</a> › All places</p><h1>Every place in Discover Japan</h1>',
         f'<p>{len(places)} things to do, each with what it is like, how to get there, hours and prices we checked. <a href="/discover/">Open Discover Japan</a> to search and filter them.</p>']
    for k, lab in REG + [(r, r.title()) for r in byreg if r not in dict(REG)]:
        ps = byreg.get(k) or []
        if not ps: continue
        b.append(f'<h2 id="{E(k)}">{E(lab)} · {len(ps)}</h2><ul class="more">' + "".join(
            f'<li><a href="/discover/place/{q["id"]}/">{E(q.get("xt") or q["n"])}<small>{E(q.get("area", ""))}</small></a></li>' for q in sorted(ps, key=lambda q: (q.get("area", ""), q["n"]))) + "</ul>")
    b.append("</main>\n" + FOOT)
    os.makedirs(os.path.join(out_discover, "places"), exist_ok=True)
    open(os.path.join(out_discover, "places", "index.html"), "w").write("".join(b))
    urls.insert(0, (canon, "discover/places/index.html"))
    urls.insert(0, ("https://japanbystation.com/discover/", "discover/index.html"))
    return urls

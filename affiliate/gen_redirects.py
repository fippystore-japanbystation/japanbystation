"""Turn affiliate/links.csv into Cloudflare Pages _redirects lines.
Only rows with status=active are emitted. Fixed table only: no open redirect,
no wildcards, no query pass-through. 302 temporary redirects."""
import csv, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
ALLOWED = {  # tracking hosts each network may redirect to
    "CJ": ("www.kqzyfj.com", "www.anrdoezrs.net", "www.dpbolvw.net", "www.jdoqocy.com", "www.tkqlhce.com"),
    "Trip.com direct": ("www.trip.com", "us.trip.com"),
    "Klook": ("www.klook.com", "affiliate.klook.com"),
    "Travelpayouts": ("klook.tpx.lu", "tpx.lu"),
    "Expedia": ("expedia.com", "www.expedia.com"),
    "GetYourGuide": ("www.getyourguide.com",),
}
def lines():
    out = []
    for r in csv.DictReader(open(os.path.join(HERE, "links.csv"), newline="")):
        if r["status"] != "active":
            continue
        slug, url = r["slug"].strip(), r["tracking_url"].strip()
        assert re.fullmatch(r"[a-z0-9]+/[a-z0-9-]+", slug), slug
        host = re.match(r"https://([^/?#]+)", url).group(1)
        assert host in ALLOWED.get(r["network"], ()), (slug, host)
        assert " " not in url and len(url) < 950, slug
        out.append(f"/go/{slug} {url} 302")
    return out
FIELDS = ["slug","merchant","network","program","item","destination_url","tracking_url","sid","created","last_verified","status","notes"]
AUTO = {"klook.tpx.lu": ("klook", "Klook", "Travelpayouts"), "tpx.lu": ("tp", "Travelpayouts partner", "Travelpayouts"),
        "expedia.com": ("expedia", "Expedia", "Expedia")}
def golinks(urls_with_guide, today):
    """DM booking links -> /go/ links (Ling 18 Dec 11:11). urls_with_guide: {tracking_url: guide_slug}.
    Existing rows are reused by tracking_url and never renamed; unknown URLs get a new row. Returns {url: go_url}."""
    path = os.path.join(HERE, "links.csv")
    rows = list(csv.DictReader(open(path, newline="")))
    by_url = {r["tracking_url"]: r for r in rows}
    slugs = {r["slug"] for r in rows}
    out, added = {}, False
    for url in sorted(urls_with_guide):
        r = by_url.get(url)
        if not r:
            host = re.match(r"https://([^/?#]+)", url)
            a = AUTO.get(host.group(1)) if host else None
            if not a: continue
            g = urls_with_guide[url]; base = g if len(g) <= 40 else g[:41].rsplit("-", 1)[0]
            slug, n = f"{a[0]}/{base}", 2
            while slug in slugs: slug, n = f"{a[0]}/{base}-{n}", n + 1
            r = dict.fromkeys(FIELDS, ""); r.update(slug=slug, merchant=a[1], network=a[2], item="DM booking link for " + urls_with_guide[url],
                tracking_url=url, sid="in link", created=today, status="active", notes="auto from keywords.json")
            rows.append(r); by_url[url] = r; slugs.add(slug); added = True
        if r["status"] == "active": out[url] = "https://japanbystation.com/go/" + r["slug"]
    if added:
        w = csv.DictWriter(open(path, "w", newline=""), fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    return out
def golink_for(url, guide, today):
    """/go/ link named after THIS guide (so a shared tracking URL never shows another page's name).
    Reuses a row with the same slug + URL; otherwise adds an alias row. Never renames rows."""
    path = os.path.join(HERE, "links.csv")
    rows = list(csv.DictReader(open(path, newline="")))
    host = re.match(r"https://([^/?#]+)", url); a = AUTO.get(host.group(1)) if host else None
    if not a:
        r = next((r for r in rows if r["tracking_url"] == url and r["status"] == "active"), None)
        return "https://japanbystation.com/go/" + r["slug"] if r else None
    base = guide if len(guide) <= 40 else guide[:41].rsplit("-", 1)[0]
    slugs = {r["slug"]: r for r in rows}
    slug, n = f"{a[0]}/{base}", 2
    while slug in slugs and slugs[slug]["tracking_url"] != url: slug, n = f"{a[0]}/{base}-{n}", n + 1
    if slug not in slugs:
        r = dict.fromkeys(FIELDS, ""); r.update(slug=slug, merchant=a[1], network=a[2], item="Booking link for " + guide,
            tracking_url=url, sid="in link", created=today, status="active", notes="auto alias (named after its own guide)")
        rows.append(r)
        w = csv.DictWriter(open(path, "w", newline=""), fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    elif slugs[slug]["status"] != "active": return None
    return "https://japanbystation.com/go/" + slug
if __name__ == "__main__":
    print("\n".join(lines()) or "(no active links)")

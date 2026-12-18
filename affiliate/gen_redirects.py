"""Turn affiliate/links.csv into Cloudflare Pages _redirects lines.
Only rows with status=active are emitted. Fixed table only: no open redirect,
no wildcards, no query pass-through. 302 temporary redirects."""
import csv, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
ALLOWED = {  # tracking hosts each network may redirect to
    "CJ": ("www.kqzyfj.com", "www.anrdoezrs.net", "www.dpbolvw.net", "www.jdoqocy.com", "www.tkqlhce.com"),
    "Trip.com direct": ("www.trip.com", "us.trip.com"),
    "Klook": ("www.klook.com", "affiliate.klook.com"),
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
if __name__ == "__main__":
    print("\n".join(lines()) or "(no active links)")

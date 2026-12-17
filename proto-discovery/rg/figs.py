# Every photo in our guides with its alt text and credit line (already licensed/credited there)
import re,glob,json,html
SITE="/home/claude/jbs-studio/site/guides"; out=[]
def img(u):
    m=re.match(r'pexels:(\d+)',u)
    return f"https://images.pexels.com/photos/{m.group(1)}/pexels-photo-{m.group(1)}.jpeg?auto=compress&cs=tinysrgb&w=900" if m else u
for f in glob.glob(SITE+"/*.html"):
    raw=open(f).read(); s=f.split('/')[-1][:-5]
    m=re.search(r'<!--meta\s*(\{.*?\})\s*-->',raw,re.S); d=json.loads(m.group(1)) if m else {}
    if d.get("hero"):
        h=str(d["hero"]); u=f"https://images.pexels.com/photos/{h}/pexels-photo-{h}.jpeg?auto=compress&cs=tinysrgb&w=900" if h.isdigit() else h
        out.append(dict(g=s,city=d.get("city"),src=u,alt=d.get("hero_alt",""),cr="hero"))
    for fm in re.finditer(r'<figure[^>]*>(.*?)</figure>',raw,re.S):
        im=re.search(r'<img[^>]*src="([^"]+)"[^>]*alt="([^"]*)"',fm.group(1))
        if not im: continue
        cap=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',re.search(r'<figcaption>(.*?)</figcaption>',fm.group(1),re.S).group(1)))) if '<figcaption>' in fm.group(1) else ""
        crm=re.search(r'(Photo:.*)$',cap)
        out.append(dict(g=s,city=d.get("city"),src=img(im.group(1)),alt=html.unescape(im.group(2)),cr=(crm.group(1).strip() if crm else ("Photo: Pexels" if "pexels" in im.group(1) else ""))))
json.dump(out,open("/home/claude/proto/rg/figs.json","w"),ensure_ascii=False)
import collections; print(len(out),collections.Counter(x["city"] for x in out).most_common(5))

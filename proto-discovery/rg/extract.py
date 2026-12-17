# Pull bold-led list items and headings from our city guides: the raw material for region places.
import re,html,json,glob,sys
SITE="/home/claude/jbs-studio/site/guides"
city=sys.argv[1]
out=[]
for f in sorted(glob.glob(SITE+"/*.html")):
    raw=open(f).read(); m=re.search(r'<!--meta\s*(\{.*?\})\s*-->',raw,re.S)
    if not m: continue
    d=json.loads(m.group(1))
    if d.get("city")!=city: continue
    s=f.split("/")[-1][:-5]; body=raw.split("-->",1)[-1]
    body=re.sub(r'<script.*?</script>|<figure.*?</figure>|<table.*?</table>','',body,flags=re.S)
    sid=""
    for tok in re.finditer(r'<h2[^>]*id="([^"]+)"[^>]*>(.*?)</h2>|<li>\s*<b>(.*?)</b>(.*?)</li>|<p>\s*<b>(.*?)</b>(.*?)</p>|<h3[^>]*>(.*?)</h3>',body,re.S):
        if tok.group(1): sid=tok.group(1); continue
        if tok.group(7): continue
        lab=tok.group(3) or tok.group(5); txt=tok.group(4) or tok.group(6)
        cl=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x))).strip()
        lab=cl(lab).rstrip(':'); txt=cl(txt)
        if len(lab)<3 or len(lab)>110: continue
        out.append([s,sid,lab,txt[:300]])
json.dump(out,open(f"/home/claude/proto/rg/raw_{city}.json","w"),ensure_ascii=False,indent=0)
print(city,len(out))

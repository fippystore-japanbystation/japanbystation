import re,glob,json,html,sys
SITE="/home/claude/jbs-studio/site/guides"
G={}
for f in sorted(glob.glob(SITE+"/*.html")):
    t=open(f).read(); m=re.search(r'<!--meta\s*(\{.*?\})\s*-->',t,re.S)
    if not m or json.loads(m.group(1)).get("city")!="Hokkaido": continue
    b=t.split("-->",1)[1]; b=re.sub(r'<(script|style)[^>]*>.*?</\1>','',b,flags=re.S)
    G[f.split("/")[-1][:-5]]=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',b)))
for name in sys.argv[1:]:
    print("=====",name); n=0
    for s,t in G.items():
        for sen in re.split(r'(?<=[.!?])\s+',t):
            if re.search(name,sen,re.I) and n<7: print(" -",s[:28],"::",sen[:330]); n+=1

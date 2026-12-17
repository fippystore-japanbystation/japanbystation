import re,json,sys,html
for s in sys.argv[1:]:
    d=json.loads(re.search(r'<!--meta\s*(\{.*?\})\s*-->',open(s+".html").read(),re.S).group(1))
    kf=" ‖ ".join(re.sub(r'<[^>]+>','',k) for k in (d.get("keyfacts") or []))
    print(f"### {s} [{d.get('date')}] hero={str(d.get('hero'))[:20]}\n{kf}\n")

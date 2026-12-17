import re,html,sys,json
SITE="/home/claude/jbs-studio/site/guides"
cl=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))).strip()
for s in sys.argv[2:]:
    raw=open(f"{SITE}/{s}.html").read(); d=json.loads(re.search(r'<!--meta\s*(\{.*?\})\s*-->',raw,re.S).group(1))
    b=raw.split("-->",1)[-1]
    q=" | ".join(cl(r) for r in re.findall(r'<tr>(.*?)</tr>',(re.search(r'<table class="quick">(.*?)</table>',b,re.S) or [None,""])[1] if re.search(r'<table class="quick">',b) else "",re.S))
    tip=cl((re.search(r'<div class="tipbox">(.*?)</div>',b,re.S) or [None,""])[1] if re.search(r'tipbox',b) else "")
    body=cl(re.sub(r'<script.*?</script>|<figure.*?</figure>|<table.*?</table>','',b,flags=re.S))
    i=body.find("About a")
    print(f"### {s}\nCARD: {d.get('card') or d.get('desc','')}\nQUICK: {q[:int(sys.argv[1])]}\nTIP: {tip[:300]}\n")

import re,glob,html,sys
SITE="/home/claude/jbs-studio/site/guides"
def text(slug):
    raw=open(f"{SITE}/{slug}.html").read()
    b=re.sub(r'<script.*?</script>|<figcaption.*?</figcaption>','',raw.split("-->",1)[-1],flags=re.S)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',b)))
# usage: ctx.py slug "needle" [chars]
t=text(sys.argv[1]); n=sys.argv[2]; L=int(sys.argv[3]) if len(sys.argv)>3 else 600
for m in list(re.finditer(re.escape(n),t))[:int(sys.argv[4]) if len(sys.argv)>4 else 1]:
    print("…"+t[max(0,m.start()-80):m.start()+L]+"…\n")

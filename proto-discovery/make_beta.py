# Copy the discovery prototype into the main site as the public Hokkaido Beta at /discover/ (Ling 17 Dec 07:29: "可以开启beta for hokkaido").
# Kept noindex (hash pages aren't indexable; no thin pages in Google). GA4 + Pinterest tags are added by build.py like every page.
import os, re, shutil
import sys
SRC = "/home/claude/proto/site"; DST = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/jbs-studio/site/discover"; PREVIEW = len(sys.argv) > 1
os.makedirs(DST, exist_ok=True)
for f in ("app.js", "app.css", "data.json", "report.json", "content_report.json"): shutil.copy(os.path.join(SRC, f), os.path.join(DST, f))
shutil.copytree(os.path.join(SRC, "img"), os.path.join(DST, "img"), dirs_exist_ok=True)
import subprocess; subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "pl_build.py")], check=True)   # 18 Dec: full write-ups
shutil.copytree(os.path.join(SRC, "pl"), os.path.join(DST, "pl"), dirs_exist_ok=True)
h = open(os.path.join(SRC, "index.html")).read()
h = h.replace('<meta name="robots" content="noindex, nofollow">', '<meta name="robots" content="noindex, follow">\n<meta name="description" content="Beta: explore Hokkaido, Osaka, Tokyo and Kyoto. Search places, food and day plans from our checked guides, with opening info for your dates.">')
h = re.sub(r"<title>.*?</title>", "<title>Discover Japan (Beta) · Japan by Station</title>", h)
h = h.replace('<span class="bt">Japan <em>by Station</em></span></a>', '<span class="bt">Japan <em>by Station</em></span></a><span class="betapill" title="New: Hokkaido, Osaka, Tokyo and Kyoto">Beta</span><a class="allg" href="https://japanbystation.com/">All guides</a>')
h = h if PREVIEW else h.replace("</head>", '<script>(function(){try{if(localStorage.getItem("jbs_team"))return}catch(e){}(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","zj80uizxew")})();</script></head>', 1)   # 17 Dec: Clarity on Discover too
h = h.replace('<button class="demo" id="demoBtn">Journeys</button>', '<button class="demo" id="demoBtn" hidden>Journeys</button>')
open(os.path.join(DST, "index.html"), "w").write(h)
css = open(os.path.join(DST, "app.css")).read()
css += "\n/* public beta */\n.demo{display:none!important}.betapill{font:700 11px/1 Inter,system-ui,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:#9A4A00;background:#FFE9D6;border-radius:999px;padding:5px 8px;margin-left:8px;white-space:nowrap}.allg{font-size:13px;color:#6b6257;margin-left:10px;text-decoration:underline;white-space:nowrap}@media(max-width:600px){.allg{display:none}.betapill{font-size:10px;padding:4px 6px}}\n"
open(os.path.join(DST, "app.css"), "w").write(css)
print("beta files ->", DST, sorted(os.listdir(DST)))

"""python3 mkimg.py out.jpg photo.jpg "50% 50%" "白色第一行" "黃色<br>兩行" 116   (last = font px, 100-140)"""
import sys,os
from playwright.sync_api import sync_playwright
out,ph,pos,a,b,s=sys.argv[1:7]; ph=os.path.abspath(ph)
H=f'''<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#080a10;color:#fff;font-family:"Noto Sans CJK TC",sans-serif}}
.a{{position:absolute;inset:0 0 270px 0;background:url(file://{ph}) {pos}/cover;filter:contrast(1.08) saturate(1.12);-webkit-mask:linear-gradient(180deg,#000 62%,transparent)}}
.s{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.18),transparent 20%,transparent 42%,rgba(8,10,16,.8) 62%,#080a10 82%)}}
.t{{position:absolute;left:60px;right:30px;bottom:90px}}.r{{width:120px;height:10px;background:#E5202B;margin-bottom:26px}}h1{{font-weight:900;font-size:{s}px;line-height:1.18;letter-spacing:-1px;text-shadow:0 4px 18px rgba(0,0,0,.6)}}h1 b{{color:#FFD23F;font-weight:900}}</style>
<div class=a></div><div class=s></div><div class=t><div class=r></div><h1>{a}<br><b>{b}</b></h1></div>'''
t=os.path.abspath("_t.html"); open(t,"w").write(H)
with sync_playwright() as p:
  b_=p.chromium.launch(); g=b_.new_page(viewport={"width":1080,"height":1350}); g.goto("file://"+t); g.wait_for_timeout(600); g.screenshot(path=out,type="jpeg",quality=88); b_.close()
os.remove(t)

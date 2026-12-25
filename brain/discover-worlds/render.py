"""Draws scenes/<city>.js to site/discover/v3/art/<city>-day.webp and -night.webp and scenes/out.json (hot spots). Usage: render.py osaka kyoto ..."""
import sys,os,io,json
from playwright.sync_api import sync_playwright
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));O=os.path.join(H,'../../site/discover/v3/art');os.makedirs(O,exist_ok=True);J=os.path.join(H,'scenes/out.json');out=json.load(open(J)) if os.path.exists(J) else {}
F='<link href="https://fonts.googleapis.com/css2?family=Yusei+Magic&family=Shippori+Mincho:wght@600;800&family=Tilt+Neon&family=Unbounded:wght@600&display=block" rel="stylesheet">'
with sync_playwright() as q:
    b=q.chromium.launch();g=b.new_page(viewport={'width':1200,'height':640},device_scale_factor=1.7)
    for n in sys.argv[1:]:
        g.set_content('<meta charset=utf-8>'+F+'<style>body{margin:0;background:none}svg{display:block}</style><p style="position:absolute;opacity:0;font-family:Yusei Magic">大阪<b style="font-family:Shippori Mincho">京</b></p><div id=x></div>')
        g.add_script_tag(path=H+'/scenes/lib.js');g.add_script_tag(path=H+f'/scenes/{n}.js')
        w,h=g.evaluate(f'[S.{n}.w,S.{n}.h]');g.set_viewport_size({'width':w,'height':h})
        for i,t in enumerate(('day','night')):
            g.evaluate(f'document.querySelector("#x").innerHTML=`<svg width="${{S.{n}.w}}" height="${{S.{n}.h}}" viewBox="0 0 ${{S.{n}.w}} ${{S.{n}.h}}">`+DEF+S.{n}.art({i})+"</svg>"');g.evaluate('document.fonts.ready');g.wait_for_timeout(1500 if i==0 else 400)
            im=Image.open(io.BytesIO(g.screenshot(omit_background=True)));f=f'{O}/{n}-{t}.webp';im.save(f,quality=72,method=6,alpha_quality=80);print(n,t,im.size,os.path.getsize(f)//1024,'KB')
        out[n]=g.evaluate(f'({{w:S.{n}.w,h:S.{n}.h,hot:S.{n}.hot,live:S.{n}.live||"",crop:S.{n}.crop||{{}}}})')
    b.close()
json.dump(out,open(J,'w'),ensure_ascii=False)

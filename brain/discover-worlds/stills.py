# stills of the city drawings for the hotel main page -> site/discover/art/stay-<city>-0/1.webp. Run again when a scene changes, then make.py
import asyncio,http.server,threading,io,base64
from playwright.async_api import async_playwright
from PIL import Image,ImageChops
class Q(http.server.SimpleHTTPRequestHandler):
  def __init__(s,*a,**k): super().__init__(*a,directory='site',**k)
  def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8796),Q);threading.Thread(target=sv.serve_forever,daemon=True).start()
T=dict(tokyo=(3,3),osaka=(3.4,3),kyoto=(2.6,2.2),hokkaido=(3.2,2.4),fukuoka=(4,2.6),okinawa=(3.4,2.9))
async def m():
  async with async_playwright() as p:
    b=await p.webkit.launch()
    for c,t in T.items():
      g=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
      await g.route('**/*',lambda r:r.abort() if any(x in r.request.url for x in('googletagmanager','clarity','google-analytics')) else r.continue_())
      await g.goto(f'http://127.0.0.1:8796/discover/{c}/where-to-stay/');await g.wait_for_timeout(1000)
      for n in(0,1):
        await g.evaluate(f'__room({n},{t[n]})');await g.wait_for_timeout(50)
        i=Image.open(io.BytesIO(base64.b64decode((await g.evaluate("document.getElementById('rc').toDataURL()")).split(',')[1]))).convert('RGBA');o=Image.new('RGBA',i.size,'white');o.alpha_composite(i);o=o.convert('RGB');z=ImageChops.difference(o,Image.new('RGB',o.size,'white')).convert('L').point(lambda v:255 if v>14 else 0).getbbox();o=o.crop(z);o.thumbnail((680,470));s=min(680/o.width,470/o.height);o=o.resize((round(o.width*s),round(o.height*s)),Image.LANCZOS);f=Image.new('RGB',(700,490),'white');f.paste(o,((700-o.width)//2,(490-o.height)//2));f.save(f'site/discover/art/stay-{c}-{n}.webp',quality=86)
asyncio.run(m())

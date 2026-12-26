import json,re,sys,os
d=os.path.dirname(os.path.abspath(__file__))
spec=json.load(open(sys.argv[1])); sid=spec['id']; out=os.path.join(d,sid)
css=re.search(r'<style>(.*?)</style>',open(os.path.join(d,'ginza-food-halls','1.html')).read(),re.S).group(1)
n=len(spec['slides']); head=f"<html><head><meta charset=utf-8><style>{css}</style></head><body>"
foot=f"<div class=foot><span>{spec['foot']}</span><span class=brand>JAPAN BY STATION</span></div>"
for i,s in enumerate(spec['slides'],1):
  if i==1:
    b=(f"<div class=ph style=\"height:1000px;background-image:url({s['photo']});background-position:center\"></div><div class=fade style=\"height:1000px\"></div>"
       f"<div class=cred>{s['cred']}</div><div class=pg>1/{n}</div><div class=wrap><div style=\"margin-top:600px\"><span class=st>{s['sticker']}</span></div>"
       f"<h1 style=\"margin-top:26px;font-size:92px\">{s['h']}</h1><div class=sub style=\"margin-top:20px\">{s['sub']}</div><div class=swipe>Swipe for {n-1} more →</div>{foot}</div>")
  else:
    b=(f"<div class=ph style=\"height:820px;background-image:url({s['photo']});background-position:center\"></div><div class=fade style=\"height:820px\"></div>"
       f"<div class=cred>{s['cred']}</div><div class=pg>{i}/{n}</div><div class=wrap><h2 style=\"margin-top:600px\">{s['h']}</h2>"
       f"<div class=card><div class=body>{s['body']}</div><div class=lab>{s['lab']}</div></div>{foot}</div>")
  open(os.path.join(out,f'{i}.html'),'w').write(head+b+"</body></html>")
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  br=p.chromium.launch(); pg=br.new_page(viewport={'width':1000,'height':1500})
  for i in range(1,n+1):
    pg.goto('file://'+os.path.join(out,f'{i}.html')); pg.wait_for_timeout(500)
    pg.screenshot(path=os.path.join(out,f'{i}.jpg'),type='jpeg',quality=88)
  br.close()
print('ok',n)

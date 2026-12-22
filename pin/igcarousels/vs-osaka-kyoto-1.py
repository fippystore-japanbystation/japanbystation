# "Packed vs worth it" comparison carousel (Ling 22 Dec 12:22: "是时候开始这种对比的了"). Our own pairs + facts from our guides; Pexels photos our guides use.
import asyncio,os
from playwright.async_api import async_playwright
SRC='file:///home/claude/jbs-studio/pin/igcarousels/src/'
OUT='/home/claude/jbs-studio/pin/igcarousels/out/vs-osaka-kyoto-1';os.makedirs(OUT,exist_ok=True)
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:"Inter","Helvetica Neue",Arial,sans-serif;overflow:hidden;position:relative;color:#fff;background:#111}
.half{position:absolute;left:0;right:0;height:675px;background-size:cover;background-position:center}
.half:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.62) 0%,rgba(0,0,0,.05) 45%,rgba(0,0,0,.72) 100%)}
.t{top:0}.b{top:675px}
.tx{position:absolute;left:54px;right:54px;z-index:2}
.tag{display:inline-block;font-size:34px;font-weight:900;padding:10px 22px;border-radius:14px;letter-spacing:.5px}
.red{background:#E2382B}.grn{background:#1FA463}
.nm{font-size:66px;font-weight:900;line-height:1.02;letter-spacing:-1.5px;margin-top:14px;text-shadow:0 3px 14px rgba(0,0,0,.6)}
.ds{font-size:36px;font-weight:600;line-height:1.25;margin-top:10px;text-shadow:0 2px 10px rgba(0,0,0,.7)}
.mid{position:absolute;left:50%;top:675px;transform:translate(-50%,-50%);z-index:3;background:#FFD23F;color:#111;font-weight:900;font-size:40px;width:112px;height:112px;border-radius:50%;display:flex;align-items:center;justify-content:center;border:6px solid #111}
.n{position:absolute;right:40px;top:36px;z-index:3;font-size:26px;font-weight:800;background:rgba(0,0,0,.55);padding:8px 16px;border-radius:30px}
.wm{position:absolute;left:54px;bottom:26px;z-index:3;font-size:22px;font-weight:700;opacity:.85}
.full{position:absolute;inset:0;background-size:cover;background-position:center}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,.2) 35%,rgba(0,0,0,.92))}
'''
def pair(i,top,bot):
    (ti,tn,td),(bi,bn,bd)=top,bot
    return f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="half t" style="background-image:url({SRC}{ti}.jpg)"></div><div class="half b" style="background-image:url({SRC}{bi}.jpg)"></div>
<div class="n">{i}/4</div><div class="mid">VS</div>
<div class="tx" style="top:44px"><span class="tag red">👎 PACKED</span><div class="nm">{tn}</div><div class="ds">{td}</div></div>
<div class="tx" style="bottom:70px"><span class="tag grn">👍 WORTH IT</span><div class="nm">{bn}</div><div class="ds">{bd}</div></div>
<div class="wm">Japan by Station</div></body></html>'''
S=[]
S.append(f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="full" style="background-image:url({SRC}34729040.jpg)"></div><div class="sh"></div>
<div class="tx" style="bottom:90px"><div style="font-size:30px;font-weight:800;letter-spacing:3px;color:#FFD23F">OSAKA &amp; KYOTO EDITION</div>
<div style="font-size:128px;font-weight:900;line-height:.95;letter-spacing:-3px;margin-top:12px"><span style="color:#FF6B5E">Packed</span> vs <span style="color:#4BE08A">worth it</span></div>
<div style="font-size:40px;font-weight:600;margin-top:22px;line-height:1.25">4 famous spots, and where we'd go instead.</div>
<div style="display:inline-block;background:#FFD23F;color:#111;font-weight:900;font-size:32px;padding:14px 26px;border-radius:40px;margin-top:24px">Swipe →</div></div></body></html>''')
S.append(pair(1,('31851458','Dotonbori at night','Shoulder to shoulder, queues at every famous stall.'),('31337540','Tenma &amp; Tenjinbashisuji','2.6 km of covered shops, sushi plates from ¥100. One stop from Osaka Station.')))
S.append(pair(2,('33741316','Umeda’s big malls','Big, busy, mostly brands you already know.'),('35213031','Nakazakicho','Old houses turned into cafés, 12 minutes on foot from Osaka Station.')))
S.append(pair(3,('20751494','Fushimi Inari at midday','A slow line through the first gates.'),('40884563','Fushimi Inari at dawn','Same gates, almost empty. Free and open 24 hours.')))
S.append(pair(4,('35073294','Arashiyama bamboo grove','Busy from mid-morning, hard to get a clear photo.'),('31337546','Minoh Falls, Osaka','A forest walk to a waterfall, free to visit.')))
S.append(f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="full" style="background-image:url({SRC}31337540.jpg);filter:blur(10px) brightness(.4)"></div>
<div class="tx" style="top:150px;text-align:center"><div style="font-size:30px;font-weight:800;letter-spacing:3px;color:#FFD23F">WANT THE LOCAL SIDE OF OSAKA?</div>
<div style="font-size:108px;font-weight:900;line-height:1;letter-spacing:-2px;margin-top:26px">Comment <span style="color:#FFD23F">DM</span></div>
<div style="font-size:42px;font-weight:600;line-height:1.3;margin-top:28px">We'll send you our Osaka like-a-local guide:<br>markets, ferries and streets most visitors miss.</div>
<div style="margin-top:60px;font-size:36px;font-weight:700;line-height:1.5">📌 Save this for your trip<br>✈️ Send it to who you're going with</div>
<div style="margin-top:70px;font-size:30px;font-weight:800">Japan by Station</div></div></body></html>''')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(S,1):
            f=f'{OUT}/s{i}.html';open(f,'w').write(h);await pg.goto('file://'+f);await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{OUT}/{i:02d}.jpg',type='jpeg',quality=90)
        await b.close()
asyncio.run(main())

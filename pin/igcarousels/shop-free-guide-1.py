import asyncio,os
from playwright.async_api import async_playwright
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:"Inter","Helvetica Neue",Arial,sans-serif;overflow:hidden;position:relative;color:#fff;background:#111}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.15) 35%,rgba(0,0,0,.25) 55%,rgba(0,0,0,.85) 100%)}
.in{position:absolute;inset:0;padding:80px 76px;display:flex;flex-direction:column}
.lab{font-size:28px;font-weight:800;letter-spacing:3px;opacity:.95}
.big{font-size:118px;font-weight:900;line-height:1.0;letter-spacing:-2px;text-shadow:0 4px 30px rgba(0,0,0,.5)}
.y{color:#FFD23F}.r{color:#E8483B}
.sub{font-size:40px;font-weight:600;line-height:1.3;margin-top:28px;text-shadow:0 2px 16px rgba(0,0,0,.6)}
.cr{position:absolute;right:28px;bottom:22px;font-size:18px;opacity:.75}
.pg{position:absolute;left:76px;bottom:70px;font-size:26px;font-weight:700;opacity:.9}
.sw{display:inline-block;margin-top:40px;background:#FFD23F;color:#111;font-weight:900;font-size:36px;padding:18px 34px;border-radius:60px;align-self:flex-start}
.light{background:#FBF6EE;color:#1E1A17}.light .big{text-shadow:none}.light .in{justify-content:space-between}.light .lab{color:#E8483B}
.step{display:flex;gap:30px;align-items:flex-start}
.n{flex:0 0 92px;height:92px;border-radius:50%;background:#E8483B;color:#fff;font-size:50px;font-weight:900;display:flex;align-items:center;justify-content:center}
.st{font-size:50px;font-weight:700;line-height:1.28}.st small{display:block;font-size:34px;font-weight:500;color:#6b6158;margin-top:8px}
.box{background:#fff;border-radius:28px;padding:34px 40px;font-size:38px;line-height:1.35;color:#3b332c;box-shadow:0 6px 30px rgba(0,0,0,.08)}
.card{background:rgba(0,0,0,.55);border-radius:30px;padding:40px 44px;margin-top:auto;backdrop-filter:blur(6px)}
.card h2{font-size:64px;font-weight:900;line-height:1.05}.card p{font-size:36px;line-height:1.35;margin-top:18px;font-weight:500}
'''
def page(body,bg=None,cls='',credit=''):
    b=f'<div class="bg" style="background-image:url({bg})"></div><div class="sh"></div>' if bg else ''
    c=f'<div class="cr">{credit}</div>' if credit else ''
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">{b}<div class="in">{body}</div>{c}</body></html>'
S=[]
S.append(page('''<div class="lab">JAPAN BY STATION · SHOPPING</div>
<div style="margin-top:auto"><div class="big">FREE<br><span class="y">Downloadable</span><br>Shopping Guide</div>
<div class="sub">No email sign-up required. Where to shop in Tokyo and Osaka, how tax-free works, and a free list of 50 pieces worth buying.</div>
<div class="sw">Swipe →</div></div>''','ginza-lights.jpg',credit='Photo: Guilhem Vellut, CC BY 2.0, Wikimedia Commons'))
S.append(page('''<div class="lab">1 · TOKYO</div>
<div class="card"><h2>Ginza</h2><p>Brand flagships and department stores, a short walk apart. This is the 4-chome crossing, right in the middle of it.</p></div>''','ginza.jpg',credit='Photo: Ginza 4-chome, CC0, Wikimedia Commons'))
S.append(page('''<div class="lab">2 · OSAKA</div>
<div class="card"><h2>Midosuji + Shinsaibashi</h2><p>Midosuji is the avenue of luxury flagships. Right beside it, Shinsaibashi-suji is a covered shopping street, busy until late, with Daimaru department store on it.</p></div>''','shinsaibashi-day.jpg',credit='Photo: Shinsaibashisuji, CC0, Wikimedia Commons'))
S.append(page('''<div class="lab">3 · TAX-FREE, HOW IT WORKS</div>
<div class="big" style="font-size:84px;color:#1E1A17;margin-top:26px">Japan gives visitors the tax back</div>
<div class="step"><div class="n">1</div><div class="st">Spend ¥5,000 or more before tax<small>in one store, on the same day</small></div></div>
<div class="step"><div class="n">2</div><div class="st">Pay the full price<small>and show your passport</small></div></div>
<div class="step"><div class="n">3</div><div class="st">The 10% tax comes back<small>once customs confirms you took the goods out of Japan</small></div></div>
<div class="box">A refund service may keep a small fee. It's still about 9% back on what you pay.</div>''',cls='light'))
S.append(page('''<div class="lab">4 · CHECK BEFORE YOU BUY</div>
<div class="big" style="font-size:88px;color:#1E1A17;margin-top:26px">Not every big name is worth buying here</div>
<div class="sub" style="color:#3b332c;text-shadow:none;font-size:46px">Some brands cost more in Japan. So we checked 1,599 designer pieces, model code by model code, on the brands' own websites.</div>
<div class="sub" style="color:#3b332c;text-shadow:none;font-size:46px">Our free list only has the 50 pieces that clearly cost less here.</div>
<div class="box"><b style="color:#E8483B">Good news:</b> many of the pieces worth buying start from around $200, not just watches and big bags.</div>''',cls='light'))
S.append(page('''<div class="lab">JAPAN BY STATION · SHOPPING</div>
<div style="display:flex;gap:40px;align-items:center;margin-top:60px"><img src="free-cover.jpg" style="width:330px;border-radius:18px;box-shadow:0 10px 40px rgba(0,0,0,.6)">
<div><div class="big" style="font-size:86px">Get the <span class="y">free list of 50</span></div></div></div>
<div class="card"><h2>Comment <span class="y">DM</span></h2><p>We'll send you the free shopping guide. It downloads straight away, no email needed.</p></div>''','shinsaibashi-night.jpg',credit='Photo: Luke Ma, CC BY 2.0, Wikimedia Commons'))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(S,1):
            open(f's{i}.html','w').write(h)
            await pg.goto('file://'+os.path.abspath(f's{i}.html')); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'{i:02d}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())

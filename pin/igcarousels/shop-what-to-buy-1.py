import asyncio,os
from playwright.async_api import async_playwright
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:"Inter","Helvetica Neue",Arial,sans-serif;overflow:hidden;position:relative;color:#fff;background:#111}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.6) 0%,rgba(0,0,0,.2) 40%,rgba(0,0,0,.85) 100%)}
.in{position:absolute;inset:0;padding:80px 76px;display:flex;flex-direction:column}
.lab{font-size:28px;font-weight:800;letter-spacing:3px}
.big{font-size:112px;font-weight:900;line-height:1.0;letter-spacing:-2px;text-shadow:0 4px 30px rgba(0,0,0,.5)}
.y{color:#FFD23F}.r{color:#E8483B}
.sub{font-size:42px;font-weight:600;line-height:1.3;margin-top:30px}
.cr{position:absolute;right:28px;bottom:22px;font-size:18px;opacity:.75}
.fn{font-size:24px;color:#7a6f65;line-height:1.35}
.light{background:#FBF6EE;color:#1E1A17}.light .lab{color:#E8483B}.light .big{text-shadow:none}.light .in{justify-content:space-between}
.num{font-size:300px;font-weight:900;line-height:.9;letter-spacing:-10px;color:#E8483B}
.num small{font-size:70px;letter-spacing:0;color:#1E1A17;font-weight:800;margin-left:14px}
.cat{font-size:96px;font-weight:900;line-height:1;letter-spacing:-2px}
.why{font-size:46px;line-height:1.3;font-weight:600;color:#3b332c}
.box{background:#fff;border-radius:28px;padding:34px 40px;font-size:40px;line-height:1.35;color:#3b332c;box-shadow:0 6px 30px rgba(0,0,0,.08)}
.row{display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid #eadfd2;padding:22px 0;font-size:54px;font-weight:800}
.row b{color:#E8483B;font-size:64px}
.card{background:rgba(0,0,0,.55);border-radius:30px;padding:40px 44px;margin-top:auto}
.card h2{font-size:70px;font-weight:900;line-height:1.05}.card p{font-size:38px;line-height:1.35;margin-top:18px;font-weight:500}
'''
FN='<div class="fn">Typical saving = the middle piece in each category, Japan price vs the brand\'s own US website, 1,599 designer pieces, Dec 2026. Before the tax refund.</div>'
def page(body,bg=None,cls='',credit=''):
    b=f'<div class="bg" style="background-image:url({bg})"></div><div class="sh"></div>' if bg else ''
    c=f'<div class="cr">{credit}</div>' if credit else ''
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">{b}<div class="in">{body}</div>{c}</body></html>'
def cat(n,lab,name,pct,why,extra=''):
    return page(f'''<div class="lab">{n} · WORTH BUYING IN JAPAN</div>
<div><div class="cat">{name}</div><div class="num">{pct}%<small>less</small></div><div class="why" style="margin-top:20px">{why}</div>{extra}</div>
{FN}''',cls='light')
S=[]
S.append(page('''<div class="lab">JAPAN BY STATION · SHOPPING</div>
<div style="margin-top:auto"><div class="big">You'll buy these<br>in Japan <span class="y">anyway.</span></div>
<div class="sub">Here's what's really worth it, and how much less it costs there. Swipe →</div></div>''','midosuji.jpg',credit='Photo: Mr.ちゅらさん, CC BY 4.0, Wikimedia Commons'))
S.append(page('''<div class="lab">1 · THE #1 BUY</div>
<div><div class="cat">Clothes</div><div class="num">36%<small>less</small></div>
<div class="why" style="margin-top:20px">Clothes are what American visitors buy most in Japan. They're also where Japan saves you the most: the biggest drop of any category we checked (510 pieces).</div></div>
<div class="fn">Purchase survey: Hakuhodo 2025, 258 US visitors (clothing 48.4%, top item). Typical saving = the middle piece, Japan price vs the brand's own US website, Dec 2026, before the tax refund.</div>''',cls='light'))
S.append(cat(2,'','Watches',15,'182 watches checked. Every watch in our free list is over $1,000 less in Japan.'))
S.append(cat(3,'','Bags &amp; wallets',14,'Bags (315 pieces) and wallets (171) both come in about 14% less. On a $3,000 bag, that\'s around $420 back in your pocket.'))
S.append(cat(4,'','Shoes',13,'197 pairs checked. Designer sneakers and shoes come in about 13% less.'))
S.append(page('''<div class="lab">5 · THEN THE TAX COMES BACK</div>
<div class="big" style="font-size:96px;color:#1E1A17">The lower price is only half of it</div>
<div><div class="row"><span>Typical piece</span><b>16% less</b></div><div class="row"><span>Tax back for visitors</span><b>+ ~9%</b></div><div class="row" style="border:0"><span>Less in total</span><b>~24%</b></div></div>
<div class="box">Spend ¥5,000+ in one store on the same day, show your passport, and Japan's 10% tax comes back.</div>''',cls='light'))
S.append(page('''<div class="lab">6 · CHECK FIRST</div>
<div class="big" style="font-size:96px;color:#1E1A17">Not everything is a bargain</div>
<div class="why">Jewelry saves the least, only about 8%. And a few big luxury houses actually cost 3–9% more in Japan.</div>
<div class="box"><b class="r">That's why we checked piece by piece</b>, so you know before you queue.</div>''',cls='light'))
S.append(page('''<div class="lab">JAPAN BY STATION · SHOPPING</div>
<div style="display:flex;gap:40px;align-items:center;margin-top:50px"><img src="free-cover.jpg" style="width:330px;border-radius:18px;box-shadow:0 10px 40px rgba(0,0,0,.6)">
<div class="big" style="font-size:84px;background:rgba(0,0,0,.6);padding:24px 28px;border-radius:24px">50 pieces that cost <span class="y">less in Japan</span></div></div>
<div class="card"><h2>Comment <span class="y">DM</span></h2><p>We'll send you the free downloadable shopping guide. No email sign-up required.</p></div>''','shinsaibashi-gate.jpg',credit='Photo: Wing1990hk, CC BY 3.0, Wikimedia Commons'))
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

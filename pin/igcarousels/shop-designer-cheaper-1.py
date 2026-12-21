import asyncio,os,json
from playwright.async_api import async_playwright
D=json.load(open('/home/claude/jbs-studio/brain/shopping-items.json'));R=161.5
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:"Inter","Helvetica Neue",Arial,sans-serif;overflow:hidden;position:relative;color:#fff;background:#0d0e12}
.bg{position:absolute;inset:-40px;background-size:cover;background-position:center;filter:blur(14px) brightness(.45) saturate(1.2)}
.bgs{position:absolute;inset:0;background-size:cover;background-position:center}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35),rgba(0,0,0,.15) 40%,rgba(0,0,0,.9))}
.in{position:absolute;inset:0;padding:64px 64px 56px;display:flex;flex-direction:column}
.lab{font-size:24px;font-weight:800;letter-spacing:3px;color:#FFD23F}
h1{font-size:68px;font-weight:900;line-height:1.02;letter-spacing:-1.5px;margin:14px 0 26px}
.y{color:#FFD23F}.g{color:#4BE08A}.r{color:#FF6B5E}
.fn{margin-top:auto;font-size:19px;color:rgba(255,255,255,.6);line-height:1.35;padding-top:14px}
.cr{position:absolute;right:22px;bottom:14px;font-size:15px;color:rgba(255,255,255,.55)}
.bar{display:grid;grid-template-columns:330px 1fr 120px;align-items:center;gap:18px;padding:13px 0;border-bottom:1px solid rgba(255,255,255,.12)}
.bar .n{font-size:36px;font-weight:800}.bar .n small{display:block;font-size:20px;font-weight:500;color:rgba(255,255,255,.6)}
.bar .t{height:34px;background:rgba(255,255,255,.08);border-radius:18px;overflow:hidden}.bar .t i{display:block;height:100%;border-radius:18px;background:linear-gradient(90deg,#2fbf6c,#4BE08A)}
.bar .t i.neg{background:linear-gradient(90deg,#ff6b5e,#ff8a7d)}
.bar .p{font-size:40px;font-weight:900;text-align:right}
.bb{grid-template-columns:300px 1fr 110px;padding:9px 0}.bb .n{font-size:30px}.bb .p{font-size:32px}.bb .t{height:26px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.card{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);border-radius:24px;padding:22px 24px}
.card small{font-size:20px;font-weight:800;letter-spacing:1.5px;color:#FFD23F;text-transform:uppercase}
.card b{display:block;font-size:27px;font-weight:700;line-height:1.2;margin:6px 0 10px;min-height:64px}
.card .jp{font-size:24px;color:rgba(255,255,255,.75)}.card .sv{font-size:38px;font-weight:900;color:#4BE08A;margin-top:4px}
.chip{display:inline-block;background:#FFD23F;color:#111;font-weight:900;font-size:30px;padding:14px 26px;border-radius:40px;margin-top:18px}
.pill{display:inline-flex;gap:10px;align-items:center;background:rgba(0,0,0,.55);border:1px solid rgba(255,255,255,.2);border-radius:40px;padding:12px 22px;font-size:30px;font-weight:800;margin:6px 8px 0 0}
.step{display:flex;gap:22px;align-items:flex-start;padding:16px 0;border-bottom:1px solid rgba(255,255,255,.12)}
.step .k{flex:0 0 64px;height:64px;border-radius:50%;background:#FFD23F;color:#111;font-size:34px;font-weight:900;display:flex;align-items:center;justify-content:center}
.step .x{font-size:34px;font-weight:700;line-height:1.25}.step .x small{display:block;font-size:24px;font-weight:500;color:rgba(255,255,255,.7);margin-top:4px}
.big{background:rgba(75,224,138,.12);border:2px solid #4BE08A;border-radius:24px;padding:24px 28px;font-size:32px;line-height:1.35;margin-top:22px}
.big b{font-size:50px;color:#4BE08A;display:block}
.skip{display:flex;justify-content:space-between;align-items:center;padding:20px 0;border-bottom:1px solid rgba(255,255,255,.12);font-size:40px;font-weight:800}
.skip span:last-child{color:#FF6B5E;font-size:38px}
'''
FN='Typical = the middle piece. Japan price on each brand\'s Japan website vs its US website, Dec 2026, US$1 = ¥161.50. Before the tax refund.'
def page(body,bg,credit='',sharp=False,fn=FN):
    b=f'<div class="bgs" style="background-image:url({bg})"></div><div class="sh"></div>' if sharp else f'<div class="bg" style="background-image:url({bg})"></div>'
    f=f'<div class="fn">{fn}</div>' if fn else ''
    c=f'<div class="cr">{credit}</div>' if credit else ''
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{b}<div class="in">{body}{f}</div>{c}</body></html>'
S=[]
S.append(page('''<div class="lab">JAPAN BY STATION · SHOPPING</div>
<div style="margin-top:auto"><div style="font-size:104px;font-weight:900;line-height:.98;letter-spacing:-2.5px">Is designer really <span class="y">cheaper in Japan?</span></div>
<div style="font-size:38px;font-weight:600;margin-top:22px;line-height:1.3">We checked 1,599 pieces on the brands' own websites. Here's the answer, brand by brand.</div>
<div style="margin-top:22px"><span class="pill">👕 Clothing <span class="g">−36%</span></span><span class="pill">⌚ Watches <span class="g">−15%</span></span><span class="pill">👜 Bags <span class="g">−14%</span></span><span class="pill">💍 Jewelry <span class="g">−8%</span></span></div>
<div class="chip">Swipe for the full numbers →</div></div>''','ginza-lights.jpg','Photo: Guilhem Vellut, CC BY 2.0, Wikimedia Commons',sharp=True,fn=''))
cats=[('👕 Clothing',36,510),('⌚ Watches',15,182),('👜 Bags',14,315),('👛 Wallets',14,171),('🕶️ Accessories',14,109),('👟 Shoes',13,197),('💍 Jewelry',8,115)]
rows=''.join(f'<div class="bar"><div class="n">{n}<small>{c} pieces checked</small></div><div class="t"><i style="width:{p/40*100:.0f}%"></i></div><div class="p g">−{p}%</div></div>' for n,p,c in cats)
S.append(page(f'''<div class="lab">1 · BY CATEGORY</div><h1>Clothes save the most. <span class="y">Jewelry the least.</span></h1>{rows}
<div class="big"><b>+ ~9% back</b>The tax refund for visitors comes on top of every number here.</div>''','ginza.jpg'))
br=sorted(json.load(open('/home/claude/jbs-studio/brain/shopping-items.json'))['brands_typical_saving'].items(),key=lambda x:-x[1])
rows=''.join(f'<div class="bar bb"><div class="n">{b}</div><div class="t"><i class="{"neg" if p<0 else ""}" style="width:{abs(p)/50*100:.0f}%"></i></div><div class="p {"r" if p<0 else "g"}">{"+"+str(-p) if p<0 else "−"+str(p)}%</div></div>' for b,p in br)
S.append(page(f'''<div class="lab">2 · BRAND BY BRAND</div><h1>Typical saving in Japan. <span class="r">Red = costs more.</span></h1>{rows}''','midosuji.jpg'))
def cards(items):
    out=''
    for b,i,y,u in items:
        j=y/R;sv=u-j
        out+=f'<div class="card"><small>{b}</small><b>{i}</b><div class="jp">Japan price ≈ ${j:,.0f}</div><div class="sv">Save ${sv:,.0f} <span style="font-size:26px">({sv/u*100:.0f}%)</span></div></div>'
    return out
big=D['duel'][3:4]+D['duel'][2:3]+D['refund_examples'][0:1]+D['refund_examples'][2:3]+D['refund_examples'][1:2]+D['bigger'][1:2]+D['refund_examples'][3:4]+D['duel'][1:2]
S.append(page(f'''<div class="lab">3 · REAL PIECES WE CHECKED</div><h1>The big buys: <span class="y">$440 to $2,440 less</span></h1><div class="grid">{cards(big)}</div>''','shinsaibashi-night.jpg'))
low=D['low']+[D['duel'][0]]
low=[low[0],low[1],low[6],low[2],low[3],low[4]]
S.append(page(f'''<div class="lab">4 · UNDER $500 IN JAPAN</div><h1>Not just big bags: <span class="y">small buys save too</span></h1><div class="grid">{cards(low)}</div>''','shinsaibashi-gate.jpg'))
S.append(page('''<div class="lab">5 · THEN THE TAX COMES BACK</div><h1>Visitors get Japan's <span class="y">10% tax</span> back</h1>
<div class="step"><div class="k">1</div><div class="x">Spend ¥5,000+ before tax<small>in one store, on the same day</small></div></div>
<div class="step"><div class="k">2</div><div class="x">Pay the full price, show your passport<small>the price you pay includes the 10% tax</small></div></div>
<div class="step"><div class="k">3</div><div class="x">The tax comes back after you leave<small>once customs confirms the goods left Japan</small></div></div>
<div class="step" style="border:0"><div class="k">4</div><div class="x">A refund service may keep a small fee<small>so plan on a little under 9% back</small></div></div>
<div class="big"><b>$3,000 bag → about $270 back</b>On top of the lower Japan price. A typical piece: 16% less + ~9% back ≈ <b style="display:inline;font-size:32px">24% less</b> in total.</div>''','ginza.jpg',fn='Tax refund rules: japan-guide.com, checked Dec 2026. 10% tax is included in the price, so the refund is about 9% of what you pay.'))
S.append(page('''<div class="lab">6 · CHECK BEFORE YOU BUY</div><h1>These cost <span class="r">more</span> in Japan</h1>
<div class="skip"><span>Chanel</span><span>+3–9%</span></div>
<div class="skip"><span>Van Cleef &amp; Arpels</span><span>+4–7%</span></div>
<div class="skip"><span>Coach</span><span>pricier</span></div>
<div class="skip"><span>Tumi</span><span>pricier</span></div>
<div class="skip" style="border:0"><span>Popular Rolex models</span><span style="color:#FFD23F;font-size:30px">often not in store</span></div>
<div class="big" style="border-color:#FFD23F;background:rgba(255,210,63,.1)"><b style="color:#FFD23F">So check the piece, not the brand.</b>Same brand, different pieces: the saving can go from a few % to half off.</div>''','midosuji.jpg'))
S.append(page('''<div class="lab">JAPAN BY STATION · SHOPPING</div>
<div style="display:flex;gap:40px;align-items:center;margin-top:40px"><img src="free-cover.jpg" style="width:340px;border-radius:18px;box-shadow:0 10px 40px rgba(0,0,0,.7)">
<div><div style="font-size:78px;font-weight:900;line-height:1.02">Get the <span class="y">free list of 50</span></div><div style="font-size:32px;margin-top:16px;line-height:1.3">Brand, model code, Japan price and the saving for each piece.</div></div></div>
<div style="margin-top:auto;background:rgba(0,0,0,.6);border-radius:28px;padding:36px 40px"><div style="font-size:84px;font-weight:900">Comment <span class="y">DM</span></div>
<div style="font-size:36px;margin-top:10px;line-height:1.3">We'll send you the free downloadable shopping guide. No email sign-up required.</div></div>''','shinsaibashi-night.jpg','Photo: Luke Ma, CC BY 2.0, Wikimedia Commons',sharp=True,fn=''))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(S,1):
            open(f's{i}.html','w').write(h)
            await pg.goto('file://'+os.path.abspath(f's{i}.html')); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{i:02d}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())

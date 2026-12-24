import json,os,sys
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../brain/shopping-items.json')))['free_guide_50']
R=161.5
P={'ginza':('ginza.jpg','Photo: Ginza 4-chome, CC0, Wikimedia Commons'),
 'ginzal':('ginza-lights.jpg','Photo: Guilhem Vellut, CC BY 2.0, Wikimedia Commons'),
 'mido':('midosuji.jpg','Photo: Mr.ちゅらさん, CC BY 4.0, Wikimedia Commons'),
 'sday':('shinsaibashi-day.jpg','Photo: Shinsaibashisuji, CC0, Wikimedia Commons'),
 'sgate':('shinsaibashi-gate.jpg','Photo: Wing1990hk, CC BY 3.0, Wikimedia Commons'),
 'snight':('shinsaibashi-night.jpg','Photo: Luke Ma, CC BY 2.0, Wikimedia Commons')}
def find(brand,kw):
    for x in D:
        if x['brand']==brand and kw.lower() in x['item'].lower(): return x
    raise SystemExit('missing '+brand+kw)
CSS="""*{box-sizing:border-box;margin:0}body{width:1000px;height:1500px;font-family:'Inter','Helvetica Neue',Arial,sans-serif;background:#FFF7EC;color:#1d1915;overflow:hidden;position:relative}
.ph{position:absolute;left:0;right:0;top:0;background-size:cover}
.fade{position:absolute;left:0;right:0;top:0;background:linear-gradient(180deg,rgba(255,247,236,0) 45%,#FFF7EC 100%)}
.cred{position:absolute;right:14px;top:12px;font-size:14px;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.85);z-index:3}
.wrap{position:absolute;left:56px;right:56px;bottom:0;top:0;display:flex;flex-direction:column;z-index:2}
.st{align-self:flex-start;background:#FFD23F;color:#1d1915;font-weight:800;font-size:26px;padding:10px 20px;border-radius:12px;transform:rotate(-2deg);box-shadow:0 4px 0 rgba(0,0,0,.15);letter-spacing:.5px}
h1{font-size:100px;line-height:.98;font-weight:900;letter-spacing:-2px}
h2{font-size:80px;line-height:1.02;font-weight:900;letter-spacing:-1px}
.red{color:#E2382B}.sub{font-size:33px;line-height:1.35;color:#4A4037;font-weight:500}
.card{background:#fff;border-radius:28px;box-shadow:0 8px 26px rgba(80,50,20,.12);padding:34px 38px;margin-top:28px}
.b{font-size:25px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase;color:#9a6b3a}
.n{font-size:44px;font-weight:800;line-height:1.12;margin-top:6px}
.pr{display:flex;align-items:center;gap:14px;white-space:nowrap;margin-top:18px;font-size:35px;font-weight:700}
.us{color:#8b8178;text-decoration:line-through}.jp{color:#1d1915}
.sv{margin-left:auto;background:#E2382B;color:#fff;border-radius:999px;padding:10px 22px;font-size:33px;font-weight:800}
.foot{margin-top:auto;padding:0 0 30px;display:flex;justify-content:space-between;align-items:flex-end;gap:30px;font-size:19px;color:#6d6359;line-height:1.3}.foot span:first-child{max-width:640px}
.brand{font-weight:900;letter-spacing:2px;color:#1d1915;font-size:22px}
.btn{align-self:flex-start;background:#E2382B;color:#fff;font-weight:800;font-size:36px;padding:22px 36px;border-radius:18px;box-shadow:0 6px 0 #a92318}
.swipe{font-size:30px;font-weight:800;color:#E2382B;margin-top:22px}
.pg{position:absolute;left:56px;top:22px;z-index:3;background:rgba(0,0,0,.55);color:#fff;font-weight:700;font-size:22px;padding:6px 14px;border-radius:999px}
.tip{font-size:38px;line-height:1.42;font-weight:600;margin-top:8px}.tip b{color:#E2382B}
"""
NOTE="US vs Japan price on each brand's own website, Dec 2026. Japan price before the tax refund."
def head(photo,h,pg,tot):
    f,c=P[photo]
    return f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=ph style="height:{h}px;background-image:url(../../{f});background-position:center"></div><div class=fade style="height:{h}px"></div><div class=cred>{c}</div><div class=pg>{pg}/{tot}</div>'
def foot(note=True):
    return f'<div class=foot><span>{NOTE if note else "japanbystation.com/shopping-guide"}</span><span class=brand>JAPAN BY STATION</span></div></div></body></html>'
def cover(s,pg,tot):
    return head(s['photo'],1020,pg,tot)+f'<div class=wrap><div style="margin-top:800px"><span class=st>{s["sticker"]}</span></div><h1 style="margin-top:26px">{s["h"]}</h1><div class=sub style="margin-top:20px">{s["sub"]}</div><div class=swipe>Swipe →</div>'+foot(False)
def items(s,pg,tot):
    cards=''
    for b,kw,label in s['items']:
        x=find(b,kw); jp=round(x['jpy']/R)
        cards+=f'<div class=card><div class=b>{b}</div><div class=n>{label}</div><div class=pr><span class=us>US ${x["usd"]:,}</span><span>→</span><span class=jp>Japan ${jp:,}</span><span class=sv>−${x["save_usd"]:,} ({x["save_pct"]}%)</span></div></div>'
    return head(s['photo'],600,pg,tot)+f'<div class=wrap><h2 style="margin-top:450px">{s["h"]}</h2>{cards}'+foot()
def tips(s,pg,tot):
    t=''.join(f'<div class=tip><b>{i+1}</b>&nbsp; {x}</div>' for i,x in enumerate(s['tips']))
    return head(s['photo'],680,pg,tot)+f'<div class=wrap><h2 style="margin-top:520px">{s["h"]}</h2><div class=card style="margin-top:30px">{t}</div>'+foot(False)
def cta(s,pg,tot):
    return head(s['photo'],520,pg,tot)+f'''<div class=wrap><h2 style="margin-top:360px">{s["h"]}</h2><div class=sub style="margin-top:18px">{s["sub"]}</div>
<div style="display:flex;gap:26px;margin-top:34px;align-items:center"><img src="../../free-cover.jpg" style="width:250px;border-radius:16px;box-shadow:0 10px 30px rgba(0,0,0,.25)">
<div class=tip style="font-size:31px">✓ 50 pieces from about $200<br>✓ US price + Japan price<br>✓ The saving + model code<br>✓ Free, no email needed</div></div>
<div class=btn style="margin-top:40px">Get the free list →</div><div class=sub style="margin-top:16px;font-size:26px">japanbystation.com/shopping-guide</div>'''+foot(False)
F={'cover':cover,'items':items,'tips':tips,'cta':cta}
spec=json.load(open(sys.argv[1])); name=spec['id']; B=os.path.dirname(os.path.abspath(__file__)); os.makedirs(f'{B}/{name}',exist_ok=True)
for i,s in enumerate(spec['slides'],1):
    open(f'{B}/{name}/{i}.html','w').write(F[s['t']](s,i,len(spec['slides'])))
print(name,len(spec['slides']))

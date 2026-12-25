"""Share pictures 1200x630 -> site/discover/art/og-<city>.jpg and og-home.jpg. Run after render.py when a drawing or city name changes."""
import json,os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.abspath(__file__));A=os.path.abspath(R+'/../../site/discover/art');SC=json.load(open(R+'/scenes/out.json'))
F='https://fonts.googleapis.com/css2?family=Tilt+Neon&family=Shippori+Mincho:wght@600&family=Unbounded:wght@600&family=Josefin+Sans:wght@300&family=Yusei+Magic&family=Baloo+2:wght@700&family=Inter:wght@600&display=block'
C={'osaka':('Osaka','night',.63,'linear-gradient(#070716,#16113a 55%,#3b1650)','400 150px "Tilt Neon";color:#fff;text-shadow:0 0 6px #fff,0 0 20px #ff4f9a,0 0 50px #ff4f9a,0 0 110px #ff4f9a'),
'kyoto':('Kyoto','day',.44,'linear-gradient(#9fc0cc,#f6ead0 45%,#f0dcb0)','600 146px "Shippori Mincho";color:#2b2133'),
'tokyo':('Tokyo','night',.36,'linear-gradient(#150a48,#3f1a90 50%,#c2307f)','600 122px Unbounded;color:#fff;letter-spacing:-.05em;text-shadow:7px 7px 0 #ff4fa8'),
'hokkaido':('Hokkaido','day',.37,'linear-gradient(#b7d6ea,#e2eff7 60%,#f6fafc)','300 150px "Josefin Sans";color:#12304c;letter-spacing:-.03em'),
'fukuoka':('Fukuoka','night',.34,'#2a2636','400 138px "Yusei Magic";color:#fff'),
'okinawa':('Okinawa','day',.27,'linear-gradient(#4cc3ec,#b9f0f0 55%)','700 150px "Baloo 2";color:#fff;letter-spacing:-.02em')}
for _k,_v in list(C.items()): C[_k]=_v[:4]+(_v[4].replace('"',"'"),)
def scene(k,h,w,extra=''):
    n,t,at,sky,f=C[k];s=SC[k];W=s['w']*h/s['h'];x=min(0,max(w-W,w/2-W*at));return f'<div style="position:absolute;inset:0;background:{sky}"></div><img src="file://{A}/{k}-{t}.webp" style="position:absolute;bottom:0;left:{x}px;height:{h}px;width:{W}px;{extra}">'
with sync_playwright() as q:
    b=q.chromium.launch();g=b.new_page(viewport={'width':1200,'height':630});tmp='/tmp/og.html'
    def shot(body,out):
        open(tmp,'w').write(f'<meta charset=utf-8><link rel=stylesheet href="{F}"><style>body{{margin:0;width:1200px;height:630px;overflow:hidden;position:relative}}.u{{position:absolute;z-index:3;font:600 27px Inter;right:46px;top:46px;background:#fff;color:#17122e;border-radius:30px;padding:10px 24px}}</style>'+body);g.goto('file://'+tmp);g.evaluate('document.fonts.ready');g.wait_for_timeout(700);g.screenshot(path=f'{A}/{out}.jpg',type='jpeg',quality=84)
    for k,(n,t,at,sky,f) in C.items(): shot(scene(k,{'okinawa':590,'fukuoka':452}.get(k,520),1200)+f'<div style="position:absolute;z-index:3;left:50px;top:26px;line-height:1.1;font:{f}">{n}</div><div class=u>japanbystation.com</div>','og-'+k)
    ks=list(C);cells=''.join(f'<div style="position:absolute;left:{i%3*400}px;top:{i//3*315}px;width:396px;height:311px;overflow:hidden">'+scene(k,236 if k=='fukuoka' else 300,396)+f'<div style="position:absolute;z-index:3;left:18px;top:10px;font:{f};font-size:54px;line-height:1.1">{n}</div></div>' for i,(k,(n,t,at,sky,f)) in enumerate(C.items()))
    shot('<style>body{background:#0b0a1a}</style>'+cells,'og-home')
    b.close()

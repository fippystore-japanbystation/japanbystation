import asyncio
from playwright.async_api import async_playwright
V={
"us":dict(g="radial-gradient(circle at 12% 8%,#FF9A3C 0%,transparent 48%),radial-gradient(circle at 0% 100%,#C4125A 0%,transparent 55%),linear-gradient(125deg,#FF5A2A,#F0301F 55%,#FF7A1F)",bg3="radial-gradient(circle at 32% 25%,#FFF07A,#FFC918 48%,#FF8A00 100%)",ng="linear-gradient(180deg,#FFF6A8,#FFD21F 55%,#FFB000)",bg="#FF4A2B",bg2="#FF7A3D",blob="#FFD21F",ink="#fff",num="#FFE14A",pill="#fff",pillc="#E22F12",strip="#1B1464",ed="US EDITION",case="mint",save="$74",brands="78",cmp="Japan vs US price"),
"asia":dict(g="radial-gradient(circle at 15% 5%,#FFF27A 0%,transparent 50%),radial-gradient(circle at 0% 100%,#FF7A00 0%,transparent 58%),linear-gradient(125deg,#FFD91F,#FFB800 60%,#FF9500)",bg3="radial-gradient(circle at 32% 25%,#9BEBFF,#2FC0F7 45%,#1467E0 100%)",ng="linear-gradient(180deg,#FF4A3D,#E8112D 50%,#B3063F)",bg="#FFC800",bg2="#FFDE3B",blob="#2FC4F5",ink="#1B1464",num="#E8112D",pill="#1B1464",pillc="#fff",strip="#1B1464",ed="ASIA EDITION",case="blue",save="S$145",brands="50",cmp="Japan vs Singapore price"),
}
def html(v,sq):
  W,H=(1200,1200) if sq else (1280,720)
  if sq:
    case="right:%dpx;top:%dpx;height:%dpx"%((-70,-70,1130) if v["case"]=="mint" else (-20,-60,1180))
    css=f""".case{{{case}}}.pack{{left:30px;bottom:20px;width:570px}}.wal{{left:530px;bottom:30px;width:330px;transform:rotate(-8deg)}}
    .blob{{width:1150px;height:1150px;right:-420px;top:60px}}.txt{{left:55px;top:45px}}.n{{font-size:300px}}.t,.c{{font-size:80px}}
    .st{{right:40px;bottom:40px;width:300px;height:300px}}.st b{{font-size:88px}}.st i{{font-size:32px}}.bar{{display:none!important}}.ed{{font-size:46px;padding:12px 32px}}.logo{{display:none}}"""
  else:
    case="right:%dpx;top:%dpx;height:680px"%((285,-60) if v["case"]=="mint" else (250,-55))
    css=f""".case{{{case}}}.pack{{right:-45px;bottom:78px;width:430px}}.wal{{right:415px;bottom:84px;width:225px;transform:rotate(-8deg)}}
    .blob{{width:760px;height:760px;right:-130px;top:-40px}}.txt{{left:52px;top:34px}}.n{{font-size:232px}}.t{{font-size:66px}}.c{{font-size:66px}}
    .st{{right:28px;top:28px;width:200px;height:200px}}.st b{{font-size:60px}}.st i{{font-size:21px}}.bar{{height:74px;font-size:27px}}.ed{{font-size:30px;padding:8px 22px}}.logo{{left:330px;top:34px;width:92px}}"""
  tl="Travel Gear" if sq else "Travel Gear<br>&amp; Accessories"
  return W,H,f"""<style>*{{margin:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:{v['g']};font-family:Poppins;color:{v['ink']}}}
  body>*{{position:absolute}}.blob{{border-radius:50%;background:{v['bg3']};box-shadow:0 0 90px rgba(255,255,255,.28),inset -30px -40px 90px rgba(60,0,60,.18);overflow:hidden}}
  .blob::after{{content:"";position:absolute;inset:0;background:radial-gradient(circle,rgba(255,255,255,.75) 27%,transparent 30%) 0 0/20px 20px;-webkit-mask:linear-gradient(200deg,#000,transparent 52%);opacity:.6}}
  .rays{{inset:-60%;background:repeating-conic-gradient(from 4deg at 62% 52%,rgba(255,255,255,.17) 0 7deg,transparent 7deg 15deg);-webkit-mask:radial-gradient(circle at 62% 52%,#000 12%,transparent 62%)}}
  .dots{{left:0;bottom:0;width:62%;height:62%;background:radial-gradient(circle,rgba(90,0,50,.55) 30%,transparent 33%) 0 0/17px 17px;-webkit-mask:linear-gradient(35deg,#000,transparent 55%);opacity:.38}}
  .grain{{inset:0;pointer-events:none}}img.o{{filter:drop-shadow(0 22px 22px rgba(30,0,30,.33))}}
  .ed{{display:inline-block;background:{v['pill']};color:{v['pillc']};font-weight:700;border-radius:99px;letter-spacing:1px}}
  .n{{background:{v['ng']};-webkit-background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 5px 0 rgba(70,0,40,.28));font-family:Anton;line-height:1.02;color:{v['num']};margin-top:6px;letter-spacing:2px}}.t,.c{{font-family:'Archivo Black';line-height:1.04;letter-spacing:-1px}}
  .c{{margin-top:8px;color:{v['num']}}}
  .st{{border-radius:50%;background:radial-gradient(circle at 35% 25%,#fff 45%,#FFE9C9);color:#1B1464;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(8deg);box-shadow:0 12px 24px rgba(30,0,30,.28);text-align:center}}
  .st b{{font-family:Anton;color:#E8112D;line-height:1.15;font-weight:400}}.st i{{font-style:normal;font-weight:700;line-height:1.15}}
  .bar{{left:0;right:0;bottom:0;background:linear-gradient(90deg,#120E4A,#3A1C8C 55%,#1B1464);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:space-around;padding:0 30px;white-space:nowrap}}.bar em{{font-style:normal;color:#FFE14A}}
  {css}</style><div class=rays></div><div class=dots></div><div class=blob></div><svg class=grain width=100% height=100% style="mix-blend-mode:soft-light;opacity:.35"><filter id=b><feTurbulence type=fractalNoise baseFrequency=".012 .02" numOctaves=4 seed=4 /><feColorMatrix type=saturate values=0 /><feComponentTransfer><feFuncR type=linear slope=2.4 intercept=-.92 /><feFuncG type=linear slope=2.4 intercept=-.92 /><feFuncB type=linear slope=2.4 intercept=-.92 /><feFuncA type=linear slope=0 intercept=1 /></feComponentTransfer></filter><rect width=100% height=100% filter="url(#b)"/></svg><svg class=grain width=100% height=100% style="mix-blend-mode:soft-light;opacity:.55"><filter id=a><feTurbulence type=fractalNoise baseFrequency=".75" numOctaves=3 seed=4 /><feColorMatrix type=saturate values=0 /><feComponentTransfer><feFuncR type=linear slope=2.4 intercept=-.92 /><feFuncG type=linear slope=2.4 intercept=-.92 /><feFuncB type=linear slope=2.4 intercept=-.92 /><feFuncA type=linear slope=0 intercept=1 /></feComponentTransfer></filter><rect width=100% height=100% filter="url(#a)"/></svg><img class="o case" src="c_{v['case']}.png"><img class="o pack" src="c_pack.png"><img class="o wal" src="c_wallet.png">
  <div class=txt><span class=ed>{v['ed']}</span><div class=n>999</div><div class=t>{tl}</div><div class=c>Cheaper<br>in Japan</div></div>
  <img class=logo src="logo-mark.png"><div class=st><i>Typical piece<br>saves you</i><b>{v['save']}</b></div>
  <div class=bar><span><em>{v['brands']}</em> brands</span><span>{v['cmp']}</span>{'' if sq else '<span>Model codes</span><span>Tokyo &amp; Osaka stores</span>'}</div>"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for k,v in V.items():
      for sq in (0,1):
        W,H,h=html(v,sq);f=f"{k}{sq}.html";open(f,"w").write("<!doctype html><meta charset=utf-8>"+h)
        g=await b.new_page(viewport={"width":W,"height":H},device_scale_factor=1 if sq else 1.5)
        await g.goto(f"file:///home/claude/gc/{f}");await g.evaluate("document.fonts.ready")
        await g.screenshot(path=f"travel-gear-{k}-{'thumb' if sq else 'cover'}-v2.jpg",type="jpeg",quality=93)
    await b.close()
asyncio.run(main())

import json,html
e=html.escape
SH=[('lux','Luxury','高級ブランド','Bags, watches, shoes, clothing and jewellery','/shopping-guide/branded-luxury/img/ginza.jpg','50% 38%',{
 'us':('branded-luxury','1,599','38','$237','50','US$19',161.5,'$',[["Louis Vuitton","6 Key Holder",45100,355],["Gucci","GG Marmont Card Case",49500,370],["Issey Miyake","Bao Bao Hexagon Backpack",143000,1695]]),
 'asia':('branded-luxury-asia','1,565','38','S$282','50','S$24.90',124.07,'S$',[["Louis Vuitton","6 Key Holder",45100,505],["Gucci","Ophidia Small Tote",313500,2970],["Bao Bao Issey Miyake","Prism Matte-2 Tote",48400,525]])}),
('gear','Travel Gear','旅行用品','Luggage, backpacks, shoes, jackets, wallets and sunglasses','/shopping-guide/travel-gear-accessories/img/midosuji.jpg','40% 50%',{
 'us':('travel-gear-accessories','999','78','$74','40','US$17.90',161.5,'$',[["Patagonia","Nano Puff Packable Jacket",33550,239],["ZERO HALLIBURTON","Heritage Carry-on 34L",192500,1345],["Snow Peak","OT Duffel Bag 90",41030,399.95]]),
 'asia':('travel-gear-accessories-asia','999','50','S$145','40','S$22.90',124.32,'S$',[["Salomon","Aerotrek 40 Backpack",24200,369],["Patagonia","Black Hole Carry-On 34L",51700,569],["On","Men's Cloud 6",19800,249]])})]
def panel(ed,v,name):
    slug,n,br,sv,fr,pr,R,c,it=v; home='US' if ed=='us' else 'Singapore'
    tags=''.join(f'''<button class="tag" type="button" aria-pressed="false" data-save="{round(h-y/R)}" style="--r:{r}deg"><span class="in"><span class="f"><small>{e(b)}</small><b>{e(t)}</b><i>{home} price</i><strong>{c}{round(h):,}</strong></span><span class="k"><small>{e(b)}</small><b>{e(t)}</b><i>Japan price</i><strong class="nj">{c}{round(y/R):,}</strong><em>{c}{round(h-y/R):,} less</em></span></span></button>''' for (b,t,y,h),r in zip(it,(-2.5,1.5,-1)))
    gid={'branded-luxury':'us','branded-luxury-asia':'asia','travel-gear-accessories':'gear','travel-gear-accessories-asia':'gear-asia'}[slug]
    return f'''<div class="pn" data-ed="{ed}" data-c="{c}">
<p class="ln"><b class="num" data-n="{n.replace(',','')}">{n}</b> pieces cheaper in Japan, from {br} brands. Typical saving {sv} a piece.</p>
<div class="tags">{tags}</div>
<p class="sum" aria-live="polite">Tap a tag to see the Japan price.</p>
<div class="bt"><a class="nb solid" href="/shopping-guide/{slug}/#free" data-g="{gid}" data-w="free">Get {fr} free, no email</a><a class="nb" href="/shopping-guide/{slug}/" data-g="{gid}" data-w="open">See the full guide, {pr}</a></div></div>'''
enter=lambda v,ed,t:f'<a class="ent pn" data-ed="{ed}" href="/shopping-guide/{v[0]}/" data-g="{v[0]}" data-w="enter" aria-label="Enter the {t} shop"><span>Step inside ›</span></a>'
shops=''.join(f'''<section class="shop {k}" aria-labelledby="h-{k}"><div class="awn"><h2 class="neon" id="h-{k}">{t}</h2><span class="jp neon2" lang="ja" aria-hidden="true">{jp}</span></div>
<div class="win"><div class="pic" style="background-image:url({im});background-position:{pos}">{enter(E['us'],'us',t)}{enter(E['asia'],'asia',t)}</div><div class="body"><p class="what">{d}, with the Tokyo and Osaka stores.</p>{panel('us',E['us'],t)}{panel('asia',E['asia'],t)}</div><div class="shut" aria-hidden="true"></div></div></section>''' for k,t,jp,d,im,pos,E in SH)
P=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Japan Shopping Guides: What's Cheaper in Japan | Japan by Station</title>
<meta name="description" content="What's really cheaper in Japan, checked piece by piece against US and Singapore prices. Free lists, no email.">
<link rel="canonical" href="https://japanbystation.com/shopping-guide/">
<meta property="og:type" content="website"><meta property="og:url" content="https://japanbystation.com/shopping-guide/"><meta property="og:title" content="Japan Shopping Guides | Japan by Station"><meta property="og:description" content="What's really cheaper in Japan, checked piece by piece. Free lists, no email."><meta property="og:image" content="https://japanbystation.com/shopping-guide/branded-luxury/img/ginza.jpg">
<link rel="icon" type="image/png" href="/shopping-guide/branded-luxury/img/favicon.png"><meta name="theme-color" content="#0a0a16">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Tilt+Neon&family=Inter:wght@400;500;600;700&family=Zen+Maru+Gothic:wght@500&display=swap" rel="stylesheet">
<style>
@view-transition{{navigation:auto}}
:root{{color-scheme:dark;--bg:#0a0a16;--wall:#12122a;--ink:#f4f1ff;--soft:#b9b5d6;--pink:#ff4f9a;--cyan:#3fe0ff;--amber:#ffb649;--line:#2b2a4d}}
*{{box-sizing:border-box}}html{{background:var(--bg)}}body{{margin:0;color:var(--ink);font:17px/1.5 Inter,system-ui,sans-serif;overflow-x:clip}}
a{{color:inherit}}.wrap{{max-width:1080px;margin:0 auto;padding:0 20px}}
nav{{position:absolute;inset:0 0 auto;z-index:4}}nav .wrap{{display:flex;justify-content:space-between;align-items:center;min-height:64px}}nav a{{text-decoration:none;font-weight:600;font-size:15px;display:inline-flex;align-items:center;min-height:44px}}nav .r a{{margin-left:18px;color:var(--soft)}}
.hero{{position:relative;min-height:min(92svh,820px);display:flex;flex-direction:column;justify-content:center;overflow:hidden;padding:84px 0 40px}}
.hero .bgp{{position:absolute;inset:-3%;background:url(/shopping-guide/branded-luxury/img/shinsaibashi-gate.jpg) 50% 12%/cover;filter:brightness(.58) saturate(1.35) blur(1.5px)}}
.hero:after{{content:"";position:absolute;inset:0;background:radial-gradient(60% 46% at 50% 44%,rgba(255,79,154,.2),transparent 70%),linear-gradient(180deg,rgba(10,10,22,.35),transparent 35%,var(--bg) 97%)}}
#rain{{position:absolute;inset:0;width:100%;height:100%;z-index:1;pointer-events:none}}
.hero .wrap{{position:relative;z-index:2;width:100%;text-align:center}}
.sign{{position:relative;display:inline-block;padding:38px clamp(14px,5vw,64px) 34px;border-radius:26px;border:3px solid var(--cyan);box-shadow:0 0 10px var(--cyan),0 0 40px rgba(63,224,255,.45),inset 0 0 26px rgba(63,224,255,.22);background:rgba(8,8,20,.68)}}
.sign h1{{font:400 clamp(62px,17.5vw,124px)/.98 "Tilt Neon",Inter,sans-serif;margin:0;color:#fff}}
.sign h1 span{{display:block}}.sign h1 i{{font-style:normal}}
.l1{{--c:var(--pink)}}.l2{{--c:var(--amber);font-size:.6em;margin-top:.14em}}
.neon,.l1 i,.l2 i{{color:#fff;text-shadow:0 0 .04em #fff,0 0 .12em var(--c),0 0 .32em var(--c),0 0 .8em var(--c)}}
.off i{{color:#3c3956;text-shadow:none}}
.tf{{position:absolute;right:-10px;top:-26px;font:500 21px/1 "Zen Maru Gothic",sans-serif;color:#fff;background:#0a0a16;border:2px solid var(--amber);border-radius:10px;padding:8px 12px;text-shadow:0 0 10px var(--amber);box-shadow:0 0 14px rgba(255,182,73,.7);transform:rotate(5deg)}}
.lead{{max-width:32em;margin:28px auto 20px;color:#e3e0f5;font-size:clamp(17px,2vw,19px)}}
.sw{{display:inline-flex;border:1.5px solid #5a578c;border-radius:40px;padding:5px;background:rgba(8,8,20,.7)}}.sw button{{all:unset;box-sizing:border-box;cursor:pointer;min-height:46px;padding:0 20px;border-radius:30px;font-weight:600;font-size:16px;color:var(--soft);display:inline-flex;align-items:center;transition:background .25s,color .25s,box-shadow .25s}}
.sw button[aria-pressed=true]{{background:var(--pink);color:#1b0010;box-shadow:0 0 18px rgba(255,79,154,.8)}}.ask{{margin:0 0 10px;font-weight:600}}
button:focus-visible,a:focus-visible{{outline:3px solid #fff;outline-offset:3px}}
main{{position:relative;padding:10px 0 60px}}.shop{{--c:var(--pink);margin:56px 0 0}}.shop.gear{{--c:var(--cyan)}}
.awn{{display:flex;align-items:flex-end;justify-content:space-between;gap:14px;padding:0 6px 14px}}.awn h2{{font:400 clamp(44px,9vw,84px)/1 "Tilt Neon",Inter,sans-serif;margin:0}}
.neon2{{font:500 clamp(17px,3vw,24px) "Zen Maru Gothic",sans-serif;color:#fff;text-shadow:0 0 8px var(--c),0 0 20px var(--c);padding-bottom:8px;white-space:nowrap}}
.js .shop:not(.on) .neon,.js .shop:not(.on) .neon2{{color:#45425f;text-shadow:none}}.js .shop.on .neon{{animation:fl 1s steps(1) both}}
@keyframes fl{{0%,22%,34%{{color:#45425f;text-shadow:none}}14%,28%,42%{{color:#fff}}}}
.win{{position:relative;overflow:hidden;border-radius:18px;border:2px solid var(--c);background:var(--wall);box-shadow:0 0 12px color-mix(in srgb,var(--c) 70%,transparent),0 0 60px color-mix(in srgb,var(--c) 26%,transparent)}}
.js .shop:not(.on) .win{{border-color:#35335a;box-shadow:none}}.win{{transition:border-color .5s .3s,box-shadow .8s .3s}}
.pic{{height:clamp(190px,30vw,320px);background-size:cover;-webkit-mask:linear-gradient(#000 55%,transparent);mask:linear-gradient(#000 55%,transparent)}}
.pic{{position:relative}}.ent{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-decoration:none;margin:0!important}}.ent span{{font:400 clamp(24px,4vw,34px)/1 "Tilt Neon",Inter,sans-serif;color:#fff;padding:15px 26px 14px;border-radius:32px;border:2px solid var(--c);background:rgba(8,8,20,.72);box-shadow:0 0 18px color-mix(in srgb,var(--c) 70%,transparent);text-shadow:0 0 10px var(--c);transition:background .25s,color .25s}}.ent:hover span{{background:var(--c);color:#12040c;text-shadow:none}}
.body{{padding:0 clamp(18px,4vw,40px) 34px;margin-top:-22px;position:relative}}.what{{color:#d3cfea;margin:0 0 18px}}
.ln{{font-size:clamp(18px,2.3vw,22px);line-height:1.4;margin:0 0 24px;max-width:36em}}.num{{font:400 clamp(50px,9vw,78px)/1 "Tilt Neon",Inter,sans-serif;display:block;color:#fff;text-shadow:0 0 .05em #fff,0 0 .2em var(--c),0 0 .6em var(--c);font-variant-numeric:tabular-nums}}
.js[data-ed=us] [data-ed=asia].pn,.js[data-ed=asia] [data-ed=us].pn{{display:none}}.pn+.pn{{margin-top:44px}}.js .pn+.pn{{margin-top:0}}
.tags{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;padding-top:16px;border-top:3px solid #4a4873}}
.tag{{all:unset;box-sizing:border-box;cursor:pointer;perspective:900px;transform-origin:50% -16px;transform:rotate(var(--r));position:relative;transition:transform .3s}}.tag:before{{content:"";position:absolute;left:50%;top:-16px;height:28px;border-left:2px solid #6b689a}}
.tag:hover{{transform:rotate(0)}}.tag:focus-visible{{outline:3px solid #fff;outline-offset:4px;border-radius:14px}}
.in{{display:grid;transform-style:preserve-3d;transition:transform .65s cubic-bezier(.3,.8,.2,1)}}.tag[aria-pressed=true] .in{{transform:rotateY(180deg)}}
.f,.k{{grid-area:1/1;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:14px;padding:24px 16px 16px;display:flex;flex-direction:column;gap:2px;min-height:196px}}
.f{{background:#f4eedd;color:#1d1830}}.f:before,.k:before{{content:"";position:absolute;left:50%;top:9px;width:11px;height:11px;margin-left:-6px;border-radius:50%;background:var(--wall)}}
.k{{transform:rotateY(180deg);background:#0b0b1c;border:2px solid var(--c);box-shadow:inset 0 0 22px color-mix(in srgb,var(--c) 30%,transparent)}}
.f small,.k small{{font-size:14px;opacity:.78}}.f b,.k b{{font-size:16px;line-height:1.25;font-weight:600}}.f i,.k i{{font-style:normal;font-size:14px;margin-top:auto;padding-top:10px;opacity:.78}}
.f strong{{font-size:30px;line-height:1.1}}.nj{{font:400 36px/1.1 "Tilt Neon",Inter,sans-serif;color:#fff;text-shadow:0 0 2px #fff,0 0 9px var(--c),0 0 24px var(--c)}}.k em{{font-style:normal;font-weight:600;font-size:15px;color:var(--amber)}}
.sum{{min-height:30px;margin:20px 0 22px;color:var(--soft)}}.sum b{{font:400 27px "Tilt Neon",Inter,sans-serif;color:#fff;text-shadow:0 0 9px var(--amber),0 0 22px var(--amber);font-weight:400}}
.bt{{display:flex;flex-wrap:wrap;gap:12px}}.nb{{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:0 24px;border-radius:32px;border:2px solid var(--c);text-decoration:none;font-weight:600;transition:box-shadow .25s,background .25s}}
.nb:hover{{box-shadow:0 0 22px var(--c)}}.solid{{background:var(--c);color:#12040c;box-shadow:0 0 20px color-mix(in srgb,var(--c) 55%,transparent)}}
.shut{{position:absolute;inset:0;background:repeating-linear-gradient(180deg,#2a2947 0 14px,#1c1b35 14px 17px,#343257 17px 19px);transform:translateY(-101%);z-index:3;border-bottom:8px solid #48466f;pointer-events:none}}.js .shop:not(.on) .shut{{transform:none}}.js .shut{{transition:transform 1.15s cubic-bezier(.6,0,.2,1) .25s}}
footer{{border-top:1px solid var(--line);padding:26px 0 44px;font-size:14px;color:var(--soft)}}footer p{{margin:0 0 6px}}
@media(max-width:700px){{.tags{{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin-inline:-18px;padding:18px 18px 8px;border-top:0;scrollbar-width:none}}.tags::-webkit-scrollbar{{display:none}}.tag{{flex:0 0 68%;scroll-snap-align:center}}.nb{{width:100%}}.tf{{right:-6px;font-size:18px}}.sw button{{padding:0 16px}}}}
@media(prefers-reduced-motion:reduce){{*,*:before,*:after{{animation:none!important;transition:none!important}}#rain{{display:none}}}}
</style></head><body>
<nav><div class="wrap"><a href="/">Japan by Station</a><span class="r"><a href="/discover/">Discover</a><a href="/guides.html">All guides</a></span></div></nav>
<header class="hero"><div class="bgp"></div><canvas id="rain" aria-hidden="true"></canvas><div class="wrap">
<div class="sign"><span class="tf" lang="ja" aria-hidden="true">免税</span><h1 aria-label="Japan Shopping Guides"><span class="l1" aria-hidden="true">JAPAN</span><span class="l2" aria-hidden="true">Shopping Guides</span></h1></div>
<p class="lead">What's really cheaper in Japan, checked piece by piece on official websites. Every guide starts with a free list.</p>
<p class="ask" id="ask">Compare Japan with prices in</p><div class="sw" role="group" aria-labelledby="ask"><button type="button" data-e="us" aria-pressed="true">the US</button><button type="button" data-e="asia" aria-pressed="false">Singapore</button></div>
</div></header>
<main><div class="wrap">{shops}</div></main>
<footer><div class="wrap"><p>Japan by Station is independent of the brands shown. Prices were read in December 2026, before any tax refund. Prices change; check the store before you buy.</p><p>Photos, from Wikimedia Commons: Shinsaibashisuji Gate by Wing1990hk (CC BY 3.0); Midosuji light-up by Mr.ちゅらさん (CC BY 4.0, cropped). Ginza 4-chome crossing (CC0). © 2026 Japan by Station</p></div></footer>
<script>
(()=>{{const d=document,h=d.documentElement,$=(s,r=d)=>[...r.querySelectorAll(s)],RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const ev=(n,p)=>{{try{{gtag('event',n,{{...p,v:2,transport_type:'beacon'}})}}catch(e){{}}}};
h.classList.add('js');let ed='us';try{{if(/^Asia\\//.test(Intl.DateTimeFormat().resolvedOptions().timeZone))ed='asia'}}catch(e){{}}try{{ed=localStorage.getItem('shopEd')||ed}}catch(e){{}}
const count=el=>{{const n=+el.dataset.n,t0=performance.now();if(RM){{el.textContent=n.toLocaleString('en-US');return}}const f=t=>{{const k=Math.min(1,(t-t0)/1300);el.textContent=Math.round(n*(1-Math.pow(1-k,3))).toLocaleString('en-US');if(k<1)requestAnimationFrame(f)}};requestAnimationFrame(f)}};
const set=(x,u)=>{{ed=x;h.dataset.ed=x;$('.sw button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.e===x));if(u){{try{{localStorage.setItem('shopEd',x)}}catch(e){{}}ev('shop_edition_switch',{{to:x}});$('.shop.on .pn[data-ed='+x+'] .num').forEach(count)}}}};set(ed);
$('.sw button').forEach(b=>b.onclick=()=>set(b.dataset.e,1));
/* neon letters switch on one by one */
$('.l1,.l2').forEach((l,j)=>{{l.innerHTML=[...l.textContent].map(c=>c===' '?' ':'<i>'+c+'</i>').join('');if(RM)return;const L=$('i',l);L.forEach(i=>{{i.style.color='#3c3956';i.style.textShadow='none'}});const on=i=>{{i.style.color='';i.style.textShadow=''}},off=i=>{{i.style.color='#3c3956';i.style.textShadow='none'}};
L.forEach((i,k)=>{{const t=250+j*480+k*70+Math.random()*120;setTimeout(()=>on(i),t);setTimeout(()=>off(i),t+60);setTimeout(()=>on(i),t+150)}});
if(!j)setInterval(()=>{{const i=L[3];off(i);setTimeout(()=>on(i),70);setTimeout(()=>off(i),130);setTimeout(()=>on(i),210)}},5200)}});
/* shutters */
const open=s=>{{if(s.classList.contains('on'))return;s.classList.add('on');setTimeout(()=>$('.pn[data-ed='+ed+'] .num',s).forEach(count),650)}};
if('IntersectionObserver'in window&&!RM){{const io=new IntersectionObserver(E=>E.forEach(e=>{{if(e.isIntersecting){{open(e.target);io.unobserve(e.target)}}}}),{{threshold:0,rootMargin:'0px 0px -28% 0px'}});$('.shop').forEach(s=>io.observe(s))}}else $('.shop').forEach(s=>s.classList.add('on'));
/* price tags */
$('.pn:not(.ent)').forEach(p=>{{const T=$('.tag',p),o=$('.sum',p)[0],c=p.dataset.c;T.forEach(t=>t.onclick=()=>{{t.setAttribute('aria-pressed',t.getAttribute('aria-pressed')!=='true');const on=T.filter(x=>x.getAttribute('aria-pressed')==='true'),s=on.reduce((a,x)=>a+ +x.dataset.save,0);o.innerHTML=on.length?'<b>'+c+s.toLocaleString('en-US')+'</b> saved on '+(on.length===1?'one piece':on.length+' pieces')+', before the tax refund.':'Tap a tag to see the Japan price.';ev('shop_tag_flip',{{n:on.length}})}})}});
$('[data-g]').forEach(a=>a.addEventListener('click',()=>ev('shop_hub_click',{{edition:a.dataset.g,cta:a.dataset.w}})));
/* rain and passing lights */
if(!RM){{const cv=d.getElementById('rain'),x=cv.getContext('2d');let W,H,D,run=true,mx=-999,my=-999;const C=['255,79,154','63,224,255','255,182,73'];let R=[],B=[];
const size=()=>{{D=Math.min(devicePixelRatio||1,1.5);W=cv.offsetWidth;H=cv.offsetHeight;cv.width=W*D;cv.height=H*D;x.setTransform(D,0,0,D,0,0);const n=Math.min(130,W/5|0);R=Array.from({{length:n}},()=>({{x:Math.random()*W,y:Math.random()*H,l:9+Math.random()*18,v:7+Math.random()*7,c:C[Math.random()*3|0]}}));B=Array.from({{length:16}},()=>({{x:Math.random()*W,y:H*(.45+Math.random()*.5),r:10+Math.random()*34,p:Math.random()*6,v:.12+Math.random()*.3,c:C[Math.random()*3|0]}}))}};
size();addEventListener('resize',size);const hero=cv.parentElement;hero.addEventListener('pointermove',e=>{{const b=cv.getBoundingClientRect();mx=e.clientX-b.left;my=e.clientY-b.top}});hero.addEventListener('pointerleave',()=>mx=-999);
const draw=t=>{{if(!run)return;x.clearRect(0,0,W,H);x.globalCompositeOperation='lighter';for(const b of B){{b.x+=b.v;if(b.x>W+50)b.x=-50;x.fillStyle='rgba('+b.c+','+(.09+.05*Math.sin(t/900+b.p))+')';x.beginPath();x.arc(b.x,b.y,b.r,0,7);x.fill()}}
if(mx>-900){{const g=x.createRadialGradient(mx,my,0,mx,my,190);g.addColorStop(0,'rgba(255,120,180,.24)');g.addColorStop(1,'rgba(255,79,154,0)');x.fillStyle=g;x.fillRect(mx-190,my-190,380,380)}}
x.lineWidth=1.2;for(const r of R){{r.y+=r.v;r.x-=r.v*.12;if(r.y>H){{r.y=-20;r.x=Math.random()*(W+60)}}const near=Math.hypot(r.x-mx,r.y-my)<190;x.strokeStyle='rgba('+(near?'255,255,255':r.c)+','+(near?.7:.3)+')';x.beginPath();x.moveTo(r.x,r.y);x.lineTo(r.x-r.l*.12,r.y+r.l);x.stroke()}}requestAnimationFrame(draw)}};
new IntersectionObserver(E=>{{const v=E[0].isIntersecting;if(v&&!run){{run=true;requestAnimationFrame(draw)}}else run=v}}).observe(cv);requestAnimationFrame(draw)}}
}})();
</script></body></html>'''
open('index.html','w').write(P)

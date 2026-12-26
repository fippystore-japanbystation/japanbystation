"""Links page trial (station departure board) -> site/discover/links-try/index.html. Run from the repo root."""
import re,random
random.seed(4);P='site/discover/links-try/index.html';OLD=open(P).read() if '<header class="top">' in open(P).read() else ''
import os
S='brain/links-page/scene.svg'
if not os.path.exists(S): open(S,'w').write(re.search(r'<header class="top">(<svg.*?</svg>)',OLD,re.S)[1])
scene=open(S).read();ns={};exec(re.search(r'^_MB=\[.*$',open('build.py').read(),re.M)[0],ns)
SP=' target="_blank" rel="sponsored noopener"'
# texts (first = main, only Discover flips on to other texts: every other name must always be readable), what it is, link, sponsored, platform colour, key. Max 14 letters.
ROWS=[(['DISCOVER JAPAN','DISCOVER OSAKA','DISCOVER KYOTO','DISCOVER TOKYO'],'Walk through six cities, plan your day','/discover/',0,'#ffcf3f','discover'),
(['SHOPPING GUIDE'],"What's really worth buying in Japan",'/shopping-guide/',0,'#ff6fae','shopping'),
(['HOTELS'],'A comfortable stay at a fair price','https://expedia.com/affiliate/hfHYLXQ',1,'#6fa8ff','hotels'),
(['SAPPORO TRIPS'],'Three winter day trips, compared','/sapporo-winter-day-trips-to-book',0,'#8fe0f5','sapporo'),
(['TOURS'],'Activities that turn a trip into memories','https://klook.tpx.lu/p5bSJwgi',1,'#ff8a5c','tours'),
(['AIRPORT RIDE'],'Fixed price, booked before you land','https://tpx.lu/zuoweYi4',1,'#7fd99a','transfer'),
(['ESIM'],'Online the moment you land','https://klook.tpx.lu/8HEpdIOt',1,'#c3a6ff','esim')]
N=14;cell=lambda ch:f'<s data-c="{ch}">{ch if ch!=" " else "&nbsp;"}</s>'
rows=''.join(f'<a class="r" href="{u}"{SP if sp else ""} data-k="{k}" data-t="{"|".join(T)}" aria-label="{T[0].title()}: {d}"><em style="background:{c}">{i+1}</em><span class="tx" aria-hidden="true"><span class="fl">{"".join(cell(x) for x in T[0].ljust(N))}</span><i>{d}</i></span></a>' for i,(T,d,u,sp,c,k) in enumerate(ROWS))
C=['osaka','kyoto','tokyo','hokkaido','fukuoka','okinawa']
wins=''.join(f'<a href="/discover/{c}/" data-k="city_{c}"><img src="{c}.webp" alt="" loading="lazy" width="150" height="128"><b>{c.title()}</b></a>' for c in C)
tix=''.join(f'<a class="tk" href="{u}"{SP} data-k="{k}"><img src="/icons/mb-{im}.jpg" alt="" loading="lazy" width="92" height="92"><span><b>{n}</b><i>{s}</i><u>See tickets</u></span></a>'.replace('See tickets','See tours' if 'tour' in n else 'See tickets') for u,n,s,k,im in ns['_MB'])
html='''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="robots" content="noindex">
<title>Japan by Station · Links</title><meta name="description" content="Guides, shopping, hotels and tickets for Japan."><link rel="icon" type="image/png" href="/icons/favicon-96.png?v=2"><meta name="theme-color" content="#14161c">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@700&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}body{margin:0;font:16px/1.4 Inter,system-ui,sans-serif;color:#fff;background:#262a33}a{color:inherit;-webkit-tap-highlight-color:transparent}main{max-width:480px;margin:auto;overflow:hidden;background:#2c313c;min-height:100vh}:focus-visible{outline:3px solid #ffcf3f;outline-offset:2px}
.top{position:relative;aspect-ratio:440/222;overflow:hidden;background:linear-gradient(#6cc0ee,#cdebf6 70%,#fdf0dc)}.top svg{position:absolute;inset:0;width:100%;height:100%}
.dawn .top{background:linear-gradient(#7f9fd6,#f6b8a8 62%,#ffe3b0)}.dusk .top{background:linear-gradient(#4a3a86,#e0608a 58%,#ffc27a)}.night .top{background:linear-gradient(#0b1030,#28306a 70%,#5a4a86)}.stars,.lit{opacity:0}.night .stars,.night .lit,.dusk .lit{opacity:1}.night .cl{opacity:.18}.dusk .cl{opacity:.5}
.cl{animation:cl 60s linear infinite}.cl.b{animation-duration:88s;animation-delay:-40s}@keyframes cl{from{transform:translateX(-170px)}to{transform:translateX(560px)}}.tr{animation:tr 11s cubic-bezier(.35,.05,.5,1) infinite 1.2s backwards}@keyframes tr{0%{transform:translateX(-620px)}62%,100%{transform:translateX(620px)}}.sak{animation:sk 9s linear infinite}@keyframes sk{from{transform:translate(0,-20px) rotate(0)}to{transform:translate(-110px,250px) rotate(400deg)}}
.sign{position:absolute;left:14px;right:14px;top:14px;display:flex;align-items:center;gap:12px;color:#12304c;background:#fff;border-radius:10px;padding:8px 12px 13px;box-shadow:0 5px 16px rgba(14,30,60,.25);overflow:hidden}.sign:after{content:"";position:absolute;left:0;right:0;bottom:0;height:6px;background:#e8604c}.sign img{width:44px;height:44px;border-radius:50%;display:block}.sign h1{font-size:20px;line-height:1.2;font-weight:800;margin:0;letter-spacing:-.01em}.sign p{margin:0;font-size:14px;color:#476079}
/* the board */
.bd{background:#14161c;margin:0;padding:0 10px 8px;border-top:7px solid #0c0d11;box-shadow:inset 0 10px 18px rgba(0,0,0,.5)}.bh{display:flex;justify-content:space-between;align-items:center;padding:10px 4px 8px;font-size:14px;font-weight:600;color:#c9cedb}
.fl{display:flex;gap:1px}.fl s{position:relative;flex:1 1 0;min-width:0;max-width:27px;height:35px;border-radius:3px;background:linear-gradient(#3b4150,#2d323e);color:#fff;font:700 29px/35px "Barlow Semi Condensed","Arial Narrow",sans-serif;text-align:center;text-decoration:none;overflow:hidden}.fl s:after{content:"";position:absolute;left:0;right:0;top:17px;height:1px;background:rgba(0,0,0,.38)}.fl s[data-c=" "]{background:#1b1e26}.fl s[data-c=" "]:after{opacity:.4}.fl s.f{animation:ff .075s linear}@keyframes ff{0%{transform:scaleY(.25);filter:brightness(1.7)}100%{transform:none;filter:none}}
.jt{display:flex;align-items:center;flex:none}.ck{width:104px;flex:none;margin-left:8px}.ck s{flex:none;width:20px;height:29px;font-size:23px;line-height:29px;color:#ffcf3f}.ck s:after{top:14px}
.r{display:flex;align-items:center;gap:10px;text-decoration:none;padding:7px 4px 6px;border-top:1px solid #2a2e39;min-height:66px;transition:background .15s}.r:active{background:#262b36}.r:active s{color:#ffcf3f}.r em{flex:0 0 32px;height:32px;border-radius:50%;color:#14161c;font:800 16px/32px Inter,sans-serif;text-align:center}.r .tx{flex:1;min-width:0}.r i:after{content:"";flex:none;width:8px;height:8px;border:solid #ffcf3f;border-width:2.5px 2.5px 0 0;transform:rotate(45deg);margin:0 5px 0 8px}.r i{display:flex;justify-content:space-between;align-items:center;font-style:normal;font-size:15px;line-height:1.27;color:#e4e8f1;margin-top:3px}
.r.on em{animation:bl .5s steps(1) 3}@keyframes bl{50%{opacity:.25}}
/* the train */
h2{font-size:21px;line-height:1.25;font-weight:800;letter-spacing:-.01em;margin:0;padding:26px 16px 12px}
.tn{position:relative;padding-bottom:20px;background:linear-gradient(transparent calc(100% - 20px),#0f1116 0)}.cars{display:flex;overflow-x:auto;scrollbar-width:none;padding:0 0 0 16px;transform:translateX(105%)}.go .cars{transform:none;transition:transform 1.5s cubic-bezier(.12,.75,.25,1)}.cars::-webkit-scrollbar{display:none}.car{flex:none;display:flex;gap:12px;background:linear-gradient(#f6f8fb 0 76%,#e8604c 76% 84%,#dfe4ea 84%);border-radius:26px 18px 10px 10px;padding:16px 16px 0 26px;height:190px;margin-right:16px}
.car a{position:relative;width:150px;text-decoration:none;color:#12304c}.car img{width:150px;height:128px;object-fit:cover;object-position:50% 40%;display:block;border-radius:14px;border:5px solid #39424f;background:#39424f}.car b{position:absolute;left:12px;bottom:54px;font-size:17px;font-weight:800;color:#fff;background:rgba(12,14,22,.82);border-radius:9px;padding:3px 11px}.car a:active{transform:scale(.97)}.tn:after{content:"";position:absolute;left:0;right:0;bottom:8px;height:4px;background:repeating-linear-gradient(90deg,#8b94a3 0 100%)}
/* the tickets */
.tks{display:flex;gap:12px;overflow-x:auto;scrollbar-width:none;padding:0 16px 10px;scroll-snap-type:x proximity;scroll-padding:16px}.tks::-webkit-scrollbar{display:none}.tk{position:relative;flex:none;width:292px;scroll-snap-align:start;display:flex;gap:14px;align-items:center;background:#f7edd6;color:#2a2440;text-decoration:none;border-radius:10px;padding:14px 16px 14px 14px;-webkit-mask:radial-gradient(circle 9px at 120px 0,transparent 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 9px at 120px 100%,transparent 98%,#000) bottom/100% 51% no-repeat;mask:radial-gradient(circle 9px at 120px 0,transparent 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 9px at 120px 100%,transparent 98%,#000) bottom/100% 51% no-repeat}
.tk img{width:92px;height:92px;border-radius:8px;object-fit:cover;display:block}.tk:before{content:"";position:absolute;left:119px;top:14px;bottom:14px;border-left:2px dashed #b9a67c}.tk span{padding-left:6px}.tk b{display:block;font-size:17px;line-height:1.2;font-weight:800}.tk i{display:block;font-style:normal;font-size:14px;line-height:1.3;color:#5a5068;margin:3px 0 6px}.tk u{font-weight:700;font-size:15px;color:#a8321f;text-underline-offset:3px}.tk:after{content:"";position:absolute;right:14px;bottom:14px;width:17px;height:17px;border-radius:50%;background:#2c313c;transform:scale(0)}.tk.pu:after{transform:none;animation:pu .28s ease-out}.tk.pu{animation:pt .28s ease-out}@keyframes pu{0%{transform:scale(2.6);opacity:0}60%{transform:scale(.8);opacity:1}}@keyframes pt{40%{transform:rotate(-2.5deg) translateY(4px)}}
.fine{font-size:13px;line-height:1.55;color:#c9cedb;text-align:center;margin:0;padding:26px 20px 50px}.fine a{font-weight:700;color:#fff}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.tr{transform:translateX(-60px)}.cars{transform:none}}
</style></head><body><main id="m">
<header class="top">'''+scene+'''<div class="sign"><img src="/icons/favicon-96.png?v=2" alt="" width="44" height="44"><div><h1>Japan by Station</h1><p>Japan trips, minus the guesswork</p></div></div></header>
<nav class="bd" aria-label="Links"><div class="bh"><span>Where to first?</span><span class="jt">Japan time <span class="fl ck" id="ck" aria-hidden="true">'''+''.join(cell(x) for x in '00:00')+'''</span></span></div>'''+rows+'''</nav>
<h2>Or get on at a city</h2><section class="tn" id="tn"><div class="cars"><div class="car">'''+wins+'''</div></div></section>
<h2>Worth booking ahead</h2><section class="tks">'''+tix+'''</section>
<p class="fine">Questions? <a href="https://www.instagram.com/japanbystation/">DM us on Instagram</a>, we read every message.<br>Some links earn us a small commission at no extra cost to you.<br>Photos: Tokumeigakarinoaoshima (CC BY-SA 4.0), Sasa0403 (CC BY-SA 4.0) and 名古屋太郎 (CC BY-SA 3.0) via Wikimedia Commons; Pexels.</p></main>
<script>(function(){var d=document,m=d.getElementById('m'),RM=matchMedia('(prefers-reduced-motion: reduce)').matches,AB='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
function put(s,c){s.textContent=c===' '?'\\u00a0':c;s.dataset.c=c;if(!RM){s.classList.remove('f');void s.offsetWidth;s.classList.add('f')}}
/* every letter flaps through a few others before it lands; the link works the whole time */
function flip(box,txt,all,digits){var L=box.querySelectorAll('s');L.forEach(function(s,i){var c=txt[i]||' ';if(!all&&s.dataset.c===c)return;if(RM){put(s,c);return}var n=3+(i*.45|0)+(Math.random()*3|0);(function go(){if(n--<=0){put(s,c);return}var p=digits?'0123456789':AB;put(s,p[Math.random()*p.length|0]);setTimeout(go,62)})()})}
function jst(){var t=new Date(Date.now()+324e5);return t.toISOString().slice(11,16)}
function sky(){var h=+jst().slice(0,2);m.className=h<5||h>=18?'night':h<8?'dawn':h>=16?'dusk':'day'}
sky();var ck=d.getElementById('ck'),last='';function tick(){var t=jst();if(t!==last){flip(ck,t,!last,1);last=t;sky()}}
var R=[].slice.call(d.querySelectorAll('.r')),at=R.map(function(){return 0});
if(!RM)R.forEach(function(r){r.querySelectorAll('s').forEach(function(s){s.innerHTML='&nbsp;';s.dataset.c=' '})});
R.forEach(function(r,i){setTimeout(function(){flip(r.querySelector('.fl'),r.dataset.t.split('|')[0].padEnd(14),1);r.classList.add('on')},RM?0:i*95)});tick();setInterval(tick,1000);
/* afterwards one row at a time turns over */
if(!RM){var k=0;setInterval(function(){if(d.hidden||scrollY>500)return;var i=k++%2?1+(k>>1)%(R.length-1):0,T=R[i].dataset.t.split('|');at[i]=(at[i]+1)%T.length;flip(R[i].querySelector('.fl'),T[at[i]].padEnd(14),1)},3600)}
var tn=d.getElementById('tn');new IntersectionObserver(function(E,o){if(E[0].isIntersecting){tn.classList.add('go');o.disconnect()}},{threshold:.25}).observe(tn);
d.querySelectorAll('.tk').forEach(function(t){t.addEventListener('click',function(){t.classList.add('pu')})});
d.addEventListener('click',function(e){var a=e.target.closest('[data-k]');if(a)try{gtag('event','links_click',{item:a.dataset.k,from:'links-try',transport_type:'beacon'})}catch(x){}})})()</script></body></html>'''
open(P,'w').write(html);print(len(html))

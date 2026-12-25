"""Neon v2 of the 4 shopping guide pages, generated from the live v1 pages (text, prices, links stay the same).
Run inside site/shopping-guide:  python3 ../../brain/shopping-hub/make_inner_v2.py     -> v2/<slug>/index.html (noindex trial)"""
import re,os
T={'branded-luxury':('lux','us','Luxury','高級ブランド'),'branded-luxury-asia':('lux','asia','Luxury','高級ブランド'),
'travel-gear-accessories':('gear','us','Travel Gear','旅行用品'),'travel-gear-accessories-asia':('gear','asia','Travel Gear','旅行用品')}
SL={(v[0],v[1]):k for k,v in T.items()}
B='/shopping-guide/v2/'
CSS=r'''
@view-transition{navigation:auto}
:root,:root[data-theme]{color-scheme:dark;--bg:#0a0a16;--card:#13132b;--ink:#f4f1ff;--soft:#bdb9da;--line:#302f56;--red:var(--c);--redink:var(--c);--green:#56f5b0;--greenbg:#0c1f24;--us:#6d6a92;--dark:#070710;--amber:#ffb649}
html.lux{--c:#ff4f9a;--on:#1b0010}html.gear{--c:#3fe0ff;--on:#00131a}
body{background:var(--bg)}
h1,h2,h3,.rbig strong,.tsave strong,.gtrack figcaption b{font-family:"Tilt Neon",Inter,sans-serif;font-weight:400;letter-spacing:.002em}
h2{font-size:clamp(34px,5vw,54px);line-height:1.08}h3{font-size:22px;line-height:1.2}.dh{font-size:clamp(25px,3.4vw,34px)}
.neo .band h2,.neo .photo h2{transition:color .3s,text-shadow .6s}
.neo .band h2.lit,.neo .photo h2.lit,.rbig strong,.tsave strong{color:#fff;text-shadow:0 0 .04em #fff,0 0 .16em var(--c),0 0 .5em var(--c)}
.neo h2:not(.lit){color:#8783ab}.neo h2.lit{animation:fl .8s steps(1) both}
.rbig strong,.tsave strong{text-shadow:0 0 .04em #fff,0 0 .14em var(--green),0 0 .45em var(--green)}
@keyframes fl{0%,24%,36%{color:#5b5880;text-shadow:none}14%,30%,44%{color:#fff}}
nav{background:rgba(10,10,22,.86);border-color:var(--line)}nav .wrap{min-height:64px;height:auto;gap:10px 16px;flex-wrap:wrap;padding-block:9px}
nav .back{text-decoration:none;font-weight:600;font-size:16px;display:inline-flex;align-items:center;min-height:44px}
.sw{display:inline-flex;border:1.5px solid #5a578c;border-radius:40px;padding:4px;background:rgba(8,8,20,.7)}.sw a{display:inline-flex;align-items:center;min-height:40px;padding:0 15px;border-radius:30px;font-weight:600;font-size:15px;color:var(--soft);text-decoration:none}.sw a[aria-current]{background:var(--c);color:var(--on);box-shadow:0 0 16px color-mix(in srgb,var(--c) 70%,transparent)}
.hero>img{opacity:1;filter:brightness(.62) saturate(1.3)}.hero::after{background:radial-gradient(70% 45% at 24% 52%,color-mix(in srgb,var(--c) 22%,transparent),transparent 70%),linear-gradient(180deg,rgba(10,10,22,.2),rgba(10,10,22,.5) 48%,var(--bg) 99%)}
.hero .wrap{min-height:min(86svh,800px)}.hero h1{font:600 clamp(27px,4vw,46px)/1.18 Inter,sans-serif;max-width:20em;letter-spacing:-.012em}.lux .hero h1{font-size:clamp(31px,4.8vw,54px)}
#rain{position:absolute;inset:0;width:100%;height:100%;z-index:1;pointer-events:none}.hero .wrap{z-index:2}
.sign{align-self:flex-start;position:relative;border:3px solid var(--c);border-radius:20px;padding:16px clamp(20px,4vw,38px) 14px;margin:0 0 26px;background:rgba(8,8,20,.66);box-shadow:0 0 10px var(--c),0 0 40px color-mix(in srgb,var(--c) 45%,transparent),inset 0 0 24px color-mix(in srgb,var(--c) 24%,transparent);font:400 clamp(50px,11vw,104px)/1 "Tilt Neon",Inter,sans-serif;white-space:nowrap}
.sign i{font-style:normal;color:#fff;text-shadow:0 0 .04em #fff,0 0 .12em var(--c),0 0 .34em var(--c),0 0 .8em var(--c)}.sign i.off{color:#3c3956;text-shadow:none}
.sign small{position:absolute;right:-12px;top:-19px;font:500 16px/1 "Zen Maru Gothic",sans-serif;background:var(--bg);border:2px solid var(--amber);border-radius:9px;padding:7px 10px;text-shadow:0 0 10px var(--amber);box-shadow:0 0 12px rgba(255,182,73,.6);transform:rotate(3deg);color:#fff}
.btn{border-radius:32px;min-height:54px}.btn.red,.stick .btn{background:var(--c);color:var(--on);text-shadow:none;box-shadow:0 0 22px color-mix(in srgb,var(--c) 55%,transparent);font-weight:700}.btn.red::before{display:none}.btn.line,.photo .btn.line{border-color:var(--c);color:var(--ink)}.btn.line:hover{box-shadow:0 0 22px color-mix(in srgb,var(--c) 70%,transparent)}.btn.white{background:#fff;color:#16101f;box-shadow:0 0 26px rgba(255,255,255,.45)}
.flipall{border-color:#5a578c}
.w,.rc,.rsteps div,.vcol.no,.nots div,.tbox{background:var(--card);border:1px solid var(--line)}.low,.brands{background:#0e0e21}
.w{transition:border-color .3s,box-shadow .3s,transform .3s}.w:hover{border-color:var(--c);box-shadow:0 0 24px color-mix(in srgb,var(--c) 40%,transparent);transform:translateY(-3px)}
.ff{background:#f4eedd;color:#1d1830;border-color:transparent;position:relative}.ff small,.ff .lab{color:#5a5470}.ff .big{color:#1d1830}.ff .hint{color:#8d1450}.gear .ff .hint{color:#085a70}
.fb{background:#0b0b1c;border:2px solid var(--c);box-shadow:inset 0 0 24px color-mix(in srgb,var(--c) 32%,transparent)}.fb .af strong{font:400 34px/1.1 "Tilt Neon",Inter,sans-serif;color:#fff;text-shadow:0 0 2px #fff,0 0 9px var(--c),0 0 24px var(--c);display:block}.fb .sv{color:var(--amber)}
.tot2{margin:18px 0 0;color:var(--soft);min-height:32px}.tot2 b{font:400 30px "Tilt Neon",Inter,sans-serif;color:#fff;text-shadow:0 0 9px var(--amber),0 0 22px var(--amber)}
.r.jp .b,.rr.j i{background:linear-gradient(90deg,color-mix(in srgb,var(--c) 70%,#000),var(--c) 70%,#fff)}.r.af .b,.rr.a i,.cat .fill,.dv .pos i{background:linear-gradient(90deg,#1b8f66,var(--green))}.cat .fill{color:#04150e}.cat .track{background:#22213f}
.refund{background:radial-gradient(80% 60% at 20% 10%,rgba(86,245,176,.14),transparent 70%),var(--greenbg)}.vcol.yes,.offer{background:radial-gradient(90% 90% at 10% 0,rgba(86,245,176,.14),transparent 70%),var(--greenbg)}.vcol.yes{border:1px solid #2b7a62}
.tag{color:#04150e;box-shadow:0 0 16px rgba(86,245,176,.5)}.chip[aria-pressed=true]{background:var(--c);color:var(--on);border-color:var(--c);box-shadow:0 0 16px color-mix(in srgb,var(--c) 60%,transparent)}
.photo:not(.hero)>img{filter:brightness(.6) saturate(1.25);opacity:.8}.tiles div,.feat div{background:rgba(10,10,24,.78);border:1px solid color-mix(in srgb,var(--c) 45%,transparent)}.tiles b{font:400 clamp(34px,4.6vw,50px)/1.05 "Tilt Neon",Inter,sans-serif;text-shadow:0 0 .2em var(--c),0 0 .6em var(--c)}
.shots img,.fullshots img{box-shadow:0 0 0 2px var(--c),0 0 34px color-mix(in srgb,var(--c) 45%,transparent)}
.upsell{background:var(--card)!important;color:var(--ink)!important;border-color:var(--c)!important;box-shadow:0 0 22px color-mix(in srgb,var(--c) 40%,transparent)!important}
.nextdoor{display:block;position:relative;overflow:hidden;border-radius:18px;border:2px solid var(--o);text-decoration:none;box-shadow:0 0 14px color-mix(in srgb,var(--o) 60%,transparent);padding:clamp(70px,12vw,130px) clamp(18px,4vw,36px) 24px;background:linear-gradient(180deg,rgba(10,10,22,.1),rgba(10,10,22,.9)),var(--ph) center/cover}.nextdoor small{display:block;font-size:16px;color:#e3e0f5}.nextdoor b{font:400 clamp(40px,7vw,68px)/1.05 "Tilt Neon",Inter,sans-serif;color:#fff;text-shadow:0 0 .04em #fff,0 0 .14em var(--o),0 0 .5em var(--o)}.nextdoor span{display:block;margin-top:6px;font-weight:600}
.shut{position:fixed;inset:0;z-index:50;pointer-events:none;background:repeating-linear-gradient(180deg,#2a2947 0 22px,#1c1b35 22px 26px,#343257 26px 29px);border-bottom:10px solid #4a4873;animation:up 1s cubic-bezier(.6,0,.2,1) .1s both}@keyframes up{to{transform:translateY(-102%)}}
footer{color:var(--soft)}.pts li::marker{color:var(--c)}.pts li::before{background:var(--c)!important}
.rbig strong span{font-size:inherit!important;font-weight:inherit!important;line-height:inherit!important;max-width:none}
.gtrack{align-items:flex-start}.gtrack figure{min-height:0;height:auto}.gtrack img{position:absolute;inset:0}.fl,.fi{height:100%}.stick{transition:opacity .3s,transform .3s}.neo .stick:not(.go){opacity:0;transform:translateY(80px);pointer-events:none}
.brands{--red:#ff6b5e;--redink:#ff9a8f}.dv .neg i{max-width:58%}
.lowgrid{grid-template-columns:repeat(3,minmax(0,1fr))}.who{grid-template-columns:repeat(3,minmax(0,1fr))}.lux .who{grid-template-columns:repeat(5,minmax(0,1fr))}.rgrid{grid-template-columns:repeat(4,minmax(0,1fr))}
@media(max-width:1060px){.rgrid,.who,.lux .who{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.lowgrid{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.ff,.fb{padding:14px 12px}.ff .big{font-size:25px}.fb .af strong{font-size:29px}.ff b,.fb b{font-size:15px}.rgrid,.who,.lux .who{grid-template-columns:minmax(0,1fr)}.w{flex-direction:row}.w .wi{flex:0 0 34%}.w img{height:100%;aspect-ratio:auto}.w h3{font-size:19px}.w p{min-height:0}.sw .x{display:none}}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid #fff!important;outline-offset:3px}
@media(max-width:600px){nav .wrap{justify-content:space-between}.sw a{padding:0 12px;font-size:14px}nav .back{font-size:15px}html{scroll-padding-top:78px}}
@media(prefers-reduced-motion:reduce){.shut,#rain{display:none}.neo h2.lit{animation:none}}
'''
JS=r'''<script>(()=>{const d=document,h=d.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches,$=(s,r=d)=>[...r.querySelectorAll(s)];try{localStorage.setItem('shopEd','@ED@')}catch(e){}
$('.shut').forEach(s=>s.addEventListener('animationend',()=>s.remove()));
if(!RM&&'IntersectionObserver'in window){h.classList.add('neo');const io=new IntersectionObserver(E=>E.forEach(e=>{if(e.isIntersecting){e.target.classList.add('lit');io.unobserve(e.target)}}),{rootMargin:'0px 0px -14% 0px'});$('h2').forEach(x=>io.observe(x))}
const L=$('.sign i');if(!RM){L.forEach((i,k)=>{i.classList.add('off');const t=750+k*95+Math.random()*120;[0,60,150].forEach((a,n)=>setTimeout(()=>i.classList.toggle('off',n===1),t+a))});const v=L[Math.min(2,L.length-1)];setInterval(()=>[0,70,130,210].forEach((a,n)=>setTimeout(()=>v.classList.toggle('off',n%2===0),a)),6000)}
const st=d.querySelector('.stick');if(st&&h.classList.contains('neo'))new IntersectionObserver(E=>st.classList.toggle('go',!E[0].isIntersecting)).observe(d.querySelector('.hero'));
const g=d.getElementById('lowgrid');if(g){const o=d.createElement('p');o.className='tot2';o.setAttribute('aria-live','polite');g.after(o);const C='@CUR@',up=()=>{const on=$('.fl[aria-pressed=true]',g);const s=on.reduce((a,x)=>a+ +(x.querySelector('.sv').textContent.match(/\$([\d,]+)/)||[0,'0'])[1].replace(/,/g,''),0);o.innerHTML=on.length?'<b>'+C+s.toLocaleString('en-US')+'</b> saved on '+(on.length===1?'one piece':on.length+' pieces')+', tax refund included.':''};new MutationObserver(up).observe(g,{subtree:true,attributes:true,attributeFilter:['aria-pressed']});up()}
if(!RM){const cv=d.getElementById('rain'),x=cv.getContext('2d'),C=['@RGB@','255,182,73','190,180,255'];let W,H,D,run=true,R=[],mx=-999,my=0;const size=()=>{D=Math.min(devicePixelRatio||1,1.5);W=cv.offsetWidth;H=cv.offsetHeight;cv.width=W*D;cv.height=H*D;x.setTransform(D,0,0,D,0,0);R=Array.from({length:Math.min(110,W/6|0)},()=>({x:Math.random()*W,y:Math.random()*H,l:9+Math.random()*18,v:7+Math.random()*7,c:C[Math.random()*3|0]}))};size();addEventListener('resize',size);const H0=cv.parentElement;H0.addEventListener('pointermove',e=>{const b=cv.getBoundingClientRect();mx=e.clientX-b.left;my=e.clientY-b.top});H0.addEventListener('pointerleave',()=>mx=-999);
const draw=()=>{if(!run)return;x.clearRect(0,0,W,H);x.globalCompositeOperation='lighter';if(mx>-900){const q=x.createRadialGradient(mx,my,0,mx,my,190);q.addColorStop(0,'rgba(@RGB@,.22)');q.addColorStop(1,'rgba(@RGB@,0)');x.fillStyle=q;x.fillRect(mx-190,my-190,380,380)}x.lineWidth=1.2;for(const r of R){r.y+=r.v;r.x-=r.v*.12;if(r.y>H){r.y=-20;r.x=Math.random()*(W+60)}x.strokeStyle='rgba('+r.c+',.32)';x.beginPath();x.moveTo(r.x,r.y);x.lineTo(r.x-r.l*.12,r.y+r.l);x.stroke()}requestAnimationFrame(draw)};new IntersectionObserver(E=>{const v=E[0].isIntersecting;if(v&&!run){run=true;requestAnimationFrame(draw)}else run=v}).observe(cv);requestAnimationFrame(draw)}
})();</script>'''
for slug,(k,ed,name,jp) in T.items():
    s=open(slug+'/index.html').read()
    s=s.replace('"img/',f'"/shopping-guide/{slug}/img/').replace("'img/",f"'/shopping-guide/{slug}/img/").replace('href="Asia-Edition-40',f'href="/shopping-guide/{slug}/Asia-Edition-40').replace('href="40-Sun',f'href="/shopping-guide/{slug}/40-Sun')
    s=re.sub(r'<html([^>]*)>',lambda m:f'<html{m[1]} class="{k}" data-theme="dark">',s,count=1)
    if 'name="robots"' in s: s=re.sub(r'<meta name="robots"[^>]*>','<meta name="robots" content="noindex">',s)
    else: s=s.replace('<title>','<meta name="robots" content="noindex">\n<title>',1)
    s,n=re.subn(r'https://fonts\.googleapis\.com/css2\?[^"]*','https://fonts.googleapis.com/css2?family=Tilt+Neon&family=Inter:wght@400;500;600;700&family=Zen+Maru+Gothic:wght@500&display=swap',s);assert n
    i=s.index('</head>');s=s[:i]+'<meta name="theme-color" content="#0a0a16"><style>'+CSS+'</style>\n'+s[i:]
    ot='asia' if ed=='us' else 'us'
    link=lambda e,t:f'<a href="{B}{SL[(k,e)]}/"'+(' aria-current="page"' if e==ed else '')+f'>{t}</a>'
    nav=f'<nav><div class="wrap"><a class="back" href="{B}">‹ Shopping Guides</a><span class="sw" role="group" aria-label="Compare Japan with prices in">{link("us",'US<span class="x">&nbsp;prices</span>')}{link("asia",'Singapore<span class="x">&nbsp;prices</span>')}</span></div></nav>'
    s,n=re.subn(r'<nav>.*?</nav>',lambda m:nav,s,count=1,flags=re.S);assert n==1
    s,n=re.subn(r'<div class="ed"><div class="wrap">.*?</div></div>\n?','',s,count=1,flags=re.S);assert n==1,slug
    s=re.sub(r'(<body[^>]*>)',r'\1\n<div class="shut" aria-hidden="true"></div><script>if(location.hash||matchMedia("(prefers-reduced-motion: reduce)").matches)document.querySelector(".shut").remove()</script>',s,count=1)
    i=s.index('<header class="photo hero"');j=s.index('<div class="wrap">',i)
    sign=''.join(' ' if c==' ' else f'<i>{c}</i>' for c in name)
    s=s[:j]+f'<canvas id="rain" aria-hidden="true"></canvas>\n<div class="wrap">\n<div class="sign" aria-hidden="true">{sign}<small lang="ja">{jp}</small></div>'+s[j+18:]
    o='gear' if k=='lux' else 'lux';on=[v for v in T.values() if v[0]==o][0][2];ph={'gear':'/shopping-guide/travel-gear-accessories/img/midosuji.jpg','lux':'/shopping-guide/branded-luxury/img/ginza.jpg'}[o];oc={'gear':'#3fe0ff','lux':'#ff4f9a'}[o]
    nx=f'''<section class="band" style="padding-block:clamp(36px,6vw,64px)"><div class="wrap"><a class="nextdoor" href="{B}{SL[(o,ed)]}/" style="--o:{oc};--ph:url({ph})"><small>Next door</small><b>{on}</b><span>See what's cheaper there too ›</span></a></div></section>\n'''
    s=s.replace('media="(prefers-color-scheme: dark)"','media="all"')
    i=s.index('<footer');s=s[:i]+nx+s[i:]
    js=JS.replace('@ED@',ed).replace('@CUR@','S$' if ed=='asia' else '$').replace('@RGB@','255,79,154' if k=='lux' else '63,224,255')
    i=s.rindex('</body>');s=s[:i]+js+'\n'+s[i:]
    s=re.sub(r'href="/shopping-guide/"',f'href="{B}"',s)
    os.makedirs('v2/'+slug,exist_ok=True);open(f'v2/{slug}/index.html','w').write(s);print(slug,len(s))

# Quiet drawn backdrops for the hotel main page, one per city (Ling 27 Dec 09:51). exec'd by stay.py. 390x560, horizon about y=330. Tone on tone, one slow movement each.
import random as _r
def _bd():
    def grad(i,st): return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in st)+'</linearGradient>'
    def rows(seed,y,lo,hi,col,win=None,wlo=16,whi=34,op=.9):
        q=_r.Random(seed);x=-6;s=w_='';
        while x<396:
            w=q.randint(wlo,whi);h=q.randint(lo,hi);s+=f'M{x} {y}v-{h}h{w}V{y}z'
            if win:
                for yy in range(y-h+7,y-8,9):
                    for xx in range(x+4,x+w-5,7):
                        if q.random()<.34: w_+=f'M{xx} {yy}h3v4h-3z'
            x+=w+q.choice([0,0,1,3])
        return f'<path d="{s}" fill="{col}"/>'+(f'<path d="{w_}" fill="{win}" opacity="{op}"/>' if win else '')
    def ridge(seed,y,amp,col,step=26,sm=True):
        q=_r.Random(seed);p=[(x,y-q.randint(0,amp)) for x in range(-30,440,step)];d=f'M-30 600L{p[0][0]} {p[0][1]}'
        for a,b in zip(p,p[1:]): m=(a[0]+b[0])/2;d+=f'C{m} {a[1]} {m} {b[1]} {b[0]} {b[1]}' if sm else f'L{b[0]} {b[1]}'
        return f'<path d="{d}V600z" fill="{col}"/>'
    def tower(x,y,h,c,c2,red=True):  # lattice tower
        w=h*.17;s=f'<path d="M{x-w} {y}Q{x-w*.32} {y-h*.42} {x-w*.1} {y-h*.86}h{w*.2}Q{x+w*.32} {y-h*.42} {x+w} {y}h-{w*.42}Q{x} {y-h*.2} {x-w*.58} {y}z" fill="{c}"/><path d="M{x} {y-h}V{y-h*.84}" stroke="{c2}" stroke-width="1.6"/><path d="M{x-w*.5} {y-h*.42}h{w}v-{h*.045}h-{w}zM{x-w*.26} {y-h*.7}h{w*.52}v-{h*.035}h-{w*.52}z" fill="{c2}"/>'
        return s+''.join(f'<path d="M{x-w*(1-k*.13)*.8} {y-h*.055*k-4}h{w*(1-k*.13)*1.6}" stroke="{c2}" stroke-width=".9" opacity=".55"/>' for k in range(1,7))
    def fir(x,y,h,c,sn): return ''.join(f'<path d="M{x-h*(.30-.07*k)} {y-h*(.12+.24*k)}L{x} {y-h*(.52+.24*k)}L{x+h*(.30-.07*k)} {y-h*(.12+.24*k)}z" fill="{c}"/><path d="M{x} {y-h*(.52+.24*k)}l{h*(.13-.03*k)} {h*.2}q-{h*.07} -{h*.03} -{h*.13} {h*.03}q-{h*.06} -{h*.06} -{h*.13} -{h*.03}z" fill="{sn}"/>' for k in range(3))
    def pagoda(x,y,s,c,c2):
        o='';w=30*s
        for k in range(5): yy=y-(k*17+12)*s;ww=w*(1-.09*k);o+=f'<path d="M{x-ww*.42} {yy+12*s}h{ww*.84}v-{12*s}h-{ww*.84}z" fill="{c2}"/><path d="M{x-ww} {yy+2*s}Q{x-ww*.55} {yy-1*s} {x-ww*.4} {yy-7*s}h{ww*.8}Q{x+ww*.55} {yy-1*s} {x+ww} {yy+2*s}q-{ww} {3*s} -{2*ww} 0z" fill="{c}"/>'
        return o+f'<path d="M{x} {y-86*s}v-{26*s}" stroke="{c}" stroke-width="{2*s}"/>'
    def bamboo():
        q=_r.Random(12);o=''
        for k in range(13):
            x=-4+k*7.6+q.uniform(-2,2);t=q.randint(200,236);l=q.uniform(-5,7);c=q.choice(['#5f7d4c','#76945c','#8ba66c','#4f6c42']);w=q.choice([3,3.6,4.2]);o+=f'<path d="M{x:.1f} 352Q{x:.1f} 270 {x+l:.1f} {t}" fill="none" stroke="{c}" stroke-width="{w}"/>'
            for y in range(t+18,346,22): o+=f'<path d="M{x-3:.1f} {y}h6" stroke="#3f5a36" stroke-width=".9" opacity=".55"/>'
            for m in range(7): yy=t+q.randint(-6,54);d=q.choice([-1,1]);xx=x+l*.8;o+=f'<path d="M{xx:.1f} {yy}q{d*8} -3 {d*q.randint(12,19)} {q.randint(4,10)}q{-d*9} 0 {-d*14} -6z" fill="{c}" opacity=".85"/>'
        return o
    def castle(x,y,s,wall,roof,stone):
        o=f'<path d="M{x-46*s} {y}l{8*s} -{26*s}h{76*s}l{8*s} {26*s}z" fill="{stone}"/>'
        for k,(w,h) in enumerate(((60,17),(46,16),(33,15),(21,14))):
            yy=y-26*s-sum(a[1] for a in ((60,17),(46,16),(33,15),(21,14))[:k])*s
            o+=f'<path d="M{x-w/2*s} {yy}v-{(h-6)*s}h{w*s}v{(h-6)*s}z" fill="{wall}"/><path d="M{x-(w/2+7)*s} {yy-(h-8)*s}Q{x-w/2*s} {yy-(h-5)*s} {x-(w/2-7)*s} {yy-(h+2)*s}h{(w-14)*s}Q{x+w/2*s} {yy-(h-5)*s} {x+(w/2+7)*s} {yy-(h-8)*s}z" fill="{roof}"/>'
        return o+f'<path d="M{x-6*s} {y-88*s}l{6*s} -{9*s}l{6*s} {9*s}z" fill="{roof}"/>'
    def wrap(c,defs,b): return f'<svg class="bd" viewBox="0 0 390 560" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs>{defs}</defs>{b}</svg>'
    o={}
    # Tokyo: dusk
    o['tokyo']=wrap('t',grad('gt',((0,'#2a2f5f'),(.32,'#6d5a91'),(.52,'#d98c8a'),(.62,'#f6c79d')))+grad('gt2',((0,'#4b4579'),(1,'#2a2d58'))),
      '<rect width="390" height="560" fill="url(#gt)"/><circle cx="196" cy="318" r="34" fill="#ffe3b5" opacity=".75"/>'+rows(4,344,20,62,'#a3779a',None,14,30)+f'<g><path d="M348 344l-7 -96h3l1.500 -36h5l1.500 36h3l-7 96z" fill="#5c5687"/><path d="M347.500 212v-34" stroke="#5c5687" stroke-width="2"/><path d="M339.500 250h16v-7h-16zM342 222h11v-5h-11z" fill="#ffe2b8"/></g>'+tower(46,344,150,'#d9603f','#ffd9b0')+rows(9,356,16,52,'#554d83','#ffd994')+'<rect y="352" width="390" height="210" fill="url(#gt2)"/>'
      '<g class="mv"><path d="M-150 350h118l14 7h-132z" fill="#f4f1f6"/><path d="M-150 353h112" stroke="#6c7bb8" stroke-width="1.600"/></g>')
    # Osaka: evening on the water
    wh=''.join(f'<g transform="rotate({k*30})"><path d="M0 0V-38" stroke="#e9b7a0" stroke-width="1"/><circle cy="-40" r="4" fill="#e4573d"/></g>' for k in range(12))
    o['osaka']=wrap('o',grad('go',((0,'#12384f'),(.34,'#2c7285'),(.54,'#e6a56f'),(.62,'#f7cf9a')))+grad('go2',((0,'#2b6577'),(1,'#123a50'))),
      '<rect width="390" height="560" fill="url(#go)"/>'+rows(12,346,18,60,'#6c8f92',None,16,32)+f'<g transform="translate(336 268)"><circle r="40" fill="none" stroke="#e4573d" stroke-width="2.600"/><g class="wh">{wh}</g><path d="M0 0L-20 78M0 0L20 78" stroke="#b8452f" stroke-width="2.600"/></g>'+castle(58,346,1.25,'#f4ead8','#2f7a6b','#7c8a86')+rows(21,356,10,34,'#1f5263','#ffdf9e',18,36)+'<rect y="352" width="390" height="210" fill="url(#go2)"/>'+''.join(f'<path d="M{x} {y}h{w}" stroke="#ffd79a" stroke-width="1.800" opacity=".45" class="gl" style="animation-delay:{(x%7)*.3:.1f}s"/>' for x,y,w in ((14,372,34),(60,384,22),(322,374,40),(350,390,26),(20,402,20),(340,410,30))))
    # Kyoto: morning mist
    o['kyoto']=wrap('k',grad('gk',((0,'#f1dfbf'),(.6,'#f8efdc')))+grad('gk2',((0,'#c6c3a2'),(1,'#a9ae8c'))),
      '<rect width="390" height="560" fill="url(#gk)"/><circle cx="338" cy="196" r="26" fill="#e98f63" opacity=".8"/>'+ridge(3,276,70,'#c9c6a4',44)+'<g><path d="M-60 268q80 -16 170 -2t190 -4t170 4v16q-90 10 -190 2t-180 4t-160 -4z" fill="#fbf4e4" opacity=".85"/></g>'+ridge(7,318,56,'#94a27f',38)+bamboo()+'<g fill="#c24a31"><path d="M306 256q36 8 72 0v8q-36 7 -72 0z"/><path d="M314 274h56v6h-56z"/><path d="M319 262h7l-2 84h-7zM358 262h7l2 84h-7z"/><path d="M339 264h6v10h-6z"/></g>'+ridge(16,352,22,'#6f8462',30)+'<rect y="352" width="390" height="210" fill="url(#gk2)"/><g class="mi b"><path d="M-60 344q90 -14 180 0t180 -4t170 6v14q-90 8 -190 2t-190 2t-150 -4z" fill="#fbf4e4" opacity=".6"/></g>')
    # Hokkaido: clear cold day
    o['hokkaido']=wrap('h',grad('gh',((0,'#7fb0d4'),(.6,'#e3eff7')))+grad('gh2',((0,'#c3d9e8'),(1,'#a5c3d8'))),
      '<rect width="390" height="560" fill="url(#gh)"/>'
      '<path d="M-20 346L64 204L112 268L164 214L232 300L300 222L352 276L420 210V346z" fill="#a9c6dc"/><path d="M64 204l27 36l-14 -5l-12 14l-13 -11l-14 8zM164 214l24 31l-13 -5l-12 11l-11 -10l-12 7zM300 222l22 24l-12 -3l-10 10l-10 -9l-14 6zM420 210l-30 27l14 -3l16 12z" fill="#fff"/>'+ridge(5,336,26,'#dbe8f1',46)+tower(336,350,136,'#c4563f','#f3e2d6')+'<path d="M325 285h22v13h-22z" fill="#1f3a52"/><path d="M329 291.500h14" stroke="#ffc46b" stroke-width="3" stroke-dasharray="2.600 1.400"/>'+fir(24,354,64,'#3f7074','#fff')+fir(62,358,82,'#2f5f66','#fff')+fir(96,354,52,'#4a7c80','#fff')+fir(378,358,60,'#2f5f66','#fff')+'<rect y="352" width="390" height="210" fill="url(#gh2)"/><path d="M-10 356q50 -12 100 -2t110 -3t100 2t100 -1v14h-410z" fill="#eaf3f9"/>')
    # Fukuoka: night by the bay
    q=_r.Random(8);st_=''.join(f'<circle cx="{q.randint(4,386)}" cy="{q.randint(6,250)}" r="{q.choice([.8,1,1.3])}" fill="#fff" opacity=".8" {'class="gl" style="animation-delay:%.1fs"'%(k*.37%3) if k%3==0 else ""}/>' for k in range(44))
    o['fukuoka']=wrap('f',grad('gf',((0,'#0d1436'),(.38,'#2a2c68'),(.62,'#7b5590')))+grad('gf2',((0,'#1f2656'),(1,'#0f1638'))),
      f'<rect width="390" height="560" fill="url(#gf)"/>{st_}<circle cx="60" cy="214" r="23" fill="#fff0cc"/><circle cx="69" cy="208" r="20" fill="#2f2f69" opacity=".96"/>'+rows(31,346,18,58,'#4a3f7a','#ffcf8a',14,28,.6)+'<path d="M330 350l12 -146h8l12 146z" fill="#7f8fd0"/><path d="M346 204v-34" stroke="#b9c4f2" stroke-width="2"/><path d="M335 296h22M337 276h18M338.500 256h15M340 236h12" stroke="#cdd6ff" stroke-width="1.400" opacity=".8"/><path d="M336.500 288h19v-9h-18z" fill="#ffdc8f"/>'+rows(36,356,12,40,'#1c2352','#ffd27f',18,34)+'<rect y="352" width="390" height="210" fill="url(#gf2)"/>'+''.join(f'<path d="M{x} {y}h{w}" stroke="{c}" stroke-width="1.800" opacity=".5" class="gl" style="animation-delay:{(x%9)*.25:.1f}s"/>' for x,y,w,c in ((10,370,36,'#ffcf8a'),(54,384,24,'#ff8f6b'),(318,372,44,'#aab8ff'),(344,388,28,'#ffcf8a'),(16,404,24,'#aab8ff'),(352,406,22,'#ff8f6b'))))
    # Okinawa: open sea
    cl=lambda x,y,s:f'<path d="M{x} {y}h{70*s}a{11*s} {11*s} 0 0 0 -{8*s} -{20*s}a{17*s} {17*s} 0 0 0 -{30*s} -{9*s}a{14*s} {14*s} 0 0 0 -{23*s} {11*s}a{9*s} {9*s} 0 0 0 -{9*s} {18*s}z" fill="#fff" opacity=".92"/>'
    o['okinawa']=wrap('n',grad('gn',((0,'#4fb6d8'),(.5,'#c9eef2')))+grad('gn2',((0,'#1487ab'),(.35,'#2fb4c4'),(1,'#8fe3d8'))),
      '<rect width="390" height="560" fill="url(#gn)"/><g class="cd">'+cl(10,232,.95)+cl(296,214,.9)+cl(430,236,.9)+'</g><rect y="286" width="390" height="280" fill="url(#gn2)"/><path d="M-10 312q-2 -34 22 -44q30 -14 58 -6q26 8 34 28l8 16q-34 10 -122 6z" fill="#4f9a68"/><path d="M-10 312q60 6 122 -6l4 10q-60 12 -126 8z" fill="#e9dcb8"/><path d="M282 312q14 -30 44 -32q40 -4 74 6v28q-60 6 -118 -2z" fill="#5aa671"/><g><path d="M318 282h58v-6h-58z" fill="#d8c9a4"/><path d="M324 276h46v-13h-46z" fill="#c4452f"/><path d="M314 264q12 -2 16 -10h34q4 8 16 10q-33 4 -66 0z" fill="#8f3324"/><path d="M334 254h26v-9h-26z" fill="#c4452f"/><path d="M326 246q10 -2 13 -9h16q3 7 13 9q-21 3 -42 0z" fill="#8f3324"/><path d="M341 276v-9h12v9z" fill="#ffe0a3"/></g>'+''.join(f'<path d="M{x} {y}q8 -4 16 0t16 0" fill="none" stroke="#fff" stroke-width="1.500" opacity=".65" class="gl" style="animation-delay:{(x%5)*.4:.1f}s"/>' for x,y in ((12,344),(70,362),(330,350),(300,374),(28,396),(346,402)))+'<g class="sl"><path d="M0 330h26l-5 7h-17z" fill="#fff"/><path d="M12 328v-20l11 18z" fill="#fff"/></g>')
    return o
# split: the still part becomes art/bd-<city>.svg (one picture, painted once), only the moving bits stay in the page
import xml.etree.ElementTree as _E
def _split(c,s):
    ns='http://www.w3.org/2000/svg';_E.register_namespace('',ns);r=_E.fromstring(s.replace('<svg ',f'<svg xmlns="{ns}" ',1));mv=[]
    def walk(e,tr):
        for k in list(e):
            tk=tr+([k.get('transform')] if k.get('transform') else [])
            if k.get('class'): mv.append((tr,k));e.remove(k)
            else: walk(k,tk)
    walk(r,[]);r.attrib.pop('class');r.attrib.pop('aria-hidden')
    open(O+f'art/bd-{c}.svg','w').write(_E.tostring(r,encoding='unicode'))
    b=''.join((f'<g transform="{" ".join(tr)}">' if tr else '')+_E.tostring(k,encoding='unicode').replace(f' xmlns="{ns}"','')+('</g>' if tr else '') for tr,k in mv)
    return f'<img class="bd" src="/discover/art/bd-{c}.svg?v={ver(O+f"art/bd-{c}.svg")}" alt="" loading="lazy"><svg class="bd" viewBox="0 0 390 560" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{b}</svg>'
BACK={c:_split(c,s) for c,s in _bd().items()}

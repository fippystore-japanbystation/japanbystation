"""Discover "every city is its own world" trial -> site/discover/v3/index.html (noindex, unlinked). Run from the repo root."""
import json,collections
d=json.load(open('site/discover/data.json'));B=d['books'];D={p['id']:p for p in d['places']}
cnt=collections.Counter(p['region'] for p in d['places'] if p.get('region') and not p.get('rest') and not p.get('hidden') and p.get('ty') not in('station','stay') and p.get('kind')!='foodgroup')
# id: from, to, best start, minutes, short name  (from/to = good time to be there; the hours line shown is the checked one from data.json)
W={'kizu-market':(6,10.5,7,60,'Kizu Wholesale Market'),'osaka-central-market':(6,13,8.5,150,'Osaka Central Market'),'kuromon':(9,16,9.5,90,'Kuromon Market'),'namba-yasaka':(6,16.5,10,30,'Namba Yasaka Shrine'),
'shitennoji':(8.5,15,9,90,'Shitennoji'),'osaka-castle':(9,17,10,90,'Osaka Castle'),'gozabune':(10,16,11,40,'Golden boat on the moat'),'osaka-history-museum':(9.5,16,13,90,'Osaka Museum of History'),
'osaka-housing-museum':(10,16,13,90,'Museum of Housing and Living'),'kids-plaza-osaka':(9.5,15.5,10,150,'Kids Plaza Osaka'),'tennoji-zoo':(9.5,15.5,10,120,'Tennoji Zoo'),'kaiyukan':(10,18.5,14,150,'Kaiyukan aquarium'),
'tenjinbashisuji':(10,20,12,120,'Tenjinbashisuji street'),'osaka-free-ferries':(8,18,15,50,"Osaka's free ferries"),'aqua-liner':(10,16,14,60,'Aqua-Liner river cruise'),'tsutenkaku':(11,21,18,45,'Tsutenkaku'),
'abeno-harukas':(9,21,17,60,'Abeno Harukas 300'),'umeda-sky':(9.5,21.5,17,60,'Umeda Sky Building'),'tempozan-wheel':(10,20.5,18,30,'Tempozan Ferris Wheel'),'sakishima-observatory':(11,21,16.5,60,'Sakishima Observatory'),
'tombori-cruise':(11,20.5,19,20,'Dotonbori canal boat'),'dotonbori':(11,23.5,19.5,90,'Dotonbori'),'hozenji-yokocho':(16.5,23.5,20.5,30,'Hozenji lantern lane'),'spa-world':(10,24,21.5,150,'Spa World')}
# say what the link really opens (a pass, a food tour, a train), never just 'it'
LB={'osaka-amazing-pass':'See the Amazing Pass','osaka-local-markets':'See food tours','osaka-live-like-a-local':'See food tours','namba-station-which-namba':'See the airport train','namba-station-exit-for-dotonbori':'See the canal boat'}
P=[]
for i,(a,b,s,m,n) in W.items():
    p=D[i];v=p.get('av') or {};bk=B.get(p.get('bk') or '') or B.get(p.get('g') or '')
    o=dict(i=i,n=n,a=p['area'],v=p['v'],im=p['img'],cr=p.get('credit',''),w=p['hook'],h=v.get('hours') or '',p=v.get('price') or '',hl=(p.get('hl') or [])[:4],tx=p.get('intro') or '',c=[c for c in v.get('closed') or [] if c[0]],wk=[w[0] for w in v.get('weekly') or []],f=a,t=b,s=s,m=m)
    if bk: o['b']=[bk['t'],bk['opts'][0][1],LB.get(bk['opts'][0][1].split('/')[-1],'See tickets on Klook')]
    P.append(o)
J=json.dumps(P,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
T=open('brain/discover-worlds/template.html').read()
for k in('osaka','tokyo','hokkaido','kyoto','fukuoka','okinawa'): T=T.replace('{{'+k+'}}',str(cnt[k]))
open('site/discover/v3/index.html','w').write(T.replace('/*DATA*/[]',J));print(len(P),dict(cnt),len(T)+len(J))

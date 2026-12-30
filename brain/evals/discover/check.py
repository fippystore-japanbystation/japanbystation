#!/usr/bin/env python3
"""Discover fact check. Run: python3 brain/evals/discover/check.py [--next N]
Finds mistakes a reader could act on, and lists the next places to verify against their OFFICIAL site.
officially-checked.json = {place id: {"on": "YYYY-MM-DD", "url": official page read, "found": what was wrong or "ok"}}"""
import json,re,csv,sys,os,datetime as D
R=os.path.dirname(os.path.abspath(__file__))+'/../../../'
d=json.load(open(R+'proto-discovery/site/data.json'));P=d['places'];T=D.date.today().isoformat()
done=json.load(open(R+'brain/evals/discover/officially-checked.json'))
allow=json.load(open(R+'brain/evals/discover/allow.json')) if os.path.exists(R+'brain/evals/discover/allow.json') else {}
books=json.load(open(R+'proto-discovery/place_books.json'))
links={r['slug']:r for r in csv.DictReader(open(R+'affiliate/links.csv'))}
GEN=set('tokyo osaka kyoto kobe nara sapporo otaru hakodate hokkaido nagoya fukuoka okinawa naha japan station museum shrine temple castle market winter tower cruise festival park garden ticket tickets tour onsen aquarium illumination klook cherry blossom night food class with from kanazawa lights experience street observatory'.split())
W=lambda s:{x for x in re.findall('[a-z]{4,}',(s or '').lower()) if x not in GEN}
bad=[]
def add(k,p,m):
    if k not in allow.get(p['id'],[]): bad.append((k,p['id'],m))
for p in P:
    if p.get('hidden'): continue
    a=p.get('av') or {};w=W(p['id'].replace('-',' '));names=W(' '.join([p['n']]+(p.get('al') or [])))|w
    g=p.get('g') or ''
    if g and w and p.get('ty')!='food' and not (w&W(g.replace('-',' '))):          # A: another place's guide although an own guide exists
        own=[s for s in d['guides'] if w<=W(s.replace('-',' '))]
        if own: add('OWN-GUIDE',p,f'{g} -> {own[0]}')
    if (p.get('season') or '')=='All year' and a.get('outside')!='unknown' or (p.get('season') or '')=='All year' and any(c[1]>=T for c in a.get('closed') or []):                                         # B: "All year" but a long closure or fixed season
        for c in a.get('closed') or []:
            if c[1]>=T and (D.date.fromisoformat(c[1])-D.date.fromisoformat(c[0])).days>21: add('ALL-YEAR',p,f'closed {c[0]} to {c[1]}')
        if a.get('open') and a.get('outside')=='closed': add('ALL-YEAR',p,f"only open {a['open'][:2]}")
    if a.get('open') and all(o[1]<T for o in a['open']): add('OVER',p,f"ended {a['open'][-1][1]}")
    b=(books.get('own') or {}).get(p['id'])                                          # C: booking link for something else
    for o in (b or {}).get('opts',[]):
        m=re.search(r'/go/((?:klook|jrpass|trip)/[a-z0-9-]+)',o[1])
        if m:
            r=links.get(m.group(1))
            if not r: add('LINK-GONE',p,m.group(1))
            elif r.get('status')!='active': add('LINK-OFF',p,m.group(1))
            elif names and not (names & (W(r['item'])|W(r['slug'].replace('-',' ')))): add('LINK-OTHER',p,f"{m.group(1)} = {r['item'][:60]}")
from collections import Counter
print('places',len(P),'| read on the official site:',len(done),'| problems',dict(Counter(k for k,_,_ in bad)))
for k,i,m in sorted(bad): print(f'{k:11} {i:32} {m}')
def risk(p):
    a=p.get('av') or {};s=0
    if p['id'] in (books.get('own') or {}) or (books.get('map') or {}).get(p['id'],'-')!='-': s+=4     # people spend money from this page
    if a.get('closed') or a.get('open') or a.get('events'): s+=3                                          # dates
    if a.get('price'): s+=1
    if a.get('status') in ('partial','unverified',None): s+=2
    if not a.get('src_url'): s+=2
    if (a.get('checked') or '')<'2026-12': s+=2
    if p.get('ty')=='food': s-=3
    return s
n=int(sys.argv[sys.argv.index('--next')+1]) if '--next' in sys.argv else 12
L=sorted([p for p in P if p['id'] not in done and p.get('ty')!='station' and not p.get('hidden')],key=lambda p:(-risk(p),p['id']))
print(f'\nNEXT {n} to read on their official site ({len(L)} left):')
for p in L[:n]: print(f"{risk(p):3} {p['id']:32} {p['n'][:50]} | {(p.get('av') or {}).get('src_url') or 'no official page noted'}")

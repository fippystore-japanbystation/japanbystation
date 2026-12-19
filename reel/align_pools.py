# usage: python3 align.py spec.json pools.json  -> rewrites scene clips so each shot shows its clause's pool
import json,sys,math,os
sp,pp=sys.argv[1],sys.argv[2]
s=json.load(open(sp)); P=json.load(open(pp)); slug=s['slug']
t=json.load(open(f"work/{slug}/timing.json"))
cl=t['clauses']; sc=t['scenes']; END=t['end']+1.0
ids=[x['id'] for x in s['scenes']]
ci=0
used=[]
for i,x in enumerate(s['scenes']):
    n=len(x['clauses']); my=cl[ci:ci+n]; ci+=n
    if x['id'] not in P: continue
    a=0 if i==0 else sc[i]['start']-0.1
    b=END if i==len(ids)-1 else sc[i+1]['start']-0.1
    d=b-a; pools=[list(p) for p in P[x['id']]]
    k=max(math.ceil(d/4.0), min(math.ceil(d/3.3), len(set(sum(pools,[])))))
    out=[]
    for j in range(k):
        mid=a+(j+0.5)*d/k
        q=0
        for m,c in enumerate(my):
            if c['s']-0.1<=mid: q=m
        if j==0: q=0
        pool=pools[q]
        c=next((c for c in pool if c not in used), None)
        if c is None:
            c=next(c for pl in pools[q:]+pools[:q] for c in pl if c not in used)
        used.append(c); out.append([c])
    x['clips']=out
    print(x['id'], round(d,1), k, [o[0] for o in out])
json.dump(s,open(sp,'w'),ensure_ascii=False,indent=1)

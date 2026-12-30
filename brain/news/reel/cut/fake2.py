import json,sys
from scripts import R
for k,L in R.items():
    if len(sys.argv)>1 and k not in sys.argv[1]: continue
    if k in "bd": continue
    t=.08;S=[]
    for i,tx,cap,sp in L:
        cs=[];s=t
        for q in sp: cs.append(round(t,3));t+=len(q)*.165
        S.append(dict(id=i,s=round(s,3),e=round(t,3),cap=cs,txt=cap));t+=.25
    json.dump(dict(seg=S,end=round(t+1.2,2)),open(f'web/timing-{k}.json','w'),ensure_ascii=False)
    print(k,round(t,1))

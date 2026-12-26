import json,sys
T=json.load(open(f'web/timing-{sys.argv[1]}.json'));o=[0.03,.12,.3]
for s in T['seg']:
    for i,a in enumerate(s['cap']):
        e=s['cap'][i+1] if i+1<len(s['cap']) else s['e'];o.append(round(a+(e-a)*.8,2))
print(','.join(map(str,o)))

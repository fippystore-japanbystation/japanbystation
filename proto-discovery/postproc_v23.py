# v2.3 report additions: candidates now covered by new records, 10% noise audit, New Year audit, food and Hakodate figures.
import json, random, datetime
from collections import Counter
r = json.load(open('report_v22.json')); d = json.load(open('site/data.json'))
names = {}
for p in d['places']:
    for a in [p['n'], p['n'].split(' (')[0]] + (p.get('al') or []):
        if len(a) > 3: names[a.lower()] = p['id']
for c in r['cands']:
    if c['cls'] in ('noise', 'food place', 'place or experience', 'accommodation') and c['name'].lower().strip() in names:
        c['prev'] = c['cls']; c['cls'] = 'added this round'; c['note'] = names[c['name'].lower().strip()]; c['v23'] = True
r['counts'] = dict(Counter(c['cls'] for c in r['cands']))
nz = [c for c in json.load(open('report_v22.json'))['cands'] if c['cls'] == 'noise']  # the 543 as classified in v2.2
random.seed(17); S = random.sample(nz, 55)
FN = {"Cafe de Crie": "Food place (now added: Cafe de Crie, JR Inn Kita 2-jo)", "Yamato Transport, Sapporo-ekimae office": "Service point (luggage forwarding): should be 'station or transport'",
      "Robata": "Restaurant inside Park Hyatt Niseko: 'part of an existing place'", "North exit": "Part of Sapporo Station: 'station or transport'", "South exit": "Part of Sapporo Station: 'station or transport'",
      "Staffed luggage desk": "Service inside Sapporo Station: 'part of an existing place'"}
r['audit'] = dict(n=len(S), of=len(nz), seed=17, fn=[[c['name'], c['note'], FN[c['name']]] for c in S if c['name'] in FN],
    ok=[[c['name'], c['note']] for c in S if c['name'] not in FN],
    causes=["Short Title-case names (2 words) were caught by the 'lowercase phrase' rule when they appeared inside a sentence ('Cafe de Crie')",
            "Station parts and service desks ('North exit', 'Staffed luggage desk') had no category of their own",
            "One-word restaurant names used as headings ('Robata') look like generic labels"],
    fix="New records are now matched against every candidate by name/alias (35 food names moved to 'added'); station parts and service desks get their own class in the next extraction run.")
r['noise_all_moved'] = [c['name'] for c in r['cands'] if c.get('v23') and c.get('prev') == 'noise']
# New Year audit
from hol_def import H
HOLD = ["2026-12-28", "2027-01-05"]
fac = [p for p in d['places'] if p.get('av') and not p['av'].get('na') and p['av']['kind'] not in ('event', 'stay', 'station')]
def cat(p):
    a = p['av']
    if a.get('hol'): return 'confirmed (official or guide schedule read)'
    if any(c[0] <= HOLD[1] and (c[1] or '9999') >= HOLD[0] for c in a['closed']): return 'closure known, other days to check'
    if a['status'] == 'unverified': return 'opening unverified'
    return 'no New Year schedule found: check before visiting'
r['hol'] = dict(window=HOLD, checked="2026-12-17", facilities=len(fac), na=sum(1 for p in d['places'] if p.get('av') and p['av'].get('na')),
    events=sum(1 for p in d['places'] if p.get('av') and p['av']['kind'] == 'event'),
    by=dict(Counter(cat(p) for p in fac)), official=[[p['id'], p['n'], p['av'].get('src_url', '')] for p in d['places'] if p.get('av') and p['av'].get('src_url')],
    rows=[[p['id'], p['n'], p['area'], cat(p), p['av'].get('holnote', '')] for p in fac],
    rootcause="The engine treated 'verified' places with no recorded closure as open on every date. BOJ Otaru's record held its weekly Wednesday closure but nobody had read the New Year schedule, so 1 January showed 'Open during your dates'. A day is now 'confirmed open' only when a schedule covering that date was read; otherwise it's 'usually open' (regular hours checked) or, from 28 Dec to 5 Jan, 'check before visiting'.")
food = [p for p in d['places'] if p.get('food')]
FIELDS = [("cuisine", lambda p: p['food']['cuisine']), ("signature dish", lambda p: p['food']['dishes']), ("meals", lambda p: p['food']['meals']), ("hours", lambda p: p['av'].get('hours')),
          ("price", lambda p: p['av'].get('price')), ("last order", lambda p: p['food'].get('lo')), ("closing days", lambda p: p['av']['weekly'] or p['av']['closed']),
          ("New Year info", lambda p: p['av'].get('hol') or p['av'].get('holnote') or any(c[0] <= HOLD[1] for c in p['av']['closed'])), ("booking", lambda p: p['food'].get('reserve')),
          ("payment", lambda p: p['food'].get('pay')), ("family", lambda p: p['food'].get('fam')), ("map pin", lambda p: p['ll']), ("Japanese name", lambda p: p['food'].get('ja'))]
r['food'] = dict(n=len(food), sapporo=sum(1 for p in food if p['area'] == 'Sapporo'), hakodate=sum(1 for p in food if p['area'] == 'Hakodate'),
    fields=[[k, sum(1 for p in food if f(p))] for k, f in FIELDS])
hk = [p for p in d['places'] if p['area'] == 'Hakodate']
r['hakodate'] = dict(n=len(hk), new=sum(1 for p in hk if p.get('new')), gaps=d['gaps']['hakodate'], ids=[[p['id'], p['n'], p['ty']] for p in hk])
r['ourtake'] = dict(with_=sum(1 for p in d['places'] if p.get('ot') and (p['ot'].get('worth') or p['ot'].get('best'))), total=len(d['places']))
r['queues'] = dict(next=sum(v for k, v in r['counts'].items() if k in ('food place', 'place or experience', 'seasonal event', 'accommodation')), transport=r['counts'].get('station or transport', 0))
r['v'] = "2.3"
json.dump(r, open('site/report.json', 'w'), ensure_ascii=False)
print(r['counts'], r['queues'], r['hol']['by'], r['food']['fields'], r['ourtake'], sep="\n")

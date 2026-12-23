# Fit step for sapporo-soup-curry-dont-pour-it: voice -> slots -> one cutaway file per slot (see cutkit.slots / pw / when).
import json, sys, subprocess, os
sys.argv = ['reelkit.py']; import reelkit, cutkit as K
A = '/home/claude/reel/air/' if os.path.isdir('/home/claude/reel/air') else 'air/'
p = 'specs/sapporo-soup-curry-dont-pour-it.json'; d = json.load(open(p))
os.makedirs('work/' + d['slug'], exist_ok=True); tj = reelkit.voice(d, 'work/' + d['slug'] + '/'); c = tj['clauses']; print('END', round(tj['end'] + 1, 2))
for x in c: print(round(x['s'], 2), round(x['e'], 2), x['text'])
# clauses: 0 hook · 1 ¥240 · 2 tap on · 3 don't walk out · 4 tap again · 5.. k2 · last cta
k1b = tj['scenes'][2]['start'] - 0.1
d3 = c[3]['e'] - c[3]['s']
anch = [(c[2]['s'] - 0.15, 4.6), (c[2]['e'], 7.8), (c[3]['s'], 8.0), (c[3]['e'], 10.45), (c[3]['e'] + 0.2, 10.75), (c[4]['e'], 12.4),
        (c[5]['s'] - 0.1, 12.62), (c[5]['s'] + 0.3, 13.0), (c[5]['s'] + 0.9, 13.6), (c[5]['e'], 16.6), (k1b, 17.5)]
def cut(name, s0, dur): subprocess.run([sys.executable, 'cutaway_soupcurry.py', '--plain', '--pw', K.pw(anch, s0, dur), A + name], check=True)
clips, n, foot = [], 0, [['sc_p1.jpg']]
for s0, dur in K.slots(tj, 1):
    if s0 + dur * 0.6 < c[2]['s'] and foot: clips.append(foot.pop(0))
    else: n += 1; cut(f'sc_k1cut{n}.mp4', s0, dur); clips.append([f'sc_k1cut{n}.mp4'])
d['scenes'][1]['clips'] = clips
print('k2 slots', len(K.slots(tj, 2)), 'cta slots', len(K.slots(tj, 3)))
d['sfx'] = [[round(K.when(anch, 10.6), 2), 'stamp_no'], [round(K.when(anch, 13.0), 2), 'stamp_yes']]; print(d['sfx'], clips)
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)

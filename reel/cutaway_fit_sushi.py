# Fit step for sushi-in-japan-dont-dip-the-rice: voice -> slots -> one cutaway file per slot (see cutkit.slots / pw / when).
import json, sys, subprocess, os
sys.argv = ['reelkit.py']; import reelkit, cutkit as K
A = '/home/claude/reel/air/' if os.path.isdir('/home/claude/reel/air') else 'air/'
p = 'specs/sushi-in-japan-dont-dip-the-rice.json'; d = json.load(open(p))
os.makedirs('work/' + d['slug'], exist_ok=True); tj = reelkit.voice(d, 'work/' + d['slug'] + '/'); c = tj['clauses']; print('END', round(tj['end'] + 1, 2))
for x in c: print(round(x['s'], 2), round(x['e'], 2), x['text'])
# clauses: 0 hook · 1 what it is · 2 don't dip the rice · 3 soaks up too much · 4 turn it over (DO THIS) · 5 hands fine · 6-10 k2 · 11 cta
k1b = tj['scenes'][2]['start'] - 0.1
anch = [(c[1]['s'] - 0.1, 0.3), (c[1]['e'], 5.4), (c[2]['s'] - 0.05, 7.9), (c[2]['s'] + 0.6, 9.3), (c[2]['e'], 10.6), (c[3]['e'], 12.4),
        (c[4]['s'] - 0.1, 12.62), (c[4]['s'] + 0.35, 13.0), (c[4]['e'], 15.9), (k1b, 18.0)]
def cut(name, s0, dur): subprocess.run([sys.executable, 'cutaway_sushi.py', '--plain', '--pw', K.pw(anch, s0, dur), A + name], check=True)
clips, n, foot = [], 0, [['su_34819821.mp4', 0.3]]
for s0, dur in K.slots(tj, 1):
    if s0 + dur * 0.6 < c[1]['s'] + 1.2 and foot: clips.append(foot.pop(0))
    else: n += 1; cut(f'su_k1cut{n}.mp4', s0, dur); clips.append([f'su_k1cut{n}.mp4'])
d['scenes'][1]['clips'] = clips
d['sfx'] = [[round(K.when(anch, 10.6), 2), 'stamp_no'], [round(K.when(anch, 13.0), 2), 'stamp_yes']]
k2 = K.slots(tj, 2); print('k2', [(round(a, 2), round(b, 2)) for a, b in k2], 'cta', len(K.slots(tj, 3)))
put_back = c[7]['s']; chef = c[10]['s']
d['sfx'] += [[round(max(x[0] for x in k2 if x[0] <= put_back + 0.3) + 0.1, 2), 'stamp_no'], [round(max(x[0] for x in k2 if x[0] <= chef + 0.3) + 0.1, 2), 'stamp_yes']]
print(d['sfx'], clips)
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)

# Fit step for shrine-in-japan-dont-drink-from-the-ladle: voice -> slots -> one cutaway file per slot (see cutkit.slots / pw / when).
import json, sys, subprocess, os
sys.argv = ['reelkit.py']; import reelkit, cutkit as K
A = '/home/claude/reel/air/' if os.path.isdir('/home/claude/reel/air') else 'air/'
p = 'specs/shrine-in-japan-dont-drink-from-the-ladle.json'; d = json.load(open(p))
os.makedirs('work/' + d['slug'], exist_ok=True); tj = reelkit.voice(d, 'work/' + d['slug'] + '/'); c = tj['clauses']; print('END', round(tj['end'] + 1, 2))
for x in c: print(round(x['s'], 2), round(x['e'], 2), x['text'])
# clauses: 0 hook · 1 what it is (footage) · 2 don't drink from the ladle · 3 everyone uses it · 4 right hand (DO THIS)
# · 5 switch · 6 into the left hand, rinse, spit · 7-10 k2 · 11 cta
sl = K.slots(tj, 1); k1b = tj['scenes'][2]['start'] - 0.1
first_cut = sl[1][0]          # slot 0 = real footage of a basin for the 'what it is' line
anch = [(first_cut, 1.0), (c[2]['s'] - 0.05, 2.2), (c[2]['s'] + 0.5 * (c[2]['e'] - c[2]['s']), 3.4),
        (c[2]['e'], 4.0), (c[3]['e'], 6.0), (c[4]['s'] - 0.1, 6.22), (c[4]['s'] + 0.3, 6.4), (c[4]['s'] + 0.8, 7.0), (c[4]['e'], 8.0),
        (c[5]['s'] + 0.3, 8.5), (c[5]['e'], 9.6), (c[6]['s'] + 0.4, 10.0), (c[6]['s'] + 0.45 * (c[6]['e'] - c[6]['s']), 11.2),
        (c[6]['e'], 12.8), (k1b, 13.0)]
anch = sorted(anch)
def cut(name, s0, dur): subprocess.run([sys.executable, 'cutaway_shrine.py', '--plain', '--pw', K.pw(anch, s0, dur), A + name], check=True)
clips, n, foot = [], 0, [['sh_34634173.mp4', 0.3]]
for s0, dur in sl:
    if s0 < first_cut and foot: clips.append(foot.pop(0))
    else: n += 1; cut(f'sh_k1cut{n}.mp4', s0, dur); clips.append([f'sh_k1cut{n}.mp4'])
d['scenes'][1]['clips'] = clips
d['sfx'] = [[round(K.when(anch, 4.0), 2), 'stamp_no'], [round(K.when(anch, 6.4), 2), 'stamp_yes']]
k2 = K.slots(tj, 2); print('k2', [(round(a, 2), round(b, 2)) for a, b in k2], 'cta', len(K.slots(tj, 3)))
d['sfx'] += [[round(max(x[0] for x in k2 if x[0] <= c[8]['s'] + 0.3) + 0.1, 2), 'stamp_yes'], [round(max(x[0] for x in k2 if x[0] <= c[9]['s'] + 0.3) + 0.1, 2), 'stamp_no']]
print(d['sfx'], clips)
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)

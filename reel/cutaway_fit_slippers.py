# Fit step for shoes-off-in-japan-dont-do-these-2: voice -> slots -> one cutaway file per slot (see cutkit.slots / pw / when).
# One animated set carries both points: part A (scene 0-9.6) in k1 after the first footage slot, part B (9.6-22) in k2.
import json, sys, subprocess, os
sys.argv = ['reelkit.py']; import reelkit, cutkit as K
A = '/home/claude/reel/air/' if os.path.isdir('/home/claude/reel/air') else 'air/'
p = 'specs/shoes-off-in-japan-dont-do-these-2.json'; d = json.load(open(p))
os.makedirs('work/' + d['slug'], exist_ok=True); tj = reelkit.voice(d, 'work/' + d['slug'] + '/'); c = tj['clauses']; print('END', round(tj['end'] + 1, 2))
for x in c: print(round(x['s'], 2), round(x['e'], 2), x['text'])
# clauses: 0 hook · 1 raised floor (footage) · 2 don't step up · 3 counts as inside · 4 shoes off (DO THIS) · 5 turn shoes
# · 6 toilet has its own · 7 leave yours outside · 8 don't walk out (DON'T) · 9 common slip-up · 10 swap back (DO THIS) · 11 cta
s1 = K.slots(tj, 1); s2 = K.slots(tj, 2)
first_cut = s1[1][0]
k1b = tj['scenes'][2]['start'] - 0.1; k2b = tj['scenes'][3]['start'] - 0.1
anch = [(first_cut, 0.6), (c[2]['s'] - 0.05, 1.6), (c[2]['s'] + 0.55 * (c[2]['e'] - c[2]['s']), 2.6), (c[2]['e'], 3.4), (c[3]['e'], 5.05),
        (c[4]['s'] - 0.1, 5.22), (c[4]['s'] + 0.25, 5.6), (c[4]['e'], 7.2), (c[5]['s'] + 0.3, 7.5), (c[5]['e'], 8.6), (k1b, 9.3),
        (k2b if False else s2[0][0], 9.6), (c[6]['e'], 11.5), (c[7]['e'], 13.9), (c[8]['s'] + 0.2, 14.4), (c[8]['e'], 16.4), (c[9]['e'], 17.9),
        (c[10]['s'] - 0.05, 18.02), (c[10]['s'] + 0.3, 18.4), (c[10]['e'], 21.2), (k2b, 22.0)]
anch = sorted(anch)
def cut(name, s0, dur): subprocess.run([sys.executable, 'cutaway_slippers.py', '--plain', '--pw', K.pw(anch, s0, dur), A + name], check=True)
clips, n = [], 0
for i, (s0, dur) in enumerate(s1):
    if i == 0: clips.append(['sp_31387301.mp4', 0.3])
    else: n += 1; cut(f'sp_k1cut{n}.mp4', s0, dur); clips.append([f'sp_k1cut{n}.mp4'])
d['scenes'][1]['clips'] = clips
clips2 = []
for i, (s0, dur) in enumerate(s2): cut(f'sp_k2cut{i+1}.mp4', s0, dur); clips2.append([f'sp_k2cut{i+1}.mp4'])
d['scenes'][2]['clips'] = clips2
d['sfx'] = [[round(K.when(anch, x), 2), k] for x, k in ((3.4, 'stamp_no'), (5.6, 'stamp_yes'), (16.4, 'stamp_no'), (18.4, 'stamp_yes'))]
print(d['sfx'], clips, clips2)
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)

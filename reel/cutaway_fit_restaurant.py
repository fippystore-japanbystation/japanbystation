# Fit step for japanese-restaurant-3-mistakes-tourists-make (dd-b): voice -> slots; a slot whose middle falls in an
# "animated" clause gets a cutaway file mapped clause start/end -> that insert's scene times; other slots get footage.
import json, sys, subprocess, os
sys.argv = ['reelkit.py']; import reelkit, cutkit as K
A = 'air/'
p = 'specs/japanese-restaurant-3-mistakes-tourists-make.json'; d = json.load(open(p))
os.makedirs('work/' + d['slug'], exist_ok=True); tj = reelkit.voice(d, 'work/' + d['slug'] + '/'); c = tj['clauses']; print('END', round(tj['end'] + 1, 2))
for i, x in enumerate(c): print(i, round(x['s'], 2), round(x['e'], 2), x['text'])
# global clause index -> (insert scene t0, t1, stamp time inside it)
ANIM = {1: (0.0, 2.2), 3: (2.4, 4.6), 4: (5.0, 7.2), 6: (7.4, 9.8), 7: (10.0, 12.2), 9: (12.4, 14.8)}
STAMP = {1: (1.2, 'stamp_no'), 3: (2.8, 'stamp_yes'), 4: (6.3, 'stamp_no'), 6: (7.9, 'stamp_yes'), 7: (11.0, 'stamp_no'), 9: (12.8, 'stamp_yes')}
FOOT = {1: [['rs_counter.mp4', 0.0], ['rs_ramen.mp4', 0.0]], 2: [['rs_ramen2.mp4', 0.0], ['rs_bowl.mp4', 0.0]], 3: [['rs_sushi.mp4', 0.0], ['rs_ichiran.mp4', 0.0], ['rs_bowl2.mp4', 0.0]]}
def anch(i):
    t0, t1 = ANIM[i]; s, e = c[i]['s'] - 0.05, c[i]['e'] + 0.15
    return [(s, t0), (s + 0.12, t0 + 0.05), (e, t1)]
sfx = []
for si in (1, 2, 3):
    clips, n, foot = [], 0, list(FOOT[si])
    for s0, dur in K.slots(tj, si):
        mid = s0 + dur / 2
        ci = min(range(len(c)), key=lambda i: 0 if c[i]['s'] - 0.2 <= mid <= c[i]['e'] + 0.2 else min(abs(mid - c[i]['s']), abs(mid - c[i]['e'])))
        if ci in ANIM and (not foot or n < 3):
            n += 1; name = f'rs_k{si}cut{n}.mp4'
            subprocess.run([sys.executable, 'cutaway_restaurant.py', '--plain', '--pw', K.pw(anch(ci), s0, dur), A + name], check=True)
            clips.append([name])
        else:
            clips.append(foot.pop(0) if foot else clips[-1])
    d['scenes'][si]['clips'] = clips; print(si, clips)
for i, (st, snd) in STAMP.items(): sfx.append([round(K.when(anch(i), st), 2), snd])
d['sfx'] = sorted(sfx); print(d['sfx'])
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)

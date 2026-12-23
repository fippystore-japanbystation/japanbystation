# Fit step for ramen-shop-japan-dont-sit-down-first: voice -> slots -> one cutaway file per slot (see cutkit.slots / pw / when).
# One set carries both points: part A (scene 0-10) in k1 after the first footage slot, part B (10-15.8) in k2 after its footage slot.
import json, sys, subprocess, os
sys.argv = ['reelkit.py']; import reelkit, cutkit as K
A = 'air/'
p = 'specs/ramen-shop-japan-dont-sit-down-first.json'; d = json.load(open(p))
os.makedirs('work/' + d['slug'], exist_ok=True); tj = reelkit.voice(d, 'work/' + d['slug'] + '/'); c = tj['clauses']; print('END', round(tj['end'] + 1, 2))
for x in c: print(round(x['s'], 2), round(x['e'], 2), x['text'])
# clauses: 0 hook · 1 machine by the door · 2 don't sit (DON'T) · 3 ticket before seat · 4 money/press/drops (DO THIS) · 5 hand it, sit
# · 6 water free (footage) · 7 don't wait (DON'T) · 8 jug or machine (DO THIS) · 9 pour your own · 10 cta
s1 = K.slots(tj, 1); s2 = K.slots(tj, 2)
k1e = tj['scenes'][2]['start'] - 0.1; k2e = tj['scenes'][3]['start'] - 0.1
def at(i, f): return c[i]['s'] + f * (c[i]['e'] - c[i]['s'])
anchA = [(s1[1][0], 0.0), (c[1]['e'], 1.6), (at(2, 0.45), 2.4), (at(2, 0.85), 3.4), (c[3]['e'], 5.1), (c[4]['s'] - 0.02, 5.2), (c[4]['s'] + 0.15, 5.4),
         (at(4, 0.25), 6.2), (at(4, 0.55), 6.8), (at(4, 0.85), 7.6), (c[4]['e'], 7.95), (at(5, 0.5), 8.75), (c[5]['e'], 9.3), (k1e, 9.95)]
anchB = [(s2[1][0], 10.0), (at(7, 0.55), 10.8), (c[7]['e'], 11.3), (c[8]['s'], 11.45), (c[8]['s'] + 0.15, 11.6), (c[8]['e'], 12.9),
         (at(9, 0.6), 14.1), (c[9]['e'], 15.3), (k2e, 15.8)]
def cut(name, anch, s0, dur): subprocess.run([sys.executable, 'cutaway_ramen.py', '--plain', '--pw', K.pw(anch, s0, dur), A + name], check=True)
clips, n = [], 0
for i, (s0, dur) in enumerate(s1):
    if i == 0: clips.append(['rm_29215459.mp4', 2.0])
    else: n += 1; cut(f'rm_k1cut{n}.mp4', anchA, s0, dur); clips.append([f'rm_k1cut{n}.mp4'])
d['scenes'][1]['clips'] = clips
clips2, n = [], 0
for i, (s0, dur) in enumerate(s2):
    if i == 0: clips2.append(['rm_8051347.mp4', 0.0])
    else: n += 1; cut(f'rm_k2cut{n}.mp4', anchB, s0, dur); clips2.append([f'rm_k2cut{n}.mp4'])
d['scenes'][2]['clips'] = clips2
d['sfx'] = [[round(K.when(anchA, 3.4), 2), 'stamp_no'], [round(K.when(anchA, 5.4), 2), 'stamp_yes'],
            [round(K.when(anchB, 10.8), 2), 'stamp_no'], [round(K.when(anchB, 11.6), 2), 'stamp_yes']]
print(d['sfx'], clips, clips2)
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)

# Fit step for onsen-first-time-wash-before-you-get-in: voice -> slots -> one cutaway file per slot (see cutkit.slots / pw / when).
import json, sys, subprocess, os
sys.argv = ['reelkit.py']; import reelkit, cutkit as K
A = '/home/claude/reel/air/' if os.path.isdir('/home/claude/reel/air') else 'air/'
p = 'specs/onsen-first-time-wash-before-you-get-in.json'; d = json.load(open(p))
os.makedirs('work/' + d['slug'], exist_ok=True); tj = reelkit.voice(d, 'work/' + d['slug'] + '/'); c = tj['clauses']; print('END', round(tj['end'] + 1, 2))
for x in c: print(round(x['s'], 2), round(x['e'], 2), x['text'])
# clauses: 0 hook · 1 wash area · 2 don't walk straight in · 3 same water · 4 sit and wash (DO THIS) · 5 pour hot water · 6-9 k2 · 10 cta
k1b = tj['scenes'][2]['start'] - 0.1
anch = [(c[1]['s'] - 0.1, 0.3), (c[1]['e'], 5.4), (c[2]['s'] - 0.05, 7.9), (c[2]['s'] + 0.6, 9.3), (c[2]['e'], 10.6), (c[3]['e'], 12.4),
        (c[4]['s'] - 0.1, 12.62), (c[4]['s'] + 0.35, 13.0), (c[4]['e'] + 0.05, 15.55), (k1b, 18.0)]
def cut(name, s0, dur): subprocess.run([sys.executable, 'cutaway_onsen.py', '--plain', '--pw', K.pw(anch, s0, dur), A + name], check=True)
clips, n, foot = [], 0, []
for s0, dur in K.slots(tj, 1):
    if s0 + dur * 0.6 < c[1]['s'] + 1.2 and foot: clips.append(foot.pop(0))
    else: n += 1; cut(f'on_k1cut{n}.mp4', s0, dur); clips.append([f'on_k1cut{n}.mp4'])
d['scenes'][1]['clips'] = clips
d['sfx'] = [[round(K.when(anch, 10.6), 2), 'stamp_no'], [round(K.when(anch, 13.0), 2), 'stamp_yes']]
k2a = tj['scenes'][2]['start'] - 0.1; k2b = tj['scenes'][3]['start'] - 0.1
d['sfx'] += [[round(k2a + 0.1, 2), 'stamp_no'], [round(k2a + 2 * (k2b - k2a) / 3 + 0.1, 2), 'stamp_yes']]
print(d['sfx'], clips)
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)

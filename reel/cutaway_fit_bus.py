# Fit step for japan-bus-dont-pay-when-you-board: voice -> slots -> one cutaway file per slot (see cutkit.slots / pw / when).
import json, sys, subprocess, os
sys.argv = ['reelkit.py']; import reelkit, cutkit as K
A = '/home/claude/reel/air/' if os.path.isdir('/home/claude/reel/air') else 'air/'
p = 'specs/japan-bus-dont-pay-when-you-board.json'; d = json.load(open(p))
os.makedirs('work/' + d['slug'], exist_ok=True); tj = reelkit.voice(d, 'work/' + d['slug'] + '/'); c = tj['clauses']; print('END', round(tj['end'] + 1, 2))
for x in c: print(round(x['s'], 2), round(x['e'], 2), x['text'])
# clauses: 0 hook · 1 what it is · 2 back door + ticket · 3 screen · 4 don't pay now · 5 fare goes up · 6 pay when you get off (DO THIS) · 7-10 k2 · 11 cta
k1b = tj['scenes'][2]['start'] - 0.1
anch = [(c[2]['s'] - 0.1, 2.5), (c[2]['e'], 5.3), (c[3]['s'], 5.4), (c[3]['e'], 7.95), (c[4]['s'], 8.0), (c[4]['e'], 10.6), (c[5]['s'], 10.7), (c[5]['e'], 12.4),
        (c[6]['s'] - 0.1, 12.62), (c[6]['s'] + 0.35, 13.0), (c[6]['e'], 17.6), (k1b, 18.0)]
def cut(name, s0, dur): subprocess.run([sys.executable, 'cutaway_bus.py', '--plain', '--pw', K.pw(anch, s0, dur), A + name], check=True)
clips, n, foot = [], 0, [['bs_b1.mp4']]
for s0, dur in K.slots(tj, 1):
    if s0 + dur * 0.6 < c[2]['s'] and foot: clips.append(foot.pop(0))
    else: n += 1; cut(f'bs_k1cut{n}.mp4', s0, dur); clips.append([f'bs_k1cut{n}.mp4'])
d['scenes'][1]['clips'] = clips
print('k2 slots', len(K.slots(tj, 2)), 'cta slots', len(K.slots(tj, 3)))
d['sfx'] = [[round(K.when(anch, 10.6), 2), 'stamp_no'], [round(K.when(anch, 13.0), 2), 'stamp_yes']]; print(d['sfx'], clips)
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)

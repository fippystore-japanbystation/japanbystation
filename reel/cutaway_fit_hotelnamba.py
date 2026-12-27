# Fit step for osaka-hotel-near-namba-which-namba: voice -> slots -> cutaway beats on the right clauses, footage elsewhere.
import json, sys, subprocess, os
sys.argv = ['reelkit.py']; import reelkit, cutkit as K
A = 'air/'
p = 'specs/osaka-hotel-near-namba-which-namba.json'; d = json.load(open(p))
os.makedirs('work/' + d['slug'], exist_ok=True); tj = reelkit.voice(d, 'work/' + d['slug'] + '/'); c = tj['clauses']; print('END', round(tj['end'] + 1, 2))
for i, x in enumerate(c): print(i, round(x['s'], 2), round(x['e'], 2), x['text'])
# clauses: 0 hook · 1-4 k1 · 5-8 k2 · 9 cta
k1 = [(c[1]['s'] - 0.1, 0.9), (c[1]['s'] + 0.9, 3.2), (c[1]['e'], 6.0), (c[2]['s'], 6.1), (c[2]['e'], 9.0), (c[3]['s'], 9.05), (c[3]['e'], 10.8)]
k2 = [(c[5]['s'] - 0.1, 10.9), (c[5]['e'] + 0.4, 13.8), (c[5]['e'] + 2.0, 15.0)]
def cut(name, anch, s0, dur): subprocess.run([sys.executable, 'cutaway_hotelnamba.py', '--plain', '--pw', K.pw(anch, s0, dur), A + name], check=True)
n = 0
def fill(i, anch, foot, use_cut):
    global n; clips = []
    for s0, dur in K.slots(tj, i):
        if use_cut(s0, dur) or not foot:
            n += 1; cut(f'on_cut{n}.mp4', anch, s0, dur); clips.append([f'on_cut{n}.mp4'])
        else:
            f = foot.pop(0); clips.append([f, 0] if f.endswith('.mp4') else [f])
    d['scenes'][i]['clips'] = clips
fill(1, k1, ['on_34448615.mp4'], lambda s0, dur: s0 + dur * 0.5 < c[3]['e'] - 0.3)
fill(2, k2, ['on_c_rapit.jpg', 'on_c_platforms.jpg', 'on_c_terminal.jpg', 'on_39514427.mp4', 'on_36690405.mp4'], lambda s0, dur: s0 + dur * 0.5 < c[5]['e'] + 0.4)
d['sfx'] = [[round(K.when(k1, 7.6), 2), 'stamp_no'], [round(K.when(k2, 13.0), 2), 'stamp_yes']]
print(d['sfx'], [x['clips'] for x in d['scenes']])
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)

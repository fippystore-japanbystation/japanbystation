# Fit step for tokyo-hotel-will-your-suitcases-open: voice -> slots -> cutaway beats on the right clauses, footage elsewhere.
import json, sys, subprocess, os
sys.argv = ['reelkit.py']; import reelkit, cutkit as K
A = 'air/'
p = 'specs/tokyo-hotel-will-your-suitcases-open.json'; d = json.load(open(p))
os.makedirs('work/' + d['slug'], exist_ok=True); tj = reelkit.voice(d, 'work/' + d['slug'] + '/'); c = tj['clauses']; print('END', round(tj['end'] + 1, 2))
for i, x in enumerate(c): print(i, round(x['s'], 2), round(x['e'], 2), x['text'])
# clauses: 0 hook · 1-4 k1 · 5-9 k2 · 10 cta
k1 = [(c[1]['s'] - 0.1, 0.0), (c[2]['s'] + 0.2, 1.4), ((c[2]['s'] + c[2]['e']) / 2, 2.95), (c[2]['e'], 5.4), (c[3]['s'], 6.6)]
k2 = [(c[7]['s'] - 0.2, 8.95), (c[8]['s'], 10.6), (c[8]['e'], 12.0), (c[9]['e'] + 0.6, 15.8)]
def cut(name, anch, s0, dur): subprocess.run([sys.executable, 'cutaway_hotelroom.py', '--plain', '--pw', K.pw(anch, s0, dur), A + name], check=True)
n = 0
def fill(i, anch, foot, use_cut):
    global n; clips = []
    for s0, dur in K.slots(tj, i):
        if use_cut(s0, dur) or not foot:
            n += 1; cut(f'th_cut{n}.mp4', anch, s0, dur); clips.append([f'th_cut{n}.mp4'])
        else: clips.append([foot.pop(0), 0])
    d['scenes'][i]['clips'] = clips
fill(1, k1, ['th_31024383.mp4', 'th_30995856.mp4', 'th_31177623.mp4'], lambda s0, dur: s0 < c[3]['s'])
fill(2, k2, ['th_30974999.mp4', 'th_30989331.mp4'], lambda s0, dur: s0 + dur * 0.5 > c[7]['s'])
d['sfx'] = [[round(K.when(k1, 2.95), 2), 'stamp_no'], [round(K.when(k2, 11.5), 2), 'stamp_yes']]
print(d['sfx'], [x['clips'] for x in d['scenes']])
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)

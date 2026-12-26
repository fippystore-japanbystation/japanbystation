# Fit step for tokyo-hotel-8-minutes-with-suitcases: voice -> slots -> cutaway beats on the right clauses, footage elsewhere.
import json, sys, subprocess, os
sys.argv = ['reelkit.py']; import reelkit, cutkit as K
A = 'air/'
p = 'specs/tokyo-hotel-8-minutes-with-suitcases.json'; d = json.load(open(p))
os.makedirs('work/' + d['slug'], exist_ok=True); tj = reelkit.voice(d, 'work/' + d['slug'] + '/'); c = tj['clauses']; print('END', round(tj['end'] + 1, 2))
for i, x in enumerate(c): print(i, round(x['s'], 2), round(x['e'], 2), x['text'])
# clauses: 0 hook · 1-5 k1 · 6-10 k2 · 11 cta
k1 = [(c[3]['s'] - 0.1, 1.2), (c[3]['e'], 4.6), (c[4]['s'] + 0.2, 6.0), (c[5]['e'] + 0.3, 8.8)]
k2 = [(c[6]['s'] - 0.1, 9.0), (c[6]['e'], 10.7), (c[7]['s'] + 0.6, 12.0), (c[7]['e'] + 0.2, 14.4)]
def cut(name, anch, s0, dur): subprocess.run([sys.executable, 'cutaway_hotelwalk.py', '--plain', '--pw', K.pw(anch, s0, dur), A + name], check=True)
n = 0
def fill(i, anch, foot, use_cut):
    global n; clips = []
    for s0, dur in K.slots(tj, i):
        if use_cut(s0, dur) or not foot:
            n += 1; cut(f'hw_cut{n}.mp4', anch, s0, dur); clips.append([f'hw_cut{n}.mp4'])
        else: clips.append([foot.pop(0), 0])
    d['scenes'][i]['clips'] = clips
fill(1, k1, ['hw_18672145.mp4', 'hw_27606274.mp4'], lambda s0, dur: s0 + dur * 0.5 > c[3]['s'])
fill(2, k2, ['hw_19743476.mp4', 'hw_6444300.mp4', 'hw_37605915.mp4'], lambda s0, dur: s0 + dur * 0.5 < c[8]['s'])
d['sfx'] = [[round(K.when(k1, 6.0), 2), 'stamp_no'], [round(K.when(k2, 12.0), 2), 'stamp_yes']]
print(d['sfx'], [x['clips'] for x in d['scenes']])
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)

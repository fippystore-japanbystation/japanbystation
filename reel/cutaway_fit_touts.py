# Fit step for dotonbori-dont-follow-touts: voice -> slots -> one cutaway file per slot (see cutkit.slots / pw / when).
import json, sys, subprocess
sys.argv = ['reelkit.py']; import reelkit, cutkit as K
A = '/home/claude/reel/air/' if __import__('os').path.isdir('/home/claude/reel/air') else 'air/'
p = 'specs/dotonbori-dont-follow-touts.json'; d = json.load(open(p))
import os; os.makedirs('work/' + d['slug'], exist_ok=True); tj = reelkit.voice(d, 'work/' + d['slug'] + '/'); c = tj['clauses']; print('END', round(tj['end'] + 1, 2))
for x in c: print(round(x['s'], 2), round(x['e'], 2), x['text'])
# clauses: 0 hook · 1 what it is · 2 stranger walks up · 3 banned here · 4 don't follow · 5 why · 6 say no · 7 choose yourself · 8 prices at the door · 9 ask first · 10 cta
k1b = tj['scenes'][2]['start'] - 0.1; k2b = tj['scenes'][3]['start'] - 0.1
anch1 = [(c[2]['s'], 2.5), (c[2]['e'], 5.2), (c[3]['s'], 5.4), (c[3]['e'], 7.9), (c[4]['s'], 8.0), (c[4]['s'] + 1.5, 10.6), (k1b, 12.4)]
anch2 = [(c[6]['s'] - 0.1, 12.62), (c[6]['s'] + 0.35, 13.0), (c[6]['e'], 15.0), (c[7]['s'], 15.0), (c[7]['e'], 16.4), (c[8]['s'], 16.4), (c[8]['e'], 17.6), (k2b, 18.0)]
def cut(name, anch, s0, dur): subprocess.run([sys.executable, 'cutaway_touts.py', '--plain', '--pw', K.pw(anch, s0, dur), A + name], check=True)
clips, n, photos = [], 0, [['tt_b1.mp4'], ['tt_b2.mp4']]
for s0, dur in K.slots(tj, 1):
    if s0 + dur * 0.6 < c[2]['s'] and photos: clips.append(photos.pop(0))
    else: n += 1; cut(f'tt_k1cut{n}.mp4', anch1, s0, dur); clips.append([f'tt_k1cut{n}.mp4'])
d['scenes'][1]['clips'] = clips
clips, n, tail = [], 0, [['tt_a2.mp4']]
for s0, dur in K.slots(tj, 2):
    if s0 + dur * 0.4 >= c[9]['s'] and tail: clips.append(tail.pop(0))
    else: n += 1; cut(f'tt_k2cut{n}.mp4', anch2, s0, dur); clips.append([f'tt_k2cut{n}.mp4'])
d['scenes'][2]['clips'] = clips
d['sfx'] = [[round(K.when(anch1, 10.6), 2), 'stamp_no'], [round(K.when(anch2, 13.0), 2), 'stamp_yes']]; print(d['sfx'], d['scenes'][1]['clips'], d['scenes'][2]['clips'])
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)

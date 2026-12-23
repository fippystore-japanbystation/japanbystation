import json,sys,os,math,subprocess
sys.argv=['reelkit.py']; import reelkit
A='/home/claude/reel/air/'
p='specs/kushikatsu-dont-dip-twice.json';d=json.load(open(p))
d['speed']=1.0
def same(xs): return [[x,x] for x in xs]
d['scenes'][1]['clauses']=same(["Kushikatsu is fried food on a stick: meat, seafood or vegetables.","See this pot of sauce? Everyone at the counter shares it.","So dip your skewer once, before your first bite.","Then take a bite. Now your mouth has touched it.","So never dip again. The next person uses this sauce too."])
d['scenes'][2]['clauses']=same(["Want more sauce? Use the cabbage. It's free.","Scoop the sauce with a fresh leaf,","and pour it on your skewer.","Most skewers cost about 150 yen. Bring cash."])
tj=reelkit.voice(d,'work/'+d['slug']+'/'); END=round(tj['end']+1.0,2)
sc=tj['scenes']; C=tj['clauses']; print('END',END)
for c in C: print(round(c['s'],2),round(c['e'],2),c['text'])
def bounds(i):
    a=0 if i==0 else sc[i]['start']-0.1; b=END if i==len(sc)-1 else sc[i+1]['start']-0.1; return a,b
def slots(i):
    a,b=bounds(i); n=max(int(math.ceil((b-a)/4.0)), int(math.ceil((b-a)/2.5))); return [(a+k*(b-a)/n,(b-a)/n) for k in range(n)]
# anchors: absolute time -> animation time
c=C  # 0 hook,1 what,2 shared,3 dip,4 bite,5 never,6 more,7 scoop,8 pour,9 price,10 cta
k1a,k1b=bounds(1); k2a,k2b=bounds(2)
anch1=[(c[2]['s'],2.5),(c[2]['e'],4.7),(c[3]['s'],4.7),(c[3]['e'],7.3),(c[4]['s'],7.3),(c[4]['s']+1.6,9.0),(c[4]['e'],9.7),(c[5]['s'],9.8),(c[5]['s']+0.55,10.6),(k1b,12.4)]
anch2=[(c[6]['s']-0.1,12.6),(c[6]['e'],13.5),(c[7]['s'],13.5),(c[7]['e'],14.75),(c[8]['s'],14.75),(c[8]['e'],16.2),(k2b,17.0)]
def amap(anch,t):
    if t<=anch[0][0]: return anch[0][1]
    for (a0,t0),(a1,t1) in zip(anch,anch[1:]):
        if a0<=t<=a1: return t0+(t1-t0)*(t-a0)/(a1-a0) if a1>a0 else t1
    return anch[-1][1]
def pw(anch,s0,dur):
    pts=[]; n=int(dur/0.1)+1
    for k in range(n+1):
        l=min(dur,k*0.1); pts.append(f"{l:.2f}:{amap(anch,s0+l):.3f}")
    return ",".join(pts)
def cut(name,anch,s0,dur):
    subprocess.run([sys.executable,'cutaway_kushikatsu.py','--plain','--pw',pw(anch,s0,dur),A+name],check=True)
# k1: photos while clause 1 is spoken, then cutaway slots
s1=slots(1); photos=['kk_sign.jpg','kk_plate.jpg']; clips=[]; n=0
for (s0,dur) in s1:
    if s0+dur*0.6 < c[2]['s'] and photos: clips.append([photos.pop(0)])
    else:
        n+=1; f=f'kk_k1cut{n}.mp4'; cut(f,anch1,s0,dur); clips.append([f])
d['scenes'][1]['clips']=clips; print('k1',[(round(a,2),round(b,2)) for a,b in s1],clips)
s2=slots(2); tail=['kk_hand.jpg','kk_shin_c.mp4']; clips=[]; n=0
for (s0,dur) in s2:
    if s0+dur*0.4 >= c[9]['s'] and tail: clips.append([tail.pop(0)])
    else:
        n+=1; f=f'kk_k2cut{n}.mp4'; cut(f,anch2,s0,dur); clips.append([f])
d['scenes'][2]['clips']=clips; print('k2',[(round(a,2),round(b,2)) for a,b in s2],clips)
d['scenes'][3]['clips']=[["kk_shin_b.mp4",0.3],["kk_shin_b2.mp4"]]
def when(anch,at):   # absolute time at which the animation reaches scene time `at`
    for (a0,t0),(a1,t1) in zip(anch,anch[1:]):
        if t1>t0 and t0<=at<=t1: return a0+(a1-a0)*(at-t0)/(t1-t0)
d['sfx']=[[round(when(anch1,10.6),2),"stamp_no"],[round(when(anch2,13.0),2),"stamp_yes"]]; print('sfx',d['sfx'])
d['grader_note']="Q2 speed: 1.0 on purpose for the wrongway format (Ling 23 Dec 17:44: slower, explain more)."
d['cutaway']="built by a fit step: anchors map each spoken clause to its animation beat (see PLAYBOOK 'wrongway'); files kk_k1cut*/kk_k2cut* via cutaway_kushikatsu.py --plain --pw"
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)

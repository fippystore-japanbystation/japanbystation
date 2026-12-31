import sys,re,numpy as np,json,soundfile as sf
R_=sys.argv[1]
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;T=json.load(open(f'web/timing-{R_}.json'));N=int((T['end']+.1)*SR);rng=np.random.default_rng(ord(R_))
def fl(x,f,k,o=2): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
c=lambda i,k:T['seg'][i]['cap'][k]; S=lambda i:T['seg'][i]['s'];E=lambda i:T['seg'][i]['e']
mus=np.zeros((N,2));fx=np.zeros((N,2))
def add(b,x,t,g=1,p=0):
    n=int(t*SR); 
    if n<0: x=x[-n:];n=0
    x=x[:max(0,N-n)];b[n:n+len(x),0]+=x*g*np.cos((p+1)*np.pi/4)*1.41;b[n:n+len(x),1]+=x*g*np.sin((p+1)*np.pi/4)*1.41
tt=lambda d:np.arange(int(d*SR))/SR
f=lambda m:440*2**((m-69)/12)
def pluck(m,d=1.6,b=6): # felt piano-ish
    t=tt(d);x=sum(np.sin(2*np.pi*f(m)*k*(1+.0004*k*k)*t+k)*np.exp(-t*(2.2+k*1.3))/k**1.5 for k in range(1,b+1));return x*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.1)
def bass(m,d=.42):
    t=tt(d);x=np.sin(2*np.pi*f(m)*t)+.35*np.sin(4*np.pi*f(m)*t)+.12*np.sign(np.sin(2*np.pi*f(m)*t));return fl(x*np.exp(-t*5)*np.minimum(1,t/.006),420,'low')
def strings(ms,d):
    t=tt(d);x=np.zeros((len(t)));
    for m in ms:
        for q in(-.09,.0,.08): ph=2*np.pi*f(m+q)*t+.25*np.sin(2*np.pi*5.1*t+q*40)*.6;x+=sum(np.sin(k*ph+k*q*9)/k for k in range(1,8))
    x=fl(x,1300,'low');return x*np.minimum(1,t/.9)*np.minimum(1,(d-t)/.9)/len(ms)
def kick(): t=tt(.35);return np.sin(2*np.pi*(46*t+22*(1-np.exp(-t*26))/6))*np.exp(-t*11)
def hat(): x=rng.standard_normal(int(.05*SR));return fl(x,7500,'high')*np.exp(-tt(.05)*90)
BPM={'e':64,'s':76,'f':70,'l':74,'a':112,'b':100,'c':118,'d':74,'g':108,'h':120,'i':112,'j':72,'k':104,'m':116,'n':70,'p':70,'q':96,'r':92,'t':68,'u':72,'v':78,'w':80,'x':84,'y':76,'z':70,'o':66}[R_];b=60/BPM;bar=4*b
prog={'e':[(38,[57,62,65]),(46,[58,62,65]),(41,[57,60,65]),(45,[57,61,64])],'s':[(45,[57,60,64]),(43,[55,59,62]),(41,[57,60,65]),(40,[56,59,64])],'f':[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])],'l':[(45,[57,60,64]),(41,[57,60,65]),(38,[57,62,65]),(40,[56,59,64])],'x':[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])],'y':[(41,[57,60,65]),(43,[55,59,62]),(45,[57,60,64]),(48,[55,60,64])],'z':[(38,[57,62,65]),(46,[58,62,65]),(43,[55,58,62]),(45,[57,61,64])],'o':[(45,[57,60,64]),(48,[55,60,64]),(41,[57,60,65]),(43,[55,59,62])],'t':[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])],'u':[(41,[57,60,65]),(48,[55,60,64]),(45,[57,60,64]),(43,[55,59,62])],'v':[(45,[57,60,64]),(41,[57,60,65]),(38,[57,62,65]),(40,[56,59,64])],'w':[(43,[55,59,62]),(40,[55,59,64]),(48,[55,60,64]),(38,[57,62,66])],'a':[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])],'b':[(38,[57,62,65]),(46,[58,62,65]),(41,[57,60,65]),(45,[57,61,64])],'c':[(43,[55,59,62]),(40,[55,59,64]),(48,[55,60,64]),(38,[57,62,66])],'d':[(45,[57,60,64]),(41,[57,60,65]),(38,[57,62,65]),(40,[56,59,64])],'j':[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(40,[56,59,64])],'k':[(41,[57,60,65]),(43,[55,59,62]),(45,[57,60,64]),(48,[55,60,64])],'m':[(38,[57,62,65]),(41,[57,60,65]),(36,[55,60,64]),(43,[55,59,62])],'n':[(38,[57,62,65]),(46,[58,62,65]),(43,[55,58,62]),(45,[57,61,64])],'p':[(38,[57,62,65]),(46,[58,62,65]),(43,[55,58,62]),(45,[57,61,64])],'q':[(38,[57,62,65]),(41,[57,60,65]),(36,[55,60,64]),(45,[57,61,64])],'r':[(41,[57,60,65]),(43,[55,59,62]),(45,[57,60,64]),(48,[55,60,64])],'g':[(45,[57,60,64]),(43,[55,59,62]),(41,[57,60,65]),(40,[56,59,64])],'i':[(43,[55,59,62]),(40,[55,59,64]),(48,[55,60,64]),(38,[57,62,66])],'h':[(48,[55,60,64]),(45,[57,60,64]),(41,[57,60,65]),(43,[55,59,62])]}[R_]
def clap(): return fl(rng.standard_normal(int(.12*SR)),[900,5200],'band')*np.exp(-tt(.12)*38)
t=0;i=0
nS=len(T['seg'])
while t<T['end']-1.6:
    r,ch=prog[i%4]
    if R_ in 'dnjptuvwxyzolesf':
        add(mus,strings([r,ch[0],ch[1],ch[2]],bar+.9),t-.3,.62)
        for k,m in enumerate((ch[0],ch[2],ch[1]+12,ch[2],ch[0]+12,ch[2],ch[1],ch[2])): add(mus,pluck(m+12,1.5,5),t+k*b/2,.17,(-1)**k*.5)
        add(mus,bass(r-12 if r>43 else r,1.2),t,.4);add(mus,bass(r-12 if r>43 else r,.8),t+2.5*b,.22)
        if t>S(2): add(mus,kick(),t,.28);add(mus,kick(),t+2.5*b,.16)
    else:
        view=S(nS-4)<=t<S(nS-3)
        for k in range(8):
            m=[r,ch[0],ch[2],ch[1],r+7,ch[1],ch[2],ch[0]][k];add(mus,pluck(m+12,.32,4),t+k*b/2,.24 if k%2==0 else .16,(-1)**k*.45)
        for k in(0,1.5,2,3.5): add(mus,bass(r-12 if r>43 else r),t+k*b,.32)
        if not view:
            for k in(0,2): add(mus,kick(),t+k*b,.42)
            for k in(1,3): add(mus,clap(),t+k*b,.14,.1)
            for k in range(8): add(mus,hat(),t+(k+.15*(k%2))*b/2,.06 if k%2 else .03,.35)
        if i%4>1:
            for k,mm in((0,ch[2]+12),(1,ch[1]+12),(1.5,ch[2]+12),(2.5,ch[0]+24),(3,ch[2]+12)): add(mus,pluck(mm+12,.6,3),t+k*b,.1,-.2+k*.15)
    t+=bar;i+=1
add(mus,pluck(45,1.8),T['end']-1.5,.4);add(mus,pluck(69,1.8),T['end']-1.5,.2);add(mus,pluck(76,1.8),T['end']-1.3,.18)
# fx
def nz(d): return rng.standard_normal(int(d*SR))
def slam():
    t=tt(.5);x=np.sin(2*np.pi*(52*t+30*(1-np.exp(-t*30))/5))*np.exp(-t*10)*.9;n=fl(nz(.12),[300,3800],'band')*np.exp(-tt(.12)*45)*.55;x[:len(n)]+=n;return x
def rip(d=.42):
    t=tt(d);x=fl(nz(d),[900,7000],'band');a=np.repeat(rng.uniform(.1,1,int(d*220)+2),SR//220)[:len(t)];return x*a*np.sin(np.pi*np.minimum(1,t/d)**.7)*.5
def whoosh(d=.4):
    t=tt(d);x=fl(nz(d),[250,2600],'band');return x*np.sin(np.pi*t/d)**2*.35
def slide(): return fl(nz(.22),[1200,6000],'band')*np.sin(np.pi*tt(.22)/.22)**1.5*.22
def tick(): t=tt(.03);return np.sin(2*np.pi*2300*t)*np.exp(-t*200)*.3
def pen(d=.4): t=tt(d);return fl(nz(d),[1800,5200],'band')*(.5+.5*np.sin(2*np.pi*13*t))*.12*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05)
def riser(d): t=tt(d);return fl(np.sin(2*np.pi*(90*t+160*t**3/d**2)),2000,'low')*(t/d)**2*.25+fl(nz(d),2500,'high')*(t/d)**3*.08
def drop(): t=tt(.8);return np.sin(2*np.pi*(620*t-330*t*t))*np.exp(-t*2)*.16
A=lambda x,t,g=1,p=0:add(fx,x,t,g,p)
def boing(): t=tt(.35);return np.sin(2*np.pi*(260*t+120*np.sin(2*np.pi*7*t)/7))*np.exp(-t*7)*.35
def coin(): t=tt(.25);return (np.sin(2*np.pi*1950*t)+.6*np.sin(2*np.pi*2920*t))*np.exp(-t*18)*.16
def pop(f0=420): t=tt(.09);return np.sin(2*np.pi*(f0*t+f0*4*t*t))*np.exp(-t*30)*.4
def ding(): t=tt(.9);return (np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*2637*t))*np.exp(-t*5)*.2
def bell(m=76,d=2.2):
    t=tt(d);return sum(np.sin(2*np.pi*f(m)*r*t)*np.exp(-t*k)*g for r,k,g in((1,1.6,1),(2.0,2.4,.6),(2.4,3,.45),(3.0,4,.3),(4.2,6,.2)))*.16
def popper(): x=fl(nz(.5),[700,9000],'band')*np.exp(-tt(.5)*9)*.55;t=tt(.12);x[:len(t)]+=np.sin(2*np.pi*(190*t-300*t*t))*np.exp(-t*30)*.9;return x
def scratch(): t=tt(.32);return fl(nz(.32),[500,4500],'band')*np.sin(np.pi*t/.32)*np.sign(np.sin(2*np.pi*(14*t)))*.4
def boom(d=1.6): t=tt(d);return np.sin(2*np.pi*(38*t+40*(1-np.exp(-t*9))/9))*np.exp(-t*2.6)*1.0
def glitch(d=.3):
    t=tt(d);h=np.repeat(rng.uniform(200,3200,int(d*60)+2),SR//60)[:len(t)];gate=np.repeat(rng.integers(0,2,int(d*45)+2),SR//45)[:len(t)];return np.sign(np.sin(2*np.pi*np.cumsum(h)/SR))*gate*.16*np.minimum(1,(d-t)/.03)
def heart(): t=tt(.6);h=lambda q:np.where(t>=q,np.sin(2*np.pi*58*(t-q))*np.exp(-np.maximum(0,t-q)*17),0);return h(0)+.7*h(.2)
def drone(d): t=tt(d);return (np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*58.3*t)+.4*np.sin(2*np.pi*82*t))*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.4)*.3
def key(): return fl(nz(.03),[1500,6000],'band')*np.exp(-tt(.03)*110)*.5
def crash(): x=fl(nz(1.1),[250,8000],'band')*np.exp(-tt(1.1)*5)*.8;b_=boom(1.1);return x+b_*.9
def skid(): t=tt(.5);return fl(nz(.5),[1700,2600],'band')*np.sin(np.pi*t/.5)*.6+np.sin(2*np.pi*(1500*t-500*t*t))*.12*np.sin(np.pi*t/.5)
def beep(f0=880,d=.12): t=tt(d);return np.sin(2*np.pi*f0*t)*np.minimum(1,(d-t)/.03)*.2
def paper(): return fl(nz(.18),[1500,8000],'band')*np.sin(np.pi*tt(.18)/.18)*.25
C=lambda i,k:c(i,min(k,len(T['seg'][i]['cap'])-1))
def phone():
    o=np.zeros(int(.62*SR))
    for a_ in(0,.3): t=tt(.26);x=(np.sin(2*np.pi*880*t)+np.sin(2*np.pi*1108*t))*np.sign(np.sin(2*np.pi*22*t))*.12*np.minimum(1,(.26-t)/.03);n=int(a_*SR);o[n:n+len(x)]+=x
    return o
def snore(): t=tt(1.1);return fl(nz(1.1),[90,420],'band')*np.sin(np.pi*t/1.1)**2*(.6+.4*np.sign(np.sin(2*np.pi*27*t)))*1.1
def shatter(): x=fl(nz(.7),[2500,12000],'band')*np.exp(-tt(.7)*8)*.7;t=tt(.7);return x+sum(np.sin(2*np.pi*f_*t)*np.exp(-t*k)*.08 for f_,k in((3100,9),(4200,12),(5300,14),(6700,17)))+slam()[:len(t)].sum()*0
def waves(d): t=tt(d);return fl(nz(d),[200,1600],'band')*(.5+.5*np.sin(2*np.pi*t/3.6-1))**2*.2*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.5)
def tada(t0):
    for k,m in enumerate((76,79,84,88)): A(bell(m),t0+k*.08,.8)
KEYW=re.compile(open(f'web/s_{R_}.js').read().split('KEY=/',1)[1].split('/;',1)[0])
for i,q in enumerate(T['seg']):
    if R_ in 'dnptuvwxyzolesf': A(whoosh(.6),q['s']-.3,.8);A(boom(1.2),q['s'],.35)
    else: A(rip(.3),q['s']-.12,1.1);A(whoosh(.35),q['s']-.15,1);
    for k,(a_,x_) in enumerate(zip(q['cap'],q['txt'])):
        if k==0: continue
        if KEYW.search(x_): A(slam(),a_,.75 if R_ not in 'dnptuvwxyzolesf' else .4);(A(paper(),a_-.05,1.2) if R_ not in 'dnptuvwxyzolesf' else A(bell(72+k*2),a_,.45))
        else: A(paper() if (k+i)%2 else pop(380+40*k),a_-.05,.9 if R_ not in 'dnptuvwxyzolesf' else .4,(-1)**k*.3)
A(boom(),0,1.4);A(slam(),.12,1.5)
if R_=='a':
    A(glitch(.3),.1,1);A(slam(),C(0,1),1.2);[A(phone(),C(0,1)+.15+k*.85,1.2) for k in range(2)];A(boom(),C(1,4),1.4);A(slam(),C(1,4)+.02,1.3);[A(tick(),C(1,4)-.2+k*.05,1.3) for k in range(16)];tada(C(2,5));[A(paper(),C(4,5)+k*.05,1,rng.uniform(-.6,.6)) for k in range(18)];A(crash(),C(5,4),.8);A(boom(),C(7,4)+.2,1.2);[A(phone(),S(9)+k*.9,1) for k in range(2)]
if R_=='b':
    A(slam(),C(0,1),1.5);A(boom(),C(0,1),1.5);[A(pop(330+18*k),C(1,1)-.35+k*.035,.7,(-1)**k*.4) for k in range(16)];[A(beep(740,.14),C(2,1)+k*.28,1) for k in range(3)];A(whoosh(.6),C(2,2)-.2,1.6);A(whoosh(.6),C(2,3)-.2,1.4);A(skid(),C(3,4),1);A(riser(1.3),C(4,3)-.4,1.3);A(glitch(.35),C(5,4),1.3);A(crash(),C(5,5)+.1,1.3);[A(tick(),C(7,2)-.4+k*.055,1.6) for k in range(14)];[A(slam(),C(9,3)+k*.1,.7) for k in range(3)]
if R_=='c':
    [A(coin(),.1+k*.06,1,rng.uniform(-.6,.6)) for k in range(26)];A(slam(),C(0,1),1.5);A(boom(),C(0,1),1.4);tada(C(1,1));A(drop(),C(2,1),1.4);A(slam(),C(2,1)+.1,1.2);A(riser(1.1),C(3,0)-.2,1.4);A(boom(2),C(3,1),1.6);A(drone(2.2),C(3,1),1.2);A(crash(),C(4,2),1);A(drop(),C(4,3),1.3);A(slam(),C(5,1),1.2);A(drop(),C(5,2),1.3);[A(tick(),C(7,3)+k*.05,1.4) for k in range(22)];A(boom(),C(7,4),1.4);A(rip(.5),C(8,2),1.6);A(crash(),C(9,3),.7)
if R_=='i':
    A(boom(),.1,1.2);A(rip(.25),.25,1.6);A(slam(),.33,1.6);A(whoosh(1),C(0,1),1.6);A(slam(),C(0,1)+.4,1);A(whoosh(.8),S(1),1.2);tada(C(1,2));A(whoosh(1.2),C(1,3),1.5);[A(tick(),C(1,4)+k*.05,1.4) for k in range(14)];A(slam(),S(2)+.2,1.5);A(slam(),C(2,1)+.1,1.3);A(slam(),C(2,2)+.1,1.3);[A(coin(),S(3)+k*.04,.8) for k in range(14)];[A(tick(),C(3,1)+.05+k*.1,2) for k in range(6)];A(drop(),C(3,3),1.4);A(slam(),C(3,3)+.1,1.5);[A(tick(),S(4)+.15+k*.22,2) for k in range(3)];A(slam(),C(4,1)+.2,1.4);A(boom(2),C(5,3),1.6);A(slam(),C(5,3),1.5);[A(coin(),C(6,2)+.1+k*.1,.9) for k in range(12)];A(whoosh(.5),C(7,2)-.1,1.5);A(crash(),C(7,2)+.35,1.7);A(boom(2),C(7,2)+.35,1.6);A(slam(),C(7,4)+.22,1.4);A(drop(),C(9,2),1.4);A(boom(),C(9,2),1.3);tada(C(10,1));A(crash(),C(10,3),.6);A(drop(),C(8,2),1.2);tada(C(8,1))
if R_=='g':
    A(boom(),.08,1.2);A(slam(),C(0,1),1.6);A(drop(),C(0,1),1.2);[A(tick(),C(0,1)+.4+k*.3,1.6) for k in range(5)];A(slam(),C(1,1)+.25,1.4);A(boom(),C(1,2),1.3);A(slam(),C(2,2)+.3,1.4);A(whoosh(1),C(2,4),1.3);A(slam(),C(3,2)+.25,1.5);A(boom(2),C(3,2),1.3);[A(tick(),C(4,1)+k*.3,1.8) for k in range(7)];[A(coin(),C(4,2)+k*.06,.9) for k in range(16)];A(slam(),C(4,3),1.1);A(slam(),C(5,3)+.12,1.4);A(boom(2),C(6,2),1.6);[A(drop(),C(6,2)+k*.09,.6) for k in range(6)];A(slam(),C(7,2)+.2,1.5);A(boom(),C(8,2),1.1);tada(C(9,1));A(crash(),C(9,3),.6)
if R_=='j':
    A(rip(.5),.05,1);A(boom(2),C(0,1),1.5);[A(tick(),C(0,1)+k*.05,1.3) for k in range(14)];A(drop(),C(1,1),1.3);A(boom(2),C(2,2)+.3,1.4);A(slam(),S(3)+.75,1.4);A(boom(),S(3)+.75,1.2);[A(tick(),C(3,1)+k*.05,1.4) for k in range(14)];[A(pop(300),S(4)+.5+k*.06,.6,(-1)**k*.5) for k in range(16)];A(pen(),C(4,2)+.6,2);A(riser(.9),C(5,3)-.9,1.1);A(boom(2),C(5,3)+.7,1.4);tada(C(7,1));A(drop(),C(8,3),1.2)
    e=E(10);[A(slam(),S(10)+.7+k*(e-S(10)-1.2)/6,.75) for k in range(6)];A(boom(2.5),C(10,2),1.2)
if R_=='k':
    A(riser(.6),0,1);A(slam(),C(0,1)+.4,1.7);A(boom(2),C(0,1)+.4,1.7);[A(tick(),C(1,2)+k*.05,1.4) for k in range(16)];tada(C(1,3));[A(pop(300+20*k),C(2,1)+k*.09,.6,(-1)**k*.5) for k in range(10)];A(crash(),C(2,2)+.45,1);A(boom(2),C(2,3),1.4);A(waves(2),C(3,1),2);tada(C(3,2));A(riser(1),C(4,1)-.1,1.3);A(boom(),C(4,1)+.6,1.4);A(drop(),C(4,2),1.4);[A(pop(420),C(5,1)+k*.06,.7) for k in range(12)];A(bell(84),C(5,3),1.4);A(drop(),C(6,1),1.5);A(slam(),C(6,3)+.05,1.5);A(boom(),C(7,2),1.3);[A(bell(72+k),C(9,1)+k*.05,.35) for k in range(12)];A(crash(),C(9,2)+.5,.7);A(riser(1.4),S(10),.9);A(boom(2.4),C(10,2),1.5)
if R_=='m':
    A(beep(660,.1),.05,1.2);A(beep(990,.12),.18,1.2);A(boom(2),C(0,1),1.7);[A(slam(),C(0,1)+k*.12,.8) for k in range(4)];[A(tick(),C(1,2)+k*.03,1.2) for k in range(20)];tada(C(1,3));A(drop(),C(2,2),1.4);[A(boing(),C(3,1)+k*.3,1) for k in range(4)];[A(tick(),C(4,3)+k*.08,1.5) for k in range(12)];A(ding(),C(4,4)+.15,1.6);A(crash(),C(5,3)+.35,1.1);A(shatter(),C(5,3)+.35,1);[A(beep(500+rng.integers(0,600),.07),C(5,4)+k*.12,.8) for k in range(7)];A(drop(),C(6,2),1.3);A(riser(.6),C(6,3),1);[A(slam(),C(7,1)+.1+k*.09,.55) for k in range(11)];A(boom(),C(7,1)+.3,1.3);tada(C(8,1));A(crash(),C(9,3)+.3,.9);A(boing(),C(10,1),1.2);A(ding(),C(10,2)+.15,1.6);A(boom(2),C(10,3),1.3);A(drone(2),C(10,4),1.6);A(heart(),C(10,4)+.5,2)
if R_=='n':
    A(riser(.8),0,1.2);A(boom(2),.1,1.5);A(waves(2),0,1.4);A(boom(2.2),C(0,2),1.6);A(drone(2),C(0,1),.8);A(riser(1),C(1,3)-.7,1.2);A(boom(2),C(1,3),1.4);A(whoosh(1.4),S(2)+.2,2);A(whoosh(1.2),C(2,1),1.8);A(waves(3),C(2,3),1.6);A(whoosh(1.4),C(3,1)-.2,2.2);A(waves(2),C(3,2),1.6);A(drone(2.4),S(4),1);A(waves(3),C(4,2),2.2);A(boom(2),C(4,3),1.3);A(drop(),C(5,1),1.2);[A(tick(),C(5,2)+.1+k*.1,2) for k in range(5)];[A(slam(),S(6)+.2+k*.09,.45) for k in range(15)];A(whoosh(1.8),S(7),3);[A(coin(),C(7,1)+k*.07,.3) for k in range(12)];A(waves(2),C(7,2),1.8);A(waves(3.5),S(9),2);A(drop(),C(9,2),1.4);[A(pop(700),C(9,2)+1.1+k*1.25,1.4) for k in range(3)];A(boom(2.2),C(9,3),1.5);tada(S(10)+.3)
if R_=='p':
    A(riser(.8),0,1.2);A(boom(2.4),.1,1.6);A(drone(3),0,.9);A(boom(2.2),C(0,2),1.5);A(riser(1),C(1,3)-.8,1.2);A(boom(2),C(1,3)+.3,1.4);A(whoosh(1.4),C(2,2),2);A(waves(3),C(2,3),1.6);A(whoosh(1.4),C(3,1)-.2,2.2);A(waves(2.4),C(3,2),1.6);A(drone(2.4),C(4,1),1);A(waves(3),C(4,3),2.2);A(boom(2),C(4,4),1.3);A(drop(),C(5,2),1.2);A(boom(2.2),C(6,1),1.5);[A(tick(),C(6,1)+k*.05,1.3) for k in range(18)];[A(slam(),S(7)+.2+k*.09,.4) for k in range(15)];A(whoosh(1.8),S(8),3);A(waves(2),C(8,2),1.8);A(bell(76),C(10,1),1);A(bell(79),C(10,2),1);A(bell(83),C(10,3),1);A(waves(3.5),S(11),2);A(drop(),C(11,2),1.4);[A(pop(700),C(11,2)+1.1+k*1.25,1.4) for k in range(3)];A(boom(2.2),C(11,3),1.5);tada(S(12)+.3)
if R_=='q':
    A(boom(2),.05,1.6);A(riser(.8),.2,1);A(slam(),C(0,2)+.1,1.6);A(boom(2),C(0,2)+.1,1.5);A(whoosh(.8),C(1,1),1.4);tada(C(1,2));A(drop(),C(2,3),1.4);[A(slam(),C(3,k),.8) for k in(1,2,3)];[A(tick(),C(4,2)+k*.09,1.5) for k in range(16)];A(crash(),C(5,3)+.35,.9);A(shatter(),C(5,3)+.35,.9);A(drop(),C(6,2),1.3);A(riser(.6),C(6,3),1);A(riser(1),C(7,3)-.4,1.3);[A(coin(),C(7,3)+k*.06,.7) for k in range(14)];[A(slam(),C(8,1)+.1+k*.09,.5) for k in range(11)];A(boom(2),C(8,2),1.4);tada(C(9,1));A(crash(),C(9,3)+.3,.7);A(bell(76),C(10,2),1.2);A(ding(),C(11,1)+.15,1.4);A(boom(2),C(11,2),1.3);A(drone(2.6),C(11,3),1.4);A(heart(),C(11,4)+.3,2)
if R_=='r':
    A(riser(.7),0,1);A(slam(),C(0,1)+.4,1.7);A(boom(2),C(0,1)+.4,1.7);tada(C(0,2)+.1);[A(tick(),C(1,3)+k*.05,1.4) for k in range(20)];A(whoosh(.6),C(2,1),1.4);A(crash(),C(2,2)+.45,1);A(boom(2),C(2,3),1.4);A(waves(2),C(3,1),2);tada(C(3,2));A(riser(1),C(4,1),1.3);A(boom(),C(4,1)+.6,1.4);A(drop(),C(4,2),1.4);[A(pop(420),C(5,1)+k*.06,.7) for k in range(12)];A(bell(84),C(5,3),1.4);A(whoosh(.8),C(6,2),1.2);tada(C(6,3));A(drop(),C(7,1),1.5);A(slam(),C(7,3)+.05,1.5);A(boom(),C(8,3),1.3);[A(slam(),C(9,k),.6) for k in(1,3)];[A(bell(72+k),C(10,1)+k*.05,.35) for k in range(12)];A(crash(),C(10,2)+.5,.7);A(riser(1.4),S(11),.9);A(boom(2.4),C(11,3),1.5)
if R_=='h':
    A(drop(),.05,1.6);A(boom(2),.1,1.5);tada(C(0,1));[A(tick(),C(1,1)+k*.05,1.4) for k in range(15)];tada(C(1,2));A(drop(),C(2,1),1.4);A(crash(),C(2,2),.9);[A(coin(),C(3,1)+k*.09,.7) for k in range(14)];[A(slam(),C(4,2)+k*.16,.8) for k in range(3)];A(riser(1),S(5)-.7,1.2);A(boom(),S(5),1.5);[A(coin(),C(5,2)+k*.06,.9) for k in range(18)];[A(tick(),C(6,1)+k*.09,2) for k in range(7)];A(slam(),C(6,3)+.1,1.4);A(drop(),C(7,1),1.5);A(boom(2),C(7,1),1.4);[A(coin(),C(8,2)+k*.12,.7) for k in range(9)];tada(C(9,1));A(crash(),C(9,3),.6)
if R_=='d':
    A(drone(3),0,.8);A(whoosh(1.4),0,1.4);A(boom(2),C(0,1)+.02,1.8);A(slam(),C(0,1),1.5);[A(glitch(.14),C(0,1)+.25+k*.16,.8,(-1)**k*.5) for k in range(6)];A(drop(),C(1,3),1.3);A(boom(),C(1,2),1.2);[A(tick(),C(2,1)+k*.055,1.3) for k in range(17)];tada(C(2,3));A(riser(1),C(3,3)-.8,1.3);A(boom(2),C(3,3),1.5);A(waves(E(4)-S(4)),S(4),1);A(boom(2),C(4,1),1.2);tada(C(5,1));A(crash(),C(5,3),.6);[A(bell(m_),t_,.9) for m_,t_ in((76,S(6)+.1),(79,C(6,2)),(84,C(6,4)))];A(boom(2),C(7,2),1.5);A(crash(),C(7,3),1.4);A(shatter(),C(7,3),1.4);[A(tick(),C(8,2)+k*.25,1.6) for k in range(12)];[A(coin(),S(9)+.1+k*.07,.8) for k in range(14)];A(boom(),C(9,2),1.1);tada(S(11)+.3)
if R_=='t':
    A(riser(.8),0,1.1);A(drone(3),0,.7);A(boom(2.2),C(0,1),1.5);[A(beep(620+140*(k%3),.16),C(0,1)+.15+k*.26,.9,(-1)**k*.4) for k in range(7)];[A(pop(300+18*k),C(1,1)+.3+k*.07,.6) for k in range(10)];A(boom(2),C(2,0),1);A(waves(3),C(2,2),1.8);[A(beep(880,.12),C(2,3)+k*.2,.8) for k in range(5)];A(riser(.9),C(4,1),1.2);A(boom(2),C(4,3),1.3);[A(tick(),C(5,2)+k*.16,1.6) for k in range(4)];A(ding(),C(5,3)+.6,1.5);A(beep(980,.2),C(6,0)+.5,1);A(beep(980,.2),C(6,1)+.2,1);tada(C(7,3));A(slam(),C(9,2),.8);[A(bell(72+k*2),C(10,1)+k*.1,.7) for k in range(7)];[A(tick(),S(11)+k*.09,1) for k in range(24)];A(whoosh(1),C(11,1),1.6);A(boom(2.4),C(11,2),1.3);A(waves(3),C(11,3),1.2);tada(S(12)+.3)
if R_=='u':
    A(waves(3),0,1.8);A(riser(.8),0,1);A(whoosh(1),C(0,1)+1,1.6);A(boom(2),C(0,2),1.6);A(slam(),S(2)+.5,.9);[A(tick(),C(2,1)+k*.085,1.6) for k in range(13)];A(heart(),C(3,1),1.6);A(boom(2.2),C(3,2),1.6);A(drop(),C(3,3),1.3);A(riser(.9),C(4,1),1.1);[A(bell(76+k),C(4,2)+k*.05,.35) for k in range(12)];[A(glitch(.1),C(5,1)+k*.16,.6) for k in range(5)];A(ding(),C(5,2)+.6,1.3);A(slam(),C(5,3)+.2,1.2);[A(key(),C(6,1)+k*.11,1.2) for k in range(10)];[A(key(),C(6,2)+.4+k*.1,1.2) for k in range(10)];[A(pop(340+8*k),C(7,1)+k*.025,.4) for k in range(30)];A(slam(),C(7,3),1.2);tada(C(8,1));A(whoosh(.7),C(8,3),1.3);A(drone(2.6),S(9),1.2);A(boom(2),C(9,1),1.1);A(slam(),C(9,2)+.5,1);[A(drop(),C(9,3)+.2+k*.2,.6) for k in range(3)];A(waves(4),S(11),2.2);A(whoosh(1.2),C(11,1),1.4);A(boom(2.2),C(11,3),1.2);tada(S(12)+.3)
if R_=='v':
    A(riser(.8),0,1.2);A(boom(2.2),C(0,1),1.8);A(slam(),C(0,1),1.5);[A(glitch(.09),C(0,1)+.1+k*.17,.9,(-1)**k*.5) for k in range(6)];tada(C(0,2));A(drone(2.4),C(1,3),1);[A(glitch(.08),C(2,1)+k*.2,.8) for k in range(5)];[A(pop(320+10*k),C(2,2)+k*.03,.4) for k in range(30)];[A(tick(),C(3,2)+k*.035,1.2) for k in range(24)];A(boom(2),C(4,3),1.6);A(riser(.7),C(5,1)-.1,1);A(drop(),C(5,2),1.4);[A(slam(),C(6,k),.7) for k in(1,2,3)];[A(coin(),S(7)+k*.08,.7) for k in range(16)];A(riser(.8),C(7,1)-.1,1);A(slam(),C(7,3),1.3);[A(coin(),C(8,1)+k*.05,.6) for k in range(18)];[A(tick(),C(8,2)+k*.2,1.8) for k in range(14)];A(ding(),S(9),1.4);[A(coin(),S(10)+k*.1,.5) for k in range(12)];A(ding(),C(10,1),1.2);A(ding(),C(10,2),1.2);A(boom(2),C(10,3),1.4);tada(C(11,1));A(waves(2),C(11,2),1.6);A(boom(2),C(11,3),1.4);A(whoosh(1),C(12,2),1.4);[A(pop(260),C(12,3)+k*.06,.6) for k in range(9)];tada(S(13)+.3)
if R_=='w':
    A(riser(.7),0,1);A(ding(),.15,1.2);[A(tick(),C(0,1)+k*.03,1) for k in range(26)];A(slam(),C(0,2),1.3);[A(coin(),C(0,2)+k*.05,.7) for k in range(18)];A(riser(.7),C(1,1)-.1,1);tada(C(1,1));A(slam(),C(1,2),1);[A(whoosh(.35),C(2,2)+k*.3,1.1) for k in range(3)];[A(whoosh(.35),C(2,3)+k*.3,1.1) for k in range(3)];[A(bell(74+k%7),C(3,1)+k*.07,.3) for k in range(14)];A(drop(),C(3,3)+.4,1.5);A(pop(500),C(4,1)+.4,1.3);A(ding(),C(4,2),1.2);[A(tick(),C(5,1)+k*.12,1.6) for k in range(11)];[A(coin(),C(6,3)+k*.08,.6) for k in range(16)];[A(slam(),C(7,3)+.1+k*.05,.35) for k in range(12)];[A(pop(300+8*k),C(8,2)+k*.022,.4) for k in range(50)];A(boom(2),C(8,3),1.4);A(paper(),C(9,2),2);A(slam(),C(9,2)+.05,1);tada(C(10,1));A(waves(2.4),C(10,2),1.5);A(drop(),C(10,3),1.3);A(bell(76),C(11,2),1.2);A(bell(83),C(11,3),1.2);tada(S(12)+.3)
if R_=='e' and 0:
    A(riser(.9),0,1.2);A(crash(),.35,1);A(boom(2.4),.4,1.6);A(whoosh(1.4),.3,1.6);A(whoosh(1.6),C(0,1)-.2,2);A(drone(3),C(0,1),.8);[A(tick(),C(0,2)+k*.045,1.3) for k in range(20)];A(waves(2.6),C(0,3),2.4);A(boom(2.2),C(0,3),1.3);A(boom(2),C(1,1),1.2);A(beep(880,.1),C(2,2)+.1,1);A(beep(880,.1),C(2,2)+.5,1);A(slam(),C(2,1)+.4,1);A(whoosh(1.2),C(4,0),1.6);A(waves(2.6),S(5),2);A(drop(),C(5,0)+.6,1);A(boom(2),C(5,1),1.3);tada(C(5,2));A(drone(3),S(6),.7);A(boom(1.6),S(6)+1,.9);A(waves(3),S(7),1.6);A(boom(2.2),C(7,1),1.3);A(waves(4),C(9,1),2.6);A(boom(2.4),C(9,1),1.5);A(crash(),S(10)+.9,1.1);A(crash(),S(10)+1.5,.8);A(waves(3),C(10,2),2);A(waves(3),C(11,3),2.2);A(boom(2),C(11,3),1.3);[A(bell(76+k),C(12,3)+k*.12,.35) for k in range(10)];tada(S(13)+.2)
if R_=='s' and 0:
    A(riser(1.2),0,1.4);A(boom(2.4),.1,1.6);A(drone(3),0,1);[A(tick(),.2+k*.06,1.2) for k in range(20)];A(boom(2.2),C(0,1),1.3);A(boom(2),C(0,2),1.4);A(slam(),C(1,2),1);A(drop(),C(2,2),1.2);A(boom(2),C(2,3),1.3);A(waves(3),C(3,1),1.8);A(waves(2.6),C(3,3),2.2);A(paper(),S(4)+.1,2);A(slam(),C(4,1)+.3,1.1);A(boom(2.2),C(4,2),1.4);[A(pop(420+9*k),C(5,1)+k*.03,.5) for k in range(28)];A(ding(),C(5,2)+.45,1.2);[A(pop(300),C(5,3)+.4+k*.12,1) for k in range(7)];[A(tick(),C(6,1)+k*.03,1) for k in range(26)];[A(tick(),C(6,2)+k*.025,1) for k in range(36)];A(riser(1),C(7,2)-.3,1.2);A(boom(2),C(7,2)+.7,1.4);A(drone(3),C(8,2),.9);A(bell(64,3),C(9,1),1.6);tada(C(10,2));A(boom(2),C(11,1),1.1);[A(ding(),C(11,2)+k*.4,.9) for k in range(3)];A(phone(),C(12,4)+.1,1.1);A(phone(),C(12,4)+1,1);tada(S(13)+.2)
if R_=='f' and 0:
    A(drop(),.5,1.4);A(riser(.9),0,1);A(boom(2.2),.1,1.4);A(heart(),.2,2);A(heart(),1.1,2);A(slam(),.7,1.7);A(boom(2),C(0,2),1.3);A(paper(),S(1)+.05,2);A(slam(),C(1,1)+.1,1.3);[A(pop(300+4*k),C(1,2)+k*.012,.35) for k in range(60)];A(heart(),S(2),2);A(heart(),S(2)+.9,1.6);A(whoosh(1),C(2,1),1.6);[A(bell(76+k*2),C(2,2)+.2+k*.15,.7) for k in range(5)];[A(beep(700+90*k,.09),C(2,3)+k*.38,.8) for k in range(4)];[A(tick(),C(3,2)+k*.3,1.8) for k in range(6)];[A(pop(420),C(4,3)+.1+k*.1,1) for k in range(8)];[A(ding(),C(5,2)+k*.25,1) for k in range(2)];A(boom(2.4),C(6,2),1.6);A(paper(),C(6,3),2.2);A(boom(2),C(6,3),1);A(slam(),C(7,1),1);[A(ding(),C(7,3)+k*.15,1) for k in range(2)];A(drop(),C(8,3),1.4);A(slam(),C(9,1),1.1);[A(pop(400+20*k),C(10,2)+k*.08,1) for k in range(7)];[A(slam(),C(10,2)+1.1+k*.2,.7) for k in range(2)];A(coin(),S(11)+.2,1.4);A(slam(),C(11,1)+.4,1.1);A(drone(3),S(12),.8);A(heart(),C(12,2),2);A(heart(),C(12,2)+.9,2);tada(S(13)+.2)
v,sr=sf.read(f'voice-{R_}.wav');v=np.interp(np.arange(N)/SR,np.arange(len(v))/sr,v)
v=fl(v,75,'high');v=v+.22*fl(v,[2500,6500],'band')
env=np.sqrt(np.maximum(fl(v*v,9,'low',1),1e-9));ref=np.percentile(env[env>.02],70);g=np.where(env>ref,(ref/env)**.45,1);v=v*g;v/=np.abs(v).max()
e2=np.sqrt(np.maximum(fl(v*v,4,'low',1),0));duck=1-.55*np.clip(e2/.12,0,1)
mus/=np.abs(mus).max();fx/=np.abs(fx).max()
o=v[:,None]*.85+mus*(.30 if R_ not in 'dnptuvwxyzolesf' else .4)*duck[:,None]+fx*.42
fade=np.ones(N);k=int(.7*SR);fade[-k:]=np.linspace(1,0,k)**1.3;o*=fade[:,None];o=np.tanh(o*1.05)
sf.write(f'mix-{R_}.wav',o,SR);print('voice/music rms',np.sqrt(np.mean((v*.85)**2)),np.sqrt(np.mean((mus*.3*duck[:,None])**2)),np.sqrt(np.mean((fx*.42)**2)))

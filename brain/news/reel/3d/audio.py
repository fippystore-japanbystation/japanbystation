import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;T=json.load(open('web/timing.json'));N=int((T['end']+.1)*SR);rng=np.random.default_rng(5)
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
BPM=104;b=60/BPM;bar=4*b
prog=[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])]
def clap(): return fl(rng.standard_normal(int(.12*SR)),[900,5200],'band')*np.exp(-tt(.12)*38)
t=0;i=0
while t<T['end']-1.6:
    r,ch=prog[i%4];quiet=c(7,0)<=t<c(7,5)-1;big=S(0)<=t<E(0) or S(3)<=t<E(3) or S(5)<=t<E(5);end=t>=S(9)
    for k in range(8):
        m=[r,ch[0],ch[2],ch[1],r+7,ch[1],ch[2],ch[0]][k]
        if quiet and k%4: continue
        add(mus,pluck(m+12,.32,4),t+k*b/2,.26 if k%2==0 else .17,(-1)**k*.45)
    if not quiet:
        for k in(0,1.5,2,3.5): add(mus,bass(r-12 if r>43 else r),t+k*b,.32)
        for k in(0,2): add(mus,kick(),t+k*b,.4)
        for k in(1,3): add(mus,clap(),t+k*b,.13,.1)
        for k in range(8): add(mus,hat(),t+(k+.5*(k%2)*.3)*b/2,.06 if k%2 else .03,.35)
    if big or end:
        for k,mm in((0,ch[2]+12),(1,ch[1]+12),(1.5,ch[2]+12),(2.5,ch[0]+24),(3,ch[2]+12)): add(mus,pluck(mm+12,.6,3),t+k*b,.11,-.2+k*.15)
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
A(boom(),.86,1.6);A(slam(),.86,1.3);A(whoosh(.3),.62,1.6);A(boom(),0,1.5);A(slam(),0,1.4);A(glitch(.35),.02,1.6);A(whoosh(.35),.1,1.3);A(slam(),C(0,1),1);A(glitch(.18),C(0,2)-.05,1.2);[A(key(),C(0,2)+k*.11,1.1,(-1)**k*.2) for k in range(14)]
A(whoosh(),S(1)-.15);A(pop(),C(1,1));A(boom(1.),C(1,3),.8);[A(pop(330+18*k),C(1,3)-.05+k*.026,.45,(-1)**k*.4) for k in range(17)];[A(pluck(m,.6,4),C(1,5)-.05+k*.08,.5) for k,m in enumerate((72,76,79,84))];[A(bell(m),C(1,6)+k*.15,1) for k,m in enumerate((76,79,84))];A(popper(),C(1,6),.8)
A(drone(E(2)-S(2)+.3),S(2)-.05,1);[A(heart(),S(2)+k*.85,1.3) for k in range(4)];A(boom(),C(2,2),1.3);A(glitch(.22),C(2,2),1)
A(whoosh(.5),S(3)-.2,1.2);A(boom(1.2),C(3,1),1);A(ding(),C(3,1),1);A(riser(.7),C(3,3)-.6,1);A(slam(),C(3,3),.8)
A(slam(),S(4),.8);[A(paper(),C(4,1)+k*.1,1,rng.uniform(-.6,.6)) for k in range(14)];[A(slam(),C(4,k),.6) for k in(3,4,5)];A(ding(),C(4,6),.8)
A(slam(),S(5),.8);A(bell(81),C(5,2),1);A(boom(1.),C(5,3),.8);[A(pop(400+45*k),C(5,4)-.1+k*.1,1,(-1)**k*.4) for k in range(7)];A(slam(),C(5,4)+.1,.8)
A(slam(),S(6),.8);A(ding(),C(6,1),1);A(whoosh(.4),C(6,2)-.2,1);A(drop(),C(6,3)-.05,1.2);A(boom(),C(6,4),1.1)
A(whoosh(),S(7)-.1);A(slam(),C(7,1),1);A(pop(),C(7,3));A(beep(880),C(7,5),1.2);A(riser(.9),C(7,7)-.9,1.2);A(boom(),C(7,7),1.4);A(slam(),C(7,7),.9)
A(slam(),S(8),.9);A(whoosh(.5),C(8,3)-.2,1);A(skid(),C(8,4),1.1);A(crash(),C(8,5)+.1,1.4)
A(whoosh(),S(9)-.1);A(glitch(.3),C(9,1),1.1);A(boom(1.),C(9,2),1);A(slam(),C(9,3),.9);A(boom(1.),C(9,4),1)
A(whoosh(),S(10)-.1);A(ding(),C(10,2),.8);A(pop(500),C(10,3),1.3);A(slam(),C(10,3),.6);A(pop(400),C(10,5),1.3);A(slam(),C(10,5),.6)
A(whoosh(),S(11)-.1);A(pop(),C(11,1));A(bell(84),C(11,2),1);A(popper(),C(11,2),.7)
v,sr=sf.read('voice.wav');v=np.interp(np.arange(N)/SR,np.arange(len(v))/sr,v)
v=fl(v,75,'high');v=v+.22*fl(v,[2500,6500],'band')
env=np.sqrt(np.maximum(fl(v*v,9,'low',1),1e-9));ref=np.percentile(env[env>.02],70);g=np.where(env>ref,(ref/env)**.45,1);v=v*g;v/=np.abs(v).max()
e2=np.sqrt(np.maximum(fl(v*v,4,'low',1),0));duck=1-.55*np.clip(e2/.12,0,1)
mus/=np.abs(mus).max();fx/=np.abs(fx).max()
o=v[:,None]*.85+mus*.30*duck[:,None]+fx*.42
fade=np.ones(N);k=int(.7*SR);fade[-k:]=np.linspace(1,0,k)**1.3;o*=fade[:,None];o=np.tanh(o*1.05)
sf.write('mix.wav',o,SR);print('voice/music rms',np.sqrt(np.mean((v*.85)**2)),np.sqrt(np.mean((mus*.3*duck[:,None])**2)),np.sqrt(np.mean((fx*.42)**2)))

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
BPM=112;b=60/BPM;bar=4*b
prog=[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])]
def clap(): return fl(rng.standard_normal(int(.12*SR)),[900,5200],'band')*np.exp(-tt(.12)*38)
t=0;i=0
while t<T['end']-1.6:
    r,ch=prog[i%4];quiet=S(4)<=t<E(4)-.6;big=S(8)<=t<E(8) or S(10)<=t<E(10);end=t>=S(12)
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
A(slam(),.02,.6);A(drop(),c(0,1)-.12,1.5);A(slam(),c(0,1)+.1);A(whoosh(.3),c(0,2)-.18);A(slam(),c(0,2)+.08,.7);[A(coin(),c(0,3)-.05+k*.17,1.3) for k in range(3)]
A(whoosh(),S(1)-.15);A(riser(1.1),c(1,2)-.5);A(slam(),c(1,3)+.08,.9);A(drop(),c(1,4)+.15,1.6);A(drop(),c(1,4)+.75,1.1);A(slide(),c(1,5)-.05);A(boing(),c(1,6)+.15,.8)
A(whoosh(),S(2)-.15);A(slide(),c(2,1)-.05);A(slam(),c(2,2)+.08,1.2);A(whoosh(),c(2,3)-.15);A(slide(),c(2,4)-.05);[A(tick(),c(2,5)-.05+k*.05,.6) for k in range(11)];A(slam(),c(2,5)+.55,.7)
A(whoosh(.5),S(3)-.2);[A(pop(380+60*k),c(3,k),1) for k in range(4)];[A(tick(),c(4,1)-.05+k*(c(4,2)-c(4,1))/3,2.2) for k in range(3)];A(slam(),c(4,2)+.4,1)
A(slide(),S(5)-.05);[A(pop(500),x+.05,.8) for x in(c(5,1),c(5,3),c(5,4))];[A(pen(.25),x+.1) for x in(c(5,1),c(5,3),c(5,4))];A(slam(),c(5,5)+.08,.8)
A(whoosh(),S(6)-.1);A(slide(),c(6,1)-.05);A(whoosh(),c(6,4)-.15);A(slam(),c(6,5)+.05,.7);[A(coin(),c(6,6)+.9*(1-(1-k/14)**.5),.7) for k in range(14)];A(whoosh(),c(6,7)-.1);[A(coin(),c(6,8)+.6*k/9,.5) for k in range(9)]
A(whoosh(),S(7)-.1);A(slide(),c(7,2)-.05);A(drop(),c(7,2)+.35,.8);A(slide(),c(7,3)-.05);[A(coin(),c(7,4)+k*.055,.9) for k in range(16)];A(slam(),c(7,4)+.1,.9);[A(slide(),c(7,k)-.05,1.2) for k in(5,6,7)];A(slam(),c(7,8)+.08,1.2)
A(whoosh(),S(8)-.1);A(slam(),c(8,1)+.08,1.1);A(slide(),c(8,3)-.05);[A(pop(300+rng.integers(0,260)),c(8,5)-.02+k*.038,.45,rng.uniform(-.6,.6)) for k in range(24)];A(slide(),c(8,6)-.05,1.3);A(whoosh(.7),c(8,8)-.15,1.5);[A(pop(560-14*k),c(8,8)-.05+k*.04,.4) for k in range(15)];A(slam(),c(8,8)+.85,.9)
A(slam(),S(9)+.02,.7);A(slam(),c(9,1)+.05,1);A(drop(),c(9,2)+.05,1.4);A(slam(),c(9,2)+.05,.5);A(riser(1),c(9,4)-.05,1.2);A(boing(),c(9,5),1.2)
A(slide(),S(10)-.05,1.3);A(pop(),c(10,1));A(pop(520),c(10,2));A(riser(.75),c(10,3)+.05,1.5);A(ding(),c(10,3)+.85,1.2);[A(pop(240),c(10,4)+.35+k*.62,1.1) for k in range(2)];A(slam(),c(10,5)+.08,1.2)
A(slam(),S(11),.7);A(slam(),c(11,3)+.05,.9);A(pop(),c(11,5));A(whoosh(),S(12)-.1);A(slam(),S(12)+.05,.6);A(slide(),c(12,1)-.05);A(slam(),c(12,2)+.08,.9);A(slam(),c(12,3)+.08,.9);A(ding(),c(12,4),1)
A(whoosh(),S(13)-.1);A(pop(),c(13,1));A(pop(700),c(13,2)+.42,1.6);A(ding(),c(13,2)+.5,1.3)
v,sr=sf.read('voice.wav');v=np.interp(np.arange(N)/SR,np.arange(len(v))/sr,v)
v=fl(v,75,'high');v=v+.22*fl(v,[2500,6500],'band')
env=np.sqrt(np.maximum(fl(v*v,9,'low',1),1e-9));ref=np.percentile(env[env>.02],70);g=np.where(env>ref,(ref/env)**.45,1);v=v*g;v/=np.abs(v).max()
a,b_=int(S(3)*SR),int((E(3)+.2)*SR);ir=rng.standard_normal(int(.35*SR))*np.exp(-tt(.35)*16);ir=fl(ir,[300,5000],'band');w=fftconvolve(v[a:b_],ir)[:b_-a];v[a:b_]=v[a:b_]*.92+w/np.abs(w).max()*.13
e2=np.sqrt(np.maximum(fl(v*v,4,'low',1),0));duck=1-.55*np.clip(e2/.12,0,1)
mus/=np.abs(mus).max();fx/=np.abs(fx).max()
o=v[:,None]*.85+mus*.30*duck[:,None]+fx*.42
fade=np.ones(N);k=int(.7*SR);fade[-k:]=np.linspace(1,0,k)**1.3;o*=fade[:,None];o=np.tanh(o*1.05)
sf.write('mix.wav',o,SR);print('voice/music rms',np.sqrt(np.mean((v*.85)**2)),np.sqrt(np.mean((mus*.3*duck[:,None])**2)),np.sqrt(np.mean((fx*.42)**2)))

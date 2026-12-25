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
BPM=96;b=60/BPM;bar=4*b
prog=[(38,[62,65,69]),(34,[62,65,70]),(43,[62,67,70]),(33,[61,64,69])]
t=0;i=0
while t<T['end']-2.2:
    r,ch=prog[i%4];fun=S(4)-.2<=t<S(6)-.3;hot=S(10)<=t<S(12);thin=t<c(0,4)-.2 or S(9)<=t<S(10)
    if fun:
        for k in range(8):
            if k%2==0 or k==5: add(mus,pluck([r+12,ch[0],ch[1],ch[2]][k//2%4]+12,.35,3),t+k*b/2,.16,(-1)**k*.4)
    else:
        add(mus,strings(ch,bar+.9),t,.07 if not hot else .1)
        for k in range(8):
            if not(thin and k%2): add(mus,bass(r),t+k*b/2,.34 if k in(0,3,6) else .2)
        if not thin:
            for k in(0,2.5): add(mus,kick(),t+k*b,.42)
            for k in range(16): add(mus,hat(),t+k*b/4,.05 if k%4 else .09,.3)
        for k,m in((0,ch[2]),(1.5,ch[1]),(3,ch[0])): add(mus,pluck(m+(12 if hot else 0)),t+k*b,.13,-.3+k*.2)
    t+=bar;i+=1
add(mus,pluck(38,2.6),T['end']-2.3,.4);add(mus,strings([50,57,62,65],2.4),T['end']-2.35,.12)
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
A(slam(),.12,.7);A(slam(),c(0,1)+.33);A(rip(.3),c(0,4)-.2,.5);A(slam(),c(0,4)-.1,.45);A(slide(),S(1)-.05)
A(riser(c(1,4)-c(1,3)+.3),c(1,3)-.05);[A(tick(),c(1,0)+.4+k*.16,.5) for k in range(14)];A(slam(),c(1,4)+.25,.6)
A(whoosh(),S(2)-.15);A(pen(),c(2,2));A(whoosh(),E(2)-.05,.8);A(slide(),c(3,1)-.02,1.3);A(drop(),c(3,3));A(pen(.25),c(3,3)+.25);A(slam(),c(3,3)+.75,.6)
A(whoosh(.5),S(4)-.2);A(slide(),S(4),1.4);A(slide(),c(5,1),1.2);A(slide(),c(5,2)+.12,1.2);A(slide(),c(5,3)-.05);A(pen(.65),c(5,4)-.05);A(slam(),c(5,4)+.78,.9)
A(whoosh(),S(6)-.15);[A(slide(),c(6,k)-.08) for k in(1,2,3)];A(slam(),c(6,4)+.06,.5);[A(tick(),c(6,6)-.1+.9*(1-(1-k/22)**.5),.5) for k in range(22)];A(slam(),c(6,7)+.06,.6);A(slam(),c(6,8)+.02)
A(whoosh(),S(7)-.05,.7);A(slam(),c(7,1)+.06);A(slide(),c(7,2)-.05,1.2);[A(tick(),c(7,3)-.1+.8*k/20,.5) for k in range(20)];A(slam(),c(7,4)+.05,.8);A(pen(),c(7,5));A(whoosh(),c(7,6)-.15);A(rip(.25),c(7,7),.9);A(slam(),c(7,7)+.12,.8);A(slam(),c(7,7)+.3,.6)
A(whoosh(),S(8)-.15);A(slide(),c(8,1)-.05,1.3);A(rip(),c(8,3)-.05,1);A(pen(.35),c(8,5));A(slam(),c(8,6)+.36,.9)
A(riser(1.2),c(9,1)-1.2);A(slam(),c(9,1)+.05,1.25)
A(slide(),S(10)-.05,1.3);A(pen(.7),c(10,2));A(pen(1.),c(10,3),.7);A(pen(1.4),c(10,5),.8);A(slam(),c(10,7)+.06,.7);A(slam(),c(10,8)+.06,.9)
A(whoosh(),S(11)-.15);[A(slam(),x+.04,.8) for x in(c(11,1),c(11,2),c(11,2)+.42)];A(rip(.2),c(11,2)+.42,.6);[A(tick(),c(11,4)-.35+k*.16,.9) for k in range(5)];A(slam(),c(11,4)+.06,.5);A(whoosh(),c(11,6)+.4,1)
A(slam(),S(12),.6);A(slide(),c(12,1)-.05,1.6);A(slam(),c(12,1)+.1,.7);A(slam(),c(12,3)+.1,.9)
A(slide(),S(13));A(rip(.3),S(13)+.45,.7);A(rip(.3),S(13)+.9,.7);A(slam(),c(13,1)+.06,.9);A(whoosh(),c(13,2)-.15);A(slam(),c(13,3)+.06,.7);A(slam(),T['end']-2.25,.9)
v,sr=sf.read('voice.wav');v=np.interp(np.arange(N)/SR,np.arange(len(v))/sr,v)
v=fl(v,75,'high');v=v+.22*fl(v,[2500,6500],'band')
env=np.sqrt(np.maximum(fl(v*v,9,'low',1),1e-9));ref=np.percentile(env[env>.02],70);g=np.where(env>ref,(ref/env)**.45,1);v=v*g;v/=np.abs(v).max()
a,b_=int(S(4)*SR),int((E(4)+.3)*SR);ir=rng.standard_normal(int(.35*SR))*np.exp(-tt(.35)*16);ir=fl(ir,[300,5000],'band');w=fftconvolve(v[a:b_],ir)[:b_-a];v[a:b_]=v[a:b_]*.92+w/np.abs(w).max()*.13
e2=np.sqrt(np.maximum(fl(v*v,4,'low',1),0));duck=1-.55*np.clip(e2/.12,0,1)
mus/=np.abs(mus).max();fx/=np.abs(fx).max()
o=v[:,None]*.85+mus*.30*duck[:,None]+fx*.42
fade=np.ones(N);k=int(.7*SR);fade[-k:]=np.linspace(1,0,k)**1.3;o*=fade[:,None];o=np.tanh(o*1.05)
sf.write('mix.wav',o,SR);print('voice/music rms',np.sqrt(np.mean((v*.85)**2)),np.sqrt(np.mean((mus*.3*duck[:,None])**2)),np.sqrt(np.mean((fx*.42)**2)))

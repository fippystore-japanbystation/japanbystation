import numpy as np,cv2
rng=np.random.default_rng(12);W,H=1500,1240
def bl(x,s): return cv2.GaussianBlur(x,(0,0),s)
# silhouettes
def poly(p,k=26):
    m=np.zeros((H,W),np.uint8);p=np.array(p,np.float32);n=len(p);o=[]
    for i in range(n):
        a,b,c,d=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
        for t in np.linspace(0,1,k,endpoint=False): o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    cv2.fillPoly(m,[np.array(o,np.int32)],255,cv2.LINE_AA);return m.astype(np.float32)/255
cere=poly([(120,560),(150,390),(270,240),(450,140),(680,90),(930,105),(1150,180),(1310,310),(1385,470),(1370,610),(1270,690),(1130,715),(1040,770),(900,850),(730,860),(620,800),(520,740),(380,740),(230,700)])
cb=poly([(860,850),(980,770),(1130,730),(1270,745),(1310,830),(1250,930),(1120,985),(980,970),(885,920)])
stem=poly([(760,820),(880,830),(930,950),(960,1090),(980,1200),(860,1210),(840,1080),(790,950)])
def laby(n,s,seed,ax=1.0):
    r=np.random.default_rng(seed);x=r.standard_normal((H//2,W//2)).astype(np.float32)
    for _ in range(n):
        a=cv2.GaussianBlur(x,(0,0),s,sigmaY=s*ax);b=cv2.GaussianBlur(x,(0,0),s*1.7,sigmaY=s*1.7*ax);x=np.tanh((a-b)*9)
    return cv2.resize(x,(W,H),interpolation=cv2.INTER_CUBIC)
g1=laby(70,12,3);g2=laby(50,5.4,5,.4)
def dome(m,s): d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5);return np.sqrt(np.clip(d/s,0,1))
# big fissures
fis=np.zeros((H,W),np.float32)
for p in([(330,640),(480,600),(660,585),(860,520),(1020,470)],[(730,95),(715,220),(760,340),(735,460),(700,560)],[(1130,190),(1085,330),(1120,450)]):
    cv2.polylines(fis,[np.array(p,np.int32)],False,1.,15,cv2.LINE_AA)
fis=bl(fis,5)
hg=np.clip(np.abs(bl(g1,9)),0,1)**.55;hc=np.clip(np.abs(bl(g2,4)),0,1)**.55
h=np.zeros((H,W),np.float32)
hs=dome(stem,60)*60+0*h;h=np.where(stem>.5,hs,h);h=np.where(cb>.5,dome(cb,110)*80+hc*15,h);h=np.where(cere>.5,dome(cere,330)*210+hg*40-fis*40,h);h=bl(h,1.4)
gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8;nz=1/np.sqrt(gx*gx+gy*gy+1);nx,ny=-gx*nz,-gy*nz
def L(v): v=np.array(v,np.float32);v/=np.linalg.norm(v);return np.clip(nx*v[0]+ny*v[1]+nz*v[2],0,1)
al=np.clip(cere+cb+stem,0,1);al=bl(al,1.2)
key=L((-.5,-.75,.55));rim=L((.9,.1,.12))**2;fill=L((.1,.9,.5));groove=np.clip(1-np.where(cb>.5,hc,hg)*1.7,0,1)*np.clip(cere+cb,0,1)+fis*1.2
col=lambda r,g,b:np.array([b,g,r],np.float32)[None,None]
E=lambda a,c:a[...,None]*c
nzs=bl(rng.standard_normal((H,W)).astype(np.float32),1.2)*9
base=E(.07+.72*key,col(80,118,215))+E(rim,col(140,230,255))*.75+E(fill,col(110,60,170))*.35+E(key**9,col(225,240,255))*.55+nzs[...,None]
def lowf(s,seed): r=np.random.default_rng(seed);x=bl(r.standard_normal((H,W)).astype(np.float32),s);x=(x-x.min())/(x.max()-x.min());q=np.argsort(np.argsort(x[::4,::4].ravel())).reshape(x[::4,::4].shape)/x[::4,::4].size;return cv2.resize(q.astype(np.float32),(W,H))
reg=lowf(55,9);warm=lowf(80,4)
vein=np.clip(groove,0,1.2)**1.6
vc=E(1-warm,col(90,215,255))+E(warm,col(255,190,90))
sp=(rng.random((H,W))>.9984).astype(np.float32);sp=bl(sp,2.2)*26+bl(sp,7)*60
sp*=np.clip(cere+cb,0,1)
lit=base+E(vein,vc)*1.05+E(np.clip(sp,0,1.4),vc)*1.0
dark=E(.10+.42*key,col(78,84,112))+E(rim,col(110,120,170))*.45+nzs[...,None]
sc=np.zeros((H,W),np.float32);r=np.random.default_rng(2)
for _ in range(46):
    x,y=r.integers(200,1320),r.integers(150,900)
    if cere[y,x]<.5 and cb[y,x]<.5: continue
    cv2.ellipse(sc,(int(x),int(y)),(int(r.integers(7,24)),int(r.integers(5,14))),int(r.integers(0,180)),0,360,1.,-1,cv2.LINE_AA)
scar=E(np.clip(bl(sc,3)+bl(sc,22)*1.4,0,1.5),col(255,86,60))
for i in range(9):
    k=i/8;m=np.clip((reg-k)*7+.5*(k<=0)*30,0,1) if k>0 else np.ones((H,W),np.float32)
    im=lit*m[...,None]+(dark+E(vein,col(150,44,40))*.3)*(1-m[...,None]);cv2.imwrite(f'web/a/br{i}.jpg',np.clip(im,0,255).astype(np.uint8),[1,93])
cv2.imwrite('web/a/brm.png',np.dstack([np.full((H,W,3),255,np.uint8),(al*255).astype(np.uint8)]))
cv2.imwrite('web/a/brs.jpg',np.clip(scar*al[...,None],0,255).astype(np.uint8),[1,92])
dawn=E(.12+.75*key,col(240,150,120))+E(rim,col(255,226,170))*.8+E(vein,col(255,214,120))*.9+E(np.clip(sp,0,1.4),col(255,235,190))+nzs[...,None]
cv2.imwrite('web/a/brw.jpg',np.clip(dawn,0,255).astype(np.uint8),[1,93])
S=np.hstack([cv2.resize(cv2.imread(f'web/a/{n}.jpg')*(al[...,None]>.5),(600,496)) for n in('br0','br5','br8','brw')]);cv2.imwrite('/tmp/br.jpg',S)
# seamless clouds with soft edges
for n in('cl1','cl2','fog'):
    p=f'web/a/{n}.png';c=cv2.imread(p,-1).astype(np.float32);w=c.shape[1];q=400;a=np.linspace(0,1,q)[None,:,None];c2=c[:,:w-q].copy();c2[:,:q]=c[:,:q]*a+c[:,w-q:]*(1-a);c2=cv2.resize(c2,(2048,1024));y=np.linspace(0,1,1024);f=np.clip(np.minimum(y,1-y)*4,0,1);c2[...,3]*=(f*f*(3-2*f))[:,None];cv2.imwrite(p,np.clip(c2,0,255).astype(np.uint8))

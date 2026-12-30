import numpy as np,re
from PIL import Image,ImageFilter
from scipy.ndimage import gaussian_filter as G
A='/home/claude/cut/web/a/'
N=1024
def noise(seed,b,n=N):
    r=np.random.default_rng(seed);f=np.fft.fft2(r.standard_normal((n,n)));k=np.hypot(*np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(n)*n));k[0,0]=1;k=np.maximum(k,3)
    x=np.fft.ifft2(f*k**-b).real;return (x-x.mean())/x.std()
big=noise(1,2.6);rid=1-np.abs(noise(2,1.75))*.9;rid=np.clip(rid,-1,1);h=big*.6+rid*np.clip(big+.5,0,2)*.75+0
h=(h-h.min())/(h.max()-h.min());h=G(h,3.2,mode='wrap')+.012*noise(6,1.7);h=(h-h.min())/(h.max()-h.min())
gy,gx=np.roll(h,-1,0)-np.roll(h,1,0),np.roll(h,-1,1)-np.roll(h,1,1)
sh=np.clip(.55+(-gx*.9-gy*.6)*40,0,1.35)
def ramp(h,st):
    o=np.zeros(h.shape+(3,));xs=[s[0] for s in st]
    for c in range(3): o[...,c]=np.interp(h,xs,[s[1][c] for s in st])
    return o
st=[(0,(14,40,74)),(.3,(24,84,116)),(.42,(66,120,110)),(.55,(150,120,84)),(.72,(198,150,104)),(.88,(236,214,190)),(1,(255,250,240))]
col=ramp(h,st)*(.25+sh[...,None]*.95)
rgb=np.clip(col,0,255).astype('u1')
Image.fromarray(np.dstack([rgb,(np.ones((N,N))*255).astype('u1')])).save(A+'hc.png');Image.fromarray((h*255).astype('u1')).save(A+'hm.png')
# continent bed + ice
h2=noise(11,2.4);r2=np.clip(1-np.abs(noise(12,1.6))*.95,-1,1);q=h2*.55+r2*np.clip(h2+.7,0,2)*.7+noise(13,1.3)*.1;q=(q-q.min())/(q.max()-q.min())
gy,gx=np.gradient(q);s=np.clip(.6+(-gx*.8-gy*.8)*40,0,1.5);c=ramp(np.clip((q-.12)*1.2,0,1),st)*(.3+s[...,None]*.85)
Image.fromarray(np.clip(c,0,255).astype('u1')).save(A+'bed.jpg',quality=93)
i=noise(21,2.2)*.5+noise(22,1.4)*.1;gy,gx=np.gradient(i);s=np.clip(.86+(-gx-gy)*2.2,.5,1.15);c=np.array([226,240,255])*s[...,None];c[...,0]*=.95
Image.fromarray(np.clip(c,0,255).astype('u1')).save(A+'ice.jpg',quality=92)

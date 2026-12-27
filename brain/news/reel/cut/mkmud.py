import numpy as np,cv2
from scipy.spatial import cKDTree
W,H=1500,1100;rng=np.random.default_rng(5)
xx,yy=np.meshgrid(np.arange(W),np.arange(H));d=1/(yy/H*1.0+.13)  # depth
u=(xx-W/2)/W*d*3.2;v=d*3.4
wn=lambda s,k:cv2.resize(rng.standard_normal((s,s)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*k
P=np.c_[rng.uniform(-14,14,2600),rng.uniform(2,28,2600)]
n1,n2=wn(40,.035),wn(40,.035)
D,I=cKDTree(P).query(np.c_[(u+n1*d*.35).ravel(),(v+n2*d*.35).ravel()],k=2)
e=(D[:,1]-D[:,0]).reshape(H,W);I=I[:,0].reshape(H,W)
w=.075;t=np.clip((e-w*.35)/w,0,1)
base=np.array([84,140,206],np.float32);tone=(.82+.3*rng.random(2600))[I][...,None]
img=base*tone*(1+wn(200,.05)[...,None]+wn(700,.035)[...,None])
bev=np.clip((e-w)/.22,0,1)[...,None];img*=.86+.2*bev
g=cv2.Sobel(e.astype(np.float32),cv2.CV_32F,0,1,ksize=5);img+=np.clip(-g*60,-26,40)[...,None]*(1-bev)
img=img*t[...,None]+np.array([18,22,42],np.float32)*(1-t[...,None])
f=(yy/H)[...,None];img=img*(1.08-.35*f)+np.array([90,170,235],np.float32)*.35*np.clip(1-f*4,0,1)
cv2.imwrite('web/a/mud.jpg',np.clip(img,0,255).astype(np.uint8),[1,92])

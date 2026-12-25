import numpy as np,cv2
rng=np.random.default_rng(3)
W,H=1080,1920
def oct(w,h,s0,n,p=.55):
    o=np.zeros((h,w),np.float32);a=1
    for i in range(n):
        s=s0/2**i; g=rng.standard_normal((max(2,int(h/s)+2),max(2,int(w/s)+2))).astype(np.float32)
        o+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);a*=p
    return (o-o.mean())/o.std()
def fibres(w,h,n,L=(10,46)):
    m=np.zeros((h,w),np.uint8)
    for _ in range(n):
        x,y=rng.integers(0,w),rng.integers(0,h);a=rng.uniform(0,6.28);l=rng.uniform(*L);c=rng.uniform(-.05,.05);p=[]
        for k in range(12): p.append((x,y));x+=np.cos(a)*l/12;y+=np.sin(a)*l/12;a+=c
        cv2.polylines(m,[np.array(p,np.int32)],False,int(rng.integers(60,200)),1,cv2.LINE_AA)
    return m.astype(np.float32)/255
def light(h,k):
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3);return (gx*.7+gy*.7)*k
def creases(w,h,n):
    o=np.zeros((h,w),np.float32);yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    for _ in range(n):
        a=rng.uniform(0,3.14);d=(xx-rng.uniform(0,w))*np.cos(a)+(yy-rng.uniform(0,h))*np.sin(a)+oct(w,h,260,2)*7
        o+=np.clip(1-np.abs(d)/rng.uniform(60,240),0,1)*rng.uniform(-1,1)*np.sign(d)*1.0
    return o
def paper(w,h,rgb,rough=5,fold=9,ncre=5,stain=7,fib=1600):
    hgt=oct(w,h,5,3)*.6+oct(w,h,40,3)*.7
    v=light(hgt,1.0)*rough*.35+oct(w,h,700,4)*stain+creases(w,h,ncre)*fold+rng.standard_normal((h,w))*3.2
    im=np.array(rgb,np.float32)[None,None]+v[...,None]*np.array([1,.97,.9])
    im-=fibres(w,h,fib)[...,None]*np.array([34,40,48])
    return im
def save(n,im,q=93): cv2.imwrite('web/a/'+n,np.clip(im,0,255).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,q])

save('choc.jpg',paper(W,H,(82,46,28),rough=6,stain=8,fold=8))
save('cream.jpg',paper(W,H,(247,232,204),stain=5,fold=8))
save('pink.jpg',paper(W,H,(226,92,112),stain=6,fold=8))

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
save('paper.jpg',paper(W,H,(231,220,198)))
save('news.jpg',paper(W,H,(214,205,186),rough=6,stain=10,ncre=8,fold=12))
save('yellow.jpg',paper(W,H,(246,196,40),stain=5,fold=9))
save('red.jpg',paper(W,H,(196,34,30),stain=8,fold=10))
save('green.jpg',paper(W,H,(38,104,74),stain=7,fold=8))
save('blue.jpg',paper(W,H,(24,62,112),rough=6,stain=9,fold=8))
yy,xx=np.mgrid[0:H,0:W];vig=1-.55*np.clip(np.hypot((xx-W/2)/W,(yy-H/2)/H)*1.35,0,1)**2
d=paper(W,H,(33,32,36),rough=9,stain=5,fold=5,ncre=7,fib=700);save('dark.jpg',d*vig[...,None])
for k in range(5):
    g=rng.standard_normal((H//2,W//2)).astype(np.float32);g=cv2.GaussianBlur(g,(0,0),.6);g/=g.std()
    g=cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)
    a=np.clip(np.abs(g)*17,0,70).astype(np.uint8);c=np.where(g>0,255,0).astype(np.uint8)
    cv2.imwrite(f'web/a/g{k}.png',np.dstack([c,c,c,a]),[cv2.IMWRITE_PNG_COMPRESSION,3])
# ink wear mask for stamps (alpha)
m=oct(900,500,14,4)+oct(900,500,120,2)*.6
al=np.clip((m+1.35)*2.2,0,1)*255
cv2.imwrite('web/a/wear.png',np.dstack([np.full((500,900,3),255,np.uint8),al.astype(np.uint8)]))
yv=np.clip(vig,0,1);cv2.imwrite('web/a/vig.png',np.dstack([np.zeros((H,W,3),np.uint8),((1-yv)*200).astype(np.uint8)]))

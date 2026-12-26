# name id [l,t,r,b crop fractions] height
import cv2,numpy as np,subprocess,os
from cutout import mask
L=[('boss','2182970',(0,0,1,1)),('old','3831645',(0,0,1,1)),('oldt','8438918',(.52,0,1,1)),('worker','1108101',(.4,0,.8,1)),('pepper','2599244',(.2,0,1,1)),('botw','8566473',(0,0,1,1)),('call','8867434',(0,0,.56,1)),('red','3777943',(0,0,1,1)),('brown','3785077',(0,0,1,1)),('pink','4342352',(0,0,1,1)),('black','7580994',(0,0,1,1)),('fist','3778966',(0,0,1,1)),('curl','3769021',(0,0,1,1)),('girl','3184405',(.5,0,1,1)),('doc','5327585',(0,0,1,1)),('cool','1043474',(0,0,1,1)),('fam','3807571',(0,0,1,1)),('touch','6153354',(0,0,1,1)),('mri','7089020',(0,0,1,1)),('dog','4588047',(.3,0,1,1)),('engs','3862135',(.3,0,.9,1)),('arm','8438918',(0,0,.32,1)),('write','3807755',(0,0,1,1)),('sleep','3771069',(0,0,1,1)),('bothead','8566526',(0,0,1,1))]
os.makedirs('a',exist_ok=True);rng=np.random.default_rng(1)
for n,i,c in L:
    f=f'ph/h{i}.jpg'
    if not os.path.exists(f): subprocess.run(['curl','-s','-m','60','-o',f,f'https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w=2000'])
    im=cv2.imread(f);h,w=im.shape[:2]
    m=mask(im[...,::-1]);im=im[int(c[1]*h):int(c[3]*h),int(c[0]*w):int(c[2]*w)];m=m[int(c[1]*h):int(c[3]*h),int(c[0]*w):int(c[2]*w)]
    b=(m>.55).astype(np.uint8);k,lab,st,_=cv2.connectedComponentsWithStats(b);j=[q for q in range(1,k) if st[q,4]>.12*st[1:,4].max()];b=np.isin(lab,j).astype(np.uint8)
    ys,xs=np.where(b);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;im=im[y0:y1,x0:x1];b=b[y0:y1,x0:x1]
    s=min(1150/im.shape[0],1300/im.shape[1],1.6);im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);b=cv2.resize(b*255,im.shape[1::-1],interpolation=cv2.INTER_LINEAR)
    P=26;im=cv2.copyMakeBorder(im,P,P,P,P,cv2.BORDER_REPLICATE);b=cv2.copyMakeBorder(b,P,P,P,P,cv2.BORDER_CONSTANT)
    b=cv2.GaussianBlur(b,(0,0),2.2);b=np.clip((b.astype(np.float32)-120)*4+128,0,255).astype(np.uint8)
    # scissor-cut rim: polygonised
    d=cv2.dilate(b,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27)));cs,_=cv2.findContours((d>127).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);r=np.zeros_like(d)
    for q in cs:
        if cv2.contourArea(q)>3000: cv2.fillPoly(r,[cv2.approxPolyDP(q,3.2,True)],255,cv2.LINE_AA)
    g=im.astype(np.float32);g=(g-118)*1.16+124;lum=g.mean(2,keepdims=True);g=lum+(g-lum)*1.12
    yy,xx=np.mgrid[0:g.shape[0],0:g.shape[1]].astype(np.float32);dots=np.sin((xx+yy)*.9)*np.sin((xx-yy)*.9);g+=dots[...,None]*7+rng.standard_normal(g.shape[:2])[...,None]*5
    p=np.array([226,238,246],np.float32)[None,None]+rng.standard_normal(g.shape[:2])[...,None]*4
    a=(b/255.)[...,None];o=g*a+p*(1-a)
    # paper bevel
    rf=cv2.GaussianBlur(r.astype(np.float32)/255,(0,0),3);bev=(np.roll(rf,-3,0)-np.roll(rf,3,0)+np.roll(rf,-3,1)-np.roll(rf,3,1));o+=bev[...,None]*26
    cv2.imwrite(f'a/{n}.png',np.dstack([np.clip(o,0,255).astype(np.uint8),r]));print(n,o.shape[:2],flush=True)

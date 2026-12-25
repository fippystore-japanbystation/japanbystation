from rembg import new_session,remove
from PIL import Image
import numpy as np,cv2
s=new_session("isnet-general-use")
def cut(i,b,boxes=()):
  im=cv2.imread(f"h{i}.jpg");H,W=im.shape[:2]
  c=im[int(b[1]*H):int(b[3]*H),int(b[0]*W):int(b[2]*W)].copy()
  return Image.fromarray(cv2.cvtColor(c,cv2.COLOR_BGR2RGB))
def fin(im,n,masks,crop_top=0):
  o=remove(im,session=s)
  a=np.array(o);bb=o.getchannel("A").point(lambda v:255*(v>20)).getbbox();a=a[bb[1]:bb[3],bb[0]:bb[2]]
  h,w=a.shape[:2]
  rgb=a[...,:3].copy()
  m=np.zeros((h,w),np.uint8)
  for x0,y0,x1,y1 in masks: m[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]=255
  if masks: rgb=cv2.inpaint(rgb,m,9,cv2.INPAINT_TELEA)
  a[...,:3]=rgb
  a=a[int(crop_top*h):]
  # keep the biggest solid piece, soften leftovers
  al=a[...,3];n_,lab,st,_=cv2.connectedComponentsWithStats((al>40).astype(np.uint8))
  k=1+np.argmax(st[1:,4]);al[(lab!=k)&(al>0)&(cv2.dilate((lab==k).astype(np.uint8),np.ones((5,5)))==0)]=0
  Image.fromarray(a).save(f"c_{n}.png",compress_level=1);print(n,a.shape)
fin(cut("8212233",(.12,.02,.475,.96)),"mint",[(.385,.375,.56,.43),(.715,.13,.79,.26)],.16)
fin(cut("8212230",(.05,.36,.42,.84)),"blue",[],.09)
fin(cut("41101589",(0,.33,1,.92)),"pack",[(.45,.37,.57,.47)])
fin(cut("15763948",(.15,.15,.82,.88)),"wallet",[(.785,.155,.875,.225)])
S=Image.new("RGB",(1700,760),"#FF3B1F");x=0
for n in ["mint","blue","pack","wallet"]:
  o=Image.open(f"c_{n}.png");o.thumbnail((420,750));S.paste(o,(x,5),o);x+=425
S.save("s3.jpg")

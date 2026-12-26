import sys,glob
from PIL import Image
f=sorted(glob.glob(f'st/{sys.argv[1]}*.jpg'),key=lambda p:float(p.split('/')[-1][len(sys.argv[1]):-4]));n=int(sys.argv[2]);w=int(sys.argv[3]);h=int(w*16/9);S=Image.new('RGB',(n*(w+3),((len(f)+n-1)//n)*(h+3)))
for k,p in enumerate(f): S.paste(Image.open(p).resize((w,h)),(k%n*(w+3),k//n*(h+3)))
S.save(sys.argv[4])

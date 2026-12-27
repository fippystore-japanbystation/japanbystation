# crops for the hotel main page (run inside a folder with the Pexels originals <id>.jpg). Window: Alazne Lazcano.
from PIL import Image,ImageEnhance
O='../../site/discover/art/'
def c(i,n,cx,cy,z,ar=(5,4),w=1200,b=1,s=.94):
    im=Image.open(f'{i}.jpg').convert('RGB');W,H=im.size;r=ar[0]/ar[1];cw=min(W,H*r)*z;ch=cw/r
    x=min(max(cx*W-cw/2,0),W-cw);y=min(max(cy*H-ch/2,0),H-ch);o=im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((w,round(w/r)),Image.LANCZOS)
    o=ImageEnhance.Color(ImageEnhance.Brightness(o).enhance(b)).enhance(s);o.save(f'{O}hh-{n}.webp',quality=82,method=6);return o
L=[c(30993363,'tokyo',.36,.55,1),c(38420614,'osaka',.5,.5,1,b=1.12),c(33021233,'kyoto',.5,.45,1),c(39045643,'hokkaido',.45,.5,1),c(29398691,'fukuoka',.5,.44,1,s=.85),c(8582260,'okinawa',.5,.5,1,s=.85)]
im=Image.open('31008751.jpg').convert('RGB');print(im.size);im.thumbnail((1500,3000));im.save(O+'hh-window.webp',quality=82,method=6)
s=Image.new('RGB',(1500,820))
for n,o in enumerate(L): o.thumbnail((500,400));s.paste(o,(n%3*500,n//3*410))
s.save('s.png')

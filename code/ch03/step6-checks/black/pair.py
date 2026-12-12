# usage: python pair.py out.jpg img1 img2 [crop fractions l t r b]
import sys
from PIL import Image
out=sys.argv[1]; a=sys.argv[2]; b=sys.argv[3]
fr=[float(x) for x in sys.argv[4:8]] if len(sys.argv)>4 else [0,0,1,1]
ims=[]
for p in (a,b):
    im=Image.open(p).convert('RGB'); w,h=im.size
    im=im.crop((int(fr[0]*w),int(fr[1]*h),int(fr[2]*w),int(fr[3]*h)))
    ims.append(im)
H=max(i.size[1] for i in ims); W=sum(i.size[0] for i in ims)
c=Image.new('RGB',(W,H),'white'); x=0
for i in ims: c.paste(i,(x,0)); x+=i.size[0]
c.save(out,quality=88)
print(c.size)

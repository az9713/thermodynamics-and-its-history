import sys
from PIL import Image
# usage: crop.py in out x0 y0 x1 y1 (fractions 0-1) [width]
a=sys.argv
im=Image.open(a[1]); W,H=im.size
x0,y0,x1,y1=[float(v) for v in a[3:7]]
c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
w=int(a[7]) if len(a)>7 else 1100
c=c.resize((w,int(c.size[1]*w/c.size[0])),Image.LANCZOS)
c.save(a[2],quality=85)
print(c.size)

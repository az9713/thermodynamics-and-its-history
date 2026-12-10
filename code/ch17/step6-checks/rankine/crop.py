import sys,os,urllib.request
from PIL import Image
# usage: crop.py base id folder leaf x0 y0 x1 y1 out [rot]
base,id_,folder,leaf,x0,y0,x1,y1,out=sys.argv[1:10]
rot=int(sys.argv[10]) if len(sys.argv)>10 else 0
fn=os.path.join(base,folder,f'full{leaf}.jpg')
if not os.path.exists(fn):
    req=urllib.request.Request(f'https://archive.org/download/{id_}/page/leaf{leaf}.jpg',headers={'User-Agent':'Mozilla/5.0'})
    open(fn,'wb').write(urllib.request.urlopen(req,timeout=180).read())
im=Image.open(fn)
w,h=im.size
im=im.crop((int(float(x0)*w),int(float(y0)*h),int(float(x1)*w),int(float(y1)*h)))
if rot: im=im.rotate(rot,expand=True)
if im.size[0]>1800:
    r=1800/im.size[0]; im=im.resize((1800,int(im.size[1]*r)))
im.save(os.path.join(base,folder,out))
print(w,h,im.size)

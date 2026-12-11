import sys
from PIL import Image
out=sys.argv[1]; files=sys.argv[2:]
ims=[Image.open(f).convert('RGB') for f in files]
w=500; ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]
h=max(i.height for i in ims)
M=Image.new('RGB',(w*len(ims),h),'white')
for k,i in enumerate(ims): M.paste(i,(k*w,0))
M.save(out,quality=80)

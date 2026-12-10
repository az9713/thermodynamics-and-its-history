import sys, os, glob
from PIL import Image
src, dst, width = sys.argv[1], sys.argv[2], int(sys.argv[3])
os.makedirs(dst, exist_ok=True)
for f in sorted(glob.glob(os.path.join(src, 'leaf*_w1000.jpg'))):
    im = Image.open(f).convert('L')
    w, h = im.size
    # crop fixed margins (black film border)
    box = (int(w*0.06), int(h*0.05), int(w*0.95), int(h*0.93))
    im = im.crop(box)
    r = width / im.size[0]
    im = im.resize((width, int(im.size[1]*r)), Image.LANCZOS)
    im.save(os.path.join(dst, os.path.basename(f).replace('_w1000', '')), quality=80)
print('ok')

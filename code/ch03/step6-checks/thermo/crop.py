import fitz,sys
# usage: crop.py dir page x0 y0 x1 y1 (fractions) out dpi
d,pg,x0,y0,x1,y1,out=sys.argv[1:8]; dpi=int(sys.argv[8]) if len(sys.argv)>8 else 300
doc=fitz.open(d+'/a.pdf'); p=doc[int(pg)-1]; r=p.rect
clip=fitz.Rect(r.width*float(x0),r.height*float(y0),r.width*float(x1),r.height*float(y1))
p.get_pixmap(dpi=dpi,clip=clip).save(out)

import fitz,sys,os
for d in sys.argv[1:]:
    doc=fitz.open(os.path.join(d,'a.pdf'))
    for i,p in enumerate(doc):
        pix=p.get_pixmap(dpi=150)
        pix.save(os.path.join(d,f'p{i+1}.png'))
    print(d,len(doc))

import sys; sys.path.insert(0,'.')
import ia
i,out=sys.argv[1],sys.argv[2]
d=ia.fetch_pages(i)
with open(out,'w',encoding='utf8') as f:
    for k,t in enumerate(d['texts']):
        pn=d['pagenums'][k] if k<len(d['pagenums']) else ''
        f.write(f'\n=== leaf {k+1} pn={pn} ===\n'+t.replace('ſ','s'))
print(len(d['texts']))

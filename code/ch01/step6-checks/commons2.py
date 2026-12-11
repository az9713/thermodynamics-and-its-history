import sys; sys.path.insert(0,'.')
import commons
for c in sys.argv[1:]:
    try:
        fs=commons.cat(c,80); print('##',c,len(fs),'subcats:',[s[9:] for s in commons.subcats(c)][:8])
        sel=[f for f in fs if 'Wellcome' not in f][:30]
        for t,v in commons.info(sel).items(): print(' ',t,'|',v['date'][:30],'|',v['artist'][:50],'|',v['lic'],'|',v['desc'][:70].replace('\n',' '))
    except Exception as e: print('ERR',c,e)

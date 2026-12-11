import sys; sys.path.insert(0,'.')
import commons
for c in sys.argv[1:]:
    try:
        fs=commons.cat(c,40); print('##',c,len(fs))
        sel=fs[:14]
        for t,v in commons.info(sel).items(): print(' ',t[:90],'|',v['date'][:25],'|',v['artist'][:35],'|',v['lic'],'|',v['desc'][:60].replace('\n',' '))
    except Exception as e: print('ERR',c,e)

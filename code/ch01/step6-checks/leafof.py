import gzip,json,sys,re
ID=sys.argv[1]; pats=sys.argv[2:]
pi=json.loads(gzip.open(ID+'.pi.json.gz').read())
st=gzip.open(ID+'.st.txt.gz').read().decode('utf8')
for p in pats:
    for m in re.finditer(p, st):
        off=m.start()
        for i,(a,b,*r) in enumerate(pi):
            if a<=off<b: print(p, '-> index', i, '|', st[max(0,off-60):off+60].replace('\n',' ')); break

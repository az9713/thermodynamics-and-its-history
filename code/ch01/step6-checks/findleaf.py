import gzip,json,sys,re
idn=sys.argv[1]; pats=sys.argv[2:]
pi=json.load(gzip.open(idn+'.pi.json.gz','rt',encoding='utf8'))
st=gzip.open(idn+'.st.txt.gz','rt',encoding='utf8').read()
for p in pats:
    for m in re.finditer(p,st):
        off=m.start()
        for i,(a,b,*_) in enumerate(pi):
            if a<=off<b: print(p,'index',i,repr(st[max(0,off-30):off+50].replace('\n',' '))); break

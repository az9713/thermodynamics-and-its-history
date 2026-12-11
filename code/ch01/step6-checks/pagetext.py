import gzip,json,sys
ID=sys.argv[1]
pi=json.loads(gzip.open(ID+'.pi.json.gz').read())
st=gzip.open(ID+'.st.txt.gz').read().decode('utf8')
for i in map(int,sys.argv[2:]):
    a,b=pi[i][0],pi[i][1]
    print(f"=== index {i}"); print(st[a:b].replace('\n',' '))

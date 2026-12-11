import sys,re
f,pat=sys.argv[1],sys.argv[2]
ctx=int(sys.argv[3]) if len(sys.argv)>3 else 150
maxn=int(sys.argv[4]) if len(sys.argv)>4 else 25
t=open(f,encoding='utf8').read()
parts=re.split(r'\n=== leaf (\d+) pn=(\S*) ===\n',t)
n=0
for k in range(1,len(parts),3):
    leaf,pn,txt=parts[k],parts[k+1],parts[k+2]
    txt1=re.sub(r'\s+',' ',txt)
    for m in re.finditer(pat,txt1,re.I):
        print(f'[leaf {leaf} pn {pn}] ...{txt1[max(0,m.start()-ctx):m.end()+ctx]}...')
        n+=1
        if n>=maxn: sys.exit()

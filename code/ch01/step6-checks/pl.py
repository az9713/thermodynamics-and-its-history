import sys,re
f=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]) if len(sys.argv)>3 else a
t=open(f,encoding='utf8').read()
parts=re.split(r'\n=== leaf (\d+) pn=(\S*) ===\n',t)
for k in range(1,len(parts),3):
    if a<=int(parts[k])<=b:
        print(f'=== leaf {parts[k]} pn {parts[k+1]} ===')
        print(re.sub(r'\s+',' ',parts[k+2]))

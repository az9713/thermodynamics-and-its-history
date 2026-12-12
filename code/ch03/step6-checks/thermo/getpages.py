import json,sys,subprocess,os
# usage: getpages.py ID page1 page2 ...  (printed page numbers; uses ID_page_numbers.json in ID/pn.json)
ID=sys.argv[1]; d=json.load(open(os.path.join(ID,'pn.json'),encoding='utf8'))['pages']
m={}
for x in d:
    m.setdefault(x['pageNumber'],[]).append(x['leafNum'])
for p in sys.argv[2:]:
    leaves=m.get(p,[])
    print(p,leaves)
    for L in leaves[:2]:
        out=os.path.join(ID,f'p{p}_leaf{L}.jpg')
        subprocess.run(['curl','-sL','--max-time','90','-o',out,f'https://archive.org/download/{ID}/page/leaf{L}_w1000.jpg'])
        print(out,os.path.getsize(out))

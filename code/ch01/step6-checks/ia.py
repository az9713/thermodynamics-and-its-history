import urllib.request, gzip, json, sys, os, re
def get(url,timeout=180):
    return urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=timeout).read()
def fetch_pages(i):
    fn=f'pages_{i}.json'
    if os.path.exists(fn): return json.load(open(fn,encoding='utf8'))
    raw=gzip.decompress(get(f'https://archive.org/download/{i}/{i}_hocr_searchtext.txt.gz'))
    idx=json.loads(gzip.decompress(get(f'https://archive.org/download/{i}/{i}_hocr_pageindex.json.gz')))
    txt=raw.decode('utf8','replace'); pages=[txt[a[0]:a[1]] for a in idx]
    try:
        pn=json.loads(get(f'https://archive.org/download/{i}/{i}_page_numbers.json'))['pages']
        pns=[p['pageNumber'] for p in pn]
    except Exception: pns=[]
    out={'texts':pages,'pagenums':pns}
    json.dump(out,open(fn,'w',encoding='utf8')); return out
def find(i,pat,ctx=0,maxn=20):
    d=fetch_pages(i); n=0
    for k,t in enumerate(d['texts']):
        tt=t.replace('ſ','s')
        if re.search(pat,tt,re.I):
            m=re.search(pat,tt,re.I)
            print(f'leaf~{k+1} (idx {k}) pn={d["pagenums"][k] if k<len(d["pagenums"]) else "?"}: ...{tt[max(0,m.start()-ctx):m.end()+ctx]!r}')
            n+=1
            if n>=maxn: break
def img(i,leaf,out,w=1000):
    u=f'https://archive.org/download/{i}/page/leaf{leaf}_w{w}.jpg'
    open(out,'wb').write(get(u)); return out
if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='find': find(sys.argv[2],sys.argv[3],int(sys.argv[4]) if len(sys.argv)>4 else 60)
    if cmd=='img': print(img(sys.argv[2],int(sys.argv[3]),sys.argv[4]))
    if cmd=='info':
        d=fetch_pages(sys.argv[2]); print(len(d['texts']),len(d['pagenums']),d['pagenums'][:40])

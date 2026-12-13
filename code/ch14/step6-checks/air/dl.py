import sys, os, urllib.request, time
ID=sys.argv[1]; out=sys.argv[2]; leaves=[int(x) for x in sys.argv[3].split(',') if '-' not in x]
for part in sys.argv[3].split(','):
    if '-' in part:
        a,b=part.split('-'); leaves+= list(range(int(a),int(b)+1))
os.makedirs(out,exist_ok=True)
for l in sorted(set(leaves)):
    fn=os.path.join(out,f"{ID}_{l}.jpg")
    if os.path.exists(fn) and os.path.getsize(fn)>5000: continue
    for suf in ("_w1300","_w1000",""):
        url=f"https://archive.org/download/{ID}/page/leaf{l}{suf}.jpg"
        try:
            req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
            d=urllib.request.urlopen(req,timeout=60).read()
            if len(d)>5000:
                open(fn,'wb').write(d); break
        except Exception as e:
            err=e
    else:
        print("FAIL",l,err)
print("done")

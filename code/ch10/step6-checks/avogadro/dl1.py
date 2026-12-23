import urllib.request, os, sys
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
def get(url, name):
    p = OUT + name
    if os.path.exists(p) and os.path.getsize(p) > 1000:
        print("have", name, os.path.getsize(p)); return
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120)
        d = r.read()
        open(p, "wb").write(d)
        print("ok", name, len(d))
    except Exception as e:
        print("FAIL", name, e)
get("https://academicweb.nd.edu/~powers/ame.20231/avogadro1811.pdf", "avogadro1811.pdf")
get("https://archive.org/metadata/bub_gb_MxgTAAAAQAAJ", "meta_MxgT.json")
get("https://archive.org/download/dbc.wroc.pl.003875/dbc.wroc.pl.003875_djvu.txt", "guareschi_djvu.txt")
print("PASS")

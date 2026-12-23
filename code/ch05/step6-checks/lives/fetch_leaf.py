"""Download page images (leaves) of an archive.org item into the scratch folder.
usage: python -X utf8 -I fetch_leaf.py ITEM LEAF [LEAF ...]   (saves SCRATCH/ITEM_leafN.jpg)"""
import sys, os, urllib.request
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch05/lives/img/")
os.makedirs(S, exist_ok=True)
item = sys.argv[1]
for l in sys.argv[2:]:
    out = f"{S}{item[:30]}_leaf{l}.jpg"
    if os.path.exists(out): print("have", out); continue
    url = f"https://archive.org/download/{item}/page/leaf{l}_w1000.jpg"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=60).read()
        open(out, "wb").write(data); print("ok", out, len(data))
    except Exception as e:
        print("FAIL", url, e)

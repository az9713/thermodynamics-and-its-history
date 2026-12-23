"""Download page images of Carnot 1824 (IA bub_gb_QX9iIWF3yOMC) into the scratch folder.
usage: python -X utf8 -I dl_carnot.py FIRST LAST
"""
import sys, os, urllib.request, time
ID = "bub_gb_QX9iIWF3yOMC"
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch13/theory/img")
os.makedirs(OUT, exist_ok=True)
a, b = int(sys.argv[1]), int(sys.argv[2])
for n in range(a, b + 1):
    fn = f"{OUT}/leaf{n:03d}.jpg"
    if os.path.exists(fn) and os.path.getsize(fn) > 5000:
        continue
    url = f"https://archive.org/download/{ID}/page/leaf{n}_w1000.jpg"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=60).read()
            open(fn, "wb").write(data)
            break
        except Exception as e:
            print("retry", n, e)
            time.sleep(3)
    else:
        print("FAILED", n)
print("done")

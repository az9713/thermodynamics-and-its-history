"""Download page images of histoiredelacad80hist (Memoires) into the scratch folder.
Usage: python -X utf8 -I dl_pages.py FIRST_LEAF LAST_LEAF [width]
"""
import sys, os, time, urllib.request

ID = "histoiredelacad80hist"
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch07/memoir/img")
os.makedirs(OUT, exist_ok=True)
a, b = int(sys.argv[1]), int(sys.argv[2])
w = sys.argv[3] if len(sys.argv) > 3 else "1000"
for leaf in range(a, b + 1):
    fn = f"{OUT}/leaf{leaf}_w{w}.jpg"
    if os.path.exists(fn) and os.path.getsize(fn) > 20000:
        continue
    url = f"https://archive.org/download/{ID}/page/leaf{leaf}_w{w}.jpg"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=60).read()
            open(fn, "wb").write(data)
            print("ok", leaf, len(data))
            break
        except Exception as e:
            print("retry", leaf, e)
            time.sleep(3)
print("DONE")

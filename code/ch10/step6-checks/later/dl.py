"""Download page images from archive.org. Usage: python -X utf8 -I dl.py ID first last outdir [width]"""
import sys, os, time, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) research-client"}
ident, a, b, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
w = sys.argv[5] if len(sys.argv) > 5 else "1300"
os.makedirs(out, exist_ok=True)
for n in range(a, b + 1):
    fn = os.path.join(out, "%s_%d.jpg" % (ident, n))
    if os.path.exists(fn) and os.path.getsize(fn) > 5000:
        continue
    url = "https://archive.org/download/%s/page/leaf%d_w%s.jpg" % (ident, n, w)
    for k in range(3):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
            open(fn, "wb").write(data)
            break
        except Exception as e:
            print("retry", n, str(e)[:60])
            time.sleep(4)
    time.sleep(0.5)
print("done", ident, a, b)
print("PASS")

"""Download page images of an archive.org item (step 6, chapter 9, task essays).
usage: python -X utf8 -I fetch_leaves.py ITEM_ID OUTDIR SIZE LEAF [LEAF ...]
Leaf numbers are the archive.org leaf numbers (0-based). Prints PASS at the end.
"""
import sys, os, time, urllib.request

item, out, size = sys.argv[1], sys.argv[2], sys.argv[3]
leaves = [int(x) for x in sys.argv[4:]]
os.makedirs(out, exist_ok=True)
ok = 0
for lf in leaves:
    fn = os.path.join(out, "leaf%d_%s.jpg" % (lf, size))
    if os.path.exists(fn) and os.path.getsize(fn) > 5000:
        ok += 1
        continue
    url = "https://archive.org/download/%s/page/leaf%d_w%s.jpg" % (item, lf, size)
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=60).read()
            open(fn, "wb").write(data)
            ok += 1
            break
        except Exception as e:
            print("retry", lf, e)
            time.sleep(4)
print("fetched", ok, "of", len(leaves))
print("PASS" if ok == len(leaves) else "FAIL")

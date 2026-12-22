"""Fetch page images of an archive.org item. Usage: fetch.py ITEM OUTDIR leaf [leaf ...]. Needs network (not a check)."""
import os
import sys
import time
import urllib.error
import urllib.request

item, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for leaf in sys.argv[3:]:
    path = os.path.join(out, f"leaf{leaf}.jpg")
    if os.path.exists(path):
        continue
    url = f"https://archive.org/download/{item}/page/leaf{leaf}_w1000.jpg"
    req = urllib.request.Request(url, headers={"User-Agent": "research-client"})
    for attempt in range(3):
        try:
            data = urllib.request.urlopen(req, timeout=60).read()
            open(path, "wb").write(data)
            break
        except urllib.error.HTTPError as err:
            print(leaf, err.code)
            if err.code != 429:
                break
            time.sleep(25)
    time.sleep(0.5)
print("done")

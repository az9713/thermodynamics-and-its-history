# fetch page images for task early (ch24). Usage: python -X utf8 -I fetch_pages.py bsb|ia ...
import re, sys, time, urllib.request, os
UA = {"User-Agent": "book-research-client/1.0"}
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch24/early")
def get(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 1000:
        return "cached"
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    with open(dest, "wb") as f:
        f.write(data)
    return len(data)
def bsb(seq_first, seq_last, width=1400):
    for s in range(seq_first, seq_last + 1):
        page = s + 392
        url = f"https://api.digitale-sammlungen.de/iiif/image/v2/bsb10535947_{s:05d}/full/{width},/0/default.jpg"
        print("bsb", page, get(url, f"{OUT}/b68/p{page}.jpg")); time.sleep(0.3)
def ia(item, leaf_first, leaf_last, tag, offset, width=1800):
    assert re.fullmatch(r"[A-Za-z0-9._-]+", item)
    os.makedirs(f"{OUT}/{tag}", exist_ok=True)
    for lf in range(leaf_first, leaf_last + 1):
        url = f"https://archive.org/download/{item}/page/leaf{lf}_w{width}.jpg"
        print("ia", tag, "leaf", lf, "page", lf + offset, get(url, f"{OUT}/{tag}/p{lf+offset}.jpg")); time.sleep(0.3)
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "bsb": bsb(int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 1400)
    else: ia(a[1], int(a[2]), int(a[3]), a[4], int(a[5]), int(a[6]) if len(a) > 6 else 1800)

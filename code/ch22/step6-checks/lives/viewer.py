"""Viewer index of archive.org leaves by the MD5 of the page image (hard rule 9 of the brief).
usage: python -X utf8 -I viewer.py ID LEAF [LEAF ...]
For each leaf N it downloads leafN_w1000.jpg and compares its MD5 with nK_w1000.jpg for K = N-20 .. N+20 and prints the K with the same bytes.
Scratch: ~/AppData/Local/Temp/claude/s/ch22/lives/. Last line PASS (or an error)."""
import re, sys, os, time, hashlib, urllib.request, urllib.error
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/lives/viewer/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
os.makedirs(OUT, exist_ok=True)
i = sys.argv[1]
assert re.fullmatch(r"[A-Za-z0-9._-]+", i), i
def get(u):
    for a in range(6):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90).read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(8 * (a + 1))
        except Exception:
            time.sleep(5 * (a + 1))
    return None
def md5(u):
    c = OUT + hashlib.md5(u.encode()).hexdigest() + ".bin"
    if os.path.exists(c):
        return open(c).read()
    b = get(u)
    h = hashlib.md5(b).hexdigest() if b else "none"
    open(c, "w").write(h)
    return h
for n in [int(x) for x in sys.argv[2:]]:
    h = md5("https://archive.org/download/%s/page/leaf%d_w1000.jpg" % (i, n))
    found = []
    for k in range(max(0, n - 20), n + 21):
        if md5("https://archive.org/download/%s/page/n%d_w1000.jpg" % (i, k)) == h and h != "none":
            found.append(k)
    print(i, "leaf", n, "md5", h[:8], "-> viewer index", found)
print("PASS")

"""viewer_index.py: for a leaf N of an archive.org item, find the viewer index K with the same image bytes (MD5 of leafN_w1000 against nK_w1000), K in N-8..N+8.
Usage: python -X utf8 -I viewer_index.py ID LEAF [LEAF ...]   Last line PASS when every leaf gave a result (found or "none in range")."""
import sys, re, hashlib, urllib.request, time
ID = sys.argv[1]
assert re.fullmatch(r"[A-Za-z0-9_.\-]+", ID)
def md5(url):
    for t in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            return hashlib.md5(urllib.request.urlopen(req, timeout=60).read()).hexdigest()
        except Exception as e:
            err = str(e)
            time.sleep(2)
    return "ERR " + err
ok = True
for a in sys.argv[2:]:
    n = int(a)
    h = md5(f"https://archive.org/download/{ID}/page/leaf{n}_w1000.jpg")
    if h.startswith("ERR"):
        print(ID, "leaf", n, h); ok = False; continue
    found = None
    for k in range(max(0, n - 8), n + 9):
        if md5(f"https://archive.org/download/{ID}/page/n{k}_w1000.jpg") == h:
            found = k; break
    print(ID, "leaf", n, "viewer index", found if found is not None else "none in range", "(offset %s)" % (None if found is None else found - n))
print("PASS" if ok else "FLAG: a download failed")

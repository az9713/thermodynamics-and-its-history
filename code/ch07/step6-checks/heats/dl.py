"""Download helper: dl.py ID leaf [leaf ...] [--w=1000] ; saves to scratch/ID_leafN.jpg
Usage: python -X utf8 -I dl.py histoiredelacad80hist 482 483
"""
import sys, os, urllib.request, time
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch07/heats/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

def get(url, out):
    for k in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            with open(out, "wb") as f:
                f.write(data)
            return len(data)
        except Exception as e:
            err = e
            time.sleep(2 + 3 * k)
    return "FAIL %s" % err

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    w = "1000"
    for a in sys.argv[1:]:
        if a.startswith("--w="):
            w = a[4:]
    kind = "leaf"
    for a in sys.argv[1:]:
        if a.startswith("--kind="):
            kind = a[7:]
    ident = args[0]
    for leaf in args[1:]:
        out = SCR + "%s_%s%s_w%s.jpg" % (ident, kind, leaf, w)
        url = "https://archive.org/download/%s/page/%s%s_w%s.jpg" % (ident, kind, leaf, w)
        print(leaf, get(url, out), out)

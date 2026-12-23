"""Helper for the rankine task: validated downloads from archive.org into the scratch folder.
Usage:
  python -X utf8 -I fetch.py meta ID
  python -X utf8 -I fetch.py txt ID
  python -X utf8 -I fetch.py leaf ID N [N2 ...]      (page images, full size jpg)
  python -X utf8 -I fetch.py crop ID N x0 y0 x1 y1 zoom   (fractions of page 0..1; saves crop)
Prints PASS on the last line of a successful run.
"""
import sys, re, os, json, time, urllib.request, urllib.error
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch19/rankine/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
ID_RE = re.compile(r"^[A-Za-z0-9._-]+$")

def check_id(s):
    if not ID_RE.match(s):
        raise SystemExit("bad id: %r" % s)
    return s

def get(url, dest, tries=4):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            with open(dest, "wb") as f:
                f.write(data)
            return len(data)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(8 * (k + 1))
            else:
                raise
    raise SystemExit("failed " + url)

def main():
    os.makedirs(SCR, exist_ok=True)
    cmd = sys.argv[1]
    ident = check_id(sys.argv[2])
    d = SCR + ident + "/"
    os.makedirs(d, exist_ok=True)
    if cmd == "meta":
        n = get("https://archive.org/metadata/" + ident, d + "meta.json")
        m = json.load(open(d + "meta.json", encoding="utf-8"))
        md = m.get("metadata", {})
        for k in ("title", "date", "year", "volume", "publisher", "licenseurl", "rights", "possible-copyright-status", "imagecount"):
            print(k, "=", md.get(k))
        print("files:", [f["name"] for f in m.get("files", [])][:40])
    elif cmd == "txt":
        n = get("https://archive.org/download/%s/%s_djvu.txt" % (ident, ident), d + "djvu.txt")
        print("bytes", n)
    elif cmd == "xml":
        n = get("https://archive.org/download/%s/%s_djvu.xml" % (ident, ident), d + "djvu.xml")
        n2 = get("https://archive.org/download/%s/%s_page_numbers.json" % (ident, ident), d + "page_numbers.json")
        print("bytes", n, n2)
    elif cmd == "leaf":
        for a in sys.argv[3:]:
            n = int(a)
            dest = d + "leaf%d.jpg" % n
            if not os.path.exists(dest):
                b = get("https://archive.org/download/%s/page/leaf%d_w1800.jpg" % (ident, n), dest)
            print(dest, os.path.getsize(dest))
    elif cmd == "crop":
        from PIL import Image
        n = int(sys.argv[3]); x0, y0, x1, y1 = [float(v) for v in sys.argv[4:8]]; z = float(sys.argv[8])
        src = d + "leaf%d.jpg" % n
        if not os.path.exists(src):
            get("https://archive.org/download/%s/page/leaf%d_w1800.jpg" % (ident, n), src)
        im = Image.open(src)
        W, H = im.size
        c = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
        c = c.resize((int(c.width * z), int(c.height * z)))
        out = d + "crop%d_%d_%d.png" % (n, int(y0 * 100), int(z * 10))
        c.save(out)
        print(out, c.size)
    print("PASS")

main()

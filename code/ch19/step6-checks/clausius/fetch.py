"""Download helper of task clausius (chapter 19).
Usage: python -X utf8 -I fetch.py meta ID
       python -X utf8 -I fetch.py text ID
       python -X utf8 -I fetch.py pn ID           (page numbers json)
       python -X utf8 -I fetch.py leaves ID FIRST LAST [WIDTH]
ID must hold letters, digits, dot, hyphen, underscore only.
Files go to ~/AppData/Local/Temp/claude/s/ch19/clausius/ID/ .
Prints PASS on the last line when every request answered."""
import sys, os, json, time, re, urllib.request

ROOT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch19/clausius")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) history-book-research"}
OKID = re.compile(r"^[A-Za-z0-9._-]+$")


def get(url, tries=4):
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.read()
        except Exception as e:  # noqa
            last = e
            time.sleep(3 * (k + 1))
    raise last


def main():
    cmd, ident = sys.argv[1], sys.argv[2]
    if not OKID.match(ident) or ".." in ident:
        print("bad id", ident)
        sys.exit(2)
    d = os.path.join(ROOT, ident)
    os.makedirs(d, exist_ok=True)
    if cmd == "meta":
        b = get("https://archive.org/metadata/" + ident)
        open(os.path.join(d, "meta.json"), "wb").write(b)
        j = json.loads(b)
        m = j.get("metadata", {})
        for k in ("title", "volume", "date", "year", "licenseurl", "rights", "possible-copyright-status", "creator", "publisher", "language", "imagecount"):
            print(k, "=", m.get(k))
        print("files:", [f["name"] for f in j.get("files", []) if f["name"].endswith((".txt", ".json", ".pdf"))][:12])
    elif cmd == "text":
        b = get("https://archive.org/download/%s/%s_djvu.txt" % (ident, ident))
        open(os.path.join(d, ident + "_djvu.txt"), "wb").write(b)
        print("bytes", len(b))
    elif cmd == "pn":
        b = get("https://archive.org/download/%s/%s_page_numbers.json" % (ident, ident))
        open(os.path.join(d, ident + "_page_numbers.json"), "wb").write(b)
        print("bytes", len(b))
    elif cmd == "leaves":
        a, z = int(sys.argv[3]), int(sys.argv[4])
        w = sys.argv[5] if len(sys.argv) > 5 else "1500"
        if not w.isdigit():
            print("bad width")
            sys.exit(2)
        for n in range(a, z + 1):
            fn = os.path.join(d, "leaf%d_w%s.jpg" % (n, w))
            if os.path.exists(fn) and os.path.getsize(fn) > 5000:
                continue
            b = get("https://archive.org/download/%s/page/leaf%d_w%s.jpg" % (ident, n, w))
            open(fn, "wb").write(b)
            print("leaf", n, len(b))
    print("PASS")


main()

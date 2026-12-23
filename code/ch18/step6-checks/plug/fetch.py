"""Download helper for task plug (chapter 18).
Usage: python -X utf8 -I fetch.py meta ID | text ID | pages ID leaf[,leaf...] [width]
Everything goes to the scratch folder SCR.
"""
import sys, os, json, urllib.request, time

SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch18/plug/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36"}


def get(url, tries=3):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa
            err = e
            time.sleep(3 * (k + 1))
    raise err


def meta(i):
    b = get("https://archive.org/metadata/" + i)
    d = json.loads(b)
    m = d.get("metadata", {})
    keep = {k: m.get(k) for k in ("title", "volume", "date", "licenseurl", "rights",
                                     "possible-copyright-status", "contributor", "publisher")}
    files = [f["name"] for f in d.get("files", []) if f["name"].endswith((".txt", ".json", ".pdf"))]
    with open(SCR + i + "_meta.json", "w", encoding="utf-8") as f:
        json.dump({"meta": keep, "files": files}, f, indent=1)
    print(json.dumps({"meta": keep, "files": files}, indent=1))


def text(i):
    b = get("https://archive.org/download/%s/%s_djvu.txt" % (i, i))
    with open(SCR + i + "_djvu.txt", "wb") as f:
        f.write(b)
    print(i, len(b), "bytes")


def pages(i, leaves, w="1300"):
    for L in leaves.split(","):
        L = L.strip()
        p = SCR + "%s_leaf%s_w%s.jpg" % (i, L, w)
        if os.path.exists(p) and os.path.getsize(p) > 5000:
            print("have", p)
            continue
        b = get("https://archive.org/download/%s/page/leaf%s_w%s.jpg" % (i, L, w))
        with open(p, "wb") as f:
            f.write(b)
        print(p, len(b))


def fileget(i, name):
    b = get("https://archive.org/download/%s/%s" % (i, name))
    with open(SCR + name, "wb") as f:
        f.write(b)
    print(name, len(b), "bytes")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "file":
        fileget(sys.argv[2], sys.argv[3])
        sys.exit()
    if c == "meta":
        meta(sys.argv[2])
    elif c == "text":
        text(sys.argv[2])
    elif c == "pages":
        pages(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "1300")

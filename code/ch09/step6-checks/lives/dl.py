"""Helpers for ch09 lives: download archive.org text / page images, search an item list.
Usage:
  python -X utf8 -I dl.py search "<query>" [rows]      -> list identifiers
  python -X utf8 -I dl.py text ID                       -> save ID_djvu.txt in scratch
  python -X utf8 -I dl.py leaf ID N [w]                 -> save page image leaf N
  python -X utf8 -I dl.py meta ID                       -> print file list
Prints PASS on the last line.
"""
import sys, os, json, urllib.request, urllib.parse, time
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch09/lives/")
os.makedirs(SCR + "img", exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}


def get(url, binary=False, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                d = r.read()
            return d if binary else d.decode("utf-8", "replace")
        except Exception as e:
            err = e
            time.sleep(3 + 3 * i)
    raise err


def search(q, rows=30):
    u = ("https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q) +
         "&fl[]=identifier&fl[]=title&fl[]=year&fl[]=creator&rows=%d&output=json" % rows)
    j = json.loads(get(u))
    for d in j["response"]["docs"]:
        print(d.get("identifier"), "|", d.get("year"), "|", str(d.get("title"))[:90], "|", str(d.get("creator"))[:40])


def text(i):
    d = get("https://archive.org/download/%s/%s_djvu.txt" % (i, i))
    open(SCR + i + "_djvu.txt", "w", encoding="utf-8").write(d)
    print(i, len(d))


def leaf(i, n, w=1000):
    d = get("https://archive.org/download/%s/page/leaf%d_w%d.jpg" % (i, n, w), binary=True)
    p = SCR + "img/%s_%d.jpg" % (i, n)
    open(p, "wb").write(d)
    print(p, len(d))


def meta(i):
    j = json.loads(get("https://archive.org/metadata/" + i))
    for f in j.get("files", []):
        print(f["name"], f.get("size"))


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "search":
        search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 30)
    elif c == "text":
        for i in sys.argv[2:]:
            text(i)
    elif c == "leaf":
        leaf(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 1000)
    elif c == "meta":
        meta(sys.argv[2])
    print("PASS")

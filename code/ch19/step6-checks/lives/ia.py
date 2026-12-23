"""Helper for archive.org access (chapter 19, task lives).
Usage: python -X utf8 -I ia.py meta ID | text ID | leaf ID N[,N..] [W] | grep ID PATTERN [CONTEXT] [MAXHITS]
Files go to the scratch folder ~/AppData/Local/Temp/claude/s/ch19/lives/ (never into ROOT).
An archive id must hold letters, digits, dot, hyphen, underscore only (checked).
Prints PASS on the last line when the command ends without an error.
"""
import sys, os, re, json, time, urllib.request, urllib.error

SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch19/lives/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36"}
os.makedirs(SCR, exist_ok=True)
IDRE = re.compile(r"^[A-Za-z0-9._-]+$")


def chk(i):
    if not IDRE.match(i) or ".." in i:
        raise ValueError("bad archive id: %r" % i)
    return i


def get(url, binary=True, tries=4):
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            return data if binary else data.decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            last = e
            if e.code == 429:
                time.sleep(8 * (k + 1))
            elif e.code in (404, 403):
                break
            else:
                time.sleep(2)
        except Exception as e:  # noqa
            last = e
            time.sleep(3)
    raise last


def meta(i):
    chk(i)
    d = json.loads(get("https://archive.org/metadata/" + i, binary=False))
    m = d.get("metadata", {})
    keep = {k: m.get(k) for k in ["title", "volume", "date", "year", "licenseurl", "rights",
                                  "possible-copyright-status", "creator", "publisher", "contributor", "collection"]}
    names = [f["name"] for f in d.get("files", [])]
    return keep, names


def text(i):
    chk(i)
    out = SCR + i + ".txt"
    if os.path.exists(out):
        return out, os.path.getsize(out)
    keep, names = meta(i)
    cand = [n for n in names if n.endswith("_djvu.txt")]
    name = cand[0] if cand else i + "_djvu.txt"
    t = get("https://archive.org/download/%s/%s" % (i, urllib.request.quote(name)), binary=False)
    open(out, "w", encoding="utf-8").write(t)
    return out, len(t)


def leaf(i, n, w=1500):
    chk(i)
    out = SCR + "%s_leaf%d_w%d.jpg" % (i, n, w)
    if not os.path.exists(out):
        b = get("https://archive.org/download/%s/page/leaf%d_w%d.jpg" % (i, n, w))
        open(out, "wb").write(b)
    return out, os.path.getsize(out)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "meta":
        k, n = meta(sys.argv[2])
        print(json.dumps(k, ensure_ascii=False, indent=1))
        print([x for x in n if x.endswith(("djvu.txt", "pdf", "page_numbers.json"))])
    elif c == "text":
        print(text(sys.argv[2]))
    elif c == "leaf":
        w = int(sys.argv[4]) if len(sys.argv) > 4 else 1500
        for n in sys.argv[3].split(","):
            print(leaf(sys.argv[2], int(n), w))
    elif c == "grep":
        p = text(sys.argv[2])[0]
        L = open(p, encoding="utf-8").read().split("\n")
        ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        mx = int(sys.argv[5]) if len(sys.argv) > 5 else 40
        hits = 0
        for j, line in enumerate(L):
            if re.search(sys.argv[3], line):
                for k in range(max(0, j - ctx), min(len(L), j + ctx + 1)):
                    print(k + 1, L[k][:400])
                print("--")
                hits += 1
                if hits >= mx:
                    print("(max hits reached)")
                    break
        print("hits:", hits)
    print("PASS")

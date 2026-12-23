"""Helper for the cycle task: fetch archive.org metadata, djvu text and page images.
Usage:
  python -X utf8 -I fetch.py meta ID
  python -X utf8 -I fetch.py txt ID            -> SCR/ID_djvu.txt
  python -X utf8 -I fetch.py img ID LEAF [W]   -> SCR/img/ID_leafN.jpg
  python -X utf8 -I fetch.py imgs ID L1 L2 [W] -> several leaves
"""
import sys, os, json, time, urllib.request
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch18/cycle")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) history-research"}

def get(url, tries=3):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception as e:
            err = e
            time.sleep(3)
    raise err

def meta(i):
    d = json.loads(get(f"https://archive.org/metadata/{i}"))
    m = d.get("metadata", {})
    keep = {k: m.get(k) for k in ("title", "volume", "date", "year", "licenseurl", "rights", "possible-copyright-status", "contributor", "creator", "publisher")}
    print(json.dumps(keep, ensure_ascii=False, indent=1))
    print([f["name"] for f in d.get("files", []) if f["name"].endswith(("_djvu.txt", ".pdf", "page_numbers.json"))])

def txt(i):
    os.makedirs(SCR, exist_ok=True)
    b = get(f"https://archive.org/download/{i}/{i}_djvu.txt")
    open(f"{SCR}/{i}_djvu.txt", "wb").write(b)
    print(len(b))

def img(i, leaf, w=1300):
    os.makedirs(f"{SCR}/img", exist_ok=True)
    p = f"{SCR}/img/{i}_leaf{leaf}_w{w}.jpg"
    if not os.path.exists(p):
        b = get(f"https://archive.org/download/{i}/page/leaf{leaf}_w{w}.jpg")
        open(p, "wb").write(b)
    print(p)

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "meta": meta(sys.argv[2])
    elif c == "txt": txt(sys.argv[2])
    elif c == "img": img(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else 1300)
    elif c == "imgs":
        w = sys.argv[5] if len(sys.argv) > 5 else 1300
        for l in range(int(sys.argv[3]), int(sys.argv[4]) + 1): img(sys.argv[2], l, w)

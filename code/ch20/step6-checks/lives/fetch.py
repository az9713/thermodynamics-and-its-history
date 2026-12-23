"""Download helper for the lives task (chapter 20).
Usage: python -X utf8 -I fetch.py KIND ID [LEAF|FILENAME] [SIZE]
  KIND text   : https://archive.org/download/ID/ID_djvu.txt -> scratch/ID.txt
  KIND meta   : https://archive.org/metadata/ID -> scratch/ID.meta.json
  KIND leaf   : https://archive.org/download/ID/page/leafN_wSIZE.jpg -> scratch/ID_leafN.jpg
Every id is validated; downloads go only to the scratch folder."""
import re, sys, urllib.request, pathlib
SCRATCH = pathlib.Path((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch20/lives"))
UA = {"User-Agent": "Mozilla/5.0 (history-book-research)"}
OK = re.compile(r"[A-Za-z0-9._-]+")

def get(url, out):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    out.write_bytes(data)
    return len(data)

def main(argv):
    kind, ident = argv[1], argv[2]
    assert OK.fullmatch(ident), ident
    SCRATCH.mkdir(parents=True, exist_ok=True)
    if kind == "text":
        out = SCRATCH / f"{ident}.txt"
        n = get(f"https://archive.org/download/{ident}/{ident}_djvu.txt", out)
    elif kind == "meta":
        out = SCRATCH / f"{ident}.meta.json"
        n = get(f"https://archive.org/metadata/{ident}", out)
    elif kind == "leaf":
        leaf = int(argv[3]); size = int(argv[4]) if len(argv) > 4 else 1000
        out = SCRATCH / f"{ident}_leaf{leaf}.jpg"
        n = get(f"https://archive.org/download/{ident}/page/leaf{leaf}_w{size}.jpg", out)
    else:
        raise SystemExit("bad kind")
    print(out, n)

if __name__ == "__main__":
    main(sys.argv)
    print("PASS")

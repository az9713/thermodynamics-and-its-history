"""Search archive.org (advancedsearch) and print identifiers; download OCR text of named items to the scratch folder.
usage: python -X utf8 -I ia_search.py search "QUERY"
       python -X utf8 -I ia_search.py get ITEM [ITEM...]
"""
import sys, os, json, urllib.request, urllib.parse

SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/davy")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"

def fetch(url, timeout=120):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=timeout).read()

def search(q):
    url = ("https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q)
           + "&fl[]=identifier&fl[]=title&fl[]=year&fl[]=volume&rows=40&output=json")
    d = json.loads(fetch(url))
    for r in d["response"]["docs"]:
        print(r.get("identifier"), "|", r.get("year"), "|", r.get("volume"), "|", (r.get("title") or "")[:90])

def get(item):
    meta = json.loads(fetch("https://archive.org/metadata/" + item))
    names = [f["name"] for f in meta.get("files", []) if f["name"].endswith("_djvu.txt")]
    print(item, names)
    if not names:
        return
    data = fetch("https://archive.org/download/%s/%s" % (item, names[0]), timeout=300)
    fn = os.path.join(SCR, item + ".txt")
    open(fn, "wb").write(data)
    print("saved", fn, len(data))

if sys.argv[1] == "search":
    search(sys.argv[2])
else:
    for it in sys.argv[2:]:
        get(it)
print("PASS")

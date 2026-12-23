"""Find the leaf (page image index) that holds a phrase, using the djvu.xml of an archive.org item.
usage: python -X utf8 -I leaf_find.py ITEM "regex" ["regex" ...]
Prints leaf numbers (0-based, as used in /page/leafN) and a snippet. Long s and f are both searched by the caller's regex.
"""
import sys, re, os, urllib.request

SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/davy")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"

def get_pages(item):
    fn = os.path.join(SCR, item + "_djvu.xml")
    if not os.path.exists(fn):
        import json
        meta = json.loads(urllib.request.urlopen(urllib.request.Request("https://archive.org/metadata/" + item, headers={"User-Agent": UA}), timeout=120).read())
        names = [f["name"] for f in meta["files"] if f["name"].endswith("_djvu.xml")]
        url = "https://archive.org/download/%s/%s" % (item, names[0])
        data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=600).read()
        open(fn, "wb").write(data)
    x = open(fn, encoding="utf8", errors="replace").read()
    parts = re.split(r"<OBJECT ", x)[1:]
    pages = []
    for p in parts:
        words = re.findall(r"<WORD[^>]*>([^<]*)</WORD>", p)
        pages.append(re.sub(r"\s+", " ", " ".join(words).replace("&quot;", '"').replace("&amp;", "&")))
    return pages

if __name__ == "__main__":
    item = sys.argv[1]
    pages = get_pages(item)
    print(item, "leaves:", len(pages))
    for pat in sys.argv[2:]:
        rx = re.compile(pat)
        hits = [(i, m) for i, t in enumerate(pages) for m in [rx.search(t)] if m]
        print("--", pat, "hits:", len(hits))
        for i, m in hits[:8]:
            t = pages[i]
            print("  leaf", i, "|", t[:60].replace("\n", " "), "|", t[max(0, m.start() - 80):m.end() + 120])
    print("PASS")

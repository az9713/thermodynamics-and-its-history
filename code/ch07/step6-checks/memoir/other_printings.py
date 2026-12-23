"""Download the OCR text of two later printings and search them. Usage: other_printings.py ID NEEDLE [NEEDLE ...]
ID = archive.org item id. Saves to the scratch folder as ID.txt (only if absent). Prints line numbers and 100 characters of context (UTF-8)."""
import sys, re, os, urllib.request
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch07/memoir/")
ident = sys.argv[1]
path = SCR + ident + ".txt"
if not os.path.exists(path):
    url = f"https://archive.org/download/{ident}/{ident}_djvu.txt"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    data = urllib.request.urlopen(req, timeout=180).read()
    open(path, "wb").write(data)
lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
print("lines", len(lines))
for needle in sys.argv[2:]:
    rx = re.compile(needle, re.I)
    hits = [(i + 1, l.strip()[:120]) for i, l in enumerate(lines) if rx.search(l)]
    print("###", needle, len(hits))
    for h in hits[:25]:
        print("  ", h[0], "|", h[1])
print("PASS")

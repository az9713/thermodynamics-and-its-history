"""split_pages.py ID: download ID_djvu.xml (archive.org) and write the OCR text of each leaf to
~/AppData/Local/Temp/claude/s/ch22trans/ID/leafNNN.txt (one line per OCR line). Then search: split_pages.py ID --grep PATTERN prints leaf and line.
Last line PASS."""
import re, sys, os, urllib.request
import xml.etree.ElementTree as ET
ID = sys.argv[1]
assert re.fullmatch(r"[A-Za-z0-9_.\-]+", ID)
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22trans/") + ID + "/"
os.makedirs(OUT, exist_ok=True)
xml = OUT + "djvu.xml"
if not os.path.exists(xml):
    req = urllib.request.Request(f"https://archive.org/download/{ID}/{ID}_djvu.xml", headers={"User-Agent": "Mozilla/5.0"})
    open(xml, "wb").write(urllib.request.urlopen(req, timeout=300).read())
if "--grep" in sys.argv:
    pat = re.compile(sys.argv[sys.argv.index("--grep") + 1], re.I)
    for fn in sorted(os.listdir(OUT)):
        if fn.startswith("leaf"):
            for i, ln in enumerate(open(OUT + fn, encoding="utf-8").read().split("\n")):
                if pat.search(ln):
                    print(fn[:-4], "line", i + 1, ":", ln)
else:
    n = 0
    for ev, el in ET.iterparse(xml):
        if el.tag == "OBJECT":
            lines = []
            for ln in el.iter("LINE"):
                lines.append(" ".join((w.text or "") for w in ln.iter("WORD")))
            n += 1
            open(OUT + "leaf%03d.txt" % (n - 1), "w", encoding="utf-8", newline="\n").write("\n".join(lines))
            el.clear()
    print("pages written", n)
print("PASS")

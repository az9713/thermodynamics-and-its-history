"""Fetch Gay-Lussac 1802 (scan at Notre Dame) and find the page with 'Charles' (quote for the Charles tie only).
Saves page images in scratch/img.  Prints PASS last."""
import urllib.request, os, re, sys
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch09/lives/")
pdf = SCR + "gaylussac1802.pdf"
if not os.path.exists(pdf):
    req = urllib.request.Request("https://academicweb.nd.edu/~powers/ame.20231/gaylussac1802.pdf", headers={"User-Agent": "Mozilla/5.0"})
    open(pdf, "wb").write(urllib.request.urlopen(req, timeout=120).read())
import fitz
d = fitz.open(pdf)
print("pages", len(d))
for i, p in enumerate(d):
    t = p.get_text()
    if re.search(r"Charles", t):
        print("page index", i, "chars", len(t), "has Charles")
        m = re.search(r"Charles", t)
        print(t[max(0, m.start() - 300): m.end() + 500].replace("\n", " "))
    if i < 3:
        print("idx", i, "text chars", len(t))
zoom = fitz.Matrix(2, 2)
for i, p in enumerate(d):
    if re.search(r"Charles", p.get_text()):
        p.get_pixmap(matrix=zoom).save(SCR + "img/gl1802_idx%d.png" % i)
print("PASS")

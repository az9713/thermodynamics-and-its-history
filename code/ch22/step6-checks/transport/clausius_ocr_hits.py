"""clausius_ocr_hits.py: OCR search of the Annalen 115 no. 1 text for the paper of Clausius (pp. 1 to 56).
Usage: python -X utf8 -I clausius_ocr_hits.py PATTERN [CONTEXT]
Prints each hit with its character offset, an estimated page (linear between the start of the paper at p. 1 and the end mark), and the context. Last line PASS."""
import re, sys
D = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/transport/sim_annalen-der-physik_1862_115_1/djvu.txt")
t = open(D, encoding="utf-8").read()
s = t.find("Wärmeleitung gasförmiger")
if s < 0:
    s = t.find("Warmeleitung")
e = t.find("October 1861")
if e < 0:
    e = t.find("Oktober 1861")
print("paper start offset", s, "end mark offset", e, "of", len(t))
pat = re.compile(sys.argv[1], re.I)
ctx = int(sys.argv[2]) if len(sys.argv) > 2 else 150
n = 0
for m in pat.finditer(t):
    n += 1
    est = 1 + 55 * (m.start() - s) / (e - s) if e > s else -1
    print("--- hit %d offset %d est. page %.1f" % (n, m.start(), est))
    print(t[max(0, m.start() - ctx): m.end() + ctx].replace("\n", " "))
print("hits:", n)
print("PASS")

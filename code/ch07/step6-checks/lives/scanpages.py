"""Print leaf numbers with printed page numbers from an archive.org scandata.xml: scanpages.py FILE [lo hi]"""
import re, sys
x = open(sys.argv[1], encoding="utf8").read()
blocks = re.findall(r'<page leafNum="(\d+)">(.*?)</page>', x, flags=re.S)
print("leaves", len(blocks))
lo = int(sys.argv[2]) if len(sys.argv) > 2 else 0
hi = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
for n, b in blocks:
    m = re.search(r"<pageNumber>(.*?)</pageNumber>", b)
    n = int(n)
    if lo <= n <= hi and m:
        print(n, m.group(1))
print("PASS")

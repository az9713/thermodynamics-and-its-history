"""Print contexts of a regex in one OCR file. Usage: thomson_ctx.py FILE REGEX [WIDTH] [MAXN]. Read only."""
import re, sys
f, pat = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 200
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 40
t = open(f, encoding="utf-8", errors="replace").read()
t = re.sub(r"\s+", " ", t)
n = 0
for m in re.finditer(pat, t, re.I):
    n += 1
    if n > mx:
        break
    print(m.start(), "|", t[max(0, m.start() - w): m.start() + w])
    print("--")
print("total shown", min(n, mx))

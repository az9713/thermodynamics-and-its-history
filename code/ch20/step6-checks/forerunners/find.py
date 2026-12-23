"""Search a scratch OCR text. Usage: python -X utf8 -I find.py ID REGEX [CONTEXT] [MAXHITS]
Prints line numbers (splitlines) and lines. Id validated."""
import re, sys
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch20/forerunners/")
ID = sys.argv[1]
assert re.fullmatch(r"[A-Za-z0-9._-]+", ID), ID
pat = re.compile(sys.argv[2], re.I)
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 0
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 40
L = open(f"{SCR}{ID}_djvu.txt", encoding="utf8", errors="replace").read().splitlines()
n = 0
for i, s in enumerate(L):
    if pat.search(s):
        n += 1
        if n > mx:
            print("... more hits"); break
        for j in range(max(0, i - ctx), min(len(L), i + ctx + 1)):
            print(("%6d%s %s" % (j + 1, ">" if j == i else " ", L[j][:300])).rstrip())
        if ctx: print("--")
print("hits:", n)
print("PASS")

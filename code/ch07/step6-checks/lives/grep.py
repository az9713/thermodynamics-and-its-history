"""Grep a text file with context: python -X utf8 -I grep.py FILE REGEX [before after] [maxhits]"""
import sys, re
f, pat = sys.argv[1], sys.argv[2]
b = int(sys.argv[3]) if len(sys.argv) > 3 else 2
a = int(sys.argv[4]) if len(sys.argv) > 4 else 2
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 30
lines = open(f, encoding="utf8", errors="replace").read().split("\n")
rx = re.compile(pat, re.I)
n = 0
last = -1
for i, l in enumerate(lines):
    if rx.search(l):
        n += 1
        if n > mx:
            print("... more hits"); break
        s, e = max(0, i - b), min(len(lines), i + a + 1)
        if s <= last: s = last + 1
        print(f"--- line {i+1}")
        for j in range(s, e):
            print(f"{j+1}: {lines[j]}")
        last = e - 1
print("hits", n)
print("PASS")

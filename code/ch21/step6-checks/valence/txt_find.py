"""Search a scratch OCR text file: count and print context for each regex.
usage: python -X utf8 -I txt_find.py NAME REGEX [CTX] [MAXHITS]   (NAME = file stem, scratch/NAME_djvu.txt; CTX chars each side, default 120; MAXHITS default 8)
   or:  python -X utf8 -I txt_find.py NAME @OFFSET [LEN]         (print LEN chars from OFFSET)
Last line PASS"""
import re, sys
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/valence/")
name, rx = sys.argv[1], sys.argv[2]
assert re.fullmatch(r"[A-Za-z0-9._-]+", name)
t = open(OUT + name + "_djvu.txt", encoding="utf-8", errors="replace").read()
if rx.startswith("@"):
    o = int(rx[1:]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
    print(t[o:o + n])
else:
    ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 120
    mx = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    ms = list(re.finditer(rx, t, re.I))
    print("hits:", len(ms), "of", len(t), "chars")
    for m in ms[:mx]:
        print("@%d: %s" % (m.start(), t[max(0, m.start() - ctx):m.end() + ctx].replace("\n", " | ")))
print("PASS")

"""Search an OCR file (scratch ocr/ or s6a/) with a regex; print offsets and context.
usage: python -X utf8 -I grep.py FILE REGEX [before=150] [after=350] [max=8]
FILE is a name in scratch ocr/ (ID or ID_djvu.txt). Case-blind. Prints PASS last."""
import sys, re, os
name = sys.argv[1]
rx = sys.argv[2]
b = int(sys.argv[3]) if len(sys.argv) > 3 else 150
a = int(sys.argv[4]) if len(sys.argv) > 4 else 350
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 8
if not name.endswith(".txt"):
    name += "_djvu.txt"
base = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
path = base + "lives/ocr/" + name
if not os.path.exists(path):
    path = base + "s6a/" + name
t = open(path, encoding="utf-8", errors="replace").read()
n = 0
for m in re.finditer(rx, t, re.I):
    n += 1
    if n > mx:
        continue
    s = t[max(0, m.start() - b): m.end() + a]
    print(f"--- offset {m.start()}\n" + re.sub(r"\s+", " ", s))
print(f"[{n} matches in {len(t)} chars]")
print("PASS")

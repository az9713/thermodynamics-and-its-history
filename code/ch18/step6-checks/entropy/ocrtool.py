"""OCR line tool (task entropy, chapter 18).
python -X utf8 -I ocrtool.py ID show A B      print OCR lines A..B (1-based)
python -X utf8 -I ocrtool.py ID grep REGEX    list line numbers and lines that match
python -X utf8 -I ocrtool.py ID count         number of lines
Prints PASS on the last line."""
import sys, re, os
ROOT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch18/entropy")
ident, cmd = sys.argv[1], sys.argv[2]
t = open(os.path.join(ROOT, ident, ident + "_djvu.txt"), encoding="utf-8", errors="replace").read()
lines = t.splitlines()
if cmd == "count":
    print(len(lines))
elif cmd == "show":
    a, b = int(sys.argv[3]), int(sys.argv[4])
    for i in range(a, min(b, len(lines)) + 1):
        print(i, lines[i - 1])
elif cmd == "grep":
    rx = re.compile(sys.argv[3], re.I)
    for i, ln in enumerate(lines, 1):
        if rx.search(ln):
            print("%d: %s" % (i, ln.strip()[:200]))
print("PASS")

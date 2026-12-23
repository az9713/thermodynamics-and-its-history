"""grep an OCR text with context.  python -X utf8 -I grep.py FILE REGEX [before] [after] [maxhits]
FILE may be an id (looked up in the scratch folder or in s6a) .  Prints PASS last."""
import sys, re, os
SC = [(__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch09/lives/"), (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch09/s6a/")]
f = sys.argv[1]
if not os.path.exists(f):
    for s in SC:
        if os.path.exists(s + f + "_djvu.txt"):
            f = s + f + "_djvu.txt"
            break
t = open(f, encoding="utf-8", errors="replace").read()
rx = re.compile(sys.argv[2], re.I)
b = int(sys.argv[3]) if len(sys.argv) > 3 else 200
a = int(sys.argv[4]) if len(sys.argv) > 4 else 400
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 8
n = 0
for m in rx.finditer(t):
    n += 1
    if n > mx:
        break
    print("--- hit %d at %d" % (n, m.start()))
    print(t[max(0, m.start() - b): m.end() + a].replace("\n", " "))
print("total hits shown", min(n, mx))
print("PASS")

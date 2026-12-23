"""grep in a scratch OCR file with whitespace-tolerant regex. Usage: python -X utf8 -I g.py FILE REGEX [CTX=200] [MAXHITS=12]
Spaces in REGEX match any whitespace run. Prints offset and context."""
import sys, re
f = sys.argv[1]
if not f.startswith(("C:", "/")):
    f = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch11/lives/") + f
rx = re.compile(sys.argv[2].replace(" ", r"\s+"), re.I)
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 200
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 12
t = open(f, encoding="utf-8", errors="replace").read()
n = 0
for m in rx.finditer(t):
    n += 1
    if n <= mx:
        s = max(0, m.start() - ctx); e = min(len(t), m.end() + ctx)
        print("@%d: ...%s..." % (m.start(), re.sub(r"\s+", " ", t[s:e])))
        print()
print("hits:", n)

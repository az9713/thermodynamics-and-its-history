"""Print context of regex matches in a whitespace-flattened text. Usage: python -X utf8 -I ctx.py FILE REGEX [BEFORE] [AFTER] [MAXHITS]"""
import sys, re
f = sys.argv[1]; rx = re.compile(sys.argv[2], re.I)
b = int(sys.argv[3]) if len(sys.argv) > 3 else 200
a = int(sys.argv[4]) if len(sys.argv) > 4 else 400
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 10
t = re.sub(r"\s+", " ", open(f, encoding="utf-8").read())
n = 0
for m in rx.finditer(t):
    print(f"@{m.start()}: ...{t[max(0, m.start()-b):m.end()+a]}...")
    print("--")
    n += 1
    if n >= mx:
        break
print("hits shown", n)

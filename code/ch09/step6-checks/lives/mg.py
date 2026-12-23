"""multi-grep, de-duplicated.  python -X utf8 -I mg.py ID BEFORE AFTER MAXHITS PATTERN [PATTERN...]  ; PASS last"""
import sys, os, re
SC = [(__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch09/lives/"), (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch09/s6a/")]
f = sys.argv[1]
for s in SC:
    if os.path.exists(s + f + "_djvu.txt"):
        f = s + f + "_djvu.txt"
        break
t = open(f, encoding="utf-8", errors="replace").read()
b, a, mx = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
for p in sys.argv[5:]:
    print("######", p)
    last = -10**9
    n = 0
    for m in re.finditer(p, t, re.I):
        if m.start() - last < (a + b) // 2:
            continue
        last = m.start()
        n += 1
        if n > mx:
            break
        print("[%d] " % m.start() + re.sub(r"\s+", " ", t[max(0, m.start() - b): m.end() + a]))
print("PASS")

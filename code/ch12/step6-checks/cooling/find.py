import sys, re
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/cooling/")
f = sys.argv[1]
pat = sys.argv[2]
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 0
maxn = int(sys.argv[4]) if len(sys.argv) > 4 else 60
t = open(S + f, encoding="utf-8", errors="replace").read()
n = 0
for m in re.finditer(pat, t, flags=re.I):
    a = max(0, m.start() - ctx); b = min(len(t), m.end() + ctx)
    print("@%d: %s" % (m.start(), t[a:b].replace("\n", " | ")))
    n += 1
    if n >= maxn: break
print("hits shown", n)
